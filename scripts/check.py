#!/usr/bin/env python3
"""Check source fidelity and links in the generated static website."""

import csv
import hashlib
import json
import re
from html.parser import HTMLParser
from io import StringIO
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

from component_scoring import component_score
from agent_runs import EVIDENCE_TYPES, evidence_group, load_agent_runs, run_condition, task_runs
from build import OUTPUT, ROOT, SOURCE, load_tasks, load_tutorials, plain_text
from materials import file_url, load_materials, sha256


def check_reworded_rubrics(bundle, task, review):
    """Verify the ID mapping and restore the archived wording for the review checks."""
    current = OUTPUT / task["checklist_path"]
    assert sha256(current) == review["display_checklist_sha256"]
    archived = bundle.read("checklist.json")
    assert hashlib.sha256(archived).hexdigest() == review["checklist_sha256"]
    before, after = json.loads(archived), json.loads(current.read_bytes())
    old_items, new_items = before.pop("items"), after.pop("items")
    assert before == after
    graded = []
    for old, new, rubric in zip(old_items, new_items, task["rubrics"], strict=True):
        metadata = {key: val for key, val in old.items() if key not in ("criterion", "subject", "description", "evidence")}
        assert new == {**metadata, "criterion": rubric["criterion"]}
        graded.append({**rubric, "criterion": old["criterion"]})
    return graded


def check_workflow_order(bundle, filename, graded, rows):
    """Bind displayed numbers to the archived IDs and ordered recording steps."""
    mapping = list(csv.DictReader(StringIO(bundle.read(filename).decode("utf-8"))))
    original = json.loads(bundle.read("harbor/verification.json"))["criteria"]
    numbers = {item["id"]: item["number"] for item in original}
    assert len(mapping) == len(numbers) == len(original)
    assert list(rows) == [item["id"] for item in graded]
    last = None
    closing = False
    for i, (entry, rubric) in enumerate(zip(mapping, graded, strict=True), 1):
        assert int(entry["Number"]) == rubric["number"] == i
        assert entry["ID"] == rubric["id"] and entry["Criterion"] == plain_text(rubric["criterion"])
        assert int(entry["Original"]) == numbers[rubric["id"]]
        assert entry["Stage"] == rubric["workflow_node"]
        if entry["Placement"] == "Boundary":
            assert entry["Node"] == "root" and not entry["StartStep"] and not entry["EndStep"]
            closing = last is not None
            continue
        assert not closing and entry["Placement"] in {"Direct", "Related"}
        assert entry["Node"].startswith(entry["Stage"] + "_")
        start, end = int(entry["StartStep"]), int(entry["EndStep"])
        assert 0 <= start <= end
        node = (start, end, entry["Node"])
        assert last is None or last == node or last[1] < start
        last = node
    assert last is not None


