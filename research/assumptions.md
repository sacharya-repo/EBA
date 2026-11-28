# Assumptions

Each assumption is a study choice. Change the configuration or the code, then record the change in `research/decision_log.md`, if you reject one.

## Domain

- A1. Entities are synthetic. Rules are not an insurer's policy and not legal advice.
- A2. Money is integer cents. Coinsurance is integer basis points. Hashes do not use binary floats.
- A3. Business validity reads eligibility, the benefit field being corrected, and the current policy. `Member.coverage_status` and administrative attributes are ignored by the rule engine.
- A4. The primary workload proposes `adjust_copay` only. `adjust_coinsurance` exists in the rule and manifest code for extension.
- A5. Proposals are constructed to be business-valid at approval time. Later invalidity comes from injected change.
- A6. The business-date clock and the approval-expiry clock are separate. Delay in milliseconds does not move `execution_day`.

## Approval and ground truth

- A7. Every mechanism receives the same artifact. M0 reads the approved flag. It does not fail integrity or expiry checks it is defined not to perform.
- A8. Authorization validity is reviewer, intact HMAC, approved flag, operation hash, and target. Evidence-hash match is excluded so M3 is not correct by construction.
- A9. Expiry is part of authorization validity when `ground_truth_expiry_in_authorization` is true. That is the default because the artifact stores `expires_at_ms`.
- A10. An unauthorized reviewer or a broken signature is a security rejection, not a routine reapproval flag.
- A11. The HMAC key is an experiment parameter. It is not a production key.

## Evidence and concurrency

- A12. Volatility is the probability of an evidence mutation, not a count of fields.
- A13. M2 rejects any tracked record-version change, including irrelevant ones.
- A14. M3 rejects dependency-field changes and ignores version bumps whose dependency hashes still match.
- A15. Scenario S7 applies the concurrent eligibility change on a second SQLite connection after validation and before `BEGIN IMMEDIATE` on the committing connection.
- A16. Main volatility profiles set payload, expiry, and concurrent probabilities to zero.

## Statistics

- A17. The pairing unit is the seed. Transactions within a seed are not treated as independent samples.
- A18. Intervals are descriptive. The report does not state that a hypothesis is significant.
- A19. Wall-clock latency is host-specific and is excluded from decision reproduction checksums.
