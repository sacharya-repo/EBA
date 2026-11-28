"""Run an experiment once and store an immutable snapshot."""

from __future__ import annotations

import json
import time
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

from eba_research.approval_mechanisms import decide, get_spec
from eba_research.execution_gate import execute_case
from eba_research.metrics import METRIC_DEFINITIONS, compute_metrics
from eba_research.models import RESULT_COLUMNS, ExperimentConfig
from eba_research.provenance import (
    environment_snapshot,
    git_state,
    logical_decision_hash,
    project_root,
    sha256_file,
)
from eba_research.scenario_generator import (
    SCENARIO_IDS,
    build_scenario,
    build_scenario_suite,
    generate_workload,
    workload_checksum,
)
from eba_research.statistics import paired_differences, rate_intervals
from eba_research.transaction_engine import TransactionEngine
from eba_research.visualization import (
    plot_change_class,
    plot_latency,
    plot_metric_lines,
    plot_reapproval,
    write_latex_table,
)


def load_config(path: Path) -> ExperimentConfig:
    import os

    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    override = os.environ.get("EBA_HMAC_KEY")
    if override:
        data["hmac_key"] = override
    return ExperimentConfig.model_validate(data)


def profile_path(profile: str, root: Path | None = None) -> Path:
    return (root or project_root()) / "config" / f"{profile}.yaml"


def validate_all_configs(root: Path | None = None) -> list[Path]:
    base = root or project_root()
    paths = sorted((base / "config").glob("*.yaml"))
    if not paths:
        raise FileNotFoundError("no experiment configuration files were found")
    for path in paths:
        load_config(path)
    return paths


def _write_yaml(path: Path, payload: dict[str, Any]) -> None:
    path.write_text(yaml.safe_dump(payload, sort_keys=False), encoding="utf-8")


def _write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _new_run_dir(config: ExperimentConfig, output_root: Path) -> tuple[str, Path]:
    output_root.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    for _ in range(5):
        run_id = f"{config.profile}-{stamp}-{uuid.uuid4().hex[:8]}"
        run_dir = output_root / run_id
        if not run_dir.exists():
            run_dir.mkdir(parents=True)
            return run_id, run_dir
    raise RuntimeError("could not allocate a unique run directory")


def _publication_status(config: ExperimentConfig) -> str:
    if config.development_only:
        return "development_only"
    return "researcher_review_required"


def run_latency_benchmark(config: ExperimentConfig) -> pd.DataFrame:
    scenario_ids = ("S1", "S2", "S4", "S7")
    cases = {scenario_id: build_scenario(scenario_id, config) for scenario_id in scenario_ids}
    rows: list[dict[str, Any]] = []
    for mechanism in config.active_mechanisms():
        spec = get_spec(mechanism)
        for scenario_id, case in cases.items():
            for _ in range(config.latency_warmup):
                execute_case(mechanism, case, config)
            for index in range(config.latency_measurements):
                started = time.perf_counter_ns()
                decision = decide(spec, case, config)
                validated = time.perf_counter_ns()
                if decision.allow:
                    engine = TransactionEngine()
                    try:
                        engine.load_case(case)
                        engine.commit(case, spec.commit_mode)
                    finally:
                        engine.close()
                finished = time.perf_counter_ns()
                rows.append(
                    {
                        "mechanism": mechanism,
                        "scenario_id": scenario_id,
                        "repetition": index,
                        "validation_ns": validated - started,
                        "end_to_end_ns": finished - started,
                        "warmup_excluded": True,
                    }
                )
    return pd.DataFrame.from_records(rows)


def _benchmark_summary(samples: pd.DataFrame) -> dict[str, Any]:
    summary: dict[str, Any] = {"paths": {}, "overhead_vs_m0_s1_end_to_end_median": {}}
    if samples.empty:
        return summary
    for (mechanism, scenario_id), group in samples.groupby(["mechanism", "scenario_id"]):
        validation = group["validation_ns"].to_numpy()
        end_to_end = group["end_to_end_ns"].to_numpy()
        summary["paths"][f"{mechanism}:{scenario_id}"] = {
            "n": int(len(group)),
            "validation_ns_median": float(pd.Series(validation).median()),
            "validation_ns_p95": float(pd.Series(validation).quantile(0.95)),
            "end_to_end_ns_median": float(pd.Series(end_to_end).median()),
            "end_to_end_ns_p95": float(pd.Series(end_to_end).quantile(0.95)),
        }
    baseline = summary["paths"].get("M0:S1", {}).get("end_to_end_ns_median")
    if baseline:
        for mechanism in sorted({name.split(":")[0] for name in summary["paths"]}):
            current = summary["paths"].get(f"{mechanism}:S1", {}).get("end_to_end_ns_median")
            summary["overhead_vs_m0_s1_end_to_end_median"][mechanism] = (
                None if current is None else current / baseline
            )
    summary["note"] = (
        "Wall-clock measurements from one machine after warm-up. "
        "They are not deterministic simulation output and are excluded from "
        "reproduction checksums of decisions."
    )
    return summary


