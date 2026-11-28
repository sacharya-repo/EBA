# Experiment guide

## Profiles

| Profile | Transactions per cell | Seeds | Volatility | Label |
| --- | --- | --- | --- | --- |
| smoke | 100 | 3 | 0, 10, 30% | development_only |
| standard | 1,000 | 10 | 0, 5, 10, 20, 30% | researcher_review_required |
| extended | 5,000 | 20 | those plus 40 and 50% | researcher_review_required |
| ablation | 50 | 2 | 0, 30% | development_only, extra mechanisms |

A cell is one seed at one volatility. Mechanisms share that cell's workload.

## Run

```bash
uv run eba run --profile smoke
uv run eba list-runs
uv run eba reproduce --run-id RUN_ID
```

Smoke is for the pipeline. Cite a standard or extended run only after you have read its `report.md`, `manifest.json`, and scenario outcomes.

## What to inspect first

- S1: all four mechanisms commit a still-valid correction.
- S4 and S4b: M2 reapproves an irrelevant change; M3 commits.
- S9 and S9b: the business rule still permits the correction and M3 reapproves.
- S2 and S3: M0 can commit a business-invalid correction; M3 does not.
- S7: M2 can commit after the race; M3's conditional commit rolls back.
- Volatility 0: unnecessary reapproval is undefined because the denominator is zero. That is expected.

## Sensitivity knobs

Copy a YAML file rather than editing a frozen profile in place. Useful knobs:

- `relevant_change_fraction`
- `relevant_mutation_weights` and `irrelevant_mutation_weights`
- `payload_modification_probability`
- `approval_expired_probability`
- `concurrent_update_probability`
- `ground_truth_expiry_in_authorization`
- `enable_ablations`

`eba validate-config` rejects inverted ranges, duplicate seeds, and weights that do not sum to 1.

## Figures

Data figures are written into the run directory and, with `eba figures`, also under `figures/experiments/<run-id>/`. They use the recorded summary. An empty or all-undefined metric produces an empty-state figure rather than a fabricated series. Conceptual diagrams are written with `uv run eba conceptual-figures`.
