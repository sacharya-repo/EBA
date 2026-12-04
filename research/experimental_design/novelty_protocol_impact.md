# Novelty impact on the S0 protocol

Date: 2 December 2026. Proposal only. `s0_protocol_draft_v0.7.md` is not edited. The seven primary arms stay. `evidence_bound_no_manifest` stays an ablation whose contrast is manifest binding together with its commit-time enforcement. D001 stays. Protocol 1.0.0, copay code, frozen tests, and `results/raw/` stay. Nothing here authorizes implementation.

## What need not change

The validity split `P = B ∧ H` at permission time and `V = B ∧ H ∧ I` at commit time already matches the known-as-of boundary in gap v0.4. The metric formulas, the paired seed analysis, the readiness cases, and the statistical-pilot size stay as D013 recorded them. `conditional_authorization` is not weakened. No eighth primary mechanism is added to stand in for Guarded Commits.

`ground_truth_specification.md` still says a bad signature leaves authorization applicable and fails integrity. That split was withdrawn. Implementers use `ground_truth_rules_v0.3.md` and protocol draft v0.7. The stale file should be marked before implementation. It is not a new validity rule.

## Addendum, 3 December 2026

Candidate gap v0.5 is the later statement. It keeps the seven arms, the matched ablation, and D001. It changes two boundaries that this note had left outside v0.7.

Source recording time and workflow visibility time are now part of the specification. Hindsight-only invalidity is a separate result from invalid execution at commit. The primary factor is the visibility time of one fixed source revision, with the original approval, service date, and operation payload held constant. The D013 volatility grid does not specify that pair. Protocol draft v0.7 has not been edited to match. Amendment 3 below remains the v0.4 proposal; where it conflicts with v0.5, v0.5 governs.

## Minimum amendments, after the author accepts gap v0.4

These are documentation and workload-label amendments. They are not a new protocol version and not a new arm.

1. Add a claim-boundary paragraph to the S0 protocol that points at `research_gap_v0.4.md`. The paragraph states that the study evaluates specified checks on synthetic known-as-of evidence. It states that the study does not claim a new general mechanism and does not claim superiority over Guarded Commits or over a fully hardened conventional conditional authorizer.

2. Require the future generator to label each episode with one of these classes: retroactive covering revision, non-applicable recording, missing evidence, ambiguous tie, business-valid authorization-invalid operation, and unchanged covering evidence. The statistical pilot’s volatility draw must be able to emit the first and the second as different events. Readiness already has missing, ambiguous, and `pilot-exc`. It does not yet name the retroactive and non-applicable classes.

3. State the boundaries that v0.7 does not test: source time versus local receipt time, authority disputes in which two uniquely ordered sources disagree, hindsight after a durable commit, a multi-step executed path, ledger-prefix pinning, a canonicalizer for harmless normalization, a derived reuse record, credential confinement, and legal coordination-of-benefits priority. The reapproval requirement rate remains a flag.

4. Keep the Guarded Commits clauses that S0 already approximates inside the current matrix. Artifact hashes, the one arm that checks policy version, reviewer and authenticator checks, explicit predicates, and the business rule stay where they are. Exact dependency hashes remain the ablation contrast. They are not redefined as canonical equivalence, because that would change D001’s experimental contrast.

## Not essential before implementation

A systematic rerun of the literature search is required before a manuscript claims a gap. It is not required to code the seven arms. Closing P05 is not a precondition for the synthetic comparison. Manuscript edits are not part of this amendment. Seed identifiers remain unset, and co-author approval of D013 remains open. Those are existing gates, not new novelty gates.

## Defensibility

With the claim in gap v0.4 and the episode labels above, the existing experiment is scientifically defensible as a comparison of the specified checks. Without those labels, a volatility parameter can be run and still fail to ask the healthcare question the gap names. Without the claim boundary, a later result can be written as mechanism novelty that A02, A03, U01, U02, H01, and H07 already contradict or narrow.
