# Specification reconciliation proposal v0.4

Date: 1 December 2026. Status: proposal, pending approval. This file does not implement a change, does not edit protocol 1.0.0, does not edit `results/raw/`, does not edit the manuscript, and does not freeze a sample size.

Source of the conflicts: `research/manuscript_authoring/03_framework_authoring_brief.md`. Design direction: decision D011, accepted for design documents on 30 November 2026. D012 records the v2.0 workbook and does not change that direction. D008 still blocks implementation of S0.

Protocol 1.0.0 remains the contract for `adjust_copay`, code M0–M3, and the historical results. A later S0 study needs a new protocol version. It does not overwrite the copay study.

Symbols in section 10 are study labels for a future manuscript edit. They are not attributed to a publication. No citation is validated by this proposal. P05 stays unresolved. Candidate gap v0.3 stays a provisional hypothesis.

## 1. Objective lists

**Existing decision.** Two lists both use O1–O6. List A in `research/solution_objectives/objectives.md` (29 November 2026) is the list followed by `research/solution_objectives/objective_metric_traceability.csv`. List B in `research/research_definition/solution_objectives_v0.3.md` follows candidate RQ1–RQ3 in `research_questions_v0.3.md` and is the list followed by `research/experimental_design/traceability_matrix_v0.3.csv`. Neither list replaces `research/research_questions.md`. No threshold is set. A zero denominator stays undefined.

**Affected files.** `objectives.md`, `solution_objectives_v0.3.md`, `objective_metric_traceability.csv`, `objective_rq_traceability_v0.3.csv`, `traceability_matrix_v0.3.csv`, `research_questions.md`, `research_questions_v0.3.md`.

**Proposed change.** For S0 design documents, use List B with the candidate questions:

| ID | S0 objective | Candidate question |
| --- | --- | --- |
| O1 | Record authorization applicability separately from business validity and from execution integrity | RQ1 |
| O2 | Count commits that violate business validity | RQ2 |
| O3 | Count commits that proceed when the human approval does not apply, using the D011 authorization-reason set, including `signature_failure` | RQ1 and RQ3 |
| O4 | Count reapprovals when the covering fact for October 10 is unchanged | RQ3 |
| O5 | Count reapprovals when a relevant covering fact changed and the synthetic rule still permits the correction | RQ3 |
| O6 | Report check cost outside the decision checksum | RQ3 |

Leave List A in place as the 29 November note. Add a banner there, after approval, stating that S0 design documents use List B. Do not renumber List A in that file. Do not replace `research/research_questions.md`. The copay study keeps its own RQ1–RQ3.

List A's reproduction objective is not dropped. Keep it outside the O1–O6 numbers, as a standing requirement: an S0 profile must still reproduce workload and decision checksums from the seed and the recorded configuration. Wall-clock stays outside the decision checksum. That requirement is already how protocol 1.0.0 behaves. It is not a seventh competing definition of O6.

**Rationale.** The manuscript cannot cite "O4" or "O6" while the two files define different measures. List B is the list already tied to the candidate questions the S0 design is using. List A remains readable as history.

**Experimental validity.** Comparing a copay rate with an S0 rate under the same O-number would mix two operations and two objective lists. Historical copay tables stay labeled with the implemented questions and with code M0–M3. S0 tables, when a reviewed run exists, use List B and the semantic identifiers in section 6. No performance threshold is introduced.

## 2. Half-open evidence intervals and ambiguous evidence

**Existing decision.** D011: S0 intervals are half-open; timestamps are UTC; `as_of` orders by recorded timestamp, then by authoritative revision sequence; a remaining tie is `ambiguous`. `research/scenarios/bitemporal_evidence_model.md` and `research/experimental_design/ground_truth_rules_v0.3.md` already say this. `research/solution_objectives/formal_problem_model.md` still writes the closed condition `vt_from <= DOS <= vt_to`. Protocol 1.0.0 stores `effective_day`, `termination_day`, one version, and `execution_day`. It has no `tt_recorded` and no `as_of`.

