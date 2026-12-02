# Specification reconciliation proposal v0.5

Date: 1 December 2026. Status: proposal. The primary author provisionally accepts the direction in `specification_reconciliation_v0.4.md`, subject to the amendments in this file. Provisional acceptance is not co-author approval, not a protocol version, and not a manuscript edit.

v0.4 remains the prior text. This file supersedes it only as the proposal under review. Nothing in v0.4 has been applied to code, tests, results, or the manuscript.

Design-document decisions already recorded in D011 stay in force: half-open UTC evidence intervals, order by recorded timestamp then revision sequence, ambiguous ties, semantic mechanism identifiers, signatures inside authorization applicability, D001, and oracle independence from the mechanism under test. D008 still blocks S0 implementation. D012 records the v2.0 workbook and does not close C01–C08 or P01–P06. Candidate gap v0.3 stays a provisional hypothesis. No citation is validated. No sample size is frozen.

The decision-by-decision record is `approval_decision_register_v0.5.md`.

Protocol 1.0.0, `adjust_copay`, code M0–M3, frozen scenario identifiers S1–S11 (including S4b and S9b), `tests/scenarios/expected_outcomes.yaml`, and `results/raw/` stay as they are.

## 1. Bitemporal evidence outcomes

### 1.1 Required evidence types

For the S0 design, `as_of` is evaluated separately for each required evidence type:

| Type id | What a unique row must be |
| --- | --- |
| `coverage_order` | The coordination-of-benefits row whose valid-time interval covers the bound date of service |
| `eligibility` | The eligibility row whose valid-time interval covers that date |
| `authorization` | The utilization-authorization row whose valid-time interval covers that date |

A result for one type does not fill in another type. Coverage order can be unique while eligibility is missing and authorization is ambiguous.

### 1.2 Outcome of one query

For evidence type `k`, query time `t`, and bound date of service `DOS`, the candidates are rows of type `k` with

`tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`.

Timestamps are UTC. `tt_superseded` may be absent. An absent supersession is an open-ended transaction-time interval: the row is current for every `t >= tt_recorded`. In the comparison, treat that absent end as greater than every timestamp, so the upper bound does not cut the row off. Do not store a sentinel calendar date in its place.

Among candidates, order by `(tt_recorded, revision_sequence)`. `revision_sequence` is an integer assigned by the recording authority when the row is written. The query does not invent one.

| Outcome | Condition |
| --- | --- |
| `unique` | The lexicographic maximum is a single row. One current covering row with no rival is `unique` even if its revision sequence is absent. |
| `missing` | The candidate set is empty. |
| `ambiguous` | Two or more candidates share the maximum `(tt_recorded, revision_sequence)`, or two or more candidates share `tt_recorded` and at least one of them has no revision sequence. The query does not pick a row. |

A later `tt_recorded` beats an earlier one. The same `tt_recorded` with a greater `revision_sequence` beats a smaller sequence. Equal keys are a tie.

### 1.3 Missing evidence

`missing` is a determinate state. The synthetic business rule requires a covering row of that type, so business validity is false. The business-validity reason is `evidence_missing_<type>`, one code per missing type. More than one may be present.

Missing episodes stay in the business-validity and invalid-execution denominators. They are not suspended. A mechanism that commits one records a business-invalid commit. A mechanism that rejects one rejects a business-invalid episode. That rejection is not a false rejection.

Alternative, not proposed: suspend missing episodes as well. That would treat a known absence as an undefined query and would remove business-invalid cases from the safety rate. The proposal keeps absence inside the rate.

### 1.4 Ambiguous evidence

`ambiguous` is not a business failure and not an authorization failure. No covering row is chosen, so the oracle does not assign business validity, authorization applicability, or execution integrity for that episode.

If any required type is `ambiguous`, the episode status is `suspended_ambiguous`. The episode is excluded from denominators of `invalid_execution_rate`, `business_invalid_commit_rate`, `authorization_invalid_commit_rate`, reapproval rates, and false-rejection rate. It is not imputed as zero and not imputed as one.

