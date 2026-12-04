# Co-author review reconciliation, v0.8

Date: 3 December 2026. The files below were read and left unchanged. This note does not record joint approval, a signature, initials, or a review date. P05 stays open. Novelty is not established. The central review is not blinded independent validation.

## Received artifacts

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `research/coauthor_review/v0.8/s0_protocol_draft_v0.7.md` | 8088 | `449d996c2e7d4ff030082c031bfb422e00956ab63f0423e62c578c03688494b6` |
| `research/coauthor_review/v0.8/S0_Fixture_Validation_v0.8_reviewed.xlsx` | 17560 | `228bf24535338e2512f578cb4ac1f54f8bea288dfb722cdfe36be8b5ea74f54e` |
| `research/coauthor_review/v0.8/S0_paired_visibility_outcome_review.docx` | 39761 | `ca47611faf2f172196714a42cd49f5cf1042776632d5936db37d873bec7688a8` |

The protocol file in this folder is the canonical draft v0.7 plus a section “Proposed v0.8 implementation approval gates.” It is a review copy. It does not replace `research/experimental_design/s0_protocol_draft_v0.7.md` or `s0_protocol_amendment_v0.8.md`.

## What each finding is

| Finding | Class | What the artifact actually contains |
| --- | --- | --- |
| J08-01 through J08-07 comment cells say “Support,” with a volatility gap on J08-05 | Technical review recommendation | Co-author decision and final joint disposition cells are empty |
| Oracle sheet status “Confirmed” for both central episodes, with the stated B, H, P, horizon, and conditional I and V | Confirmed fixture consistency under disclosed inputs | Initials and review date cells are empty. The sheet says human sign-off is separate |
| Outcome-review limitation paragraph | Explicit statement that blinded validation did not occur | Proposed outcome language was visible before the derivation. The reference sheet was opened afterward |
| Sign-off sheet | No approval record | Reviewer, status, date, and initials are blank |
| Technical review that recommended accepting J08-01 through J08-07 before these artifacts | Technical review recommendation | Already recorded as a recommendation. Not joint approval |

No cell in the workbook is an explicit co-author approval of the protocol, a joint disposition, or a signature.

## Central judgments

The outcome review and the oracle sheet agree with the canonical fixture expectations. They are conditional on a single durable commit of the submitted payload. They are not observed mechanism results.

Episode A: permission B, H, and P true; commit-boundary B and H false; horizon B false; if that commit occurs, I true and V false; detectable invalid commit true; retrospective business invalidity false; hindsight-only invalidity false.

Episode B: permission B, H, and P true; commit-boundary B and H true; horizon B false; if that commit occurs, I true and V true; detectable invalid commit false; retrospective business invalidity true; hindsight-only invalidity true.

If no durable commit occurs, I and V are undefined and the invalid-commit categories do not occur. D001 and D011 are unchanged. Later evidence does not relabel the permission or the commit boundary.

## Assumptions still proposed

The outcome review asks that reviewer intent, `none-recorded`, stable eligibility and procedure authorization, and authenticator success be clarified before joint approval. Those resolutions are proposed in `s0_preapproval_clarifications_v0.9.md`. They are not written back into `paired_visibility_fixtures.csv`.