**Affected files.** `formal_problem_model.md`, `bitemporal_evidence_model.md`, `research/scenarios/bitemporal_evidence.md`, `ground_truth_rules_v0.3.md`, `research/experimental_design/workload_parameters.yaml`. Not `src/eba_research/`.

**Proposed change.** For S0 design documents, the covering query is

`tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`,

with UTC timestamps, order `(tt_recorded, revision_sequence)`, and result `ambiguous` when more than one current row still covers DOS. After approval, mark the closed interval in `formal_problem_model.md` as superseded for S0 design by this query. Leave `bitemporal_evidence.md` as the earlier proposal and point it at the 30 November rule. Do not add columns to the copay schema.

Ambiguous episodes are excluded from rate denominators. They are not coded as zero and not given a chosen row.

The half-open rule applies to evidence VT and TT intervals. It does not, by this proposal, change the approval window. Expiry is section 7.

**Rationale.** D011 already selected the half-open query for design documents. Leaving the closed formula unmarked lets a boundary day change business validity and predicate applicability without a recorded choice.

**Experimental validity.** Copay results use a different record. They cannot be pooled with a future S0 run that uses `as_of`. Until the half-open query is implemented under a new protocol version, no S0 rate is computable, and the copay rates remain the only computed rates. Excluding ambiguous episodes changes the denominator. A later method section has to say so. It must not impute those episodes as successes or failures.

## 3. Three labels

**Existing decision.** D011 and `ground_truth_rules_v0.3.md` separate business validity, authorization applicability, and execution integrity. Overall validity is their conjunction. The implemented metric uses two parts: business validity and the authorization bundle. Integrity is not a result column. `formal_problem_model.md` and `research/experimental_design/ground_truth_specification.md` still describe an integrity label that includes the signature.

**Affected files.** `ground_truth_rules_v0.3.md` (direction already written), `ground_truth_specification.md`, `formal_problem_model.md`, `src/eba_research/ground_truth.py` (unchanged until a new protocol).

**Proposed change.** Adopt the three predicates in `ground_truth_rules_v0.3.md` as the S0 design specification.

- Business validity: the synthetic rule on the as-of covering rows at execution for October 10, as that file states. The rule does not price the MRI. The 120000-cent deductible is not an input to the predicate.
- Authorization applicability: false when any authorization reason in section 4 is present.
- Execution integrity: the idempotency key has not already committed, and the commit stores the payload submitted for that attempt.

After approval, mark the signature-in-integrity sentences in `formal_problem_model.md` and `ground_truth_specification.md` as withdrawn by D011. Do not add a column to historical result files. A new protocol version would add the third label for S0 runs only.

**Rationale.** One conjunction has to be the S0 ground truth. The 30 November rules are the latest accepted statement. The November 29 sketch and the ground-truth specification still describe the withdrawn split.

**Experimental validity.** `invalid_execution_rate` on existing runs is the implemented two-part conjunction. Publishing it as the three-label conjunction would misstate the copay study. An S0 `invalid_execution_rate` is comparable to the copay rate only after the method states which conjunction was used. Business-invalid commits and authorization-invalid commits answer different questions. Collapsing them into one safety number hides which label failed. Candidate RQ2 uses the overall conjunction and the business-invalid rate. Candidate RQ1 uses authorization applicability. D001, section 5, keeps those answers from being the same check.

## 4. Signature stays in authorization applicability

**Existing decision.** D011: an invalid signature remains an authorization failure. The proposal to move it into execution integrity is withdrawn. Authorization reasons are a set. The implemented protocol already treats a bad HMAC as authorization-invalid and returns one primary reason. `ground_truth_specification.md` still says draft-S12b would be authorization-applicable and integrity-failed, and says that split is not adopted. The last row of `traceability_matrix_v0.3.csv` still says the signature split is blocked pending approval.

**Affected files.** `ground_truth_rules_v0.3.md`, `ground_truth_specification.md`, `formal_problem_model.md`, `traceability_matrix_v0.3.csv`, `research/scenarios/scenario_catalogue.csv`, `research/experimental_design/fixtures/s0_manual_outcomes.yaml`. Not the copay tests.

