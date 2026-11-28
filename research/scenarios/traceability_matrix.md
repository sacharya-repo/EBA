# Traceability matrix

Status: proposal for review. The cells are design links, not results. Proposed scenario labels collide with protocol 1.0.0 and are not the implemented scenarios. Metric names are the ones in `src/eba_research/metrics.py`. A rate whose denominator would be zero for that scenario is undefined, not zero.

Business validity and authorization validity in this table are the proposed labels in `proposed_scenarios_s1_s12.md`.

| Proposed scenario | S0 evidence change | Mechanisms contrasted, if current check flags are kept | Question | Metrics that this scenario can populate |
| --- | --- | --- | --- | --- |
| S1 No change | Covering coverage order, eligibility, and authorization unchanged | M0, M1, M2, M3 can execute | Proposed RQ1, as the unchanged baseline | `valid_transaction_completion_rate`, `false_rejection_rate`. Reapproval denominators for irrelevant or relevant change are undefined. |
| S2 Administrative note | Hold note or address changes. Covering facts do not. | M2 reapproves on a tracked version. M3 does not. | Proposed RQ2 | `unnecessary_reapproval_rate`, `false_rejection_rate`, `valid_transaction_completion_rate` |
| S3 Covering order replaced | Approved primary no longer covers October 10 | M0 and M1 can execute an invalid correction. M2 and M3 reapprove. | Proposed RQ1 | `invalid_execution_rate`, `business_invalid_commit_rate` |
| S4 Covering interval edited, order unchanged | Dependency changes. October 10 remains covered. Correction still permitted. | M2 and M3 reapprove. M0 and M1 can execute. | Proposed RQ2, conservative case | `conservative_reapproval_rate`, `false_rejection_rate` |
| S5 Approval expires | No evidence change. Approval clock expires. | M1, M2, and M3 reapprove. M0 does not check expiry. | Proposed RQ3 | `reapproval_rate`, `false_rejection_rate`, `authorization_invalid_commit_rate` |
| S6 Payload edited | Executed payload differs and remains permitted by the synthetic rule | M2 and M3 check the operation hash. M0 and M1 do not. | Proposed RQ3 | `authorization_invalid_commit_rate`, `false_rejection_rate` |
| S7 Concurrent retraction | Covering order retracted after validation and before commit | M3 rechecks inside the commit. M2 checks versions before the transaction. | Proposed RQ1 | `invalid_execution_rate`, `business_invalid_commit_rate` |
| S8 Eligibility inactivated | Covering eligibility for October 10 becomes inactive | M0 and M1 can execute. M2 and M3 reapprove. | Proposed RQ1 | `invalid_execution_rate`, `business_invalid_commit_rate` |
| S9 Same fact recorded again | New system recording, same payers, same business-effective interval | M2 reapproves. M3 does not, if dependency hashes match. | Proposed RQ2 | `unnecessary_reapproval_rate`, `false_rejection_rate` |
| S10 Authorization revoked | Covering authorization for the MRI no longer approved | M0 and M1 can execute. M2 and M3 reapprove. | Proposed RQ1 | `invalid_execution_rate`, `business_invalid_commit_rate` |
| S11 Non-covering recording | New coverage-order row does not contain October 10. Covering fact unchanged. | M2 may reapprove on a tracked version. M3 does not. | Proposed RQ2 | `unnecessary_reapproval_rate`, `false_rejection_rate` |
| S12 Bad reviewer or bad signature | Artifact or reviewer fails. Two variants. | M3 checks both. M0, M1, and M2 do not. | Proposed RQ3 | `authorization_invalid_commit_rate`. Routine reapproval metrics are the wrong reading under assumption A10. |

`unsafe_acceptance_rate` uses the same numerator as `invalid_execution_rate` and a denominator of committed attempts. It is reportable wherever a mechanism commits. `mean_validation_operation_count` applies to every attempt and is the deterministic overhead measure for proposed RQ3. Wall-clock latency stays host-specific and outside decision checksums.

The master scenario S0 is the source of the evidence changes. It is not itself an experimental cell. The implemented copay scenarios are not rows in this matrix.
