# Healthcare domain assumptions and simplifications

Status: proposal for review. These choices apply only if S0 is approved. Assumptions A1–A19 still govern the implemented copay study. They are not edited by this note.

## Illustrative names and synthetic facts

- BlueCross PPO and Aetna HDHP are labels. The study does not represent either organization's coverage rules, coordination-of-benefits practice, authorization practice, or systems.
- PPO and HDHP are not modeled as plan types. No deductible accumulator, out-of-pocket limit, or coinsurance schedule is applied.
- The $1,200 deductible and the $0 payer payment are recorded inputs of the initial synthetic adjudication. The study does not calculate them and does not calculate a corrected patient liability.
- The person, the encounter, and every identifier are synthetic. No real member, patient, or client data is used.
- The procedure is the label "outpatient knee MRI." It is not a claim that a particular procedure code was billed or that a particular authorization policy applies.

## What the simulator would still not be

- It would not be a claims-adjudication engine.
- It would not send or parse X12, or call a payer, clearinghouse, or eligibility service.
- It would not post a secondary claim or a ledger entry.
- It would not use an LLM as the proposer, the reviewer, or the execution gate.
- It would not decide the legally correct primary payer. The revised order is an injected recording.

## Simplifications that keep the episode testable

- One encounter, one service date, one correction operation, and one human approval.
- The coverage order is an ordered pair of payer labels plus a business-effective interval. It is not a model of coordination-of-benefits law.
- Authorization is a synthetic status and a business-effective interval tied to the encounter. It is not a utilization-management workflow.
- The patient billing hold is a workflow state. Only its administrative note is used, and that note is not a dependency of the correction.
- Eligibility, the covering coverage order, and the covering authorization are the business facts the synthetic rule would read. Administrative member attributes are ignored, as `Member.coverage_status` is ignored in the implemented rule.
- Money, if stored, stays in integer cents, consistent with assumption A2. $1,200 is 120000 cents. The payer payment input is 0 cents.
- The approval is for a payload that is permitted at approval time. Later invalidity comes from an injected change, consistent with the role of assumption A5.
- Business validity and authorization validity stay separate. Evidence-hash equality is not an authorization check. That is decision D001, and this proposal retains it.
- A zero denominator remains an undefined rate. The proposal does not treat an undefined rate as zero.

## Threats these simplifications create

A single synthetic encounter and a toy coverage rule would not support a claim about insurer operations, patient collections, or clinical appropriateness. That limit is already stated for the copay study in `research/threats_to_validity.md`. S0 does not remove it. A manuscript that uses S0 would still need sources the researcher has read before it claims a gap in the literature.
