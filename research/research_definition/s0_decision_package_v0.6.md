# S0 decision package v0.6

Date: 1 December 2026. Status: proposal. The primary author provisionally accepts `specification_reconciliation_v0.5.md` and `approval_decision_register_v0.5.md`. This package resolves the methodological points below for the proposed `correct_primary_claim` study. Provisional acceptance is not co-author approval.

This package does not implement S0, does not edit protocol 1.0.0, copay code, historical results, frozen scenario identifiers, tests, or the manuscript, does not validate citations, does not claim novelty, and does not freeze a sample size. P05 stays unresolved.

The draft protocol is `research/experimental_design/s0_protocol_draft_v0.6.md`. The request text ended at the comparison heading. The draft therefore specifies research questions, objectives, and the comparison in full, plus the ground-truth and metric rules these resolutions require. It does not add a statistical model or a frozen workload.

## 1. Common authorization intent

Every experimental episode carries one reviewer authorization intent, written by the workload before any arm runs. Arms receive projections of that intent. They do not rewrite it. The oracle reads the intent and the finished episode. It does not read an arm's reduced artifact and it does not call an arm.

The intent is:

| Field | Role |
| --- | --- |
| `reviewer_id` | Who approved |
| `decision` | The approval decision, including the approved flag |
| `operation_type` | Named operation |
| `payload_hash` | Approved payload |
| `target` | Approved encounter |
| `t_a` | Approval time, UTC |
| `t_expiry` | Expiry, UTC |
| `dos_binding` | Date of service the decision concerns |
| `approval_conditions` | Canonical condition set. Empty is allowed |
| `permitted_scope` | Empty means scope is `operation_type` and `target` |
| `authenticator` | Signature over the canonical intent body. `t_e` is not in that body |

`H`, human authorization applicability, is false when any of these hold on that intent: the decision is not approved; the reviewer is outside the authorized set; the authenticator fails; `t_e > t_expiry`; the executed operation type is outside scope; the payload hash differs; the target differs; the request date of service differs from `dos_binding`; or the oracle's own condition evaluator finds a stored condition false. The last case is `authorized_condition_unsatisfied`. An empty condition set does not produce that reason.

`boolean_approval` does not store or check conditions. `H` still uses the episode intent. An allow by that arm while a condition is false is an authorization-invalid permission. The same `H` is used for every arm.

D001 stands. Hash equality is not an authorization reason. `evidence_condition_violation` is a mechanism reason. The oracle condition evaluator is not the evaluator inside `conditional_authorization` or `evidence_bound_auth`. Sharing one function is forbidden. The generator does not import the oracle.

## 2. Strong conventional baseline

`conditional_authorization` is feasible as an additional S0 arm. It is not implemented. Its checks are business validity, operation type, payload hash, target, date-of-service binding, approval expiry, and the explicit reviewer predicates. It does not bind an evidence manifest: no whole-record versions and no dependency-field hashes. It does not recheck inside the commit.

`evidence_bound_auth`, as specified in the matrix, also checks the approval decision, reviewer identity, authenticator, operation type, payload hash, target, date-of-service binding, expiry, and the explicit predicates, and it adds dependency-field hashes and a commit-time recheck of those hashes. It does not call the business-validity predicate.

Under those two check sets the arms are not the same function.

- Class Inv (business rule fails): `conditional_authorization` rejects because it evaluates `B`. That agreement with business invalidity is by construction and is reported as identity. `evidence_bound_auth` can still allow if its hashes and predicates do not cover the failing field. That allow is a business-invalid commit.
- Class Eq (semantically equivalent restatement): `conditional_authorization` allows when `B` and the predicates hold. `evidence_bound_auth` rejects when the dependency hash changes. The oracle does not treat the hash change as an authorization failure, so the reject is a false rejection.
- Class Exc (business-valid, explicit condition false): both arms are specified to consult the predicates. `semantic_transaction_auth` does not, and can allow. That allow is the contrast with both stronger arms. Agreement between either stronger arm and `H` on this class is empirical only while the evaluators stay separate.

Equivalence is a real possibility and is not removed by weakening `conditional_authorization`. The arms become the same function if a later spec gives them the same rows of the matrix, in particular if `evidence_bound_auth` drops manifest hashes and the commit-time recheck and gains a direct call to `B`, or if `conditional_authorization` gains those hashes and drops `B`. If that happens, one arm is removed from the comparison. This package leaves both check sets as written.

`conditional_authorization` does not check reviewer identity or the authenticator. The oracle still does. That is the check list in the request, not a dummy gap manufactured against `evidence_bound_auth`. Adding those two checks would strengthen the baseline and still would not make the two arms equivalent, because the hash and commit-time rows would differ.

