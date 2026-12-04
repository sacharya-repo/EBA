# Author-only fixture input audit, 4 December 2026

Structural audit of the additional-fixture inputs. Prepared for the primary author. This is not independent human verification, not co-author review, and not a signed oracle result.

The inputs inspected are the raw lines of `research/experimental_design/fixtures/s0_additional_validation_inputs_v0.9.csv` and the Inputs sheet of `research/coauthor_review/v0.8/S0_Additional_Fixture_Review_v0.9.xlsx`. The expected-outcome CSV was not used to fill a missing input and is not reproduced here. No fixture row was edited.

Two notes contain commas and are not quoted, so a strict CSV parse keeps only the text before the first of those commas. The remainder is still on the raw line. `AV-amb-perm` continues: visibility at that time, no `revision_sequence`, and both rows cover the service date. `AV-bad-auth` continues: the condition is the BlueCross primary condition. The v0.8 workbook has the same truncated parse. It was left unchanged. The v0.9 reviewer workbook joins those trailing fields back into the note. That restores the raw line. It does not add a fact that is not on the line, and it does not change the source file.

Normative texts used, without treating them as a reconciled specification:

- Business validity, half-open intervals, `as_of` ordering, execution integrity, and the authorization-reason table in `ground_truth_rules_v0.3.md`.
- The human-authorization paragraph in `s0_decision_package_v0.6.md` section 1, including `authorized_condition_unsatisfied` and the statement that an empty condition set does not produce that reason.
- Visibility, supersession, missing evidence, ambiguous evidence, `P`, `I`, `V`, and the condition paragraph in `s0_protocol_amendment_v0.8.md`.
- C08-A through C08-D in `s0_preapproval_clarifications_v0.9.md`.
- R05-09 in `approval_decision_register_v0.5.md`, whose status is still `proposed_v0.5`. It says the D011 reason set does not capture a reviewer condition becoming false and proposes `authorized_condition_unsatisfied`.

Specification ambiguity that applies to both blocking fixtures: `ground_truth_rules_v0.3.md` is named as the authoritative label reference, and its reason table has no reviewer-condition code. The decision package and the v0.8 amendment do state a condition rule. R05-09 records that gap as still proposed. Canonical reconciliation is an open gate. This audit does not choose a winner. Where the conclusion below depends on the condition rule, it says so.

C08-A through C08-D are primary-author approved and are not jointly approved. The central fixture file still says `checks` and still marks the synthetic fields. Importing a central field is allowed in this audit only where the additional-fixture note says to import it.

## AV-exc

### Stated inputs

Service date 2026-10-10. Workflow day 2026-10-11. Approval 2026-10-11T10:02:00Z. Permission 2026-10-11T10:06:00Z. Commit boundary 2026-10-11T10:09:00Z. Horizon 2026-10-11T10:15:00Z. Visible primary at permission: BlueCross PPO. Visible primary at commit: BlueCross PPO. Reviewer condition: `eq coverage_order.primary_label "Aetna HDHP"`. Authenticator verification: succeeds. Expiry: 2026-10-12T00:00:00Z. Eligibility: `elig-1 active`. Note: no `cov-2`; payload primary remains BlueCross PPO and secondary `none-recorded`; the condition is explicit and is not inferred from the payload.

There is no approval-time visible-primary cell.

### Input completeness

The condition can be compared with the two stated visible primaries. The payload primary and secondary are stated. Expiry is after permission, the commit boundary, and the horizon. The authenticator result is stated as success.

The row does not state the operation, the target encounter, a payload hash, the coverage-order identifier, the coverage-order secondary label, the coverage-order valid-time interval, source-recording time, visibility time, or revision sequence. It does not state the eligibility interval or eligibility visibility. It does not mention procedure authorization. It does not state the reviewer, authorized-set membership, approval decision, or a service-date binding distinct from the service date. The note does not say that the other rows are the central pair’s rows.

Business validity, under `ground_truth_rules_v0.3.md`, also requires that the payload name the encounter, that the covering order contain the service date and carry the payload’s primary and secondary labels, that covering eligibility be active and contain the service date, and that covering procedure authorization be approved for the procedure and contain the service date. Those facts are not on this row. `elig-1 active` does not state the interval. C08-C states that interval for the central pair, and this row does not incorporate the central pair.

Input completeness: insufficient for an independent derivation of business validity, and insufficient for a full authorization judgment. Sufficient to evaluate the stated explicit condition against the stated visible primaries at permission and at the commit boundary.

### Approval-time applicability

The condition requires the visible primary label Aetna HDHP. Both stated observation times show BlueCross PPO. The note says there is no `cov-2`, so the row records no successor that could have changed the primary. Nothing on the row shows an Aetna order at 10:02. The approval-time primary is not separately tabulated, so the approval-time reading is an inference from the absence of `cov-2` and from the only stated covering primary. On that inference the condition was already unsatisfied when approval was granted.

### Temporal consistency

Permission and the commit boundary state the same visible primary. No coverage event is placed between them. The row does not show a condition that held and then became false.

