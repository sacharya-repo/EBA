# Workbook ingestion report

Date: 30 November 2026.

Later the same day, version 2.0 was ingested from Downloads into `research/coauthor_review/v2.0/`. This v1.0 report and the v1.0 workbook were left as the record of the file whose claim and problem cells were `Pending`. See `research/coauthor_review/v2.0/ingestion_report.md`.

## Which file was ingested

Version 2.0 was not found. The only workbook in the ICEPCI-2027 folder, and the only workbook copied into this repository, is version 1.0.

| Item | Value |
| --- | --- |
| Ingested path | `/Users/shantanuacharya/Library/CloudStorage/OneDrive-Personal/my articles/In Progress/ICEPCI-2027/EBA_Coauthor_Validation v1.0.xlsx` |
| Repository copy | `research/coauthor_review/v1.0/EBA_Coauthor_Validation_v1.0.xlsx` |
| Filename version | v1.0 |
| SHA-256 | `d15919145cd68babea832079bfeb66b14ad4731ba513f7899cd838dedc0a533d` |
| Size | 36155 bytes |
| Copy check | Repository bytes match the OneDrive file |

A search of that ICEPCI folder did not list `EBA_Coauthor_Validation v2.0.xlsx`. This repository does not contain a v2.0 workbook. Do not treat the v1.0 claim sheet as the consolidated v2.0 synthesis. When v2.0 is provided, ingest it under `research/coauthor_review/v2.0/` and leave this v1.0 copy unchanged.

## Worksheets in the ingested file

| Worksheet | Contents used |
| --- | --- |
| Review guide | Instructions for an independent check. 11 rows. Purpose text: independent cross-verification of every evidence row and the problem narrative. |
| Evidence validation | Header plus 22 rows, E01–E22. Columns include evidence ID, claim, citation key, recorded locator, original captured evidence, original interpretation, and reviewer fields for source accuracy, interpretation accuracy, locator accuracy, corrected locator, evidence correction, overlap, and initials/date. |
| Source register | Header plus source rows. Columns: citation key, publication, DOI / source URL, evidence rows, access status, version consulted / stable URL, publication type / peer review verified, notes. |
| Claim synthesis | Header plus C01–C08. Columns: Claim, Assertion, Evidence count, Review focus, Overall verdict, Reviewer synthesis / counterevidence, Required changes. In this file every Overall verdict is `Pending` and every Required changes cell is empty. |
| Problem review | Header plus P01–P06. Columns: ID, Problem statement element, Independent review task, Verdict, Reviewer comments / source, Revision required. In this file every Verdict is `Pending` and every Revision required cell is empty. |

## Three layers, not one approval

- Original independent evidence assessments are the Evidence validation rows, including DC's source, interpretation, and locator checks.
- Consolidated synthesis would be the Claim synthesis and Problem review verdicts. In v1.0 those verdicts are `Pending`. They are not a finished synthesis.
- Final joint author sign-off has not been recorded. Pending synthesis is not joint approval. Accepting candidate gap v0.3 as a provisional hypothesis is a lead-author design decision. It does not close P05 and it does not establish novelty.
