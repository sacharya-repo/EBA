# Independent fixture review, S0 v0.9

Reviewer copy for Diptiman Chakrabarti. Submission target: 12 December 2026.

The workbook is `S0_Additional_Fixture_Review_v0.9.xlsx`. It contains fixture inputs, the normative rules, and blank judgment cells. It does not contain an answer key. Complete the blank judgment sheet from the inputs and the rules before any later comparison with a separate expected-outcome file. No expected-outcome file is in this package.

## What this review is

This is an input-based derivation of the nine additional fixtures. RF-01 and RF-02 come first. They are the implementation-blocking fixtures. RF-03 through RF-09 are confidence checks.

The earlier central paired-fixture review was an input-based consistency review. It was not blinded independent validation. This package does not convert that review into blinded validation.

A completed judgment sheet is not joint approval of the protocol, not a protocol freeze, and not authorization to implement.

## How to fill the judgment sheet

Use `true`, `false`, or `undefined`.

Write `undefined` only when the normative rules assign no value: an ambiguous tie for `B` and `H`, `P` when permission-time `B` or `H` is undefined, and `I` or `V` when the inputs do not state a durable commit.

When a rule needs a fact the row does not state, and the note does not import that fact, leave the judgment blank and name the missing fact under reasoning and assumptions. Do not borrow a row from the central-pair sheet unless the fixture note explicitly incorporates the central rows. Do not borrow one additional fixture to complete another unless the note says to.

`I` and `V` are conditional on the durable commits the inputs state. If the inputs state more than one durable commit, record each attempt in the conditional cells and in the reasoning. A rejected attempt that does not commit has undefined `I`.

Horizon cells: complete them when the inputs determine the visible state at the stated horizon time. Otherwise leave them blank and say why. Do not use the horizon to change the permission or commit-boundary judgments.

Applicable outcome categories: name a category from the normative rules only when the inputs support it. Otherwise leave the cell blank.

Reasoning and assumptions: use your own words. Record any rule conflict you had to resolve, especially if you treat the condition rule, expiry, or authenticator failure differently from the decision-package list.

Initials and review date: fill them when you are willing to sign the row. They are blank in this copy. Leaving them blank means the row is not signed.

## Files in this package

- `S0_Additional_Fixture_Review_v0.9.xlsx`
- `independent_fixture_review_instructions.md`
- `reviewer_normative_rules.md`
- `central_pair_inputs_only.csv`

The central-pair file and the workbook sheet of the same inputs omit outcome columns. Use them only where a fixture note explicitly incorporates the central rows. Where both central episodes are shown, the listed fields match except the successor’s workflow visibility time. A timestamp stated on an additional fixture controls that fixture.

## Return

Return the completed judgment sheet. Do not add an expected-outcome sheet to this workbook.
