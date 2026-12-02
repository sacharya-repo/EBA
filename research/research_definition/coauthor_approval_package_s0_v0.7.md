# Co-author approval package, S0 draft v0.7

Date: 1 December 2026. The primary author approved D-P07-1 through D-P07-4 on this date. Decision D013 records that approval. This package asks the co-author to accept or amend those decisions. It is not itself co-author approval, not a protocol freeze, and not authorization to implement.

Read `research/experimental_design/s0_protocol_draft_v0.7.md`, `mechanism_check_matrix.csv`, the S0 section of `evaluation_metrics.md`, and `statistical_analysis_plan.md`. D001 is unchanged. Protocol 1.0.0 and the copay results are unchanged. C01–C08, P01–P06, and the fourteen evidence corrections stay open. Candidate gap v0.3 stays a hypothesis.

## Decisions for review

1. **Ablation.** `evidence_bound_no_manifest` is not an eighth primary mechanism. The contrast is the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. Transaction boundaries, reviewer-condition validation, and the other applicable concurrency controls match `evidence_bound_auth`. The contrast does not establish superiority over a fully hardened conventional conditional authorization mechanism. `conditional_authorization` keeps its business-rule check.

2. **Reapproval requirement rate.** The study stores `reapproval_required` and does not simulate a later human decision. The rate is not human effort and not a completed reapproval.

3. **Timed ambiguity.** Permission-time and commit-time ambiguity have separate classifications and denominators. Ambiguous permissions and ambiguous durable commits are reported separately and stay out of the validity rates.

4. **Pilots.** The functional readiness pilot is the deterministic seven-case script. The statistical pilot is 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30, on the seven primary mechanisms, with the ablation evaluated separately. The formal workload stays unfrozen. Seed identifiers are unset.

5. **Validity model already in the draft.** Pre-execution admissibility is `P = B ∧ H` at permission time. Committed execution validity is `V = B ∧ H ∧ I` at commit time. `I` is evaluated only for a durable commit. Invalid permission and false rejection use `P`. Invalid execution uses `V`. Evidence may change between the two times.

## Reply requested

For each numbered item: approved, approved with a stated amendment, or not approved. A response on this package does not close the literature review and does not freeze a sample size.
