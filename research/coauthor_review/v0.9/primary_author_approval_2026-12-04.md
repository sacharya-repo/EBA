# Primary-author approval, 4 December 2026

Shantanu Acharya approved the fourteen decisions below on 2026-12-04. The approval source is the explicit primary-author decisions supplied through the approval worksheet. Additional conditions entered by the primary author: none.

This record is primary-author approval only. Co-author disposition: pending. Joint disposition: pending. Implementation authorization: not granted. Protocol freeze: not authorized. No cryptographic signature, handwritten signature, or approval time of day is recorded.

Diptiman Chakrabarti has not approved these decisions. The conference submission target remains 12 December 2026. P05 stays open. D001 and D011 stay as recorded. The canonical fixture file, the proposal texts, and protocol 1.0.0 were not rewritten as a frozen specification.

The decision-register workbook is `research/coauthor_review/v0.9/S0_Joint_Author_Approval_v0.9.xlsx`. Blank co-author and joint cells in that workbook are unanswered.

## Decisions

| Decision ID | Subject | Primary-author disposition | Source |
| --- | --- | --- | --- |
| J08-01 | Workflow-visible supersession | Approved | `research/research_definition/decision_register_amendment_v0.8.md`, 3 December 2026, amendment v0.8. Decision request: `research/coauthor_review/v0.8/joint_author_approval_package.md`, 3 December 2026. |
| J08-02 | Permission boundary | Approved | Same register and decision request. |
| J08-03 | Observation horizon | Approved | Same register and decision request. |
| J08-04 | Temporal separation | Approved | Same register and decision request. |
| J08-05 | Statistical pilot | Approved | Same register and decision request, together with `research/experimental_design/statistical_pilot_specification_v0.9.md`, 3 December 2026. The approved pilot parameters are Pilot-P, Pilot-Q, and Pilot-S. |
| J08-06 | Gal and Atluri citation restriction | Approved | Same register and decision request. |
| J08-07 | Guarded Commits comparison restriction | Approved | Same register and decision request. |
| C08-A | Explicit reviewer condition | Approved | `research/experimental_design/s0_preapproval_clarifications_v0.9.md`, 3 December 2026. |
| C08-B | Secondary payer representation | Approved | Same clarification file. |
| C08-C | Synthetic procedure authorization | Approved | Same clarification file. |
| C08-D | Authenticator semantics | Approved | Same clarification file. The integrity placement remains the rule in `ground_truth_rules_v0.3.md` retained under D011. |
| Pilot-P | Volatility definition | Approved | `research/experimental_design/statistical_pilot_specification_v0.9.md`, 3 December 2026. |
| Pilot-Q | Conditional early visibility probability | Approved | Same pilot specification. |
| Pilot-S | Random seed identifiers | Approved | Same pilot specification. |

### J08-01 — Exact proposal

Question: Does a source successor hide its predecessor in the workflow view only after the successor is visible?

Recommended choice: Yes. The commit boundary for episode B still shows BlueCross PPO.

Decision-request wording: visibility hides the predecessor only when the successor is visible.

### J08-02 — Exact proposal

Question: Is permission 10:06 on 11 October 2026, after approval at 10:02 and before either visibility time?

Recommended choice: Yes. Approval time and permission time stay distinct, and both episodes share the permission label.

Decision-request wording: permission at 10:06.

### J08-03 — Exact proposal

Question: Is the retrospective horizon 10:15, after episode B becomes visible at 10:11?

Recommended choice: Yes.

Decision-request wording: horizon at 10:15.

### J08-04 — Exact proposal

Question: Do the clock times fall on 11 October 2026, with the service date remaining 10 October 2026?

Recommended choice: Yes, so the revision is retroactive to the service date.

Decision-request wording: service date 10 October 2026 and workflow events on 11 October 2026.

### J08-05 — Exact proposal

Question: Does the D013 statistical pilot remain beside the central pair?

Recommended choice: Yes. The pair is the functional test. The pilot stays 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30. The formal workload stays unfrozen.

Decision-request wording: J08-05 together with the volatility definition in `statistical_pilot_specification_v0.9.md`, including `q_early` at 0.50 and seeds 42, 1729, and 20261204.

### J08-06 — Exact proposal

Question: May the manuscript cite Gal and Atluri, CCS 2000, before the proceedings text is read?

Recommended choice: No. Record it as abstract-level prior art until then.

Decision-request wording: no manuscript citation of Gal and Atluri, CCS 2000, until the proceedings text is read.

This restriction remains in force. Primary-author approval records the restriction. It does not remove it.

### J08-07 — Exact proposal

Question: Is a faithful Guarded Commits comparator added to the seven arms now?

Recommended choice: No. Disclose the missing clauses. Defer path consistency. Block only a parity or superiority claim.

Decision-request wording: no faithful Guarded Commits arm, and no parity or superiority claim.

This restriction remains in force. Primary-author approval records the restriction. It does not remove it.

### C08-A — Exact proposal

Record `eq coverage_order.primary_label "BlueCross PPO"` as an explicit synthetic reviewer authorization condition on the central pair. The condition is part of the recorded intent. It is not inferred from the payload. The payload can still name BlueCross PPO when the condition is absent. An empty condition set does not fail `H`.

The approved reading of the central condition is the explicit record `eq coverage_order.primary_label "BlueCross PPO"`. The condition is not inferred from the operation payload.

### C08-B — Exact proposal

`none-recorded` is an explicit synthetic domain value. It means the fixture has no recorded secondary payer on that order or payload. It is not missing evidence, not an ambiguous tie, and not a claim that secondary coverage does not exist in the world. On the central pair the original order and the payload both use this value. The revised order’s secondary label remains the already recorded illustrative value BlueCross PPO.

