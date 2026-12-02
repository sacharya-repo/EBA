# Novelty assessment v0.4

Date: 2 December 2026. Status: reassessment. Not a novelty finding. Not manuscript prose. Not a protocol freeze. P05 stays unresolved.

Source workbook: `/Users/shantanuacharya/OneDrive/my articles/In Progress/ICEPCI-2027/Healthcare_Approval_Novelty_References.xlsx`. SHA-256 `ffa943e47b596140c8c1e58129d6e56267bcaac8193e2938d64a5079f18bc4a1`. Size 43,391 bytes. Nine worksheets: Novelty, Q1 Usage control, Q2 Continuous authorization, Q3 Transaction authorization, Q4 Agentic human approval, Evidence, MRI case, Evaluation, Search and crosswalk. The file was not copied into the repository.

## How findings are marked

Spreadsheet-reported means the cell text in that workbook. The Search and crosswalk sheet says Google Scholar result pages were unavailable, that the Evidence sheet is a screened-in working set, and that several rows are abstract-only. Search links carry `utm_source=chatgpt.com`. Absence from these nine sheets is not a literature search.

Independently checked in this reassessment means the arXiv HTML was fetched on 2 December 2026 and the sentence below was read there.

- A02, Deng et al., `https://arxiv.org/abs/2611.19237`, HTML of that record.
- A03, Bindschaedler et al., `https://arxiv.org/abs/2610.00037`, HTML of that record.

U01, U02, H01, and H07 were not reopened. Their locators and findings below are the workbook’s, including the workbook’s own “relevant text checked” label. No citation key was created. `manuscript/references.bib` was not edited.

## Claims that do not survive

These claims are contradicted if the paper asserts them. The current manuscript introduction does not assert them in prose. It is still a placeholder, and its enumerated questions are the implemented copay questions. The risk is writing the open todos as a general unstudied gap.

| Claim | What the record shows |
| --- | --- |
| Conditional authorization over changing attributes is new | Spreadsheet U01–U02: ongoing authorization predicates and a state-based formal model already exist. Not independently re-read here. |
| Binding an approval to an action and checking it at execution is new | Spreadsheet T01–T06, and independently A03 §3: a four-condition commit predicate checks path coverage, pinned policy and ledger prefix, artifact identity, and safe reuse. |
| An approval-to-execution gap with a changed external condition is unstudied | Independently A02 §IV: Agno state-change T1 approves a transfer only if a reserve remains; another payment settles; all four approved transition episodes still execute the now-invalid transfer. The same section says four reserve breaches are committed. |
| Selective acceptance after a state change that leaves a condition true is new | Spreadsheet H07: type-specific and state-based optimistic validation. Not independently re-read here. A03 §3.1 independently specifies validity-checked reuse when a canonical context matches. |
| Evidence-bound approval, bitemporal modeling, or dependency hashes are new mechanisms | Already withdrawn in candidate gap v0.3. This workbook does not revive them. |

## Claims established as prior art

Established here means the cited source, at the stated review depth, already contains the mechanism. It does not mean every healthcare consequence is solved.

- Usage control. Spreadsheet U01: ongoing authorization can stop an exercised right when attributes change, with pre-update, ongoing-update, and post-update variants, and implementation timing left open. Spreadsheet U02: sequences of states, authorization, obligations, and conditions. U03 is abstract-only in the workbook.
- Continuous authorization. Spreadsheet C01–C04: dynamic attributes, revocation signals, attribute policies with an indeterminate result, and a freshness token. These are access-control mechanisms. They do not, on the workbook’s reading, decide a date-of-service projection.
- Transaction binding. Spreadsheet T01–T06: significant details, structured authorization details, signed display checks, mandate constraints, conditional writes, and invalidation when a bound payment field changes.
- Agentic human approval. Independently A02 and A03, as above. Spreadsheet A01, A09, and A10 are documentation of pause, resume, and external gates. Spreadsheet A04–A08 are preprints at the depths named on the Evidence sheet. A05 and A06 are not full-text checks in the workbook. A08’s peer-review flag remains the open E16 conflict.
- Temporal and semantic foundations. Spreadsheet H01: valid time, transaction time, and retroactive relations in the 22 February 1996 manuscript, §3 and Fig. 2. Spreadsheet H07: §§4.4 and 5.1–5.2. H02–H06 are representation, eligibility-inquiry, model-regulation, and long-term-care disagreement sources. The workbook says they do not establish legal coordination-of-benefits priority or the prevalence of an agent failure.

