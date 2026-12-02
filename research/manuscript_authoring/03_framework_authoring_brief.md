# Authoring brief: Section 3, Evidence-Bound Approval Framework

Date: 1 December 2026. Audience: the primary author of `manuscript/sections/03_framework.tex`.

This brief consolidates the files named in the request, plus later notes those files now disagree with: `research/experimental_design/ground_truth_rules_v0.3.md`, `research/research_definition/solution_objectives_v0.3.md`, and `research/experimental_design/mechanism_mapping_register.csv` version `2026-11-30.1`. It does not choose among the disagreements. It does not change the manuscript, protocol 1.0.0, or any result file.

Section 3 is still a placeholder. The typeset equation is proposed notation. Word budget in the section comments is 700–900 words for an unconfirmed 8–10 page paper.

## How to read a status

| Status | Meaning in this brief |
| --- | --- |
| Established design decision | Written into the decision log and retained by later entries. D001 is in this class even though its own entry still says pending confirmation. |
| Accepted for design documents | D011. Applies to specifications. It does not change code, tests, or protocol 1.0.0. |
| Provisional proposal | A candidate in the November 29 or v0.3 notes. Not adopted as the paper's definition. |
| Implemented | Present in protocol 1.0.0 and the copay simulator. The operation is `adjust_copay`. |
| Untested hypothesis | A prediction in `research/hypotheses.md`, or a comparison the S0 notes hope to measure. No manuscript finding exists. |
| Stale relative to a later entry | The file still describes a proposal a later decision withdrew or replaced in the design notes. Do not typeset it as current. |

## 1. Design objectives

Two objective lists share the labels O1–O6 and do not define the same objectives. Cite the file name whenever an O-label is used. Do not merge them in the paper.

### List A — `research/solution_objectives/objectives.md`

Status: provisional, 29 November 2026. Pending co-author reconciliation. No threshold. A zero denominator stays undefined. D008 still blocks S0 implementation.

| ID | What a later solution would make measurable | Metric named in that file | Not set |
| --- | --- | --- | --- |
| O1 | Commits where business validity, authorization applicability, and execution integrity disagree | Counts of those disagreements | Any maximum invalid-execution rate |
| O2 | Withhold execution when the synthetic business rule fails on the as-of state for the service date | `business_invalid_commit_rate` | A required reduction relative to M0 |
| O3 | Withhold execution when the human act does not cover the action | `authorization_invalid_commit_rate` for expiry, operation mismatch, target mismatch, and unauthorized reviewer | A required false-rejection rate |
| O4 | Keep an approval when a new recording does not change the covering fact for October 10 | `unnecessary_reapproval_rate` | A required gap between snapshot-bound and predicate-bound approval |
| O5 | Report check cost | `mean_validation_operation_count`, and wall-clock in a separate measurement | A latency budget |
| O6 | Reproduce workload and mechanism decisions from the seed and the configuration | Decision-field checksum and workload checksum, as `eba reproduce` already does for protocol 1.0.0 | A new checksum definition |

`objective_metric_traceability.csv` follows List A. Every row is marked provisional. Its scenario IDs are `draft-S*`. Its mechanism column still says M0–M4.

### List B — `research/research_definition/solution_objectives_v0.3.md`

Status: candidate. The file says it does not replace List A. It is aligned to candidate RQ1–RQ3 in `research_questions_v0.3.md`, which also do not replace `research/research_questions.md`.

| ID | Objective | Candidate question |
| --- | --- | --- |
| O1 | Record authorization applicability separately from business validity and from execution integrity | RQ1 |
| O2 | Count commits that violate business validity | RQ2 |
| O3 | Count commits that proceed when the human approval does not apply | RQ1 and RQ3 |
| O4 | Count reapprovals when the covering fact for October 10 is unchanged | RQ3 |
| O5 | Count reapprovals when a relevant covering fact changed and the synthetic rule still permits the correction | RQ3 |
| O6 | Report check cost outside the decision checksum | RQ3 |

`traceability_matrix_v0.3.csv` follows List B, not List A. Under List B, O4 is unnecessary reapproval and O6 is operation count. Under List A, O4 is unnecessary reapproval and O6 is reproduction. The same identifier is not a stable cross-reference.

