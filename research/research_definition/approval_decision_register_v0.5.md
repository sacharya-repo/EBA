# Approval decision register v0.5

Date: 1 December 2026. Companion to `specification_reconciliation_v0.5.md`. This register does not implement a change and is not a commit.

Status labels:

| Label | Meaning |
| --- | --- |
| `accepted_design_document` | Already recorded, principally D011. Applies to design documents. Does not change protocol 1.0.0. |
| `provisional_primary_author` | The primary author provisionally accepts this v0.4 direction. Pending co-author approval. |
| `proposed_v0.5` | New detail in the v0.5 amendments. Pending co-author approval. Not implemented. |

## R05-01 — S0 objectives follow candidate questions v0.3

- **Status:** `provisional_primary_author`
- **Decision:** S0 design documents use List B in `solution_objectives_v0.3.md` as O1–O6. List A in `objectives.md` stays as the 29 November note and is not renumbered. `research/research_questions.md` stays the copay question list. Reproduction stays a standing checksum requirement outside O1–O6.
- **Alternatives:** Keep both lists active. Renumber List A to match List B in place.
- **Rationale:** The two lists reuse O4 and O6 for different measures.
- **Affected files:** `objectives.md`, `solution_objectives_v0.3.md`, `objective_metric_traceability.csv`, `objective_rq_traceability_v0.3.csv`, `traceability_matrix_v0.3.csv`, `research_questions.md`, `research_questions_v0.3.md`
- **Experimental implications:** Copay tables stay under the implemented questions and M0–M3. S0 tables, after a reviewed run, use List B. No threshold is set.

## R05-02 — Half-open evidence intervals

- **Status:** `accepted_design_document` (D011)
- **Decision:** S0 evidence intervals are half-open and UTC. This does not rewrite the approval-window comparison.
- **Alternatives:** The closed interval still written in `formal_problem_model.md`.
- **Rationale:** D011 already selected the half-open query for design documents. The formal sketch was not updated.
- **Affected files:** `formal_problem_model.md`, `bitemporal_evidence_model.md`, `bitemporal_evidence.md`, `ground_truth_rules_v0.3.md`, `workload_parameters.yaml`. Not the copay schema.
- **Experimental implications:** Copay results use another record and cannot be pooled with a future `as_of` run. Boundary days would change if the closed formula were used instead.

## R05-03 — Per-type unique, missing, and ambiguous outcomes

- **Status:** `proposed_v0.5`
- **Decision:** `coverage_order`, `eligibility`, and `authorization` each have their own `unique`, `missing`, or `ambiguous` result.
- **Alternatives:** One query over a combined row. Let one type's unique row stand in for a missing type.
- **Rationale:** The synthetic rule reads three covering facts. A single combined outcome hides which fact failed.
- **Affected files:** `bitemporal_evidence_model.md`, `ground_truth_rules_v0.3.md`, `formal_problem_model.md`, future S0 catalogue. Not protocol 1.0.0.
- **Experimental implications:** Failure and exclusion counts can be stratified by type. A combined query would change which episodes are business-invalid.

## R05-04 — Open-ended transaction time and revision sequence

- **Status:** `proposed_v0.5`. The order key itself is `accepted_design_document` under D011. The absent-end and missing-sequence rules are new.
- **Decision:** Absent `tt_superseded` means current for every time at or after `tt_recorded`. No sentinel date. A unique winner is the sole lexicographic maximum of `(tt_recorded, revision_sequence)`. A shared maximum, or a shared timestamp with a missing sequence and a rival, is `ambiguous`. One covering row with no rival is `unique` even without a sequence.
- **Alternatives:** Treat a missing sequence as zero. Break ties by row identifier.
- **Rationale:** A sentinel date can collide with a real timestamp. An invented sequence or row-id tie break silently chooses a covering fact.
- **Affected files:** `bitemporal_evidence_model.md`, `ground_truth_rules_v0.3.md`, `workload_parameters.yaml`
- **Experimental implications:** Tie-break choice changes business validity and condition evaluation on tied rows. Ambiguous episodes leave the denominators under R05-05.

## R05-05 — Missing stays in the denominator; ambiguous episodes are suspended

- **Status:** `proposed_v0.5`
- **Decision:** `evidence_missing_<type>` makes business validity false and stays in the safety denominators. Any `evidence_ambiguous_<type>` suspends the episode, leaves `B`, `H`, `I`, and `V` undefined, and excludes it from validity and reapproval denominators. Excluded episodes are counted in a separate report, including the mechanism's allow or reject. Ambiguity codes are not authorization reasons.
- **Alternatives:** Suspend missing episodes too. Score ambiguous episodes as business-invalid. Impute them as zero.
- **Rationale:** Absence of a required row is a determinate rule failure. A tie has no determinate row, so scoring it as invalid or valid invents a fact.
- **Affected files:** `ground_truth_rules_v0.3.md`, `workload_parameters.yaml`, future metric definitions. Not `metrics.py` until a new protocol.
- **Experimental implications:** Suspension changes denominators and must be reported beside every rate. Scoring ties as invalid would inflate the business-invalid rate. Dropping mechanism actions on excluded episodes would hide how arms treat unresolved evidence.

