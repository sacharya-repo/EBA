"""End-to-end run snapshot and configuration validation."""

from __future__ import annotations

import json

from eba_research.experiment_runner import load_config, run_experiment, validate_all_configs
from eba_research.provenance import project_root


def test_all_shipped_configs_validate() -> None:
    paths = validate_all_configs()
    names = {path.name for path in paths}
    assert {"smoke.yaml", "standard.yaml", "extended.yaml", "ablation.yaml"} <= names


def test_run_snapshot_is_reproducible_and_labeled(tmp_path) -> None:
    config = load_config(project_root() / "config" / "smoke.yaml").with_updates(
        n_transactions=6,
        seeds=[1101, 1102],
        volatility_levels=[0.0, 0.3],
        latency_warmup=0,
        latency_measurements=2,
        profile="smoke",
        development_only=True,
    )
    first = run_experiment(config, tmp_path)
    second = run_experiment(config, tmp_path)
    assert first != second
    original = json.loads((first / "manifest.json").read_text(encoding="utf-8"))
    repeated = json.loads((second / "manifest.json").read_text(encoding="utf-8"))
    assert original["publication_status"] == "development_only"
    assert original["decision_logical_sha256"] == repeated["decision_logical_sha256"]
    assert original["workload_checksums"] == repeated["workload_checksums"]
    for required in (
        "effective_config.yaml",
        "provenance.json",
        "transactions.csv",
        "transactions.parquet",
        "metrics_summary.csv",
        "scenario_outcomes.csv",
        "statistics.json",
        "latency_benchmark.json",
        "report.md",
        "checksums.json",
    ):
        assert (first / required).is_file()
    assert "not a claim of statistical significance" in (first / "statistics.json").read_text(
        encoding="utf-8"
    )
    assert "development result" in (first / "report.md").read_text(encoding="utf-8").lower()
    figure = first / "figures" / "volatility_invalid_execution.pdf"
    assert figure.is_file() and figure.stat().st_size > 0
