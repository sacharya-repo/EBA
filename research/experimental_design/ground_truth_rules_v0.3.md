# Ground-truth rules v0.3

Status: authoritative S0 ground-truth reference for design documents, as of the v0.8 clarifications on 3 December 2026. Not implemented. `ground_truth.py` still implements protocol 1.0.0. Protocol 1.0.0 is not frozen as an S0 protocol. D001 is unchanged: evidence-hash equality is not authorization validity. D011’s half-open interval takes precedence over the closed interval in `formal_problem_model.md`. `ground_truth_specification.md` is a superseded draft on the signature split.

Decision on signatures: an invalid signature remains an authorization failure. The earlier idea of moving it into execution integrity is withdrawn.

The workload is the synthetic S0 episode. Labels are computed from the finished episode. The generator and the mechanisms do not compute them.

## Business validity

True only when, at execution time, the covering rows for October 10 say all of the following: the payload names that encounter; the covering coverage order has the payload's primary and secondary labels and contains the date of service; covering eligibility is active and contains the date of service; covering authorization is approved for the procedure label and contains the date of service.

The rule does not price the MRI. It does not read an insurer's policy. The 120000-cent deductible is not an input. Illustrative payer labels stay labels.

A concurrent recording that has committed before the execution commit is part of the as-of state. Intervals are half-open. `as_of` orders by recorded UTC timestamp and then by authoritative revision sequence. If two current rows still cover the date of service, the query result is `ambiguous` and the episode is not given a chosen row. Rates exclude ambiguous episodes instead of counting them as zero. The ordering rule is provisional for the S0 design. It is not implemented in protocol 1.0.0.

## Oracle independence

The oracle is a separate specification from every arm in `mechanism_mapping_register.csv`. It must not call `evidence_bound_auth`, legacy code M3, or a shared function that those arms use to decide. Semantic validation (`semantic_validation` and `semantic_transaction_auth`) may later implement the same synthetic business rule the oracle uses for business validity. If they do, agreement on business validity is by construction. Report it as a specification identity, not as an empirical discovery. The oracle still does not call those arms.

## Human authorization applicability

`authorization_valid` is false when any authorization reason is present. Reasons may occur together. The stored value is the full set, not a single primary code.

Authorization reasons:

| Code | When it is present |
| --- | --- |
| `signature_failure` | The artifact signature does not check. This stays an authorization failure. |
| `approval_expired` | Execution time is outside the approval window. |
| `operation_mismatch` | The executed payload hash differs from the approved hash. |
| `target_mismatch` | The executed target is not the approved encounter. |
| `approval_scope_violation` | The executed action is outside the operation type named in the approval. A same-type payload edit is `operation_mismatch`. Both can be present. |
| `reviewer_unauthorized` | The reviewer is outside the authorized set. |
| `not_approved` | The approved flag is false. |

`evidence_condition_violation` is a mechanism reason for `evidence_bound_auth` or legacy M3. It records that a declared evidence dependency no longer matches. It is not an authorization reason. Adding it to `authorization_valid` would make that arm correct by construction.

## Execution integrity

True only when the idempotency key has not already committed and the commit stores the payload submitted for that attempt.

The signature is not this label. A bad signature sets `signature_failure` and leaves this label true when the commit itself is single and stores that attempt. Missing a concurrent evidence change is a business-validity outcome for an arm that does not re-read. It does not set `signature_failure`.

## Overall

Overall execution validity is the conjunction of the three labels. `invalid_execution_rate` uses that conjunction. The implemented code currently folds the signature into authorization validity, so the third label is not yet a separate result column. No column is added here.

Catalogue expectations under an earlier wording are in `research/scenarios/scenario_catalogue.csv`. They are not copied into `tests/scenarios/expected_outcomes.yaml`.
