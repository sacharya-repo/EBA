#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required: https://docs.astral.sh/uv/"
  exit 1
fi
uv python install 3.12
uv sync --all-groups
uv run eba validate-config
uv run pytest
echo "Bootstrap complete."
