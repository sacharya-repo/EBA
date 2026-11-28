# Proposed title and research questions

Status: proposal for review. Not adopted. The working title in `research/research_brief.md` and the questions in `research/research_questions.md` remain the implemented study. The manuscript is unchanged.

## Title

Proposed title:

Evidence-Bound Human Approval for Claim Corrections after a Retroactive Coverage Change: A Synthetic Experiment

The current title evaluates benefit-record corrections. This title names the proposed operation and the synthetic setting. It does not say that the mechanism or the bitemporal model is new. That claim is unavailable until the literature matrix has verified sources.

## Questions

These are the questions an approved S0 study would test. They are not answers.

### Proposed RQ1

When evidence that supported an approved claim correction changes before execution, how do conventional, time-bound, version-bound, and dependency-aware approval differ in invalid executions?

Operational reading, if implemented: `invalid_execution_rate` for M0, M1, M2, and M3 on the same seeded S0 workloads. The implemented RQ1 asks this for conventional approval on the copay workload.

### Proposed RQ2

When a new recording does not change the business-effective evidence for the encounter, how does dependency-aware approval compare with version-bound approval on unnecessary reapproval?

Operational reading, if implemented: `unnecessary_reapproval_rate` for M3 versus M2 on proposed S2, S9, and S11. Also report `conservative_reapproval_rate` on proposed S4, where a dependency changes and the synthetic rule still permits the correction.

### Proposed RQ3

What validation overhead does checking the operation-specific evidence add on this synthetic workload?

Operational reading, if implemented: reapproval, false rejection, deterministic operation counts, and host-specific wall-clock time, using the metrics already defined in `src/eba_research/metrics.py`.

## Questions this proposal does not ask

The correct primary payer, the correct patient liability, the clinical appropriateness of the MRI, and the legal sufficiency of the approval are outside the study. Secondary adjudication and financial reconciliation are workflow context, not measured outcomes.