### C08-C — Exact proposal

`elig-1` and `auth-1` stay unchanged across both central episodes. `elig-1` is active and its half-open interval contains 10 October 2026. `auth-1` is approved for the outpatient knee MRI, is bound to `encounter-s0` and that service date, and is not payer-scoped inside S0. A change of visible primary payer does not replace or revoke `auth-1`.

This is a simplifying synthetic assumption. It is not a real-world payer rule. It requires joint approval.

The eligibility and procedure authorization dependency rows remain fixed across the central pair. The synthetic procedure authorization is encounter-, procedure- and service-date-specific but not payer-scoped within S0. This is a simplifying experimental assumption, not a statement about real-world payer authorization rules.

### C08-D — Exact proposal

Replace the fixture word `checks` with this specification: the synthetic approval artifact verifies successfully, and the verification covers the approved operation `correct_primary_claim`, the target `encounter-s0`, the payload hash of the submitted BlueCross PPO / `none-recorded` payload, the service-date binding 10 October 2026, the reviewer `synthetic-reviewer-001`, the decision `approved`, and the expiry `2026-10-12T00:00:00Z`. No artifact is implemented by this sentence.

An authenticator that fails verification is an authorization failure. It is not an execution-integrity failure. That placement is the rule already in `ground_truth_rules_v0.3.md` and retained under D011. D001 is unchanged.

The synthetic approval artifact and its required bindings must successfully verify in the central pair. Failed authenticator verification remains an authorization failure under D011 and does not automatically imply execution integrity failure. Execution integrity is evaluated only when a durable commit exists.

`paired_visibility_fixtures.csv` was not edited. It still contains the word `checks`.

## Approved pilot parameters

Source: `research/experimental_design/statistical_pilot_specification_v0.9.md`, 3 December 2026. These counts are a planned workload, not a result.

- Volatility `p` is the Bernoulli probability that an episode contains one qualifying retroactive coverage-order revision.
- The qualifying revision is source-recorded after approval and at or before the commit boundary.
- The sampling unit is the episode.
- Volatility levels: 0.00, 0.10, and 0.30.
- Conditional early visibility probability: `q_early` = 0.50. `q_early` is not volatility.
- Seeds: 42, 1729, and 20261204.
- Episodes per level per seed: 100.
- Number of seeds: 3.
- Total generated episodes: 900.
- Seven primary mechanisms: 6,300 evaluations.
- Matched ablation: 900 evaluations.
- Total evaluations: 7,200.

The ablation remains separate from the seven primary arms. The same 900 episode identifiers are the ablation’s replay set. The formal workload and sample size remain unfrozen. The candidate formal grid of 1,000 episodes and ten seeds stays unfrozen.

The approved specification also says that a positive draw uses one successor row that names a different primary payer, has a half-open valid-time interval containing the service date, and supersedes the predecessor at the source. Source recording time and workflow visibility time stay separate. Visibility is not part of `p`. When the draw is 1, source recording time is drawn inside the open-closed interval after approval and through the commit boundary. On the central clock that interval is after 10:02 and through 10:09. A draw at 10:05 is cited only as a draw that matches the central fixture. Early visibility falls after source recording and at or before the commit boundary. Late visibility falls after the commit boundary and at or before the horizon. When the draw is 0, the episode keeps the original covering order. That case is not an irrelevant administrative change, not a restatement, and not a missing or ambiguous row.

The legacy copay generator is not reused and was not modified. The approved specification says the candidate definition must not be implemented by reusing the copay mutation weights or `SeedSequence([20261127, seed, volatility_bp])`. No S0 generator was written by this approval.

## Proposed operational clarifications

These five simplifications were checked against `statistical_pilot_specification_v0.9.md`. They are not stated there as fixed operational choices. They are not part of the 4 December 2026 primary-author approval. They require author confirmation before they can be treated as specification text.

1. Source recording fixed at 10:05. The approved text draws that time inside the interval after approval and through the commit boundary. 10:05 is an example of a feasible draw.
2. Early visibility fixed at 10:07. The approved text places early visibility after source recording and at or before the commit boundary.
3. Late visibility fixed at 10:11. The approved text places late visibility after the commit boundary and at or before the horizon.
4. One predetermined payer-order revision, beyond the approved rule of one successor that names a different primary payer, covers the service date, and supersedes the predecessor. The approved text does not fix the successor’s payer name, secondary label, or valid-time bounds to central `cov-2`.
5. Other mutation categories evaluated separately through the deterministic fixtures. The approved text keeps those categories out of the volatility draw. It does not assign them to the additional fixture set.

## What this approval does not do

Co-author approval is not recorded. Joint approval is not recorded. Implementation is not authorized. The protocol is not frozen. The manuscript was not edited. S0 was not implemented. The pilot was not run. The formal experiments were not run. Legacy copay code, tests, and results were not modified. P05 was not closed. The Gal and Atluri citation restriction remains. The Guarded Commits comparison restriction remains. Blinded validation is not claimed. The returned v0.8 review artifacts were not modified. The additional-fixture input CSV and expected-outcome CSV were not modified.

## Same-day supplemental record

D019, the next decision after D018, records primary-author approval of the five clarifications in the section above as PC-01 through PC-05, together with FC-01 and GC-01. That approval is also dated 2026-12-04. This file's statement that those five clarifications were not part of the fourteen-decision approval remains the D018 record. The supplemental narrative is `research/coauthor_review/v0.9.1/supplemental_primary_author_approval_2026-12-04.md`. Co-author disposition and joint disposition stay pending.
