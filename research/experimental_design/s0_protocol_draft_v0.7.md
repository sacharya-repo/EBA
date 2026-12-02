# S0 protocol draft v0.7

Date: 1 December 2026. Status: draft, with primary-author decisions D-P07-1 through D-P07-4 recorded in D013. Supersedes `s0_protocol_draft_v0.6.md` for the validity model, the matched contrast, and the metric formulas. v0.6 remains the prior draft. This file is not protocol 1.0.0, is not frozen, and does not authorize a run. Co-author approval is still open.

Normative tables: `mechanism_check_matrix.csv`, the S0 section of `evaluation_metrics.md`, `statistical_analysis_plan.md`, and `s0_implementation_plan.md`.

## 1. Validity

Permission time and commit time are different states. Evidence may change between them.

`P = B ∧ H` on the rows visible at permission time. `P` is undefined if any required evidence type is ambiguous then.

`I` is evaluated only when a durable commit exists. It is true when that commit is the single commit of the submitted payload. A rejected episode does not receive a false integrity label.

`V = B ∧ H ∧ I` on the commit-time state. `V` is undefined when there is no durable commit or when commit-time evidence makes `B` or `H` undefined.

| Outcome | Rule |
| --- | --- |
| Invalid permission | Permission is allow and permission-time `P` is false |
| False rejection | Permission is reject and permission-time `P` is true |
| Invalid execution | A durable commit exists and commit-time `V` is false |
| Valid completion | A durable commit exists and commit-time `V` is true |

A permission that was admissible can become an invalid execution if `B` or `H` is false at commit time. A permission that was inadmissible is not reclassified by a later repair of the evidence. A commit-time abort leaves no `V`. It is not an invalid execution and, because the permission was allow, it is not a false rejection.

D001 is unchanged. The oracle does not import an arm and does not treat hash equality as authorization.

## 2. Comparison

The seven primary arms remain `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, `conditional_authorization`, and `evidence_bound_auth`. The same generated episodes are replayed through each arm.

`conditional_authorization` keeps business-rule validation, transaction identity, target, date-of-service binding, expiry, and explicit predicates. It is not given fewer of those checks.

The matched contrast is the ablation `evidence_bound_no_manifest`. It is not an eighth primary arm. It measures the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. Those two rows are one contrast. The ablation matches `evidence_bound_auth` on the transaction boundary, reviewer-condition validation, idempotency, and every other applicable concurrency control. It does not bind dependency-field hashes and does not recheck those hashes at commit time.

This contrast does not establish superiority over a fully hardened conventional conditional authorization mechanism. `conditional_authorization` stays a primary arm and keeps its business-rule check. If a later edit makes the ablation row identical to `evidence_bound_auth`, one of those two rows is removed.

Historical code M3 is not either column. Stored copay labels are not renamed.

## 3. Questions

Candidate RQ1–RQ3 and objectives O1–O6 in the v0.3 list still name the study. They do not replace the copay questions. RQ1 uses permission-time `H` and commit-time authorization-invalid commits. RQ2 uses commit-time `V` and business-invalid commits. RQ3 uses the reapproval requirement rate, false rejection from `P`, and the operation count. No rate is predicted.

## 4. Metrics and analysis

Exact numerators and denominators are in the S0 section of `evaluation_metrics.md`. They cover valid completion, invalid permission, invalid execution incidence, invalid commit proportion, authorization-invalid commits, business-invalid commits, false rejection, the reapproval requirement rate, ambiguous permission, ambiguous execution, and validation overhead. A zero denominator is undefined.

The reapproval requirement rate counts the stored flag `reapproval_required`. The draft does not simulate a later human decision. The rate is not human effort and not a completed reapproval.

Ambiguous evidence at permission time and at commit time uses separate denominators. Allows on permission-time ambiguous episodes, and durable commits on commit-time ambiguous episodes, are reported separately and stay out of the validity rates.

The analysis plan pairs seed-level summaries on the shared episodes, reports descriptive t intervals and a paired effect size, and evaluates the ablation separately from the seven primary mechanisms. The formal sample size stays unfrozen until the statistical pilot is reviewed.

## 5. Readiness

The readiness script is in `s0_implementation_plan.md`. Independent review uses `fixture_validation_checklist.md`. Implementation acceptance uses `implementation_readiness_checklist.md`. The cases are concurrency across the permission-commit gap, missing evidence, ambiguous evidence, expiry, a bad signature, a duplicate attempt, and a business-valid authorization-invalid operation. They are not frozen S1–S11. The statistical pilot is the configuration in D-P07-4. It is not this script.

## 6. Safeguards

Do not replace `research/experimental_protocol.md` with this draft. Do not edit copay tests, copay code, or `results/raw/`. Do not claim the research gap is established.
