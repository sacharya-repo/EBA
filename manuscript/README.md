# Manuscript

Canonical document: `paper.tex`. Section files live in `sections/`. There is no second main file in this directory. Overleaf export copies `paper.tex` to `main.tex` at the root of the zip because Overleaf's default main-file name is `main.tex`.

`llncs.cls` and `splncs04.bst` are the unmodified Springer LNCS package, version 2.26 (25 February 2025), from CTAN (`https://ctan.org/pkg/llncs`) under CC BY 4.0. Checksums and the upstream readme are in `upstream-llncs/`. Do not edit the class or the bibliography style. `upstream-llncs/` is provenance for the class. It is not part of the Overleaf archive.

The author name in `paper.tex` is the name supplied by the imported outline. Affiliation, corresponding email, and ORCID are unconfirmed and are not filled in. Acknowledgments and the disclosure of interests still need a human confirmation. Keywords are inside the abstract, which is input after `\maketitle`.

Section files contain writing prompts and unpopulated tables. They are not a drafted paper. `[Not yet written.]` marks prose that still has to be written. Do not paste numbers from a `development_only` run.

Section comments name the owner, a planning word budget, research dependencies, and open decisions. Those comments are not paper prose. `references.bib` still has no entries, so no subsection has a candidate citation key. Workbook keys named in the comments are unverified and must not be passed to `\cite`.

| Section file | Heading | Owner |
| --- | --- | --- |
| `sections/00_abstract.tex` | Abstract | Both authors |
| `sections/01_introduction.tex` | Introduction | Primary author |
| `sections/02_related_work.tex` | Background and Related Work | Co-author |
| `sections/03_framework.tex` | Evidence-Bound Approval Framework | Primary author |
| `sections/04_methodology.tex` | Experimental Methodology | Primary author |
| `sections/05_results.tex` | Results | Unassigned. Both authors review any number |
| `sections/06_discussion.tex` | Discussion | Both authors |
| `sections/07_conclusion.tex` | Conclusion | Both authors |

The research gap, `evidence_bound_auth`, the six-arm comparison, and the S0 sample size are marked provisional in those comments. Protocol 1.0.0 is unchanged. Result figures and tables that do not yet have a reviewed file use empty cells.

## Directory

```text
manuscript/
  paper.tex                 canonical main document
  llncs.cls                 LNCS 2.26, unmodified
  splncs04.bst              numbered LNCS bibliography style
  references.bib            verified bibliography entries only
  sections/00_abstract.tex  abstract and keywords
  sections/01_introduction.tex
  sections/02_related_work.tex
  sections/03_framework.tex
  sections/04_methodology.tex
  sections/05_results.tex
  sections/06_discussion.tex
  sections/07_conclusion.tex
  figures/                  PDFs the manuscript includes
  tables/                   reviewed LaTeX table fragments
  upstream-llncs/           class provenance, not compiled
```

## Edit locally

Edit `paper.tex` and `sections/*.tex`. Keep one `\label` per name. Add a citation only with `\cite{key}` after that key exists in `references.bib`. Table captions go above the table. Figure captions go below the figure, which `\figureplaceholder` already does.

`\figureplaceholder{name}{caption}` includes `figures/name.pdf` when that file exists. Otherwise it draws a box. The box is the correct state for an experimental chart you have not reviewed.

## Zotero and Better BibTeX

1. Install Zotero and the Better BibTeX plugin.
2. Keep the Better BibTeX citation key stable. That key is the LaTeX key.
3. Export the collection to `manuscript/references.bib`.
4. Add a row to `research/literature_review_matrix.csv`. Leave `verification_status` as `unverified` until you have compared the citation with the original publication.
5. Cite the key only after that row is `verified`.
6. If a new export repeats a key, keep a single entry. Do not rename a key that the manuscript already cites.

The search steps are in `research/literature_search_strategy.md`. The bibliography currently has no entries. The imported outline had no entries either.

## Figures and tables from the experiment

Conceptual drawings:

```bash
uv run eba conceptual-figures
```

That writes `figures/architecture/temporal_invalidation.pdf` and `figures/architecture/eba_architecture.pdf` at the repository root. Copy them to `manuscript/figures/approval_timeline.pdf` and `manuscript/figures/eba_architecture.pdf` when you want the manuscript to show them. `make overleaf-export` copies those architecture PDFs into the zip under the placeholder names if the manuscript copies are absent.

Experimental charts and table fragments are written inside `results/raw/<run-id>/` by:

```bash
uv run eba figures --run-id <run-id>
uv run eba report --run-id <run-id>
```

After you review a run, copy the chart you intend to show onto `manuscript/figures/invalid_execution.pdf` or `manuscript/figures/reapproval.pdf`, and copy a table fragment into `manuscript/tables/`. Write the caption yourself. Smoke runs are marked `development_only` and stay out of this directory.

`manuscript/figures/README.md` and `manuscript/tables/README.md` record that rule.

## Compile locally

From the repository root, after a TeX distribution that provides `pdflatex` is installed:

```bash
make manuscript
```

Or, from `manuscript/`:

```bash
latexmk -pdf paper.tex
```

`make manuscript` runs `pdflatex` and `bibtex`. It exits with status 2 when `pdflatex` is not installed, and in that case the PDF was not produced. An empty bibliography makes BibTeX report that there are no citations. That warning remains until you add verified entries and cite them.

Build products (`*.aux`, `*.log`, `*.bbl`, `*.pdf` in this directory) are gitignored. PDFs under `manuscript/figures/` are not.

## Overleaf export and import

```bash
make overleaf-export
```

The command checks `\input` paths, bibliography setup, citation keys, and duplicate labels. It compiles with `latexmk` or `pdflatex` when one of those is on `PATH`. It then writes `dist/EBA_Overleaf_Project.zip`. The zip is gitignored.

On Overleaf, set the main document to `main.tex` and the compiler to pdfLaTeX.

When you edit on Overleaf, bring the changes back by copying:

- `main.tex` over `manuscript/paper.tex`
- `sections/*.tex` over `manuscript/sections/`
- `references.bib` over `manuscript/references.bib`
- reviewed files in `figures/` and `tables/`

Leave the vendored `llncs.cls` and `splncs04.bst` in place unless you have confirmed a replacement is still unmodified LNCS 2.26. Do not copy Overleaf's `.aux`, `.log`, `.bbl`, or generated PDF into Git.

## GitHub

The manuscript is part of this repository. Commit it with the rest of the study. `scripts/sync_git.sh` prints status. It commits only when `SYNC_COMMIT=1` and `SYNC_MESSAGE` are set, and it pushes only when `SYNC_PUSH=1` and a remote is configured. Do not force-push.

If the Git host has no remote yet, `git remote -v` is empty and a push is not possible until you add the remote you intend to use. This file does not name a remote that was not configured.

After an Overleaf edit, copy the files back as above, review the diff, then commit. Overleaf is not a second Git history for this project.
