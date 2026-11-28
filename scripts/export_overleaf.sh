#!/usr/bin/env bash
# Build dist/EBA_Overleaf_Project.zip for Overleaf.
# The archive root is the compile root. main.tex is a copy of manuscript/paper.tex.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
MANUSCRIPT="$ROOT/manuscript"
STAGE="$(mktemp -d "${TMPDIR:-/tmp}/eba-overleaf.XXXXXX")"
ZIP="$ROOT/dist/EBA_Overleaf_Project.zip"
cleanup() { rm -rf "$STAGE"; }
trap cleanup EXIT

required=(
  paper.tex
  llncs.cls
  splncs04.bst
  references.bib
  sections/00_abstract.tex
  sections/01_introduction.tex
  sections/02_related_work.tex
  sections/03_framework.tex
  sections/04_methodology.tex
  sections/05_results.tex
  sections/06_discussion.tex
  sections/07_conclusion.tex
)

echo "Validating manuscript inputs"
for rel in "${required[@]}"; do
  if [[ ! -f "$MANUSCRIPT/$rel" ]]; then
    echo "Missing required manuscript file: $rel" >&2
    exit 1
  fi
done

if [[ -f "$MANUSCRIPT/main.tex" ]]; then
  echo "manuscript/main.tex exists. paper.tex is the only canonical document." >&2
  exit 1
fi

python3 - "$MANUSCRIPT" <<'PY'
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
paper = (root / "paper.tex").read_text(encoding="utf-8")
missing = []
for name in re.findall(r"\\input\{([^}]+)\}", paper):
    path = root / name
    if path.suffix == "":
        path = path.with_suffix(".tex")
    if not path.is_file():
        missing.append(name)
if missing:
    print("Unresolved \\input paths: " + ", ".join(missing), file=sys.stderr)
    sys.exit(1)
if "\\bibliography{references}" not in paper:
    print("paper.tex does not use \\bibliography{references}", file=sys.stderr)
    sys.exit(1)
if "\\bibliographystyle{splncs04}" not in paper:
    print("paper.tex does not use \\bibliographystyle{splncs04}", file=sys.stderr)
    sys.exit(1)
if not (root / "references.bib").is_file() or not (root / "splncs04.bst").is_file():
    print("Bibliography files are missing", file=sys.stderr)
    sys.exit(1)

cite_keys = set(re.findall(r"\\cite[a-zA-Z]*\{([^}]+)\}", paper))
for section in (root / "sections").glob("*.tex"):
    cite_keys.update(re.findall(r"\\cite[a-zA-Z]*\{([^}]+)\}", section.read_text(encoding="utf-8")))
keys = set()
for part in cite_keys:
    keys.update(k.strip() for k in part.split(",") if k.strip())
bib = (root / "references.bib").read_text(encoding="utf-8")
defined = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib))
undefined = sorted(keys - defined)
if undefined:
    print("Unresolved citation keys: " + ", ".join(undefined), file=sys.stderr)
    sys.exit(1)

labels = []
for path in [root / "paper.tex", *sorted((root / "sections").glob("*.tex"))]:
    text = path.read_text(encoding="utf-8")
    labels.extend(re.findall(r"\\label\{([^}]+)\}", text))
duplicates = sorted({label for label in labels if labels.count(label) > 1})
if duplicates:
    print("Duplicate LaTeX labels: " + ", ".join(duplicates), file=sys.stderr)
    sys.exit(1)

print(f"Inputs, bibliography, and labels checked ({len(keys)} citation keys).")
PY

compile_status="unavailable"
compile_log=""
if command -v latexmk >/dev/null 2>&1; then
  echo "Compiling with latexmk"
  if (cd "$MANUSCRIPT" && latexmk -pdf -g -interaction=nonstopmode -halt-on-error paper.tex); then
    compile_status="success"
  else
    compile_status="failed"
    compile_log="$MANUSCRIPT/paper.log"
  fi
elif command -v pdflatex >/dev/null 2>&1; then
  echo "Compiling with pdflatex"
  set +e
  (
    cd "$MANUSCRIPT"
    pdflatex -interaction=nonstopmode paper.tex || exit 1
    if command -v bibtex >/dev/null 2>&1; then
      bibtex paper || true
    fi
    pdflatex -interaction=nonstopmode paper.tex || exit 1
    pdflatex -interaction=nonstopmode paper.tex || exit 1
  )
  status=$?
  set -e
  if [[ $status -eq 0 ]]; then
    compile_status="success"
  else
    compile_status="failed"
    compile_log="$MANUSCRIPT/paper.log"
  fi
else
  echo "latexmk and pdflatex are not installed. Compilation was not performed."
fi

