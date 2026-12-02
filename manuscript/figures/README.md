# Manuscript figures

This directory is what the manuscript and the Overleaf export include.

`paper.tex` looks for `figures/<name>.pdf` through `\figureplaceholder`. A missing file compiles as a labeled box. That box is intentional until you copy a figure you have reviewed.

| Placeholder name | What to place here |
| --- | --- |
| `approval_timeline.pdf` | Conceptual drawing. The generator writes `figures/architecture/temporal_invalidation.pdf`. |
| `eba_architecture.pdf` | Conceptual drawing. The generator writes `figures/architecture/eba_architecture.pdf`. |
| `invalid_execution.pdf` | Reviewed experimental chart. The generator writes `volatility_invalid_execution.pdf` inside the run directory. Absent on purpose. |
| `reapproval.pdf` | Reviewed experimental chart. The generator writes `reapproval_burden.pdf` inside the run directory. Absent on purpose. |
| `valid_completion.pdf` | Empty result placeholder. Do not add a chart before review. |
| `validation_overhead.pdf` | Empty result placeholder. Do not add a latency chart before review. |

Other generator products (`volatility_valid_completion.pdf`, `change_class_sensitivity.pdf`, `validation_latency.pdf`) stay out of this directory until you decide to add a figure and a caption.

Do not copy charts from a `development_only` smoke run into this directory.

Regenerate the conceptual drawings with:

```bash
uv run eba conceptual-figures
```

Then copy the PDFs onto the placeholder names above if you want the manuscript to show them. The export script also copies `figures/architecture/temporal_invalidation.pdf` and `figures/architecture/eba_architecture.pdf` into the Overleaf archive under the placeholder names when this directory does not already contain them.
