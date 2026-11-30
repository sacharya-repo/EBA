# Proposed comparison mechanisms

Status: provisional, pending co-author reconciliation. These names extend the implemented M0–M3 vocabulary. They do not change `approval_mechanisms.py`. No mechanism here is claimed to be new.

Later numbering: `mechanism_migration_v0.3.md` uses a different M3, M4, and M5. This file is kept as the 29 November draft. Do not rename historical results to match either table until a protocol version is approved.

The implemented flags are the comparison the copay study already runs. The S0 draft asks the co-authors whether to keep those flags and add one baseline.

| ID | Candidate role | Checks at execution | Relation to a semantics candidate |
| --- | --- | --- | --- |
| M0 | Conventional approval | Stored approved flag only | No evidence bound and no transaction bound |
| M1 | Time-bound approval | Flag and approval window | Bounded delegation restricted to the clock |
| M2 | Snapshot-bound approval | Expiry, operation hash, target, and captured row versions | Snapshot-bound, plus conventional transaction-specific authorization |
| M3 | Predicate-bound approval | Expiry, operation hash, target, reviewer, signature, and dependency values captured at t_a, rechecked inside the commit | Predicate-bound. Not the synthetic business rule |
| M4 | Strong semantic-validation baseline | Conventional transaction-specific authorization, plus the synthetic business rule on `as_of(t_e, DOS)` | Semantic validation. Not a proposed EBA mechanism |

M2's transaction-specific part is the conventional bound: the execution must carry the approved operation hash and the approved target. That bound does not read the coverage order. It is included so a later comparison can show what transaction binding alone does, which is already how implemented M2 treats the operation hash.

M3 remains the candidate that compares dependency values. This note does not specify a final EBA mechanism and does not add code for one.

M4 re-evaluates the same synthetic rule ground truth uses for business validity, and it checks operation, target, reviewer, signature, and expiry. Where M4 rejects because the business rule fails, agreement with business validity is by construction. That agreement is not a result. Where M4 rejects because the human act fails, the comparison with M0–M3 is empirical only after an approved implementation is run. M4 is not ground truth. Ground truth still labels episodes on which M4 is not the mechanism under test.

## What not to weaken

M0 and M1 are not given evidence checks they do not claim. M2 is not told to ignore version changes. M4 is not used as the definition of authorization applicability. Evidence-hash match stays out of authorization applicability until the co-authors revise D001.

## Ablations

The implemented ablations `AB_EXPIRY`, `AB_OPERATION`, `AB_VERSION`, `AB_FIELD`, `AB_ATOMIC`, and `AB_NO_ATOMIC` stay available for a later S0 profile. They are not retuned here.
