#!/usr/bin/env python3
"""Build the GitHub Pages website from the reviewed collection and Harbor exports."""

from __future__ import annotations

from bisect import bisect_left, bisect_right
import hashlib
import html
import json
import re
import shutil
from functools import partial
from itertools import groupby
from pathlib import Path
from urllib.parse import quote

from agent_runs import load_agent_runs, render_agent_runs
from harbor_tasks import load_harbor_tasks
from workflow_order import workflow_links
from rubric_clips import CONTEXT_SECONDS, clip_file, playback_interval
from materials import build_material_page, download_url, file_size, load_materials, sha256

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs"
SOURCE = ROOT / "new_10_tasks.md"

# Editorial summaries and navigation labels; task content comes from the source.
METADATA = [
    ("Documents", "Accept approved revisions and release a clean Statement of Work.", "finalize-document-tracked-changes"),
    ("Calendar", "Schedule a study session and a recurring all-day calendar event.", "schedule-calendar-events"),
    ("Accounting", "Reconcile a company ledger against a monthly bank statement.", "reconcile-business-bank-account"),
    ("Clinical documentation", "Complete encounter findings, assessment, and plan, then sign the note.", "complete-sign-clinical-note"),
    ("Education", "Grade student work, return submissions, and update the class gradebook.", "update-class-gradebook"),
    ("Data analysis", "Prepare survey records and compare complete and missing-response frequencies.", "survey-data-frequency-analyses"),
    ("Video editing", "Assemble an editable presenter video with cutaways, graphics, and music.", "edit-youtube-video"),
    ("Project management", "Organize a team, plan a holiday website launch, and manage handoffs.", "plan-website-launch"),
    ("Sales operations", "Manage converted leads and build closed-won revenue reports and dashboards.", "sales-leads-revenue-dashboards"),
    ("CAD & architecture", "Complete a ground-floor drawing and prepare scaled presentation sheets.", "floor-plan-architectural-details"),
]


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def normalize(text: str) -> str:
    """Remove export escaping while retaining the original words and punctuation."""
    text = html.unescape(text).replace("\xa0", " ")
    return re.sub(r"\\([\\`*_{}\[\]()#+\-.!$|])", r"\1", text).strip()


INLINE_TOKEN = re.compile(
    r"`(?P<code>[^`\n]+)`|\*\*(?P<strong>[^\n]+?)\*\*|"
    r"\[(?P<label>[^\]\n]+)\]\((?P<url>(?:mailto:|https?://)[^)\n]+)\)"
)


def inline(text: str, highlight=None) -> str:
    """Apply the citation to visible source characters inside each Markdown token."""
    def visible(lo, hi):
        if highlight is not None:
            start, end = max(lo, highlight[0]), min(hi, highlight[1])
            if start < end:
                return esc(text[lo:start]) + "<mark>" + esc(text[start:end]) + "</mark>" + esc(text[end:hi])
        return esc(text[lo:hi])

    parts, pos = [], 0
    for token in INLINE_TOKEN.finditer(text):
        parts.append(visible(pos, token.start()))
        if token["url"] is not None:
            label = visible(*token.span("label"))
            # A tooltip is a read-only excerpt. Keep the link label in its original style.
            if highlight is None:
                parts.append(f'<a href="{esc(token["url"])}">{label}</a>')
            else:
                parts.append(f'<span class="excerpt-link">{label}</span>')
        else:
            tag = token.lastgroup
            parts.append(f"<{tag}>" + visible(*token.span(tag)) + f"</{tag}>")
        pos = token.end()
    parts.append(visible(pos, len(text)))
    return "".join(parts)


