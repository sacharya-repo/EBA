# Temporal concepts for problem identification

DSRM Activity 1 working notes, 28 November 2026. These are study vocabulary for the S0 scenario. They are not manuscript prose, not experimental results, and not attributions to the unread items in Zotero.

`research/scenarios/bitemporal_evidence.md` remains the proposal note. This file does not replace it. Protocol 1.0.0 is unchanged.

## Working vocabulary

The names below are the labels this activity uses so the scenario can be discussed. They have not been checked against a source that has been read. `claim_evidence_matrix.csv` lists publication identifiers and no supporting passages. Do not treat this section as a definition taken from those publications.

- Valid time is the time a fact applies in the situation being modeled. In S0 this is the business-effective interval of a coverage, eligibility, or authorization fact. October 1 is the start of the revised primary-payer designation. October 10 falls inside that interval.
- Transaction time is the time the provider system records or supersedes a fact. The initial bill and the later designation are two transaction-time events. The later recording does not move the October 10 service date.
- A bitemporal record keeps both axes. The same service date can be covered by different facts at different transaction times. Both recordings can remain stored.
- Date of service is the clinical date of the encounter, October 10. It is a point used to choose which valid-time interval applies. It is not the transaction time of a bill, and it is not the time a person approves a correction.
- Approval time is the instant a human approves `correct_primary_claim`. In the implemented simulator this instant is on the approval clock in milliseconds. It is after the revised designation has been recorded. It is not a coverage effective date.
- Execution time is the instant the approved correction would be released. The implemented simulator schedules it `transaction_delay_ms` after approval and tests expiry against `expires_at_ms`. Assumption A6 already says that this delay does not move `execution_day`. Execution time is not the date of service.

Valid time and transaction time describe evidence rows. Date of service selects which row is the covering fact. Approval time and execution time describe the human approval episode. Those two pairs are not interchangeable.

## What remains unchecked

No citation key is stored in the Zotero library. Better BibTeX is installed and its cite-key format preference is `auth.lower + shorttitle(3, 3) + year`. No item `extra` field contains a citation key, and `manuscript/references.bib` has no entries. This activity did not generate keys.

Bibliographic identifiers for the in-scope Zotero items are in `zotero_import_log.md`. The claim matrix repeats the publication title only. Research assertions, supporting evidence, and researcher interpretations are empty. Verification status is `unverified`.

A title or a collection name is not evidence about what a publication claims. No research gap is stated in these notes.
