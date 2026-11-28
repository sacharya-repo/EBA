# Changes required before any implementation

Status: proposal for review. None of these changes is approved. Protocol 1.0.0, `src/eba_research`, `config/*.yaml`, `tests/scenarios/expected_outcomes.yaml`, and `manuscript/` stay as they are.

## Synthetic data model

The implemented records are `Member`, `Eligibility`, `BenefitRecord`, `BenefitPolicy`, and `ProposedCorrection`. `ProposedCorrection` stores one integer field change. `ExperimentConfig` rejects a domain that does not allow `adjust_copay`.

An approved S0 implementation would add synthetic records, without removing the copay records until a migration is itself approved:

- Encounter: identity, member, service date, procedure label.
- Adjudication snapshot: reference, recorded primary payer label, deductible cents, payer-payment cents.
- Coverage-order row: primary label, secondary label, `valid_from`, `valid_to`, `recorded_at`, `superseded_at`, version.
- Authorization row: status, procedure label, the same two time axes, version.
- Eligibility row: the existing window, plus `recorded_at` and `superseded_at` if eligibility revisions are bitemporal.
- Proposal payload for `correct_primary_claim`: encounter, service date, original adjudication reference, approved primary label, approved secondary label.

`dependency_values` would grow a branch for that operation. The copay and coinsurance branches would remain for the current tests.

Mutations would be explicit recordings, not in-place edits that forget the prior row. The catalog to add, if approved, is the set used by proposed S2–S11: administrative note, covering-order replacement, covering-interval edit, same-fact restatement, non-covering recording, eligibility inactivation, and authorization revocation. Payload edit and expiry stay separate probabilities, as they are now.

## Ground-truth evaluator

`business_rules.is_business_valid` would gain a rule for `correct_primary_claim`. The proposed rule, applied to the execution-time payload and to the rows selected as of execution:

- the member, encounter, and proposal refer to the same encounter
- the selected eligibility covers the service date and is active
- the selected coverage order covers the service date and matches the approved primary and secondary labels
- the selected authorization covers the service date and the procedure and is approved

The rule would not compute a deductible. It would not read BlueCross or Aetna policy.

`ground_truth.evaluate` would keep authorization validity as it is defined now: authorized reviewer, intact HMAC, approved flag, same operation hash, same target, and expiry when `ground_truth_expiry_in_authorization` is true. It would not add evidence-hash equality. Mechanisms would still be forbidden to import `business_rules` or `ground_truth`.

The new selection step is an as-of read: among rows recorded and not superseded at the execution system time, choose the row whose business-effective interval contains the service date. `materialize_execution_state` does not do that read today. It applies a mutation to the current snapshot.

## Experimental configuration

A new profile file would be required. `config/smoke.yaml`, `config/standard.yaml`, `config/extended.yaml`, and `config/ablation.yaml` encode protocol 1.0.0 and should not be rewritten in place.

The new profile would need its own scenario namespace or a new protocol version, because proposed S1–S12 use labels that already mean something else. It would need its own mutation weights. The current validator accepts only `eligibility_inactive`, `policy_invalidate`, `policy_widen`, `eligibility_extend_termination`, `member_admin`, and `benefit_coinsurance`.

Volatility can stay "the probability of one evidence mutation between approval and execution" only if the mutation catalog is redefined and the decision is logged. That would be a successor to D002, not a silent edit.

`concurrent_mutation_name` would need a covering-order retraction for proposed S7. The SQLite pattern can stay: a second connection commits after validation and before `BEGIN IMMEDIATE`. The row it writes would be bitemporal coverage evidence.

Metrics in `metrics.py` can be reused if business validity, authorization validity, and overall validity keep their current roles. No new metric is proposed. Denominators that are zero for a scenario remain undefined.

## What does not need to change to preserve the comparison

M0 through M3, the check order, D001, and the separation of business validity from authorization validity are the comparison this proposal wants to reuse. Implementation should extend the evidence those checks read. It should not weaken M0 or M1, and it should not make M3 correct by putting the dependency comparison into ground truth.

## Manuscript

A title and questions are proposed in `proposed_title_and_questions.md`. `manuscript/paper.tex` and the section files should not be edited until those words are approved. The manuscript still describes benefit-record corrections.