def _write_report(
    path: Path,
    *,
    run_id: str,
    config: ExperimentConfig,
    provenance: dict[str, Any],
    summary: pd.DataFrame,
    paired: pd.DataFrame,
) -> None:
    lines = [
        f"# Experiment report {run_id}",
        "",
        f"Publication status: `{_publication_status(config)}`.",
        "",
    ]
    if config.development_only:
        lines.append("This is a development result. Do not cite it as a publication-ready finding.")
        lines.append("")
    lines.extend(
        [
            "This report lists recorded descriptive results.",
            "Hypothesis interpretation is left to the researcher.",
            "",
            "## Provenance",
            "",
            f"- Git commit: `{provenance['git'].get('commit_sha')}`",
            f"- Dirty worktree: `{provenance['git'].get('dirty')}`",
            f"- Python: `{provenance['environment']['python_version'].split()[0]}`",
            f"- Platform: `{provenance['environment']['platform']}`",
            "",
            "## Metric definitions",
            "",
        ]
    )
    for name, definition in METRIC_DEFINITIONS.items():
        lines.append(f"### {name}")
        lines.append("")
        lines.append(f"- Role: {definition['role']}")
        lines.append(f"- Numerator: {definition['numerator']}")
        lines.append(f"- Denominator: {definition['denominator']}")
        lines.append("")
    lines.append("## Seed-level means")
    lines.append("")
    if summary.empty:
        lines.append("No stochastic results were recorded.")
    else:
        report_metrics = [
            "invalid_execution_rate",
            "valid_transaction_completion_rate",
            "reapproval_rate",
            "unnecessary_reapproval_rate",
        ]
        view = summary.loc[summary["metric"].isin(report_metrics)]
        ordered = view.sort_values(["metric", "volatility_bp", "mechanism"])
        for row in ordered.itertuples(index=False):
            rendered = "undefined" if row.status != "ok" else f"{row.mean:.4f}"
            volatility = row.volatility_bp / 100
            lines.append(
                f"- {row.metric} at {volatility:.1f}% / {row.mechanism}: "
                f"{rendered} ({row.status}, n_defined={row.n_defined})"
            )
    lines.extend(["", "## Paired differences", ""])
    if paired.empty:
        lines.append("No paired differences were defined.")
    else:
        lines.append(paired.iloc[0]["interpretation"])
        lines.append("")
        for row in paired.itertuples(index=False):
            rendered = "undefined" if row.mean_difference is None else f"{row.mean_difference:.4f}"
            volatility = row.volatility_bp / 100
            lines.append(
                f"- {row.metric} {row.comparison} at {volatility:.1f}%: {rendered} ({row.status})"
            )
    lines.extend(
        [
            "",
            "Wall-clock latency is stored in `latency_benchmark.json` and is host-specific.",
            "",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _figures(
    run_dir: Path,
    summary: pd.DataFrame,
    class_summary: pd.DataFrame,
    samples: pd.DataFrame,
    host: str,
) -> None:
    figure_dir = run_dir / "figures"
    empty = "No experiment results available.\nRun an experiment before interpreting this figure."
    plot_metric_lines(
        summary,
        "invalid_execution_rate",
        figure_dir / "volatility_invalid_execution",
        "Invalid execution rate",
        "Invalid execution rate by evidence volatility",
        empty,
    )
    plot_metric_lines(
        summary,
        "valid_transaction_completion_rate",
        figure_dir / "volatility_valid_completion",
        "Valid completion rate",
        "Valid completion rate by evidence volatility",
        empty,
    )
    plot_reapproval(summary, figure_dir / "reapproval_burden")
    plot_change_class(class_summary, figure_dir / "change_class_sensitivity")
    plot_latency(samples, figure_dir / "validation_latency", host)


def run_experiment(
    config: ExperimentConfig,
    output_root: Path | None = None,
    *,
    reproduced_from: str | None = None,
) -> Path:
    root = output_root or (project_root() / "results" / "raw")
    run_id, run_dir = _new_run_dir(config, root)
    print(f"progress run_id={run_id}", flush=True)
    _write_yaml(run_dir / "effective_config.yaml", config.model_dump(mode="json"))
    provenance = {
        "run_id": run_id,
        "created_utc": datetime.now(UTC).isoformat(),
        "publication_status": _publication_status(config),
        "reproduced_from": reproduced_from,
        "git": git_state(),
        "environment": environment_snapshot(),
        "config_sha256": sha256_file(run_dir / "effective_config.yaml"),
    }
    _write_json(run_dir / "provenance.json", provenance)
    rows: list[dict[str, object]] = []
    checksums: dict[str, str] = {}
    mechanisms = config.active_mechanisms()
    for case in build_scenario_suite(config):
        for mechanism in mechanisms:
            if mechanism.startswith("AB_"):
                continue
            rows.append(execute_case(mechanism, case, config))
    print(f"progress scenarios={len(SCENARIO_IDS)}", flush=True)
    for seed in config.seeds:
        for level in config.volatility_levels:
            workload = generate_workload(config, seed, level)
            checksums[f"{seed}:{workload[0].volatility_bp}"] = workload_checksum(workload)
            for mechanism in mechanisms:
                band = workload[0].volatility_bp
                print(
                    f"progress seed={seed} volatility_bp={band} mechanism={mechanism}",
                    flush=True,
                )
                for case in workload:
                    rows.append(execute_case(mechanism, case, config))
    _write_json(run_dir / "workload_checksums.json", checksums)
    frame = pd.DataFrame.from_records(rows, columns=RESULT_COLUMNS)
    frame.to_csv(run_dir / "transactions.csv", index=False)
    frame.to_parquet(run_dir / "transactions.parquet", index=False)
    computed = compute_metrics(frame)
    summary = rate_intervals(computed["summary"], computed["by_seed"])
    paired = paired_differences(computed["by_seed"])
    computed["by_seed"].to_csv(run_dir / "metrics_by_seed.csv", index=False)
    summary.to_csv(run_dir / "metrics_summary.csv", index=False)
    computed["by_change_class"].to_csv(run_dir / "metrics_by_change_class.csv", index=False)
    computed["change_class_summary"].to_csv(run_dir / "change_class_summary.csv", index=False)
    computed["scenario_outcomes"].to_csv(run_dir / "scenario_outcomes.csv", index=False)
    paired.to_csv(run_dir / "paired_differences.csv", index=False)
    _write_json(
        run_dir / "statistics.json",
        {
            "unit_of_analysis": "seed",
            "confidence_level": 0.95,
            "method": "descriptive_student_t_paired_seed_means",
            "significance_claims": False,
            "paired_differences": paired.to_dict(orient="records"),
        },
    )
    print("progress benchmark=start", flush=True)
    samples = run_latency_benchmark(config)
    samples.to_csv(run_dir / "latency_samples.csv", index=False)
    benchmark = _benchmark_summary(samples)
    benchmark["environment"] = provenance["environment"]
    _write_json(run_dir / "latency_benchmark.json", benchmark)
    _write_report(
        run_dir / "report.md",
        run_id=run_id,
        config=config,
        provenance=provenance,
        summary=summary,
        paired=paired,
    )
    table_dir = run_dir / "tables"
    for metric, caption in (
        ("invalid_execution_rate", "Invalid execution rate by volatility and mechanism."),
        ("valid_transaction_completion_rate", "Valid completion rate by volatility and mechanism."),
        ("reapproval_rate", "Reapproval rate by volatility and mechanism."),
        ("unnecessary_reapproval_rate", "Unnecessary reapproval rate by volatility and mechanism."),
    ):
        write_latex_table(summary, metric, table_dir / f"{metric}.tex", caption)
    host = provenance["environment"]["platform"]
    _figures(run_dir, summary, computed["change_class_summary"], samples, host)
    decision_hash = logical_decision_hash(frame)
    manifest = {
        "run_id": run_id,
        "profile": config.profile,
        "publication_status": _publication_status(config),
        "protocol_version": config.protocol_version,
        "created_utc": provenance["created_utc"],
        "reproduced_from": reproduced_from,
        "git_commit": provenance["git"].get("commit_sha"),
        "git_dirty": provenance["git"].get("dirty"),
        "decision_logical_sha256": decision_hash,
        "workload_checksums": checksums,
        "n_rows": int(len(frame)),
        "status": "complete",
    }
    _write_json(run_dir / "manifest.json", manifest)
    file_hashes = {
        path.name: sha256_file(path)
        for path in sorted(run_dir.iterdir())
        if path.is_file() and path.name != "checksums.json"
    }
    _write_json(
        run_dir / "checksums.json",
        {"files": file_hashes, "decision_logical_sha256": decision_hash},
    )
    print(f"progress complete run_id={run_id}", flush=True)
    return run_dir


def generate_data(config: ExperimentConfig, output_dir: Path | None = None) -> Path:
    destination = output_dir or (project_root() / "data" / "synthetic" / config.profile)
    destination.mkdir(parents=True, exist_ok=True)
    checksums = {}
    for seed in config.seeds:
        for level in config.volatility_levels:
            workload = generate_workload(config, seed, level)
            bp = workload[0].volatility_bp
            payload = [case.model_dump(mode="json") for case in workload]
            path = destination / f"seed-{seed}-v{bp}.json"
            _write_json(path, payload)
            checksums[path.name] = workload_checksum(workload)
    _write_json(destination / "workload_checksums.json", checksums)
    return destination


def list_runs(output_root: Path | None = None) -> list[dict[str, Any]]:
    root = output_root or (project_root() / "results" / "raw")
    runs = []
    if not root.exists():
        return runs
    for manifest_path in sorted(root.glob("*/manifest.json")):
        runs.append(json.loads(manifest_path.read_text(encoding="utf-8")))
    return runs


def analyze_run(run_id: str, output_root: Path | None = None) -> Path:
    raw = (output_root or (project_root() / "results" / "raw")) / run_id
    frame = pd.read_parquet(raw / "transactions.parquet")
    computed = compute_metrics(frame)
    summary = rate_intervals(computed["summary"], computed["by_seed"])
    paired = paired_differences(computed["by_seed"])
    destination = project_root() / "results" / "processed" / run_id
    destination.mkdir(parents=True, exist_ok=True)
    summary.to_csv(destination / "metrics_summary.csv", index=False)
    paired.to_csv(destination / "paired_differences.csv", index=False)
    computed["change_class_summary"].to_csv(destination / "change_class_summary.csv", index=False)
    _write_json(
        destination / "statistics.json",
        {"significance_claims": False, "paired_differences": paired.to_dict(orient="records")},
    )
    return destination


def export_figures(run_id: str, output_root: Path | None = None) -> Path:
    raw = (output_root or (project_root() / "results" / "raw")) / run_id
    summary = pd.read_csv(raw / "metrics_summary.csv")
    class_summary = pd.read_csv(raw / "change_class_summary.csv")
    samples = pd.read_csv(raw / "latency_samples.csv")
    provenance = json.loads((raw / "provenance.json").read_text(encoding="utf-8"))
    destination = project_root() / "figures" / "experiments" / run_id
    destination.mkdir(parents=True, exist_ok=True)
    host = provenance["environment"]["platform"]
    empty = "No experiment results available.\nRun an experiment before interpreting this figure."
    plot_metric_lines(
        summary,
        "invalid_execution_rate",
        destination / "volatility_invalid_execution",
        "Invalid execution rate",
        "Invalid execution rate by evidence volatility",
        empty,
    )
    plot_metric_lines(
        summary,
        "valid_transaction_completion_rate",
        destination / "volatility_valid_completion",
        "Valid completion rate",
        "Valid completion rate by evidence volatility",
        empty,
    )
    plot_reapproval(summary, destination / "reapproval_burden")
    plot_change_class(class_summary, destination / "change_class_sensitivity")
    plot_latency(samples, destination / "validation_latency", host)
    table_dir = project_root() / "results" / "processed" / run_id / "tables"
    for metric, caption in (
        ("invalid_execution_rate", "Invalid execution rate by volatility and mechanism."),
        ("reapproval_rate", "Reapproval rate by volatility and mechanism."),
    ):
        write_latex_table(summary, metric, table_dir / f"{metric}.tex", caption)
    return destination


def write_report_export(run_id: str, output_root: Path | None = None) -> Path:
    raw = (output_root or (project_root() / "results" / "raw")) / run_id
    destination = project_root() / "results" / "processed" / run_id
    destination.mkdir(parents=True, exist_ok=True)
    report = (raw / "report.md").read_text(encoding="utf-8")
    path = destination / "report.md"
    path.write_text(report, encoding="utf-8")
    return path


def reproduce_run(run_id: str, output_root: Path | None = None) -> dict[str, Any]:
    raw_root = output_root or (project_root() / "results" / "raw")
    source = raw_root / run_id
    config = load_config(source / "effective_config.yaml")
    original = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    new_dir = run_experiment(config, raw_root, reproduced_from=run_id)
    reproduced = json.loads((new_dir / "manifest.json").read_text(encoding="utf-8"))
    comparison = {
        "source_run_id": run_id,
        "reproduced_run_id": new_dir.name,
        "decision_hash_match": (
            original["decision_logical_sha256"] == reproduced["decision_logical_sha256"]
        ),
        "workload_checksum_match": (
            original["workload_checksums"] == reproduced["workload_checksums"]
        ),
        "source_decision_logical_sha256": original["decision_logical_sha256"],
        "reproduced_decision_logical_sha256": reproduced["decision_logical_sha256"],
        "performance_compared": False,
        "note": "Wall-clock files are excluded. A match covers decision fields only.",
    }
    _write_json(new_dir / "reproduction_comparison.json", comparison)
    processed = project_root() / "results" / "processed" / new_dir.name
    processed.mkdir(parents=True, exist_ok=True)
    _write_json(processed / "reproduction_comparison.json", comparison)
    return comparison
