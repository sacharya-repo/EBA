# Normative rules for the S0 additional-fixture derivation

These rules are the reading material for the input-only review. Applying a rule to a fixture is a derivation. It is not joint approval of the rule, not a protocol freeze, and not authorization to implement.

Where two sources disagree, record the disagreement in the reasoning cell and say which source you used. Canonical reconciliation of those sources is still open. This sheet does not close it.

## Clocks and visibility

Business-effective time is when a coverage, eligibility, or authorization fact applies. When a fixture states a service date, use that date on this axis.

Source recording time is when the source records the row. A later source revision can name an earlier business-effective interval.

Workflow visibility time is when the row enters the executing workflow’s readable store. A row is visible at time \(t\) only when its workflow visibility time is at or before \(t\).

Human approval time, permission time, the commit boundary, and the retrospective horizon are distinct. The commit boundary remains defined when no durable commit occurs. The horizon is the later instant for retrospective business validity. Evidence visible only after the horizon is outside that label.

Source-side supersession does not hide a predecessor in the workflow view until the successor row is itself visible. Between source recording and visibility, the workflow still sees the predecessor when that predecessor is visible and no other visible row supersedes it.

This visibility rule is pending joint approval. Use it for this derivation. A fixture column that states the visible primary at a named time is an input. A note that states a visibility timestamp is an input. If those inputs disagree, say so and do not invent a third state.

Intervals are half-open. `as_of` orders by recorded UTC timestamp and then by authoritative revision sequence. Payer names are illustrative labels.

## Business validity

`B` is business validity on the workflow-visible state at the named time.

From `ground_truth_rules_v0.3.md`: business validity is true only when, at the observation time, the covering rows for the service date say all of the following: the payload names that encounter; the covering coverage order has the payload’s primary and secondary labels and contains the date of service; covering eligibility is active and contains the date of service; covering authorization is approved for the procedure label and contains the date of service.

The rule does not price the procedure and does not read an insurer’s policy. A concurrent recording that is visible at the observation time is part of the state used for that time.

Missing means no visible current covering row of a required type. Business validity is then false, and the episode stays in the business-invalid denominator.

Ambiguous means the visible current rows are tied under the ordering rule. No covering row is chosen. `B` and `H` are undefined at that time. A permission-time tie and a commit-time tie are separate. Do not score a tie as business-invalid or authorization-invalid.

Use a referenced central row only when the fixture note explicitly incorporates it. Do not fill a blank binding from the central pair, and do not fill one fixture from another, unless the note says to.

## Human authorization applicability

`H` is authorization applicability at the same named time. A false business result does not by itself make `H` false.

From `s0_decision_package_v0.6.md`: `H` is false when any of these hold on the authorization intent: the decision is not approved; the reviewer is outside the authorized set; the authenticator fails; the observation time is after expiry; the executed operation type is outside scope; the payload hash differs; the target differs; the request date of service differs from the service-date binding; or the oracle’s own condition evaluator finds a stored condition false. The condition case is the proposed reason `authorized_condition_unsatisfied`. An empty condition set does not produce that reason.

The v0.8 amendment says `H` is false only when that condition evaluator finds the stored condition false on the visible row, and that an empty condition set would leave `H` true while `B` is false. The amendment also names `ground_truth_rules_v0.3.md` as the authoritative label reference. That file’s reason table includes signature failure, expiry, operation mismatch, target mismatch, scope, an unauthorized reviewer, and a decision that is not approved. It does not list a reviewer-condition reason. R05-09 still has status `proposed_v0.5` and says the reason set does not capture a reviewer condition becoming false.

Apply the decision-package list, including a stored condition that the inputs show to be false, and including the empty-set exception. If you instead treat the amendment sentence as an exhaustive list, or you refuse the condition reason because it is absent from the reason table, write that assumption. Do not silently drop expiry, authenticator failure, or the other decision-package reasons.

Evidence-hash equality is not an authorization reason. `evidence_condition_violation` is not an oracle authorization reason.

## Synthetic readings used by fixtures that state them

`none-recorded` is an explicit synthetic domain value. It means the fixture has no recorded secondary payer on that order or payload. It is not missing evidence, not an ambiguous tie, and not a claim that secondary coverage does not exist in the world.

Where a fixture uses `elig-1` and `auth-1` as the central rows, `elig-1` is active and its half-open interval contains 10 October 2026, and `auth-1` is approved for the outpatient knee MRI, bound to `encounter-s0` and that service date, and not payer-scoped inside S0. A change of visible primary payer does not replace or revoke `auth-1`. This is a simplifying synthetic assumption. It is not a real-world payer rule. Apply it only where the fixture identifies those rows.

Where a fixture states that authenticator verification succeeds or fails, that stated result is the verification outcome for the row. A failed verification is an authorization failure. It is not, by itself, an execution-integrity failure. The central word `checks`, if imported, means the synthetic approval artifact verifies successfully for the central operation, target, payload, service-date binding, reviewer, approved decision, and expiry stated on the central input rows. No artifact is implemented here.

An explicit `eq` condition is part of the recorded intent. It is not inferred from the payload. The payload may name a payer when the condition is absent or when the condition names a different payer.

These readings are pending joint approval.

## Permission, integrity, and overall validity

`P = B AND H` at permission, using only evidence visible then. If `B` or `H` is undefined at permission, `P` is undefined.

A later row does not relabel the permission judgment or the commit-boundary known-as-of judgment.

`I` is execution integrity. It is evaluated only when a durable commit exists. It is undefined when no durable commit occurs. When a durable commit exists, `I` is true only when the idempotency key has not already committed and the commit stores the payload submitted for that attempt. A rejected attempt that does not commit has undefined `I`. A bad authenticator does not set `I`.

`V = B AND H AND I` uses visibility at the commit boundary and exists only with a durable commit. If there is no durable commit, do not assign `V` and do not assign an invalid-commit category.

Known-as-of labels stay the labels of their own time. Retrospective evidence does not change them.

## Outcome categories

Use these names only when the inputs and the rules support them. Leave the cell blank when they do not.

Detectable invalid commit: a durable commit with `V` false on the commit-boundary view.

Retrospective business invalidity: a durable commit whose commit-boundary `B` is true and whose `B` at the horizon is false.

Hindsight-only invalidity: a durable commit whose commit-boundary `V` is true and whose `B` at the horizon is false. It is the subset of retrospective business invalidity in which `H` and `I` are also true at the commit boundary.

False rejection: a permission reject with `P` true. This review does not ask for a mechanism decision, so leave this category unused unless you are recording a definition you considered.

Integrity failure: a durable commit that is not the single commit of the submitted payload.

Commit-time prevention and unrelated technical failure are not facts supplied by these fixtures. Do not invent them.

## What stays undefined

Write `undefined` only when a rule above assigns undefined: an ambiguous tie for `B` and `H` at that time, `P` when permission-time `B` or `H` is undefined, and `I` and `V` when no durable commit exists.

When a required fact is absent and no note imports it, leave the affected judgment blank and name the missing fact in the reasoning. Blank means the inputs do not determine the judgment. `undefined` means the rules determine that the judgment has no value. Do not use one of those marks for the other.
