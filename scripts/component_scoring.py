"""Compute scores from binary verdicts within independently normalized components."""


def component_score(aggregation, rubrics, rows):
    components = aggregation["components"]
    if sum(c["points"] for c in components.values()) != 100:
        raise ValueError("Component budgets must sum to 100")
    if {r["component"] for r in rubrics} != components.keys():
        raise ValueError("Missing or unexpected component")
    if {r["id"] for r in rubrics} != rows.keys() or len(rows) != len(rubrics):
        raise ValueError("Expected one verdict per criterion")
    results = {}
    for key, spec in components.items():
        items = [r for r in rubrics if r["component"] == key]
        passed = earned = possible = 0
        for r in items:
            score = rows[r["id"]]["score"]
            weight = spec["weights"][r["importance"]] if "weights" in spec else spec["weight"]
            if type(score) is not int or score not in (0, 1) or r["weight"] != weight or weight <= 0:
                raise ValueError(f"Invalid rating or weight for {r['id']}")
            passed += score
            earned += weight * score
            possible += weight
        results[key] = dict(passed=passed, count=len(items), earned=earned, possible=possible,
                            contribution=spec["points"] * earned / possible)
    return dict(components=results, percent=sum(c["contribution"] for c in results.values()))
