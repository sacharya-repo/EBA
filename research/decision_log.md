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

## D014 — Candidate research gap v0.5

Status: stated by the primary author on 3 December 2026. Not established. Not co-author approval. Not a protocol freeze. Not authorization to implement.

The statement is `research/problem_identification/research_gap_v0.5.md`. The study investigates whether a recorded human approval of a synthetic primary-payer correction still applies when retroactively effective evidence changes the business basis of that operation. It does not claim the invention of evidence-bound approval, temporal authorization, or bitemporal data management. No superiority over established approaches is assumed. Originality remains subject to comparison with existing temporal authorization and transactional approval research.

The statement distinguishes business-effective date, source recording time, workflow visibility time, approval time, permission time, and commit time. The primary experimental factor is when a fixed source revision becomes visible, with the original approval, service date, and operation payload held constant. Commit-time invalid execution and hindsight-only invalidity are separate results. The seven primary mechanisms and the matched manifest ablation remain the comparison.

P05 stays unresolved. D001, protocol 1.0.0, the copay implementation, the frozen tests, and `results/raw/` are unchanged. Protocol draft v0.7 is not amended by this entry.

## D015 — Provisional amendment v0.8

Status: direction accepted by the primary author on 3 December 2026, subject to joint approval. Not a protocol freeze. Not authorization to implement. P05 is not closed.

The v2 workbook, SHA-256 `436c22122d51aaa39fdee30b727b4193def2dd3b5cd7662d5ab471237b9990c9`, was reviewed. Gal and Atluri, CCS 2000, are recorded as abstract-level prior art for authorization predicates over valid time and transaction time. The proceedings text was not read. Amendment v0.8 defines workflow visibility so that source-side supersession does not hide a row before the successor is visible, adds the paired visibility fixtures, and separates detectable invalid execution from hindsight-invalid execution inside a declared horizon. The seven arms and `evidence_bound_no_manifest` stay. No faithful Guarded Commits implementation is claimed.

Joint approval is still open for the observation-boundary rule, the horizon, the place of the D013 volatility grid, withholding a manuscript citation of Gal and Atluri until the proceedings text is read, and leaving Guarded Commits outside the seven arms. D001, protocol 1.0.0, the copay implementation, the frozen tests, and `results/raw/` are unchanged.

## D016 — Central pair aligned to the co-author clock

Status: proposed for joint approval. Not a reversal of D013 or D001.

The co-author note in `research/coauthor_review/novelty_v2/healthcare_literature_review.md` asks for one revision recorded before commit, visible before commit in one episode and only afterward in the other. The fixture file now contains that pair: permission 10:06, commit boundary 10:09, visibility 10:07 and 10:11, horizon 10:15, on 11 October 2026, with service date 10 October 2026. The earlier four-episode schedule is withdrawn. Items J08-01 through J08-07 record the choices still awaiting joint approval. No code, manuscript, or protocol 1.0.0 file was changed.

## D017 — Review reconciliation recorded, not approved

Status: recorded on 3 December 2026. Not joint approval. Not a freeze. Not authorization to implement.

Three returned files were read and not overwritten. The reviewed oracle sheet marks both central episodes Confirmed and states the conditional judgments in the reconciliation. Initials, review dates, the sign-off sheet, and the joint-disposition column are blank. The outcome review states that proposed outcome language was visible before the derivation, so the review is not blinded independent validation. C08-A through C08-D, the volatility definition, `q_early`, and seeds 42, 1729, and 20261204 are proposals. D001 and D011 are unchanged. P05 stays open.

## D018 — Primary-author approval of the fourteen S0 v0.9 decisions

Status: approved by the primary author, Shantanu Acharya, on 4 December 2026. Not co-author approval. Not joint approval. Not a protocol freeze. Not authorization to implement. The next identifier after D017.

The approval source is the explicit primary-author decisions supplied through the approval worksheet. Additional conditions: none. No cryptographic signature, handwritten signature, or time of day is recorded. Diptiman Chakrabarti’s disposition is pending. The narrative record is `research/coauthor_review/v0.9/primary_author_approval_2026-12-04.md`. The workbook with blank co-author and joint cells is `research/coauthor_review/v0.9/S0_Joint_Author_Approval_v0.9.xlsx`.

J08-01 through J08-07 are approved as the recommended choices in `decision_register_amendment_v0.8.md` and the 3 December decision request. J08-06 remains a bar on citing Gal and Atluri, CCS 2000, until the proceedings text is read. J08-07 remains a bar on a faithful Guarded Commits arm and on a parity or superiority claim. C08-A through C08-D are approved as the wording in `s0_preapproval_clarifications_v0.9.md`. Pilot-P, Pilot-Q, and Pilot-S are approved as the volatility definition, `q_early` = 0.50, and seeds 42, 1729, and 20261204 in `statistical_pilot_specification_v0.9.md`, with 100 episodes per level per seed, three seeds, 900 generated episodes, 6,300 primary-mechanism evaluations, 900 matched ablation evaluations, and 7,200 evaluations in total. The ablation stays outside the seven primary arms. The formal workload stays unfrozen.