The implemented study already measures invalid execution, reapproval, and operation counts for code M0–M3 on `adjust_copay`. List A asks whether that frame can be restated for `correct_primary_claim` while business validity stays separate from the approval check. That restatement is not implemented.

## 2. Formal notation and definitions

Source: `research/solution_objectives/formal_problem_model.md`. Status: provisional sketch for S0. Not a theorem. Symbols are study labels. The file says they are not attributed to an unread source. `claim_evidence_matrix.csv` has no verified passage.

| Symbol | Name | Role the sketch assigns |
| --- | --- | --- |
| VT | Business-effective time | When a coverage, eligibility, or authorization fact applies |
| TT | System-recorded time | When a row is stored or superseded |
| DOS | Date of service | October 10. A point on the VT axis. Not a fifth clock |
| t_a | Human approval time | When the reviewer approves `correct_primary_claim` |
| t_e | Execution time | When that operation would be released |

DOS is not t_a and not t_e. A delay from t_a to t_e does not move DOS. The sketch says this matches assumption A6 for the copay study's `execution_day`.

A revisable evidence row in the sketch:

`r = (id, payload, vt_from, vt_to, tt_recorded, tt_superseded)`

`tt_superseded` may be absent while the row is current.

The approved operation in the sketch is `correct_primary_claim`. The payload names the encounter, DOS, the original adjudication reference, and the approved primary and secondary labels. The payload hash identifies that action. An edited payload is a different action.

The problem sentence in the sketch: given an approval issued at t_a on a payload and on the covering rows at t_a, and given a bitemporal state that may receive further recordings before t_e, decide whether to release the operation at t_e. The initial recording that named BlueCross PPO as primary is the business defect. The decision at t_e is the research problem. BlueCross PPO and Aetna HDHP are illustrative labels.

The manuscript equation

`A = (O, E, P, R, t_a, t_e, \sigma)`

is proposed notation inside `03_framework.tex`. The symbols are not defined there. The tuple puts t_e inside the artifact. In the formal sketch, t_e is the later execution instant, not a value bound at approval. Do not typeset this equation as the artifact definition until the symbols are fixed. See section 5.

## 3. Bitemporal evidence representation

Two query definitions are both still in the repository.

### Closed interval in the formal sketch

Status: provisional, 29 November 2026, in `formal_problem_model.md`. Stale relative to D011.

Covering row at system time t: `tt_recorded <= t`, the row is not superseded at t, and `vt_from <= DOS <= vt_to`.

A retroactive revision is a new row whose VT interval contains DOS and whose TT recorded time is later than an earlier covering row. The earlier row may then receive `tt_superseded`. Both rows can remain stored.

### Half-open query accepted for S0 design documents

Status: accepted for design documents on 30 November 2026 (D011 and `bitemporal_evidence_model.md`). Not implemented. Sample size is not frozen.

`as_of(t, DOS)` returns the row with `tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`. Timestamps are UTC. Among current matches, order by `tt_recorded` and then by an authoritative revision sequence. If more than one row is still current and covers DOS, return `ambiguous` and do not choose one.

`ground_truth_rules_v0.3.md` repeats that rule and says rates exclude ambiguous episodes instead of counting them as zero.

Other operations in `bitemporal_evidence_model.md`, all unimplemented:

- `retroactive_revision(old, new)` appends `new` with a later `tt_recorded` and a VT interval that contains DOS, and sets `old.tt_superseded` to that instant. It does not delete `old` and does not change DOS.
- `non_covering_recording` appends a row whose VT interval does not contain DOS and does not supersede the covering row.
- `restatement` appends a row with the same payload and the same VT interval. Version identity changes. Payload identity does not. Whether that ends a snapshot-bound approval is left to `approval_semantics.md`.

At t_a the manifest would store the payloads returned by `as_of(t_a, DOS)` for coverage order, eligibility, and authorization. At t_e the same query would run again. The bitemporal note says comparing those two results is a predicate check. It becomes the business-validity rule only if the co-authors explicitly make it so.

### What the code stores

Status: implemented, protocol 1.0.0. `effective_day`, `termination_day`, one integer version, and one `execution_day`. Mutations replace the current snapshot. There is no `tt_recorded` and no `as_of`. Section 3 may name this as the implemented record. It may not describe the half-open query as code.

