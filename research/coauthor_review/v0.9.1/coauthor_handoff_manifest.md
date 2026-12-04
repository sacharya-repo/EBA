# Co-author handoff manifest, S0 v0.9.1

Date: 4 December 2026. Primary-author approval of twenty-one decisions is recorded in D018 and D019. Co-author disposition: pending. Joint disposition: pending. Implementation decision: no-go.

Do not zip this directory as a package. The two zip files below are the current handoff packages. Author-only files in this directory stay here. The v0.9 zip files were not rebuilt and are not the current reviewer input.

Both archives were extracted and opened. Member hashes match the manifests inside the archives. Package A contains the reviewer workbook, the reviewer instructions, the normative rules, the reviewer input CSV, and the central-pair input CSV. Package B contains the twenty-one-row decision register. Judgment cells in Package A are blank. Co-author, joint, and sign-off cells in Package B are blank.

## Package A — send first

`dist/S0_v0.9.1_Independent_Fixture_Review.zip`

- Bytes: 27737
- SHA-256: `944e9ebe981ca5d2923a6ee661bb87cc4c6c691bcc991a7bb4ed0165165d1f15`

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `S0_Additional_Fixture_Review_v0.9.1.xlsx` | 20851 | `7c19a231695f1ef525354e2b56a4f5077a65d515a9967b1d381c5dff02cc7c23` |
| `independent_fixture_review_instructions.md` | 2378 | `a408413f515e31390273634a80df622828aea749ee896b28fc246a7769e6fda0` |
| `reviewer_normative_rules.md` | 6573 | `f009b25c8c7ca7ebe28dbf01a58db4458aac2230c2ce54856e02f47d9826684f` |
| `reviewer_fixture_inputs_v0.9.1.csv` | 10243 | `9a5ed5d84a2c09b62a8de9a27de22db9d15009d477ecec2383a073fcf1a4fda7` |
| `central_pair_inputs_only.csv` | 3745 | `0cc972ef73970a1eed9326fca2a941fc91e3547d41dbc8cf253cea64f3ac5835` |

The workbook uses reviewer identifiers RF-01 through RF-09. RF-01 and RF-02 are marked complete for independent derivation. RF-05 is complete for derivation of an undefined result from a stated tie. RF-03, RF-04, RF-06, RF-07, RF-08, and RF-09 are marked not complete, with the missing facts named. A scan of the zip found no internal additional-fixture identifiers, no expected-outcome file, no hidden sheets, no formulas, and no defined names.

## Package B — hold until Package A is returned

`dist/S0_v0.9.1_Joint_Author_Approval.zip`

- Bytes: 35415
- SHA-256: `e54de895406b51c432355e4fb1b248e3764d02c426c0b653e259c5df9e88884f`

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `S0_Joint_Author_Approval_v0.9.1.xlsx` | 17729 | `ac249d41372755143cd3a55dec22c7ccd137476fe2ddf2fc75b08c993a93ccb6` |
| `s0_supplemental_preapproval_amendment_v0.9.1.md` | 7159 | `fc48d003e8bec022d37bbd8932b8efa782f1e620d9900c0c477528012a5922dc` |
| `supplemental_primary_author_approval_2026-12-04.md` | 3984 | `a0fe00c0262dc676ab6d1ae0ff18136dc5e84899c8e4497df1ba7e5088378727` |
| `primary_author_approval_2026-12-04.md` | 13021 | `b637ad931b391047a8a6151a2870a173bda246296b13709a0f49fc0f0e8d7f35` |
| `s0_preapproval_clarifications_v0.9.md` | 2339 | `756f1968a4d88d6adc6d34eec22a64bfb4d0c50ab94c3e6b3cb12ac69dcb72bb` |
| `statistical_pilot_specification_v0.9.md` | 3100 | `0ed2c1b6167d244a5bc102fd6eca7595e531d8911ef3134c2bf70919c91a9dd7` |
| `statistical_pilot_specification_v0.9.1.md` | 5633 | `973b0c2f23812c0ce3bda45bac3e65ae5153f9844ea189fbd1a66cc0d8a71282` |
| `s0_implementation_readiness.md` | 3026 | `ee29453564f74ca0fc22ce86e06549ca01f17c754aa4c5f1a48b3c10cb1bcc2d` |
| `coauthor_review_instructions.md` | 2111 | `7fc15678559c6fec65da46914bddbf3b896002ea0a297df532846ba3a9e2058b` |

Hold this package. The readiness summary and the FC-01 row name the separation role of AV-exc and AV-binv. The zip does not contain the expected-outcome CSV, the author-only audit, or the identifier mapping. Send it after the independent review is returned, then reconcile joint dispositions.

A sidecar copy of the two zip hashes is `dist/S0_v0.9.1_package_checksums.txt`.

## Author-only, in neither package

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `research/coauthor_review/v0.9.1/author_only_fixture_input_audit.md` | 6770 | `54fb5cbcd8a20f9ec1e22742fff2e8aa14fa4df97bc51438de53f7f985c689ef` |
| `research/coauthor_review/v0.9.1/fixture_identifier_mapping.md` | 1607 | `1ecf0da18e8b5b51f91a5fe89be9db5e0ef6efae71134888af8b647cac1d54e5` |
| `research/experimental_design/fixtures/s0_additional_validation_inputs_v0.9.1.csv` | 10301 | `788710bd15475a2740e25809bb03d641ffc970bfcc47673ae44ca5d582579385` |
| `research/experimental_design/fixtures/s0_additional_validation_expected_v0.9.1.csv` | 2262 | `189052bb4663803bb95e7687f6b7ecf7a588ad4c5f97a56817d294dd3cd4e9c4` |

The repository input CSV stays out of both packages because its fixture identifiers are the internal names. The reviewer package carries the same facts under RF-01 through RF-09. The v0.9 input CSV, SHA-256 `2a025ecb3815f4af01f288871993251051a196d697de196c1cd66b14a53c96e7`, was not edited. The v0.8 additional-fixture workbook, SHA-256 `837422eb14389162bbc4a11b131b5684eff2434da4fff921332dbec2cd7f0900`, was not modified. The decision log and the journal are not in either package.

The repository copy of `research/coauthor_review/v0.9/primary_author_approval_2026-12-04.md` gained a same-day pointer to D019. The v0.9 zip was not rebuilt, so its copy of that file remains the D018 text.

## Sequence

1. Send Package A to Diptiman Chakrabarti.
2. Wait for the completed judgment sheet.
3. Send Package B.
4. Reconcile joint dispositions only after that review and the co-author decision column both exist.
5. Do not implement. The protocol is not frozen.
