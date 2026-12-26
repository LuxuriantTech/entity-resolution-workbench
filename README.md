# Entity Resolution Workbench

[Try the interactive synthetic demo](https://ardianmehaj.dev/projects/entity-resolution-workbench/) · [Historical prepared walkthrough and local preview](docs/interactive-demo/README.md) · [Contact me](mailto:mehajardian@gmail.com)

Compare two synthetic supplier catalogues, inspect field similarities and keep ambiguous pairs in a review queue.

## Try the synthetic example

For the local browser demo, use Linux with `/proc`, Python 3.12.14 and uv. The launcher reads process details from `/proc` to identify the workbench server. The matcher runs on the Python standard library. The first setup also installs the pinned tools for testing and type checking.

From this checkout:

```sh
uv sync --frozen
.venv/bin/python scripts/workbench_control.py start --port 8765
```

Open the loopback URL printed by the launcher. Prepare the bundled synthetic catalogues, run the matcher and open Needs review. Each pair exposes both records, component similarities and decision reasons. MATCH, REVIEW and NO_MATCH are valid outcomes; REVIEW preserves uncertainty. Similarities are not probabilities.

The public demo is a separate, simplified JavaScript calculation in the browser. It compares one edited pair using name-token overlap, exact normalized brand and SKU comparisons, and relative price similarity. Its bounded threshold helps explain the displayed score; neither the score nor the threshold is a probability, and the demo does not call or reproduce this Python matcher. It omits catalogue-level candidate competition, blocking and review decisions. The [historical prepared walkthrough](docs/interactive-demo/README.md) remains available as a separate, non-recalculating local page. In this Python workbench, `REVIEW` is a deterministic engine outcome for an ambiguous pair; a separate session-local human annotation can record a review choice without changing that outcome.

Stop the server when finished:

```sh
.venv/bin/python scripts/workbench_control.py stop
```

## What this public release contains

This release is based on a public source snapshot of the local project. The local workbench now preserves existing annotations when a request is invalid and rejects malformed review submissions. [`PUBLIC_AMENDMENTS.json`](PUBLIC_AMENDMENTS.json) records the changes to the original snapshot.

`SOURCE_MANIFEST.json` identifies the original snapshot. `PUBLIC_RELEASE_SCOPE.json` lists the original tests and omitted checks.

The full `pytest` command also needs local Google Chrome available as `google-chrome` or `google-chrome-stable` for the narrow-render tests. The matcher and local workbench demo do not need Chrome.

```sh
uv run --frozen pytest -q
uv run --frozen ruff format --check .
uv run --frozen ruff check .
uv run --frozen mypy src
# Before a commit, with gitleaks installed:
gitleaks protect --staged --redact --verbose
```

The [CI workflow](.github/workflows/ci.yml) runs the public tests, Ruff and mypy on GitHub. Check the [Actions run](https://github.com/LuxuriantTech/entity-resolution-workbench/actions) for the commit you review; a local result does not establish a hosted CI result.

Initial local check on 2026-09-23 (public commit `51c95528`): `uv run --frozen pytest -q` returned 199 passed; the Ruff format and lint commands above passed, and `uv run --frozen mypy src` found no issues in 18 source files. The first hosted check for that commit timed out after five seconds waiting for Chrome's initial `Target.getTargets` response. A separate [cold-start diagnostic job](https://github.com/LuxuriantTech/entity-resolution-workbench/actions/runs/35801835842/job/106993702096) observed that response after 9.820 seconds.

The public test helper now allows 30 seconds for only the first `Target.getTargets` response. Other commands retain a five-second deadline that unsolicited events cannot reset. Four regression cases cover the timeout behavior. No matcher, synthetic input, private holdout or application runtime was changed for this CI amendment. A separate local check on 2026-09-23 returned 203 passed in 17.10 seconds; Ruff format checked 39 files, Ruff lint passed, and mypy found no issues in 18 source files. These checks verify the distributed test selection, not matching precision or business accuracy.

## Limits

The sample is synthetic and the thresholds are project-specific. A session annotation does not change the deterministic matching engine or establish business accuracy.

The browser server is designed for a local machine. Do not expose it directly on the Internet. The recruiter preview is a separate static explanation with recorded synthetic results.

## My role

I use AI extensively to build these projects. I understand and review the code, and I am still learning to write it independently.
