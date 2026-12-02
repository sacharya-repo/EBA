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

## D009 — Activity 2 and Activity 3 design draft

Status: provisional, pending co-author reconciliation. Not implemented.

The draft under `research/solution_objectives/` and `research/experimental_design/` restates S0 with four times, three ground-truth labels, candidate snapshot-bound, predicate-bound, and bounded-delegation semantics, and comparison arms M0–M4. M4 is a semantic-validation baseline that reuses the synthetic business rule, so its agreement with business validity would be by construction. The draft catalogue uses `draft-S*` identifiers because bare S1–S12 collide with protocol 1.0.0.

D001 is not revised. The draft's proposal to count a bad signature as an integrity failure rather than an authorization failure is blocked until the co-authors accept it. No sample size, volatility grid, or performance threshold is set. Protocol 1.0.0, the simulator, the tests, and the manuscript are unchanged.

## D010 — Co-author validation v1.0 and design vocabulary v0.3

Status: recorded as received. Not a resolution of the review. Not a protocol freeze.

The workbook is stored unchanged at `research/coauthor_review/v1.0/EBA_Coauthor_Validation_v1.0.xlsx`. Claim verdicts C01–C08 and problem verdicts P01–P06 are `Pending`. Corrective actions are open. Nothing in the review was marked resolved by this entry.

Candidate gap v0.3, questions RQ1–RQ3, and the proposed arms M0–M5 are in `research/research_definition/` and `research/experimental_design/mechanism_migration_v0.3.md`. Code M3 stays the dependency-hash mechanism in existing results. Proposed M3 means semantic transaction validation and is not implemented. Proposed M5 is the evidence-bound human-authorization candidate and is not a rename of code M3. Novelty is not established. The journal is not updated by this entry; that waits for approval to commit the package.

## D011 — Design decisions of 30 November 2026

Status: accepted for documentation and design. Not a protocol freeze. Not a literature close. Not an implementation of the proposed arms.

The ingested workbook is v1.0, SHA-256 `d15919145cd68babea832079bfeb66b14ad4731ba513f7899cd838dedc0a533d`. Version 2.0 was not in the ICEPCI folder and was not ingested. v1.0 claim and problem verdicts stay `Pending`. The fourteen evidence corrections stay open, with separate classes for substantive disagreements, locators, and interpretation qualifications. No publication-classification action was opened from those fourteen rows. Consolidated synthesis is not joint approval.

Candidate gap v0.3 is a provisional hypothesis. Novelty is not established while P05 is unresolved.

Design arms use `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, and `evidence_bound_auth`. Legacy result labels M0–M3 stay. Legacy M3 is not the final evidence-bound mechanism.

Invalid signatures remain inside authorization validity. Authorization reasons are a set. `evidence_condition_violation` is not an oracle authorization reason. The oracle must not call the candidate evidence-bound predicate or the validation function used by an arm under test. Agreement of semantic validation with the synthetic business rule would be by construction.

S0 intervals are half-open. Timestamps are UTC. `as_of` orders by recorded timestamp, then revision sequence, and returns `ambiguous` when current covering rows remain tied. Namespace `eba-icepci2027-v1` and SHA-256 seed derivation apply to a future S0 profile only. The pilot grid is 100 transactions per volatility level per seed, three seeds, and volatility 0, 0.10, and 0.30. The candidate formal grid is 1,000 by ten seeds at 0, 0.05, 0.10, 0.20, and 0.30. The formal size is not frozen. Manual fixtures are `pending_independent_review`.

## D012 — Version 2.0 workbook ingested

Status: recorded. Not a literature close. Not joint author sign-off.

The file is `/Users/shantanuacharya/Downloads/EBA_Coauthor_Validation v2.0.xlsx`, copied to `research/coauthor_review/v2.0/EBA_Coauthor_Validation_v2.0.xlsx`. SHA-256 `7791377bc4a3932fb7c27834e8d342d77c7786030390389e6ffd5a9535a9e79f`. Size 30111 bytes. Evidence validation, the source register, and the review guide match v1.0. Claim synthesis and Problem review are populated: C01 `Confirmed`, C02–C08 `Partial`, P01–P05 `Partial`, P06 `Pending`. Every required-change cell is populated. None of C01–C08 or P01–P06 is closed. The fourteen evidence corrections stay open. A029 tracks the publication-classification conflict named in the synthesis and is separate from those fourteen. Candidate gap v0.3 stays a provisional hypothesis.

## D013 — Primary-author decisions on S0 protocol draft v0.7

Status: approved by the primary author on 1 December 2026. Not co-author approval. Not a protocol freeze. Not authorization to implement.

D-P07-1. `evidence_bound_no_manifest` stays an ablation. It is not an eighth primary mechanism. The contrast measures the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. Transaction boundaries, reviewer-condition validation, and the other applicable concurrency controls stay equivalent across the matched pair. The contrast does not establish superiority over a fully hardened conventional conditional authorization mechanism. `conditional_authorization` is not weakened.

D-P07-2. `reapproval_required` is recorded. No subsequent human decision is simulated. The experimental metric is the reapproval requirement rate. It is not a measure of human effort or of a completed reapproval.

D-P07-3. Ambiguity is classified separately at permission time and at commit time, with separate denominators. Permissions that involve ambiguous evidence and durable commits that involve ambiguous evidence are reported separately. Neither report enters the validity rates.

D-P07-4. The deterministic functional readiness pilot and the statistical pilot stay separate. The statistical pilot configuration is 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30, on the seven primary mechanisms, with the matched ablation evaluated separately. The formal experimental workload remains unfrozen pending pilot review.

D001 is unchanged. Protocol 1.0.0, the copay implementation, the frozen tests, and `results/raw/` are unchanged.