## Claims narrowed, and what remains plausible

P05 is narrowed. It is not confirmed. The workbook’s Search and crosswalk sheet says A02 and A03 narrow P05. That statement matches the texts that were opened: both papers study approval after which the world or the context can change, and neither opened section is a bitemporal coordination-of-benefits study. No identical healthcare study in this workbook is not evidence that no such study exists. The Search sheet says a full rerun in Google Scholar, ACM DL, IEEE Xplore, and PubMed or Scopus is still required. P05 stays `Partial` and unresolved.

What remains plausible, and unverified, is narrower than v0.3’s wording:

A synthetic claims episode can formalize date-of-service applicability, the time at which a source row is observable, and the separation of business validity from human-authorization applicability, then compare the seven specified check sets and the approved manifest ablation on identical episodes. The value of that policy is an empirical question. The workbook’s Novelty sheet says the same thing in its draft wording and says to use evaluation wording only after results exist.

The manuscript authoring brief already tells Section 3 not to present the framework as a demonstrated gap. Its List A phrase “a required gap between snapshot-bound and predicate-bound approval” is an objective label, not a literature result, and should not be typeset as one. The introduction’s copay questions are a different study from S0.

## Overlap: A02 Deng et al.

Independently checked. arXiv HTML `2611.19237`.

The paper’s contract is a scoped decision with authorized actions, denied effects, and execution conditions. Refusal safety and bounded authorization completeness are separate. A changed reserve condition or a newly disclosed price may require a fresh decision. Section IV-A’s Agno T1 result is the reserve breach above. T2 shows an earlier confirmed transfer still executing after a later scope revision. The workloads named in the opened sections are retail tools, banking-tool continuations, runtime harnesses, and public n8n workflows.

Overlap with S0: an external condition can become false after approval while the approved call still runs. S0’s business-validity label and authorization label are the same kind of split as “the action is feasible” versus “current consent allows it,” but S0’s labels are date-of-service rows and a human artifact, not a reserve balance. S0 does not audit a model, a harness, or a workflow router. It does not use an LLM.

The spreadsheet calls A02 the closest counterexample for external state change and says the inspected sections contain no worked bitemporal coordination-of-benefits protocol. The opened sections support that description. They do not support “no one has studied healthcare approval.”

## Overlap: A03 Guarded Commits

Independently checked. arXiv HTML `2610.00037`.

The commit adapter runs the external action only when four conditions hold: executed-path coverage, policy and ledger-prefix pinning, artifact identity, and safe reuse or automation. Reuse requires the same governance-policy version, canonical-context equivalence under a workload canonicalizer, and fresh sufficient reviewer credentials. A hit writes a new derived ledger record. It does not redirect the action to the old record. Public traces have no native credential proofs. The credential analysis hashes trace identifiers into synthetic valid, missing, wrong-role, and expired states. Workloads are pull requests, translation, and writing suggestions. The paper states that the trace study shows feasibility, not deployment superiority. Open problems in Appendix C include sound canonicalization and live nondeterministic tools.

S0 is one operation, `correct_primary_claim`, not a plan DAG. Mapping the four conditions onto `mechanism_check_matrix.csv`:

| Guarded Commits clause | Closest S0 row | Representation |
| --- | --- | --- |
| Artifact identity | `payload_hash`, `operation_type`, `target` | Present on `version_bound_approval`, `semantic_transaction_auth`, `conditional_authorization`, and `evidence_bound_auth`. Exact hash, not a canonicalizer. |
| Policy-version pin | `policy_version` | Present on `version_bound_approval` only. |
| Reviewer identity and signature | `reviewer_authorization`, `cryptographic_authenticator` | Present on `evidence_bound_auth` and the ablation. This is not the paper’s reuse-time credential-freshness test. |
| Evidence snapshot | `dependency_field_hashes` | Present on `evidence_bound_auth` only. Exact dependency bytes. D001 forbids treating that equality as the oracle’s authorization label. |
| Reviewer predicates that can remain true | `reviewer_defined_conditions` | Present on `conditional_authorization`, `evidence_bound_auth`, and the ablation. |
| Business rule on current rows | `business_rule_validation` | Present on the two semantic arms and `conditional_authorization`. `evidence_bound_auth` does not call it. |
| Executed-path witness and barrier coverage | none | Out of scope for a single operation. Not a missing primary arm. |
| Ledger-prefix pin and fresh derived reuse record | none | The S0 reapproval requirement rate stores a flag. It does not append a reuse record. |
| Credential confinement of the external action | none | Deployment assumption in A03. Not an S0 arm. |
| Canonical equivalence for harmless normalization | none | A label reformat that changes bytes fails an exact hash and can pass a canonicalizer that declares the change irrelevant. |
| Optional automation rule | none | Out of scope. |

