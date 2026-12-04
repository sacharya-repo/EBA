# S0 implementation readiness

Date: 4 December 2026. Recommendation: no-go.

Twenty-one primary-author approvals are recorded. D018 records the original fourteen. D019 records FC-01, GC-01, and PC-01 through PC-05. Both are primary-author approval only. Co-author disposition is pending. Joint disposition is pending. The protocol is not frozen. Implementation authorization is not granted. Primary-author approval does not close any gate below.

The canonical central fixture still contains the word `checks` and still marks the synthetic-assumption fields. `ground_truth_rules_v0.3.md` is not rewritten. The v0.9 proposal files are not rewritten as a frozen specification.

## Blockers

- Joint approval of C08-A through C08-D is open.
- Joint approval of J08-01 through J08-05 is open. The D018 volatility definition, `q_early` at 0.50, and seeds 42, 1729, and 20261204 stay as recorded. The formal workload stays unfrozen.
- Joint approval of FC-01 is open. The v0.9.1 AV-exc input row is complete and is an authorization-inapplicability fixture. No co-author judgment has been returned. Primary-author approval does not close this gate.
- Joint approval of GC-01 is open. The reason-table amendment is proposed. It is not written into `ground_truth_rules_v0.3.md`.
- Joint approval of PC-01 through PC-05 is open. The controlled initial pilot is specified in `statistical_pilot_specification_v0.9.1.md`. It uses one predetermined revision pattern and does not establish generalization to arbitrary temporal distributions. The formal workload stays unfrozen. No generator is implemented.
- Independent verification of AV-exc and AV-binv is open. `research/coauthor_review/v0.9.1/S0_Additional_Fixture_Review_v0.9.1.xlsx` is prepared and unsigned. The v0.8 and v0.9 reviewer workbooks were not overwritten. The central review cannot be used as blinded validation.
- Canonical specification reconciliation is open.
- No authorization to implement exists. D013, D016, D018, and D019 do not supply it.
- J08-06 restricts a citation. J08-07 restricts a Guarded Commits claim. Those restrictions remain.

## Not blockers for a later seven-arm implementation

`AV-restatement`, `AV-missing`, `AV-amb-commit`, `AV-expiry-between`, `AV-bad-auth`, and `AV-duplicate` are confidence checks whose v0.9.1 input rows are not complete for a full signed label set. `AV-amb-perm` states a permission-time tie that the existing ambiguity rule can derive as undefined. None of these rows replaces the blockers above.

## After joint approval, still not this step

Do not start S0 code, do not run the pilot, and do not write results into `results/raw`. The planned commands remain future work and do not exist in the CLI.

## Package sequence

Send `dist/S0_v0.9.1_Independent_Fixture_Review.zip` first. This readiness summary names the separation role of `AV-exc` and `AV-binv`. The joint-approval package that includes this file waits until that review is returned. The v0.9 packages are unchanged and are not the current reviewer input.
