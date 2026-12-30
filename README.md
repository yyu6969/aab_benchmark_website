# AAB Benchmark task website

A static website for the tasks in `new_10_tasks.md` and `harbor-tasks/`, inspired by the typography and task-page structure of [TimelineBench](https://timelinebench.tensortest.com/tasks/klug-brand-story).

The site groups 27 tasks into nine occupational domains. Search by task key (for example, `FIN-002`), domain, title, instruction, rubric or material. Each permanent task page includes the complete instruction, outcome criteria with sources and any available video clips, and links to applicable support materials. The site also includes light and dark themes, copy controls, Markdown and JSON downloads, responsive layouts, and print styles.

`task-keys.json` maps each permanent page slug to the benchmark's `task_key` and `occupational_domain` from the v1 and v2 task maps. Add the corresponding entry when publishing a task. The catalog, task navigation and downloads use the same ordering by domain and key. The original numeric IDs remain available for matching source materials.

Support materials have dedicated preview pages and original-file downloads. PDFs open in the browser, Word documents have text previews that show tracked insertions and deletions, the style guide is rendered as Markdown, and audio and video have native playback controls. DWG files download for opening in a compatible CAD application.

Small originals and full-length 540p MP4 and WebM video previews are included in `assets/materials/` and copied into the published site. Original video files use the repository's `support-materials-v1` and `v2-task-materials-20261203` GitHub releases to accommodate GitHub's file-size limits. `support-materials.json` maps the published support-file paths to their pages and files, with original file sizes and SHA-256 checksums. Do not substitute a compressed preview for an original task input.

## Publish on GitHub Pages

FIN-023 links directly to the three original YouTube tutorials on modeling, returns and valuation. Each other task page includes an inline player for the full tutorial, its measured duration, an MP4 download, and a link to the original YouTube video below the open-source software name. The `source_url` in `tutorial-videos.json` comes from the “Video URL” column of the benchmark video workbook. The player streams the MP4 at `url` from the repository’s `tutorial-videos-v1` or `tutorial-videos-v2` release.

The public copies of the ten `reference_guidance.md` files are in `assets/tutorial-guidance/`, named by task slug. The Salesforce guide redacts the account-recovery answer.

1. Push the project to a GitHub repository on `main` or `master`.
2. In **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source.
3. Open **Actions → Deploy task website to GitHub Pages** and run the workflow, or push a commit to trigger it.

The workflow builds and validates the site, then publishes `docs/`. The site works at both `https://USERNAME.github.io/REPOSITORY/` and a custom domain because all internal URLs are relative.

You can also publish the checked-in `docs/` folder using **Deploy from a branch**, selecting your branch and `/docs`. In that case, disable the included Actions workflow to avoid two deployment methods, and run the build locally before committing content updates.

## Edit and preview

Python 3.9 or newer is sufficient. No package installation or frontend build tools are required.

```sh
# After editing the source Markdown or the assets:
python3 scripts/build.py
python3 scripts/check.py

# Serve the website locally:
python3 -m http.server 8000 --directory docs
```

Open `http://localhost:8000`. Individual pages can also be opened directly from `docs/`; search and theme controls work without a server.

The original ten tasks have reviewed rubrics. The seventeen additional Harbor task pages show the reviewed outcome checklists. Their Source cells show the instruction passages and supporting materials cited during rubric completion. The video links use the intervals retained by the clip review. Hover or focus a video timestamp to preview its clip, or select it to open the player. The downloadable checklist retains the complete scoring descriptions. Outcomes with demonstration evidence link to playable excerpts. An explicitly assigned delivery requirement can cite the instruction alone. Hover, focus or tap an instruction source to read the highlighted passage together with the surrounding sentences or list items. Each Source cell lists the instruction and each supporting file cited for the criterion or its scoring description. The instruction popup highlights one selected passage in Markdown context. Each supporting filename links directly to its material. The instruction source’s `highlight` field identifies the selected passage. In the public JSON, `sources[].references` records the passages, locations, scope, and provenance. The singular `source` retains the primary review citation. The older Survey review was supplemented by inspecting the published questionnaire. `rubric-evidence.json` records the reviewed criterion IDs, scoring descriptions, citations, and original video times. Short WebM excerpts in `assets/rubric-clips/` are shared by criteria that cite the same interval. Playback adds up to two seconds on each side for human review. A human-reviewed excerpt may start inside a catalog segment or span adjacent segments. Its `source_segment_ids` identify every intersecting segment. The displayed timestamps and the `start_sec` and `end_sec` fields identify the verified evidence. The public task JSON also includes `playback_start_sec` and `playback_end_sec` for the longer excerpt. To regenerate the excerpts from the full tutorials, run `python3 scripts/rubric_clips.py /path/to/tutorials` with FFmpeg and ffprobe installed, then rebuild the site.

## Agent runs

FIN-023 publishes only Attempt A from job 11715446. The catalog setting `show_scoring_guide: false` keeps scoring details in the downloads and removes the expandable guides from the page. The checklist and reviewed results share stage links in the order of the source workflow tree. The catalog pins the original tree digest. The checklist retains the original topic in `group` and records the stage in `workflow_node` and the activity in `workflow_leaf`. The reviewed ZIP includes `workflow-order.csv` with the original and current numbers, stable criterion IDs and placements in the workflow tree. The two preservation checks come first. The committee conclusions and three workbook deliveries close the review. The original verifier awarded 59/83. An offline assistant review reversed the decisions for current items 3, 10, 44 and 74. Clarifying items 11, 15, 77 and 80 preserved the result of 55/83 (66.27%). Items 81, 82 and 83 assess the three editable ODS submissions in instruction order. Items 67 and 30 cover the market and maintenance handoffs. The comparison using the previous weights is 170/270 (62.96%). The public run ZIP includes the recorded command events, solver messages, original results and three submitted workbooks. Original Harbor results retain their recorded numbering.

ART-026 displays job 11717261 first. Its catalog setting `show_scoring_guide: false` removes the expandable scoring guides from the page while preserving them in the downloads. Every criterion counts once. The submission passed 39 of 40 task requirements and 22 of 38 visual quality criteria. Its reviewed score is 100 × (39 + 22) / (40 + 38) = 78.21 out of 100.

The ART-026 checklist follows the eight top-level nodes of the source workflow tree. Each stage lists task requirements first, followed by visual quality criteria in their reviewed order. The checklist stores each criterion ID under one stage and keeps the original editorial group separately. The catalog pins the source tree digest. Build and publication checks reject missing or repeated IDs, mismatched stages, incorrect traversal order and out-of-sync run results. When editing the checklist, use `workflow_items` in `scripts/workflow_order.py` to arrange the rows before publishing. Keep the original verifier and earlier trials in their recorded order.

The review reverses the original pass on V5-S01. The initial visual review passed 30 criteria. The published review overrides eight passes (VQ15, VQ17, VQ05, VQ18, VQ21, VQ06, VQ20 and CAM03). The revised verification ZIP includes the original Harbor results, initial visual decisions, overrides, project views and film frames. The two requested components retain six shared source IDs. Each corresponding visual ID starts with an extra VQ- prefix. The original film and project are separate downloads. Job 11687112 remains available with its earlier instruction, 30 criteria and reviewed score of 22/30.

Task pages show the task-instruction run. The first ten tasks also show available transcript and video trials in separate expandable sections. These trials use their recorded checklist, with a download when the scoring text differs from the current rubric. A setup failure has no score. A partial verdict lists unresolved criteria separately. The reference trial manifest is `reference-runs.json`. All ten pages include scores. The CAD page shows two trials on the same 91 criteria. Run-0 is the regraded Gemini 3.8 Flash submission and Run-1 is the GPT-6.2 Astra submission. Each includes its own verdicts, evidence, DWG and PDF. Earlier trials are listed chronologically in `prior-instruction-runs.json`. Each table follows the published outcome order and uses the criterion ID to join the RewardKit + Codex verdict, reason, and cited observations. A score of 1 means full credit, 0 means no credit, and null means no individual score was recorded. The Evidence column groups screenshots, tool calls and results, and live environment records. Tool calls and results include solver actions and verifier checks. Live environment records show captured application or file state. Each verifier check identifies whether it inspected the live environment or saved artifacts. Each group opens a dialog. Each reviewed check has a purpose and observed result alongside its original record. Live checks show the named inspection or the Python code Codex ran and the result it returned. Text records appear as code and retain the original observation ID. Clinical and classroom frames use reviewed crops. Credential values, unrelated roster identifiers, and full bank account numbers are redacted in public evidence.

Run metrics come from the recorded Harbor trial. Runtime measures solver execution. Input Tokens includes Cached Input Tokens (Harbor counts cache reads and cache writes). Total Tokens adds solver output to input. Costs shows the reported solver cost in USD, rounded to cents, when available.

Each original Pi instruction-run ZIP on GitHub Releases opens directly. It includes public Harbor job and trial metadata, recorded token usage, every solver step and Gym event, final verifier results when available, reviewed tool and live environment evidence, published screenshots, and published deliverables. Each ZIP documents its redactions. The complete source folders remain private. An in-progress download is labeled with its snapshot time. Archive sizes and SHA-256 digests are recorded in `instruction-runs.json`. To regenerate downloads from private job-folder ZIP snapshots, run `python3 scripts/package_run_results.py PRIVATE_SNAPSHOT_DIR PUBLIC_OUTPUT_DIR --release-url RELEASE_DOWNLOAD_BASE_URL` and upload the resulting public ZIPs. Use separate directories for the snapshots and public downloads.

Refresh the instruction-only results from the Harbor jobs directory with `python3 scripts/import_instruction_runs.py /path/to/agent_run_v1/task_instructions`, then run the build and check commands. Add a purpose and observed result to the explanation field for newly cited text records when reviewing them for deployment. Reimport keeps those descriptions when the trial, verdicts and cited records still match. Importing reviewed screenshot crops requires Pillow. The static site build uses only the Python standard library.

The fifteen v2 instruction-only trial archives are published in the `v2-instruction-runs-20261203` release. The task page and ZIP use the task’s purpose-based slug from `harbor-tasks/catalog.json`. The catalog’s `previous_slug` keeps older page links working. Each ZIP includes the assigned instruction, scored checklist, original verifier verdicts, and collected deliverables under their recorded run identifiers. The task page reports any unresolved criterion separately.

An **Output files** subsection links the deliverables Harbor collected for that specific trial. The importer selects the approved guest paths from its artifact manifest and records a SHA-256 hash for each download. Runs without collected deliverables omit the subsection.
The Google Classroom gradebook is excluded from the public downloads.

## Files

| Path | Purpose |
| --- | --- |
| `new_10_tasks.md` | Reviewed collection of ten tasks, including instructions, rubrics, and material paths |
| `harbor-tasks/` | Catalog metadata, exported instructions, reviewed checklists, and criterion evidence for additional tasks |
| `task-keys.json` | Public task keys and occupational domains by page slug |
| `scripts/build.py` | Dependency-free site generator; edit summaries, categories, or slugs here |
| `assets/` | Original site styles, browser scripts, icon, and self-hosted fonts |
| `assets/materials/` | Original small support files and browser-compatible video previews |
| `support-materials.json` | Support-file mapping, original checksums, preview paths, and original-video release links |
| `docs/` | Generated website ready to publish |
| `docs/data/` | Original source, individual task Markdown, and structured JSON downloads |
| `.github/workflows/pages.yml` | GitHub Pages build and deployment |

The generator normalizes Markdown export escaping and whitespace for display, while preserving task wording, file paths, and all rubric rows. The original source is included unchanged as a download. There are no analytics, accounts, or backend services. Original-video download links point to GitHub Releases.

Geist fonts are distributed under the SIL Open Font License; see `assets/fonts/LICENSE`.
