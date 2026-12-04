# S0 fixture review guide v0.8

For Diptiman. Date: 3 December 2026. The review target is 4 December 2026. The submission target remains 12 December 2026.

Workbook: `research/coauthor_review/S0_Fixture_Validation_v0.8.xlsx`. This guide does not change the protocol. P05 stays open. Nothing in the workbook is pre-approved.

## Minimum review

1. Read the Review Guide sheet.
2. Read Central Paired Fixture. Confirm that workflow visibility time is the only intended difference between the two episodes.
3. Fill Independent Oracle Review for both episodes before opening Primary Author Reference. Use Confirmed, Partial, Contradicted, or Pending. Write the rationale in your own words.
4. Open Primary Author Reference and compare. A difference is a required correction, not a silent edit.
5. On Additional Critical Fixtures, judge only what the source column states. Where the sheet says unresolved, leave the judgment unresolved or mark Pending. Do not supply a true or false that the source did not state.
6. On Joint Decisions, record a co-author decision for J08-01 through J08-07. J08-01 through J08-05 block implementation of this fixture and pilot. J08-06 and J08-07 restrict manuscript claims. They do not block review of the seven arms.
7. Complete Sign-off last. Leave it blank until the sheets above are done.

## Rules that bind the labels

`B` is business validity on the workflow-visible state at the named time. `H` is authorization applicability at that time. A false business result does not by itself make `H` false. `P = B AND H` at permission, using only evidence visible then. `I` exists only for a durable commit and is undefined otherwise. A bad signature is an authorization failure. It is not an integrity failure. Hash equality is not an authorization reason.

A source row recorded at 10:05 is not in the workflow view at 10:06 or at 10:09 unless its visibility time is at or before that instant.

Retrospective business invalidity is a durable commit with `B` true at the commit boundary and `B` false at the horizon. Hindsight-only invalidity also requires `V` true at the boundary. Detectable invalid commit remains a durable commit with `V` false. Do not use the horizon to change the permission or commit-boundary labels.

Commit-time prevention is a validation-control rejection after an allow. It is not every missing commit. S0 does not include unrelated technical failures. False rejection and integrity failure stay separate.

## Assumptions to confirm

The central fixture now states eligibility, authorization, the secondary label, the reviewer, the authenticator, and expiry. Any field listed in `fields_marked_synthetic_assumption_for_review` is a proposal, not an approved fact. Confirm or correct those proposals. They do not differ between the episodes.

Eligibility missing, an ambiguous coverage-order tie, a duplicate commit, and the business-valid authorization-invalid case are proposed readiness cases. Their timed labels are incomplete. Do not treat them as approved outcomes. J08-01 through J08-07 are recommended by a technical review and are not jointly approved.