## R05-06 — Three ground-truth labels

- **Status:** `accepted_design_document` for the separation (D011). `provisional_primary_author` for using `ground_truth_rules_v0.3.md` as the S0 wording, amended by R05-05 and R05-09.
- **Decision:** Overall validity is business validity and authorization applicability and execution integrity, when it is defined. The copay metric remains the implemented two-part conjunction.
- **Alternatives:** Keep a single bundled validity label for S0.
- **Rationale:** Candidate RQ1 and RQ2 ask different questions. One bundled rate cannot answer both.
- **Affected files:** `ground_truth_rules_v0.3.md`, `ground_truth_specification.md`, `formal_problem_model.md`. `ground_truth.py` unchanged.
- **Experimental implications:** Historical `invalid_execution_rate` is not the three-label conjunction. An S0 rate has to name which conjunction it used.

## R05-07 — Signature remains an authorization failure

- **Status:** `accepted_design_document` (D011)
- **Decision:** `signature_failure` stays in the authorization-reason set. Execution integrity stays true when the commit is single and stores the submitted payload. The move of signatures into integrity is withdrawn.
- **Alternatives:** The split still described in `ground_truth_specification.md` and the last row of `traceability_matrix_v0.3.csv`.
- **Rationale:** D011 withdrew the split. Those files still describe it.
- **Affected files:** `ground_truth_rules_v0.3.md`, `ground_truth_specification.md`, `formal_problem_model.md`, `traceability_matrix_v0.3.csv`, `scenario_catalogue.csv`, `fixtures/s0_manual_outcomes.yaml`
- **Experimental implications:** draft-S12b scored as an integrity failure would answer a different RQ1 than D011. Copay ground truth already treats a bad HMAC as authorization-invalid. The rates are still not pooled.

## R05-08 — Preserve D001 and oracle independence

- **Status:** `accepted_design_document` (D001, retained by D008, D009, and D011). The D001 status line remains pending confirmation.
- **Decision:** The oracle does not require evidence-hash equality and does not call a mechanism predicate or a shared decision function. Semantic-validation agreement with business validity is by construction and is reported as identity.
- **Alternatives:** Put dependency-hash equality into authorization validity.
- **Rationale:** That inclusion would make the arm that checks those hashes correct by definition.
- **Affected files:** `decision_log.md`, `ground_truth_rules_v0.3.md`, `ground_truth_specification.md`. `ground_truth.py` and `business_rules.py` unchanged.
- **Experimental implications:** Candidate RQ1 and RQ2 are interpretable only while this exclusion holds. Copay H2 has the same condition for code M3.

## R05-09 — Reviewer-authorized conditions are a separate oracle judgment

- **Status:** `proposed_v0.5`
- **Decision:** Distinguish business validity, reviewer-authorized semantic conditions, and mechanism-specific evidence checks. The current D011 reason set does not capture a reviewer condition becoming false. Propose oracle reason `authorized_condition_unsatisfied`, evaluated by the oracle from the conditions stored on the artifact. Do not reuse `evidence_condition_violation` for that judgment.
- **Alternatives:** Overload `approval_scope_violation`. Treat the failure as business-invalid. Leave the reason set unchanged.
- **Rationale:** Scope is the operation type. The business rule is not the reviewer's written condition. The mechanism reason is not an oracle reason.
- **Affected files:** `ground_truth_rules_v0.3.md`, `approval_semantics.md`, `solution_objectives_v0.3.md` if O3 is extended after approval. Not the copay `ReasonCode` enum.
- **Experimental implications:** Without this reason, Class Exc is invisible inside authorization and can be misread as a successful semantic check. Adding it only on the mechanism side would make `evidence_bound_auth` correct by construction.

## R05-10 — Four episode classes separate the arms

- **Status:** `proposed_v0.5`
- **Decision:** Specify classes Eq, Mat, Inv, and Exc in `specification_reconciliation_v0.5.md` section 2.4. `semantic_transaction_auth` can allow Class Exc while the oracle marks authorization false. `evidence_bound_auth` is not defined as the oracle and is not given predicate `B`.
- **Alternatives:** Define `evidence_bound_auth` as `B` plus the transaction bounds plus the condition list, implemented by one shared function.
- **Rationale:** The shared function would make Inv and Exc correct by construction for that arm.
- **Affected files:** future S0 catalogue, `approval_semantics.md`, `mechanism_mapping_register.csv` notes. Not `tests/scenarios/expected_outcomes.yaml`.
- **Experimental implications:** Class Inv safety for the semantic arms is identity with `B`, not a finding. Class Exc is the contrast between `semantic_transaction_auth` and an evidence-bound runtime. Class Eq is where a hash or version check becomes a false rejection against the oracle.

## R05-11 — Stable semantic mechanism identifiers