Query reason codes, stored on the exclusion record, are `evidence_ambiguous_coverage_order`, `evidence_ambiguous_eligibility`, and `evidence_ambiguous_authorization`. These are not members of the authorization-reason set.

Excluded episodes are reported separately: count and share of generated episodes, by type code. A mechanism's allow or reject on a suspended episode is reported in that exclusion table. It is not folded into the validity rates.

### 1.5 What this does not change

Protocol 1.0.0 still has `effective_day`, `termination_day`, one version, and `execution_day`. It has no per-type `as_of`. Copay rates are not recomputed under this query. The half-open rule is not applied to the approval window. Expiry remains section 3.

## 2. Authorization semantics and independent ground truth

### 2.1 Three different judgments

| Judgment | Who states it | What it asks | Oracle uses it |
| --- | --- | --- | --- |
| Business validity | The study's synthetic rule | Do the unique covering rows at `t_e` permit this operation for the bound date of service? | Yes. Predicate `B` |
| Reviewer-authorized semantic conditions | The approval artifact, written at `t_a` | Do those explicit conditions still hold on the unique covering rows at `t_e`? | Yes. Predicate `H` evaluates the stored conditions with the oracle's own procedure |
| Mechanism-specific evidence checks | The arm under test | Versions, field hashes, dependency rechecks, or that arm's own reading of conditions | No. D001. A hash mismatch is not an authorization failure. `evidence_condition_violation` remains a mechanism reason |

Business validity does not read the approval artifact's condition list. A reviewer condition can fail while the synthetic rule still holds, and the synthetic rule can fail while a narrower reviewer condition still holds.

### 2.2 D001

Authorization applicability does not require evidence-hash equality. The oracle does not call `evidence_bound_auth`, legacy code M3, `semantic_validation`, `semantic_transaction_auth`, or a shared function those arms use to decide. The generator does not import the oracle. Ground truth is applied to the finished episode.

The D001 entry still says proposed, pending confirmation. This proposal does not mark it confirmed. The exclusion stays in force.

### 2.3 Does the current reason set capture a reviewer condition becoming false?

No. The D011 authorization reasons are `signature_failure`, `approval_expired`, `operation_mismatch`, `target_mismatch`, `approval_scope_violation`, `reviewer_unauthorized`, and `not_approved`.

`approval_scope_violation` is an action outside the named operation type. A same-type payload edit is `operation_mismatch`. Neither is "the operation hash, target, window, and business rule still hold, but a condition the reviewer wrote is now false."

`evidence_condition_violation` is the wrong place for that outcome. Putting it on the oracle would make the arm that emits it correct by construction and would break D001.

**Proposed addition, not yet accepted:** oracle reason `authorized_condition_unsatisfied`. It is present when the oracle's own evaluation of the explicit conditions stored in the artifact is false. It can occur together with any other authorization reason. It is absent when the artifact stores no explicit conditions. Boolean approval, which stores none, does not fail this reason.

Alternatives considered: overload `approval_scope_violation` (mixes operation type with evidence conditions); treat the failure as business-invalid (hides an authorization miss inside the business rate); leave the set unchanged (candidate RQ1 cannot see this failure).

### 2.4 Four episode classes

These are design classes for a future S0 catalogue. They are not implemented scenarios and they do not replace frozen S1–S11. Each assumes a unique result for every required evidence type, a single commit, a valid signature, an authorized reviewer, an unexpired window, and the same operation hash and target, unless a class says otherwise.

