# Statistical pilot specification v0.9

Date: 3 December 2026. Candidate for author approval. Not a run. Not a freeze of the formal workload. Protocol 1.0.0 is unchanged.

## Counts

The D013 grid is three volatility levels, 0.00, 0.10, and 0.30, three seeds, and 100 generated episodes per level per seed.

| Quantity | Count |
| --- | --- |
| Generated episodes | 3 × 3 × 100 = 900 |
| Primary mechanism evaluations | 900 × 7 = 6,300 |
| Matched ablation evaluations | 900 |

The ablation is not an eighth primary mechanism. The same 900 episode identifiers are replayed. These counts are the planned workload, not a result.

Proposed seed identifiers, pending approval: 42, 1729, and 20261204. They are not selected until that approval. The formal grid of 1,000 episodes and ten seeds stays unfrozen.

## Candidate volatility

Volatility `p` is the Bernoulli probability that a generated episode contains one qualifying retroactive coverage-order revision whose source recording time falls after approval and at or before the commit boundary.

The qualifying event is one successor row that names a different primary payer, has a half-open valid-time interval containing the service date, and supersedes the predecessor at the source. Source recording time and workflow visibility time stay separate. Visibility is not part of `p`.

The sampling unit is the episode. The denominator is the 100 episodes in that level and seed. `p` is a probability, not a fixed share. A level of 0.10 has expected count 10 and a random realized count.

If the Bernoulli draw is 1, source recording time is drawn inside the open-closed interval after approval and through the commit boundary. That interval is feasible on the central clock: approval 10:02, commit boundary 10:09. A draw at 10:05 matches the central fixture.

If the draw is 1, visibility is then assigned by a separate probability `q_early`, proposed at 0.50 pending approval. Early visibility falls after source recording and at or before the commit boundary. Late visibility falls after the commit boundary and at or before the horizon. `q_early` is not volatility.

If the draw is 0, the episode keeps the original covering order. It is not an irrelevant administrative change, not a restatement, and not a missing or ambiguous row.

## Conflict with the existing generator

`scenario_generator.py` defines copay volatility as one uniform draw. Conditional on that draw, `relevant_change_fraction` chooses a dependency mutation or an irrelevant mutation. The main copay sweep sets the other draws to zero. S0 `workload_parameters.yaml` leaves `relevant_change_fraction` unset and says the S0 profile is not read by `ExperimentConfig`.

The candidate definition conflicts with that copay draw. It must not be implemented by reusing the copay mutation weights or `SeedSequence([20261127, seed, volatility_bp])`. The copay generator also has one execution day, not a source-recording time and a visibility time. An S0 generator does not exist yet. J08-05 stays open until this definition, `q_early`, and the three seed identifiers are approved.
