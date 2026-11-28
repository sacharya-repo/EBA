"""Command line for configuration, experiments, and reports."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from eba_research.experiment_runner import (
    analyze_run,
    export_figures,
    generate_data,
    list_runs,
    load_config,
    profile_path,
    reproduce_run,
    run_experiment,
    validate_all_configs,
    write_report_export,
)
from eba_research.provenance import project_root
from eba_research.visualization import plot_conceptual_architecture, plot_conceptual_invalidation


def _config_from_args(args: argparse.Namespace) -> Path:
    if getattr(args, "config", None):
        return Path(args.config)
    if getattr(args, "profile", None):
        return profile_path(args.profile)
    raise SystemExit("provide --profile or --config")


def _print_runs() -> int:
    runs = list_runs()
    if not runs:
        print("No experiment runs recorded.")
        return 0
    for run in runs:
        print(
            f"{run['run_id']}\t{run.get('publication_status')}\t"
            f"rows={run.get('n_rows')}\tgit={run.get('git_commit')}"
        )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="eba")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate = subparsers.add_parser("validate-config", help="Validate experiment YAML files.")
    validate.add_argument("--profile", default=None)
    validate.add_argument("--config", default=None)

    generate = subparsers.add_parser("generate-data", help="Export a deterministic workload.")
    generate.add_argument("--profile", required=True)
    generate.add_argument("--config", default=None)

    run = subparsers.add_parser("run", help="Run a profile into a new timestamped directory.")
    run.add_argument("--profile", default=None)
    run.add_argument("--config", default=None)

    for name in ("analyze", "figures", "report", "reproduce"):
        command = subparsers.add_parser(name)
        command.add_argument("--run-id", required=True)

    subparsers.add_parser("list-runs")
    subparsers.add_parser("conceptual-figures")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "validate-config":
            if args.profile or args.config:
                path = _config_from_args(args)
                load_config(path)
                print(f"valid {path}")
            else:
                paths = validate_all_configs()
                for path in paths:
                    print(f"valid {path}")
            return 0
        if args.command == "generate-data":
            config = load_config(_config_from_args(args))
            destination = generate_data(config)
            print(destination)
            return 0
        if args.command == "run":
            config = load_config(_config_from_args(args))
            run_dir = run_experiment(config)
            print(run_dir.name)
            return 0
        if args.command == "analyze":
            print(analyze_run(args.run_id))
            return 0
        if args.command == "figures":
            print(export_figures(args.run_id))
            return 0
        if args.command == "report":
            print(write_report_export(args.run_id))
            return 0
        if args.command == "reproduce":
            comparison = reproduce_run(args.run_id)
            print(json.dumps(comparison, indent=2, sort_keys=True))
            return 0 if comparison["decision_hash_match"] else 1
        if args.command == "list-runs":
            return _print_runs()
        if args.command == "conceptual-figures":
            destination = project_root() / "figures" / "architecture"
            plot_conceptual_invalidation(destination / "temporal_invalidation")
            plot_conceptual_architecture(destination / "eba_architecture")
            print(destination)
            return 0
    except (FileNotFoundError, KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    parser.error(f"unhandled command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
