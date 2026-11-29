# Domain model for S0

Status: provisional, pending co-author reconciliation. Synthetic records only. No real member, patient, or claim data. BlueCross PPO and Aetna HDHP are illustrative labels, not those organizations' products or systems.

This model is not implemented. The implemented records remain `Member`, `Eligibility`, `BenefitRecord`, `BenefitPolicy`, and `ProposedCorrection` in protocol 1.0.0. Those records are not removed by this note.

## Entities

| Entity | Fields that matter for the draft | Not included |
| --- | --- | --- |
| Member | Synthetic id | Address, clinical history, real identifiers |
| Encounter | Id, member id, DOS = October 10, procedure label "outpatient knee MRI" | A real procedure code system |
| Adjudication snapshot | Encounter id, recorded primary label, deductible cents = 120000, payer payment cents = 0, TT recorded | A calculated allowed amount |
| Coverage-order row | Primary label, secondary label, VT interval, TT recorded, TT superseded, version | A coordination-of-benefits statute |
| Eligibility row | Status, VT interval, TT recorded, TT superseded, version | A payer eligibility transaction |
| Authorization row | Status, procedure label, VT interval, TT axes, version | A utilization-management workflow |
| Claim-correction proposal | Encounter id, DOS, adjudication reference, approved primary label, approved secondary label, payload hash | An X12 replacement claim |
| Human approval | Reviewer id, approved flag, payload hash, target encounter, t_a, t_expiry, signature, evidence captured at t_a | A legal sufficiency determination |

Money stays in integer cents, consistent with D003. The 120000 cents and 0 cents are the scenario inputs. The model does not derive them.

## Operation

`correct_primary_claim` refers to one encounter and one adjudication snapshot. Secondary claim processing and financial reconciliation are downstream workflow steps. They are not entities the generator posts.

## What the copay model does not represent

The implemented benefit record has copay and coinsurance. S0 does not propose `adjust_copay`. A future implementation would add the entities above beside the copay entities until a migration is approved. `ExperimentConfig` currently rejects a domain that does not allow `adjust_copay`. That validator is unchanged.