def plain_text(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("`", "")


def prose(text: str, highlight=None) -> str:
    blocks, paragraph, items = [], [], []

    def flush_paragraph():
        if paragraph:
            blocks.append("<p>" + "".join(paragraph) + "</p>")
            paragraph.clear()

    def flush_items():
        if items:
            blocks.append("<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>")
            items.clear()

    offset = 0
    for raw in text.splitlines(keepends=True):
        line = raw.strip()
        content_start = offset + len(raw) - len(raw.lstrip())
        offset += len(raw)
        if not line:
            flush_paragraph()
            flush_items()
            continue
        bullet = line.startswith("- ")
        if bullet:
            content_start += 2
            line = line[2:]
        span = None if highlight is None else (highlight[0] - content_start, highlight[1] - content_start)
        body = inline(line, span)
        if bullet:
            flush_paragraph()
            items.append(body)
        else:
            flush_items()
            if paragraph:
                cited_break = highlight is not None and highlight[0] < content_start < highlight[1]
                paragraph.append("<mark> </mark>" if cited_break else " ")
            paragraph.append(body)
    flush_paragraph()
    flush_items()
    return "\n".join(blocks)


def parse_tasks(source: str) -> list[dict]:
    starts = list(re.finditer(r"^## \*\*(\d+)\\\. (.*?)\*\*\s*$", source, re.MULTILINE))
    if len(starts) != 10:
        raise ValueError(f"Expected 10 tasks; found {len(starts)}")
    evidence = json.loads((ROOT / "rubric-evidence.json").read_text(encoding="utf-8"))
    coverage = json.loads((ROOT / "requirements-coverage.json").read_text(encoding="utf-8"))
    tasks = []
    for i, start in enumerate(starts):
        category, summary, slug = METADATA[i]
        reviewed = evidence.get(slug, [])
        raw = source[start.start():starts[i + 1].start() if i + 1 < len(starts) else len(source)]
        text = normalize(raw)
        sections = re.split(r"^### \*\*(.*?)\*\*[^\n]*\n", text, flags=re.MULTILINE)
        section_map = {sections[n].strip().lower(): sections[n + 1].strip() for n in range(1, len(sections), 2)}
        instruction = section_map["task instruction"]
        support = section_map["support materials"]
        materials = [line.strip().strip("`") for line in support.splitlines() if line.strip() and line.strip() != "None"]
        rubrics = []
        for line in section_map["outcome rubric"].splitlines():
            if re.match(r"^\|\s*\d+\s*\|", line):
                cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
                if len(cells) != (4 if reviewed else 3):
                    raise ValueError(f"Invalid rubric row: {line}")
                rubric = {"number": int(cells[0]), "criterion": cells[1], "source": cells[2]}
                if reviewed:
                    detail = reviewed[len(rubrics)]
                    names = [s["name"] for s in detail["sources"]]
                    if hashlib.sha256(cells[1].encode()).hexdigest() != detail["criterion_sha256"] or cells[2] != ", ".join(names):
                        raise ValueError(f"Evidence does not match {slug} criterion {cells[0]}")
                    allowed = {"instruction.md", *(Path(path).name for path in materials)}
                    if len(names) != len(set(names)) or detail["source"] not in names or set(names) - allowed:
                        raise ValueError(f"Unknown or repeated source for {slug} criterion {cells[0]}")
                    for src in detail["sources"]:
                        refs = src["references"]
                        if not refs or any(not ref["passage"].strip() or not ref["locator"].strip() for ref in refs):
                            raise ValueError(f"Missing citation for {slug} criterion {cells[0]}")
                        if src["name"] == "instruction.md" and any(ref["passage"] not in instruction for ref in refs):
                            raise ValueError(f"Instruction quote missing for {slug} criterion {cells[0]}")
                        if src["name"] == "instruction.md":
                            highlight = src["highlight"]
                            if not highlight.strip() or instruction.count(highlight) != 1 or not any(highlight in ref["passage"] for ref in refs):
                                raise ValueError(f"Ambiguous or uncited highlight for {slug} criterion {cells[0]}")
                    clips = detail["clips"]
                    files = {clip_file(slug, c) for c in clips}
                    intervals = {(c["start_sec"], c["end_sec"]) for c in clips}
                    if len(files) != len(clips) or len(intervals) != len(clips):
                        raise ValueError(f"Repeated clip for {slug} criterion {cells[0]}")
                    links = ", ".join(f"[{c['label']}](https://yyu6969.github.io/aab_benchmark_website/{c['file']})" for c in clips)
                    if cells[3] != (links or "No direct clip"):
                        raise ValueError(f"Incorrect clip references for {slug} criterion {cells[0]}")
                    rubric.update({k: detail[k] for k in ("id", "description", "source", "sources", "passage", "locator", "clips")})
                rubrics.append(rubric)
        if not instruction or not rubrics:
            raise ValueError(f"Missing content for task {i + 1}")
        if [r["number"] for r in rubrics] != list(range(1, len(rubrics) + 1)):
            raise ValueError(f"Rubric numbering is not sequential for task {i + 1}")
        if reviewed and len(reviewed) != len(rubrics):
            raise ValueError(f"Incorrect evidence count for {slug}")
        tasks.append({"id": int(start.group(1)), "title": normalize(start.group(2)),
                      "category": category, "summary": summary, "slug": slug,
                      "instruction": instruction, "materials": materials, "rubrics": rubrics,
                      "markdown": text.removesuffix("---").strip() + "\n"})
        if slug in coverage:
            tasks[-1]["requirements_coverage"] = coverage.pop(slug)
    if coverage:
        raise ValueError(f"Requirements coverage refers to unknown tasks: {list(coverage)}")
    if [task["id"] for task in tasks] != list(range(1, 11)):
        raise ValueError("Expected task IDs 1 through 10")
    return tasks


def load_tasks():
    tasks = parse_tasks(SOURCE.read_text(encoding="utf-8"))
    tasks.extend(load_harbor_tasks(ROOT, tasks))
    identities = json.loads((ROOT / "task-keys.json").read_text(encoding="utf-8"))
    if identities.keys() != {task["slug"] for task in tasks}:
        raise ValueError("task-keys.json must cover exactly the published task slugs")
    seen = set()
    for task in tasks:
        identity = identities[task["slug"]]
        key = identity["task_key"]
        domain = identity["occupational_domain"]
        if not re.fullmatch(r"[A-Z]{3}-[0-9]{3}", key) or key in seen or not domain.strip():
            raise ValueError(f"Invalid or duplicate task identity for {task['slug']}")
        seen.add(key)
        # Numeric source IDs still join each task to its support files.
        task.update(task_key=key, occupational_domain=domain)
        _, body = task["markdown"].split("\n", 1)
        task["markdown"] = f"# {key} · {task['title']}\n\n{domain}\n{body}"
    return sorted(tasks, key=lambda t: (t["occupational_domain"], t["task_key"]))


def domain_groups(tasks):
    return {domain: list(group) for domain, group in groupby(tasks, key=lambda t: t["occupational_domain"])}


ICONS = {
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/>',
    "moon": '<path d="M20.9 13A9 9 0 0 1 11 3.1 9 9 0 1 0 20.9 13Z"/>',
    "copy": '<rect x="8" y="8" width="12" height="13" rx="1"/><path d="M16 8V3H3v13h5"/>',
    "download": '<path d="M12 3v12m-4-4 4 4 4-4M4 17v4h16v-4"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 4 4"/>',
    "file": '<path d="M14 2H5v20h14V7zM14 2v6h5M8 12h8M8 16h8"/>',
}


def icon(name: str, cls: str = "") -> str:
    return f'<svg class="icon {cls}" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def page(title: str, description: str, content: str, prefix: str = "./", home: bool = False, *, task_count: int) -> str:
    app_version = sha256(ROOT / "assets/app.js")[:16]
    style_version = sha256(ROOT / "assets/styles.css")[:16]
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <meta name="description" content="{esc(description)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="website">
  <title>{esc(title)}</title>
  <link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="{prefix}assets/fonts/geist-mono-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{prefix}assets/styles.css?v={style_version}">
  <script src="{prefix}assets/theme.js"></script>
  <script src="{prefix}assets/app.js?v={app_version}" defer></script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <nav class="header-inner" aria-label="Main navigation">
      <a class="wordmark" href="{prefix}index.html" aria-label="AAB Benchmark home"><span class="brand-mark" aria-hidden="true"><i></i><i></i><i></i></span>AAB<span class="wordmark-tail"> BENCHMARK</span></a>
      <div class="header-links">
        <a class="nav-link active" href="{prefix}index.html#tasks" {'aria-current="page"' if home else ''}>Tasks <span class="nav-count">{task_count}</span></a>
        <a class="nav-link source-link" href="{prefix}data/collection.md" download>Source</a>
        <span class="nav-divider" aria-hidden="true"></span>
        <button class="icon-button theme-toggle" type="button" aria-label="Switch to dark theme" title="Switch theme" hidden>{icon("sun", "sun-icon")}{icon("moon", "moon-icon")}</button>
      </div>
    </nav>
  </header>
  {content}
  <div class="toast" role="status" aria-live="polite"></div>
</body>
</html>
'''


def catalog_row(task: dict) -> str:
    search = plain_text(" ".join([task["task_key"], task["occupational_domain"], task["title"],
                                  task["category"], task["instruction"], *task["materials"],
                                  *[r["criterion"] + " " + ", ".join(s["name"] for s in r.get("sources", [{"name": r["source"]}])) for r in task["rubrics"]]]))
    material_count = len(task["materials"])
    material_meta = (f"<span>{material_count} support {'file' if material_count == 1 else 'files'}</span>"
                     if "checklist_path" not in task or material_count else "")
    result = task.get("instruction_run", {}).get("reverification", {})
    if result.get("components"):
        material_meta += f'<span>Reviewed <strong>{result["percent"]:.2f}</strong> / 100</span>'
    return f'''<li class="task-row" data-task-key="{task['task_key']}" data-search="{esc(' '.join(search.lower().split()))}">
          <a class="task-card" href="./tasks/{task['slug']}/index.html">
            <span class="task-id">{task['task_key']}</span>
            <div class="task-card-body"><span class="category-label">{esc(task['category'])}</span><h3>{esc(task['title'])}</h3></div>
            <div class="task-card-meta"><span><strong>{len(task['rubrics'])}</strong> criteria</span>{material_meta}<span class="view-task">View task</span></div>
          </a>
        </li>'''


def build_catalog(tasks: list[dict]) -> str:
    groups = domain_groups(tasks)
    sections = []
    for domain, members in groups.items():
        heading = "domain-" + members[0]["task_key"].split("-")[0].lower()
        sections.append(f'''<section class="domain-group" data-domain="{esc(domain)}" aria-labelledby="{heading}">
          <div class="domain-heading"><h2 id="{heading}">{esc(domain)}</h2>
            <span class="domain-count">{len(members)} {'task' if len(members) == 1 else 'tasks'}</span></div>
          <ul class="task-list">{''.join(map(catalog_row, members))}</ul>
        </section>''')
    options = "".join(f'<option value="{esc(domain)}">{esc(domain)}</option>' for domain in groups)
    content = f'''<main id="main" class="container catalog-page" tabindex="-1">
      <section id="tasks" aria-labelledby="tasks-heading">
        <div class="section-heading"><h1 id="tasks-heading">Explore tasks</h1><span class="section-meta" id="result-count" role="status" aria-live="polite">{len(tasks)} tasks · {len(groups)} domains</span></div>
        <form class="catalog-controls" role="search" hidden>
          <div class="search-field">{icon('search')}<label class="sr-only" for="task-search">Search task keys, domains, titles, instructions, rubrics, and materials</label><input type="search" id="task-search" placeholder="Task key, domain, or keyword…" autocomplete="off"><kbd aria-hidden="true">/</kbd></div>
          <div class="filter-field"><label class="sr-only" for="category-filter">Filter by work domain</label><select id="category-filter"><option value="">All domains</option>{options}</select></div>
        </form>
        {''.join(sections)}
        <div class="empty-state" hidden><h2>No matching tasks</h2><p>Try another keyword or work domain.</p><button type="button" class="button reset-filters">Clear filters</button></div>
      </section>
    </main>'''
    return page("Tasks | AAB Benchmark", "Explore professional tasks, instructions, and outcome criteria.", content, home=True, task_count=len(tasks))


def load_tutorials(tasks: list[dict]) -> None:
    videos = json.loads((ROOT / "tutorial-videos.json").read_text(encoding="utf-8"))
    if videos.keys() != {t["slug"] for t in tasks}:
        raise ValueError("The tutorial manifest must cover every task")
    for task in tasks:
        video = videos[task["slug"]]
        if "recording" in task:
            task["recording"].update(video)
            continue
        task["tutorial"] = video
        task["tutorial"]["guidance_path"] = f"assets/tutorial-guidance/{task['slug']}.md"
        for rubric in task["rubrics"]:
            for clip in rubric.get("clips", []):
                clip["playback_start_sec"], clip["playback_end_sec"] = playback_interval(
                    clip, task["tutorial"]["duration_seconds"])


def tutorial_section(task: dict) -> str:
    video = task.get("tutorial") or task["recording"]
    if "sources" in video:
        links = " · ".join(
            f'<a href="{esc(source["url"])}" title="{esc(source["title"])}">{esc(source["label"])}</a>'
            for source in video["sources"]
        )
        originals = f'<div><dt>Original videos on YouTube</dt><dd>{links}</dd></div>'
    else:
        originals = f'<div><dt>Original video</dt><dd><a href="{esc(video["source_url"])}">Watch on YouTube</a></dd></div>'
    facts = f'''<div><dt>Original software</dt><dd>{esc(video['original_software'])}</dd></div>
            <div><dt>Open-source software</dt><dd>{esc(video['open_source_software'])}</dd></div>
            {originals}'''
    minutes, seconds = divmod(int(video["duration_seconds"]), 60)
    hours, minutes = divmod(minutes, 60)
    duration = f"{hours}:{minutes:02}:{seconds:02}" if hours else f"{minutes}:{seconds:02}"
    title = esc(video["title"] if "title" in video else Path(video["filename"]).stem)
    url = esc(video["url"])
    return f'''<div class="tutorial-block">
      <figure class="tutorial">
        <video controls playsinline preload="none" poster="../../assets/tutorial-posters/{esc(task['slug'])}.jpg" aria-labelledby="tutorial-title">
          <source src="{url}" type="video/mp4">
        </video>
        <figcaption>
          <h2 id="tutorial-title">{title}</h2>
          <dl>
            <div><dt>Video duration</dt><dd><time datetime="PT{video['duration_seconds']}S">{duration}</time></dd></div>
            {facts}
          </dl>
          <a class="text-link" href="{url}" download>{icon("download")} Download video</a>
        </figcaption>
      </figure>
    </div>'''


def instruction_excerpt(instruction: str, passage: str, box: str) -> str:
    start = instruction.index(passage)
    end = start + len(passage)
    # Keep one neighboring sentence or list item on each side of the cited units.
    # Protected inline spans can contain punctuation, for example inside a filename.
    starts = []
    for line in re.finditer(r"(?m)^.+$", instruction):
        if not line[0].strip():
            continue
        starts.append(line.start())
        if line[0].lstrip().startswith("- "):
            continue
        tokens = list(INLINE_TOKEN.finditer(line[0]))
        for gap in re.finditer(r"(?<=[.!?])[ \t]+(?=[A-Z])", line[0]):
            if not any(t.start() < gap.start() < t.end() for t in tokens):
                starts.append(line.start() + gap.end())
    starts.append(len(instruction))
    left = starts[max(0, bisect_right(starts, start) - 2)]
    right = starts[min(len(starts) - 1, bisect_left(starts, end) + 1)]
    excerpt = instruction[left:right].rstrip()
    offset = start - left
    if left:
        # Put the omission sign inside a list item to preserve its Markdown marker.
        prefix = re.match(r"^\s*- ", excerpt)
        pos = prefix.end() if prefix else 0
        excerpt = excerpt[:pos] + "… " + excerpt[pos:]
        offset += 2
    if right < len(instruction):
        excerpt += " …"
    body = prose(excerpt, (offset, offset + len(passage)))
    first_line = instruction.count("\n", 0, start) + 1
    last_line = first_line + passage.count("\n")
    location = f"Line {first_line}" if first_line == last_line else f"Lines {first_line}–{last_line}"
    return (f'<div class="source-popover" id="{box}" role="tooltip" hidden>'
            f'<span class="excerpt-location">instruction.md · {location}</span>'
            f'<div class="excerpt-body" tabindex="0">{body}</div></div>')


def rubric_sources(task, rubric, materials, prefix, popovers):
    links = []
    for index, source in enumerate(rubric["sources"], 1):
        name = source["name"]
        if name == "instruction.md":
            box = f'source-{rubric["number"]}'
            control = (f'<a class="instruction-source" href="#instruction" data-excerpt="{box}" '
                       f'aria-describedby="{box}">instruction.md</a>')
            popovers.append(instruction_excerpt(task["instruction"], source["highlight"], box))
        elif "note" in source:
            box = f'source-{rubric["number"]}-{index}'
            if name == "Demonstration":
                clip = rubric["clips"][0]
                location = f'{task["recording"]["filename"]} · {clip["label"]}'
                href = prefix + clip["file"] + f"?context={CONTEXT_SECONDS}"
            elif name in materials:
                location = f'{name} · {source["locator"]}'
                href = prefix + materials[name]["page"]
            else:
                location = source["locator"]
                href = f"#{box}"
            follow = ' data-follow-source' if name in materials else ''
            control = (f'<a class="instruction-source" href="{esc(href)}" data-excerpt="{box}"{follow} '
                       f'aria-describedby="{box}">{esc(name)}</a>')
            popovers.append(f'<div class="source-popover" id="{box}" role="tooltip" hidden>'
                            f'<span class="excerpt-location">{esc(location)}</span>'
                            f'<div class="excerpt-body" tabindex="0">{prose(source["note"])}</div></div>')
        else:
            href = esc(prefix + materials[name]["page"])
            control = f'<a class="rubric-material-link" href="{href}">{esc(name)}</a>'
        links.append(f'<div class="cited-file">{control}</div>')
    return " ".join(links)


def requirements_section(task: dict) -> str:
    if "requirements_coverage" not in task:
        return ""
    numbers = {rubric["id"]: rubric["number"] for rubric in task["rubrics"]}
    rows = []
    for index, req in enumerate(task["requirements_coverage"], 1):
        ids = req["rubric_ids"]
        if req["id"] != f"requirement_{index:02d}" or not req["requirement"] or not req["artifacts"]:
            raise ValueError(f"Invalid requirement {index} in {task['slug']}")
        if len(ids) != len(set(ids)) or set(ids) - numbers.keys():
            raise ValueError(f"Unknown or repeated rubric for {task['slug']} {req['id']}")
        links = ", ".join(f'<a class="rubric-ref" href="#rubric-{n}" aria-label="Criterion {n}">{n}</a>'
                          for n in sorted(numbers[i] for i in ids))
        artifacts = ", ".join(esc(name) for name in req["artifacts"])
        rows.append(f'<tr id="{req["id"]}"><th scope="row">{index:02d}</th><td>{esc(req["requirement"])}</td>'
                    f'<td>{artifacts}</td><td>{links or "—"}</td></tr>')
    return ('<section id="requirements-coverage" class="task-section" aria-labelledby="requirements-title"><details>'
            '<summary><h2 id="requirements-title">Requirements Coverage</h2></summary>'
            '<div class="rubric-table-wrapper" role="region" aria-labelledby="requirements-title" tabindex="0">'
            '<table class="rubric-table requirements-table"><caption class="sr-only">Requirements mapped to outcome criteria</caption>'
            '<thead><tr><th scope="col">#</th><th scope="col">Task instruction requirement</th><th scope="col">Related task artifacts</th>'
            '<th scope="col">Rubric numbers</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div></details>'
            '<div id="rubric-preview" role="region" aria-labelledby="rubric-preview-title" hidden>'
            '<h3 id="rubric-preview-title"><a></a></h3><div class="preview-criterion"></div>'
            '<dl><div><dt>Source</dt><dd class="preview-sources"></dd></div>'
            '<div><dt>Video clip</dt><dd class="preview-clips"></dd></div></dl></div></section>')


def build_task(task: dict, tasks: list[dict]) -> str:
    prefix = "../../"
    rows = []
    popovers = []
    reviewed = "clips" in task["rubrics"][0]
    has_clips = any(r.get("clips") for r in task["rubrics"])
    detail_heading = '<th scope="col">Video clip</th>' if has_clips else ""
    checklist = task.get("checklist_path")
    weights = task.get("weights_path")
    weight_heading = '<th scope="col" class="weight-column">Weight</th>' if weights else ""
    sources = {material["name"]: material for material in task["material_files"]}
    scoring_intro = ""
    method = task.get("aggregation")
    if task.get("show_workflow_navigation", True) and (workflow := task.get("workflow")):
        rules = f'<p>{esc(method["rule"])}</p><p>{esc(method["note"])}</p>' if method else ""
        scoring_intro = (f'<div class="prose"><p>{esc(workflow["order"])}</p>'
                         f'{workflow_links(workflow, "rubric-")}{rules}</div>')
    elif method:
        parts = []
        for key, spec in method["components"].items():
            numbers = [r["number"] for r in task["rubrics"] if r["component"] == key]
            points = f' · {spec["points"]} points' if "points" in spec else ""
            parts.append(f'<a class="text-link" href="#rubric-{numbers[0]}">'
                         f'{esc(spec["title"])} · {len(numbers)} criteria{points}</a>')
        scoring_intro = (f'<div class="prose"><p>{" &nbsp; ".join(parts)}</p>'
                         f'<p>{esc(method["rule"])}</p><p>{esc(method["note"])}</p></div>')
    for rubric in task["rubrics"]:
        source = inline(rubric["source"])
        if rubric["source"] in sources:
            source = f'<a class="rubric-material-link" href="{esc(prefix + sources[rubric["source"]]["page"])}">{source}</a>'
        detail_cell = ""
        if reviewed:
            number = rubric["number"]
            source = rubric_sources(task, rubric, sources, prefix, popovers)
        if has_clips:
            links = [f'<a class="clip-link" href="{esc(prefix+c["file"])}?context={CONTEXT_SECONDS}" data-criterion="{number}" '
                     f'aria-label="Play criterion {number} clip, {esc(c["label"])}">{esc(c["label"])}</a>'
                     for c in rubric["clips"]]
            detail_cell = '<td class="rubric-clips">' + (' '.join(links) or 'No direct clip') + '</td>'
        criterion = inline(rubric["criterion"])
        if "label" in rubric or "workflow_node" in rubric:
            label = f'<small>{esc(rubric["label"])}</small> ' if "label" in rubric else ""
            # Standalone criteria can include full paths that need to wrap on narrow screens.
            prose_class = " prose" if task.get("criterion_only") else ""
            criterion = f'{label}<div class="outcome-description{prose_class}">{criterion}</div>'
            if "description" in rubric and task.get("show_scoring_guide", True):
                details = "".join(f"<p>{inline(line)}</p> " for line in
                                  [*rubric["description"].splitlines(), *rubric["evidence"]] if line)
                criterion += f' <details class="reviewer-guidance"><summary>Scoring guide</summary> {details}</details>'
        weight_cell = (f'<td class="weight-column" data-label="Weight" title="{esc(rubric["importance"])}">'
                       f'{rubric["weight"]}</td>') if weights else ""
        rows.append(f'<tr id="rubric-{rubric["number"]}"><th scope="row"><a href="#rubric-{rubric["number"]}" aria-label="Criterion {rubric["number"]} permalink">{rubric["number"]:02d}</a></th><td>{criterion}</td>{weight_cell}<td class="rubric-source">{source}</td>{detail_cell}</tr>')
    evidence_ui = "".join(popovers)
    if has_clips:
        evidence_ui += ('<div class="clip-preview" hidden><video muted playsinline preload="none" aria-hidden="true"></video></div>'
                        '<dialog class="clip-player" aria-labelledby="clip-heading"><div class="clip-toolbar">'
                        '<h3 id="clip-heading">Video clip</h3><form method="dialog"><button class="button" autofocus>Close</button></form></div>'
                        '<video controls playsinline preload="metadata"></video></dialog>')
    materials = []
    for material in task["material_files"]:
        path = material["path"]
        name = Path(path).name
        extension = Path(path).suffix[1:].upper() or "FILE"
        preview = esc(prefix + material["page"])
        download = esc(download_url(material, prefix))
        materials.append(f'''<li class="material-row">{icon('file')}<div><div class="material-title"><a class="material-name" href="{preview}">{esc(name)}</a><span class="file-type">{esc(extension)}</span><span class="material-size">{file_size(material['bytes'])}</span></div><code class="material-path">{esc(path)}</code><div class="material-actions"><a href="{preview}" aria-label="Open {esc(name)}">Open</a><a href="{download}" download aria-label="Download {esc(name)}">Download original</a></div></div><button type="button" class="icon-button copy-button" data-copy="{esc(path)}" aria-label="Copy path for {esc(name)}" title="Copy file path" hidden>{icon('copy')}</button></li>''')
    materials_html = ('<ul class="material-list">' + "".join(materials) + '</ul>') if materials else '<div class="no-materials"><span class="empty-symbol" aria-hidden="true">—</span><div><strong>No support materials</strong><p>This task does not list any support materials.</p></div></div>'
    position = tasks.index(task)
    prev_task = tasks[position - 1] if position else None
    next_task = tasks[position + 1] if position + 1 < len(tasks) else None
    pagination = []
    for other, direction in [(prev_task, "Previous task"), (next_task, "Next task")]:
        if other:
            pagination.append(f'<a class="pagination-link" href="../{other["slug"]}/index.html"><span>{direction} · {other["task_key"]}</span><strong>{esc(other["title"])}</strong></a>')
        else:
            pagination.append('<a class="pagination-link" href="../../index.html#tasks"><span>Task collection</span><strong>Browse all tasks</strong></a>')
    task_links = []
    for domain, members in domain_groups(tasks).items():
        task_links.append(f'<li><h3>{esc(domain)}</h3><ul>')
        for other in members:
            current = 'aria-current="page"' if other is task else ""
            task_links.append(f'<li><a href="../{other["slug"]}/index.html" {current}><span>{other["task_key"]}</span>{esc(other["title"])}</a></li>')
        task_links.append('</ul></li>')
    run_link = '<a href="#agent-run">Agent run</a>' if "instruction_run" in task else ""
    film_link = ('<a class="badge" href="#agent-run">Agent film &amp; results</a>'
                 if task.get("instruction_run", {}).get("showcase") else "")
    coverage_section = requirements_section(task)
    coverage_link = '<a href="#requirements-coverage">Requirements Coverage</a>' if coverage_section else ""
    show_materials = bool(materials) or not checklist
    materials_section = f'''<section id="support-materials" class="task-section" aria-labelledby="materials-title">
            <div class="section-heading"><h2 id="materials-title">Support materials</h2><span class="section-meta">{len(task['materials'])} {'file' if len(task['materials']) == 1 else 'files'}</span></div>{materials_html}
          </section>''' if show_materials else ""
    materials_badge = f'''<a class="badge" href="#support-materials">{len(task['materials'])} support {'file' if len(task['materials']) == 1 else 'files'}</a>''' if show_materials else ""
    materials_link = f'''<a href="#support-materials">Support materials <span>{len(task['materials'])}</span></a>''' if show_materials else ""
    checklist_link = (f'<a class="button download-task" href="{esc(prefix + checklist)}" download>Download checklist</a>'
                      if checklist else "")
    if weights:
        checklist_link += f'<a class="button download-task" href="{esc(prefix + weights)}" download>Download weights</a>'
    if process_path := task.get("process_checks_path"):
        checklist_link += (f'<a class="button download-task" href="{esc(prefix + process_path)}" download>'
                           'Unscored process checks</a>')
    content = f'''<main id="main" class="container detail-page" tabindex="-1">
      <header class="task-hero">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="../../index.html#tasks">Tasks</a></li><li><a href="../../index.html?domain={quote(task['occupational_domain'])}#tasks">{esc(task['occupational_domain'])}</a></li></ol></nav>
        <p class="eyebrow" aria-current="page"><span class="accent-line" aria-hidden="true"></span>{task['task_key']}</p>
        <h1>{esc(task['title'])}</h1>
{tutorial_section(task)}
        <div class="task-badges"><span class="badge category-badge">{esc(task['category'])}</span><a class="badge" href="#rubrics">{len(task['rubrics'])} outcome criteria</a>{materials_badge}{film_link}</div>
      </header>
      <div class="detail-layout">
        <div class="task-content">
          <section id="instruction" class="task-section" aria-labelledby="instruction-title">
            <div class="section-heading"><h2 id="instruction-title">Task instruction</h2><button type="button" class="text-button copy-button" data-copy="{esc(plain_text(task['instruction']))}" hidden>{icon('copy')} Copy instruction</button></div>
            <div class="instruction-panel prose">{prose(task['instruction'])}</div>
          </section>{coverage_section}
          <section id="rubrics" class="task-section" aria-labelledby="rubrics-title">
            <div class="section-heading"><h2 id="rubrics-title">Outcome rubric</h2><span class="section-meta">{len(task['rubrics'])} criteria</span></div>
            {scoring_intro}<div class="rubric-table-wrapper" role="region" aria-label="Outcome rubric table" tabindex="0"><table class="rubric-table"><caption class="sr-only">Outcome rubric for {esc(task['title'])}</caption><thead><tr><th scope="col">#</th><th scope="col">Outcome criterion</th>{weight_heading}<th scope="col">Source</th>{detail_heading}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>{evidence_ui}
          </section>
{materials_section}
{render_agent_runs(task, prefix, inline)}
          <nav class="task-pagination" aria-label="Task navigation">{''.join(pagination)}</nav>
        </div>
        <aside class="task-sidebar" aria-label="Task page navigation"><div class="sidebar-sticky"><nav class="section-nav" aria-label="On this page"><h2>On this page</h2><a href="#instruction" class="current" aria-current="location">Task instruction</a>{coverage_link}<a href="#rubrics">Outcome rubric <span>{len(task['rubrics'])}</span></a>{materials_link}{run_link}</nav><a class="button download-task" href="../../data/{task['slug']}.md" download>{icon('download')} Download task</a>{checklist_link}<details class="browse-tasks" open><summary>In this collection</summary><ol>{''.join(task_links)}</ol></details></div></aside>
      </div>
    </main>'''
    return page(f"{task['task_key']} · {task['title']} | AAB Benchmark", task["summary"], content, prefix, task_count=len(tasks))


def write_previous_page(path: Path, target: str, title: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{esc(title)}</title>
<link rel="canonical" href="{esc(target)}">
<script>location.replace(document.querySelector('link[rel=canonical]').href + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0;url={esc(target)}"></head>
<body><a href="{esc(target)}">{esc(title)}</a></body></html>
''', encoding="utf-8")


