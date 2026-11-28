# Operation-specific evidence dependencies

Status: proposal for review. Not implemented. The implemented dependency list remains the `adjust_copay` list in protocol 1.0.0.

The experimental operation is `correct_primary_claim` for one synthetic encounter. The revenue-cycle steps explain which evidence a reviewer would look at. They are not seven experimental mechanisms, and they are not an adjudication engine.

## Evidence the correction operation binds

A dependency is a field whose change can make the approved correction a different action, or can remove the support the reviewer relied on. Proposed dependency fields:

| Field | Why it is a dependency of `correct_primary_claim` |
| --- | --- |
| Encounter identity | The approval is for this MRI encounter, not another encounter. |
| Service date | The correction is for October 10. |
| Member identity | The encounter, eligibility, and claim refer to the same synthetic member. |
| Procedure label | The illustrative procedure is an outpatient knee MRI. A different procedure is a different operation. |
| Original adjudication reference | The correction refers to the bill that recorded BlueCross PPO as primary, a $1,200 deductible, and $0 payer payment. |
| Approved primary payer label | The approved payload names Aetna HDHP as primary. |
| Approved secondary payer label | The approved payload names BlueCross PPO as secondary. |
| Covering coordination-of-benefits order | The payer order whose business-effective interval contains October 10. |
| Covering coordination-of-benefits interval | The business-effective start and end of that order. October 1 is the start in the master scenario. |
| Covering eligibility status and interval | Eligibility that contains the service date and is active. |
| Covering authorization status and interval | Authorization that contains the service date and the MRI and is still approved. |

Payer labels are synthetic strings. They are not payer identifiers from a real plan.

## Evidence the operation does not bind

These may still increment a record version. Under the current mechanism definitions, version-bound approval (M2) treats a tracked version change as a mismatch. Dependency-aware approval (M3) uses the field list above and would ignore a version change that leaves those field hashes unchanged.

- Patient billing-hold note, mailing address, and other administrative attributes.
- Copay and coinsurance fields from the implemented benefit-record model. S0 does not propose an `adjust_copay` operation.
- A coordination-of-benefits recording whose business-effective interval does not contain October 10.
- A different encounter.
- The secondary-claim and ledger steps. They are downstream of the approved correction and are not simulated.

## Workflow steps and the evidence they consult

| Step | Evidence consulted | Bound by `correct_primary_claim` |
| --- | --- | --- |
| Patient billing hold | Hold state and the original $1,200 / $0 adjudication | The adjudication reference is bound. The hold note is not. |
| Historical eligibility verification | Eligibility whose business-effective interval contains October 10 | Yes |
| Coordination-of-benefits verification | Payer order whose business-effective interval contains October 10 | Yes |
| Authorization review | Authorization covering the MRI on October 10 | Yes |
| Corrected primary claim submission | Encounter, service date, approved payer order, original adjudication | Yes. This is the executed operation. |
| Secondary claim processing | Outcome of the primary correction | No. Not simulated. |
| Financial reconciliation | Original and post-correction amounts | No. The original amounts are scenario inputs. A corrected amount is not calculated. |

## Relation to the implemented manifest

`evidence_manifest.dependency_values` accepts `adjust_copay` and `adjust_coinsurance` only. It hashes eligibility identity and window, benefit identity, and the policy bounds for the field being corrected. It does not represent a claim, a payer order, an authorization, or two time axes. Adding `correct_primary_claim` requires the model changes in `proposed_changes.md`.