The approved pilot text draws source-recording time after approval and through the commit boundary, and it places early and late visibility in windows rather than at fixed clocks. Fixed source recording at 10:05, fixed early visibility at 10:07, fixed late visibility at 10:11, a successor frozen to central `cov-2`, and assignment of other mutation categories to the deterministic fixtures are not in that text. They are not approved. The legacy copay generator was not reused and was not modified.

The additional-fixture input files were not edited. An author-only structural input audit is `research/coauthor_review/v0.9/author_only_fixture_input_audit.md`. It is not independent human verification. On the stated AV-exc inputs the explicit Aetna HDHP condition conflicts with the only stated visible primary, BlueCross PPO, at permission and at the commit boundary, and the row has no `cov-2`. The audit classifies that row as authorization-inapplicability on those inputs, not as a demonstrated loss of a previously satisfied condition. Business validity is not fully specified on that row. No temporal-loss fixture was added. AV-binv’s empty condition and central-pair cross-reference were left as written. The v0.8 reviewer workbook was not overwritten. Two input-line notes contain unquoted commas, so a strict parse drops the remainder of the line. The v0.9 reviewer copy joins that remainder back into the note. The source file was not edited. Expected labels are not in the reviewer package.

D001 and D011 are unchanged. P05 stays open. Protocol 1.0.0, the copay implementation, the frozen tests, `results/raw/`, and the manuscript are unchanged. No S0 code was started and no pilot was run.

## D019 — Supplemental primary-author approval of seven S0 decisions

Status: approved by the primary author, Shantanu Acharya, on 4 December 2026. Not co-author approval. Not joint approval. Not a protocol freeze. Not authorization to implement. The next identifier after D018. D018 and its fourteen decisions stay as recorded.

The approval source is the explicit supplemental primary-author decision worksheet. Additional conditions: none. No cryptographic signature, handwritten signature, or time of day is recorded. Diptiman Chakrabarti’s disposition is pending. The narrative record is `research/coauthor_review/v0.9.1/supplemental_primary_author_approval_2026-12-04.md`. The amendment is `research/coauthor_review/v0.9.1/s0_supplemental_preapproval_amendment_v0.9.1.md`. The workbook with blank co-author, joint, and sign-off cells is `research/coauthor_review/v0.9.1/S0_Joint_Author_Approval_v0.9.1.xlsx`. The combined primary-author register is the fourteen D018 decisions plus these seven, twenty-one in all. No co-author or joint approval is inferred.

FC-01 completes AV-exc as an authorization-inapplicability fixture. The stored condition `eq coverage_order.primary_label "Aetna HDHP"` overrides the central BlueCross-primary condition and is unsatisfied from approval onward because the workflow-visible primary is BlueCross PPO. The row uses `cov-1` only. The condition language does not prohibit an authentic artifact whose stored condition is already false. No temporal-loss fixture was added. The completed inputs are `s0_additional_validation_inputs_v0.9.1.csv`. Author-only labels are in the matching expected file and are not a co-author judgment.

GC-01 records the oracle reason `authorized_condition_unsatisfied` and the mechanism reason `evidence_condition_violation` as different codes. The distinction is a proposed reason-table amendment. `ground_truth_rules_v0.3.md` was not rewritten. D001 and D011 are unchanged. Malformed conditions, missing evidence, and ambiguous evidence are not reclassified as ordinary false-condition evaluations beyond the rules already stated in the amendment.

PC-01 through PC-05 fix the initial statistical pilot: source recording at 2026-10-11T10:05:00Z, early visibility at 10:07, late visibility at 10:11, central `cov-2` as the only qualifying revision, and the other mutation categories kept in deterministic fixtures. The D018 levels, `q_early`, seeds, and counts are unchanged. The v0.9 stochastic recording and visibility windows are superseded for that initial pilot only. `statistical_pilot_specification_v0.9.md` was not edited. The formal workload stays unfrozen. The controlled pattern does not establish generalization to arbitrary temporal distributions. No generator was implemented.

AV-binv was restated in columns without a change to its empty condition, its `cov-2` visibility at 10:07, or its payload. The central paired-fixture outcome labels were not edited. Six confidence-check rows remain incomplete for a full signed label set. Primary-author approval does not close the implementation gates. The independent-review package is `dist/S0_v0.9.1_Independent_Fixture_Review.zip` and is the package to send first. The joint-approval package waits. The v0.9 zip files were not rebuilt.

P05 stays open. Protocol 1.0.0, the copay implementation, the frozen tests, `results/raw/`, and the manuscript are unchanged. No S0 code was started and no pilot was run. The Gal and Atluri citation restriction and the Guarded Commits comparison restriction remain.