### Intended experimental distinction

The row’s role and origin name a business-validity versus authorization-applicability separation, and they point at `pilot-exc`. The implementation plan describes `pilot-exc` as business validity holding at permission and at commit while an explicit `eq` condition is false. That narrower reading needs a stable false condition, which the stated primaries support, and it needs business validity, which this row does not supply.

It does not support a demonstrated loss of previously valid authorization. The condition is an authorization-inapplicability case on the stated inputs: the explicit condition conflicts with the only stated covering primary, including at approval on the inference above.

A temporal loss that keeps business validity true cannot be made by editing only this condition’s clock. The condition is true only when the covering primary is Aetna HDHP. Business validity, for the stated BlueCross PPO payload, requires the covering primary to be BlueCross PPO. Those two states do not occur together. A later change of primary that falsifies the Aetna condition is the state in which the payload can match, and the earlier state in which the Aetna condition holds is the state in which the payload does not match.

### Specification ambiguity

Approval-time evidence is not a column. The coverage order that is supposed to make business validity true is not specified. The condition rule used to turn the Aetna mismatch into an authorization failure is in the amendment and the decision package, and it is absent from the `ground_truth_rules_v0.3.md` reason table.

### Correction

A correction or a completed restatement requires author approval. The fixture was not modified.

A temporal loss-of-applicability fixture is absent. It is required only if the blocking claim is that a previously applicable explicit condition later becomes inapplicable while business validity remains true. The current `pilot-exc` sentence does not say that. The authors have to confirm which claim AV-exc is for.

Proposed separate fixture, for author confirmation, not created and not approved:

- Identifier reserved in this note as `AV-cond-loss`.
- Same clocks as AV-exc.
- Payload primary BlueCross PPO and secondary `none-recorded`, held fixed.
- Visible primary BlueCross PPO at approval, permission, and the commit boundary, with no change to primary, secondary, eligibility, or procedure authorization.
- Authenticator success and expiry after the horizon, as on AV-exc, if the authors restate those bindings in full.
- An explicit condition that is true at 10:02 and at 10:06 and false at 10:09, on a fact the business-validity rule does not read.

No such fact exists in the v0.9 condition vocabulary, which uses `eq coverage_order.primary_label` only. The authors have to name the fact before a row can be written. Until then, `AV-expiry-between` is the only current input that places an authorization binding change between permission and the commit boundary while saying the covering rows do not change. That binding is expiry. It is a confidence check. It is not redesignated as the explicit-condition case, and it has the same class of missing encounter, reviewer, and procedure-authorization cells unless a note imports them. Its note does not import the central pair.

## AV-binv

### Stated inputs

Same clocks as AV-exc. Visible primary at permission: BlueCross PPO. Visible primary at commit: Aetna HDHP. Reviewer condition: empty. Authenticator verification: succeeds. Expiry: 2026-10-12T00:00:00Z. Eligibility: `elig-1 active`. Note: `cov-2` visible at 2026-10-11T10:07:00Z; the empty condition set is explicit; the other rows are the same as the central pair.

### Input completeness

The row is not self-contained. The note supplies the missing operation, payload, coverage orders, eligibility interval, procedure authorization, reviewer, decision, target, and service-date binding by reference to the central pair. That cross-reference is explicit. The central input columns, without outcome columns, are the referenced specification.

Imported central facts used here: operation `correct_primary_claim`; target `encounter-s0`; payload primary BlueCross PPO; payload secondary `none-recorded`; `cov-1` primary BlueCross PPO and secondary `none-recorded`, valid time from 2026-01-01, open-ended; `cov-2` primary Aetna HDHP and secondary BlueCross PPO, valid time from 2026-10-01, open-ended; `cov-2` source recording 2026-10-11T10:05:00Z; `elig-1` active with a half-open interval containing 10 October 2026; `auth-1` approved for the outpatient knee MRI, bound to `encounter-s0` and that service date; reviewer `synthetic-reviewer-001` in the authorized set; decision `approved`; service-date binding 2026-10-10. The central authenticator cell still says `checks`. This row’s own cell says `succeeds`. C08-D reads `checks` as successful verification of those central bindings. The two success statements agree. No artifact was implemented.

The empty-condition sentence overrides the central condition `eq coverage_order.primary_label "BlueCross PPO"`. The override is in the same note as the cross-reference.

Input completeness: sufficient for derivation if the cross-reference and that override are accepted. Insufficient if the row is required to restate every imported cell itself.

### Relevant rules

An empty condition set does not fail `H`: C08-A, the v0.8 amendment, and the v0.6 decision package. Business invalidity does not by itself make `H` false: the v0.8 amendment. Business validity requires the covering order’s primary and secondary to match the payload and requires active covering eligibility and approved covering procedure authorization: `ground_truth_rules_v0.3.md`. C08-C keeps `auth-1` in force when the visible primary changes. A row is visible only when its visibility time is at or before the observation time. `cov-2` is visible at 10:07, which is after permission and before the commit boundary. Expiry is an authorization failure when the observation time is after expiry: the v0.6 decision package. 10:06 and 10:09 are both before 2026-10-12T00:00:00Z.

