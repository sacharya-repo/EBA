# Candidate research gap v0.3

Status: accepted on 30 November 2026 as a provisional research hypothesis. Not established. Not a novelty claim. Not manuscript prose. The v2.0 consolidated synthesis marks C01 `Confirmed`, C02–C08 and P01–P05 `Partial`, and P06 `Pending`. Those verdicts are recorded in `research/coauthor_review/v2.0/` and are not adopted. This note does not close them. P05 remains unresolved. Absence from the selected papers is not proof of a gap.

Independent evidence assessments are the same in v1.0 and v2.0. Open corrections are listed in `research/coauthor_review/v2.0/corrective_actions.csv`.

## Established mechanisms, as far as the row review went

These items are prior mechanisms in the reviewed rows. They are not the proposed contribution. Qualifications that are still open are named by evidence ID. Page-level wording stays in the workbook.

- Valid time and transaction time, as two different temporal dimensions, are the subject of E01 and E02. Both rows are `Confirmed` on source, interpretation, and locator. The v2.0 synthesis marks C01 `Confirmed` and still requires qualifications. That synthesis is not adopted here.
- Retroactive change of a valid-time fact is the subject of E03, E04, and E05. E04 is `Confirmed`. E03 has locator accuracy `Partial`. E05 has source accuracy `Partial`. The v2.0 synthesis marks C02 `Partial`.
- Reconstructing a past recorded state is the subject of E06, E07, and E08. E07 and E08 are `Confirmed`. E06 has locator accuracy `Contradicted`: the reviewer wrote that section numbers 2.x in the recorded locator shall be 3.x. The v2.0 synthesis marks C03 `Partial`. The contradicted locator is not used as a citation here.
- Asking which fact applies at a past effective time, rather than which row is newest, is the subject of E09 and E10. E09 is `Confirmed`. E10 has locator accuracy `Contradicted`. The v2.0 synthesis marks C04 `Partial`.
- Semantic or optimistic validation of whether an operation is still legal, given later operations or a changed state, is the subject of E11, E12, and E20. The reviewer confirmed the interpretation on E11 and E20 that this kind of selective validation is prior work. E11 source accuracy is `Partial`. E12 source and interpretation are `Partial`. E20 locator accuracy is `Partial`. The v2.0 synthesis marks C05 and C08 `Partial`.
- Runtime governance that stores an authorization or rechecks a technical precondition is the subject of E14–E16, E18, E19, E21, and E22. Several locators and one source row are `Partial`. E19's correction says that skipping a step does not necessarily return control for replanning. The v2.0 synthesis marks C06 and C07 `Partial`.

## What v0.3 does not claim

It does not claim that evidence-bound human approval, bitemporal modeling, or dependency checks are new. It does not claim that the selected papers leave a demonstrated hole. It does not carry forward a locator the reviewer marked `Contradicted`.

## Candidate gap

The candidate, to be tested in the synthetic S0 episode and not asserted as a literature finding, is this:

A human approval of `correct_primary_claim` is a different act from a semantic check that the correction is still legal, and from a check that a record version changed. The study can measure whether that approval still applies when the covering evidence for the October 10 date of service changes before execution, and what execution-safety and reapproval differences that measurement shows against the baselines in the migration plan. Whether published work already makes that comparison is unanswered. The v2.0 synthesis marks C08 and P05 `Partial` and does not close them. P05 says the gap is to be revised as a candidate integration and evaluation, not as a novel temporal or concurrency mechanism.
