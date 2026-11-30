# Candidate research gap v0.3

Status: accepted on 30 November 2026 as a provisional research hypothesis. Not established. Not a novelty claim. Not manuscript prose. Claim synthesis verdicts C01–C08 and problem-review verdicts P01–P06 remain `Pending` in the ingested v1.0 workbook. This note does not close them. P05 remains unresolved. Absence from the selected papers is not proof of a gap.

The original review is `research/coauthor_review/v1.0/EBA_Coauthor_Validation_v1.0.xlsx`. Corrections listed there are open in `corrective_actions.csv`.

## Established mechanisms, as far as the row review went

These items are prior mechanisms in the reviewed rows. They are not the proposed contribution. Qualifications that are still open are named by evidence ID. Page-level wording stays in the workbook.

- Valid time and transaction time, as two different temporal dimensions, are the subject of E01 and E02. Both rows are `Confirmed` on source, interpretation, and locator. The claim-level verdict C01 is still `Pending`.
- Retroactive change of a valid-time fact is the subject of E03, E04, and E05. E04 is `Confirmed`. E03 has locator accuracy `Partial`. E05 has source accuracy `Partial`. C02 is `Pending`.
- Reconstructing a past recorded state is the subject of E06, E07, and E08. E07 and E08 are `Confirmed`. E06 has locator accuracy `Contradicted`: the reviewer wrote that section numbers 2.x in the recorded locator shall be 3.x. C03 is `Pending`. The contradicted locator is not used as a citation here.
- Asking which fact applies at a past effective time, rather than which row is newest, is the subject of E09 and E10. E09 is `Confirmed`. E10 has locator accuracy `Contradicted`. C04 is `Pending`.
- Semantic or optimistic validation of whether an operation is still legal, given later operations or a changed state, is the subject of E11, E12, and E20. The reviewer confirmed the interpretation on E11 and E20 that this kind of selective validation is prior work. E11 source accuracy is `Partial`. E12 source and interpretation are `Partial`. E20 locator accuracy is `Partial`. C05 and C08 are `Pending`.
- Runtime governance that stores an authorization or rechecks a technical precondition is the subject of E14–E16, E18, E19, E21, and E22. Several locators and one source row are `Partial`. E19's correction says that skipping a step does not necessarily return control for replanning. C06 and C07 are `Pending`.

## What v0.3 does not claim

It does not claim that evidence-bound human approval, bitemporal modeling, or dependency checks are new. It does not claim that the selected papers leave a demonstrated hole. It does not carry forward a locator the reviewer marked `Contradicted`.

## Candidate gap

The candidate, to be tested in the synthetic S0 episode and not asserted as a literature finding, is this:

A human approval of `correct_primary_claim` is a different act from a semantic check that the correction is still legal, and from a check that a record version changed. The study can measure whether that approval still applies when the covering evidence for the October 10 date of service changes before execution, and what execution-safety and reapproval differences that measurement shows against the baselines in the migration plan. Whether published work already makes that comparison is unanswered while C08 and P05 are `Pending`.