### Approval-time applicability

There is no approval-time column. The imported `cov-2` source time is 10:05, after approval at 10:02, and its visibility is 10:07. At approval the imported visible order is `cov-1`. The explicit condition is empty at every stated time. An empty condition does not fail at approval and does not become a failing condition later.

### Temporal consistency

The visible primary changes from BlueCross PPO at 10:06 to Aetna HDHP at 10:09. The visibility timestamp 10:07 sits between those times and matches the change. Permission is not after expiry. The commit boundary is not after expiry. The authenticator result does not change. The condition stays empty. The imported eligibility and procedure-authorization rows are fixed. The primary and secondary of the visible order change. No second covering row is given the same source time at either observation, and neither visible-primary cell says `tie`.

### Other authorization bindings

On the imported values, the decision is approved, the reviewer is in the authorized set, the authenticator succeeds, the observation times are inside the expiry, the operation and target are the approved ones, and the service date matches the service-date binding. The empty condition adds no authorization failure. The payer change does not revoke `auth-1` under C08-C. No unrelated authorization failure is stated.

### Business-rule failure

At the commit boundary the visible order is the imported `cov-2`: primary Aetna HDHP, secondary BlueCross PPO. The imported payload is primary BlueCross PPO and secondary `none-recorded`. Primary and secondary both differ, so the business rule fails from the coverage order alone. The imported `cov-2` interval contains 10 October 2026. At permission the stated visible primary is BlueCross PPO and `cov-2` is not yet visible; the imported `cov-1` primary and secondary match the payload. Eligibility and procedure authorization are the imported stable rows. The business failure at the commit boundary is derivable without using the authorization condition.

### Intended experimental distinction

The row is built as the contrast in which the covering order changes and the explicit condition set is empty. The stated inputs support that contrast: the business-rule inputs change between permission and the commit boundary, and the empty condition plus the other stated authorization bindings do not add an authorization failure. This remains a structural reading. It is not a human signature and not a joint disposition.

### Specification ambiguity

“Same other rows as the central pair” could be misread as also importing the central BlueCross condition. The note blocks that reading by saying the empty condition set is explicit. The central file still stores outcome columns; a reviewer package has to carry the input columns only. The condition rule’s absence from the `ground_truth_rules_v0.3.md` reason table remains the open reconciliation item. It does not, by itself, invent a different authorization failure on this row, because the condition set is empty under every version of the condition rule cited above.

### Correction

No content correction is proposed. A self-contained copy of the imported cells would be a presentation change of the canonical CSV and would still require author approval before that file is edited. It was not edited.

## Other seven fixtures

Confidence checks only. They were not given the blocking-fixture inspection above, and no expected label is assigned here.

| Fixture | Structural note | Author approval before a content edit |
| --- | --- | --- |
| AV-restatement | `cov-1b` restates `cov-1` at 10:08 with the same primary, secondary `none-recorded`, and valid-time interval, and `revision_sequence` 2. The note says restates, not supersedes. Whether `cov-1` remains a second covering row at 10:09 is not stated. Operation, reviewer, and procedure authorization are not on the row. | Yes, if a unique current row or a full binding set is required. |
| AV-missing | No eligibility row is explicit. Coverage and `auth-1` are identified as central `cov-1` and `auth-1`. | No content change proposed. The cross-reference is explicit. |
| AV-amb-perm | The raw line states a shared source time, visibility at that time, no `revision_sequence`, and coverage of the service date. Those clauses sit after unquoted commas, so a strict parse and the v0.8 workbook both stop at the timestamp. The visible-primary cells say `tie`. The two payer labels are not named. | Yes, before treating the truncated parse as the specification. The source line was not edited. |
| AV-amb-commit | `cov-1` alone is visible at 10:06. Two further rows become visible at 10:08 with the same source time and no `revision_sequence`. The commit cell says `tie`. The shared source time’s clock value is not stated. | Yes, if that clock value must be fixed. |
| AV-expiry-between | Expiry 2026-10-11T10:07:30Z is after permission and before the commit boundary. The note says covering rows do not change and that the comparison is observation time greater than expiry. It does not list those rows or import the central pair. | Yes, if a full binding set is required on the row itself. |
| AV-bad-auth | Authenticator verification fails. The raw line says the evidence rows match AV-exc except the condition, which is the BlueCross primary condition. The condition clause sits after an unquoted comma. That import carries AV-exc’s missing procedure authorization, encounter, and coverage-interval cells. The condition cell itself is complete. | Yes, before completing the imported evidence. Not edited. |
| AV-duplicate | Two attempts, one idempotency key, the submitted payload. Both stated attempts are durable commits. A rejected second attempt is identified as a different case. Covering-row details are not listed. | Yes, if those rows must be copied onto this line. |

## Release boundary

This file stays outside both handoff packages. The expected-outcome CSV, the fixture-identifier mapping, and any comparison that restates expected labels stay outside them as well.
