# Fixture identifier mapping, v0.9

Author-only. This mapping stays outside both handoff packages. The reviewer workbook uses the neutral identifiers. The repository fixtures keep the internal identifiers. No fixture file was renamed.

| Reviewer identifier | Internal fixture id | Review priority in the reviewer workbook |
| --- | --- | --- |
| RF-01 | AV-exc | Implementation-blocking |
| RF-02 | AV-binv | Implementation-blocking |
| RF-03 | AV-restatement | Confidence check |
| RF-04 | AV-missing | Confidence check |
| RF-05 | AV-amb-perm | Confidence check |
| RF-06 | AV-amb-commit | Confidence check |
| RF-07 | AV-expiry-between | Confidence check |
| RF-08 | AV-bad-auth | Confidence check |
| RF-09 | AV-duplicate | Confidence check |

The reviewer copy restores two raw-line notes that a strict CSV parse splits on unquoted commas: the AV-amb-perm visibility and revision clauses, and the AV-bad-auth condition clause. The source file was not edited.

The only identifier substitution is the RF-08 cross-reference. The raw sentence “Evidence rows match AV-exc except the condition, which is the BlueCross primary condition.” appears in the reviewer workbook as “Evidence rows match RF-01 except the condition, which is the BlueCross primary condition.” No other fact was added or removed.
