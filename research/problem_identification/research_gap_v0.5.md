# Candidate research gap v0.5

Date: 3 December 2026. Status: provisional primary-author acceptance of the direction, subject to joint approval. Not established. Not manuscript prose. Not a protocol freeze. Not authorization to implement. The v2 workbook review is in `novelty_assessment_v0.5.md`.

This wording supersedes the contribution sentence in `research_gap_v0.4.md` for design documents. v0.4 and v0.3 remain the prior notes. P05, C01–C08, and the fourteen evidence corrections stay open. The paragraph on healthcare literature is the author’s positioning. The 2 December reassessment did not independently re-read those healthcare sources, and a missing row in that workbook does not confirm the gap. D001 is unchanged. The seven primary arms and the matched ablation direction are unchanged.

## Statement

Existing research establishes mechanisms for continuous authorization, transaction-specific authorization, temporal authorization, dependency-aware validation, transactional human approval and approval reuse. Healthcare literature also establishes the importance of retroactive eligibility, date-of-service validation, coordination of benefits and temporal evidence representation.

The candidate contribution of this study is therefore not the invention of evidence-bound approval, temporal authorization or bitemporal data management.

Instead, the study investigates the continuing applicability of recorded human approval for a synthetic primary-payer claims correction when retroactively effective evidence changes the business basis of the approved operation.

The specification distinguishes the business-effective date, source recording time, workflow visibility time, approval time, permission time and commit time.

A paired experimental design holds the original approval, service date, operation payload and source revision constant while varying when the revised evidence becomes visible to the executing workflow.

The evaluation distinguishes business validity, human authorization applicability and execution integrity, and separates invalid executions detectable using evidence available at commit from invalidity identifiable only in hindsight.

The study compares alternative authorization mechanisms and evaluates the combined effect of evidence-manifest binding and its commit-time enforcement through a matched ablation.

The originality of this domain-specific formalization and evaluation remains subject to substantive comparison with existing temporal authorization and transactional approval research. No superiority over established approaches is assumed.

## Literature bound on this wording

Gal and Atluri, CCS 2000, are abstract-level prior art for authorization predicates over valid time and transaction time. The proceedings text has not been read. Kouramajian and Fowler 1994 are abstract-level healthcare prior art for those two times. CMS guidance, as labeled by the co-author, separates a service date from recording and notification dates. Deng et al. and Guarded Commits remain the full-text precedents for a changed condition after approval and for commit-time reuse. None of these closes P05. HC16 is a candidate synthesis of one focused review, not a completed search.

The sentence on healthcare literature in the statement is the author’s positioning of importance. It is not a claim that those sources evaluate this comparison.

## Specification of the statement

`s0_protocol_amendment_v0.8.md` defines the six times, the workflow-visibility boundary, the paired factor, and the split between detectable invalid execution and hindsight-invalid execution. Draft v0.7 is not rewritten. `P` and `V` still use only the evidence visible at the time being labeled. A later row does not relabel an earlier permission.

The central test is the pair in `paired_visibility_fixtures.csv`. The source records one revision before the commit boundary in both episodes. Episode A can see it before that boundary. Episode B can see it only afterward. Business validity, authorization applicability, and execution integrity are scored separately. Detectable invalid commit and hindsight-invalid commit are different results. The comparison does not assume superiority over Guarded Commits or over conventional conditional authorization.

## Falsifying conditions

The candidate is not supported if any of the following holds.

1. The reported result collapses business validity, human authorization applicability, and execution integrity into one bit.
2. A revision visible only after commit is counted as an invalid execution at commit, or a revision visible at commit is counted only as hindsight.
3. The pair changes the approval, the service date, the operation payload, or the source revision when the stated factor is visibility time.
4. The comparison drops the business rule or the predicates from `conditional_authorization`, or treats manifest-hash equality as the oracle’s authorization label.
5. An independently read publication already specifies the same visibility boundary, the same three labels, and a comparison of this kind under equivalent evidence assumptions, whether or not it uses the same arm count or the same words. Absence from the December 2026 workbooks does not meet this condition.
6. The text presents evidence-bound approval, temporal authorization, or bitemporal data management as the invention, or assumes superiority over the established approaches named above.