`research/scenarios/bitemporal_evidence.md` is an earlier proposal. The 30 November model does not replace that file, and this brief does not either.

## 4. Business validity, human authorization applicability, and execution integrity

Three labels are the candidate ground truth. Overall execution validity is their conjunction in every note that defines it. The notes do not agree on what the second and third labels contain.

### Business validity

Status of the S0 predicate: provisional in `ground_truth_specification.md` and `formal_problem_model.md`; restated as a design rule in `ground_truth_rules_v0.3.md`. Not implemented for `correct_primary_claim`.

True at t_e only when the covering rows for October 10 satisfy all of the following:

- the payload names that encounter (the specification also names member and adjudication reference)
- the covering coverage order has the payload's primary and secondary labels and contains DOS
- covering eligibility is active and contains DOS
- covering authorization is approved for the procedure label and contains DOS

The rule does not price the MRI and does not read an insurer's policy. The 120000-cent deductible and the $0 payer payment are inputs of the initial adjudication, not outputs of the predicate. The specification says the deductible is not an input to the predicate. A concurrent recording that has committed before the execution commit is part of the as-of state in the v0.3 rules.

Which row is covering depends on the unresolved interval in section 3. A closed interval and a half-open interval can select different rows on a boundary day.

Implemented business validity is `business_rules.py` on the execution-time copay state, including a concurrent mutation when one is scheduled. It is not the S0 predicate.

### Human authorization applicability

**D001, preserved.** Authorization validity does not require dependency hashes to match. Including that check would make the mechanism that performs it succeed by definition. D008, D009, and D011 leave D001 unrevised. The D001 entry itself still says proposed, pending confirmation. Treat the exclusion as retained, and treat the confirmation label as still open. Do not move evidence-hash equality into the oracle.

`evidence_condition_violation` is a mechanism reason in the 30 November rules, for `evidence_bound_auth` or legacy M3. It is not an oracle authorization reason. Adding it to `authorization_valid` would make that arm correct by construction.

Implemented authorization validity, protocol 1.0.0: authorized reviewer, valid HMAC, approved flag, same operation hash, same target. When `ground_truth_expiry_in_authorization` is true, execution time must be less than or equal to `expires_at_ms`. Evidence hashes are not authorization checks. A bad signature is authorization-invalid in this protocol (D007 puts expiry in authorization by default).

### Execution integrity, and the signature conflict

Do not pick a version in the prose.

| Source | What it assigns to a bad signature | Status |
| --- | --- | --- |
| Protocol 1.0.0 | Authorization-invalid. Integrity is not a separate result column. | Implemented |
| `formal_problem_model.md` | Execution integrity includes the signature check, a single commit of the named action, and visibility of a concurrent recording to any in-commit check the mechanism claimed | Provisional sketch. Stale relative to D011 |
| `ground_truth_specification.md` | draft-S12b would be authorization-applicable and integrity-failed | Provisional. The file says the split is not adopted |
| D009 | The split is blocked until the co-authors accept it | Provisional block, later withdrawn as a plan |
| D011 and `ground_truth_rules_v0.3.md` | Invalid signature remains an authorization failure. The move into execution integrity is withdrawn | Accepted for design documents. Not implemented as a new column |
| `traceability_matrix_v0.3.csv`, last row | draft-S12b signature check scored as execution integrity, "blocked until the signature split is approved" | Stale relative to D011 |

Under the 30 November rules, execution integrity is true only when the idempotency key has not already committed and the commit stores the payload submitted for that attempt. A bad signature sets `signature_failure` and leaves this label true when the commit itself is single. Missing a concurrent evidence change is a business-validity outcome for an arm that does not re-read. It does not set `signature_failure`.

The implemented code folds the signature into the authorization bundle, so the third label is not a result column. `invalid_execution_rate` today uses business validity conjoined with that bundle.

Authorization reasons in the 30 November rules are a set. More than one may be present. The codes are `signature_failure`, `approval_expired`, `operation_mismatch`, `target_mismatch`, `approval_scope_violation`, `reviewer_unauthorized`, and `not_approved`. A same-type payload edit is `operation_mismatch`. An action outside the named operation type is `approval_scope_violation`. Both can be present. These codes are a specification. The implemented `ReasonCode` values are different strings, and `decide` returns on the first failure, so the code stores one primary reason.

