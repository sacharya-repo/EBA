# Problem identification

Status: working notes for review. These notes do not replace `research/research_brief.md`, `research/research_questions.md`, or protocol 1.0.0. No earlier file in this workspace was titled as problem-identification notes. The implemented problem statement remains the copay-correction brief.

## Implemented problem, left in place

`research/research_brief.md` identifies this problem: a human may approve an AI-proposed benefit-record correction, and eligibility or policy evidence may change before execution. A Boolean approval flag does not show that the approved action is still supported. The implemented operation is `adjust_copay` on a synthetic benefit record.

That statement, the manuscript prompts, and the simulator stay as they are until this proposal is approved.

## Business defect in S0

S0, defined in `master_scenario.md`, begins with a billing defect. The provider system billed BlueCross PPO as primary for an October 10 outpatient knee MRI. The recorded result was a $1,200 deductible and no payer payment. A later recording says that Aetna HDHP was primary from October 1 and that BlueCross PPO was secondary. The initial patient liability was therefore based on a coverage order that the later recording contradicts.

The defect is a revenue-cycle and patient-liability problem: the initial adjudication used a primary payer that the subsequent coordination-of-benefits recording does not support for that service date. Putting the bill on hold, checking eligibility, checking the coverage order, checking authorization, and submitting a corrected claim are the operational response to that defect.

This study does not claim to detect that defect, to decide which payer should have been primary, or to calculate the corrected deductible. BlueCross and Aetna remain illustrative names.

## Research problem

The research problem starts after a person has approved the correction. The approved operation is `correct_primary_claim`. Supporting evidence can still change before that operation executes. The question is whether the human approval continues to apply to the operation that will run.

Evidence that can change includes the coverage order for the service date, the eligibility interval, the authorization, and the correction payload. A change can also be only a new system recording of the same business fact, or a recording that applies to a different interval and not to October 10. Those cases are separated in `bitemporal_evidence.md`.

The research problem is the approval-to-execution gap. It is the same kind of question as the implemented copay study. The operation and the evidence are different. Versioning, cryptographic binding, concurrency control, bitemporal data, and authorization are not claimed as contributions of this proposal. `research/literature_review_matrix.csv` has no verified sources. A novelty claim would require sources checked against the original publications.

## What would change if this problem is adopted

Adopting S0 would replace the motivating use case in the brief and the manuscript. It would not, by itself, answer the questions. The questions to test would be the proposed questions in `proposed_title_and_questions.md`. The implemented questions in `research/research_questions.md` remain the questions the current code tests.
