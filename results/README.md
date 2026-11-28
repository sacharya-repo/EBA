# Results

`raw/` contains one immutable directory per run. `processed/` contains regenerated metrics and figure exports. Both are gitignored.

A run directory contains:

- `effective_config.yaml`
- `provenance.json`
- `workload_checksums.json`
- `transactions.csv` and `transactions.parquet`
- `scenario_outcomes.csv`
- `metrics_by_seed.csv`, `metrics_summary.csv`
- `metrics_by_change_class.csv`, `change_class_summary.csv`
- `paired_differences.csv`, `statistics.json`
- `latency_samples.csv`, `latency_benchmark.json`
- `report.md`, `tables/`, `figures/`
- `manifest.json`, `checksums.json`

Smoke manifests use `publication_status: development_only`. Read that field before citing a run.

If this folder has no run yet, data figures are empty-state images until you execute `uv run eba run --profile smoke` or a larger profile.