`ground_truth_specification.md` says mechanisms and the generator must not import the S0 rule. Ground truth is applied after the workload exists. `ground_truth_rules_v0.3.md` adds that the oracle must not call `evidence_bound_auth`, legacy code M3, or a shared function those arms use to decide.

Catalogue rows in `scenario_catalogue.csv` are expected labels under an earlier wording. They are not test results. Every draft-S1 through draft-S12 identifier collides with protocol 1.0.0. They must not be copied into `tests/scenarios/expected_outcomes.yaml`.

### Implications of D001 for questions and evaluation

Implemented questions in `research/research_questions.md`:

- RQ1 asks how volatility affects the safety of conventional approval, measured as M0 `invalid_execution_rate`.
- RQ2 asks whether evidence-bound approval reduces invalid executions relative to other mechanisms, measured as paired differences for code M3 versus M0 and M3 versus M1. M2 is also reported.
- RQ3 asks about reapproval, false rejection, and validation cost.

D001 is what keeps RQ2 interpretable for code M3. H2 in `research/hypotheses.md` says to interpret the M3 comparison only after checking that ground truth did not copy M3's evidence rule. The protocol says it does not. That check is a condition on the implemented study. It is not a result, and it is not a result about `evidence_bound_auth`.

Candidate questions in `research_questions_v0.3.md` are not the paper's questions unless a later edit replaces the introduction list:

- Candidate RQ1 is when the prior human approval of `correct_primary_claim` still applies after covering evidence changes. The answer would use the authorization-applicability label. It would not use evidence-hash equality. D001 is the reason.
- Candidate RQ2 is how the arms differ in committing an execution that is not overall-valid, using `invalid_execution_rate` and `business_invalid_commit_rate`. No rate is predicted.
- Candidate RQ3 is reapproval, false rejection, and validation-work differences. Wall-clock stays outside the decision checksum. No budget is set.

If `semantic_validation` or `semantic_transaction_auth` implements the same synthetic business rule as the oracle, agreement on business validity is a specification identity. D011 says to report it that way. It is not an empirical discovery and cannot answer candidate RQ2.

`traceability_matrix_v0.3.csv` says proposed M3 and proposed M4 match the business rule by construction. Those M-numbers are the pre-register names. See section 6. Do not read that sentence as a statement about code M3.

The stale signature row would move draft-S12b out of authorization and into integrity. D011 keeps it in authorization. An evaluation table that followed the CSV would answer a different RQ1 than the 30 November rules. Do not build that table.

Ambiguous `as_of` results, if the half-open rule is later implemented, are excluded from rate denominators. They are not zeros. That rule is design documentation only.

No sample size is frozen. The pilot and candidate formal grids in D011 are not Section 3 content and are not a configuration of record.

## 5. Approval artifact structure

### Implemented artifact

Status: implemented for `adjust_copay`. The approval carries an approved flag, an HMAC, a reviewer, an expiry (`expires_at_ms`), an operation hash, a target resource, and a manifest of source versions. M3 also stores dependency-field hashes in that manifest. The HMAC key in configuration is an experiment parameter, not a production credential. Do not describe it as one.

### Candidate S0 artifact

Status: provisional, `approval_semantics.md`. An approval names an operation payload, a target encounter, a reviewer, an approval window `[t_a, t_expiry]`, and the evidence the reviewer was shown at t_a. Applicability at t_e is a question about that act. It is not, by itself, business validity.

Three candidate meanings of "still applies." None is implemented for S0. None is claimed as new.

