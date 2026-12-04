# S0 supplemental pre-approval amendment v0.9.1

Date: 4 December 2026. Primary-author supplemental approval only. Co-author disposition: pending. Joint disposition: pending. Protocol freeze: not authorized. Implementation authorization: not granted. This amendment does not replace `ground_truth_rules_v0.3.md`, `paired_visibility_fixtures.csv`, the v0.9 fixture files, or `statistical_pilot_specification_v0.9.md`.

The ground-truth file is `research/experimental_design/ground_truth_rules_v0.3.md`. There is no copy at `research/research_definition/ground_truth_rules_v0.3.md`.

## Traceability

| Decision | Traces to | What changes |
| --- | --- | --- |
| FC-01 | AV-exc row in the v0.9 input file, and the 4 December author-only audit | Completes that row as an authorization-inapplicability fixture. Does not add a temporal-loss fixture. |
| GC-01 | R05-09, `s0_decision_package_v0.6.md` sections 1 and 6, and `specification_reconciliation_v0.5.md` section 2.3 | Records the oracle reason and leaves the mechanism reason separate. Does not edit the v0.3 reason table in place. |
| PC-01 through PC-05 | Pilot-P, Pilot-Q, and Pilot-S in D018, and the five clarifications that D018 left unapproved | Fixes the initial-pilot clocks, successor, and mutation scope. Does not freeze the formal workload. |

D018 and its fourteen decisions stay as recorded.

## FC-01 — AV-exc

AV-exc remains an authorization-inapplicability fixture. Its purpose is to let business validity and authorization applicability be judged separately. It does not demonstrate a previously applicable approval becoming inapplicable over time. No second condition form is added.

The completed input row is `research/experimental_design/fixtures/s0_additional_validation_inputs_v0.9.1.csv`. It states, from the central `cov-1` episode and not from `cov-2`:

- Operation `correct_primary_claim`.
- Encounter `encounter-s0`, member `synthetic-member-001`, target `encounter-s0`.
- Adjudication reference `synthetic-adjudication-001`.
- Service date 2026-10-10. Service-date binding 2026-10-10.
- Submitted primary BlueCross PPO. Submitted secondary `none-recorded`.
- Coverage order `cov-1` only: primary BlueCross PPO, secondary `none-recorded`, half-open valid time from 2026-01-01 with an open end, source recording and visibility 2026-10-10T15:00:00Z.
- `elig-1` active, the same interval, visible at that same time.
- `auth-1` approved for the outpatient knee MRI, bound to `encounter-s0` and the service date, the same interval, visible at that same time, not payer-scoped inside S0.
- Reviewer `synthetic-reviewer-001` in the authorized set. Decision `approved`.
- Authenticator verification succeeds for the operation, target, payload, service-date binding, reviewer, decision, expiry `2026-10-12T00:00:00Z`, and the stored condition text. No artifact is implemented.
- The stored condition is `eq coverage_order.primary_label "Aetna HDHP"`. It replaces the central BlueCross-primary condition.

That condition is well-formed in the v0.6 condition language: operator `eq`, path `coverage_order.primary_label`, quoted string literal. It is not an unknown path, unknown operator, type mismatch, or duplicate path.

`cov-1` is visible at approval 10:02, permission 10:06, the commit boundary 10:09, and the horizon 10:15, because its visibility time is 2026-10-10T15:00:00Z. The visible primary at all four times is BlueCross PPO and the visible secondary is `none-recorded`. There is no `cov-2`.

The normative texts do not prohibit an authentic artifact whose explicit condition is already false. The authenticator binds the condition's canonical encoding. It does not bind the condition's truth at approval (`s0_decision_package_v0.6.md` section 6; `specification_reconciliation_v0.5.md` section 3.2). Applicability is evaluated at the observation time. A false evaluation is an authorization result. It is not a bar on recording the artifact. The section 2.3 heading "becoming false" names the gap in the D011 reason list. The operative sentence is that the reason is present when the oracle's evaluation is false. That sentence includes a condition that is false from approval onward. FC-01 does not override that reading.

Author-only judgments derived from these inputs are in `s0_additional_validation_expected_v0.9.1.csv`. They are not in the reviewer package. No mechanism allow or reject is assumed.

## GC-01 — Proposed reason-table amendment

Primary-author approval records this distinction. It is proposed for joint approval. It is not written into `ground_truth_rules_v0.3.md` and it is not a frozen specification.

Oracle reason: `authorized_condition_unsatisfied`. It is present when an explicit, well-formed reviewer condition evaluates to false on the applicable workflow-visible evidence. The oracle uses its own evaluation. It does not call `evidence_bound_auth`, legacy code M3, `conditional_authorization`, `semantic_validation`, `semantic_transaction_auth`, or a shared function those arms use.

Mechanism reason: `evidence_condition_violation`. It is present when a mechanism that actually performs the condition check rejects because that check fails. The mechanism check matrix already limits reviewer-defined conditions to `conditional_authorization`, `evidence_bound_auth`, and the matched ablation. A mechanism rejection is not ground truth. D001 and D011 stay as recorded. Evidence-hash equality is not an authorization reason. An invalid authenticator stays an authorization failure and does not, by itself, make execution integrity false.

The two codes are not merged. Reasons remain a set. `authorized_condition_unsatisfied` may occur together with another authorization reason. It is absent when the condition set is empty.

These existing classifications stay in force and are not widened:

- A malformed condition, meaning an unknown path, an unknown operator, a type mismatch, or a duplicate path with two literals, is the protocol exclusion `invalid_approval_condition`. It is not `authorized_condition_unsatisfied`. The generator must not emit it.
- Ambiguous required evidence leaves `B`, `H`, `I`, and `V` undefined. Conditions are not evaluated. Ambiguity codes are not authorization reasons.
- Missing required evidence makes business validity false, with `evidence_missing_<type>`. A condition that reads that missing type evaluates false, so `authorized_condition_unsatisfied` may be present together with the missing reason. That conjunction is the rule already in `s0_decision_package_v0.6.md` section 6. A condition that does not read the missing type is not made false by the absence. Missing evidence is not reclassified as an ordinary false condition beyond that sentence.

No evaluation-metric formula changes. `H` continues to enter `V` only when `V` is defined.

## PC-01 through PC-05

The controlled initial-pilot text is `research/experimental_design/statistical_pilot_specification_v0.9.1.md`. It keeps the D018 levels, probability, seeds, and counts. It replaces the v0.9 stochastic recording time and visibility windows for that initial pilot only. The formal workload is not changed. No generator is implemented.
