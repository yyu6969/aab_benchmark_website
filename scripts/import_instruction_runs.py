"""Import available instruction-only Harbor trials for reviewed tasks; latest retry wins."""
import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

from build import ROOT, SOURCE, parse_tasks
from import_agent_runs import TASKS, import_outputs
from run_evidence import observation


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def action_records(trajectory):
    for step in trajectory["steps"]:
        for call in step.get("tool_calls", []):
            action = {"step": step["step_id"], "tool": call["function_name"],
                      "status": step.get("extra", {}).get("execution", {}).get("status")}
            args = call.get("arguments", {})
            for key in ("coordinate", "pixels"):
                if key in args:
                    action[key] = args[key]
            yield action


def solver_metrics(result):
    """Read solver execution time and Pi usage from Harbor's trial result."""
    metrics = {}
    execution = result.get("agent_execution") or {}
    if execution.get("finished_at") and execution.get("started_at"):
        start, end = [datetime.fromisoformat(execution[k].replace("Z", "+00:00")) for k in ("started_at", "finished_at")]
        metrics["runtime_seconds"] = round((end - start).total_seconds())
    usage = result.get("agent_result") or {}
    for key, source in (("cached_input_tokens", "n_cache_tokens"), ("input_tokens", "n_input_tokens"), ("cost_usd", "cost_usd")):
        if usage.get(source) is not None:
            metrics[key] = usage[source]
    if usage.get("n_input_tokens") is not None and usage.get("n_output_tokens") is not None:
        metrics["total_tokens"] = usage["n_input_tokens"] + usage["n_output_tokens"]
    return metrics