| Name | Applicability rule | Nearest implemented behavior |
| --- | --- | --- |
| Snapshot-bound | Evidence rows captured at t_a are still the covering rows at t_e. Version identity and content identity are both still open. Version identity ends the approval on a restatement with the same payload. Content identity does not. | Code M2 checks whole-record versions, plus expiry, operation, target, and policy version. It has not been retargeted at S0. |
| Predicate-bound | A stated predicate still holds on the covering rows at t_e. The candidate predicate matches the S0 business-validity conditions on coverage order, eligibility, and authorization. A field-hash comparison against values stored at t_a is one implementation shape. Re-evaluating the synthetic business rule is a different predicate. | Field hashes are the shape of code M3. Putting the business rule inside that check would make it agree with business validity by construction. D001 forbids that for ground truth. The same caution applies to any arm until the co-authors choose otherwise. |
| Bounded delegation | The execution is the named operation, the named target, by an authorized reviewer, inside the window. It does not look at the coverage order. | This is the comparison idea later named `semantic_transaction_auth` only in part. The register's `semantic_transaction_auth` also includes semantic validation. Bounded delegation alone does not. |

Optional extra bounds are not adopted: a content snapshot, the predicate, or an explicit list of fields that may change. The bound has to be written at t_a. It is not inferred after t_e.

The manuscript equation does not match this tuple. It has no `t_expiry`, and it includes `t_e` and an undefined `E`, `P`, and `R`. Leave the equation marked provisional.

### Dependency fields

Implemented `adjust_copay` dependencies, protocol 1.0.0: eligibility identity, member link, coverage status, effective day, and termination day; benefit identity, member link, and copay; policy identity, allowed correction types, and copay bounds. Member administrative attributes and coinsurance are in M2 record versions and are omitted from M3 field hashes.

S0 dependencies in `research/scenarios/evidence_dependencies.md` are a proposal. They are not implemented. They include encounter, DOS, member, procedure label, original adjudication reference, approved primary and secondary labels, and the covering coordination-of-benefits, eligibility, and authorization rows. Non-dependencies include the billing-hold note, address, copay, coinsurance, non-covering coordination-of-benefits rows, and other encounters. Section 3's manifest subsection still asks for the copay fields. Do not replace that list with the S0 list until an S0 protocol exists.

## 6. Runtime validation sequence

### Implemented sequence

Status: implemented. Protocol text and `decide` in `approval_mechanisms.py`. When a check is enabled, the order is: artifact integrity, reviewer, approved flag, expiry, target, operation hash, policy version, whole-record versions, dependency fields. The first failure is the primary reason code. The function returns on that failure.

| Code id | Display name in code | Checks enabled | Commit |
| --- | --- | --- | --- |
| M0 | Conventional approval | Approved flag only | `write_only` |
| M1 | Time-bound approval | Flag and expiry | `write_only` |
| M2 | Version-bound approval | Expiry, operation, target, policy version, whole-record versions | `write_only`. Versions are checked before the transaction (D004). |
| M3 | Dependency-aware evidence-bound approval | Expiry, operation, target, dependency-field hashes, reviewer, signature | `conditional_evidence`. After a passing precheck, the commit opens SQLite, may let a second connection apply `concurrent_mutation`, then re-reads dependency fields inside `BEGIN IMMEDIATE`. A relevant mismatch rolls back with `concurrent_conflict`. |

M0, M1, and M2 use the same idempotent transaction path without that recheck. Baselines are not given a recheck they were not specified to perform (D004). Ablation names `AB_EXPIRY`, `AB_OPERATION`, `AB_VERSION`, `AB_FIELD`, `AB_ATOMIC`, and `AB_NO_ATOMIC` exist in code. They are not the Section 3 comparison.

The code display name for M3 says "evidence-bound." The mapping register says this M3 is not the final evidence-bound mechanism. Use the register's wording in new prose. Do not rename historical M3 rows.

### Design-document arms

Status: accepted as names for design documents (D011). Not implemented, except where the register says `same_check_set` with a legacy id.

| Semantic id | Register equivalence | What the register says it checks |
| --- | --- | --- |
| `boolean_approval` | Same check set as M0 | Approved flag |
| `time_bound_approval` | Same check set as M1 | Approval window |
| `version_bound_approval` | Same check set as M2 | Expiry, operation hash, target, policy version, whole-record versions |
| `semantic_validation` | Not implemented | Synthetic business rule on the as-of state. Do not store as M3. |
| `semantic_transaction_auth` | Not implemented | Semantic validation plus operation hash, target, and approval window. Do not store as M4 in old files. |
| `evidence_bound_auth` | Not equivalent to legacy M3 | Nearest code is legacy M3. Legacy M3 is not the final proposed mechanism. |