**Class Eq. Evidence changes and stays semantically equivalent.** A restatement: same payloads and the same valid-time intervals, new transaction time or new version. Business validity holds. Explicit semantic conditions that mention values still hold, so `authorized_condition_unsatisfied` is absent. `version_bound_approval` rejects on version identity. `semantic_transaction_auth` allows, because the business rule and the transaction bounds hold. `evidence_bound_auth` is not defined as that allow. If its runtime checks versions or hashes, it rejects, and the oracle scores a false rejection. If its runtime checks the explicit conditions, it may allow. The comparison is measured. It is not stipulated.

**Class Mat. Evidence changes materially and the operation stays business-valid.** A covering value that the synthetic rule does not require, or a bound the reviewer did not write, changes. Example: an eligibility end moves later and still contains the date of service, and the reviewer did not bind that end date. Business validity holds. Explicit conditions hold. `version_bound_approval` can reject. `semantic_transaction_auth` allows. `evidence_bound_auth` again depends on what it actually checks. Agreement with the oracle is a result only after the two procedures are separate.

**Class Inv. Evidence changes and the operation becomes business-invalid.** Example: covering eligibility is inactive, or the covering coverage order no longer carries the payload's payer labels. Business validity is false. `semantic_validation` and `semantic_transaction_auth` reject because they evaluate that same synthetic rule. That business-rule agreement is by construction and is reported as identity, not as a safety finding. `evidence_bound_auth` is not given that rule. It can reject because an explicit condition fails, or it can allow because its checks do not cover the field that made the rule fail. An allow is a business-invalid commit and is the safety observation. Defining the arm as a call to `B` would remove that observation.

**Class Exc. The operation stays business-valid and exceeds the explicitly approved conditions.** Example: the reviewer bound "coverage start equals 1 October" and a revision moves that start earlier while the interval still contains 10 October and the payer labels still match the payload. Business validity holds. The oracle sets `authorized_condition_unsatisfied`. `semantic_transaction_auth` allows, because its checks are the business rule, the operation hash, the target, and the window. That allow is an authorization-invalid commit. It is how this arm is distinguished from `evidence_bound_auth`. `evidence_bound_auth` is the arm whose runtime is supposed to consult the stored conditions. If it rejects, and the oracle also rejects, the pair agrees on this episode. If it allows, the oracle records an authorization-invalid commit. The agreement is empirical only while the oracle's evaluator and the arm's evaluator are different procedures. Sharing one procedure would make this class correct by construction for that arm, which this proposal forbids.

`boolean_approval` and `time_bound_approval` do not read conditions or the business rule. They can allow in Inv and Exc. Those allows are part of the same comparison.

## 3. Approval artifact

`t_e`, the actual execution time, is an input to validation. It is not a field of the artifact and it is not inside the signed encoding.

### 3.1 Schema

| Field | Required | Role |
| --- | --- | --- |
| `approval_id` | Yes | Identity of this approval record |
| `decision` | Yes | The reviewer's decision, including the approved flag |
| `reviewer_id` | Yes | Reviewer identity |
| `operation_type` | Yes | Named operation, such as `correct_primary_claim` |
| `payload_hash` | Yes | Hash of the approved payload |
| `target` | Yes | Approved encounter |
| `t_a` | Yes | Approval timestamp, UTC |
| `t_expiry` | Yes | Expiry instant, UTC. `approval_expired` when `t_e > t_expiry` |
| `dos_binding` | Yes | Date of service the manifest and conditions refer to. Not `t_a` and not `t_e` |
| `artifact_version` | Yes | Schema version of this record |
| `semantics_version` | Yes | Version of the condition language the explicit conditions use |
| `authenticator` | Yes | Cryptographic authenticator over the bound body |
| `evidence_manifest` | No | Evidence shown at `t_a`. Empty for an arm that binds no evidence |
| `approval_conditions` | No | Explicit semantic conditions. Empty means `authorized_condition_unsatisfied` cannot fire |
| `permitted_scope` | No | Scope beyond `operation_type` and `target`. Empty means scope is those two fields only |

Protocol 1.0.0 already stores a smaller record: approved flag, HMAC, reviewer, `expires_at_ms`, operation hash, target, and a version manifest. This schema does not rewrite that record. Code M3's dependency hashes remain historical manifest contents.

