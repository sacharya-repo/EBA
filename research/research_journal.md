# Research journal

Researcher-authored notes. The dashboard appends a dated entry when you save one. Check any number before you treat it as an observation.

## Entries

### 2026-11-28 — S0 proposal recorded, not implemented

Added a proposal for master scenario S0, retroactive dual coverage and a deductible misapplication, under `research/scenarios/`. The notes separate the billing defect from the approval-to-execution research problem, list operation-specific dependencies, describe business-effective time and system-recorded time, and propose a different S1–S12 series derived from S0.

No problem-identification file existed before this entry. The new working notes are `research/scenarios/problem_identification.md`. `research/research_brief.md` still states the implemented copay problem.

Protocol 1.0.0, the simulator, the configuration, the tests, and the manuscript were not changed. Decision D008 records that implementation waits for approval. The proposed scenario labels collide with the frozen S1–S11 labels. The proposed title and questions were not copied into the manuscript.

Nothing in this entry is an experimental result. BlueCross and Aetna are illustrative payer names.

### 2026-11-28 — DSRM Activity 1, temporal concepts

Problem-identification notes for valid time, transaction time, date of service, approval time, and execution time are in `research/problem_identification/`. The S0 proposal files were left as they were. Protocol 1.0.0, the simulator, and the manuscript were not changed.

Zotero was read locally. Six publication titles were copied into `claim_evidence_matrix.csv` with verification status `unverified`. No citation keys were stored in Zotero, so none were invented and `manuscript/references.bib` was not filled. Research assertions, supporting evidence, interpretations, candidate gaps, and counterarguments are empty. P1-T3 remains `todo`. P1-T3a is `in_progress`.

No passage was read. Nothing in this entry is a finding about those publications.

### 2026-11-29 — DSRM Activity 2 draft, Activity 3 preparation

Added provisional design notes for solution objectives, a formal problem sketch, approval semantics, an S0 domain and bitemporal query model, a draft scenario catalogue, healthcare assumptions, baselines M0–M4, a ground-truth specification, a protocol draft, metric definitions, unset workload parameters, threats, a figure plan, and unit-test specifications. Decision D009 records that the package is not adopted.

`research/scenarios/master_scenario.md` gained a pointer to those notes. Its scenario text is otherwise unchanged. Protocol 1.0.0, the simulator, the tests, and the manuscript were not changed. No performance target and no experimental result was written. The co-author's literature review was not edited.

### 2026-11-30 — Design decisions recorded, literature left open

The ingested co-author file is v1.0. Its claim and problem sheets are still Pending. Version 2.0 was not available to ingest. The fourteen evidence corrections remain open and are classed in `research/coauthor_review/v1.0/correction_classes.md`. C01–C08 and P01–P06 were not closed. Gap v0.3 is a provisional hypothesis only.

Design names for six arms are in `research/experimental_design/mechanism_mapping_register.csv`. Historical M3 results were not renamed. Ground-truth rules keep an invalid signature inside authorization validity and store multiple authorization reasons. Manual S0 fixtures are waiting for independent review. Pilot and candidate sample sizes are written down and the formal size is not frozen. Decision D011. Protocol 1.0.0 was not replaced. No mechanism was implemented. No manuscript conclusion was written.

### 2026-11-30 — Version 2.0 workbook archived

The Downloads file `EBA_Coauthor_Validation v2.0.xlsx` was copied unchanged into `research/coauthor_review/v2.0/`. Its evidence sheet matches v1.0. Its claim and problem sheets are populated and are stored as consolidated synthesis, not as joint approval. C01–C08 and P01–P06 stay open. The fourteen evidence corrections stay open. P05 stays unresolved, so the candidate gap remains a hypothesis. Decision D012. No manuscript conclusion was written.

### 2026-12-01 — Primary author approved the four v0.7 decisions

The primary author approved D-P07-1 through D-P07-4. The matched ablation measures manifest binding together with its commit-time enforcement. Shared transaction boundaries and reviewer-condition checks stay matched. The reapproval metric is a requirement rate, not a simulated review. Ambiguity is timed. The readiness pilot and the statistical pilot stay separate, and the formal workload stays unfrozen. Decision D013. That approval is not co-author approval, not a protocol freeze, and not permission to implement. The manuscript was not edited.