Earlier names that must not be used as synonyms:

- D009's M0–M4 draft. Its M4 is the strong semantic baseline in `approval_semantics.md` and `proposed_baselines.md`.
- D010's proposed M3 (semantic transaction validation) and proposed M5 (evidence-bound human authorization).
- `traceability_matrix_v0.3.csv` still says "proposed M0–M5" and "code M3 is not proposed M3."

`approval_semantics.md` says M4 evaluates the synthetic business rule and conventional transaction-specific authorization. Agreement with business validity is by construction for the business half. M4 is not ground truth. That paragraph uses the old M4 name. The register's name for that role is `semantic_transaction_auth`.

There is no implemented S0 runtime sequence. The bitemporal note's "query at t_a, query again at t_e" is a design sketch.

## 7. Proposed mathematical expressions

Every expression below is copied from an existing note or from the manuscript placeholder. None is a result. None is cleared for the paper as final notation.

1. Manuscript placeholder, symbols undefined, includes t_e inside the artifact:

   `A = (O, E, P, R, t_a, t_e, \sigma)`

2. Formal-sketch record:

   `r = (id, payload, vt_from, vt_to, tt_recorded, tt_superseded)`

3. Formal-sketch covering condition, closed interval, stale relative to D011:

   `tt_recorded <= t`, not superseded at t, and `vt_from <= DOS <= vt_to`

4. Design-document covering condition, half-open, not implemented:

   `tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`, then order by recorded timestamp and revision sequence. More than one remaining current cover yields `ambiguous`.

5. Conjunction, stated in prose only. Do not invent a symbol for it. Overall execution validity is business validity and authorization applicability and execution integrity. The implemented conjunction has two parts, because integrity is not a separate column, and the authorization part includes the signature.

6. Approval window in `approval_semantics.md`: `[t_a, t_expiry]`. The half-open decision in D011 is about evidence intervals. It does not say the approval window changed. The implemented expiry test is `execution_time_ms > expires_at_ms`.

Do not add a formula that equates `evidence_bound_auth` with code M3, and do not add a formula that puts evidence-hash equality inside authorization validity.

## 8. Candidate conceptual diagrams

These are drawings or planned drawings. They are not experimental results. Section 3 already includes the architecture placeholder.

| File or planned name | What it shows | Constraint |
| --- | --- | --- |
| `figures/architecture/eba_architecture.pdf`, copied as `manuscript/figures/eba_architecture.pdf` | Copay-study roles: agent, reviewer, artifact, manifest, execution gate | Say it is the copay diagram if it is shown. Do not redraw it as the final S0 mechanism. |
| `figures/architecture/temporal_invalidation.pdf`, copied as `manuscript/figures/approval_timeline.pdf` | Copay approval timeline | The introduction already uses this placeholder. Section 3's runtime comments point at the same drawing. |
| Planned `figures/s0_clocks` | October 10, the October 1 VT start, two TT recordings, t_a, and t_e | Not drawn. Must not show a measured rate. |
| Planned `figures/s0_as_of` | Two stored coverage rows and which one `as_of` returns | Not drawn. Must not claim a real payer stored the rows. The query it illustrates is the unresolved choice in section 3. |
| Planned `tables/mechanism_checks` | M0–M4 and which checks each is specified to perform | The M0–M4 numbering predates the semantic-id register. No outcome column. |
| Existing manuscript table in the methodology section | Code M0–M3 | Not a Section 3 figure. Do not replace it from this brief. |

`figure_plan.md` says the manuscript was not edited by that plan. Captions are not written there.

## 9. Supporting literature and citation keys

Candidate keys are taken from `/Users/shantanuacharya/Downloads/references.bib`. That file was not copied into `manuscript/references.bib`. It contains local Zotero file paths and duplicate keys, so it is not ready to drop into the manuscript.

Validation status below was read from `research/coauthor_review/v2.0/EBA_Coauthor_Validation_v2.0.xlsx` on 1 December 2026. Evidence validation, not the literature matrix, is the status used here. `research/literature_review_matrix.csv` still has no verified rows. A Downloads key is a candidate identifier only. Claim synthesis is not joint approval. A row that is `Confirmed` on source, interpretation, and locator does not close its claim.

