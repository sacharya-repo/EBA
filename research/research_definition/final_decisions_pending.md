# S0 v0.7 decisions

Date: 1 December 2026. The four items below were approved by the primary author and recorded as D013. That approval is not co-author approval, not a protocol freeze, and not authorization to implement.

## D-P07-1 — Approved with clarification

`evidence_bound_no_manifest` remains an ablation. The contrast measures the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. Transaction boundaries, reviewer-condition validation, and the other applicable concurrency controls are equivalent on the matched pair. The contrast does not establish superiority over a fully hardened conventional conditional authorization mechanism.

## D-P07-2 — Approved

`reapproval_required` is recorded. No later human decision is simulated. The metric name is reapproval requirement rate. It does not stand for human effort or a completed reapproval.

## D-P07-3 — Approved

Permission-time and commit-time ambiguity have separate classifications and denominators. Permissions involving ambiguous evidence and durable commits involving ambiguous evidence are reported separately.

## D-P07-4 — Approved

The functional readiness pilot is the deterministic script. The statistical pilot is 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30. It runs the seven primary mechanisms. The ablation is evaluated on the same episodes and reported separately. The formal workload stays unfrozen until that pilot is reviewed.

No further primary-author choice is open inside the v0.7 decisions above. Co-author review of this package is still open. The request is in `coauthor_approval_package_s0_v0.7.md`.

Amendment v0.8 is ready for joint review. The open items are J08-01 through J08-07 in `decision_register_amendment_v0.8.md`. D013 is not reopened.

The 3 December 2026 review artifacts are reconciled in `research/coauthor_review/v0.8/coauthor_review_reconciliation.md`. That reconciliation does not close any item. Still pending joint approval:

- C08-A through C08-D in `s0_preapproval_clarifications_v0.9.md`.
- J08-01 through J08-04.
- J08-05 with the candidate volatility definition, `q_early` = 0.50, and seeds 42, 1729, and 20261204 in `statistical_pilot_specification_v0.9.md`.
- J08-06 and J08-07, which restrict a citation and a Guarded Commits claim.
- Independent review of `S0_Additional_Fixture_Review_v0.9.xlsx` before any blinded-validation claim.

The central review’s Confirmed cells are fixture consistency under a disclosed limitation. They are not joint approval.

On 4 December 2026 the primary author approved all fourteen decision rows that were waiting on that joint review: J08-01 through J08-07, C08-A through C08-D, Pilot-P, Pilot-Q, and Pilot-S. Additional conditions: none. The record is `research/coauthor_review/v0.9/primary_author_approval_2026-12-04.md` and D018. Co-author disposition and joint disposition remain pending. The approval does not freeze the protocol and does not authorize implementation. Five pilot operational clarifications listed in that record are not part of the fourteen-decision approval. The independent review of the additional fixtures has not been done. The v0.8 additional-fixture workbook was not overwritten. The v0.9 reviewer copy is `research/coauthor_review/v0.9/S0_Additional_Fixture_Review_v0.9.xlsx`.

Later the same day, D019 records primary-author approval of those five clarifications as PC-01 through PC-05, together with FC-01 and GC-01. The combined primary-author register is twenty-one decisions. Co-author disposition and joint disposition remain pending. Primary-author approval does not close the implementation gates. The current independent-review copy is `research/coauthor_review/v0.9.1/S0_Additional_Fixture_Review_v0.9.1.xlsx`. The v0.8 and v0.9 reviewer workbooks were not overwritten. The reason-table amendment is proposed and is not written into `ground_truth_rules_v0.3.md`. The formal workload stays unfrozen.
