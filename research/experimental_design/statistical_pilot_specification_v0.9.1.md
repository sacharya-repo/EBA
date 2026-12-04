# Statistical pilot specification v0.9.1

Date: 4 December 2026. Supplemental specification for the initial statistical pilot. Primary-author approval is recorded as PC-01 through PC-05 and as the retained parameters from D018. Co-author disposition: pending. Joint disposition: pending. Not a run. Not a generator. Not a freeze of the formal workload. Protocol 1.0.0 is unchanged.

This file supersedes, for the initial pilot only, the stochastic source-recording draw and the visibility windows in `statistical_pilot_specification_v0.9.md`. That v0.9 file is unchanged.

## Retained parameters

Volatility `p` is the Bernoulli probability that an episode contains one qualifying retroactive coverage-order revision. The sampling unit is the episode. Levels: 0.00, 0.10, and 0.30, as the rationals 0/1, 1/10, and 3/10. `q_early` = 1/2. Seeds: 42, 1729, and 20261204. Episodes per level per seed: 100. Seeds: 3. Generated episodes: 900. Seven primary mechanisms: 6,300 evaluations. Matched ablation: 900 evaluations. Total evaluations: 7,200.

The seven primary mechanisms are `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, `conditional_authorization`, and `evidence_bound_auth`. The ablation is `evidence_bound_no_manifest`. It is not an eighth primary mechanism. The same 900 episode identifiers are replayed. These counts are a planned workload, not a result.

The formal grid of 1,000 episodes and ten seeds stays unfrozen. `workload_parameters.yaml` is not updated by this file and does not authorize a run.

## PC-01 through PC-05

PC-01. When the revision indicator is 1, the source-recording timestamp of `cov-2` is 2026-10-11T10:05:00Z. It is not drawn.

PC-02. When the early-visibility indicator is 1, the workflow visibility timestamp of `cov-2` is 2026-10-11T10:07:00Z.

PC-03. When the early-visibility indicator is 0, the workflow visibility timestamp of `cov-2` is 2026-10-11T10:11:00Z.

PC-04. The single qualifying revision is central `cov-2`: primary Aetna HDHP, secondary BlueCross PPO, half-open valid time from 2026-10-01 with an open end, superseding `cov-1`. No other payer-order content and no revision-severity distribution are used in this pilot.

PC-05. Irrelevant changes, equivalent restatements, missing evidence, ambiguity, expiry, invalid authenticators, and duplicate execution attempts are not part of the 900-episode workload. They remain deterministic verification fixtures.

## Clocks held fixed

Service date 2026-10-10. Workflow day 2026-10-11. Approval 2026-10-11T10:02:00Z. Permission 2026-10-11T10:06:00Z. Commit boundary 2026-10-11T10:09:00Z. Observation horizon 2026-10-11T10:15:00Z.

Source recording at 10:05 is after approval and before permission. Both visibility timestamps are after source recording. Early visibility at 10:07 is after permission and at or before the commit boundary. Late visibility at 10:11 is after the commit boundary and at or before the horizon. Under the workflow-visibility rule, `cov-2` is source-recorded and not yet visible at permission in both the early and the late assignment.

## Generation order

Each pair of one seed and one volatility level has its own generator. Cell order does not change the draws. Inside a cell, episode indexes 0 through 99 are drawn in that order.

The seed string is the UTF-8 text `eba-icepci2027-v1|s0-initial-pilot-v0.9.1|{seed}|{volatility_bp}`. `volatility_bp` is the decimal integer 0, 1000, or 3000, with no leading zeros. SHA-256 of that string supplies the entropy. The first 16 bytes are four big-endian uint32 values and become the entropy of a `SeedSequence` for a PCG64 `numpy.random.Generator`, at the numpy version already named in `workload_parameters.yaml`. This is not `SeedSequence([20261127, seed, volatility_bp])` and it does not use the copay mutation weights.

A Bernoulli trial consumes one float64 from `Generator.random()`, which lies in the half-open interval from 0 to 1. The event occurs when that value is strictly less than the float64 nearest to the rational probability. For these levels that float64 is the value of 0.0, 0.1, or 0.3. A level of 0.00 therefore never records a revision. The first draw of an episode is the revision indicator. A second draw, the early-visibility indicator, is consumed only when the revision indicator is 1. An implementation that always draws the second value does not match this specification. No other random value is consumed.

Episode identifier: `s0-v091-{seed}-{volatility_bp}-{index}`, with `volatility_bp` written as four digits (`0000`, `1000`, `3000`) and `index` written as three digits from `000` through `099`. Example: `s0-v091-42-1000-000`.

For each episode:

1. Draw the revision indicator with Bernoulli(`p`).
2. If it is 0, the episode keeps `cov-1` at every observation time. There is no `cov-2` and no visibility draw.
3. If it is 1, source-record `cov-2` at 10:05.
4. Draw early visibility with Bernoulli(1/2).
5. Assign visibility 10:07 when that draw is 1, and 10:11 when it is 0.
6. Keep the clocks above.
7. Replay that episode, its inputs, and its schedule through every primary mechanism and the matched ablation. The mechanisms do not reseed and do not draw.

## What this pilot can support

The controlled pilot is a feasibility and behavior check under one revision pattern: `cov-1` replaced, when the Bernoulli draw says so, by one predetermined `cov-2` at one of two visibility times. It does not establish generalization to arbitrary temporal event distributions. The legacy copay generator is not used. No generator is implemented by this file.