def build() -> list[dict]:
    tasks = load_tasks()
    load_materials(tasks, ROOT)
    load_tutorials(tasks)
    load_agent_runs(tasks, ROOT)
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / "data").mkdir(exist_ok=True)
    for previous in (OUTPUT / "assets/agent-runs").glob("*/*/outputs/*"):
        if previous.is_file() and not (ROOT / previous.relative_to(OUTPUT)).is_file():
            previous.unlink()
    shutil.copytree(ROOT / "assets", OUTPUT / "assets", dirs_exist_ok=True)
    collection = "\n\n".join("\n".join(line.rstrip() for line in task["markdown"].splitlines())
                             for task in tasks) + "\n"
    (OUTPUT / "data/collection.md").write_text(collection, encoding="utf-8")
    shutil.copyfile(SOURCE, OUTPUT / "data" / "new_10_tasks.md")
    shutil.copyfile(ROOT / "support-materials.json", OUTPUT / "data" / "support-materials.json")
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUTPUT / "index.html").write_text(build_catalog(tasks), encoding="utf-8")
    for task in tasks:
        directory = OUTPUT / "tasks" / task["slug"]
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(build_task(task, tasks), encoding="utf-8")
        previous = task.get("previous_slug")
        if previous:
            write_previous_page(OUTPUT / "tasks" / previous / "index.html",
                                f"../{task['slug']}/index.html", task["title"])
        (OUTPUT / "data" / f"{task['slug']}.md").write_text(task["markdown"], encoding="utf-8")
        if checklist := task.get("checklist_path"):
            target = OUTPUT / checklist
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "harbor-tasks" / task["slug"] / "checklist.json", target)
            if weights := task.get("weights_path"):
                shutil.copyfile(ROOT / "harbor-tasks" / task["slug"] / "rubric_weights.json", OUTPUT / weights)
            if process := task.get("process_checks_path"):
                shutil.copyfile(ROOT / "harbor-tasks" / task["slug"] / "process-checks.json", OUTPUT / process)
        for material in task["material_files"]:
            destination = OUTPUT / material["page"]
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(build_material_page(material, task, ROOT, partial(page, task_count=len(tasks)), inline, prose), encoding="utf-8")
            if previous:
                write_previous_page(destination.parent.parent / previous / destination.name,
                                    f"../{task['slug']}/{destination.name}", material["name"])
    public_tasks = [{k: v for k, v in task.items() if k != "markdown"} for task in tasks]
    (OUTPUT / "data" / "tasks.json").write_text(json.dumps(public_tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {len(tasks)} tasks, {sum(len(t['rubrics']) for t in tasks)} rubric criteria, "
          f"and {sum(len(t['materials']) for t in tasks)} support-material references into docs/.")
    return tasks


if __name__ == "__main__":
    build()
