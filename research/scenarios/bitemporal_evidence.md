# Bitemporal evidence

Status: proposal for review. Not implemented. This note uses standard names for two time axes. It does not claim that using them, or that binding an approval to them, is a new contribution. No row in `research/literature_review_matrix.csv` has been verified.

## Two times

Business-effective time is when a fact applies to the patient's coverage. System-recorded time is when the provider system wrote that fact down.

A fact can be recorded after the service and still be effective before the service. That is the retroactive designation in S0. The two times are different axes. Recording a fact does not move the service date, and an effective date does not say when the system learned it.

## S0 on those axes

| Fact | Business-effective time | System-recorded time |
| --- | --- | --- |
| MRI encounter | October 10 | Recorded with the encounter. The recording time is not the research variable. |
| Initial primary payer is BlueCross PPO. Deductible $1,200. Payer payment $0. | Applied to the October 10 service by the initial bill | The billing time, which is after October 10 and before the later designation is recorded |
| Aetna HDHP is primary and BlueCross PPO is secondary | From October 1, which covers October 10 | A later recording than the initial bill |

At the billing system's recorded time, the fact that covers October 10 is BlueCross PPO as primary. After the later recording, the fact that covers October 10 is Aetna HDHP as primary and BlueCross PPO as secondary. Both recordings can remain stored. Which one applies depends on the system time at which the record is read and on whether its business-effective interval contains the service date.

The human approval is after the later recording. Execution reads the facts stored and not superseded at execution time, and it keeps the fact whose business-effective interval contains October 10.

## What a change means

- A new recording can replace the covering fact for October 10. That changes evidence the correction depends on.
- A new recording can restate the same covering fact, with the same payer order and the same business-effective interval. The record version changes. The dependency values do not.
- A new recording can apply to an interval that does not contain October 10. The system has a new row. The covering fact for this MRI does not change.
- Approval expiry uses the approval clock already in the simulator. It is not business-effective time and it is not system-recorded time of an evidence row. Protocol assumption A6 already separates the business-date clock from the approval-expiry clock. This proposal adds a recorded-time axis. It does not collapse that axis into `execution_day`.

## What the implemented model already has

Eligibility and policy store `effective_day` and `termination_day`. Records store one integer `version`. Execution uses one `execution_day`. A mutation replaces the current snapshot. There is no `recorded_at` and no `superseded_at`, and there is no as-of query that chooses the row covering a service date.

That model can represent "the current eligibility window changed." It cannot represent "a later recording revised the fact that was effective on the service date" as a different event from "a recording was added for some other interval."

## Proposed representation, if approved

Each revisable evidence row would carry:

- `valid_from` and `valid_to` on the business-effective axis
- `recorded_at` and, when closed, `superseded_at` on the system-recorded axis
- a version identifier

The manifest captured at approval would store the dependency values of the rows that, at the approval's system time, cover the service date. Execution would select rows by the same rule at the execution system time. Comparison of those values is the dependency check. Equality of the hashes would still not define authorization validity. That separation is decision D001, and this proposal does not change it.