def import_trial(trial, task, previous=None, *, condition=None):
    config = read(trial / "config.json")
    kwargs = config["agent"].get("kwargs") or {}
    extras = config.get("extra_instruction_paths") or kwargs.get("extra_instruction_paths") or []
    if condition == "transcript":
        matches = len(extras) == 1 and Path(extras[0]).suffix.lower() == ".vtt" and not kwargs.get("reference_video")
    elif condition == "video":
        matches = bool(kwargs.get("reference_video")) and not extras
    else:
        matches = condition is None and not extras and not kwargs.get("reference_video")
    if not matches:
        raise ValueError(f"Input condition mismatch for {trial.name}")
    package = Path(config["task"]["path"])
    instruction = package.joinpath("instruction.md").read_bytes()
    checklist = read(package / "environment/verifier/checklist.json")["items"]
    expected = {row["id"]: row["criterion"] for row in task["rubrics"]}
    actual = {item["id"]: item["criterion"] for item in checklist}
    def scoring_text(rubrics):
        return [(r["id"], r["criterion"], r.get("description")) for r in rubrics]
    historical = condition is not None and scoring_text(task["rubrics"]) != scoring_text(checklist)
    if historical:
        expected = actual
    if expected != actual:
        raise ValueError(f"Published criterion differs from the trial package: {task['slug']}")
    result = read(trial / "result.json") if (trial / "result.json").exists() else {}
    if condition and not result.get("agent_execution") and result.get("environment_setup") and result.get("exception_info"):
        return {"job": trial.parent.name, "trial": trial.name, "condition": condition, "status": "Setup failed",
                "model": config["agent"]["model_name"], "thinking": kwargs["thinking_level"],
                "instruction_sha256": hashlib.sha256(instruction).hexdigest()}
    rt = read(trial / "agent/pi_runtime.json")
    verifier = trial / "verifier"
    judge = read(verifier / "live-judge.json") if (verifier / "live-judge.json").exists() else {}
    instruction_hash = hashlib.sha256(instruction).hexdigest()
    if judge and judge["instruction_sha256"] != instruction_hash:
        raise ValueError(f"Judge instruction differs from the trial package: {trial}")
    items = judge.get("items", [])
    if len({i["id"] for i in items}) != len(items) or not {i["id"] for i in items} <= expected.keys():
        raise ValueError(f"Unknown or duplicate verdict: {trial.name}")
    if judge.get("decided") and len(items) != len(expected):
        raise ValueError(f"Incomplete final judge report: {trial.name}")
    run = {"job": trial.parent.name, "trial": trial.name, "model": rt["model"], "thinking": rt["requested_thinking_level"],
           "instruction_sha256": instruction_hash, "judge_model": judge.get("model"), "judge_effort": judge.get("reasoning_effort"),
           "status": "Graded" if judge.get("decided") else "No final verdict",
           "rows": {}, "evidence": {}}
    if condition:
        run["condition"] = condition
        if historical:
            run["graded_rubrics"] = [dict(id=r["id"], criterion=r["criterion"], number=n)
                                     for n, r in enumerate(checklist, 1)]
        if items and not judge.get("decided"):
            run["status"] = "Partially graded"
            run["harbor_exception"] = (result.get("exception_info") or {}).get("exception_type")
    for item in items:
        score = item["rating"]
        if score is not None and (type(score) is not int or score not in (0, 1)):
            raise ValueError(f"Invalid binary rating: {item['id']}")
        run["rows"][item["id"]] = {"score": score, "reason": item.get("reason") or "",
                                   "observations": list(dict.fromkeys(item.get("observations", [])))}
    folder = ROOT / "assets/agent-runs" / task["slug"] / trial.name
    folder.mkdir(parents=True, exist_ok=True)
    if instruction.decode().strip() != task["instruction"].strip():
        run["run_instruction"] = "instruction.md"
        (folder / run["run_instruction"]).write_bytes(instruction)
    if result:
        job_result = trial.parent / "result.json"
        if job_result.is_file():
            job = read(job_result)
            if job.get("finished_at") and job.get("started_at") and job.get("n_total_trials") == 1:
                start, end = [datetime.fromisoformat(job[k]) for k in ("started_at", "finished_at")]
                run["job_runtime_seconds"] = int((end - start).total_seconds())
        run.update(solver_metrics(result))
        run["output_files"] = import_outputs(trial, task["slug"], folder)
    trajectory = trial / "agent/trajectory.json"
    actions = {}
    if trajectory.exists() and (result or judge):
        actions = {a["step"]: a for a in action_records(read(trajectory))}
        with (folder / "actions.jsonl").open("w", encoding="utf-8") as stream:
            for a in actions.values():
                stream.write(json.dumps(a, ensure_ascii=False) + "\n")
        run["action_count"] = len(actions)
    needed = {k for item in run["rows"].values() for k in item["observations"]}
    if needed:
        with (verifier / "live-observations.jsonl").open() as stream:
            for line in stream:
                record = json.loads(line)
                key = record["id"]
                if key in needed:
                    run["evidence"][key] = observation(record, verifier, folder)
        if run["evidence"].keys() != needed:
            raise ValueError(f"Missing cited observations for {trial.name}: {needed - run['evidence'].keys()}")
    # Some explanations compare several observations. Keep them only for the same graded evidence.
    if previous and all(previous.get(k) == run[k] for k in ("trial", "instruction_sha256", "rows")):
        old = previous["evidence"]
        fresh = run["evidence"]
        if old.keys() == fresh.keys() and all(old[k]["record_sha256"] == item["record_sha256"] for k, item in fresh.items()):
            for k, item in fresh.items():
                for field in ("explanation", "hidden_for_criteria"):
                    if field in old[k]:
                        item[field] = old[k][field]
    # Each download is a snapshot of one specific published result.
    if previous and previous.get("archive") and all(
            previous.get(k) == run.get(k) for k in
            ("job", "trial", "instruction_sha256", "status", "rows", "action_count", "runtime_seconds")):
        run["archive"] = previous["archive"]
    return run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jobs_dir", type=Path)
    args = parser.parse_args()
    source = ROOT / "instruction-runs.json"
    previous = read(source) if source.exists() else {}
    runs = {slug: run for slug, run in previous.items() if slug not in TASKS.values()}
    tasks = {t["slug"]: t for t in parse_tasks(SOURCE.read_text())}
    for name, slug in TASKS.items():
        if "id" not in tasks[slug]["rubrics"][0]:
            continue
        jobs = sorted(args.jobs_dir.glob(f"{name}_pi_*"))
        if not jobs:
            if slug not in previous:
                continue
            raise ValueError(f"No trial found for {slug}")
        config, = jobs[-1].glob("*/config.json")
        runs[slug] = import_trial(config.parent, tasks[slug], previous.get(slug))
    source.write_text(json.dumps(runs, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
