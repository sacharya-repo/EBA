# Research questions v0.3

Status: candidate, pending researcher approval. These questions do not replace `research/research_questions.md`. The implemented questions remain the ones the current copay experiment tests. No result is stated.

The setting is the synthetic S0 episode: a human has approved `correct_primary_claim` for the October 10 MRI after the revised coverage order was recorded. Business-effective time, system-recorded time, approval time, and execution time stay distinct.

## RQ1 — Authorization applicability

When the covering evidence for the date of service changes between approval and execution, under what conditions does the prior human approval still apply to `correct_primary_claim`?

An answer would use the human-authorization-applicability label in `ground_truth_rules_v0.3.md`. It would not use evidence-hash equality as that label. Decision D001 still stands.

## RQ2 — Execution safety

How do the comparison mechanisms differ in committing an execution that is not overall-valid?

An answer would use `invalid_execution_rate` and `business_invalid_commit_rate` on a workload that has been run and reviewed. No rate is predicted here.

## RQ3 — Operational trade-offs

What reapproval, false rejection, and validation-work differences accompany the mechanisms that RQ1 and RQ2 compare?

An answer would use `reapproval_rate`, `unnecessary_reapproval_rate`, `conservative_reapproval_rate`, `false_rejection_rate`, and `mean_validation_operation_count`. Wall-clock time stays host-specific and outside the decision checksum. No budget is set.

## Outside these questions

The legally correct primary payer, the correct patient liability, and clinical appropriateness are outside the questions. The $1,200 deductible and the $0 payer payment remain scenario inputs.
