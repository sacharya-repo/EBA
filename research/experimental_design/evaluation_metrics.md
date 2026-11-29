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
