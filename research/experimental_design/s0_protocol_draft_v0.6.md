# S0 protocol draft v0.6

Date: 1 December 2026. Status: draft for the proposed `correct_primary_claim` study. Not protocol 1.0.0. Not implemented. Not frozen. Sample size is not frozen. The normative resolutions are in `research/research_definition/s0_decision_package_v0.6.md`. This draft does not edit the copay protocol, the copay code, historical results, frozen scenario identifiers, or tests.

The incoming outline stopped at the comparison heading. This draft specifies research questions, objectives, and the comparison, and the measurement rules those items use. It does not add a statistical model.

## 1. Research questions and objectives

The questions are the candidate list in `research/research_definition/research_questions_v0.3.md`. They do not replace `research/research_questions.md`.

| ID | Question | Objective | Measurement in this draft |
| --- | --- | --- | --- |
| RQ1 | When covering evidence for the date of service changes between approval and execution, under what conditions does the prior human approval still apply? | O1, O3 | `H` from the episode intent. Authorization-invalid commits. Invalid permissions that are authorization failures |
| RQ2 | How do the arms differ in committing an execution that is not overall-valid? | O2 | Invalid execution. Business-invalid commits. Agreement of an arm that calls `B` with business invalidity is identity, not a finding |
| RQ3 | What reapproval, false-rejection, and validation-work differences accompany those arms? | O4, O5, O6 | False rejection as a permission reject. Reapproval counts. Mean validation operation count. Wall-clock stays outside the decision checksum |

No rate is predicted. A zero denominator is undefined. O3 includes `signature_failure` and, under this draft, `authorized_condition_unsatisfied`. Reproduction from the seed and the recorded configuration stays a requirement outside O1–O6.

The legally correct payer, the patient liability, and clinical appropriateness are outside the questions. The deductible and the zero payer payment are inputs.

## 2. Comparison

One intent is issued for each episode. Every arm is scored against the same `B`, `H`, and `I`. Arms that do not store reviewer conditions are still scored on those conditions.

The S0 arms are `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, `conditional_authorization`, and `evidence_bound_auth`. Stored copay labels M0–M3 are not renamed. Code M3 is not `evidence_bound_auth`. `conditional_authorization` is the additional conventional comparator: business validity, transaction identity, target, date-of-service binding, approval window, and explicit predicates, without manifest binding.

`conditional_authorization` and `evidence_bound_auth` are not the same function under the matrix. They become the same function only if a later revision gives them the same checks. This draft does not drop the business rule or the predicates from `conditional_authorization` to keep them apart. If their check sets are later made identical, one arm is removed.

Episode classes Eq, Mat, Inv, and Exc are the design classes in `specification_reconciliation_v0.5.md`, read with this matrix. They are not frozen S1–S11 and they are not implemented fixtures.

### 2.1 Check matrix

`Y` means the arm performs the check. `N` means it does not. `F` means the arm fail-closes when the row it needs is not unique. `S` means the shared commit substrate. `via B` means the business-validity predicate produces the fail.

| Check | boolean | time-bound | version-bound | semantic validation | semantic transaction auth | conditional authorization | evidence-bound auth |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Approval decision | Y | Y | Y | N | N | Y | Y |
| Reviewer authorization | N | N | N | N | N | N | Y |
| Cryptographic authenticator | N | N | N | N | N | N | Y |
| Operation type | N | N | Y | N | Y | Y | Y |
| Payload hash | N | N | Y | N | Y | Y | Y |
| Target | N | N | Y | N | Y | Y | Y |
| Date-of-service binding | N | N | N | N | N | Y | Y |
| Approval expiry | N | Y | Y | N | Y | Y | Y |
| Evidence versions | N | N | Y | N | N | N | N |
| Policy version | N | N | Y | N | N | N | N |
| Dependency-field hashes | N | N | N | N | N | N | Y |
| Business rule validation | N | N | N | Y | Y | Y | N |
| Reviewer-defined conditions | N | N | N | N | N | Y | Y |
| Missing evidence | N | N | F | via B | via B | via B | Y |
| Ambiguous evidence | N | N | F | F | F | F | F |
| Commit-time concurrency validation | N | N | N | N | N | N | Y |
| Idempotency | S | S | S | S | S | S | S |

Version-bound matches code M2's enabled checks, plus fail-closed behavior when S0 cannot supply a unique row. Historical M3 adds reviewer, authenticator, dependency hashes, and an in-transaction recheck, and does not evaluate the S0 business rule or the reviewer predicates.

The oracle does not import any cell of this matrix. An arm that has `Y` on business-rule validation agrees with `B` by construction. An arm that has `Y` on reviewer-defined conditions agrees with `H` on those conditions only when its evaluator is a different procedure from the oracle. This draft requires separate procedures.

## 3. Ground truth

Required evidence types are `coverage_order`, `eligibility`, and `authorization`. Each has its own `unique`, `missing`, or `ambiguous` result under the half-open UTC query. An absent transaction-time end means the row is still current. Ties after `(tt_recorded, revision_sequence)` are `ambiguous`.

`B` is the synthetic rule on unique covering rows. Any `missing` type makes `B` false. The rule does not price the MRI.

`H` is the intent test in the decision package. It does not require hash equality.

`I` is defined only when a durable commit exists, and is true when that commit is the single commit of the submitted payload. A permission reject does not make `I` false.

`V = B ∧ H ∧ I` when every required type is `unique` or `missing`. Any `ambiguous` type leaves `V` undefined and suspends the episode.

## 4. Outcomes and rates

Permission, attempt, durable commit, and commit-time rejection are four events. Invalid permission is an allow with `V` false and does not require a commit. Invalid execution is a durable commit with `V` false. False rejection is a permission reject with `V` true. A commit abort after an allow is not a false rejection and, without a durable commit, is not an invalid execution.

Primary denominators use episodes with `V` defined. Suspended episodes are excluded and reported separately. Their permission rate is allows over suspended episodes. Their execution rate is durable commits over suspended episodes. Both are undefined when no episode is suspended.

## 5. Condition language

Conditions are a sorted conjunction of `eq` and `contains_dos` over the closed path list in the decision package. The canonical UTF-8 document is what the intent signature covers. Empty is valid. Malformed conditions are protocol exclusions, not authorization outcomes. Ambiguous types are not evaluated.

## 6. Workload boundary

The operation is `correct_primary_claim`. Identifiers stay `draft-*` until a later protocol version. The copay salt is not reused. The D011 pilot grid and candidate formal grid remain unfrozen proposals. This draft does not select seeds and does not authorize a run.

## 7. Safeguards

Do not treat this file as a replacement for `research/experimental_protocol.md`. Do not copy it into `tests/scenarios/expected_outcomes.yaml`. Do not claim that a gap has been established.
