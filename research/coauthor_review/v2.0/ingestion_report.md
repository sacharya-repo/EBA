# Workbook ingestion report, version 2.0

Date: 30 November 2026. This file records the workbook selected after the earlier v1.0 ingest. It does not replace the v1.0 archive.

## File ingested

| Item | Value |
| --- | --- |
| Source path | `/Users/shantanuacharya/Downloads/EBA_Coauthor_Validation v2.0.xlsx` |
| Repository copy | `research/coauthor_review/v2.0/EBA_Coauthor_Validation_v2.0.xlsx` |
| Filename version | v2.0 |
| SHA-256 | `7791377bc4a3932fb7c27834e8d342d77c7786030390389e6ffd5a9535a9e79f` |
| Size | 30111 bytes |
| Copy check | Repository bytes match the Downloads file |

Two other Downloads files, `EBA_Coauthor_Validation.xlsx` and `EBA_Coauthor_Validation (1).xlsx`, were not ingested.

## Worksheets

| Worksheet | Comparison with v1.0 |
| --- | --- |
| Review guide | Same cells. 11 rows. Purpose remains independent cross-verification. |
| Evidence validation | Same cells. Header plus E01–E22. Reviewer initials remain DC, dated 11-28-2026 and 11-29-2026. |
| Source register | Same cells. Citation keys, access status, and publication-type cells are unchanged. |
| Claim synthesis | Different. Overall verdict, reviewer synthesis, and required changes are populated. |
| Problem review | Different. Verdict, reviewer comments, and revision required are populated. |

Claim synthesis verdicts: C01 `Confirmed`; C02, C03, C04, C05, C06, C07, and C08 `Partial`. Every required-changes cell is populated. Problem review verdicts: P01, P02, P03, P04, and P05 `Partial`; P06 `Pending`. Every revision-required cell is populated.

## Three layers

- Original independent evidence assessments are the Evidence validation rows. They are the same assessments archived in v1.0. Eight rows are confirmed on source, interpretation, and locator. Fourteen rows still carry a correction.
- Consolidated synthesis is the Claim synthesis and Problem review text in this v2.0 file. It was empty in v1.0. Recording it does not adopt it.
- Final joint author sign-off is not in this workbook. The review guide still returns the workbook to the lead author. No sign-off row was added.

C01–C08 and P01–P06 stay open in `corrective_actions.csv`. C01's `Confirmed` verdict does not close C01, because the required-change cell still asks for qualifications and for the exact Jensen version. P05 is `Partial`, not a finding that the research gap is established. P06 remains `Pending`.

The fourteen evidence actions stay open, including E06 and E10. Their classes are unchanged because the evidence sheet did not change. The synthesis separately flags a publication-classification conflict: the source register marks the listed works peer-reviewed, while the evidence sheet describes E16 as a conceptual preprint and E17 as an Authorea preprint. That conflict is action A029. It is not counted among the fourteen.
