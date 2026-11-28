# Manuscript workspace

`paper.tex` uses Springer LNCS class version 2.26 (25 February 2025). `llncs.cls` and `splncs04.bst` in this directory are unmodified copies from CTAN: <https://ctan.org/pkg/llncs>. The upstream readme, history, and checksums are in `upstream-llncs/`. License: CC BY 4.0. Do not edit the class.

Keywords are placed inside the `abstract` environment because that is what `llncs` 2.26 documents. They render after the abstract text. Numbered citations use `splncs04`. The class documentation prefers Arabic citation numbers.

The workspace that created these files did not have `pdflatex`, so compilation was not performed and is not claimed. Install TeX Live or MacTeX and run `make manuscript` from the repository root. A missing engine exits with status 2 and prints this limitation.

Author, ORCID `0000-0000-0000-0000`, affiliation, email, acknowledgments, and disclosure text are placeholders. Replace them before submission.

Section files contain writing prompts in comments and the marker `[Not yet written.]`. Replace that marker with your prose. `00_abstract.tex` is unused by `paper.tex` because the class requires the abstract before `\maketitle` content is closed; the abstract lives in `paper.tex`.

Copy checked LaTeX tables from `results/raw/<run-id>/tables/` into `tables/` and uncomment the figure includes only after you have looked at the PDF.

The working length target is 8–10 pages. Confirm the ICEPCI-2027 limit. The template does not imply that Springer will publish or index the paper.

`figures/` in this folder is for manuscript-local copies. Generated experiment figures are under the repository `figures/` directory.