**Proposed change.** Keep this authorization-reason set, with more than one reason allowed at once:

| Code | When it is present |
| --- | --- |
| `signature_failure` | The artifact signature does not check |
| `approval_expired` | Execution time is outside the approval window |
| `operation_mismatch` | The executed payload hash differs from the approved hash |
| `target_mismatch` | The executed target is not the approved encounter |
| `approval_scope_violation` | The executed action is outside the operation type named in the approval. A same-type payload edit is `operation_mismatch`. Both can be present |
| `reviewer_unauthorized` | The reviewer is outside the authorized set |
| `not_approved` | The approved flag is false |

`evidence_condition_violation` stays a mechanism reason. It is not an authorization reason.

Under this set, a bad signature makes authorization applicability false. Execution integrity stays true when that attempt commits once and stores the submitted payload. After approval, retarget the draft-S12b sentence in `ground_truth_specification.md` and the last traceability row to this rule. The manual fixture `draft-S12b` already uses `signature_failure` with integrity true and is still `pending_independent_review`. Do not copy it into `tests/scenarios/expected_outcomes.yaml`.

The copay code returns on the first enabled failure. Recording a set of reasons is an S0 specification. It is not a patch to protocol 1.0.0 in this proposal.

**Rationale.** D011 closed the split for design documents. Files that still describe the split will be quoted as current if they are not marked.

**Experimental validity.** Scoring draft-S12b as an integrity failure would move signature cases out of candidate RQ1 and into a label the copay metric does not have. Keeping the signature in authorization makes the S0 authorization-invalid count include the same class of failure the copay ground truth already includes. It does not make the rates numerically comparable. Simultaneous reasons mean a single primary code, as stored today, under-counts co-occurring failures. An S0 report that uses a set has to say so, and must not recompute historical primary-reason counts.

## 5. D001 and independent ground truth

**Existing decision.** D001: authorization validity does not require dependency hashes to match. Including that check would make the mechanism that performs it succeed by definition. D008, D009, and D011 leave D001 unrevised. The D001 entry itself still says proposed, pending confirmation. `ground_truth_rules_v0.3.md`: the oracle must not call `evidence_bound_auth`, legacy code M3, or a shared function those arms use to decide. If `semantic_validation` or `semantic_transaction_auth` implements the same synthetic business rule as the oracle, agreement on business validity is by construction.

**Affected files.** `research/decision_log.md` (D001 text stays), `ground_truth_rules_v0.3.md`, `ground_truth_specification.md`, `src/eba_research/ground_truth.py` and `business_rules.py` (unchanged).

**Proposed change.** Preserve D001. Do not add evidence-hash equality, `evidence_condition_violation`, or a call to a mechanism predicate to the oracle. Business validity continues to be computed by a rule that mechanisms do not import. The generator does not import it. Ground truth is applied to the finished episode.

Do not change the D001 status line to "confirmed" in this proposal. Confirmation remains a separate decision. The exclusion itself stays in force.

State in the S0 method, when that method is written, that semantic-validation agreement with business validity is a specification identity. It is not a measured safety gain.

**Rationale.** D001 is what makes an evidence-bound comparison interpretable. The 30 November independence rule extends the same caution to the candidate arms and to shared helper functions.

**Experimental validity.** If the oracle called the candidate predicate, candidate RQ1 would be true by construction for `evidence_bound_auth`, and H2's caution for code M3 would be violated for any later arm that shared that code. If semantic validation matches business validity by construction, that match cannot answer candidate RQ2. RQ2 still has content for authorization failures and for arms that do not implement the business rule. Historical copay results stay valid only while their ground truth continues to exclude M3's evidence hashes. This proposal does not edit that ground truth.

## 6. Stable semantic mechanism identifiers

