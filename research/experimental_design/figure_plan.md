# Figure and table plan

Status: provisional, pending co-author reconciliation. Placeholders only. No experimental numbers are invented. Smoke-run charts stay out of the manuscript, as they do today.

## Design figures, safe to draw before a run

These illustrate the draft. They are not results.

| Placeholder | What it may show | What it must not show |
| --- | --- | --- |
| `figures/s0_clocks` | October 10, the October 1 VT start, two TT recordings, t_a, and t_e on separate axes | A measured rate |
| `figures/s0_as_of` | Two stored coverage rows and which one `as_of` returns at billing time and at t_e | A claim that a real payer stored those rows |
| `tables/mechanism_checks` | M0–M4 and which checks each one is specified to perform | An outcome column |
| `tables/scenario_catalogue` | The draft-S identifiers and the three ground-truth labels from the specification | A mechanism's observed decision |

The existing conceptual drawings `figures/architecture/temporal_invalidation.pdf` and `figures/architecture/eba_architecture.pdf` remain the copay-study diagrams. This plan does not replace them.

## Result figures, empty until a reviewed run

The manuscript placeholders `invalid_execution` and `reapproval` stay boxes. Additional boxes, if added later, would be:

- invalid executions by mechanism on the draft catalogue
- unnecessary reapproval on draft-S2, draft-S9, and draft-S11
- business-invalid commits on draft-S3, draft-S7, draft-S8, and draft-S10

Cells in those tables are dashes until a run is inspected. M4's business-invalid cell, if the baseline is implemented as specified, is reported with the by-construction note in `evaluation_metrics.md`, not as a performance finding.

## Manuscript

`manuscript/` is not edited by this plan. Captions are not written.
