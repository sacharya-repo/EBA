# Timeline

The 15-hour total is a planning budget. Dates below are the working plan for a 15 December 2026 conference deadline and a 13 December 2026 internal target. December 14 and 15 are contingency days.

## Phase 1 — Research foundation

27 November–1 December 2026. Budget: 3 hours.

- Confirm conference submission requirements.
- Finalize research questions.
- Establish a literature-supported gap from sources you verify.
- Freeze the experimental protocol in `research/experimental_protocol.md` and `config/`.

## Phase 2 — Implementation and evaluation

2–5 December 2026. Budget: 4.5 hours of researcher time. The simulator is already in the repository; this budget is for review and running, not for rebuilding it.

- Review the implementation and scenario contracts.
- Run `standard` or the profile you freeze. Keep `smoke` labeled as development output.
- Inspect metrics, reason codes, and manifests.
- Reproduce one run.
- 5 December is the go/no-go checkpoint. Continue only if the gap is defensible, the run reproduces, and the checked outputs are worth a paper.

Record the decision in `planning/go_no_go.yaml` from the dashboard or by editing that file. The file is created when you save a decision.

## Phase 3 — Manuscript development

7–11 December 2026. Budget: 4.5 hours.

Write methodology, framework, related work, results, discussion, limitations, introduction, conclusion, and abstract yourself. Section files currently contain prompts.

## Phase 4 — Review and submission

12–13 December 2026. Budget: 3 hours.

Peer review, citation check, claim check against `results/raw/`, formatting, and submission.

## Checkpoint questions

- Can you name verified papers that leave this comparison open?
- Does `eba reproduce` match decision checksums?
- Do the smoke results stay out of the paper?
- Have you looked at S4, S7, and S9 rather than only the volatility chart?