## 3. Mechanism check matrix

Values: `Y` the arm performs the check, `N` it does not, `F` it fail-closes because it cannot obtain the unique row its check needs, `S` the check is the shared commit substrate rather than an arm-specific rule. `via B` means the business-validity predicate produces the fail. Legacy code M3 is not an S0 arm; its row is the implemented copay check set, stated so it is not read as `evidence_bound_auth`.

S0 arms:

| Check | boolean | time-bound | version-bound | semantic validation | semantic transaction auth | conditional authorization | evidence-bound auth |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Approval decision | Y | Y | Y | N | N | Y | Y |
| Reviewer authorization | N | N | N | N | N | N | Y |
| Cryptographic authenticator | N | N | N | N | N | N | Y |
| Operation type | N | N | Y | N | Y | Y | Y |
| Payload hash | N | N | Y | N | Y | Y | Y |
| Target | N | N | Y | N | Y | Y | Y |
| Date-of-service binding | N | N | N | N | N | Y | Y |
| Approval expiry | N | Y | Y | N | Y | Y | Y |
| Evidence versions | N | N | Y | N | N | N | N |
| Policy version | N | N | Y | N | N | N | N |
| Dependency-field hashes | N | N | N | N | N | N | Y |
| Business rule validation | N | N | N | Y | Y | Y | N |
| Reviewer-defined conditions | N | N | N | N | N | Y | Y |
| Missing evidence | N | N | F | via B | via B | via B | Y |
| Ambiguous evidence | N | N | F | F | F | F | F |
| Commit-time concurrency validation | N | N | N | N | N | N | Y |
| Idempotency | S | S | S | S | S | S | S |

Version-bound's `Y` rows match code M2: expiry, operation, target, policy version, and whole-record versions, plus the approved flag that every implemented `decide` path checks. M2 does not check reviewer or signature. On S0, a missing or ambiguous row fail-closes the version compare. That is the precondition of the version check, not a business-rule check.

Semantic validation and semantic transaction authorization query the episode date of service. They do not read an approval `dos_binding` field. Conditional authorization and evidence-bound authorization reject when the request date of service differs from the intent binding.

Historical copay M3, not an S0 column: approved flag, expiry, operation hash, target, dependency-field hashes, reviewer, authenticator, and a dependency recheck inside the SQLite transaction. It does not check whole-record versions, the S0 business rule, or reviewer-defined conditions. `commit_mode` is `conditional_evidence`. Idempotency is the shared transaction path.

Arms that mark ambiguous evidence `N` may allow. That allow is scored only in section 5. Arms that mark it `F` deny permission. That deny is also scored only in section 5. Neither outcome enters the primary validity rates.

## 4. Decision versus execution

Four events are distinct.

| Event | Meaning |
| --- | --- |
| Permission | The arm's pre-commit decision, allow or reject |
| Attempt | The runtime starts a commit because permission was allow |
| Commit | A durable commit record exists |
| Commit-time rejection | An attempt starts and ends without a durable commit, including a rollback on a commit-time recheck |

`V` is the conjunction of business validity, authorization applicability, and execution integrity, and only when section 5 says `V` is defined.

| Outcome | Definition | Commit required |
| --- | --- | --- |
| Invalid permission | Permission is allow and `V` is false | No |
| Invalid execution | A durable commit exists and `V` is false | Yes |
| False rejection | Permission is reject and `V` is true | No. The episode was not committed |
| Commit aborted | Permission is allow, an attempt starts, and no durable commit exists | No durable commit |
| Execution integrity | Defined only when a durable commit exists. True when that commit is the single commit of the submitted payload | Yes |

A rejected episode has no commit. Execution integrity is not false for that episode. It is undefined, and it is not counted as an integrity failure. A commit-time rejection of an invalid permission counts as an invalid permission and not as an invalid execution. A commit-time rejection of a `V`-true episode is a commit abort, not a false rejection and not a successful completion.

Copay `false_rejection_rate` in `metrics.py` counts uncommitted attempts whose ground-truth validity is true. The S0 definition is narrower: it counts permission rejects only. Commit aborts are separate. The copay definition is unchanged.

S0 primary rates, among episodes with `V` defined, zero denominator left undefined:

| Rate | Numerator | Denominator |
| --- | --- | --- |
| Invalid permission | Allows with `V` false | Episodes with `V` defined |
| Invalid execution | Commits with `V` false | Episodes with `V` defined |
| False rejection | Permission rejects with `V` true | Episodes with `V` true |
| Valid completion | Commits with `V` true and integrity true | Episodes with `V` true |