def compact(text):
    return " ".join(text.split())


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.links = []
        self.stage_links = []
        self.mp4_sources = []
        self.catalog_order = []
        self.domain = None
        self.ids = set()
        self.section_ids = []
        self.evidence_groups = {}
        self.run_condition = None
        self.h1_count = 0
        self.in_table = False
        self.cell = None
        self.row = []
        self.rubrics = []
        self.requirement_id = None
        self.requirements = {}
        self.requirement_cells = {}
        self.scores = {}
        self.score_row_id = None
        self.instruction_depth = 0
        self.instruction = []
        self.excerpts = {}
        self.excerpt_triggers = []
        self.excerpt_id = None
        self.excerpt_depth = 0
        self.in_mark = False
        self.materials = []
        self.material = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "source" and attrs.get("type") == "video/mp4":
            self.mp4_sources.append(attrs["src"])
        classes = attrs.get("class", "").split()
        if tag == "a" and "text-link" in classes and attrs.get("href", "").startswith(("#rubric-", "#instruction-only-result-")):
            self.stage_links.append(attrs["href"])
        if "domain-group" in classes:
            self.domain = attrs["data-domain"]
        if "task-row" in classes:
            key = attrs["data-task-key"]
            assert key.lower() in attrs["data-search"]
            self.catalog_order.append((self.domain, key))
        if "data-evidence-ids" in attrs:
            assert tag == "button" and self.score_row_id and attrs["aria-haspopup"] == "dialog"
            group = self.evidence_groups.setdefault((self.run_condition, self.score_row_id), {})
            kind = attrs["data-kind"]
            assert kind in EVIDENCE_TYPES and kind not in group
            group[kind] = attrs["data-evidence-ids"].split()
        if tag == "div" and "source-popover" in classes:
            self.excerpt_id = attrs["id"]
            self.excerpts[self.excerpt_id] = {"marked": [], "context": []}
        if "data-excerpt" in attrs:
            assert tag == "a" and "instruction-source" in classes and attrs["href"]
            self.excerpt_triggers.append(attrs["data-excerpt"])
        if tag == "div" and (self.excerpt_depth or "excerpt-body" in classes):
            self.excerpt_depth += 1
        if self.excerpt_depth:
            if tag == "mark":
                self.in_mark = True
            if tag in ("p", "li"):
                self.excerpts[self.excerpt_id]["marked"].append(" ")
        if tag == "section" and attrs.get("id"):
            self.section_ids.append(attrs["id"])
        if tag == "article" and "agent-run" in attrs.get("class", "").split():
            self.run_condition = attrs["id"].removeprefix("run-")
            self.scores[self.run_condition] = []
        if attrs.get("id"):
            assert attrs["id"] not in self.ids, f"Duplicate ID in {self.path}: {attrs['id']}"
            self.ids.add(attrs["id"])
        for name in ("href", "src", "poster"):
            if attrs.get(name):
                self.links.append(attrs[name])
        if tag == "h1":
            self.h1_count += 1
        if tag == "div" and "instruction-panel" in attrs.get("class", "").split():
            self.instruction_depth = 1
        elif self.instruction_depth and tag == "div":
            self.instruction_depth += 1
        if self.instruction_depth and tag in ("p", "li", "br"):
            self.instruction.append(" ")
        if tag == "code" and "material-path" in attrs.get("class", "").split():
            self.material = []
        if tag == "table" and "rubric-table" in classes and not {"run-results", "requirements-table"}.intersection(classes):
            self.in_table = True
        if tag == "tr" and attrs.get("id", "").startswith("requirement_"):
            self.requirement_id = attrs["id"]
            self.requirements[self.requirement_id] = []
        if tag == "a" and self.requirement_id:
            assert "rubric-ref" in classes
            self.requirements[self.requirement_id].append(attrs["href"])
        if self.run_condition and tag == "tr":
            self.score_row_id = attrs.get("data-rubric-id")
        if (self.in_table or self.score_row_id or self.requirement_id) and tag == "tr":
            self.row = []
        if (self.in_table or self.score_row_id or self.requirement_id) and tag in ("td", "th"):
            self.cell = []

    def handle_endtag(self, tag):
        if self.excerpt_depth:
            if tag == "div":
                self.excerpt_depth -= 1
            elif tag == "mark":
                self.in_mark = False
        if tag == "article":
            self.run_condition = None
        if self.instruction_depth and tag == "div":
            self.instruction_depth -= 1
        if tag == "code" and self.material is not None:
            self.materials.append("".join(self.material))
            self.material = None
        if (self.in_table or self.score_row_id or self.requirement_id) and tag in ("td", "th"):
            self.row.append(compact("".join(self.cell)))
            self.cell = None
        if self.in_table and tag == "tr" and self.row and self.row[0].isdigit():
            self.rubrics.append(self.row)
        if tag == "tr" and self.score_row_id:
            self.scores[self.run_condition].append([self.score_row_id, *self.row])
            self.score_row_id = None
        if tag == "tr" and self.requirement_id:
            self.requirement_cells[self.requirement_id] = self.row
            self.requirement_id = None
        if tag == "table":
            self.in_table = False

    def handle_data(self, text):
        if self.excerpt_depth:
            key = "marked" if self.in_mark else "context"
            self.excerpts[self.excerpt_id][key].append(text)
        if self.instruction_depth:
            self.instruction.append(text)
        if self.material is not None:
            self.material.append(text)
        if self.cell is not None:
            self.cell.append(text)


