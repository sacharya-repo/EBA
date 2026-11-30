# Mechanism migration plan v0.3

Status: accepted 30 November 2026 for design documents only. Stable names are in `mechanism_mapping_register.csv` version `2026-11-30.1`. This plan does not rename code, configuration, or files under `results/raw/`. Protocol 1.0.0 stays the implemented contract and is not replaced.

## Do not renumber historical results

Implemented identifiers, from `approval_mechanisms.py`:

| Code ID | Checks the code enables | Result files |
| --- | --- | --- |
| M0 | Approved flag only | Keep the label M0 |
| M1 | Expiry | Keep the label M1 |
| M2 | Expiry, operation hash, target, policy version, whole-record versions | Keep the label M2 |
| M3 | Expiry, operation hash, target, dependency-field hashes, reviewer, signature, conditional recheck at commit | Keep the label M3 |

A past run that says `mechanism=M3` means that code. It does not mean the proposed semantic-validation arm below.

## Proposed comparison vocabulary

Use these IDs only in new design documents until a protocol version is approved.

| Proposed ID | Role | Relation to code |
| --- | --- | --- |
| M0 Boolean approval | Stored approved flag | Same arm as code M0 |
| M1 Time-bound approval | Flag plus approval window | Same arm as code M1 |
| M2 Evidence-version-bound approval | Window, operation hash, target, and captured evidence versions | Same arm as code M2 |
| M3 Semantic transaction validation | Ask whether the correction is still legal under the synthetic rule on the as-of state. Do not also require the human-approval bounds | Not implemented. Do not reuse code M3 for this arm |
| M4 Semantic validation with conventional transaction-specific authorization | M3's semantic check, plus the approved operation hash, target, and approval window | Not implemented. Decision D009 used the label M4 for a semantic baseline. This v0.3 M4 adds the transaction-specific bound explicitly |
| M5 Evidence-bound human authorization | The candidate under test: the human approval remains applicable only while the declared evidence dependencies for `correct_primary_claim` still match the covering facts for the date of service | Not a rename of code M3. Code M3 is the nearest implementation. It checks dependency hashes and does not evaluate the business rule. Papers and new runs must say "code M3" or "proposed M5" and must not swap the strings |

## Why M3 and M5 are different

Code M3, and proposed M5 if it follows that code, compare stored dependency values. They do not decide business validity. Proposed M3 and M4 do decide business validity, because they evaluate the synthetic rule. If those arms are later implemented that way, their business-invalid commit rate matches the rule by construction. That match is not a finding. Ground truth must still be computed independently, and it must not import the M5 predicate. That constraint is already in `AGENTS.md`.

## D009

The 29 November draft called the predicate-bound arm M3 and the semantic baseline M4. Those sentences remain in `proposed_baselines.md` as history. For new writing, use this v0.3 table. Do not edit old result directories to match it.