- **Status:** `accepted_design_document` (D011 and mapping register `2026-11-30.1`)
- **Decision:** Use `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, and `evidence_bound_auth`. Do not rename stored M0–M3. `evidence_bound_auth` is not code M3.
- **Alternatives:** The M0–M5 numbering in D009, D010, and `traceability_matrix_v0.3.csv`.
- **Rationale:** Those numbers assign different checks to the same label.
- **Affected files:** `mechanism_mapping_register.csv`, `mechanism_migration_v0.3.md`, `proposed_baselines.md`, `approval_semantics.md`, `traceability_matrix_v0.3.csv`. `approval_mechanisms.py` unchanged.
- **Experimental implications:** Copay contrasts stay M0–M3 on `adjust_copay`. S0 arms are a different experiment. Renaming historical rows would break comparison with stored runs.

## R05-12 — Approval artifact schema

- **Status:** `proposed_v0.5`. The smaller v0.4 tuple that kept `t_e` out of `A` is `provisional_primary_author`.
- **Decision:** Required fields are approval id, decision, reviewer, operation type, payload hash, target, `t_a`, `t_expiry`, date-of-service binding, artifact version, semantics version, and authenticator. Optional fields are evidence manifest, explicit approval conditions, and extra permitted scope. The authenticator covers the required body except itself and every optional field that is present. `t_e` is a validation input and is unsigned. Expiry is `t_e > t_expiry`.
- **Alternatives:** The manuscript placeholder that stores `t_e` inside `A`. Making the manifest and conditions required for every arm, including boolean approval.
- **Rationale:** Execution time is not known as a bound at approval. Empty conditions are how boolean approval avoids `authorized_condition_unsatisfied`.
- **Affected files:** `approval_semantics.md`, `formal_problem_model.md`, `manuscript/sections/03_framework.tex` only after a later authoring approval. Copay approval records unchanged.
- **Experimental implications:** Binding `t_e` into the artifact would make a delayed execution look like a changed approval. Changing the copay HMAC body would change protocol 1.0.0 decision checksums. This schema does not do that.

## R05-13 — Ground-truth notation is not a mechanism decision

- **Status:** `proposed_v0.5`
- **Decision:** Use `Q_k`, `A`, `B`, `H`, `I`, `V`, and `D_m` as in specification section 4. `D_m` is not one of the ground-truth predicates. Do not edit the manuscript equation in this round.
- **Alternatives:** Publish the current placeholder `A = (O, E, P, R, t_a, t_e, σ)` as the definition.
- **Rationale:** That placeholder puts execution time inside the artifact and leaves the other symbols undefined. It also disagrees with the half-open query.
- **Affected files:** `formal_problem_model.md` after approval. `manuscript/sections/03_framework.tex` not in this round.
- **Experimental implications:** Typesetting the placeholder as the procedure behind copay tables would assign `as_of`, exclusion of ambiguous episodes, and a third integrity label to runs that did not compute them.

## R05-14 — S0 migration stays blocked

- **Status:** `accepted_design_document` for the block (D008). `provisional_primary_author` for keeping `draft-*` identifiers and the separate S0 dependency list.
- **Decision:** `correct_primary_claim` does not replace `adjust_copay`. Frozen scenario identifiers and `config/standard.yaml` stay. A future S0 profile uses namespace `eba-icepci2027-v1` and does not reuse salt `20261127`. Formal sample size stays unfrozen.
- **Alternatives:** Retarget protocol 1.0.0 at the claim-correction operation.
- **Rationale:** The dependency lists differ. Reusing S1–S12 would overwrite frozen meanings.
- **Affected files:** `experimental_protocol.md` (unchanged), `evidence_dependencies.md`, `master_scenario.md`, `workload_parameters.yaml`, `config/standard.yaml` (unchanged)
- **Experimental implications:** Copay volatility results are not estimates for claim correction. H1–H3 stay copay predictions.

## R05-15 — Mark stale expectations; do not load them into tests

- **Status:** `provisional_primary_author`
- **Decision:** After approval, banner the catalogue and the v0.3 traceability rows that still use the signature split or proposed M3–M5. Do not copy them into `tests/scenarios/expected_outcomes.yaml`. Fixtures remain `pending_independent_review`.
- **Alternatives:** Delete the stale rows. Promote the catalogue into the copay tests.
- **Rationale:** Deletion hides the conflict. Promotion would change the frozen test contract.
- **Affected files:** `scenario_catalogue.csv`, `ground_truth_specification.md`, `objective_metric_traceability.csv`, `traceability_matrix_v0.3.csv`, `fixtures/s0_manual_outcomes.yaml`, `tests/scenarios/expected_outcomes.yaml` (not edited)
- **Experimental implications:** Loading those labels would make stored copay comparisons unreproducible against the current tests and would score signatures under the withdrawn split.

## R05-16 — Safeguards that are not design choices

- **Status:** constraint on this proposal
- **Decision:** Do not claim novelty, validate citations, implement S0, freeze sample sizes, or modify protocol 1.0.0, copay code, historical results, frozen scenario identifiers, tests, or the manuscript.
- **Alternatives:** none in this round
- **Rationale:** P05 is unresolved. The primary author's acceptance is provisional. Co-author approval of the `proposed_v0.5` rows is still open.
- **Affected files:** none are authorized for edit by this register
- **Experimental implications:** The only computed rates remain the copay rates under protocol 1.0.0.
