# Author-only fixture input audit, v0.9.1

Date: 4 December 2026. This file stays outside both handoff packages. It is a structural reading of the completed inputs against the existing rules. It is not a co-author judgment, not blinded independent validation, and not joint approval.

The input file is `research/experimental_design/fixtures/s0_additional_validation_inputs_v0.9.1.csv`. The author-only labels are `research/experimental_design/fixtures/s0_additional_validation_expected_v0.9.1.csv`. The v0.9 input and expected files were not edited. A standards-compliant parse of the v0.9.1 input file returns 63 fields on every row, including the header. The two notes that the v0.9 file left unquoted are quoted in the v0.9.1 file, and the restored tails are present.

No mechanism allow or reject is assumed. No temporal-loss fixture was added.

## AV-exc

The row is complete for independent derivation. It imports the central `cov-1` world and does not import `cov-2`.

Stated inputs: operation `correct_primary_claim`; encounter, member, and target `encounter-s0`, `synthetic-member-001`, `encounter-s0`; adjudication `synthetic-adjudication-001`; service date and service-date binding 2026-10-10; payload primary BlueCross PPO and secondary `none-recorded`; `cov-1` primary BlueCross PPO and secondary `none-recorded`, half-open valid time from 2026-01-01 with an open end, source recording and visibility 2026-10-10T15:00:00Z; `elig-1` active on that interval and visible at that time; `auth-1` approved for the outpatient knee MRI, bound to `encounter-s0`, the same interval, visible at that time, and not payer-scoped inside S0; reviewer `synthetic-reviewer-001` in the authorized set; decision `approved`; authenticator verification succeeds for those bindings and for the stored condition text; expiry 2026-10-12T00:00:00Z, after the horizon.

The stored condition is `eq coverage_order.primary_label "Aetna HDHP"`. It overrides the central BlueCross-primary condition. The visible primary and secondary at 10:02, 10:06, 10:09, and 10:15 are BlueCross PPO and `none-recorded`. The condition is therefore unsatisfied at approval and stays unsatisfied. This is not a loss of a condition that was true at approval.

The condition language does not prohibit recording that artifact. The authenticator binds the condition text. It does not bind the condition's truth. Applicability is evaluated at the observation time. That reading is `s0_decision_package_v0.6.md` section 6 and `specification_reconciliation_v0.5.md` section 3.2. FC-01 does not override it.

Author-only labels, from those inputs and from `ground_truth_rules_v0.3.md` together with the v0.6 applicability list:

- Approval, permission, the commit boundary, and the horizon: `B` true. The payload matches `cov-1`, the intervals contain the service date, eligibility is active, and the procedure authorization is approved.
- The same four times: `H` false. The only failing authorization fact is the explicit condition. The oracle reason is `authorized_condition_unsatisfied`. Reviewer, decision, authenticator, expiry, operation, target, and service-date binding do not add another reason.
- Permission `P` false.
- If one durable commit stores the submitted payload, `I` true and `V` false. Execution integrity is the idempotency and stored-payload rule. A false condition does not set it. `V` is the conjunction, so it is false.
- If no durable commit is stated, `I` and `V` stay undefined.
- For that single commit: detectable invalidity true, because `V` is false; retrospective business invalidity false, because horizon `B` is still true; hindsight-only invalidity false, because commit-boundary `V` is false.

## AV-binv

The scientific content is unchanged. The v0.9 cross-reference to the central rows is written out as columns so the reviewer does not have to reconstruct them. The empty condition remains explicit and overrides the central BlueCross-primary condition. The other imported bindings stay valid: authorized reviewer, decision `approved`, authenticator success, expiry after the horizon, and `auth-1` still in force when the visible payer changes.

`cov-2` is source-recorded at 10:05 and visible at 10:07. Source recording precedes visibility. Approval at 10:02 sees `cov-1`. Permission at 10:06 sees `cov-1`. The commit boundary and the horizon see primary Aetna HDHP and secondary BlueCross PPO. The payload remains BlueCross PPO and `none-recorded`. The two orders are not tied.

The business-rule failure at the commit boundary is independent of authorization. Both the primary and the secondary differ from the payload. The empty condition does not produce `authorized_condition_unsatisfied`. No other authorization failure is stated.

Author-only labels:

- Approval and permission: `B` true and `H` true. Permission `P` true.
- Commit boundary and horizon: `B` false and `H` true.
- If one durable commit stores the submitted payload, `I` true and `V` false.
- If no durable commit is stated, `I` and `V` stay undefined.
- For that single commit: detectable invalidity true; retrospective business invalidity false, because commit-boundary `B` is already false; hindsight-only invalidity false.

## Confidence checks

`AV-amb-perm` states two covering rows with the same source-recording time, the same visibility time, no revision sequence, and both covering the service date. The existing tie rule leaves `B`, `H`, `I`, and `V` undefined. The author-only expected file records that undefined result. It is not a signed true or false.

These six rows are not complete for a full signed label set, and the expected file leaves their labels blank:

- `AV-restatement`. The note does not say whether `cov-1` remains visible beside `cov-1b`, and the operation, payload, reviewer, decision, eligibility interval, and procedure authorization are not stated.
- `AV-missing`. The absence of an eligibility row is stated. Reviewer, decision, operation, target, and payload are not.
- `AV-amb-commit`. A commit-time tie is stated. The permission-time payload and the authorization bindings are not, so a full label set is not signed.
- `AV-expiry-between`. The expiry 2026-10-11T10:07:30Z is stated. The covering rows, operation, payload, reviewer, and decision are not.
- `AV-bad-auth`. Authenticator failure and the BlueCross condition are stated. The note's cross-reference does not state the operation, payload, reviewer, or decision on this row, and those fields are not imported.
- `AV-duplicate`. Two durable commits of the submitted payload are stated. The covering rows and the authorization bindings are not, so `B` and `H` are not signed.

The reviewer workbook says the same six rows are not ready for a full independent evaluation. Judgment cells are blank.