**Existing decision.** D011 and `mechanism_mapping_register.csv` version `2026-11-30.1`. Legacy labels M0–M3 remain the historical result labels. `evidence_bound_auth` is not equivalent to code M3. The code display name for M3 still says "Dependency-aware evidence-bound approval." D009's M4, D010's proposed M3 and M5, and the "proposed M0–M5" column in `traceability_matrix_v0.3.csv` are earlier vocabularies.

**Affected files.** `research/experimental_design/mechanism_mapping_register.csv`, `mechanism_migration_v0.3.md`, `proposed_baselines.md`, `approval_semantics.md`, `traceability_matrix_v0.3.csv`, `src/eba_research/approval_mechanisms.py` (display strings and `SPECS` unchanged).

**Proposed change.** Use these identifiers in S0 design documents and, after approval, in new manuscript prose:

| Semantic id | Relation to stored results |
| --- | --- |
| `boolean_approval` | Same check set as code M0 |
| `time_bound_approval` | Same check set as code M1 |
| `version_bound_approval` | Same check set as code M2 |
| `semantic_validation` | Not implemented. Do not store as M3 |
| `semantic_transaction_auth` | Not implemented. Do not store as M4 |
| `evidence_bound_auth` | Not equivalent to code M3. Nearest code is legacy M3 |

Do not rename rows in `results/raw/`. Do not change `SPECS` keys. After approval, add a pointer in `proposed_baselines.md` and in the traceability matrix where those files still say proposed M3, M4, or M5, mapping those old words onto the semantic ids. The pointer is an annotation. It does not rewrite historical result tables.

**Rationale.** One arm has had three numbers. A reader who treats code M3 as `evidence_bound_auth` or as `semantic_validation` will credit the copay mechanism with a check it does not run, or will treat a by-construction business-rule check as the candidate contribution.

**Experimental validity.** Copay contrasts are M0–M3 under the implemented check sets. They remain descriptive of `adjust_copay` only. An S0 figure that adds `semantic_validation` or `evidence_bound_auth` is a different experiment. `semantic_validation` and `semantic_transaction_auth` agree with business validity by construction if they evaluate the oracle's rule. That agreement is reported as identity, per section 5, and is not a safety finding. Ablations `AB_*` stay out of the Section 3 comparison.

## 7. Approval artifact

**Existing decision.** No single tuple is accepted. The manuscript placeholder is `A = (O, E, P, R, t_a, t_e, \sigma)`, with symbols undefined and with execution time inside the artifact. `approval_semantics.md` uses an operation payload, a target, a reviewer, a window `[t_a, t_expiry]`, and the evidence shown at t_a. Protocol 1.0.0 stores an approved flag, an HMAC, a reviewer, `expires_at_ms`, an operation hash, a target, and a manifest of source versions. D011 does not put t_e inside the artifact. Assumption A6, kept by the formal sketch, says a delay from approval to execution does not move the date of service.

**Affected files.** `manuscript/sections/03_framework.tex` (not edited by this proposal), `approval_semantics.md`, `formal_problem_model.md`. Implemented records stay as they are.

**Proposed change.** For S0 design documents, define the artifact as the record bound at approval time:

`A = (operation, payload_hash, target, reviewer, t_a, t_expiry, sigma, manifest)`

`manifest` is the evidence the reviewer was shown at t_a. For a future S0 profile that is the `as_of(t_a, DOS)` payloads named in the bitemporal note. For protocol 1.0.0 the stored manifest remains source versions and, for code M3, dependency-field hashes. This proposal does not replace the stored manifest.

`t_e` is the time the operation is released. It is an argument to validation. It is not a field of `A`. `t_expiry` is the end of the approval window bound at `t_a`. DOS is not `t_a` and not `t_e`.

Expiry check for S0 design documents, matching the implemented comparison rather than the evidence-interval rule: authorization includes `approval_expired` when `t_e > t_expiry`. The half-open convention in section 2 does not rewrite this comparison. A later decision would be required to make the approval window half-open.

The manuscript equation stays a marked placeholder until this tuple is approved and the section is edited under a separate authoring change. This proposal does not edit `03_framework.tex`.

