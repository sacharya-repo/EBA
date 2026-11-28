# Decision log

Software decisions below are proposals for you to confirm. They are not findings.

## D001 — Ground truth excludes evidence hashes

Status: proposed, pending confirmation.

Authorization validity does not require dependency hashes to match. Including that check would make M3 succeed by definition. Business validity is evaluated separately by `business_rules.py`.

## D002 — Volatility definition

Status: proposed, pending confirmation.

Volatility is the probability of one evidence mutation between approval and execution. Relevant versus irrelevant type is a conditional draw. Payload, expiry, and concurrency are separate probabilities and are zero in the main profiles.

## D003 — Integer units

Status: proposed, pending confirmation.

Copay is cents and coinsurance is basis points so canonical hashes do not depend on binary floats.

## D004 — M2 versus M3 commit race

Status: proposed, pending confirmation.

M2 checks versions before the transaction. M3 rechecks dependency fields inside SQLite after a second connection can commit. S7 is the contract for that difference. Baselines are not given a failing recheck they were not specified to perform.

## D005 — Latency

Status: proposed, pending confirmation.

Transaction rows store a deterministic operation count. Wall-clock time is a warmed-up repeated measurement in `latency_benchmark.json`. The software does not invent microsecond weights.

## D006 — LNCS class

Status: recorded.

`manuscript/llncs.cls` and `splncs04.bst` are unmodified CTAN llncs 2.26 files. Compilation was not run in the environment that created the workspace because `pdflatex` was absent.

## D007 — Expiry in authorization

Status: proposed, pending confirmation.

Default configuration treats expiry as part of authorization validity. Set `ground_truth_expiry_in_authorization` to false for a sensitivity run.

## D008 — S0 claim-correction scenario

Status: proposed, implementation blocked until the researcher approves it.

S0 is a synthetic outpatient knee MRI billed first to an illustrative BlueCross PPO primary, with a recorded $1,200 deductible and no payer payment, then revised so an illustrative Aetna HDHP primary applies from October 1. The research problem is whether a human approval of `correct_primary_claim` still applies when evidence changes before execution. The documents are under `research/scenarios/`.

This decision does not modify protocol 1.0.0, D001–D007, the simulator, the tests, or the manuscript. Proposed S1–S12 reuse labels that already have meanings in the frozen protocol. Those labels must not be written into the protocol or the tests unless a new protocol version is approved. Bitemporal modeling and evidence-bound approval are not claimed as new contributions. The literature matrix has no verified sources. BlueCross and Aetna are illustrative names.
