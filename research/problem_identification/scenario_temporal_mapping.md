# Scenario temporal mapping

DSRM Activity 1 working note for S0. The scenario text is `research/scenarios/master_scenario.md`. BlueCross PPO and Aetna HDHP are illustrative labels. The year of the October dates is unspecified. This mapping is not a finding and not a change to protocol 1.0.0.

Five clocks are kept distinct. Definitions are the working vocabulary in `temporal_concepts.md`.

| Scenario event | Date of service | Valid time | Transaction time | Approval time | Execution time |
| --- | --- | --- | --- | --- | --- |
| Outpatient knee MRI | October 10 | The encounter applies on October 10 | Not specified. Recording the encounter is not the research variable. | Not this event | Not this event |
| Initial bill records BlueCross PPO as primary, a $1,200 deductible, and $0 payer payment | The bill refers to October 10. The service date does not change. | The recorded primary is applied to that service date | After October 10 and before the later designation is recorded | Not yet | Not yet |
| Later recording: Aetna HDHP primary and BlueCross PPO secondary from October 1 | Still October 10 for this encounter | From October 1, and the interval contains October 10 | Later than the initial bill | Not yet | Not yet |
| Human approves `correct_primary_claim` | Unchanged | The approval reads the covering fact at the approval's transaction time: Aetna HDHP primary, interval containing October 10 | The revised row is already stored | This instant, on the approval clock | Not yet |
| Correction executes | Unchanged. Execution does not move the service date. | The covering row is the one whose valid-time interval contains October 10 at the execution transaction time | As-of this system time, ignoring rows not yet recorded and rows already superseded | Must still be inside the approval validity window when that check is in force | This instant |

## Contrasts the mapping is meant to keep available

These are distinctions to preserve in later design. They are not measured outcomes.

- A new transaction-time row can change the valid-time fact that covers October 10.
- A new transaction-time row can restate that same valid-time fact.
- A new transaction-time row can have a valid-time interval that does not contain October 10. The covering fact for this MRI is then unchanged.
- Approval expiry is a comparison of execution time with the approval window. It is not a change of valid time or of the service date.
- The implemented model stores `effective_day`, `termination_day`, one `version`, and one `execution_day`. It does not store transaction time separately. That limitation is described in `research/scenarios/bitemporal_evidence.md` and is not altered here.
