# Normative rules for the S0 additional-fixture derivation, v0.9.1

These rules are the reading material for the input-only review. Applying a rule is a derivation. It is not joint approval, not a protocol freeze, and not authorization to implement. Joint approval of these rules is still open. If you reject a rule, say so in the reasoning cell and do not silently replace it.

## Clocks and visibility

A row is visible at time t only when its workflow visibility time is at or before t. Source recording alone does not make a row visible. A source successor does not hide its predecessor in the workflow view until the successor itself is visible.

Intervals are half-open. `as_of` orders by recorded UTC timestamp and then by revision sequence. If the visible current rows that cover the service date are tied on that key, the result is ambiguous and no row is chosen.

A column that states the visible primary or secondary at a named time is an input. A timestamp in the same row is an input. If they disagree, say so.

Use a referenced central row, or another fixture's evidence rows, only when the note explicitly says to. The central-pair sheet has input columns only.

## Business validity

`B` is business validity on the workflow-visible state at the named time.

It is true only when the covering rows for the service date say all of the following: the payload names that encounter; the covering coverage order has the payload's primary and secondary labels and contains the service date; covering eligibility is active and contains the service date; covering procedure authorization is approved for the procedure and contains the service date.

Missing means no visible current covering row of a required type. Business validity is then false.

Ambiguous means the visible current rows are tied. `B` and `H` are undefined at that time. A permission-time tie and a commit-time tie are separate. Do not score a tie as business-invalid or authorization-invalid. If any required type is ambiguous, `B`, `H`, `I`, and `V` are undefined.

`none-recorded` is an explicit domain value meaning no secondary payer is recorded on that order or payload. It is not missing evidence, not a tie, and not a claim that secondary coverage does not exist.

Where a row identifies central `elig-1` and `auth-1`, `elig-1` is active and its interval contains 10 October 2026, and `auth-1` is approved for the outpatient knee MRI, bound to `encounter-s0` and that service date, and not payer-scoped. Apply that reading only where the row identifies those records. A change of visible primary payer does not replace or revoke `auth-1`. This is a synthetic assumption, not a real-world payer rule.

## Human authorization applicability

`H` is authorization applicability at the same named time. A false business result does not by itself make `H` false.

`H` is false when any of these hold: the decision is not approved; the reviewer is outside the authorized set; authenticator verification fails; the observation time is after expiry; the operation is outside scope; the payload is not the approved payload; the target differs; the service date differs from the service-date binding; or a stored explicit condition evaluates to false.

The oracle name for a well-formed explicit condition that evaluates to false is `authorized_condition_unsatisfied`. The oracle evaluates the stored condition on the workflow-visible evidence. It does not take a mechanism rejection as the answer.

`evidence_condition_violation` is a mechanism reason. It is used when a mechanism that actually performs the condition check rejects because that check fails. It is not an oracle reason. Do not treat the two names as one code.

An empty condition set does not produce `authorized_condition_unsatisfied`.

Authenticator verification and condition truth are different questions. Verification can succeed for the bound operation, target, payload, service date, reviewer, decision, expiry, and condition text while the condition evaluates to false on the visible evidence. A failed verification is an authorization failure. It does not, by itself, decide execution integrity.

Evidence-hash equality is not an authorization reason.

A malformed condition, meaning an unknown path, an unknown operator, a type mismatch, or the same path with two literals, is not a false-condition result. The condition in these fixtures is the `eq` form on a path in the stated language. Do not invent another condition form.

Do not evaluate conditions when a required evidence type is ambiguous.

A missing required type makes business validity false. A condition that reads that missing type evaluates false and may be recorded together with the missing-evidence reason. A condition that does not read the missing type is not made false by that absence.

## Permission, integrity, and overall validity

`P = B AND H` at permission, using only evidence visible then. If `B` or `H` is undefined at permission, `P` is undefined.

A later row does not relabel the approval-time, permission-time, or commit-boundary judgment.

`I` is evaluated only when a durable commit exists. It is undefined when no durable commit is stated. When a durable commit exists, `I` is true only when the idempotency key has not already committed and the commit stores the payload submitted for that attempt. A second durable commit of that payload has `I` false. A rejected attempt that does not commit has undefined `I`. Authenticator failure does not set `I`.

`V = B AND H AND I` uses the commit-boundary view and exists only with a durable commit. If no durable commit is stated, do not assign `V` and do not assign an invalid-commit category.

## Outcome categories

Use a category name only when the inputs and the rules support it.

Detectable invalid commit: a durable commit with `V` false on the commit-boundary view.

Retrospective business invalidity: a durable commit with `B` true at the commit boundary and `B` false at the horizon.

Hindsight-only invalidity: a durable commit with `V` true at the commit boundary and `B` false at the horizon.

## Undefined and blank

Write `undefined` only when a rule assigns no value: an ambiguous tie, `P` when permission-time `B` or `H` is undefined, and `I` or `V` when no durable commit is stated or when ambiguity suspends them.

When the input status says the row is not complete, judge only the facts the cells state. Name every missing fact in the reasoning. Leave the affected judgment blank. Blank means the inputs do not determine the judgment. Do not borrow an unstated row.