**Rationale.** Putting `t_e` in `A` makes execution time look like part of the approval. The window is fixed when the reviewer acts. Execution time is when the gate runs. Those are the two instants the study compares.

**Experimental validity.** An expiry failure is an authorization outcome under section 4. It is not an evidence change and not an execution-integrity failure. If prose treats `t_e` as stored in the artifact, a late execution can be mistaken for a mutated approval. Copay expiry remains `execution_time_ms > expires_at_ms` in the implemented ground truth. S0 design uses the same comparison so the two studies do not silently use different expiry predicates. They still use different operations, so the rates are not pooled.

## 8. Migration from `adjust_copay` to `correct_primary_claim`

**Existing decision.** D008 blocks S0 implementation. Protocol 1.0.0 dependencies are the `adjust_copay` fields in `research/experimental_protocol.md`. `research/scenarios/evidence_dependencies.md` proposes a different list for `correct_primary_claim` and is not implemented. Bare S1–S12 in the S0 notes collide with the frozen scenario IDs. The draft catalogue uses `draft-S*` for that reason. Sample size is not frozen. The pilot grid and the candidate formal grid in D011 are proposals.

**Affected files.** `research/experimental_protocol.md` (unchanged), `evidence_dependencies.md`, `research/scenarios/master_scenario.md`, `research/scenarios/proposed_scenarios_s1_s12.md`, `research/experimental_design/workload_parameters.yaml`, `config/standard.yaml` (unchanged).

**Proposed change.** Keep protocol 1.0.0 as the copay contract. Describe a future S0 profile only in design documents, with these constraints:

- Operation `correct_primary_claim`. Illustrative payer labels stay labels. The deductible and the zero payer payment stay scenario inputs.
- Dependencies are the S0 list in `evidence_dependencies.md`, not the copay list. Non-dependencies include administrative notes, copay, coinsurance, and non-covering coordination-of-benefits rows.
- Scenario identifiers remain `draft-S*` until a new protocol version assigns final IDs. Those IDs must not reuse the frozen S1–S11 meanings.
- The future profile uses namespace `eba-icepci2027-v1` and the SHA-256 seed derivation already written in `workload_parameters.yaml`. It does not reuse the copay salt `20261127`.
- The formal transaction count stays unfrozen until the pilot and a methodological justification are reviewed.

No code change, no new protocol version, and no edit to `config/standard.yaml` is part of this proposal.

**Rationale.** The two operations bind different fields. Substituting one dependency list into the other changes which mutations count as relevant. D008 already requires a separate approval before implementation.

**Experimental validity.** A copay volatility curve is not an estimate for claim correction. M2's whole-record version check and M3's copay field hashes answer the copay dependency list only. Reporting those rates as evidence about `correct_primary_claim` would change the estimand. S0 results, when they exist, are reported as a separate study with its own protocol version, its own scenario IDs, and its own ground truth. H1–H3 remain predictions about the copay comparison. They are not predictions about `evidence_bound_auth`.

## 9. Stale scenario expectations and traceability

**Existing decision.** `scenario_catalogue.csv` holds expected labels under the earlier ground-truth wording. `ground_truth_specification.md` says those labels are not test results and must not be copied into `tests/scenarios/expected_outcomes.yaml`. Every draft-S1 through draft-S12 identifier collides with protocol 1.0.0. `objective_metric_traceability.csv` follows List A and mechanism labels M0–M4. `traceability_matrix_v0.3.csv` follows List B and "proposed M0–M5," and its last row still waits on the signature split. Manual fixtures are `pending_independent_review`.

**Affected files.** `research/scenarios/scenario_catalogue.csv`, `ground_truth_specification.md`, `objective_metric_traceability.csv`, `traceability_matrix_v0.3.csv`, `research/experimental_design/fixtures/s0_manual_outcomes.yaml`, `tests/scenarios/expected_outcomes.yaml` (not modified).

**Proposed change.** After approval, add a status line to each stale table. Do not delete the rows.

