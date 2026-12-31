"""Load and render the task-instruction trial for each task."""
import json
import re
from html import escape

from component_scoring import component_score
from workflow_order import workflow_links
from materials import file_size, file_url


CONDITIONS = {"transcript": "Task instruction + transcript", "video": "Task instruction + video"}


def load_agent_runs(tasks, root):
    instruction_runs = json.loads((root / "instruction-runs.json").read_text(encoding="utf-8"))
    prior_runs = json.loads((root / "prior-instruction-runs.json").read_text(encoding="utf-8"))
    additional = json.loads((root / "reference-runs.json").read_text(encoding="utf-8"))
    if additional.keys() - instruction_runs.keys():
        raise ValueError("Unknown task in reference runs")
    if prior_runs.keys() - instruction_runs.keys():
        raise ValueError("An earlier trial must belong to a task with a current trial")
    if set(instruction_runs) - {t["slug"] for t in tasks if "id" in t["rubrics"][0]}:
        raise ValueError("An instruction-only run must refer to a task with a reviewed rubric")
    for task in tasks:
        slug = task["slug"]
        if slug in instruction_runs:
            task["instruction_run"] = instruction_runs[slug]
            if slug in prior_runs:
                task["prior_instruction_runs"] = prior_runs[slug]
        if slug in additional:
            task["reference_runs"] = additional[slug]
            conditions = [r["condition"] for r in additional[slug]]
            if len(set(conditions)) != len(conditions) or set(conditions) - CONDITIONS.keys():
                raise ValueError(f"Invalid input conditions for {slug}")
        runs = task_runs(task)
        if len({run["trial"] for run in runs}) != len(runs):
            raise ValueError(f"Duplicate trial for {slug}")
        for run in runs:
            graded = run.get("graded_rubrics", task["rubrics"])
            ids = {r["id"] for r in graded}
            if len(ids) != len(graded) or [r["number"] for r in graded] != list(range(1, len(graded) + 1)):
                raise ValueError(f"Invalid criterion order or repeated criterion in trial for {slug}")
            if run["status"] in {"Recorded", "Setup failed"}:
                if {"rows", "evidence", "graded_rubrics", "reverification"} & run.keys():
                    raise ValueError(f"Unexpected grading data on a recording for {slug}")
            elif run["rows"].keys() - ids or (run["status"] == "Graded" and run["rows"].keys() != ids):
                raise ValueError(f"Instruction-only verdicts differ from the rubric for {slug}")


def task_runs(task):
    if "instruction_run" not in task:
        return []
    if task.get("aggregation"):
        return [task["instruction_run"], *task.get("prior_instruction_runs", []), *task.get("reference_runs", [])]
    return [*task.get("prior_instruction_runs", []), task["instruction_run"], *task.get("reference_runs", [])]


def run_condition(run, index):
    return run.get("condition") or (f"instruction-only-{index}" if index else "instruction-only")


def render_outputs(files, directory, condition):
    if not files:
        return ""
    items = []
    for item in files:
        name = escape(item["name"])
        href = directory + "outputs/" + file_url(item["name"])
        preview = f' <a href="{href}" aria-label="View {name}">View PDF</a>' if item["name"].lower().endswith(".pdf") else ""
        if item["name"].lower().endswith(".mp4"):
            preview = f' <a href="{href}" aria-label="Play {name}">Play video</a>'
        items.append(f'<li><a href="{href}" download aria-label="Download {name}">{name}</a>'
                     f'<span class="section-meta">{file_size(item["bytes"])}</span>{preview}</li>')
    return (f'<section class="run-outputs" id="outputs-{condition}" aria-labelledby="outputs-title-{condition}">'
            f'<h4 id="outputs-title-{condition}">Output files</h4><ul>{"".join(items)}</ul></section>')


def render_agent_runs(task, prefix, inline):
    if "instruction_run" not in task:
        return ""
    runs = task_runs(task)
    articles = "".join(render_instruction_run(task, run, index, prefix, inline) for index, run in enumerate(runs))
    dialog = evidence_dialog() if any(run.get("evidence") for run in runs) else ""
    return f'''<section id="agent-run" class="task-section" aria-labelledby="agent-run-title">
            <div class="section-heading"><h2 id="agent-run-title">Agent run</h2></div>
            {articles}{dialog}
          </section>'''


EVIDENCE_TYPES = {"screenshots": "Screenshots", "tools": "Tool calls and results",
                  "environment": "Live environment records"}


