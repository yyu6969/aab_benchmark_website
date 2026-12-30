"""Keep a reviewed checklist in the order of its source workflow tree."""
from html import escape


def workflow_items(checklist, tree_sha256):
    """Resolve each stage's task and visual IDs against the current checklist."""
    workflow = checklist.get("workflow", {})
    if (not tree_sha256 or workflow.get("tree_sha256") != tree_sha256
            or workflow.get("workflow_id") != checklist["task_id"]):
        raise ValueError("Missing workflow or unexpected source tree")
    items = {item["id"]: item for item in checklist["items"]}
    if len(items) != len(checklist["items"]):
        raise ValueError("Duplicate criterion ID")
    ordered = []
    nodes = set()
    last_step = -1
    for index, stage in enumerate(workflow["stages"]):
        node = stage["node_id"]
        if not node or node in nodes or stage["node_path"] != [index]:
            raise ValueError(f"Invalid workflow node or path at {node}")
        if stage["start_step"] != last_step + 1 or stage["end_step"] < stage["start_step"]:
            raise ValueError(f"Steps out of order at {node}")
        last_step = stage["end_step"]
        nodes.add(node)
        for component in ("task", "visual"):
            for key in stage[component]:
                item = items.pop(key, None)
                if item is None:
                    raise ValueError(f"Unknown or repeated workflow criterion {key}")
                if item["component"] != component or item["workflow_node"] != node:
                    raise ValueError(f"Incorrect workflow placement for {key}")
                ordered.append(item)
    if items:
        raise ValueError(f"Criteria without a workflow node: {sorted(items)}")
    return ordered


def workflow_links(workflow, target):
    links = []
    start = 1
    for stage in workflow["stages"]:
        count = len(stage["task"]) + len(stage["visual"])
        if count:
            span = f"{start:02}–{start+count-1:02}" if count > 1 else f"{start:02}"
            links.append(f'<a class="text-link" href="#{target}{start}">'
                         f'{escape(stage["title"])} {span}</a>')
            start += count
    return '<p>' + ' · '.join(links) + '</p>'
