# Supplemental primary-author approval, 4 December 2026

Shantanu Acharya approved the seven supplemental decisions below on 2026-12-04. The approval source is the explicit supplemental primary-author decision worksheet. Additional conditions entered: none.

This record does not replace D018 or `research/coauthor_review/v0.9/primary_author_approval_2026-12-04.md`. Those fourteen approvals stand. The combined primary-author register is those fourteen plus these seven, twenty-one in all.

Co-author disposition: pending. Joint disposition: pending. Protocol freeze: not authorized. Implementation authorization: not granted. No cryptographic signature, handwritten signature, or approval time of day is recorded. Diptiman Chakrabarti has not approved these decisions. The conference submission target remains 12 December 2026. P05 stays open.

The narrative specification is `research/coauthor_review/v0.9.1/s0_supplemental_preapproval_amendment_v0.9.1.md`. The workbook is `research/coauthor_review/v0.9.1/S0_Joint_Author_Approval_v0.9.1.xlsx`. Blank co-author and joint cells are unanswered.

## Decisions

| Decision ID | Subject | Disposition |
| --- | --- | --- |
| FC-01 | Complete AV-exc as an authorization-inapplicability fixture | Approved |
| GC-01 | Ground-truth reviewer-condition reason code | Approved |
| PC-01 | Fixed source-recording timestamp | Approved |
| PC-02 | Fixed early-visibility timestamp | Approved |
| PC-03 | Fixed late-visibility timestamp | Approved |
| PC-04 | Single qualifying coverage-order revision | Approved |
| PC-05 | Separate deterministic mutation fixtures | Approved |

### FC-01

AV-exc is completed as an authorization-inapplicability fixture. Business validity and authorization applicability are judged separately. The fixture does not demonstrate a previously applicable approval becoming inapplicable over time. The explicit condition is `eq coverage_order.primary_label "Aetna HDHP"`. It overrides the central BlueCross-primary condition. The workflow-visible primary remains BlueCross PPO from `cov-1`. No `cov-2` is added. The completed fields are the v0.9.1 input row. The condition language does not prohibit an authentic artifact whose stored condition is already false: the authenticator binds the condition encoding, and applicability is evaluated at the observation time.

### GC-01

Oracle reason: `authorized_condition_unsatisfied`. Mechanism reason: `evidence_condition_violation`. The oracle reason applies when an explicit, well-formed reviewer condition evaluates to false on the applicable workflow-visible evidence. The mechanism reason applies when a mechanism that performs the check rejects because that check fails. The codes are not merged. The proposed reason-table amendment is in the v0.9.1 amendment. `ground_truth_rules_v0.3.md` is not rewritten. D001 and D011 are unchanged.

### PC-01

For an initial-pilot episode whose revision indicator is 1, source recording of `cov-2` is fixed at 2026-10-11T10:05:00Z.

### PC-02

For a revised episode assigned to early visibility, workflow visibility is fixed at 2026-10-11T10:07:00Z.

### PC-03

For a revised episode assigned to late visibility, workflow visibility is fixed at 2026-10-11T10:11:00Z.

### PC-04

The initial statistical pilot uses central `cov-2` as its only qualifying coverage-order revision, with that row's business-effective interval and payer-order content. No revision-severity distribution is added.

### PC-05

Other mutation categories stay in deterministic verification fixtures. The initial statistical workload does not include irrelevant changes, equivalent restatements, missing evidence, ambiguity, expiry, invalid authenticators, or duplicate execution attempts.

The retained D018 parameters and the draw order are in `research/experimental_design/statistical_pilot_specification_v0.9.1.md`. The v0.9 stochastic window is superseded for the initial pilot only. The formal workload stays unfrozen. No generator was written.
