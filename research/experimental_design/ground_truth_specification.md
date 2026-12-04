# Ground-truth specification

Superseded for S0 label rules. The authoritative reference is `ground_truth_rules_v0.3.md`. The signature split in the section “Disagreement with the implemented bundle” below was withdrawn: an invalid signature is an authorization failure, not an integrity failure. This file is kept as the historical draft. Do not delete it and do not apply that split. D011’s half-open interval takes precedence over any closed interval in `formal_problem_model.md`.

Status: historical draft, pending co-author reconciliation. This specification is not implemented. `ground_truth.py` and `business_rules.py` still implement protocol 1.0.0 for `adjust_copay`. Mechanisms must not import this specification's rule. The generator must not import it either. Ground truth is applied after the workload exists.

## Three labels

For each draft episode at t_e:

1. Business validity. Read `as_of(t_e, DOS)` for the coverage order, eligibility, and authorization, including a concurrent recording if one committed before t_e's commit. The synthetic rule returns valid only when all of the following hold:
   - the payload's member, encounter, and adjudication reference name the same encounter
   - the payload's primary and secondary labels equal the covering coverage order
   - that order's VT interval contains October 10
   - covering eligibility is active and contains October 10
   - covering authorization is approved, names the procedure label, and contains October 10
   The rule does not price the MRI and does not interpret BlueCross or Aetna policy. The initial 120000-cent deductible is not an input to this predicate.
2. Human authorization applicability. True only when the reviewer is in the authorized set, the approved flag is set, the executed payload hash equals the approved hash, the target encounter matches, and t_e is inside the approval window. Evidence hashes are not read. A bad signature does not, in this draft, flip this label. See the split below.
3. Execution integrity. True only when the artifact signature checks, the idempotency key has not already committed, and the commit stores the payload that was validated. For draft-S7, integrity stays true if the commit is atomic. Failure to notice the concurrent retraction is a business-validity failure of a mechanism that does not re-read, not an integrity failure of the artifact. If a mechanism claims an in-commit recheck and the test double shows the recheck did not observe the committed row, that test fails the mechanism's contract. It does not relabel integrity of the human act.

Overall execution validity is the conjunction. The existing metric `invalid_execution_rate` uses that conjunction once it exists. Until the code changes, the implemented conjunction is business validity and the current authorization bundle, which includes the signature.

## Disagreement with the implemented bundle

Protocol 1.0.0 treats a bad signature as authorization-invalid. This draft labels draft-S12b as authorization-applicable and integrity-failed, so the two failures can be counted separately. That split is not adopted. D001 is not edited. Co-authors need to accept or reject the split before any test expectation changes.

## Catalogue labels

The labels in `research/scenarios/scenario_catalogue.csv` are the expected ground-truth outcomes under this specification. They are not test results. `collides_with_protocol_1_0_0` is `yes` for every draft-S1 through draft-S12 row because those numbers already mean other situations in `research/experimental_protocol.md`. Expectations must not be copied into `tests/scenarios/expected_outcomes.yaml` until a new protocol version exists.

draft-S6 is business-valid because the edited payload is still permitted by the rule, and authorization-inapplicable because the hash differs. draft-S9 is business-valid because the covering payloads match. draft-S11 is business-valid because `as_of` does not return the non-covering row.
