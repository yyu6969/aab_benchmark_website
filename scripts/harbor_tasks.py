"""Read the instruction and outcome checklist supplied by each Harbor export."""

import hashlib
import json
import re

from rubric_clips import clip_file, playback_interval
from workflow_order import workflow_items


def load_rubric_weights(path, instruction, checklist):
    """Verify the standalone binary weight map against the assignment and workflow order."""
    data = json.loads(path.read_bytes())
    canonical = json.dumps(checklist, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    if (data["instruction_sha256"] != hashlib.sha256(instruction.strip().encode()).hexdigest()
            or data["checklist_digest"] != hashlib.sha256(canonical.encode()).hexdigest()):
        raise ValueError(f"Weight file belongs to another assignment: {path}")
    if [r["id"] for r in data["items"]] != [r["id"] for r in checklist["items"]]:
        raise ValueError(f"Weight IDs must match the entire ordered checklist: {path}")
    levels = {"Core": 4, "Important": 2, "Supporting": 1}
    for row in data["items"]:
        if type(row["weight"]) is not int or levels.get(row["importance"]) != row["weight"]:
            raise ValueError(f"Invalid weight for {row['id']}")
    return {row["id"]: row for row in data["items"]}


def load_harbor_tasks(root, existing):
    directory = root / "harbor-tasks"
    entries = json.loads((directory / "catalog.json").read_text(encoding="utf-8"))
    slugs = {task["slug"] for task in existing}
    previous = [entry["previous_slug"] for entry in entries if "previous_slug" in entry]
    if (len(set(previous)) != len(previous) or set(previous) & (slugs | {e["slug"] for e in entries})
            or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) for value in previous)):
        raise ValueError("Invalid or conflicting previous task URL")
    tasks = []
    for number, entry in enumerate(entries, len(existing) + 1):
        slug = entry["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in slugs:
            raise ValueError(f"Invalid or duplicate Harbor task slug: {slug}")
        slugs.add(slug)
        instruction = (directory / slug / "instruction.md").read_text(encoding="utf-8").strip()
        checklist = json.loads((directory / slug / "checklist.json").read_text(encoding="utf-8"))
        items = checklist["items"]
        if not instruction or not items or len({item["id"] for item in items}) != len(items):
            raise ValueError(f"Missing instruction or missing or duplicate criteria in {slug}")
        criterion_only = entry.get("criterion_only", False)
        if criterion_only and any(not item["criterion"].strip() or
                                  {"subject", "description", "evidence"} & item.keys() for item in items):
            raise ValueError(f"Expected a single self-contained criterion per item in {slug}")
        workflow = checklist.get("workflow")
        if workflow or "workflow_tree_sha256" in entry:
            ordered = workflow_items(checklist, entry["workflow_tree_sha256"])
            if items != ordered:
                raise ValueError(f"Checklist order differs from the workflow tree for {slug}")
            stages = {s["node_id"]: s for s in workflow["stages"]}
        evidence = json.loads((directory / slug / "evidence.json").read_text(encoding="utf-8"))
        if evidence["criteria"].keys() != {item["id"] for item in items}:
            raise ValueError(f"Evidence must match the exported criterion IDs for {slug}")
        rubrics = []
        markdown = [f"# {entry['title']}", "## Task instruction", instruction, "## Outcome rubric"]
        aggregation = checklist.get("aggregation")
        weight_file = directory / slug / "rubric_weights.json"
        weights = load_rubric_weights(weight_file, instruction, checklist) if weight_file.is_file() else {}
        if weights and (aggregation or checklist.get("scoring") != "binary"):
            raise ValueError(f"Expected a binary task with a separate weight map for {slug}")
        if aggregation:
            markdown.extend([aggregation["rule"], aggregation["note"]])
        if workflow and entry.get("show_workflow_navigation", True):
            markdown.append(workflow["order"])
        show_stages = workflow and entry.get("show_workflow_labels", True)
        for index, item in enumerate(items, 1):
            detail = evidence["criteria"][item["id"]]
            sources, clips = detail["sources"], detail["clips"]
            names = [src["name"] for src in sources]
            if not names or len(names) != len(set(names)):
                raise ValueError(f"Missing or repeated source for {slug} #{index}")
            for src in sources:
                if src["name"] == "instruction.md":
                    if not src["highlight"] or instruction.count(src["highlight"]) != 1:
                        raise ValueError(f"Ambiguous instruction passage for {slug} #{index}")
                elif not src["note"] or (src["name"] == "Demonstration" and not clips):
                    raise ValueError(f"Missing evidence for {slug} #{index}")
            if len({clip["file"] for clip in clips}) != len(clips):
                raise ValueError(f"Repeated evidence clip for {slug} #{index}")
            for clip in clips:
                clip_file(slug, clip)
                clip["playback_start_sec"], clip["playback_end_sec"] = playback_interval(
                    clip, evidence["duration_seconds"])
            source = ", ".join(names)
            rubric = {"number": index, "id": item["id"], "criterion": item["criterion"]}
            if not criterion_only:
                rubric["description"] = item["description"]
            rubric.update(source=names[0], sources=sources, clips=clips)
            rubrics.append(rubric)
            if workflow:
                node = stages[item["workflow_node"]]
                rubric.update(workflow_node=node["node_id"], node_path=node["node_path"],
                              component=item["component"])
            if show_stages:
                stage = f'{node["node_path"][0] + 1:02} {node["title"]}'
                if index == 1 or items[index-2]["workflow_node"] != node["node_id"]:
                    markdown.append(f"## {stage}")
                rubric["label"] = stage
            if aggregation:
                spec = aggregation["components"][item["component"]]
                rubric.update({k: item[k] for k in ("component", "group", "weight", "original_id")})
                if "importance" in item:
                    rubric["importance"] = item["importance"]
                level = f'{item["importance"]} · ' if "importance" in item else ""
                label = f'{spec["title"]} · {item["id"]}'
                rubric["label"] = f'{stage} · {label}' if show_stages else f'{label} · {item["group"]}'
                if aggregation.get("method") != "pass_rate":
                    rubric["label"] += f' · {level}Weight {item["weight"]}'
                markdown.append(f'**{rubric["label"]}**')
            markdown.append(f"### {index}. {item['criterion']}")
            if weights:
                weight = weights[item["id"]]
                rubric.update(weight=weight["weight"], importance=weight["importance"])
                markdown.append(f'**Weight {weight["weight"]} · {weight["importance"]}**')
            if not criterion_only:
                markdown.append(item["description"])
            if checklist["schema_version"] == "binary_outcome_checklist":
                rubric["scoring"] = item["scoring"]
                if not criterion_only:
                    rubric["evidence"] = item["evidence"]
                    if item["evidence"]:
                        markdown.extend(["**Reviewer guidance**", *item["evidence"]])
            markdown.append(source)
            for clip in clips:
                markdown.append(f'[{clip["label"]}](https://yyu6969.github.io/aab_benchmark_website/{clip["file"]}?context=2)')
        tasks.append({**entry, "id": number, "summary": entry["title"], "instruction": instruction,
                      "rubrics": rubrics, "materials": list(evidence["materials"].values()),
                      "recording": {"filename": evidence["recording"], "duration_seconds": evidence["duration_seconds"]}, "markdown": "\n\n".join(markdown) + "\n",
                      "checklist_path": f"data/{slug}/checklist.json"})
        if weights:
            tasks[-1]["weights_path"] = f"data/{slug}/{weight_file.name}"
        if aggregation:
            tasks[-1]["aggregation"] = aggregation
        if workflow:
            tasks[-1]["workflow"] = workflow
        if "requirements_coverage" in evidence:
            tasks[-1]["requirements_coverage"] = evidence["requirements_coverage"]
        if (directory / slug / "process-checks.json").is_file():
            tasks[-1]["process_checks_path"] = f"data/{slug}/process-checks.json"
    return tasks
