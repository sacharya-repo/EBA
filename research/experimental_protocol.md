# Experimental protocol

Protocol version 1.0.0. The executable form is `config/*.yaml` plus `src/eba_research`. If this note and the code disagree, repair the disagreement and record it in `research/decision_log.md`.

## Workload

Each stochastic transaction starts from a synthetic member, an active eligibility window, a benefit record, and a policy that allows `adjust_copay`. The proposal is a copay change inside the configured range. Approval is issued at simulated time 0 and expires after `approval_validity_ms`. Execution is scheduled after `transaction_delay_ms`, which is shorter than the validity window unless the expiry injection fires.

Random draws for every transaction, in order, are: proposed copay, evidence-change uniform, relevant-class uniform, mutation-type uniform, payload uniform, expiry uniform, concurrent-update uniform. The generator is NumPy `PCG64` seeded by `SeedSequence([protocol_seed_salt, seed, volatility_bp])`.

The same workload is replayed for every enabled mechanism. Execution does not mutate the workload object. Each mechanism opens its own SQLite database.

## Evidence volatility

Evidence volatility is the probability that the evidence-change draw schedules a mutation. Conditional on that event, `relevant_change_fraction` is the probability the mutation is drawn from `relevant_mutation_weights`. Otherwise it is drawn from `irrelevant_mutation_weights`.

Relevant mutations:

- `eligibility_inactive` makes coverage inactive.
- `policy_invalidate` sets the copay maximum below the proposed value.
- `policy_widen` raises the copay maximum. The proposal stays inside the range.
- `eligibility_extend_termination` extends the termination day. The execution day stays covered.

Irrelevant mutations:

- `member_admin` changes the mailing note and increments the member version.
- `benefit_coinsurance` changes coinsurance and increments the benefit version. Coinsurance is not a copay dependency.

Main profiles set payload, expiry, and concurrent probabilities to 0.

## Dependency fields for adjust_copay

Eligibility identity, member link, coverage status, effective day, and termination day. Benefit identity, member link, and copay. Policy identity, allowed correction types, and copay bounds.

Member administrative attributes and coinsurance are tracked as record versions for M2 and omitted from M3 field hashes.

## Mechanisms

Check order when several checks are enabled: artifact integrity, reviewer, approved flag, expiry, target, operation hash, policy version, whole-record versions, dependency fields. The first failure is the primary reason code.

M3's precheck uses the validation snapshot. If it allows execution, the commit opens SQLite, optionally lets a second connection apply `concurrent_mutation`, then re-reads dependency fields inside `BEGIN IMMEDIATE`. A relevant mismatch rolls back with `concurrent_conflict`. M0, M1, and M2 use the same idempotent transaction path without that recheck.

## Scenarios

S1 no change. S2 eligibility inactive. S3 policy excludes the copay. S4 administrative note. S4b coinsurance change. S5 expired approval. S6 payload changed but still in range. S7 eligibility changes after validation and before commit. S8 eligibility and policy both invalidate. S9 policy range widens and the correction stays business-valid. S9b termination day extends and the correction stays business-valid. S10 unauthorized reviewer. S11 corrupted signature.

Expected simulator outcomes are in `tests/scenarios/expected_outcomes.yaml`.

## Ground truth

Business validity uses `business_rules.py` on the execution-time state, including a concurrent mutation when one is scheduled.

Authorization validity requires an authorized reviewer, a valid HMAC, the approved flag, the same operation hash, and the same target. When `ground_truth_expiry_in_authorization` is true, execution time must be less than or equal to `expires_at_ms`. Evidence hashes are not authorization checks.

Overall validity requires both. See `research/assumptions.md`.

## Metrics and uncertainty

Definitions and denominators are in `src/eba_research/metrics.py`. Undefined rates stay undefined. Seed-level means are paired across mechanisms. Intervals are descriptive Student t intervals and are not significance claims. Wall-clock samples are separate from decision checksums.

## Reproduction

`eba reproduce --run-id` loads `effective_config.yaml` from the run, writes a new run, and compares decision-field and workload checksums. Performance files are not required to match.
