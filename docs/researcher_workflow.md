# Researcher workflow

1. Read `research/research_brief.md`, `research/research_questions.md`, and `research/hypotheses.md`.
2. Confirm the ICEPCI-2027 call for papers and update `research/submission_checklist.md`.
3. Run the searches in `research/literature_search_strategy.md`. Add real rows to the matrix. Export BibTeX yourself.
4. Read `research/experimental_protocol.md` and `research/assumptions.md`. Change a decision only through `research/decision_log.md` and the code.
5. Run `uv run pytest` so the scenario contracts still match your assumptions.
6. Run `uv run eba run --profile standard` when you are ready for a full grid. Use smoke only to check the pipeline.
7. Open `report.md`, `scenario_outcomes.csv`, and `paired_differences.csv` in the run directory.
8. Reproduce that run id.
9. At the 5 December checkpoint, record go or no-go.
10. Write the manuscript sections. Keep prompts until you replace them with your prose.
11. Compile with `make manuscript` after a TeX install.
12. Complete the checklist and submit.

The dashboard at `make dashboard` edits local YAML and CSV. It does not commit.

Estimated personal effort by phase is in `planning/timeline.md`. Implementation review is part of phase 2; the simulator is already present so that time is for checking it.
