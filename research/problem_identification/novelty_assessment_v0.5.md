# Novelty assessment v0.5

Date: 3 December 2026. Status: targeted reassessment. Not a novelty finding. Not manuscript prose. P05 stays unresolved. Protocol draft v0.7 is not replaced.

Workbook: `/Users/shantanuacharya/OneDrive/my articles/In Progress/ICEPCI-2027/Healthcare_Approval_Novelty_References_v2.xlsx`. SHA-256 `436c22122d51aaa39fdee30b727b4193def2dd3b5cd7662d5ab471237b9990c9`. Size 57,008 bytes. The new sheets are A02 and A03 review, Gap v0.4 crosswalk, and Healthcare literature. The file was not copied into the repository. No citation key was created.

## Evidence levels

Verified full text, for this reassessment, means the arXiv HTML of A02 and A03 was read on 2 December 2026 and the co-author’s 2 December sheet cites the same sections. New counts in that sheet, including the artifact-replay fraction, are the co-author’s full-text review and were not recounted here.

Abstract-level means an abstract, a slide deck, or an indexed record, not the proceedings or journal text. Official guidance and specifications are the co-author’s labels on the Healthcare literature sheet. Those documents were not reopened here. Candidate interpretation means the sheet’s own synthesis, including HC16.

## A02 and A03

The co-author’s sheet agrees with the earlier reading. Deng et al. specify a versioned decision with execution conditions. In the Agno reserve case, approved transfers still execute after the condition fails. The inspected workloads do not show a newly recorded fact revising the state that applied to an earlier business date. Both records were preprints on 2 December 2026. A journal or proceedings version was not established in that sheet.

Guarded Commits specifies commit-time checks and canonical reuse. The co-author’s sheet finds no explicit valid-time model. A ledger prefix is an as-of boundary for recorded workflow decisions. It is not a business-effective date and not proof that the latest payer evidence was visible at dispatch. A date-of-service projection could be placed in a canonical key or a verifier. The v1 paper does not supply that retrieval, and the evaluated workloads are pull requests, translation, and writing suggestions. The sheet’s novelty judgment is a domain specification and a comparative evaluation when equally informed implementations agree. That judgment is a candidate interpretation of the paper’s limitations section. It is not a finding that the healthcare comparison has been published.

## G04-10 — Gal and Atluri (2000)

The crosswalk cites Avigdor Gal and Vijayalakshmi Atluri, “An authorization model for temporal data,” ACM CCS 2000. The ACM DL record confirms that title, those authors, CCS ’00, pages 144–153, and publication on 1 November 2000. The fetched DL page did not include the abstract body.

A slide deck titled with the same paper, retrieved from a Semantic Scholar PDF URL, presents transaction time, valid time, and request time, and an authorization formula over those times. That deck is not the proceedings paper. The co-author’s cell says the institutional abstract supports authorization predicates over valid time and transaction time, and that enforcement and revision semantics still need full-text review.

Classification: abstract-level prior art, plus an unread proceedings paper and a slide deck that is not a substitute for it. The paper is prior art for authorization predicates over temporal dimensions. It is not a reviewed specification of continuing human approval for a retroactive primary-payer correction. A later TDAM system description, including the ICDE 2002 abstract that names data validity, capture time, and replication time, is a different publication and was not the G04-10 citation. It was not reviewed as full text.

Cite this paper in the manuscript only after the CCS full text is read. Until then it narrows the general claim that authorization over valid time and transaction time is new. It does not close P05.

## Healthcare literature sheet

The co-author labels CMS claims-processing and coordination-of-benefits pages, the PERM review, and the NAIC model regulation as official guidance or a verified model text. Those labels support separate clocks for service date, entitlement or effective date, recording or accretion, and notification, and they support date-of-service checks as operational claims work. They do not establish commercial payer order for this fixture, and they do not measure whether an earlier human approval remains applicable.

HC08, Kouramajian and Fowler 1994, is marked as a proceedings abstract. It is abstract-level healthcare prior art for a medical database with valid time and transaction time. HC12–HC15 are the co-author’s section checks of healthcare-agent and claims papers. HC16 is a candidate synthesis: no source in that focused review evaluates continued human approval for the same retroactive primary-payer correction under matched check sets. HC16 does not close P05. The sheet says the literature gap remains open.

G04-12 and G04-13 name streaming conformance and state-grounded conditioning as adjacent work. They are not added to the S0 comparison.

## Claim classification

The co-author note `research/coauthor_review/novelty_v2/healthcare_literature_review.md`, signed Diptiman, is the prose review of the same workbook. Q1–Q4 in that workbook are the document-level findings already read with the v2 file. They are not reclassified as full-text checks beyond the review depths in `prior_art_overlap_matrix_v0.5.csv`.

| Claim | Class |
| --- | --- |
| Evidence-bound human approval is independently novel | Withdrawn. Countered as a general mechanism. |
| Continuous authorization is independently novel | Withdrawn. Established prior art in the Q1 and Q2 rows. |
| Temporal authorization is independently novel | Withdrawn. Established at abstract level by Gal and Atluri 2000, and by the Q1 rows. |
| Bitemporal data management is independently novel | Withdrawn. Established for database semantics. Healthcare use is abstract-level in Kouramajian and Fowler 1994. |
| Dependency-aware validation is independently novel | Withdrawn. Established as semantic validation in the H07 row, which was not re-read here. |
| Selective reapproval is independently novel | Withdrawn. Narrowed by that semantic-validation row and by Guarded Commits reuse. |
| Transactional human approval is independently novel | Withdrawn. Established in the A03 full text. |
| Approval reuse by context equivalence is independently novel | Withdrawn. Established in the A03 full text. |
| Retroactive eligibility, date-of-service checks, and coordination of benefits matter in healthcare | Established as official guidance in the co-author’s labels. Not a novelty claim. |
| Service date, source recording, and notification are different clocks | Established as official guidance for Medicare. The commercial fixture does not inherit payer order from it. |
| FHIR Provenance separates occurred from recorded | Established as a specification. It does not define workflow visibility. |
| CHI-Bench and ClaimPilot evaluate this approval question | Insufficient. Adjacent healthcare-agent and claims work. They do not close P05. |
| A recorded approval remains applicable when a retroactive primary-payer revision becomes visible | Candidate contribution requiring validation. |
| Visibility before versus after the commit boundary changes detectable and hindsight errors | Empirical hypothesis. No result exists. |
| The study is superior to Guarded Commits or to a fully hardened conditional authorizer | Insufficient evidence. The claim is withdrawn. |
| No identical study in this review proves the gap | Insufficient evidence. P05 stays open. |

## Relation to gap v0.5

Gap v0.5 remains the candidate. The amendment in `s0_protocol_amendment_v0.8.md` specifies the visibility boundary the crosswalk asked for: known-as-of labels use workflow-visible evidence, and a source record that the workflow has not yet received is not visible. Gal and Atluri, Guarded Commits, and Deng et al. are reasons the contribution stays a domain specification and a paired evaluation. No superiority is assumed. Novelty is not asserted.
