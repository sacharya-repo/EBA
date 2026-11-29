# Candidate approval semantics

Status: provisional, pending co-author reconciliation. These are candidate meanings of "the human approval still applies." They are not implementations and not a claim that any of them is new. The implemented flags remain M0–M3 in `approval_mechanisms.py`.

An approval names an operation payload, a target encounter, a reviewer, an approval window `[t_a, t_expiry]`, and the evidence the reviewer was shown at t_a. Applicability at t_e is a question about that act. It is not, by itself, business validity.

## Snapshot-bound

The approval applies only if the evidence rows captured at t_a are still the covering rows at t_e. "Still" can mean the same row version or the same stored payload. A new recording supersedes the approval even when the new payload is identical, if the semantics use version identity. If the semantics use content identity, a restatement with the same payers and the same VT interval does not supersede the approval.

The implemented M2 checks whole-record versions, plus operation, target, policy version, and expiry. That is a snapshot-bound candidate already in the copay study. It is not retargeted at S0 by this note.

## Predicate-bound

The approval applies only if a stated predicate still holds on the covering rows at t_e. The candidate predicate for `correct_primary_claim` is: the covering coverage order at t_e has the approved primary and secondary labels and contains DOS; the covering eligibility is active and contains DOS; the covering authorization is approved and contains DOS and the procedure label.

A field-hash comparison against the values stored at t_a is one way to evaluate that predicate. It is the shape of implemented M3. Re-evaluating the synthetic business rule is a different, stronger predicate and is reserved for the M4 baseline below. Putting the business rule inside M3 would make that mechanism agree with business validity by construction. D001 exists to avoid that for ground truth. The same caution applies to M3 until the co-authors choose otherwise.

## Bounded delegation

The approval is a delegation of one bounded action. The bounds are the operation hash, the target, the reviewer, and the approval window. Conventional transaction-specific authorization is this bound: the execution must be the named transaction, not a later edit of the payload, and it must fall inside the window.

Optional extra bounds, not adopted:

- a content snapshot of the covering rows
- the predicate in the previous section
- an explicit list of fields that may change without ending the delegation

A change outside the stated bounds ends the delegation. A change inside them does not. The bound has to be written down at t_a. It is not inferred after t_e.

## How the candidates differ on S0

| Recording after t_a | Snapshot-bound, version identity | Predicate-bound, approved covering values | Bounded delegation, operation and window only |
| --- | --- | --- | --- |
| Same covering fact recorded again | Ends the approval | Approval still applies | Approval still applies |
| Covering payer order replaced | Ends the approval | Ends the approval | Approval still applies |
| Row whose VT interval does not contain DOS | Ends the approval if the version of a tracked record changes | Approval still applies | Approval still applies |
| Payload edited | Ends the approval | Ends the approval | Ends the approval |
| Approval window elapsed, facts unchanged | Ends the approval | Ends the approval if expiry is included | Ends the approval |

The third column is conventional transaction-specific authorization. It does not look at the coverage order. That is why it is a comparison arm and not a substitute for the business rule.

## M4, stated here so the semantics stay in one place

M4 is the strong semantic-validation baseline proposed in `research/experimental_design/proposed_baselines.md`. At t_e it evaluates the synthetic business rule on the covering rows and it evaluates conventional transaction-specific authorization. Agreement between M4 and business validity is by construction for the business half. It is not an empirical result. M4 is not ground truth: ground truth still labels the episode when M4 is wrong about integrity or about the human act.
