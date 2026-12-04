# S0 protocol amendment v0.8

Date: 3 December 2026. Status: provisional specification, accepted in direction by the primary author and awaiting joint approval. It amends draft v0.7 only where gap v0.5 and the v2 workbook require it. It does not replace `s0_protocol_draft_v0.7.md`, protocol 1.0.0, or the copay results. It does not authorize implementation.

Normative companions: `paired_visibility_fixtures.csv`, the v0.8 section of `evaluation_metrics.md`, and the paired-visibility section of `s0_implementation_plan.md`.

## 1. Clocks

| Time | Meaning |
| --- | --- |
| Business-effective time | When the coverage, eligibility, or authorization fact applies. The service date is 10 October on this axis. |
| Source recording time | When the source records the row. A later source revision can name an earlier business-effective interval. |
| Workflow visibility time | When that row enters the executing workflow’s readable store. |
| Human approval time | When the reviewer records the authorization intent. |
| Permission decision time | When an arm allows or rejects. This can be later than approval time. |
| Commit boundary | The scheduled instant at which commit-time evidence is read. It remains defined when an arm rejects and no durable commit occurs. |
| Retrospective horizon | The later instant for retrospective business validity. Evidence visible only after it is outside that label. |

The observation boundary is the workflow store. A row is visible at time \(t\) only when its workflow visibility time is at or before \(t\). `as_of(t, service date)` reads only that visible set.

Source-side supersession does not hide a predecessor in the workflow view until the successor row is itself visible. Between the source recording time and the visibility time, the workflow still sees the predecessor if that predecessor is visible and no other visible row supersedes it.

The authoritative label rules are `ground_truth_rules_v0.3.md`. `ground_truth_specification.md` still contains the withdrawn signature split and is not the authority. D011’s half-open interval takes precedence over the closed interval still written in `formal_problem_model.md`.

On the visible current set, the half-open business-effective interval, the order by source recording time then revision sequence, and the missing and ambiguous rules are unchanged. Missing means no visible current covering row: business validity is false, and the episode stays in the business-invalid denominator. Ambiguous means the visible current rows are tied under the existing key rule: `B` and `H` are undefined at that time, and the episode stays out of the validity rate that uses that time. A permission-time tie and a commit-time tie remain separate reports.

## 2. Central pair

`paired_visibility_fixtures.csv` holds one pair, `pv-central`. The service date is 10 October 2026. The workflow clock is 11 October 2026, so the revision is retroactive to the service date. That calendar split is proposed for joint confirmation. The relative order does not depend on it.

Both episodes share the original visible primary BlueCross PPO, approval at 10:02, permission at 10:06, source recording at 10:05, commit boundary at 10:09, horizon at 10:15, operation `correct_primary_claim`, target `encounter-s0`, and payload primary BlueCross PPO. The reviewer intent includes `eq coverage_order.primary_label "BlueCross PPO"`. The source revision names Aetna HDHP from 1 October 2026. Only its workflow visibility time changes: 10:07 in episode A and 10:11 in episode B.

At 10:06 the revision is visible in neither episode, so `B`, `H`, and `P` match. At the 10:09 boundary, episode A sees Aetna and episode B still sees BlueCross, because the source supersession at 10:05 does not hide the predecessor before the successor is visible. At 10:15 both see Aetna.

`H` is false only when the oracle’s own evaluator finds that stored condition false on the visible row. Business invalidity does not by itself make `H` false. An empty condition set would leave `H` true while `B` is false. D001 stands. The labels were not produced by an arm.

`P = B ∧ H` uses permission-time visibility only. A later row does not relabel that permission or the commit-boundary known-as-of labels. `I` is undefined when there is no durable commit. `V = B ∧ H ∧ I` uses visibility at the commit boundary and exists only with a durable commit. The commit boundary is still 10:09 when the arm rejects.

The self-contained row values, including values marked `synthetic_assumption_for_review`, are in `paired_visibility_fixtures.csv`. Those marked values are proposals for author review. They are not approved facts. They are identical across the two episodes. Workflow visibility time remains the only intended experimental difference. The marked values are the ones required to reconstruct `B` and `H` from `ground_truth_rules_v0.3.md` without an unstated conjunct: secondary label, eligibility, procedure authorization, reviewer identity, a checking authenticator, and an expiry after the horizon.

## 3. Labels

Known-as-of business validity is `B` on the workflow-visible state at a named time. Known-as-of authorization applicability is `H` at that same time. Committed execution integrity is `I`. Retrospective evidence does not change those known-as-of judgments.

Detectable invalid commit is unchanged: a durable commit with `V` false on the commit-boundary view. On this pair that is episode A, if a single durable commit occurs.

Retrospective business invalidity is a durable commit whose commit-boundary `B` is true and whose `B` at the horizon is false. Hindsight-only invalidity is a durable commit whose commit-boundary `V` is true and whose `B` at the horizon is false. Hindsight-only invalidity is the subset of retrospective business invalidity in which `H` and `I` are also true at commit. A commit with `B` true and `H` or `I` false can be retrospective business invalidity without being hindsight-only. On this pair, a single durable commit of episode B is both, because `B`, `H`, and `I` are true at the boundary and `B` is false at the horizon. Episode A is neither, because `B` is already false at the boundary.

Commit-time prevention is a permission allow, a defined commit boundary, no durable commit, and a rejection by a validation control that the arm’s check row actually performs. A permission allow followed by no durable commit is not, by itself, prevention. S0 does not generate unrelated technical failures. An abort that is not one of those validation controls is reported separately and is outside the prevention rate. False rejection remains a permission reject with `P` true. An integrity failure remains a durable commit that is not the single commit of the submitted payload. The three outcomes are not substitutes.

Ambiguous permission and ambiguous execution stay on their own denominators. The reapproval requirement rate counts the stored flag and does not simulate a second decision. A zero denominator is undefined. Exact numerators are in the v0.8 section of `evaluation_metrics.md`.

## 4. Comparison

The seven primary arms and `evidence_bound_no_manifest` stay. Every arm receives the same workflow-visible state at permission and the same refresh at the commit boundary. That is shared availability, not shared enforcement. Each arm applies only the checks in `mechanism_check_matrix.csv`. No check is added to a baseline. No check is removed from `conditional_authorization`.

`guarded_commits_capability_assessment_v0.8.csv` compares Guarded Commits clauses with the current matrix under this shared visibility boundary. No row is a faithful implementation. The seven-arm comparison may proceed if that limit is disclosed. A parity or superiority claim against Guarded Commits, or against a fully hardened conventional authorizer, is blocked. Path consistency is deferred because this episode has one operation. `conditional_authorization` is not weakened. The ablation remains the combined manifest-binding contrast, not an eighth arm.

## 5. Decisions awaiting joint approval

The open items are J08-01 through J08-07 in `research/research_definition/decision_register_amendment_v0.8.md`. A technical review recommends accepting those seven choices. That recommendation is not joint approval and not co-author sign-off. D001, D011, and D013 stay. The statistical-pilot seed identifiers stay unset. P05 stays open. Clarifications C08-01 through C08-04 are in `v0.8_preapproval_clarifications.md`. This amendment does not authorize implementation.
