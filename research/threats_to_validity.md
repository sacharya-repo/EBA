# Threats to validity

Assess these before making a claim. Add what you find. This list is not the paper's limitations section.

## Construct

- Ground truth is a study definition. Assumptions A8 and A9 change the meaning of invalid execution and false rejection.
- Dependency fields may be incomplete relative to a real adjudication system. A missed relevant field would let M3 commit a business-invalid correction.
- Unnecessary reapproval counts only irrelevant-only changes on attempts that remain execution-valid. Conservative reapprovals are a different quantity.

## Internal

- The simulator injects the changes it later measures. That fits a controlled comparison and is weak evidence about naturally occurring insurer workloads.
- Check order determines the primary reason code when several checks fail.
- Seed-level intervals with few seeds, especially the smoke profile's three seeds, are coarse.

## External

- One synthetic copay correction, one reviewer model, and one SQLite commit path do not represent health-insurance operations.
- Wall-clock ratios come from the machine that ran the benchmark.
- No human subjects review a real queue. Reviewer behavior is a fixed authorized or unauthorized identity.

## Statistical conclusion

- Paired descriptive intervals are not a pre-registered hypothesis test.
- Undefined metrics at volatility 0, such as unnecessary reapproval when no irrelevant change occurred, must stay undefined.

## Researcher additions

- [ ] Add threats you discover while reading or running the study.