def evidence_group(item):
    """Group the displayed evidence by what the reader can inspect, retaining its recorded origin."""
    if item.get("python_check"):
        return "tools"
    if item["kind"] == "analysis":
        return "screenshots" if item.get("file") and "record" not in item else "tools"
    return item["kind"]


def evidence_links(ids, evidence, number, namespace):
    links = []
    for kind, title in EVIDENCE_TYPES.items():
        refs = [ref for ref in ids if evidence_group(evidence[ref]) == kind]
        if refs:
            links.append(f'<li><button type="button" class="evidence-link" aria-haspopup="dialog" '
                         f'data-evidence-ids="{escape(" ".join(namespace + ref for ref in refs))}" data-criterion="{number}" '
                         f'data-kind="{kind}">{title} ({len(refs)})</button></li>')
    return '<ul class="run-citations">' + "".join(links) + '</ul>'


def evidence_code(value):
    text = value if isinstance(value, str) else json.dumps(value, indent=2, ensure_ascii=False)
    # Character references preserve the recorded line endings in HTML as well as in the popup.
    encoded = escape(text).replace("\r", "&#13;").replace("\n", "&#10;")
    return '<pre tabindex="0"><code>' + encoded + '</code></pre>'


def evidence_template(ref, item, directory, namespace):
    label = escape(item["label"])
    blocks = []
    origin = item["source"]
    if origin in {"archived_file_check", "archive_analysis"}:
        blocks.append('<p class="evidence-meta">Verifier checked saved run artifacts after the run.</p>')
    elif item.get("python_check"):
        blocks.append('<p class="evidence-meta">Verifier ran this check in the live environment.</p>')
    if item.get("inspection"):
        check = item["inspection"]
        args = json.dumps(check["view"])
        if check["page"] != 1:
            args += f', page={check["page"]}'
        blocks.append('<p class="inspection-call">Verifier check <code>inspect_view(' + escape(args) + ')</code></p>')
    if item.get("explanation"):
        explanation = item["explanation"]
        blocks.append('<dl class="record-explanation"><dt>Purpose</dt><dd>' + escape(explanation["purpose"])
                      + '</dd><dt>Observed result</dt><dd>' + escape(explanation["result"]) + '</dd></dl>')
        if example := explanation.get("example"):
            blocks.append('<details class="inspection-example"><summary>' + escape(example["title"])
                          + '</summary><p>' + escape(example["instruction"]) + '</p>' + evidence_code(example["code"])
                          + '<h5>Example output</h5>' + evidence_code(example["output"]) + '</details>')
    if check := item.get("python_check"):
        if not item.get("explanation"):
            blocks.append('<h5>Purpose</h5><p>' + escape(check["purpose"]) + '</p>')
        blocks.append('<h5>Verifier tool call · run_python_check</h5>' + evidence_code(check["code"]))
        if check.get("tables"):
            blocks.append('<h5>Requested tables</h5>' + evidence_code(check["tables"]))
        if item.get("file"):
            src = directory + file_url(item["file"])
            blocks.append(f'<a href="{src}"><img src="{src}" alt="Comparison image returned by {label}"></a>')
            blocks.append('<details><summary>Tool result</summary>' + evidence_code(item["record"]) + '</details>')
        else:
            blocks.append('<h5>Tool result</h5>' + evidence_code(item["record"]))
    elif item.get("availability"):
        blocks.append('<p>' + escape(item["availability"]) + '</p>')
    elif item.get("file"):
        src = directory + file_url(item["file"])
        if item.get("cropped"):
            label += " · cropped"
        blocks.append(f'<a href="{src}" aria-label="Open {label} at full size"><img src="{src}" alt="{label}"></a>')
        if item["kind"] == "analysis" and "record" in item:
            blocks.append('<h5>Tool result</h5>' + evidence_code(item["record"]))
    elif item["kind"] == "tools" and isinstance(item["record"], dict) and "tool_calls" in item["record"]:
        step = item["record"]
        blocks.append('<p class="evidence-meta">' + escape(" · ".join(filter(None, [step.get("timestamp"), step.get("status")]))) + '</p>')
        for call in step["tool_calls"]:
            blocks.append('<h5>Tool call · ' + escape(call["function_name"]) + '</h5>')
            args = call["arguments"]
            if isinstance(args, dict) and isinstance(args.get("command"), str):
                blocks.append(evidence_code(args["command"]))
                options = {k: v for k, v in args.items() if k != "command"}
                if options:
                    blocks.append(evidence_code(options))
            else:
                blocks.append(evidence_code(args))
            blocks.append('<p class="evidence-meta">' + escape(call["tool_call_id"]) + '</p>')
        for result in step["results"]:
            blocks.append('<h5>Tool result</h5>' + evidence_code(result.get("text", result)))
            if "call_id" in result:
                blocks.append('<p class="evidence-meta">' + escape(result["call_id"]) + '</p>')
    else:
        title = {"environment": "Original inspection result", "analysis": "Tool result", "tools": "Original tool record"}[item["kind"]]
        blocks.append(f'<h5>{title}</h5>')
        blocks.append(evidence_code(item["record"]))
    reference = f'<p class="evidence-meta">{escape(ref)}</p>'
    if item["kind"] == "screenshots" and origin in {"archive_analysis", "manual_audit"}:
        reference = ""
    return (f'<template id="evidence-{namespace}{escape(ref)}"><section class="evidence-record"><h4>{label}</h4>'
            f'{reference}{"".join(blocks)}</section></template>')


