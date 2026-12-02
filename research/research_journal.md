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
