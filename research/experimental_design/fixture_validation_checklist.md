# Independent fixture validation checklist

Date: 1 December 2026. Status: the review has not been done. D013 does not sign any fixture. Protocol 1.0.0 is unchanged.

The reviewer is not the person who wrote the expected labels. Expected labels are written from the episode text. They are not produced by `approval_mechanisms.py`, `ground_truth.py`, or an S0 arm.

## Files in scope

| File | State |
| --- | --- |
| `fixtures/s0_manual_outcomes.yaml` | Existing labels. Status stays `pending_independent_review` until this checklist is signed for those ids |
| `fixtures/s0_readiness_expected.yaml` | Not created. The reviewer writes it. It is not copied into `tests/scenarios/expected_outcomes.yaml` |

## Every episode

- The episode states the intent, the permission-time rows, and the commit-time rows.
- Expected `P` uses permission-time `B` and `H`. It is omitted when any required type is ambiguous at permission time.
- Expected `V` is present only when the case has a durable commit and commit-time `B` and `H` are defined. It uses commit-time `B`, `H`, and `I`.
- A case with no durable commit has no integrity failure. `I` is omitted.
- Authorization reasons are a set. Hash mismatch is not an authorization reason.
- An invalid signature is an authorization failure.
- No cell contains a rate, a confidence interval, or a mechanism trace.
- Payer names are illustrative. The rows contain no real patient data.

## Readiness cases

| Case | What the expected file must show |
| --- | --- |
| `pilot-concurrency` | Permission-time `P` and commit-time `B` and `H` may differ. Both times are stated |
| `pilot-missing` | Business-invalid. Stays in the business-invalid denominator |
| `pilot-ambiguous` | Permission-time `P` undefined. Listed for `ambiguous_permission_rate`, not for a validity rate. Commit-time ambiguity, if present, is a separate flag for `ambiguous_execution_rate` |
| `pilot-expired` | Authorization-invalid because `t_e > t_expiry`. Business validity stays defined |
| `pilot-bad-signature` | `signature_failure` is an authorization reason |
| `pilot-duplicate` | `I` is false only for a second durable commit of the submitted payload. A rejected second attempt has no `I` |
| `pilot-exc` | `B` true at both times. `H` false because an explicit condition is false |

## Reviewer record

For each id, record agree or disagree, the date, and the reviewer. One disagreement leaves that id unsigned. The file status changes from `pending_independent_review` only when every id in that file is agreed. This checklist does not authorize an implementation run.
