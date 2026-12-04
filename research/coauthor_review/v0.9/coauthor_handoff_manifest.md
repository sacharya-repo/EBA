# Co-author handoff manifest, S0 v0.9

Date: 4 December 2026. Primary-author approval of the fourteen decisions is recorded. Co-author disposition: pending. Joint disposition: pending. Implementation decision: no-go.

Do not zip this directory as a package. The two zip files below are the only handoff packages. Author-only files in this directory stay here.

## Package A — send first

`dist/S0_v0.9_Independent_Fixture_Review.zip`

- Bytes: 23580
- SHA-256: `f6cb1da103f21c35bca044e13a29f6113d22359914cd3eb1571108d6611509af`

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `S0_Additional_Fixture_Review_v0.9.xlsx` | 17646 | `880578df17fa34218021bee6487cd2838bee6b0ff7bace6892d23e9273adf064` |
| `independent_fixture_review_instructions.md` | 3245 | `793b0836e1243f7fc4dd33583e26db1b064727cae9381b38a663ae89d7c15ccf` |
| `reviewer_normative_rules.md` | 9240 | `178c299cafe6630b201fd1dd4ec12496836493b9fea57e1d31326cf07e9e08eb` |
| `central_pair_inputs_only.csv` | 3452 | `7e8bf48ce622fc38997efd6c2e083a84e47c8ce0ee8e7399867db8c519c76858` |

The workbook uses reviewer identifiers RF-01 through RF-09. Judgment cells are blank. Outcome columns from the central pair are not included. A scan of the zip found no internal additional-fixture identifiers, no expected-outcome sentences, no hidden sheets, no formulas, and no comments.

## Package B — hold until Package A is returned

`dist/S0_v0.9_Joint_Author_Approval.zip`

- Bytes: 24244
- SHA-256: `0fb87307b58226b79ad2b6647f935bb032aeb55659960da41e046056cc48c3bd`

| File | Bytes | SHA-256 |
| --- | --- | --- |
| `S0_Joint_Author_Approval_v0.9.xlsx` | 16849 | `c695ccd01aebb5335899edb18eaad5621b3886e67c9604218f933e298086ae0e` |
| `joint_author_approval_package.md` | 2474 | `4f69c078d53097a09e1bfa49df67e75f5bcf7cea180681f0321bbb6e8d677dd7` |
| `s0_preapproval_clarifications_v0.9.md` | 2339 | `756f1968a4d88d6adc6d34eec22a64bfb4d0c50ab94c3e6b3cb12ac69dcb72bb` |
| `statistical_pilot_specification_v0.9.md` | 3100 | `0ed2c1b6167d244a5bc102fd6eca7595e531d8911ef3134c2bf70919c91a9dd7` |
| `s0_implementation_readiness.md` | 2544 | `133f22fabbfb3d19b2e594628f4d93afc33e1bf3307a10c1d96d2ca4e933c58b` |
| `coauthor_review_instructions.md` | 3697 | `d0532911486f769256117d8f3bc6a4fa50f47dfd7cc9245f7687075b2b104a26` |

Hold this package because `s0_implementation_readiness.md` states that AV-exc and AV-binv are the cases that separate business validity from authorization applicability, and the workbook names those two fixtures as verification gates. The zip does not contain the expected-outcome CSV, the boolean grid, or the author-only audit. Send it after the independent review is returned, then reconcile joint dispositions.

A sidecar copy of the two zip hashes is `dist/S0_v0.9_package_checksums.txt`.

## Author-only, in neither package

| File | SHA-256 |
| --- | --- |
| `research/coauthor_review/v0.9/author_only_fixture_input_audit.md` | `09e5f82f43388ca7d049a74c4cba9ad4fc2e229ddbf269a7b140ce71a74c7a24` |
| `research/coauthor_review/v0.9/fixture_identifier_mapping.md` | `7767756228c76c59600c33e2a964ed7ed881b249d1920f9329637ee79d573386` |
| `research/coauthor_review/v0.9/primary_author_approval_2026-12-04.md` | `233516b14e378a09fc54899011e5d4bbb86b1f3f55a9a3b172c8d52582eef1b5` |
| `research/experimental_design/fixtures/s0_additional_validation_expected_v0.9.csv` | `2b50ae285bf8b281f3c9ad33c13fb2fcb401f0809f0af73d5af2c0210a4580a3` |
| `research/experimental_design/fixtures/s0_additional_validation_inputs_v0.9.csv` | `2a025ecb3815f4af01f288871993251051a196d697de196c1cd66b14a53c96e7` |

The input CSV stays out of both packages because its role and origin fields name the intended contrast. The v0.8 additional-fixture workbook, SHA-256 `837422eb14389162bbc4a11b131b5684eff2434da4fff921332dbec2cd7f0900`, was not modified and is not in either package. The decision log and the journal are not in either package.

## Sequence

1. Send Package A to Diptiman Chakrabarti.
2. Wait for the completed judgment sheet.
3. Send Package B.
4. Reconcile joint dispositions only after that review and the co-author decision column both exist.
5. Do not implement. The protocol is not frozen.