def evidence_dialog():
    return ('<dialog class="run-evidence" aria-labelledby="evidence-heading">'
            '<div class="clip-toolbar"><h3 id="evidence-heading">Evidence</h3><form method="dialog">'
            '<button class="button" autofocus>Close</button></form></div><div class="evidence-body"></div></dialog>')


def render_solver_metrics(run):
    missing = "Not recorded"
    solver = run.get("solver", "Pi")
    verifier = f"Codex · {run['judge_model']}" if run.get("judge_model") else missing
    if run.get("judge_effort") and run.get("judge_model"):
        verifier += f" · {run['judge_effort']}"
    runtime = missing
    if run.get("runtime_seconds") is not None:
        minutes, seconds = divmod(run["runtime_seconds"], 60)
        hours, minutes = divmod(minutes, 60)
        runtime = f"{hours}:{minutes:02}:{seconds:02}"
    fields = [
        ("Solver", f"{solver} · {run['model']} · {run['thinking']}", ""),
        ("Verifier", verifier, ""),
        ("Runtime", runtime, "Solver execution time"),
    ]
    for label, key, hint in (
        ("Cached Input Tokens", "cached_input_tokens", "Solver input tokens counted by Harbor as cache reads or writes"),
        ("Input Tokens", "input_tokens", "All solver input tokens, including cached input"),
        ("Total Tokens", "total_tokens", "All solver input and output tokens"),
    ):
        value = run.get(key)
        fields.append((label, f"{value:,}" if value is not None else missing, hint))
    cost = run.get("cost_usd")
    fields.append(("Costs ($)", f"${cost:,.2f}" if cost is not None else missing, f"Solver cost reported by {solver}, in USD"))
    rows = []
    for label, value, hint in fields:
        title = f' title="{escape(hint)}"' if hint else ""
        rows.append(f"<div><dt{title}>{label}</dt><dd>{escape(value)}</dd></div>")
    return '<dl class="run-metrics">' + "".join(rows) + "</dl>"


def render_recording_review(run, scored):
    review = run["recording_review"]
    ratings = [item["rating"] for item in review["rows"].values()]
    return (f'<div class="run-comparison"><p><strong>Harbor score · {sum(scored)} / {len(scored)} '
            f'({run["harbor"]["score"]:.2f}%)</strong><br>{escape(run["harbor_note"])} '
            f'The binary reward was {run["harbor"]["reward"]:g}.</p>'
            f'<p><strong>Recording review · {ratings.count(1)} passed · {ratings.count(0)} failed · '
            f'{ratings.count(None)} unresolved</strong><br>The second judge ({escape(review["model"])} · '
            f'{escape(review["reasoning_effort"])}) inspected {review["reviewed_steps"]} steps and '
            f'{review["image_references"]} image references from the recovered recording of this run. '
            'It had no access to the desktop or submitted files. This review has no aggregate score.</p></div>')


