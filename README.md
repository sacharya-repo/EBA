# Evidence-Bound Approval Research

Experimental workspace for the study **Evidence-Bound Human Approval for AI Agents in Health Insurance: An Experimental Evaluation of Benefit Record Corrections**.

The target venue is ICEPCI-2027, track Intelligent Computing, Artificial Intelligence, and Data-Driven Informatics. The conference deadline used for planning is 15 December 2026. The internal target is 13 December 2026. Confirm the official call for papers before submission. This repository does not establish that the venue will publish or index the paper.

The software generates synthetic insurance episodes, compares four approval mechanisms, and records reproducible outputs. It does not write the manuscript, invent citations, or decide whether a hypothesis is supported.

## What this workspace will not do

- It does not use real patient, member, employer, or client data.
- It does not call an LLM in the experiment.
- It does not treat simulated rates as clinical or legal evidence.
- It does not mark a literature source as verified until you have read the original publication.
- It does not commit or push from the dashboard.

## Setup

Requirements: macOS on Apple Silicon or another platform with Python 3.12+, [uv](https://docs.astral.sh/uv/), and Git. Docker, external databases, and paid APIs are not required.

```bash
./scripts/bootstrap.sh
```

Equivalent manual setup:

```bash
uv python install 3.12
uv sync --all-groups
uv run eba validate-config
uv run pytest
```

`uv sync --all-groups` installs the experiment stack plus pytest, Ruff, Jupyter, and Streamlit. The core experiment does not import Streamlit.

## Commands

| Command | Behavior | Prerequisite |
| --- | --- | --- |
| `uv run eba validate-config` | Validate every YAML file in `config/`. | Environment installed |
| `uv run eba generate-data --profile smoke` | Write the deterministic workload for that profile. Does not execute mechanisms. | Valid profile |
| `uv run eba run --profile smoke` | New timestamped run. Smoke results are labeled development-only. | Valid profile |
| `uv run eba run --profile standard` | Main profile: 1,000 transactions, 10 seeds, five volatility levels. | Time for the full grid |
| `uv run eba run --profile extended` | Larger grid. Not required for a pipeline check. | Substantially more time |
| `uv run eba analyze --run-id RUN_ID` | Recompute metrics into `results/processed/RUN_ID/` without modifying the raw run. | Completed run |
| `uv run eba figures --run-id RUN_ID` | Export figures outside the immutable run directory. | Completed run |
| `uv run eba report --run-id RUN_ID` | Copy the stored report into `results/processed/`. | Completed run |
| `uv run eba reproduce --run-id RUN_ID` | Rerun from the saved configuration into a new directory and compare decision checksums. | Completed run |
| `uv run eba list-runs` | List raw run manifests. | None |
| `uv run eba conceptual-figures` | Write the two conceptual diagrams under `figures/architecture/`. | Environment installed |

Profiles are `config/smoke.yaml`, `config/standard.yaml`, and `config/extended.yaml`. `config/ablation.yaml` is an optional factor-isolation profile and is development-only.

### Make targets

| Target | Behavior |
| --- | --- |
| `make setup` | Run `scripts/bootstrap.sh`. |
| `make lint` | `ruff check`. |
| `make format` | `ruff format` and `ruff check --fix`. |
| `make test` | `pytest`. |
| `make smoke` | `eba run --profile smoke`. |
| `make experiment` | `eba run --profile $(PROFILE)` (default `standard`). |
| `make analyze` | `eba analyze --run-id $(RUN_ID)`. |
| `make figures` | Conceptual diagrams, plus data figures when `RUN_ID` is set. |
| `make dashboard` | Local Streamlit app. Optional. |
| `make manuscript` | Check for a TeX engine and compile `manuscript/paper.tex` when one exists. |
| `make check` | Lint, format check, tests, and config validation. Does not require LaTeX. |
| `make sync` | Read-only Git status unless `SYNC_COMMIT` or `SYNC_PUSH` is set. See `scripts/sync_git.sh`. |

## Mechanisms

All mechanisms see the same signed approval record and the same workload copy. Differences are which checks they enforce.

| ID | Checks |
| --- | --- |
| M0 conventional | Approved flag only. No expiry and no evidence check. |
| M1 time-bound | Approved flag and expiry. |
| M2 version-bound | Expiry, operation hash, target, policy version, and any tracked record version. |
| M3 dependency-aware | Artifact integrity, reviewer authorization, expiry, target, operation hash, dependency-field hashes, and a conditional SQLite recheck at commit. |

M2 does not ignore irrelevant changes. That cost is part of the comparison. M0 and M1 do not receive artificial failures. Ablations `AB_EXPIRY`, `AB_OPERATION`, `AB_VERSION`, `AB_FIELD`, `AB_ATOMIC`, and `AB_NO_ATOMIC` isolate individual controls. They are off unless `enable_ablations` is true.

## Evidence volatility

Evidence volatility is the probability that a transaction's evidence is mutated between approval and execution. Conditional on a mutation, `relevant_change_fraction` is the probability that the mutation alters a dependency field of the copay correction. Otherwise the mutation changes only a non-dependency field and a record version.

The main profiles set payload modification, approval expiry, and concurrent-update probabilities to zero so the volatility curve is not confounded by those processes. Scenarios S5, S6, and S7 exercise them directly. Change them in a copied YAML file when you want a sensitivity run.

## Ground truth

Business validity asks whether the synthetic rules permit the correction in the execution-time world. Authorization validity asks whether the execution is still inside the human approval: authorized reviewer, intact artifact, same operation and target, and, by default, an unexpired approval. Evidence-hash equality is **not** part of authorization validity. Putting it there would make M3 correct by definition.

`ground_truth_expiry_in_authorization` defaults to true because the approval record contains an expiry. Set it to false in a sensitivity configuration if you want expiry-based rejections to count as false rejections.

Overall execution validity requires both business and authorization validity. A rejection of an irrelevant change while execution remains valid is an unnecessary reapproval. A rejection after relevant evidence changed, while the business rule still permits the correction, is reported separately as a conservative reapproval.

## Metrics

Every rate stores a numerator, a denominator, and a status. A zero denominator is `undefined_zero_denominator` and is not plotted as zero. Definitions are in `src/eba_research/metrics.py` and are copied into each run report.

Seed-level rates are the unit for intervals. Mechanisms are paired on the same seed. Reports label Student t intervals as descriptive. They are not significance claims.

Wall-clock latency is a warmed-up repeated measurement on the current machine. It is stored separately from the deterministic operation counts and is excluded from decision checksums.

## Runs

Each run creates `results/raw/<profile>-<utc timestamp>-<suffix>/` and does not overwrite an existing directory. The directory contains the effective configuration, git and environment provenance, workload checksums, transaction CSV and Parquet, scenario outcomes, metrics, paired differences, a host-specific latency benchmark, figures, LaTeX table fragments, a report, a manifest, and checksums.

Smoke runs are marked `development_only`. Standard and extended runs are marked `researcher_review_required`. Neither label is a license to claim a result in the paper without your own check.

`results/raw/` is gitignored.

## Manuscript

`manuscript/paper.tex` is the only main document. It inputs `manuscript/sections/00_abstract.tex` through `07_conclusion.tex`. `manuscript/llncs.cls` and `manuscript/splncs04.bst` are the unmodified Springer LNCS package, version 2.26 (25 February 2025), from CTAN (`https://ctan.org/pkg/llncs`) under CC BY 4.0. Checksums and the upstream readme are in `manuscript/upstream-llncs/`. Do not edit the class or the style.

The author name in `paper.tex` comes from the imported outline. Affiliation, email, and ORCID are unconfirmed and are left blank. Section files contain writing prompts, not a finished paper. Details of the directory, the empty bibliography, and the Overleaf round trip are in `manuscript/README.md`.

### Edit locally

Edit `manuscript/paper.tex` and the section files. Keep citation keys aligned with `manuscript/references.bib`. A `\figureplaceholder` includes `manuscript/figures/<name>.pdf` when that file exists and otherwise draws a box.

### Zotero and Better BibTeX

Install Zotero and Better BibTeX. Export the collection to `manuscript/references.bib` without renaming keys the manuscript already cites. Record each source in `research/literature_review_matrix.csv` and cite it only after `verification_status` is `verified`. The search steps are in `research/literature_search_strategy.md`. Both the existing bibliography and the imported outline had no entries, so the merge added none.

### Figures and tables

`uv run eba conceptual-figures` writes the two conceptual drawings under `figures/architecture/`. Copy them to `manuscript/figures/approval_timeline.pdf` and `manuscript/figures/eba_architecture.pdf` when they should appear in the paper. `uv run eba figures --run-id <run-id>` and `uv run eba report --run-id <run-id>` write experimental charts and LaTeX fragments inside the run directory. Copy a file into `manuscript/figures/` or `manuscript/tables/` only after you have reviewed that run. Development-only smoke charts stay out of the manuscript.

### Compile locally

Install a TeX distribution, then run `make manuscript` or `cd manuscript && latexmk -pdf paper.tex`. `make manuscript` uses `pdflatex` and `bibtex`. If `pdflatex` is absent it exits 2 and does not produce a PDF. An empty `references.bib` makes BibTeX report that there are no citations.

### Overleaf

`make overleaf-export` checks input paths, labels, and citation keys, compiles when `latexmk` or `pdflatex` is installed, and writes `dist/EBA_Overleaf_Project.zip`. The zip is gitignored. Its root contains `main.tex`, which is a copy of `paper.tex`, plus the section files, the LNCS class and style, `references.bib`, and the manuscript figures and tables. Upload that zip. On Overleaf, set the main document to `main.tex` and the compiler to pdfLaTeX.

To bring Overleaf edits back, copy `main.tex` onto `manuscript/paper.tex` and copy `sections/`, `references.bib`, `figures/`, and `tables/` onto the same paths under `manuscript/`. Leave the vendored class and style in place unless you have checked that a replacement is still unmodified LNCS 2.26. Do not commit Overleaf build files.

### GitHub

Commit manuscript changes in this repository. `scripts/sync_git.sh` prints status, commits only when `SYNC_COMMIT=1` and `SYNC_MESSAGE` are set, and pushes only when `SYNC_PUSH=1` and a remote exists. Do not force-push. If `git remote -v` is empty, there is no remote to update. After an Overleaf session, copy the files back, review the diff, and commit. Overleaf does not replace this Git history.

## Tests

```bash
uv run pytest
```

Scenario expectations live in `tests/scenarios/expected_outcomes.yaml`.

## Repository status

Initialize or use Git locally. `scripts/sync_git.sh` prints status. It commits only when `SYNC_COMMIT=1` and `SYNC_MESSAGE` are set, and it pushes only when `SYNC_PUSH=1`.

## License

Code in this repository is MIT. See `LICENSE`. The vendored LNCS class remains under its upstream CC BY 4.0 license. You will choose the license for the manuscript text when you write it.
