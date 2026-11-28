#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if [[ "${1:-}" == "--manuscript-check" ]]; then
  if ! command -v pdflatex >/dev/null 2>&1; then
    cat <<'EOF'
pdflatex is not available, so the manuscript was not compiled.
manuscript/llncs.cls and manuscript/splncs04.bst are the unmodified
Springer LNCS 2.26 files from CTAN (https://ctan.org/pkg/llncs).
Install a TeX distribution and rerun: make manuscript
EOF
    exit 2
  fi
  cd manuscript
  pdflatex -interaction=nonstopmode paper.tex
  if command -v bibtex >/dev/null 2>&1; then
    bibtex paper || true
    pdflatex -interaction=nonstopmode paper.tex
    pdflatex -interaction=nonstopmode paper.tex
  fi
  exit 0
fi

if [[ -z "${RUN_ID:-}" ]]; then
  echo "Usage: RUN_ID=<run-id> ./scripts/generate_report.sh"
  exit 2
fi
uv run eba report --run-id "$RUN_ID"
uv run eba figures --run-id "$RUN_ID"
