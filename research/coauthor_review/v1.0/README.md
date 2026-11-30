# Co-author validation v1.0

The file `EBA_Coauthor_Validation_v1.0.xlsx` is a byte copy of the workbook dated as v1.0. SHA-256: `d15919145cd68babea832079bfeb66b14ad4731ba513f7899cd838dedc0a533d`. It is the original independent review. Do not edit it in place. A later round gets a new version directory.

`reconciliation_register.csv` lists every Claim synthesis row (C01–C08), every Problem review row (P01–P06), and every evidence row (E01–E22). Verdict text is copied from the workbook. `adopted_as_resolved` is `no` on every row.

`corrective_actions.csv` lists open actions only. Claim and problem verdicts in the workbook are `Pending`, and their required-change cells are empty, so those actions stay open. Evidence actions exist where source accuracy, interpretation accuracy, or locator accuracy is not `Confirmed`, or where the reviewer wrote a correction. Resolution cells are empty.

Reviewer initials on the evidence sheet are DC, with dates 11-28-2026 and 11-29-2026. The workbook's review guide says the workbook returns to the lead author. The action owner is therefore `lead author`. That assignment does not mark the finding resolved.

Row-level checks and the claim-level synthesis are different. Several evidence rows are `Confirmed` on all three checks. C01–C08 and P01–P06 are still `Pending`. A confirmed evidence row is not an overall claim verdict.