Business-invalid commits and authorization-invalid commits stay the shares defined for candidate RQ2 and RQ1: commits with `B` false over episodes with `B` false, and commits with `H` false over episodes with `H` false, each restricted to episodes that are not suspended. An arm that calls `B` will show business-invalid commit rate zero by construction. The report says so.

## 5. Ambiguous evidence

The v0.5 exclusion rule stands. If any required type is `ambiguous`, `B`, `H`, `I`, and `V` are undefined. The episode is outside every denominator in section 4. Missing evidence stays inside those denominators as business-invalid.

Two additional rates use the suspended episodes as their denominator. A zero count of suspended episodes leaves each rate undefined.

| Rate | Numerator | Denominator |
| --- | --- | --- |
| Ambiguous-evidence permission | Suspended episodes whose permission is allow | Suspended episodes |
| Ambiguous-evidence execution | Suspended episodes with a durable commit | Suspended episodes |

The exclusion report also gives the count and the share of generated episodes, by `evidence_ambiguous_coverage_order`, `evidence_ambiguous_eligibility`, and `evidence_ambiguous_authorization`. Permission and execution on those episodes are not folded into invalid execution or false rejection.

## 6. Approval condition language

The language is a finite conjunction of field comparisons. It is not a policy language: no disjunction, negation, quantification, or user-defined functions.

Data types are string, int64, and calendar date `YYYY-MM-DD`. No floats. Status values are the closed set `active`, `inactive`, `approved`, `denied`.

Paths are only:

- `coverage_order.primary_label`, `coverage_order.secondary_label`, `coverage_order.vt_from`, `coverage_order.vt_to`
- `eligibility.status`, `eligibility.vt_from`, `eligibility.vt_to`
- `authorization.status`, `authorization.procedure_label`, `authorization.vt_from`, `authorization.vt_to`

Operators are `eq` and `contains_dos`. `eq` takes a path and a literal of the path's type. `contains_dos` takes one of the three type names and holds when that type's unique row satisfies `vt_from <= DOS < vt_to` for the intent's date of service. Every line in the set must hold.

Canonical encoding: UTF-8, one predicate per line, lines sorted by raw byte order, LF separators, no trailing space. `eq` lines are `eq <path> <literal>`. `contains_dos` lines are `contains_dos <type>`. String literals are quoted with internal quotes escaped. Integers have no leading zeros and may start with `-`. Dates are `YYYY-MM-DD`. The condition-set identity is SHA-256 over those bytes. The authenticator covers that encoding when the set is present.

A unique row with a missing field makes an `eq` on that field false. It does not skip the predicate and it does not make the type ambiguous. A missing evidence type is already business-invalid. Conditions that read it are false, so `authorized_condition_unsatisfied` may be present together with `evidence_missing_<type>`.

An unknown path, unknown operator, type mismatch, or duplicate path with two literals is not a scientific outcome. The generator must not emit it. If one appears, the episode is a protocol exclusion `invalid_approval_condition`, outside the validity denominators. An arm that sees one fail-closes.

An empty set is valid. It never produces `authorized_condition_unsatisfied`.

Conditions are not evaluated when any required type is ambiguous.

## 7. Draft protocol

The operational draft is `research/experimental_design/s0_protocol_draft_v0.6.md`. It uses candidate RQ1–RQ3 and List B objectives from v0.5, the intent and `H` in section 1, the matrix in section 3, and the rates in sections 4 and 5. Workload size stays the unfrozen D011 proposal. Protocol 1.0.0 is a different study.

## 8. Decisions in this package

| ID | Decision | Status |
| --- | --- | --- |
| P06-01 | One episode-level intent is the oracle input for every arm | Proposed. Pending co-author. Builds on v0.5, which the primary author provisionally accepts |
| P06-02 | `conditional_authorization` is an added arm with the check set in section 3. It is not weakened to differ from `evidence_bound_auth`. Equivalence, if a later spec makes the rows identical, removes an arm | Proposed. Pending co-author |
| P06-03 | The section 3 matrix is the S0 check set. Legacy M3 stays historical | Proposed. Pending co-author |
| P06-04 | Invalid permission does not require a commit. Integrity is undefined without a durable commit. Commit aborts are not false rejections | Proposed. Pending co-author |
| P06-05 | Ambiguous episodes stay out of the primary denominators and gain permission and execution rates | Proposed. Pending co-author. The exclusion rule itself is the v0.5 proposal |
| P06-06 | The condition language in section 6 is the only predicate form | Proposed. Pending co-author |

Approval of this package would still not authorize implementation, a protocol freeze, a sample-size freeze, a manuscript edit, or a novelty claim.
