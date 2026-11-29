# Healthcare assumptions for the S0 design draft

Status: provisional, pending co-author reconciliation. Assumptions A1–A19 still govern the implemented copay study. `research/scenarios/domain_assumptions.md` is the earlier S0 assumption note and is kept.

## Labels and inputs

- BlueCross PPO and Aetna HDHP are illustrative names. Nothing in the draft is a statement about either organization's coverage, systems, or coordination-of-benefits practice.
- The procedure label is "outpatient knee MRI." It is not a claim that a particular procedure code was used.
- Deductible 120000 cents and payer payment 0 cents are recorded inputs of the initial synthetic adjudication. No rule in this draft calculates them or a corrected patient liability.
- The year of October 1 and October 10 is unspecified. Both dates are in the same year.
- Every person and identifier is synthetic. No protected health information and no real claim file is used.

## Simplifications

- One encounter, one service date, one correction operation, one human approval.
- The coverage order is an ordered pair of labels plus a VT interval.
- Authorization is a status and a VT interval tied to the procedure label.
- The billing hold contributes an administrative note. That note is not a dependency of `correct_primary_claim`.
- Secondary adjudication and ledger posting are out of scope.
- The proposer and the reviewer, if later simulated, stay deterministic functions. No LLM is part of the design.
- Business validity, human authorization applicability, and execution integrity are three labels. Evidence-hash equality is not authorization applicability, pending any co-author revision of D001.

## What these assumptions do not support

They do not support a claim about real insurer operations, patient collections, or clinical appropriateness. They do not support a novelty claim. The literature matrix has no verified passage.
