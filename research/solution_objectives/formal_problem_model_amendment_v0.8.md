# Proposed amendment to the formal problem model

Date: 3 December 2026. Status: proposed, pending joint approval. This file does not replace `formal_problem_model.md`.

The sketch’s closed interval `vt_from <= DOS <= vt_to` remains in that file. D011 already selected the half-open interval for design documents. This amendment does not reopen that decision. S0 queries use `vt_from <= service date < vt_to`.

The sketch’s single system-recorded time is split, for S0 only, into source recording time and workflow visibility time, as defined in `bitemporal_evidence_model_amendment_v0.8.md`. Human approval time, permission decision time, the scheduled commit boundary, and the retrospective horizon are query instants. They are not fields of an evidence row.

`B`, `H`, and `I` keep the meanings in protocol draft v0.7 and amendment v0.8. `P = B ∧ H` at permission time. `V = B ∧ H ∧ I` only when a durable commit exists. Hash equality is not `H`. D001 stands.
