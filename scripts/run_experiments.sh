#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
profile="${1:-smoke}"
case "$profile" in
  smoke|standard|extended|ablation) ;;
  *)
    echo "Usage: ./scripts/run_experiments.sh [smoke|standard|extended|ablation]"
    exit 2
    ;;
esac
uv run eba run --profile "$profile"
