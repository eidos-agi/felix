# Felix CI, ARP publication, and OKFlify consumer findings

Updated: 2026-08-07

This is the running evidence log requested for the three tasks. It is intentionally untracked and is not part of Felix PR #2.

## Task 1 — Felix CI

### Verified CI reading

- PR #2 run 37: <https://github.com/eidos-agi/felix/actions/runs/31184980529>. The `docs` job passed in about five seconds. Python 3.11 and 3.12 both exposed the same two cleanup-test failures; fail-fast cancelled the remaining matrix work.
- Main run 36 at `0bc4282`: <https://github.com/eidos-agi/felix/actions/runs/31121272389>. The `docs` job failed because `pip install okflify==0.1.5` returned `No matching distribution found for okflify==0.1.5`; the docs build did not run. The three independent test jobs were cancelled without executing steps during the Actions incident.
- Run 36's apparent 23-minute duration was not a 23-minute OKFlify install. The job was queued/bookkept outside the runner; its runner log spans `17:05:01` through `17:05:04`, and the failing pip step spans about one second.
- Therefore the 0.1.5 pin was the direct docs failure. PR #2's published 0.1.6 pin fixed the docs job and the later run exposed an independent pre-existing test defect. Strictly, docs did not gate tests: the workflow has no `needs: docs`, so run 36's test cancellation was platform-level rather than caused by the docs failure.

### Pristine-main reproduction and root cause

- Throwaway worktree at exact `origin/main` commit `0bc42828afbc765ead76214f7fed1b53dedac559` passes both focused tests in the Mac's ambient Python.
- That ambient Python already contains PyYAML 6.0.3.
- A clean throwaway virtualenv installed from pristine main reports `PyYAML: MISSING` and reproduces the GitHub result exactly: two failures.
- Root cause: `felix.core._cleanup_manifest()` imports `yaml` to parse `plugin.yaml`, but `pyproject.toml` declares no runtime dependencies. The broad exception handler silently returns an empty manifest when PyYAML is absent, so the canonical folder and `draft` folder get different fallback slugs and are never grouped as duplicate installs. `cleanup_apply()` then cannot find the generated item ID.
- This is an undeclared installed-package assumption, not a HOME-directory or filesystem-case-sensitivity issue.
- Small correct fix: declare PyYAML as a Felix runtime dependency in its own branch and PR against `main`. PR #2 remains unchanged.

### Isolated fix

- Draft PR: <https://github.com/eidos-agi/felix/pull/3>
- Branch: `agent/declare-pyyaml-dependency`
- Commit: `1e21cefb0fc343e64a908b671760e5c8e6775b8d`
- Exact code change: `dependencies = ["PyYAML>=6.0,<7"]` in `pyproject.toml`.
- Clean-environment verification after the change: PyYAML 6.0.3 installed from project metadata, all 46 tests passed, Ruff passed, and `git diff --check` passed.
- GitHub run <https://github.com/eidos-agi/felix/actions/runs/31186640869> confirms all three Python jobs pass on 3.11, 3.12, and 3.13. Its docs job still fails on the inherited main-branch `okflify==0.1.5` pin (`from versions: 0.1.6`), which is exactly the independent defect fixed by PR #2.

## Task 2 — `aic-holdings/arp-architecture`

- Created private repository: <https://github.com/aic-holdings/arp-architecture>
- Added `origin` as `git@github.com:aic-holdings/arp-architecture.git`.
- Made exactly one Git push: `agent/fix-installed-okflify-command` to the same remote branch name. No local `main` or other local branch was pushed, and nothing was force-pushed.
- A new repository needs a base branch for a PR. After the feature push uploaded its ancestry, created remote `main` directly through GitHub at parent commit `131993350d29805325505cf244860bfdf858cbf2` and set it as default. This did not push the local `main` ref.
- Draft PR 3: <https://github.com/aic-holdings/arp-architecture/pull/1>
- PR head is exactly existing commit `81efca06c59f16b9535e3a1545f7f258c8e54868`; diff is one insertion and one deletion in `README.md`.
- Remote branches are exactly `main` and `agent/fix-installed-okflify-command`.

## Task 3 — six unpinned OKFlify consumers

Read-only inventory complete. No consumer files were changed.

All actual renderers should use a build/docs-only dependency file rather than adding OKFlify to an unrelated application runtime. Proposed common file where noted:

```text
# requirements-docs.txt
okflify==0.1.6
```

| Consumer | Current surface | Minimum viable pin for a clean checkout |
|---|---|---|
| `greenmark-boxes` | `package.json` runs bare `okflify` twice; repo is Node-first and has no Python dependency manifest. `.venv/` is already ignored. | Add root `requirements-docs.txt`; add an `okf:setup` npm script that creates `.venv` and installs that file; make `okf` call `.venv/bin/okflify`; make duplicate `render:okf` delegate to `npm run okf`. README should say `npm run okf:setup && npm run okf`. Do **not** put `okflify` in npm dependencies: npm cannot install a PyPI package. The Python tool is build-time only; Railway runtime consumes checked-in HTML. |
| `northstar-job-scheduler` | Two README locations invoke bare `okflify`; repo has no Python or Node dependency manifest because its production files are plain Node `.mjs` plus Docker. | Add root `requirements-docs.txt`, add `.venv/` to `.gitignore`, and document `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements-docs.txt`, then `.venv/bin/okflify docs/okf --open` in both README locations. Keep it out of the production Docker image. |
| `arp-projects` | `okf/README.md` invokes bare `okflify`; the only Python manifest is nested `arparp/pyproject.toml` for the separate `arparp` CLI. | Add root `requirements-docs.txt`, add `.venv/` to `.gitignore`, and use a root `.venv/bin/okflify okf` command in `okf/README.md`. Do not add it to `arparp` runtime dependencies. |
| `emf` | README records a bare `okflify examples` verification; repo has no package/dependency manifest. | Add root `requirements-docs.txt`, add `.venv/` to `.gitignore`, add the three-step venv/install/render snippet, and change the verification provenance to say `okflify 0.1.6`. This is docs tooling, not an EMF runtime dependency. |
| `eidos-ios-app-builder` docs | Draft PR command correctly targets `docs/emf`, but says only “if okflify is available”; repo has no dependency manifest or `.gitignore`. | Add root `requirements-docs.txt` plus a minimal `.gitignore` containing `.venv/`; replace the availability assumption with the venv/install step and `.venv/bin/okflify docs/emf -o /tmp/eidos-ios-emf.html`. Keep this separate from the existing command-correction PR if preserving that PR's one-line scope matters. |
| SE cockpit note | `notes/northstar-job-scheduler-okf.md` duplicates Northstar's bare command but owns no bundle. | Do not add an OKFlify dependency to the cockpit. Replace the bare command with a pointer to the Northstar checkout's repo-owned `requirements-docs.txt` setup and `.venv/bin/okflify` command. The version has one canonical pin in Northstar rather than a second cockpit pin that can drift. |

### Greenmark-specific answer

`package.json` can orchestrate the renderer but cannot own its Python dependency. The minimal robust split is:

1. `requirements-docs.txt` owns `okflify==0.1.6`.
2. `npm run okf:setup` owns creation/hydration of the already-ignored `.venv`.
3. `npm run okf` invokes `.venv/bin/okflify` for both checked-in HTML outputs.
4. `render:okf` delegates to `npm run okf` instead of copying the command.

This avoids an ambient globally installed CLI, does not pretend PyPI packages are npm dependencies, and leaves OKFlify out of the deployed Node runtime.
