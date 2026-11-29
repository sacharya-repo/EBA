# S0 — Retroactive dual coverage and deductible misapplication

Status: proposal for review. This scenario is not part of experimental protocol 1.0.0. The simulator, tests, configuration, and manuscript are unchanged.

BlueCross and Aetna are illustrative payer names. They do not represent those organizations' policies, contracts, benefit designs, or system behavior. PPO and HDHP are labels in the story. The study does not apply a real plan rule, a coordination-of-benefits statute, or a claims-adjudication formula. All people, identifiers, and amounts below are synthetic.

The year is unspecified. October 1 and October 10 are dates in the same year.

## Encounter

A synthetic patient receives an outpatient knee MRI on October 10.

At the time of the initial bill, the provider's revenue-cycle system treats BlueCross PPO as the primary payer. The recorded adjudication of that bill is:

- deductible applied: $1,200
- payer payment: $0

Those two amounts are inputs that describe the initial synthetic adjudication. They are not the output of a benefit calculation, and they are not a claim about the correct patient liability.

Later, the system records a different coverage order: Aetna HDHP is primary for service dates on and after October 1, and BlueCross PPO is secondary. The designation is retroactive relative to the MRI. October 10 falls inside the newly recorded primary interval. October 1 is the business-effective start of that designation, not the time the provider system recorded it.

## What the business workflow is trying to do

The provider revenue-cycle workflow, in order, is:

1. Place the patient bill on hold so the $1,200 deductible is not collected on the strength of the initial adjudication.
2. Verify historical eligibility for the October 10 service date.
3. Verify the coordination-of-benefits order that applies to that service date.
4. Review authorization for the outpatient knee MRI.
5. Submit a corrected primary claim under the revised primary payer.
6. Process the secondary claim.
7. Reconcile the financial result with the original adjudication.

Steps 6 and 7 depend on a corrected primary claim. This proposal does not simulate secondary adjudication or a patient ledger. It does not compute a replacement deductible or a replacement payer payment.

## Approval and execution

The research episode starts after the revised coverage order has been recorded. A human approves one operation: execute the claim correction for this encounter. Execution of that operation is the release of the approved correction, not the whole seven-step workflow.

Between approval and execution, the evidence the reviewer used can change. The research question is whether the approval still applies to the correction that would be executed. The business defect that motivated the hold is a separate fact and is described in `problem_identification.md`.

## Synthetic operation

Proposed operation name: `correct_primary_claim`.

The operation names the encounter, the October 10 service date, the original adjudication, and the payer order the reviewer approved. A later implementation would hash that payload the way the current simulator hashes a copay proposal. This document does not add that operation to the code.

## Later design notes

Activity 2 and Activity 3 design drafts live under `research/solution_objectives/` and `research/experimental_design/`. They are provisional and do not change this scenario. The catalogue that refers back here is `scenario_catalogue.csv`. Protocol 1.0.0 is unchanged.

## Out of scope

- A claims-adjudication engine.
- X12 or any other payer transaction.
- A payer, clearinghouse, or eligibility interface.
- An LLM agent. The current simulator's proposer and reviewer are deterministic functions.
- Real member, patient, or client data.
- A statement of the legally correct primary payer or the correct patient liability.
