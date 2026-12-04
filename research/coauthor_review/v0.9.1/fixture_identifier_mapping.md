# Fixture identifier mapping, v0.9.1

Author-only. This mapping stays outside both handoff packages. The reviewer workbook uses the neutral identifiers. The repository fixtures keep the internal identifiers. No fixture file was renamed. The v0.9 mapping is unchanged.

| Reviewer identifier | Internal fixture id | Review priority in the reviewer workbook | v0.9.1 input status |
| --- | --- | --- | --- |
| RF-01 | AV-exc | Implementation-blocking | Complete for independent derivation |
| RF-02 | AV-binv | Implementation-blocking | Complete for independent derivation |
| RF-03 | AV-restatement | Confidence check | Not complete for independent evaluation |
| RF-04 | AV-missing | Confidence check | Not complete for independent evaluation |
| RF-05 | AV-amb-perm | Confidence check | Complete for independent derivation of an undefined result |
| RF-06 | AV-amb-commit | Confidence check | Not complete for independent evaluation |
| RF-07 | AV-expiry-between | Confidence check | Not complete for independent evaluation |
| RF-08 | AV-bad-auth | Confidence check | Not complete for independent evaluation |
| RF-09 | AV-duplicate | Confidence check | Not complete for independent evaluation |

The only identifier substitution in the reviewer copy is the RF-08 cross-reference. The raw sentence “Evidence rows match AV-exc except the condition, which is the BlueCross primary condition.” appears as “Evidence rows match RF-01 except the condition, which is the BlueCross primary condition.” The input-status note says that operation, payload, reviewer, and decision are not stated on that row.