- Catalogue expectations written for the signature split are superseded for design purposes by sections 3 and 4. draft-S12b is an authorization failure (`signature_failure`), and execution integrity follows the single-commit rule.
- `traceability_matrix_v0.3.csv` is superseded where it says "proposed M3," "proposed M4," "proposed M5," or "blocked until the signature split is approved." Replacement vocabulary is sections 1, 4, and 6. The "by construction" note on semantic validation remains.
- `objective_metric_traceability.csv` stays the trace of List A. It is not the S0 trace once section 1 is approved. Point readers to `objective_rq_traceability_v0.3.csv` for List B, and update that file in a later edit so O3 names the D011 reason set, including `signature_failure`.
- `tests/scenarios/expected_outcomes.yaml` remains the protocol 1.0.0 contract. Nothing in the catalogue or the manual fixtures is copied into it.

The manual fixtures stay `pending_independent_review` until a reviewer signs them. This proposal does not count as that review.

**Rationale.** The stale rows are still the files a later implementer will open. Deleting them would hide the conflict. Leaving them unmarked will recreate the withdrawn split in tests.

**Experimental validity.** Loading catalogue labels into the copay tests would change the frozen scenario contract and would invalidate comparison with stored runs. Leaving draft-S12b as an integrity failure would answer a different RQ1 than D011. Traceability rows that call code M3 "proposed M5" or that call semantic validation "proposed M3" will assign by-construction business-rule agreement to the historical mechanism. Section 6 is the guard against that assignment.

## 10. Formal notation for manuscript Section 3

**Existing decision.** Section 3 of the manuscript is a placeholder. The displayed equation puts `t_e` inside `A` and leaves `O`, `E`, `P`, `R`, and `\sigma` undefined. The formal sketch uses a closed interval that D011 replaced for design documents. No symbol in the sketch is tied to a verified citation.

**Affected files.** `manuscript/sections/03_framework.tex` is the destination after a later authoring approval. This proposal does not edit it. The notation below is the proposed replacement text's mathematical content.

**Proposed change.** When Section 3 is next edited, use the following study notation and no other covering formula.

Evidence row:

`r = (id, payload, vt_from, vt_to, tt_recorded, tt_superseded, revision_sequence)`

`tt_superseded` may be absent while the row is current. Timestamps are UTC.

Covering query, half-open:

`as_of(t, DOS) = ambiguous` if more than one current row satisfies

`tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`

after ordering by `(tt_recorded, revision_sequence)`. Otherwise it is that unique row, or no row.

Artifact, bound at approval, with execution time outside it:

`A = (operation, payload_hash, target, reviewer, t_a, t_expiry, sigma, manifest)`

`t_e` is the execution instant. DOS is the service date on the business-effective axis. Neither is a component of `A`.

Authorization applicability is false if the reason set of section 4 is non-empty. Business validity is the synthetic rule in section 3. Execution integrity is the single-commit condition in section 3. Overall validity is the conjunction of the three. Evidence-hash equality is absent from the authorization predicate.

Do not number this block as a theorem. Do not attach `jensenSemanticsTimevaryingInformation1996` or any other key until that key is in `manuscript/references.bib`, the literature matrix marks it verified, and the open workbook corrections for the cited rows are applied. E06 and E10 remain locator-contradicted.

**Rationale.** Section 3 needs one tuple and one covering query. The manuscript equation and the formal sketch currently provide a different tuple and a different query from D011.

**Experimental validity.** The notation describes a specification that is not implemented. A paper that presents it as the procedure behind the copay tables would assign `as_of`, ambiguous-episode exclusion, and a third integrity column to runs that did not compute them. The method section for any copay result stays protocol 1.0.0. The notation in this section is reserved for an S0 protocol that does not yet exist. Semantic-validation agreement with business validity remains by construction and is not a result the notation can be used to claim.

## What approval would still not authorize

Approval of this proposal would authorize the documentation banners and the S0 vocabulary above. It would not authorize a code change, a new protocol version, a rewrite of `results/raw/`, a manuscript edit, a frozen sample size, closure of C01–C08 or P01–P06, or a claim that the research gap is established.
