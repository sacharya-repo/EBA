# Threats to validity for the S0 design draft

Status: provisional, pending co-author reconciliation. The implemented-study list remains `research/threats_to_validity.md`. This file adds threats that belong to the draft itself. It does not retire the earlier list.

## Construct

- Three labels are proposed where the code currently uses two. Until that split is reconciled, a discussion of "authorization" can mean different things in the draft and in `ground_truth.py`.
- M4 shares the business rule with ground truth. A low business-invalid commit rate for M4 does not validate the rule. It restates it.
- Snapshot identity and content identity are different snapshot-bound semantics. Leaving the choice open means two readers can score draft-S9 differently.
- `as_of` has no tie break yet. Episodes with overlapping VT intervals are unspecified.

## Internal

- Draft scenario numbers collide with protocol 1.0.0. An analysis that joins on `scenario_id` without the `draft-` prefix would mix copay episodes with coverage-order episodes.
- Reusing the frozen seed salt would make checksums look comparable across protocols when the workloads differ. The draft leaves the salt unset for that reason.
- A generator that imported M3's predicate would no longer be independent of the candidate mechanism. The unit-test list treats that import as a failure.

## External

- One synthetic encounter, illustrative payer labels, and a toy covering rule do not represent a payer's coordination-of-benefits operation or a provider's ledger.
- The $1,200 deductible is an input. A reader can mistake it for a computed patient liability. Figures must keep the input label.
- No protected health information is in the design. Adding any real claim file would leave this threat model.

## Conclusion and literature

- No verified passage supports a gap statement. Activity 1 left the claim matrix empty of assertions. This draft must not be cited as evidence that the comparison is absent from the literature.
- Descriptive intervals, if copied later, are not significance claims. A17 and A18 already say that for the copay study.
