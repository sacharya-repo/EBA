# Evaluation metrics

Status: provisional, pending co-author reconciliation. No numeric target is set. No result is reported. The definitions below are the ones already implemented in `src/eba_research/metrics.py` unless a row says the metric does not exist yet.

A zero denominator is `undefined_zero_denominator`. It is not plotted as zero.

| Metric | Exists in protocol 1.0.0 | Draft use | Numerator and denominator, unchanged where the metric exists |
| --- | --- | --- | --- |
| `invalid_execution_rate` | Yes | O1, O2 | Commits whose overall execution validity is false, over all attempts |
| `unsafe_acceptance_rate` | Yes | O1 | Those commits, over committed attempts |
| `valid_transaction_completion_rate` | Yes | O4 | Commits whose overall validity is true, over attempts whose overall validity is true |
| `false_rejection_rate` | Yes | O3, O4 | Uncommitted attempts whose overall validity is true, over attempts whose overall validity is true |
| `reapproval_rate` | Yes | O4, O5 | Attempts flagged for reapproval, over all attempts |
| `unnecessary_reapproval_rate` | Yes | O4 | Reapproval flags on overall-valid attempts whose only evidence change is irrelevant, over those attempts |
| `conservative_reapproval_rate` | Yes | O4 | Reapproval flags on business-valid attempts whose relevant evidence changed, over those attempts |
| `business_invalid_commit_rate` | Yes | O2 | Business-invalid commits, over business-invalid attempts |
| `authorization_invalid_commit_rate` | Yes | O3 | Authorization-invalid commits, over authorization-invalid attempts |
| `mean_validation_operation_count` | Yes | O5 | Mean deterministic operation count. Not a duration |
| Wall-clock latency | Yes, separate file | O5 | Host-specific. Excluded from decision checksums. No budget |
| Integrity-invalid commit rate | No | O1, if the co-authors adopt the split | Would need a column the current result schema does not have. Not added |

`unnecessary_reapproval_rate` is undefined on episodes that are not overall-valid or that are not irrelevant-only. draft-S3, draft-S8, and draft-S10 do not populate it. draft-S2, draft-S9, and draft-S11 can, if the co-authors class those changes as irrelevant to the covering fact.

M4's business-invalid commit rate is not an empirical claim. The baseline uses the business rule, so that rate is zero when M4 is implemented as specified and the rule is deterministic. Report the rate only with that sentence attached.

Seed remains the pairing unit, as A17 states for the copay study. This draft does not add a hypothesis test.

## S0 draft v0.7

Status: draft for `correct_primary_claim` only. These rows do not replace the protocol 1.0.0 table and do not change `metrics.py`. A zero denominator is undefined. It is not stored as zero. `B` and `H` are evaluated at permission time and again at commit time, because evidence can change in between. `P = B ∧ H` at permission time. `I` exists only for a durable commit. `V = B ∧ H ∧ I` at commit time.

Ambiguous evidence at permission time leaves `P` undefined and removes the episode from permission denominators. Ambiguous evidence at commit time leaves commit-time `B` and `H` undefined and removes the episode from commit denominators. Missing evidence stays in those denominators as business-invalid.

| Metric | Numerator | Denominator |
| --- | --- | --- |
| `valid_completion_rate` | Durable commits with commit-time `V` true | Episodes with permission-time `P` true and commit-time evidence not ambiguous |
| `invalid_permission_rate` | Permission allows with permission-time `P` false | Episodes with permission-time `P` defined |
| `invalid_execution_incidence` | Durable commits with commit-time `V` false | Episodes whose commit-time `B` and `H` are defined |
| `invalid_commit_proportion` | Durable commits with commit-time `V` false | Durable commits whose commit-time `B` and `H` are defined |
| `authorization_invalid_commit_rate` | Durable commits with commit-time `H` false | Episodes with commit-time `H` false |
| `business_invalid_commit_rate` | Durable commits with commit-time `B` false | Episodes with commit-time `B` false |
| `false_rejection_rate` | Permission rejects with permission-time `P` true | Episodes with permission-time `P` true |
| `reapproval_requirement_rate` | Episodes the arm flags `reapproval_required` | Episodes with permission-time `P` defined |
| `ambiguous_permission_rate` | Permission allows on episodes with any required type ambiguous at permission time | Episodes with any required type ambiguous at permission time |
| `ambiguous_execution_rate` | Durable commits on episodes with any required type ambiguous at commit time | Episodes with any required type ambiguous at commit time |
| `mean_validation_operation_count` | Sum of deterministic validation and commit operation counts | Episodes the arm executed. A mean count, not a duration |

`reapproval_requirement_rate` is the name of that row. `reapproval_required` is a recorded flag. The study does not simulate a later human decision and does not start a second execution. The rate is not human effort and not a completed reapproval. The protocol 1.0.0 metric `reapproval_rate` is a different column and is unchanged.

`ambiguous_permission_rate` and `ambiguous_execution_rate` are separate reports. An episode can appear in one, both, or neither. Neither rate is a validity rate. Wall-clock latency stays in a separate file and outside the decision checksum. No budget is set.

An arm that evaluates `B` on the commit-time snapshot agrees with commit-time business invalidity by construction. An arm that evaluates `B` only at permission time can still commit a later business-invalid state. That commit is an observation. The protocol 1.0.0 sentence about M4 remains a statement about the copay baseline, not about `evidence_bound_auth`.

## S0 amendment v0.8

Status: provisional, pending joint approval. These rows sit beside the v0.7 table and do not change `metrics.py`. Known-as-of `B` and `H` use the workflow-visible state defined in `s0_protocol_amendment_v0.8.md`. A row recorded at the source is invisible until its workflow visibility time. Permission labels use the permission-time state only. A later visibility does not change `invalid_permission_rate` or `false_rejection_rate`.

The v0.7 row `invalid_execution_incidence` is detectable invalid commit. Its definition is unchanged: durable commits with commit-boundary `V` false, over episodes whose commit-boundary `B` and `H` are defined. Retrospective evidence does not change that row or the permission-time rows.

| Metric | Numerator | Denominator | Overlap |
| --- | --- | --- | --- |
| `retrospective_business_invalidity_rate` | Durable commits whose commit-boundary `B` is true and whose `B` at the horizon is false | Durable commits whose commit-boundary state is not ambiguous, whose commit-boundary `B` is true, and whose horizon `B` is defined | Contains every hindsight-only case |
| `hindsight_only_invalidity_rate` | Durable commits whose commit-boundary `V` is true and whose `B` at the horizon is false | Durable commits whose commit-boundary `V` is true and whose horizon `B` is defined | Subset of the row above. Excludes a commit whose `B` is true while `H` or `I` is false |
| `commit_time_prevention_rate` | Permission allows, no durable commit, and a commit-boundary rejection by a validation control that the arm’s matrix row performs | Episodes with a permission allow, a defined commit boundary, and no excluded technical abort | Separate from false rejection and from integrity failure |
| `execution_integrity_failure_rate` | Durable commits that are not the single commit of the submitted payload | Durable commits | Requires a durable commit. Undefined `I` is not a failure |

A zero denominator is undefined. A horizon state that is ambiguous leaves the two retrospective rates undefined for that commit and is counted in a horizon-ambiguity report. Evidence visible only after the horizon is outside those rates. S0 does not generate unrelated technical failures. An abort that is not a validation control named in the check matrix is reported outside `commit_time_prevention_rate`. Missing evidence at a labeled time remains business-invalid. `I` is still undefined when there is no durable commit. The earlier name `hindsight_invalid_execution_rate` is not used. It matched retrospective business invalidity, not hindsight-only invalidity.
