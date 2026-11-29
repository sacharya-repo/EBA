# Experimental protocol draft

Status: provisional, pending co-author reconciliation. This is not protocol 1.0.0. `research/experimental_protocol.md`, `config/*.yaml`, and `tests/scenarios/expected_outcomes.yaml` stay the frozen contract. This draft is not loaded by `ExperimentConfig`.

## Question the draft would test

Whether the candidate mechanisms M0–M4, defined in `proposed_baselines.md`, differ on the draft catalogue drawn from S0 when the same seeded workload is replayed for every mechanism. The implemented questions in `research/research_questions.md` remain the questions the current code tests.

## Workload

A generator builds episodes of `correct_primary_claim` for one synthetic encounter shaped like S0. It writes the bitemporal rows and the approval, then applies at most one scheduled evidence event between t_a and t_e, unless the episode is the concurrent case draft-S7. The event catalogue is the `evidence_change_class` column of `scenario_catalogue.csv`.

The generator does not import `approval_mechanisms`, does not call ground truth, and does not branch on an EBA predicate. The same episode object is replayed for each mechanism. Execution does not mutate that object. Each mechanism opens its own database. That independence is the same rule the copay runner already follows.

Draw order, if a stochastic profile is later approved, stays fixed and seeded: payload draw, evidence-event draw, event-class draw, then the separate draws for payload edit, expiry, and concurrency. The frozen salt `20261127` is not reused for an S0 profile until the co-authors assign a new salt, so the two protocols cannot be confused in a checksum.

## What this draft does not set

- A sample size, a seed list, or a volatility grid. The frozen standard profile's 1000 transactions, seeds 2101–2110, and volatility levels 0, 0.05, 0.1, 0.2, and 0.3 are a reference for the copay study only. They are not an S0 target. See `workload_parameters.yaml`.
- A significance test. Intervals, if later copied from the copay study, stay descriptive.
- A tie break when `as_of` returns more than one row.
- Adoption of the authorization-versus-integrity split.

## Scenarios

Fixed catalogue episodes are draft-S1 through draft-S12b. They are for unit contracts. A stochastic profile, if approved, samples the event classes instead of running one named episode. Named episodes and stochastic draws must not share identifiers with protocol 1.0.0.

## Reproduction

A future runner would store the effective configuration, the seed, the workload checksum, and the decision-field checksum. Wall-clock samples stay out of the decision checksum, as D005 already requires for the copay study. No such runner is added here.