Workbook claim verdicts: C01 `Confirmed` with a populated required-changes cell. C02–C08 `Partial` with populated required-changes cells. P01–P05 `Partial`. P06 `Pending`. All six problem rows have populated revision-required cells. None of these rows is adopted.

Evidence-sheet verdicts for the Section 3 keys. "Correction text" means the corrected-locator cell or the evidence-correction cell is non-empty.

| Row | Key | Source | Interpretation | Locator | Correction text | Claim verdict |
| --- | --- | --- | --- | --- | --- | --- |
| E01 | `jensenSemanticsTimevaryingInformation1996` | Confirmed | Confirmed | Confirmed | no | C01 Confirmed |
| E03 | same key | Confirmed | Confirmed | Partial | yes | C02 Partial |
| E06 | same key | Confirmed | Confirmed | Contradicted | yes | C03 Partial |
| E10 | same key | Confirmed | Confirmed | Contradicted | yes | C04 Partial |
| E02 | `kulkarniTemporalFeaturesSQL2012` | Confirmed | Confirmed | Confirmed | no | C01 Confirmed |
| E04 | same key | Confirmed | Confirmed | Confirmed | no | C02 Partial |
| E07 | same key | Confirmed | Confirmed | Confirmed | no | C03 Partial |
| E09 | same key | Confirmed | Confirmed | Confirmed | no | C04 Partial |
| E08 | `thompsonBitemporalFoundationLADM2021` | Confirmed | Confirmed | Confirmed | no | C03 Partial |
| E05 | same key | Partial | Confirmed | Confirmed | yes | C02 Partial |
| E13 | same key | Partial | Confirmed | Partial | yes | C05 Partial |
| E11 | `herlihyApologizingAskingPermission1990` | Partial | Confirmed | Confirmed | yes | C05 Partial |
| E20 | same key | Confirmed | Confirmed | Partial | yes | C08 Partial |
| E12 | `bhargavaConcurrencyControlDatabase1999` | Partial | Partial | Confirmed | yes | C05 Partial |
| E14 | `calboreanuTRACERuntimeGovernance2026` | Confirmed | Confirmed | Confirmed | no | C06 Partial |
| E22 | same key | Confirmed | Confirmed | Partial | yes | C08 Partial |
| E15 | `karuppuchamyGovernedAgenticAI2026` | Partial | Confirmed | Confirmed | yes | C06 Partial |
| E19 | same key | Partial | Confirmed | Confirmed | yes | C07 Partial |
| E21 | same key | Confirmed | Confirmed | Partial | yes | C08 Partial |
| E16 | `kapteinRuntimeGovernanceAI2026` | Confirmed | Confirmed | Confirmed | no | C06 Partial |
| E17 | `aliAuthInvariantTester` | Partial | Confirmed | Partial | yes | C07 Partial |
| E18 | `satheeshAgentGuardFrameworkAgnosticRuntime2026` | Confirmed | Confirmed | Partial | yes | C07 Partial |

Rows with all three checks `Confirmed` and no correction text: E01, E02, E04, E07, E08, E09, E14, E16. Their parent claims are still not clear to cite. C01 still has required changes, including the exact Jensen version. C03, C04, and C06 are `Partial`.

Do not cite a recorded 2.x locator for E06. The E10 locator is `Contradicted`. E22's locator is `Partial`; do not treat a tool-definition hash as the benefit-record manifest. The Downloads file also contains `calboreanuTRACERuntimeGovernance2026a` for the same DOI. Use one key after the duplicate is removed.

E16 and E17 are the A029 publication-classification conflict. E16's three accuracy cells are `Confirmed`, and the evidence sheet describes that row as a conceptual preprint while the source register says peer-reviewed. E17's source and locator are `Partial`, and the source register likewise says peer-reviewed while the evidence sheet describes an Authorea preprint. The Downloads entry for `kapteinRuntimeGovernanceAI2026` is `@misc`. The reviewer's E18 correction places the quoted sentence in Sec. IV-C, p. 2096, rather than Sec. IV-B.

`jensenTemporalDataManagement1999` is a second Jensen key in the same file. It is not one of E01–E10. Do not substitute it for `jensenSemanticsTimevaryingInformation1996`.