def render_instruction_run(task, run, index, prefix, inline):
    condition = run_condition(run, index)
    namespace = f"run-{index}-" if index else ""
    directory = prefix + f'assets/agent-runs/{task["slug"]}/{run["trial"]}/'
    rows = []
    historical = "graded_rubrics" in run
    recording = run.get("recording_review")
    evidence_heading = "Recording review" if recording else "Evidence"
    reason_heading = "Harbor assessment" if recording else "Reason"
    graded = run.get("graded_rubrics", task["rubrics"]) if "rows" in run else []
    workflow = task.get("workflow") if not historical and graded else None
    show_weights = bool(task.get("weights_path")) and (not historical or bool(run.get("reverification", {}).get("weighted_score")))
    weight_heading = '<th scope="col" class="weight-column">Weight</th>' if show_weights else ""
    result_prefix = f"{condition}-result-"
    for rubric in graded:
        key, number = rubric["id"], rubric["number"]
        record = run["rows"].get(key, {})
        score = record.get("score")
        evidence = run["evidence"]
        assessment = recording["rows"][key] if recording else record
        ids = [ref for ref in assessment.get("observations", [])
               if key not in evidence[ref].get("hidden_for_criteria", [])]
        reason = record.get("reason", "")
        # Keep the original verdict text in the JSON download. Render named references for readers.
        reason = re.sub(r'(?<=\.)\s+obs_\w+(?:,\s*obs_\w+)*\.$', '', reason)
        reason = re.sub(r'\bobs_\w+\b', lambda m: evidence.get(m[0], {}).get("label", m[0]), reason)
        if not reason:
            reason = "Awaiting a verifier verdict." if not record else "No reason recorded."
        refs = evidence_links(ids, evidence, number, namespace) if ids else (
            "No evidence cited yet." if not record else "No evidence cited.")
        if recording:
            label = {1: "Pass", 0: "Fail", None: "Unresolved"}[assessment["rating"]]
            explanation = re.sub(r'\bobs_\w+\b', lambda m: evidence.get(m[0], {}).get("label", m[0]), assessment["reason"])
            refs = f'<strong>{label}</strong><p>{escape(explanation)}</p>{refs}'
        value = "null" if score is None else str(score)
        carried = ' <small>(Original verdict retained.)</small>' if record.get("origin") == "carried_forward" else ""
        review_note = record.get("review_note")
        note = f'<p><strong>Review note</strong> {escape(review_note)}</p>' if review_note else ""
        reference = f'{number:02}' if historical else f'<a href="#rubric-{number}">{number:02}</a>'
        label = f'<small>{escape(rubric["label"])}</small> <br>' if "label" in rubric else ""
        weight_cell = (f'<td data-label="Weight" class="weight-column" title="{escape(rubric["importance"])}">'
                       f'{rubric["weight"]}</td>') if show_weights else ""
        anchor = f' id="{result_prefix}{number}"' if workflow else ""
        rows.append(f'<tr{anchor} data-rubric-id="{escape(key)}"><th scope="row">{reference}</th>'
                    f'<td>{label}{inline(rubric["criterion"])}</td>{weight_cell}<td data-label="Score"><strong>{value}</strong></td>'
                    f'<td data-label="{reason_heading}">{escape(reason)}{carried}{note}</td>'
                    f'<td data-label="{evidence_heading}">{refs}</td></tr>')
    scored = [r["score"] for r in run.get("rows", {}).values() if r["score"] is not None]
    total = len(rows)
    status = (f'{sum(scored)} / {total}' if len(scored) == total else
              f'{len(scored)} / {total} criteria scored · null = no score recorded')
    if run["status"] == "Partially graded":
        status = f"{sum(scored)} passed · {len(scored) - sum(scored)} failed · {total - len(scored)} unresolved"
    archive_link = ""
    review_info = ""
    if run.get("harbor_exception"):
        review_info = '<p>Harbor returned no aggregate reward because the verifier left a criterion unresolved.</p>'
    review = run.get("reverification")
    if review:
        status = f"{sum(scored)} / {total}"
        if len(scored) < total:
            status += f" · {total - len(scored)} unresolved"
        elif review.get("manual_audit"):
            status += f" ({100 * sum(scored) / total:.2f}%)"
            if label := review.get("label", "After manual review"):
                status += f" · {escape(label)}"
        label = "archived verification" if (historical and review.get("weighted_score")) or review.get("display_checklist_sha256") else "revised verification"
        review_info = f'<p><a class="text-link" href="{directory}{file_url(review["results"])}" download>Download {label} (ZIP)</a></p>'
        if review.get("summary"):
            review_info += f'<p>{escape(review["summary"])}</p>'
        if review.get("preview"):
            review_info += (f'<p><a class="text-link" href="{directory}{file_url(review["preview"])}">'
                            'Watch the review render of the saved project</a></p>')
    if archive := run.get("archive"):
        captured = archive.get("snapshot_at")
        label = "Download public run snapshot" if captured else "Download public run results"
        if review:
            label = "Download original run snapshot" if captured else "Download original run results"
        note = f"<br>Snapshot taken {escape(captured)}." if captured else ""
        archive_link = (f'<p><a class="text-link" href="{escape(archive["url"], quote=True)}">'
                        f'{label} (ZIP · {file_size(archive["bytes"])})</a>{note}</p>')
    if run.get("run_instruction"):
        review_info += (f'<p><a class="text-link" href="{directory}{file_url(run["run_instruction"])}">'
                        'Read the task instruction used for this run</a></p>')
    heading = f"Run-{index} ({escape(run['model'])} w {escape(run['thinking'])})"
    if run.get("attempt") and task.get("show_run_identifiers", True):
        heading += f' · Attempt {escape(run["attempt"])} · Job {escape(run["job"].split("_")[-1])}'
    if run.get("condition"):
        heading = f"{CONDITIONS[condition]} ({escape(run['model'])} w {escape(run['thinking'])})"
        if run["status"] == "Setup failed":
            review_info += "<p>Environment setup failed before solver execution. No score was recorded.</p>"
        elif run.get("graded_rubrics"):
            review_info += f'<p><a class="text-link" href="{directory}checklist.json">Checklist used for this run ({len(graded)} criteria)</a></p>'
    elif historical:
        heading += " · earlier rubric"
        if run.get("graded_checklist"):
            if task.get("show_run_identifiers", True):
                heading += f' · Job {escape(run["job"].split("_")[-1])}'
            review_info += (f'<p><a class="text-link" href="{directory}{file_url(run["graded_checklist"])}">'
                            f'Earlier checklist ({len(graded)} criteria)</a></p>')
    elif task.get("reference_runs"):
        heading += " · Task instruction only"
    outputs = render_outputs(run.get("output_files", []), directory, condition)
    preview = ""
    if movie := run.get("showcase"):
        fallback = (f'<source src="{directory}{file_url(movie["webm"])}" type="video/webm">'
                    if movie.get("webm") else "")
        preview = (f'<video class="run-film" controls playsinline preload="none" aria-label="Film submitted by the agent" '
                   f'poster="{directory}{file_url(movie["poster"])}">'
                   f'<source src="{directory}outputs/{file_url(movie["movie"])}" type="video/mp4">{fallback}</video>')
    if recording:
        heading = f'{escape(run["solver"])} · Task instruction only · Job {escape(run["job"].split("_")[-1])}'
        status = "Criterion results"
        review_info += render_recording_review(run, scored)
    if review and review.get("components"):
        method = task["aggregation"]
        result = component_score(method, graded, run["rows"])
        if any(review[k] != v for k, v in result.items()):
            raise ValueError(f"Stale score for {run['trial']}")
        heading = (f'Job {escape(run["job"].split("_")[-1])} · {escape(run["model"])} · '
                   f'Reviewed score {result["percent"]:.2f} / 100')
        breakdown = []
        for key, stats in result["components"].items():
            spec = method["components"][key]
            if method.get("method") == "pass_rate":
                breakdown.append(f'<li>{escape(spec["title"])} · {stats["passed"]} / {stats["count"]} passed</li>')
                continue
            weighted = (f' · {stats["earned"]} / {stats["possible"]} weighted'
                        if "weights" in spec else "")
            breakdown.append(f'<li><strong>{escape(spec["title"])} · {stats["contribution"]:.2f} / '
                             f'{spec["points"]}</strong> · {stats["passed"]} / {stats["count"]} passed{weighted}</li>')
        if method.get("method") == "pass_rate":
            breakdown.append(f'<li><strong>Total · {sum(scored)} / {total} passed · {result["percent"]:.2f}%</strong></li>')
        review_info = f'<div class="prose"><ul>{"".join(breakdown)}</ul></div>' + review_info + outputs + preview
        outputs = preview = ""
        status = f"Criterion results · {sum(scored)} / {total} passed"
    links = workflow_links(workflow, result_prefix) if workflow and task.get("show_workflow_navigation", True) else ""
    table = (f'<h4>{status}</h4>{links}'
            '<div class="rubric-table-wrapper" role="region" aria-label="Agent run scores" tabindex="0">'
            f'<table class="rubric-table run-results"><caption class="sr-only">{heading} results</caption>'
            f'<thead><tr><th scope="col">#</th><th scope="col">Outcome criterion</th>{weight_heading}<th scope="col">Score</th>'
            f'<th scope="col">{reason_heading}</th><th scope="col">{evidence_heading}</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>') if rows else ""
    return (f'<article class="agent-run instruction-run" id="run-{condition}"><details><summary>{heading}</summary>'
            f'{render_solver_metrics(run)}{archive_link}{review_info}{table}'
            f'{outputs}{preview}</details></article>'
            + "".join(evidence_template(ref, item, directory, namespace) for ref, item in run.get("evidence", {}).items()))