The seven arms plus `evidence_bound_no_manifest` therefore represent artifact binding, policy version on one arm, reviewer checks on the evidence-bound pair, explicit predicates, a business rule on three arms, and exact manifest rechecking. They do not represent Guarded Commits. Adding an eighth primary arm would turn a missing clause list into another mechanism before the healthcare comparison is defined. The workbook’s Evaluation sheet uses M3–M4 for a different labeling of this comparator. Those letters are not S0’s semantic identifiers and are not code M3.

## Overlap: U01–U02

Spreadsheet only. Not re-read here.

U01, Park and Sandhu 2004, workbook locator §4.2, definitions 4–7: an ongoing authorization predicate can stop a right when attributes change. U02, Zhang, Parisi-Presicce, Sandhu, and Park 2005: temporal-logic sequences of states and a split among authorization, obligations, and conditions. The workbook says neither inspected text is a cross-payer known-as-of case.

S0’s `P` at permission time and `V` at commit time are an application of that predicate shape to two observation times. The healthcare work that remains is which date-of-service facts are visible at each time and which of those facts the reviewer bound. That is a specification and an evaluation, not a new usage-control model.

## Overlap: H01 and H07

Spreadsheet only. Not re-read here.

H01, Jensen and Snodgrass 1996, workbook locator the 22 February manuscript §3 and Fig. 2: valid time, transaction time, retroactive and delayed retroactive relations. S0 already uses those two times and a half-open `as_of` query. The manuscript must keep using a locator the co-author has not marked contradicted. E06 and E10 locators stay unused.

H07, Herlihy 1990, workbook locator §§4.4 and 5.1–5.2: optimistic validation can commit when a concurrent change leaves the observed condition true. S0’s `semantic_validation` and `semantic_transaction_auth` are the arms that call the business rule. Agreement with business validity is by construction if they implement that rule. Herlihy’s serializability result is not the human-authorization label. D001 stays: hash equality is not that label.

## S0 coverage of the healthcare phenomena

| Phenomenon | Where S0 stands |
| --- | --- |
| Retroactive date-of-service revision | The scenario and `as_of` model can store a later recording whose valid-time interval contains October 10. The v0.7 readiness script and the statistical-pilot volatility list do not name this event as a required class. |
| Evidence that does not apply to the service date | A row whose valid-time interval misses October 10 is outside `as_of`. Version checks can still demand review. That class is not a readiness case. |
| Late evidence | A recording after approval and before commit is the permission-versus-commit split in v0.7. |
| Out-of-order evidence | `as_of` orders by recorded timestamp, then revision sequence. Source time and local receipt time are not separate clocks. The Search sheet names that divergence as follow-up. |
| Conflicting evidence | A tie on the `as_of` key is ambiguous, with separate permission and commit reports, and is outside validity denominators. A uniquely ordered pair is a winner, not a conflict. |
| Source authority | The synthetic rule treats the designated covering row as authoritative. No arm compares source authority. H05 in the workbook says the payer order is a fixture assumption. |
| Known-as-of versus hindsight | `P` and `V` use the rows visible at permission and at commit. A correction discovered after a durable commit is not an endpoint. |
| Business-valid and authorization-invalid | Specified. Readiness case `pilot-exc`. D001 keeps the oracle from calling hash equality. |

## Recommendation

The seven-arm design and the approved ablation remain a defensible comparison of stated checks on a synthetic known-as-of episode. They are not a defensible claim of a new general mechanism. The essential changes before implementation are the claim boundary in `research_gap_v0.4.md` and the workload labels in `novelty_protocol_impact.md`. No primary arm is added. P05 is not closed.