`yenagantiEvidenceBoundRuntimeGovernance` is also in the file. It is not in the co-author evidence matrix. Its entry abstract says the design has not been executed and reports no empirical results. Do not cite it as a finding, and do not treat it as this paper. Overlap with the candidate gap is unresolved while P05 is open.

Other duplicate keys in the file, not used for Section 3: `EthicsGovernanceArtificial2021` and `EthicsGovernanceArtificial2021a`; `kaulBehavioralGovernanceAutonomous2026`, `2026a`, and `2026b`; `peffersDesignScienceResearch2007`, `2007a`, and `2007b`. Several entries have no author (`AuthenticationDistributedSystems`, `FirstExperiencesUsing`, `QUANTITATIVECONTEXTAWAREDATA`). Do not cite an entry that has no author.

No publication finding is taken from titles or abstracts in that file.

## 10. Unresolved decisions and inconsistencies

Items left open on purpose. This brief does not close them.

1. D001's entry still says pending confirmation. Later entries retain the exclusion and do not confirm the entry. Evidence-hash equality stays out of authorization validity.
2. D002, D003, D004, D005, and D007 remain proposed. D006 records the LNCS class. D008 blocks S0 implementation. D009 is a provisional draft. D010 and D012 record workbooks and do not close claims. D011 accepts design-document rules and does not freeze a protocol.
3. Closed versus half-open covering intervals. The formal sketch uses a closed DOS interval. D011 and the 30 November bitemporal note use a half-open interval, UTC timestamps, revision-sequence order, and `ambiguous`. Protocol 1.0.0 implements neither query.
4. Signature label. The formal sketch and the ground-truth specification still describe a split into execution integrity. D011 withdraws that split. The v0.3 traceability row still says the split is blocked pending approval. The code follows the protocol: signature inside authorization, one primary reason, no integrity column.
5. Multiple simultaneous authorization reasons are specified in the 30 November rules. `decide` returns the first enabled failure.
6. O1–O6 in `objectives.md` and in `solution_objectives_v0.3.md` are different lists. The two traceability files follow different lists.
7. M-numbers mean different arms in the protocol, in D009, in D010, and in `traceability_matrix_v0.3.csv`. The stable design names are the semantic ids. Only `boolean_approval`, `time_bound_approval`, and `version_bound_approval` match code M0, M1, and M2. `evidence_bound_auth` is not code M3. The code display string for M3 still says "evidence-bound."
8. The manuscript equation, the approval-semantics tuple, and the implemented manifest are three different artifact shapes.
9. The S0 dependency list and the `adjust_copay` dependency list are different. Section 3 still points authors at the copay list.
10. `ground_truth_specification.md` says a bad signature does not flip authorization applicability. `ground_truth_rules_v0.3.md` says it does. The later file matches D011. The earlier file was not rewritten. Catalogue expectations were written against the earlier wording.
11. List A objective O3 names expiry, operation mismatch, target mismatch, and an unauthorized reviewer. It does not name `signature_failure`. D011 and the protocol include the signature in authorization. The objective list was not updated.
12. Candidate gap v0.3 is a provisional hypothesis. P05 is `Partial` and unresolved. Section 3 must not present the framework as a demonstrated gap.
13. Manual fixtures in `s0_manual_outcomes.yaml` are `pending_independent_review`. They are not Section 3 examples until that review exists.
14. Hypotheses H1–H3 are predictions for the implemented copay comparison. They are not results. They are not predictions about `semantic_validation`, `semantic_transaction_auth`, or `evidence_bound_auth`.

## What Section 3 can say before those items close

The section can name the implemented roles and the implemented M0–M3 check order, with code M3 labeled as the historical dependency-hash mechanism. It can say D001 keeps evidence hashes out of authorization validity. It can say three labels are the intended separation and that integrity is not yet a result column. It can point at the copay diagram as a copay diagram.

The section cannot yet define a single `as_of` formula, a single artifact tuple, or a final `evidence_bound_auth` predicate. A temporal citation has to wait until the open locator and source corrections for that key are applied and the key is in `manuscript/references.bib` with a verified literature-matrix row. Those limits stay marked provisional in the section comments that are already in `03_framework.tex`.
