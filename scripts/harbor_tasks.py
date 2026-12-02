"""Read the instruction and outcome checklist supplied by each Harbor export."""

import json
import re


def load_harbor_tasks(root, existing):
    directory = root / "harbor-tasks"
    entries = json.loads((directory / "catalog.json").read_text(encoding="utf-8"))
    slugs = {task["slug"] for task in existing}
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
        rubrics = []
        markdown = [f"# {entry['title']}", "## Task instruction", instruction, "## Outcome rubric"]
        for index, item in enumerate(items, 1):
            source = f"Workflow node {item['source']['node_id']}"
            rubrics.append({"number": index, "id": item["id"], "criterion": item["criterion"],
                            "description": item["description"], "source": source})
            markdown.extend([f"### {index}. {item['criterion']}", item["description"], source])
        tasks.append({**entry, "id": number, "summary": entry["title"], "instruction": instruction,
                      "rubrics": rubrics, "materials": [], "markdown": "\n\n".join(markdown) + "\n",
                      "checklist_path": f"data/{slug}/checklist.json"})
    return tasks
