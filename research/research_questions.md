# Research questions

These questions are implemented by the experiment. They are not answers.

## RQ1

How does evidence volatility affect the safety of conventional human approval?

Operational reading in this workspace: for M0, how the invalid-execution rate changes across the configured volatility levels on identical seeded workloads.

## RQ2

Can evidence-bound approval reduce invalid transaction executions compared with alternative approval mechanisms?

Operational reading: paired seed-level differences in invalid-execution rate for M3 versus M0 and M3 versus M1, on the same workloads. M2 is also reported.

## RQ3

What operational overhead does evidence-bound approval introduce in terms of reapprovals, false rejections, and validation latency?

Operational reading: reapproval rate, unnecessary reapproval rate, conservative reapproval rate, false-rejection rate, deterministic operation counts, and host-specific wall-clock measurements.

## Not yet questions for this codebase

Clinical effectiveness, legal sufficiency, and production authorization design are outside the simulator.
