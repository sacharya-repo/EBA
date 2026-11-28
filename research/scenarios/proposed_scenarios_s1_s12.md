# Proposed experimental scenarios S1–S12

Status: proposal for review. Not implemented. These identifiers collide with protocol 1.0.0. They must not be written into `tests/scenarios/expected_outcomes.yaml` or `research/experimental_protocol.md` unless a new protocol version is approved.

The frozen scenarios remain the implemented contract:

| Frozen id | Implemented situation |
| --- | --- |
| S1 | No change |
| S2 | Eligibility inactive |
| S3 | Policy excludes the copay |
| S4 | Administrative note |
| S4b | Coinsurance change |
| S5 | Expired approval |
| S6 | Payload changed but still in range |
| S7 | Eligibility changes after validation and before commit |
| S8 | Eligibility and policy both invalidate |
| S9 | Policy range widens; correction stays business-valid |
| S9b | Termination day extends; correction stays business-valid |
| S10 | Unauthorized reviewer |
| S11 | Corrupted signature |

The proposed identifiers below are a different series, derived from S0. Adopting them requires an explicit numbering decision because the labels overlap.

Each proposed scenario is one synthetic episode of `correct_primary_claim`. Approval has already been given on the revised order: Aetna HDHP primary, BlueCross PPO secondary, effective from October 1, for the October 10 MRI. The statements about business validity are proposed synthetic-rule outcomes, not adjudicated claims and not test results.

M0–M3 keep the check flags in `approval_mechanisms.py`. Expectations below are untested consequences of applying those flags to the proposed dependency list. They are not findings.

| Id | Evidence change after approval | Proposed business validity | Proposed authorization validity | Untested mechanism contrast |
| --- | --- | --- | --- | --- |
| S1 | None | Valid | Valid | All four can execute. |
| S2 | Billing-hold note or mailing address changes. Covering facts do not. | Valid | Valid | M2 reapproves if that record's version is tracked. M3 does not, because the field is not a dependency. |
| S3 | A new recording replaces the covering coverage order so the approved primary is no longer primary for October 10. | Invalid | Valid, if the artifact and operation are intact | M0 and M1 can still execute. M2 and M3 reapprove. |
| S4 | The covering order's business-effective interval changes and still contains October 10. The payer order is unchanged. | Valid | Valid | M2 and M3 both reapprove. This is a relevant change that leaves the correction permitted. |
| S5 | The approval expires before execution. Covering facts are unchanged. | Valid | Invalid | M1, M2, and M3 reapprove on expiry. M0 does not check expiry. |
| S6 | The correction payload is edited after approval and the synthetic rule still permits the edited payload. | Valid for the edited payload | Invalid, because the operation hash differs | M0 and M1 do not check the operation hash. M2 and M3 do. |
| S7 | After validation and before commit, a second connection records a covering-order retraction. | Invalid | Valid, if the artifact and operation are intact | M3's conditional recheck is the implemented difference from M2. The write would be a coverage-order retraction rather than `eligibility_inactive`. |
| S8 | The eligibility fact covering October 10 becomes inactive. | Invalid | Valid, if the artifact and operation are intact | M0 and M1 can still execute. M2 and M3 reapprove. |
| S9 | A new recording restates the same covering order: same payers, same business-effective interval. | Valid | Valid | M2 reapproves on the version. M3 does not, if the dependency hashes match. |
| S10 | The authorization that covers the October 10 MRI is revoked. | Invalid | Valid, if the artifact and operation are intact | M0 and M1 can still execute. M2 and M3 reapprove. |
| S11 | A new coverage-order recording does not contain October 10. The covering fact is unchanged. | Valid | Valid | M2 reapproves if the new row increments a tracked version. M3 does not, because the covering dependency values are unchanged. |
| S12 | The reviewer is unauthorized, or the artifact signature is corrupted. Two variants, matching frozen S10 and S11. | Valid unless another change is also applied | Invalid | M3 checks reviewer and integrity. M0, M1, and M2 do not. This is a security rejection, not a routine reapproval, under assumption A10. |

S3, S4, S9, and S11 are the bitemporal contrasts. S3 changes the covering fact. S4 changes a covering dependency and leaves the action permitted. S9 changes the recording and not the covering values. S11 records a fact on another business-effective interval.

S6, S7, and S12 are included so the proposal can be compared with the implemented payload, concurrency, and integrity contracts. They are not additional clinical events.
