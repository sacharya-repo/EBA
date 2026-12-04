# Formal problem model

The closed interval later in this sketch is not the S0 query. D011’s half-open rule, `vt_from <= service date < vt_to`, takes precedence. See `formal_problem_model_amendment_v0.8.md`.

Status: provisional, pending co-author reconciliation. This is a design sketch for S0. It does not modify protocol 1.0.0, and it is not a theorem.

Symbols are study labels. They are not attributed to an unread source. `research/problem_identification/claim_evidence_matrix.csv` has no verified passage.

## Times

Four times are distinct. Date of service is a point used on the business-effective axis. It is not a fifth independent clock.

| Symbol | Name | Role in S0 |
| --- | --- | --- |
| VT | Business-effective time | When a coverage, eligibility, or authorization fact applies |
| TT | System-recorded time | When a row is stored or superseded |
| DOS | Date of service | October 10. Selects which VT interval covers the encounter |
| t_a | Human approval time | Instant the reviewer approves `correct_primary_claim` |
| t_e | Execution time | Instant that approved operation would be released |

DOS is not t_a and not t_e. A delay from t_a to t_e does not move DOS. That separation is already assumption A6 for the copay study's `execution_day` and approval clock. This sketch keeps it.

## Records

A revisable evidence row is

`r = (id, payload, vt_from, vt_to, tt_recorded, tt_superseded)`

`tt_superseded` may be absent while the row is current.

The covering row for a service date at a system time t is the row, if one exists, such that

`tt_recorded <= t`, the row is not superseded at t, and `vt_from <= DOS <= vt_to`.

A retroactive revision is a new row whose VT interval contains DOS and whose TT recorded time is later than an earlier row that also covered DOS. The earlier row may then receive a `tt_superseded`. Both rows can remain stored. Which one is covering depends on t.

## Operation

The approved operation is `correct_primary_claim`. Its payload names the encounter, DOS, the original adjudication reference, and the approved primary and secondary labels. The payload hash is the identity of that action. An edited payload is a different action.

## Three judgments

These are independent labels. A mechanism may compute some of them. Ground truth computes all three and does not copy a mechanism's evidence-hash result. See `research/experimental_design/ground_truth_specification.md`.

1. Business validity. The synthetic rule accepts the execution-time payload together with the rows that cover DOS at t_e. The rule does not compute a deductible. The $1,200 figure and the $0 payer payment remain inputs of the initial adjudication, not outputs.
2. Human authorization applicability. The human act still names this execution: authorized reviewer, approved flag, same operation hash, same target, and t_e inside the approval window when expiry is part of applicability. Evidence-hash equality is not this judgment. That exclusion is D001, retained until the co-authors change it.
3. Execution integrity. The artifact signature checks, the commit stores the named action once, and a concurrent recording that lands before the commit is visible to any check the mechanism claimed to perform inside the commit. A broken signature or a double apply fails integrity even when the business rule would accept the payload.

Overall execution validity is the conjunction of the three. Invalid execution, in the existing metric, is a commit where that conjunction is false. The existing code folds signature checks into authorization validity. Splitting them is provisional and is not a change to `ground_truth.py`.

## Problem statement in this notation

Given an approval issued at t_a on a payload and on the covering rows at t_a, and given a bitemporal state that may receive further recordings before t_e, decide whether to release the operation at t_e.

The business defect in S0 is the initial recording that named BlueCross PPO as primary for DOS. The problem this model states is the later decision at t_e. Those are different problems, as `research/scenarios/problem_identification.md` already says.