### 2026-12-03 — Candidate gap v0.5 stated

The primary author stated candidate gap v0.5. The study question is the continuing applicability of a recorded approval when retroactively effective evidence changes the business basis of a synthetic primary-payer correction. Source recording time and workflow visibility time are distinguished. The primary factor is visibility time of a fixed revision. Commit-time invalidity and hindsight-only invalidity are separate. Decision D014. The statement is not an established gap, not co-author approval, and not a protocol amendment. The manuscript was not edited.

### 2026-12-03 — Amendment v0.8 recorded, not implemented

The v2 novelty workbook and its healthcare sheet were reviewed. Gal and Atluri 2000 stay abstract-level prior art. P05 stays open. Amendment v0.8 specifies workflow visibility, four paired visibility episodes, and a hindsight rate bounded by an episode horizon. Decision D015. The direction is provisional and awaits joint approval. The manuscript was not edited. No code was changed.

### 2026-12-03 — Central pair set to two episodes

The co-author note signed Diptiman was read with the v2 workbook already in the repository. The central fixture is now episode A visible at 10:07 and episode B visible at 10:11, around a 10:09 commit boundary. Eight general novelty claims are withdrawn in the v0.5 assessment. P05 stays open. Decision D016. The manuscript was not edited.

### 2026-12-03 — Returned review reconciled, not approved

The reviewed workbook and the paired outcome note agree with the conditional central judgments. Their support comments and Confirmed status cells are not joint approval. Sign-off is blank. The outcome note says the review was not blinded. Clarifications v0.9, the statistical-pilot candidate, and an input-only additional fixture workbook are proposals. Decision D017. The manuscript was not edited. No code was run.

### 2026-12-04 — Primary author approved the fourteen v0.9 decisions

Shantanu Acharya approved J08-01 through J08-07, C08-A through C08-D, and the v0.9 pilot parameters Pilot-P, Pilot-Q, and Pilot-S. Additional conditions: none. Decision D018. Co-author approval and joint approval are still open. The protocol is not frozen and implementation is not authorized. The citation restriction and the Guarded Commits restriction stay in place. P05 stays open.

The pilot specification’s drawn recording time and visibility windows were not replaced by fixed clocks at 10:05, 10:07, and 10:11. Those fixed times, a successor frozen to central `cov-2`, and a routing of other mutations to the deterministic fixtures remain unconfirmed.

An author-only input audit of the additional fixtures was written and was not treated as human verification. AV-exc, as its input row is written, does not show a condition that was true at approval and later became false. The fixture files were not edited. A separate temporal-loss fixture was described for later author confirmation and was not created. Reviewer and joint-approval workbooks were prepared. The independent-review package is the one to send first. The manuscript was not edited. No code was run.

### 2026-12-04 — Seven supplemental primary-author decisions recorded

Shantanu Acharya approved FC-01, GC-01, and PC-01 through PC-05. Additional conditions: none. Decision D019. The fourteen D018 approvals stand. The combined primary-author register is twenty-one decisions. Co-author approval and joint approval are still open. The protocol is not frozen and implementation is not authorized.

AV-exc is now a completed authorization-inapplicability input. The stored Aetna condition is unsatisfied from approval onward on BlueCross-visible `cov-1`. No `cov-2` was added, and no temporal-loss fixture was created. AV-binv was checked and its empty-condition contrast was left in place. The oracle reason `authorized_condition_unsatisfied` and the mechanism reason `evidence_condition_violation` stay separate. The v0.3 reason table was not rewritten.

The initial statistical pilot now uses fixed clocks at 10:05, 10:07, and 10:11, central `cov-2` as its only qualifying revision, and deterministic fixtures for the other mutation categories. The D018 counts are unchanged. The formal workload stays unfrozen. No generator was written and no pilot was run.

Versioned reviewer and joint-approval workbooks were prepared. The v0.9.1 independent-review package is the one to send first. The joint-approval package waits because its readiness text names the separation role of the two blocking fixtures. The v0.9 packages were not overwritten. The manuscript was not edited. P05 stays open. The citation restriction and the Guarded Commits restriction stay in place.
