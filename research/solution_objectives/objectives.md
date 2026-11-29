# Solution objectives

Status: provisional, pending co-author reconciliation. DSRM Activity 2 working note, 29 November 2026. These are candidate objectives for a solution to the S0 approval-to-execution problem. They are not manuscript prose, not performance targets, and not a claim that a mechanism meeting them would be new.

The implemented questions remain `research/research_questions.md`. The implemented protocol remains version 1.0.0. Nothing here authorizes a code change.

S0 is the master use case in `research/scenarios/master_scenario.md`. A human has approved `correct_primary_claim` after a retroactive coverage-order recording. The solution to be defined would help decide whether that approval still applies when evidence changes before execution.

## Objectives

Each objective names what a later solution would make measurable. No threshold is set. A rate whose denominator is zero stays undefined.

| ID | Objective | What would be measured | What is deliberately not set |
| --- | --- | --- | --- |
| O1 | Separate a business-rule failure from a human approval that no longer applies | Counts of commits where business validity, authorization applicability, and execution integrity disagree | Any maximum acceptable invalid-execution rate |
| O2 | Withhold execution when the synthetic business rule fails on the as-of state for the service date | `business_invalid_commit_rate` on the draft catalogue, if that metric is retained | A required reduction relative to M0 |
| O3 | Withhold execution when the human act does not cover the action that would run | `authorization_invalid_commit_rate` for expiry, operation mismatch, target mismatch, and unauthorized reviewer | A required false-rejection rate |
| O4 | Keep an approval that still applies when a new recording does not change the covering fact for October 10 | `unnecessary_reapproval_rate` where the denominator is defined | A required gap between snapshot-bound and predicate-bound approval |
| O5 | Record the cost of the checks as operation counts, and separately as host-specific wall-clock time | `mean_validation_operation_count` and the existing latency benchmark | A latency budget or a microsecond weight |
| O6 | Reproduce the workload and the mechanism decisions from the seed and the recorded configuration | Decision-field checksum and workload checksum, as `eba reproduce` already does for protocol 1.0.0 | A new checksum definition |

O1–O4 are about the kinds of error the co-authors may later choose to compare. O5 and O6 are about reporting and reproduction. None of them states that the comparison has a known winner.

## Relation to the implemented study

The copay study already measures invalid execution, reapproval, and operation counts for M0–M3. These objectives ask whether that measurement frame can be restated for `correct_primary_claim` without collapsing business validity into the approval check. Decision D001 remains the reason for that separation until the co-authors revise it. Decision D008 still blocks implementation.