def check():
    tasks = load_tasks()
    manifest = load_materials(tasks, ROOT)
    load_tutorials(tasks)
    load_agent_runs(tasks, ROOT)
    assert (OUTPUT / "data/new_10_tasks.md").read_bytes() == SOURCE.read_bytes(), "Source download differs"
    exported = json.loads((OUTPUT / "data/tasks.json").read_text(encoding="utf-8"))
    assert exported == [{k: v for k, v in task.items() if k != "markdown"} for task in tasks], "JSON differs from source"
    pages = {path.resolve(): Page(path) for path in OUTPUT.rglob("*.html")}
    order = [(task["occupational_domain"], task["task_key"]) for task in tasks]
    assert pages[(OUTPUT / "index.html").resolve()].catalog_order == sorted(order)
    assert len({key for _, key in order}) == len(tasks)
    redirects = {}
    for task in tasks:
        if previous := task.get("previous_slug"):
            targets = [OUTPUT / "tasks" / task["slug"] / "index.html",
                       *(OUTPUT / m["page"] for m in task["material_files"])]
            for target in targets:
                redirects[(target.parent.parent / previous / target.name).resolve()] = target.resolve()
    expected_pages = len(tasks) + 1 + len(manifest["files"]) + len(redirects)
    assert len(pages) == expected_pages, f"Expected {expected_pages} HTML pages, found {len(pages)}"
    asset_versions = {name: sha256(OUTPUT / "assets" / name)[:16] for name in ("app.js", "styles.css")}
    checked_links = 0
    for path, page in pages.items():
        if path in redirects:
            target = redirects[path]
            assert target in pages and target not in redirects
            assert page.links and all((path.parent / url).resolve() == target for url in page.links)
            checked_links += len(page.links)
            continue
        for name, version in asset_versions.items():
            links = [urlsplit(link) for link in page.links if urlsplit(link).path.endswith(f"/assets/{name}")]
            assert len(links) == 1 and links[0].query == f"v={version}", f"Stale {name} URL in {path}"
        assert page.h1_count == 1, f"Expected one H1 in {path}"
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            assert not url.path.startswith("/"), f"Root-relative URL breaks project Pages: {link}"
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            if target.is_dir():
                target /= "index.html"
            assert target.is_relative_to(OUTPUT.resolve()), f"URL leaves site: {link}"
            assert target.is_file(), f"Broken link from {path}: {link}"
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids, f"Missing fragment {link} in {path}"
            checked_links += 1
    for task in tasks:
        path = (OUTPUT / "tasks" / task["slug"] / "index.html").resolve()
        page = pages[path]
        assert task["task_key"] in path.read_text(encoding="utf-8").split("</title>")[0]
        download = OUTPUT / "data" / (task["slug"] + ".md")
        assert download.read_text(encoding="utf-8").startswith(f"# {task['task_key']} · ")
        video = task.get("tutorial") or task["recording"]
        assert video["url"] in page.mp4_sources and page.links.count(video["url"]) == 2, f"Missing tutorial player or download in {path}"
        assert f"../../assets/tutorial-posters/{task['slug']}.jpg" in page.links
        if "sources" in video:
            sources = video["sources"]
            assert sources and all(s["title"].strip() and s["label"].strip() for s in sources)
            urls = [s["url"] for s in sources]
            assert len(set(urls)) == len(urls)
        else:
            urls = [video["source_url"]]
        for url in urls:
            assert re.fullmatch(r"https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}", url)
            assert page.links.count(url) == 1, f"Missing or repeated original video link in {path}"
        expected = [[f"{r['number']:02d}", compact(plain_text(r["criterion"])), compact(plain_text(r["source"]))] for r in task["rubrics"]]
        if workflow := task.get("workflow"):
            mapping = [(s["node_id"], kind, key) for s in workflow["stages"]
                       for kind in ("task", "visual") for key in s[kind]]
            assert mapping == [(r["workflow_node"], r["component"], r["id"]) for r in task["rubrics"]]
            run = task["instruction_run"]
            assert [r["id"] for r in run.get("graded_rubrics", task["rubrics"])] == list(run["rows"])
            assert [int(n) for n in re.findall(r"^### ([0-9]+)\. ", task["markdown"], re.M)] == list(range(1, len(mapping)+1))
            expected_links = []
            navigation = task.get("show_workflow_navigation", True)
            if not navigation:
                assert workflow["order"] not in path.read_text(encoding="utf-8")
            for stage in workflow["stages"]:
                if not task.get("show_workflow_labels", True):
                    title = f'{stage["node_path"][0] + 1:02} {stage["title"]}'
                    assert f"## {title}\n" not in task["markdown"]
                    assert all(not r.get("label", "").startswith(title) for r in task["rubrics"])
                ids = stage["task"] + stage["visual"]
                if ids:
                    start = next(r["number"] for r in task["rubrics"] if r["id"] == ids[0])
                    if navigation:
                        expected_links.extend([f"#rubric-{start}", f"#instruction-only-result-{start}"])
            assert sorted(expected_links) == sorted(page.stage_links)
        if "checklist_path" in task:
            raw = ROOT / "harbor-tasks" / task["slug"] / "checklist.json"
            assert (OUTPUT / task["checklist_path"]).read_bytes() == raw.read_bytes()
            assert "../../" + task["checklist_path"] in page.links
            if weights_path := task.get("weights_path"):
                assert "../../" + weights_path in page.links
                assert (OUTPUT / weights_path).read_bytes() == raw.with_name("rubric_weights.json").read_bytes()
            checklist = json.loads(raw.read_bytes())
            if checklist["schema_version"] == "binary_outcome_checklist":
                files = {"instruction.md"} | {file["name"] for file in task["material_files"]}
                for item, rubric in zip(checklist["items"], task["rubrics"], strict=True):
                    assert all(rubric[k] == item[k] for k in ("id", "criterion", "scoring"))
                    assert f'### {rubric["number"]}. {item["criterion"]}\n' in task["markdown"]
                    if task.get("criterion_only"):
                        assert not {"subject", "description", "evidence"} & (item.keys() | rubric.keys())
                        assert "**Reviewer guidance**" not in task["markdown"]
                    else:
                        assert all(rubric[k] == item[k] for k in ("description", "evidence"))
                        assert item["description"] in task["markdown"]
                        assert all(note in task["markdown"] for note in item["evidence"])
                    assert all(source["name"] in files for source in rubric["sources"])
        boxes = []
        for r in task["rubrics"]:
            for index, source in enumerate(r.get("sources", []), 1):
                if source["name"] == "instruction.md":
                    boxes.append(f"source-{r['number']}")
                elif "note" in source:
                    boxes.append(f"source-{r['number']}-{index}")
        assert page.excerpt_triggers == boxes and set(page.excerpts) == set(boxes)
        if process := task.get("process_checks_path"):
            assert f"../../{process}" in page.links
            assert sha256(OUTPUT / process) == sha256(ROOT / "harbor-tasks" / task["slug"] / "process-checks.json")
            checks = json.loads((OUTPUT / process).read_bytes())
            assert checks["scored"] is False and checks["task_id"] == task["task_key"]
            assert checks["instruction_sha256"] == sha256(ROOT / "harbor-tasks" / task["slug"] / "instruction.md")
        has_clips = any(r.get("clips") for r in task["rubrics"])
        for row, rubric in zip(expected, task["rubrics"]):
            if "label" in rubric or "workflow_node" in rubric:
                content = [rubric.get("label", ""), rubric["criterion"]]
                if "description" in rubric and task.get("show_scoring_guide", True):
                    content.extend(["Scoring guide", rubric["description"], *rubric["evidence"]])
                row[1] = compact(plain_text(" ".join(content)))
            if "sources" in rubric:
                row[2] = " ".join(src["name"] for src in rubric["sources"])
                for src in rubric["sources"]:
                    if src["name"] == "instruction.md":
                        excerpt = page.excerpts[f"source-{rubric['number']}"]
                        quote = re.sub(r"(?m)^\s*- ", "", plain_text(src["highlight"]))
                        assert compact("".join(excerpt["marked"])) == compact(quote)
                        if src["highlight"] != task["instruction"]:
                            assert compact("".join(excerpt["context"])).strip("… ")
            if task.get("weights_path"):
                row.insert(2, str(rubric["weight"]))
                assert f'**Weight {rubric["weight"]} · {rubric["importance"]}**' in task["markdown"]
            if has_clips:
                row.append(" ".join(c["label"] for c in rubric["clips"]) or "No direct clip")
                for clip in rubric["clips"]:
                    duration = (task.get("tutorial") or task["recording"])["duration_seconds"]
                    assert 0 <= clip["playback_start_sec"] <= clip["start_sec"] < clip["end_sec"] <= clip["playback_end_sec"] <= duration
                    assert clip["playback_start_sec"] == max(0, clip["start_sec"] - 2)
                    assert clip["playback_end_sec"] == min(duration, clip["end_sec"] + 2)
                    assert f"../../{clip['file']}?context=2" in page.links
        assert page.rubrics == expected, f"Rubric content changed in task {task['id']}"
        instruction = re.sub(r"(?m)^\s*-\s+", "", plain_text(task["instruction"]))
        assert compact("".join(page.instruction)) == compact(instruction), f"Instruction changed in task {task['id']}"
        assert page.materials == task["materials"], f"Material paths changed in task {task['id']}"
        if "tutorial" in task:
            guide = task["tutorial"]["guidance_path"]
            assert "reference-guidance" not in page.ids and f"../../{guide}" not in page.links
            assert sha256(OUTPUT / guide) == sha256(ROOT / guide), f"Guidance download differs: {guide}"
        assert (OUTPUT / "data" / f"{task['slug']}.md").read_text(encoding="utf-8") == task["markdown"]
        ordered = page.section_ids
        if "requirements_coverage" in task:
            assert "rubric-preview" in page.ids
            assert ordered[ordered.index("instruction")+1:ordered.index("rubrics")] == ["requirements-coverage"]
            numbers = {r["id"]: r["number"] for r in task["rubrics"]}
            assert page.requirements == {
                req["id"]: [f"#rubric-{n}" for n in sorted(numbers[i] for i in req["rubric_ids"])]
                for req in task["requirements_coverage"]
            }
            for index, req in enumerate(task["requirements_coverage"], 1):
                refs = ", ".join(str(n) for n in sorted(numbers[i] for i in req["rubric_ids"]))
                assert page.requirement_cells[req["id"]] == [
                    f"{index:02d}", req["requirement"], ", ".join(req["artifacts"]), refs or "—"
                ]
        assert "agent_runs" not in task
        runs = task_runs(task)
        conditions = [run_condition(run, i) for i, run in enumerate(runs)]
        assert list(page.scores) == conditions
        assert ("#agent-run" in page.links) == ("instruction_run" in task)
        if "instruction_run" in task:
            previous = "support-materials" if "support-materials" in ordered else "rubrics"
            assert ordered.index("agent-run") == ordered.index(previous) + 1
        for index, (condition, run) in enumerate(zip(conditions, runs, strict=True)):
            namespace = f"run-{index}-" if index else ""
            graded = run.get("graded_rubrics", task["rubrics"])
            if review := run.get("reverification"):
                folder = Path("assets/agent-runs") / task["slug"] / run["trial"]
                with ZipFile(OUTPUT / folder / review["results"]) as bundle:
                    verification = json.loads(bundle.read("verification.json"))
                    assert verification["original_trial"] == run["trial"]
                    assert verification["checklist_sha256"] == review["checklist_sha256"]
                    reworded = "display_checklist_sha256" in review
                    if reworded:
                        assert task.get("criterion_only") and "graded_rubrics" not in run
                        assert review["summary"] and review["summary"] in path.read_text(encoding="utf-8")
                        graded = check_reworded_rubrics(bundle, task, review)
                    if order := review.get("workflow_order"):
                        check_workflow_order(bundle, order, graded, run["rows"])
                    if original := review.get("original_review_checklist_sha256"):
                        assert verification["original_review_checklist_sha256"] == original
                        assert verification["original_trial_instruction_sha256"] == run["instruction_sha256"]
                        instruction = bundle.read("instruction.md")
                        assert hashlib.sha256(instruction).hexdigest() == review["published_instruction_sha256"] == verification["published_instruction_sha256"]
                        current_digest = run.get("subsequent_instruction_sha256", review["published_instruction_sha256"])
                        assert hashlib.sha256((task["instruction"] + "\n").encode()).hexdigest() == current_digest
                        checklist = bundle.read("checklist.json")
                        assert hashlib.sha256(checklist).hexdigest() == review["checklist_sha256"]
                        for item, rubric in zip(json.loads(checklist)["items"], task["rubrics"], strict=True):
                            assert all(item[k] == rubric[k] for k in ("id", "criterion", "description"))
                    if audit := review.get("manual_audit"):
                        ratings = {key: row["score"] for key, row in run["rows"].items()}
                        original = json.loads(bundle.read("harbor/verification.json"))
                        before = {item["id"]: item["score"] for item in original["criteria"]}
                        assert before.keys() == ratings.keys() and audit.keys() <= before.keys()
                        assert all(type(score) is int and score in (0, 1) for score in audit.values())
                        assert ratings == {**before, **audit}
                        assert original["percent"] == run["harbor"]["score"] == 100 * sum(before.values()) / len(before)
                        assert json.loads(bundle.read("harbor/reward.json")) == run["harbor"]
                        assert verification["manual_audit"] == {"applied_to_score": True, "ratings": audit}
                        assert verification["passed"] == review["passed"] == sum(ratings.values())
                        assert verification["count"] == review["count"] == len(ratings)
                        percent = 100 * sum(ratings.values()) / len(ratings)
                        assert verification["percent"] == review["percent"] == percent
                        assert json.loads(bundle.read("reward.json"))["score"] == percent
                        assert f'{sum(ratings.values())} / {len(ratings)} ({percent:.2f}%)' in path.read_text(encoding="utf-8")
                        checklist_path = (folder / run["graded_checklist"] if run.get("graded_checklist")
                                          else task["checklist_path"])
                        assert hashlib.sha256(bundle.read("checklist.json")).hexdigest() == review["checklist_sha256"]
                        assert sha256(OUTPUT / checklist_path) == review.get("display_checklist_sha256", review["checklist_sha256"])
                        assert hashlib.sha256(bundle.read("instruction.md")).hexdigest() == run["instruction_sha256"]
                    if review.get("components"):
                        checklist = bundle.read("checklist.json")
                        assert checklist == (OUTPUT / task["checklist_path"]).read_bytes()
                        assert hashlib.sha256(checklist).hexdigest() == review["checklist_sha256"]
                        assert hashlib.sha256(bundle.read("instruction.md")).hexdigest() == run["instruction_sha256"]
                        result = component_score(task["aggregation"], graded, run["rows"])
                        assert all(review[k] == verification[k] == val for k, val in result.items())
                        assert json.loads(bundle.read("reward.json"))["score"] == result["percent"]
                        assert f'Reviewed score {result["percent"]:.2f} / 100' in path.read_text(encoding="utf-8")
                        assert json.loads(bundle.read("harbor/reward.json")) == run["harbor"]
                        original = json.loads(bundle.read("harbor/verification.json"))["criteria"]
                        initial = json.loads(bundle.read("initial-visual-review.json"))
                        ratings = {k: v["score"] for k, v in run["rows"].items()}
                        assert review["passed"] == sum(ratings.values()) and review["count"] == len(ratings)
                        if task["aggregation"].get("method") == "pass_rate":
                            assert all(item["weight"] == 1 for item in verification["criteria"])
                            assert result["percent"] == 100 * sum(ratings.values()) / len(ratings)
                            assert f'{sum(ratings.values())} / {len(ratings)} passed · {result["percent"]:.2f}%' in path.read_text(encoding="utf-8")
                        baseline = {i["id"]: i["score"] for i in original + initial}
                        assert len(baseline) == len(original) + len(initial) == len(ratings)
                        assert ratings == {**baseline, **verification["overrides"]}
                        assert verification["overrides"] == {k: v for k, v in ratings.items() if v != baseline[k]}
                    if "weighted_score" in review:
                        assert task.get("weights_path")
                    if task.get("weights_path") and ("graded_rubrics" not in run or "weighted_score" in review):
                        data = bundle.read("rubric_weights.json")
                        published = (OUTPUT / task["weights_path"]).read_bytes()
                        if "graded_rubrics" in run:
                            source = json.loads(bundle.read("checklist.json"))
                            weights_file = json.loads(data)
                            canonical = json.dumps(source, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                            assert hashlib.sha256(canonical.encode()).hexdigest() == weights_file["checklist_digest"]
                            assert hashlib.sha256(bundle.read("instruction.md").strip()).hexdigest() == weights_file["instruction_sha256"]
                            for old, weight, item in zip(source["items"], weights_file["items"], graded, strict=True):
                                assert old["id"] == item["id"] == weight["id"]
                                assert old["criterion"] == item["criterion"]
                                assert old["workflow_node"] == item["workflow_node"]
                                assert all(weight[k] == item[k] for k in ("weight", "importance"))
                            assert review["summary"] in path.read_text(encoding="utf-8")
                        elif reworded:
                            # The weight map is identical except for the digest of the wording it accompanies.
                            original_map, current_map = json.loads(data), json.loads(published)
                            assert current_map == {**original_map, "checklist_digest": current_map["checklist_digest"]}
                        else:
                            assert data == published
                        assert hashlib.sha256(data).hexdigest() == json.loads(bundle.read("manifest.json"))["rubric_weights_sha256"]
                        weights = {item["id"]: item["weight"] for item in graded}
                        assert weights.keys() == run["rows"].keys()
                        earned = sum(weights[k] * row["score"] for k, row in run["rows"].items())
                        total = sum(weights.values())
                        assert review["weighted_score"] == verification["weighted_score"] == {
                            "earned": earned, "possible": total, "score": 100 * earned / total}
                        for item, rubric in zip(verification["criteria"], graded, strict=True):
                            assert all(item[k] == rubric[k] for k in ("weight", "importance"))
                            assert item["earned"] == item["weight"] * item["score"]
                    assert verification["observations"] == run["evidence"]
                    assert review["changed"] + review["carried"] == len(graded)
                    assert review["carried"] == sum(r["origin"] == "carried_forward" for r in run["rows"].values())
                    assert len(verification["criteria"]) == len(graded)
                    for item, rubric in zip(verification["criteria"], graded):
                        assert item["criterion"] == plain_text(rubric["criterion"])
                        assert (item["id"], item["number"]) == (rubric["id"], rubric["number"])
                        if "node_path" in rubric:
                            assert item["workflow_node"] == rubric["workflow_node"]
                        assert all(item[key] == val for key, val in run["rows"][item["id"]].items())
                    for img in {e["file"] for e in run["evidence"].values() if "file" in e}:
                        assert bundle.read(img) == (OUTPUT / folder / img).read_bytes()
            if archive := run.get("archive"):
                archive_name = task["slug"] if task.get("previous_slug") else run["job"]
                assert archive["url"].endswith("/" + archive_name + ".zip")
                assert archive["bytes"] > 0 and re.fullmatch(r"[0-9a-f]{64}", archive["sha256"])
                assert page.links.count(archive["url"]) == 1
                if not urlsplit(archive["url"]).scheme:
                    package = (path.parent / archive["url"]).resolve()
                    assert package.stat().st_size == archive["bytes"] and sha256(package) == archive["sha256"]
                    if archive.get("manifest"):
                        with ZipFile(package) as bundle:
                            assert json.loads(bundle.read(archive["manifest"]))["trial"] == run["trial"]
                            assert hashlib.sha256(bundle.read("instruction.md")).hexdigest() == run["instruction_sha256"]
                            for item in run["output_files"]:
                                assert hashlib.sha256(bundle.read("outputs/" + item["name"])).hexdigest() == item["sha256"]
            actual = page.scores[condition]
            if movie := run.get("showcase"):
                folder = Path("assets/agent-runs") / task["slug"] / run["trial"]
                assert f'../../{folder}/outputs/{file_url(movie["movie"])}' in page.mp4_sources
                assert movie["movie"] in {f["name"] for f in run["output_files"]}
                assert (OUTPUT / folder / movie["poster"]).is_file()
                if fallback := movie.get("webm"):
                    assert f'../../{folder}/{file_url(fallback)}' in page.links
                    assert sha256(OUTPUT / folder / fallback) == sha256(ROOT / folder / fallback)
            recording = run.get("recording_review")
            if recording:
                assert recording["rows"].keys() == run["rows"].keys()
                assert not recording["decided"] and any(r["rating"] is None for r in recording["rows"].values())
                assert not any(r["observations"] for r in run["rows"].values())
                score = sum(r["score"] for r in run["rows"].values()) * 100 / len(run["rows"])
                assert abs(run["harbor"]["score"] - score) < 1e-6
            graded = [] if run["status"] in {"Recorded", "Setup failed"} else run.get("graded_rubrics", task["rubrics"])
            assert len(actual) == len(graded)
            for rubric, cells in zip(graded, actual):
                item = run["rows"].get(rubric["id"], {})
                rating = item.get("score")
                assert rating is None or type(rating) is int and rating in (0, 1)
                if task.get("weights_path") and ("graded_rubrics" not in run or run.get("reverification", {}).get("weighted_score")):
                    assert len(cells) == 7 and cells[3] == str(rubric["weight"])
                    cells = cells[:3] + cells[4:]
                assert len(cells) == 6 and cells[:4] == [rubric["id"], f"{rubric['number']:02}",
                    compact(plain_text(rubric.get("label", "") + " " + rubric["criterion"])), "null" if rating is None else str(rating)]
                assert cells[4] and cells[5]
                expected_groups = {}
                if recording:
                    item = recording["rows"][rubric["id"]]
                    assert cells[5].startswith({1: "Pass", 0: "Fail", None: "Unresolved"}[item["rating"]])
                for ref in item.get("observations", []):
                    evidence = run["evidence"][ref]
                    if rubric["id"] in evidence.get("hidden_for_criteria", []):
                        continue
                    kind = evidence_group(evidence)
                    expected_groups.setdefault(kind, []).append(namespace + ref)
                    assert "evidence-" + namespace + ref in page.ids
                    if evidence.get("file"):
                        assert f"../../assets/agent-runs/{task['slug']}/{run['trial']}/{evidence['file']}" in page.links
                    else:
                        assert "record" in evidence or evidence.get("availability")
                assert page.evidence_groups.get((condition, rubric["id"]), {}) == expected_groups
                for kind, refs in expected_groups.items():
                    assert f"{EVIDENCE_TYPES[kind]} ({len(refs)})" in cells[5]
            for item in run.get("output_files", []):
                output_path = Path("assets/agent-runs") / task["slug"] / run["trial"] / "outputs" / item["name"]
                assert f"../../{file_url(output_path.as_posix())}" in page.links
                assert (OUTPUT / output_path).stat().st_size == item["bytes"]
                assert sha256(OUTPUT / output_path) == sha256(ROOT / output_path) == item["sha256"]
    for css in (OUTPUT / "assets").glob("*.css"):
        for ref in re.findall(r"url\(['\"]?([^)'\"]+)", css.read_text(encoding="utf-8")):
            assert (css.parent / ref).is_file(), f"Missing CSS asset {ref}"
    for material in manifest["files"]:
        if "file_path" in material:
            source = ROOT / material["file_path"]
            published = OUTPUT / material["file_path"]
            assert source.stat().st_size == material["bytes"], f"Incorrect original file size: {source}"
            assert sha256(source) == material["sha256"], f"Original support file changed: {source}"
            assert sha256(published) == material["sha256"], f"Published support file changed: {published}"
        for key in ("preview_path", "webm_path"):
            if key in material:
                preview = ROOT / material[key]
                assert preview.is_file() and preview.stat().st_size > 1000, f"Missing video preview: {preview}"
                assert sha256(preview) == sha256(OUTPUT / material[key]), "Video preview copy differs"
        assert (OUTPUT / material["page"]).is_file(), "Missing material preview page"
    assert (ROOT / "assets/fonts/LICENSE").is_file(), "Missing font license"
    print(f"Passed: {expected_pages} pages, {checked_links} local links, {len(tasks)} complete instructions, "
          f"{sum(len(t['rubrics']) for t in tasks)} exact rubric rows, "
          f"{sum(len(t['materials']) for t in tasks)} material paths, Markdown and JSON downloads.")


if __name__ == "__main__":
    check()
