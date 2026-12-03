"""Import completed Harbor transcript and video trials with their recorded checklists."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from build import ROOT, SOURCE, parse_tasks
from import_agent_runs import TASKS
from import_instruction_runs import import_trial, read
from package_run_results import write_public_zip


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive_trial(trial, run, slug, package, reference, archive):
    job = trial.parent
    with TemporaryDirectory() as temporary:
        snapshot = Path(temporary) / "source.zip"
        paths = [job / name for name in ("config.json", "lock.json", "result.json", "job.log")]
        paths.extend(trial / name for name in (
            "config.json", "lock.json", "result.json", "trial.log", "agent/pi_runtime.json",
            "agent/pi_stderr.txt", "agent/trajectory.json", "verifier/live-judge.json", "verifier/live-observations.jsonl"))
        for name in ("traj.jsonl", "summary.json"):
            paths.extend((trial / "verifier/gym").rglob(name))
        with ZipFile(snapshot, "w") as z:
            for path in paths:
                if path.is_file():
                    z.write(path, path.relative_to(job.parent))
        write_public_zip(snapshot, archive, run, slug)
    prefix = f"{job.name}/{trial.name}/"
    brief = (package / "instruction.md").read_bytes()
    assert digest(brief) == run["instruction_sha256"]
    with ZipFile(archive, "a", ZIP_DEFLATED) as z:
        if prefix + "instruction.md" not in z.namelist():
            z.writestr(prefix + "instruction.md", brief)
        z.write(package / "environment/verifier/checklist.json", prefix + "verifier/checklist.json")
        z.writestr(prefix + "reference-input.json", json.dumps({"condition": run["condition"], "file": reference.name}))
    with ZipFile(archive) as z:
        assert z.testzip() is None
        if "rows" in run:
            verdict = json.loads(z.read(prefix + "verifier/live-judge.json"))
            assert {r["id"]: r["rating"] for r in verdict["items"]} == {k:v["score"] for k,v in run["rows"].items()}


def explain_records(run, baseline):
    known_purposes = {e["inspection"]["view"]: e["explanation"]["purpose"]
                      for e in baseline.get("evidence", {}).values() if e.get("inspection") and e.get("explanation")}
    evidence = run.get("evidence", {})
    for ref, item in evidence.items():
        if item["kind"] == "screenshots" or item.get("explanation") or item.get("availability"):
            continue
        if inspection := item.get("inspection"):
            view = inspection["view"]
            purpose = known_purposes.get(view, f"Inspect the {view.replace('_', ' ')} records in the task environment.")
        elif item.get("python_check"):
            purpose = item["python_check"]["purpose"]
        else:
            purpose = f"Check the recorded solver action and its response at {item['label'].split(' · ')[0].lower()}."
        sentences = []
        for row in run["rows"].values():
            if ref in row["observations"]:
                for sentence in re.split(r"(?<=[.!?])\s+", row["reason"]):
                    if ref in re.findall(r"\bobs_\w+", sentence):
                        sentences.append(sentence)
        if sentences:
            # A sentence citing several observations retains every citation so it is not attributed to one record.
            sentence = min(sentences, key=lambda s: (len(set(re.findall(r"\bobs_\w+", s))), len(s)))
            observed = re.sub(r"\bobs_\w+", lambda m: evidence.get(m[0], {}).get("label", m[0]), sentence)
            item["explanation"] = {"purpose": purpose, "result": observed}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jobs", type=Path, help="Harbor agent_run_v1 folder")
    parser.add_argument("archives", type=Path)
    parser.add_argument("--release-url", required=True)
    args = parser.parse_args()
    args.archives.mkdir(parents=True, exist_ok=True)
    manifest = ROOT / "reference-runs.json"
    previous = read(manifest) if manifest.exists() else {}
    baseline = read(ROOT / "instruction-runs.json")
    by_slug = {t["slug"]: t for t in parse_tasks(SOURCE.read_text())}
    updated = {}
    for key, slug in TASKS.items():
        for condition in ("transcript", "video"):
            trials = sorted((args.jobs / f"task_instructions_w_{condition}s").glob(f"{key}_pi_*/*/result.json"))
            if not trials:
                continue
            trial = trials[-1].parent
            old = next((r for r in previous.get(slug, []) if r["condition"] == condition), None)
            run = import_trial(trial, by_slug[slug], old, condition=condition)
            cfg = read(trial / "config.json")
            kwargs = cfg["agent"]["kwargs"]
            reference = Path((cfg.get("extra_instruction_paths") or kwargs["extra_instruction_paths"])[0]
                             if condition == "transcript" else kwargs["reference_video"])
            package = Path(cfg["task"]["path"])
            folder = ROOT / "assets/agent-runs" / slug / trial.name
            if "graded_rubrics" in run:
                (folder / "checklist.json").write_bytes((package / "environment/verifier/checklist.json").read_bytes())
            explain_records(run, baseline[slug])
            archive = args.archives / (run["job"] + ".zip")
            archive_trial(trial, run, slug, package, reference, archive)
            run["archive"] = {"url": args.release_url.rstrip("/") + "/" + archive.name,
                              "bytes": archive.stat().st_size, "sha256": digest(archive.read_bytes())}
            updated.setdefault(slug, []).append(run)
            print(slug, condition, run["status"], len(run.get("rows", {})), flush=True)
    for slug, old_runs in previous.items():
        conditions = {r["condition"] for r in updated.get(slug, [])}
        if any(r["condition"] not in conditions for r in old_runs):
            raise ValueError(f"Missing source for a published condition on {slug}")
    manifest.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
