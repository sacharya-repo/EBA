# Assumptions, fairness, variables, and threats

Status: provisional, pending researcher approval. Protocol 1.0.0 is not frozen again and is not replaced. `research/assumptions.md` and `research/threats_to_validity.md` remain the notes for the implemented study.

## Assumptions

- S0 is the healthcare use case. Data are synthetic. BlueCross PPO and Aetna HDHP are illustrative labels.
- The four times stay distinct: business-effective time, system-recorded time, human approval time, and execution time. The date of service is October 10 on the business-effective axis.
- One correction operation, `correct_primary_claim`. Secondary adjudication and a ledger are out of scope.
- A1–A19 still govern the copay simulator. This draft does not repeal them.
- Literature row checks do not establish a gap. C01–C08 and P01–P06 are `Pending`.

## Comparison fairness

- Every mechanism receives the same seeded episode. The generator does not import `approval_mechanisms` or `ground_truth`.
- Code M0, M1, and M2 keep the checks they have. Checks are not removed to favor proposed M5.
- Proposed M3 and M4, if built, are the only arms that evaluate the synthetic business rule. Their agreement with business validity is by construction and is reported as such.
- Ground truth does not import the proposed M5 dependency predicate.
- Result files keep code IDs. Proposed IDs are not written back into `results/raw/`.
- Draft scenario numbers stay prefixed `draft-S`. They are not merged into the frozen S1–S11 contract.

## Experimental variables

| Variable | Status |
| --- | --- |
| Evidence-change class | The classes in `scenario_catalogue.csv` |
| Mechanism | Code M0–M3 today. Proposed M0–M5 only after a protocol version |
| Approval window and execution delay | Separate from the date of service. Grid unset |
| Volatility, seeds, transaction count, seed salt | Unset in `workload_parameters.yaml`. The frozen standard grid is not reused as an S0 target |
| Business-valid versus authorization-applicable versus integrity | Labels specified, not yet separate columns |

No success threshold is attached to any variable.

## Threats

- Pending claim verdicts can be mistaken for a finished literature gap. v0.3 is a candidate.
- Two mechanism vocabularies are now in the repository. Using proposed M3 to mean code M3 would mix semantic validation with dependency hashes.
- A contradicted locator (E06, E10) cited as support would repeat an error the reviewer marked.
- M3 and M4 in the proposed vocabulary can look empirically perfect on business validity because they implement the rule.
- One synthetic encounter does not represent payer operations.
- Overlapping valid-time rows have no tie break, so some episodes are unspecified.
- The signature split is unresolved. Counting it both ways would double-count integrity failures.