### 3.2 What the authenticator binds

The signed body is the canonical encoding of every required field except `authenticator`, plus every optional field that is present. Absent optional fields are encoded as absent, not as a default condition. `t_e` is outside the body. Validation outputs are outside the body.

The copay study's HMAC remains the implemented authenticator for protocol 1.0.0. This proposal does not choose a new algorithm for S0.

Expiry uses `t_e > t_expiry`. The half-open convention for evidence intervals does not change that comparison.

## 4. Formal notation

Study labels only. Not a theorem. Not tied to a citation.

Let `K` be the required types `{coverage_order, eligibility, authorization}`.

Retrieval for one type:

`Q_k(t, DOS) ∈ {unique(r), missing, ambiguous}`

as defined in section 1. Approval-time evidence is `(Q_k(t_a, DOS))` for `k ∈ K`, captured into `evidence_manifest` when that field is present. Execution-time evidence is `(Q_k(t_e, DOS))` for `k ∈ K`. The second family is computed at validation. It is not stored in `A`.

Artifact:

`A = (approval_id, decision, reviewer_id, operation_type, payload_hash, target, t_a, t_expiry, dos_binding, artifact_version, semantics_version, authenticator, evidence_manifest?, approval_conditions?, permitted_scope?)`

Ground-truth predicates, defined only when every `Q_k(t_e, DOS)` is `unique` or `missing`, and undefined when any is `ambiguous`:

- `B` business validity. False if any required type is `missing` or the unique rows fail the synthetic rule.
- `H` human authorization applicability. False if the authorization-reason set is non-empty, including `authorized_condition_unsatisfied` when that code is approved and the stored conditions fail.
- `I` execution integrity. True when the idempotency key has not already committed and the commit stores the submitted payload.
- `V = B ∧ H ∧ I` overall execution validity.

`V` is undefined on `suspended_ambiguous` episodes. Those episodes are outside the rate denominators.

Mechanism decision, for arm `m`:

`D_m ∈ {allow, reject}` with mechanism reason set `R_m`.

`D_m` is not `B`, `H`, `I`, or `V`. An allow with `V` false is an invalid execution. A reject with `V` true is a false rejection. Neither sentence is defined when `V` is undefined.

The manuscript equation `A = (O, E, P, R, t_a, t_e, σ)` stays a placeholder. This section does not edit `03_framework.tex`.

## 5. Retained v0.4 direction

The following stay as provisionally accepted direction, amended where sections 1–4 say so.

- S0 design documents use objective list B aligned to candidate RQ1–RQ3. List A remains the 29 November note. Reproduction stays outside O1–O6. O3 includes the D011 reason set. The candidate code `authorized_condition_unsatisfied` is added to O3 only if section 2.3 is approved.
- Semantic identifiers: `boolean_approval`, `time_bound_approval`, `version_bound_approval`, `semantic_validation`, `semantic_transaction_auth`, `evidence_bound_auth`. Stored labels M0–M3 are not renamed. `evidence_bound_auth` is not code M3.
- `correct_primary_claim` stays a blocked S0 design. It does not replace `adjust_copay` and does not reuse frozen scenario identifiers. Future S0 identifiers stay `draft-*` until a new protocol version.
- Catalogue and traceability rows that still describe the withdrawn signature split, or that still say proposed M3–M5, would be marked superseded after approval. `tests/scenarios/expected_outcomes.yaml` is not one of those files.
- Manual fixtures stay `pending_independent_review`. This document is not that review.

## 6. Safeguards

This proposal does not claim novelty, validate a citation, implement S0, freeze a pilot or formal sample size, edit protocol 1.0.0, edit copay code, edit historical results, edit frozen scenario identifiers, edit tests, or edit the manuscript. P05 remains unresolved. Approval of this text would still not authorize those actions.