if [[ -f "$MANUSCRIPT/paper.log" ]]; then
  echo "---- log warnings and errors ----"
  grep -E "Warning|Error|Undefined|not found" "$MANUSCRIPT/paper.log" || true
fi
if [[ -f "$MANUSCRIPT/paper.blg" ]]; then
  echo "---- bibtex log ----"
  grep -E "Warning|Error|I didn't|empty" "$MANUSCRIPT/paper.blg" || true
fi
for figure_name in approval_timeline eba_architecture invalid_execution reapproval; do
  if [[ -f "$MANUSCRIPT/figures/${figure_name}.pdf" ]]; then
    echo "FIGURE_PRESENT=${figure_name}.pdf"
  else
    echo "FIGURE_MISSING=${figure_name}.pdf"
  fi
done

mkdir -p "$STAGE/sections" "$STAGE/figures" "$STAGE/tables"
cp "$MANUSCRIPT/paper.tex" "$STAGE/main.tex"
cp "$MANUSCRIPT/sections/"*.tex "$STAGE/sections/"
cp "$MANUSCRIPT/llncs.cls" "$MANUSCRIPT/splncs04.bst" "$MANUSCRIPT/references.bib" "$STAGE/"

shopt -s nullglob
for figure in "$MANUSCRIPT/figures/"*.pdf "$MANUSCRIPT/figures/"*.png "$MANUSCRIPT/figures/"*.svg; do
  cp "$figure" "$STAGE/figures/"
done
for table in "$MANUSCRIPT/tables/"*.tex; do
  cp "$table" "$STAGE/tables/"
done
shopt -u nullglob

# Conceptual drawings live outside the manuscript directory. Copy them under the
# placeholder names only when the manuscript copy is absent.
if [[ ! -f "$STAGE/figures/approval_timeline.pdf" && -f "$ROOT/figures/architecture/temporal_invalidation.pdf" ]]; then
  cp "$ROOT/figures/architecture/temporal_invalidation.pdf" "$STAGE/figures/approval_timeline.pdf"
fi
if [[ ! -f "$STAGE/figures/eba_architecture.pdf" && -f "$ROOT/figures/architecture/eba_architecture.pdf" ]]; then
  cp "$ROOT/figures/architecture/eba_architecture.pdf" "$STAGE/figures/eba_architecture.pdf"
fi
if [[ -f "$MANUSCRIPT/figures/README.md" ]]; then
  cp "$MANUSCRIPT/figures/README.md" "$STAGE/figures/README.md"
fi
if [[ -f "$MANUSCRIPT/tables/README.md" ]]; then
  cp "$MANUSCRIPT/tables/README.md" "$STAGE/tables/README.md"
fi

cat > "$STAGE/README.md" <<'EOF'
# Evidence-bound approval manuscript (Overleaf)

This archive compiles the LNCS outline. It is not a completed paper.

## Compile

1. Upload this zip to Overleaf.
2. Set the main document to `main.tex` (Menu, Main document).
3. Set the compiler to pdfLaTeX.
4. Recompile. `main.tex` is at the root of this archive.

Locally, the same document is `manuscript/paper.tex`. From the repository root:

```bash
cd manuscript
latexmk -pdf paper.tex
```

`pdflatex` plus `bibtex` also works. The class is Springer LNCS 2.26 (`llncs.cls`) with `splncs04.bst`.

## What is included

- `main.tex`, copied from `manuscript/paper.tex`
- `sections/`
- `llncs.cls` and `splncs04.bst`
- `references.bib`
- `figures/` and `tables/`

Missing experimental figures are boxes. Do not replace those boxes with charts from a development-only run.

## Bringing Overleaf edits back

Copy `main.tex` to `manuscript/paper.tex`. Copy changed files in `sections/`, `references.bib`, `figures/`, and `tables/` back to the same paths under `manuscript/`. Do not replace `llncs.cls` or `splncs04.bst` unless you have checked that the replacement is still the unmodified LNCS 2.26 file. Do not copy Overleaf build files (`.aux`, `.log`, `.bbl`, `.pdf`).
EOF

mkdir -p "$ROOT/dist"
rm -f "$ZIP"
(
  cd "$STAGE"
  zip -r -X "$ZIP" . -x '*.DS_Store' -x '*/.DS_Store'
)

echo "Wrote $ZIP"
unzip -l "$ZIP"
if ! unzip -Z1 "$ZIP" | grep -qx "main.tex"; then
  echo "main.tex is not at the archive root" >&2
  exit 1
fi

echo "COMPILE_STATUS=$compile_status"
if [[ "$compile_status" == "failed" ]]; then
  echo "Compilation failed. See $compile_log" >&2
  exit 1
fi
