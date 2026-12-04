# S0 pre-approval clarifications v0.9

Date: 3 December 2026. Proposal for joint author approval. This file does not replace `v0.8_preapproval_clarifications.md`, `paired_visibility_fixtures.csv`, or the protocol amendment. Nothing here is approved.

## C08-A — Explicit reviewer intent

Record `eq coverage_order.primary_label "BlueCross PPO"` as an explicit synthetic reviewer authorization condition on the central pair. The condition is part of the recorded intent. It is not inferred from the payload. The payload can still name BlueCross PPO when the condition is absent. An empty condition set does not fail `H`.

## C08-B — Secondary payer token

`none-recorded` is an explicit synthetic domain value. It means the fixture has no recorded secondary payer on that order or payload. It is not missing evidence, not an ambiguous tie, and not a claim that secondary coverage does not exist in the world. On the central pair the original order and the payload both use this value. The revised order’s secondary label remains the already recorded illustrative value BlueCross PPO.

## C08-C — Stable eligibility and procedure authorization

`elig-1` and `auth-1` stay unchanged across both central episodes. `elig-1` is active and its half-open interval contains 10 October 2026. `auth-1` is approved for the outpatient knee MRI, is bound to `encounter-s0` and that service date, and is not payer-scoped inside S0. A change of visible primary payer does not replace or revoke `auth-1`.

This is a simplifying synthetic assumption. It is not a real-world payer rule. It requires joint approval.

## C08-D — Authenticator

Replace the fixture word `checks` with this specification: the synthetic approval artifact verifies successfully, and the verification covers the approved operation `correct_primary_claim`, the target `encounter-s0`, the payload hash of the submitted BlueCross PPO / `none-recorded` payload, the service-date binding 10 October 2026, the reviewer `synthetic-reviewer-001`, the decision `approved`, and the expiry `2026-10-12T00:00:00Z`. No artifact is implemented by this sentence.

An authenticator that fails verification is an authorization failure. It is not an execution-integrity failure. That placement is the rule already in `ground_truth_rules_v0.3.md` and retained under D011. D001 is unchanged.
