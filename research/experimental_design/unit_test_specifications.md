# Unit-test specifications

Status: provisional, pending co-author reconciliation. These are specifications for tests to write after approval. They are not pytest modules, and they are not additions to `tests/scenarios/expected_outcomes.yaml`.

A test fails the design if the generator or the temporal query imports `approval_mechanisms` or `ground_truth`. Ground truth is checked in its own tests against a workload the generator already finished.

## Temporal queries

| ID | Setup | Assert |
| --- | --- | --- |
| T1 | Two coverage rows. The earlier row covers October 10 and is superseded at the later row's TT. The later row also covers October 10 with different payer labels. | `as_of` at the billing TT returns the earlier row. `as_of` at t_e returns the later row. DOS is unchanged. |
| T2 | A row whose VT interval starts after October 10, recorded before t_e. The covering row is untouched. | `as_of(t_e, DOS)` returns the untouched covering row. |
| T3 | A restatement with the same labels and the same VT interval. | Payload equality holds. Version equality does not. |
| T4 | Overlapping VT rows that both contain DOS and are both current. | The test records that no tie break is specified. It does not pick a winner. |

## Retroactive revisions

| ID | Setup | Assert |
| --- | --- | --- |
| R1 | Initial row: BlueCross PPO primary, recorded after October 10. Later row: Aetna HDHP primary from October 1, BlueCross PPO secondary. | Both rows remain stored. `as_of` after the later TT returns the Aetna row for DOS. |
| R2 | The later row's VT start is October 15. | `as_of` for October 10 still returns the initial row. |
| R3 | Deductible cents on the initial adjudication stay 120000. | The revision query does not write a new deductible. |

## Approval scope

| ID | Setup | Assert |
| --- | --- | --- |
| A1 | Payload hash unchanged, reviewer authorized, t_e inside the window. | Authorization applicability is true. |
| A2 | One field of the payload changes and the synthetic rule still permits it. | Authorization applicability is false. Business validity is true. |
| A3 | t_e is after t_expiry. Facts unchanged. | Authorization applicability is false. Business validity is true. |
| A4 | Reviewer id is outside the authorized set. | Authorization applicability is false. |
| A5 | Signature does not check. Reviewer and hash are intact. | Execution integrity is false. Authorization applicability stays true only if the co-authors adopt that split. Until then this assertion is blocked. |

## Concurrency

| ID | Setup | Assert |
| --- | --- | --- |
| C1 | Second connection supersedes the covering order after the precheck read and before commit. | The workload records the retraction. Business validity at commit is false. |
| C2 | The same episode is passed to two mechanism runners. | The runners do not share a database, and the episode object is unchanged after both return. |
| C3 | Idempotency key repeated. | The second commit does not apply. Integrity of the second attempt is false. |

## Generator independence

| ID | Setup | Assert |
| --- | --- | --- |
| G1 | Import graph of the generator module. | `approval_mechanisms` and `ground_truth` are absent. |
| G2 | Two calls with the same seed and the same unset-profile stand-in once a salt exists. | The bitemporal logs match. |
| G3 | The same log is evaluated by a stub that only reads versions and by a stub that only reads payloads. | The log itself does not contain either stub's decision. |
