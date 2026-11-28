# Hypotheses

These are predictions to test. They are not results.

## H1

Invalid execution rates increase with evidence volatility under conventional approval.

Measurement: M0 `invalid_execution_rate` across volatility levels. The main profiles hold payload, expiry, and concurrent probabilities at zero.

## H2

Evidence-bound approval reduces invalid executions compared with conventional and time-bound approvals.

Measurement: paired seed-level differences `M3_minus_M0` and `M3_minus_M1` for `invalid_execution_rate`. Interpret only after checking that ground truth did not copy M3's evidence rule. It does not, by protocol.

## H3

Dependency-aware evidence validation reduces unnecessary reapprovals compared with indiscriminate version validation.

Measurement: `unnecessary_reapproval_rate` for M3 versus M2, plus the change-class reapproval figure. Also inspect `conservative_reapproval_rate` on relevant changes that remain business-valid. A reduction in unnecessary reapprovals can coexist with more conservative reapprovals.

## Decision rule for the paper

A hypothesis is discussed only after you have inspected a non-development run, its manifest, and the metric definitions. A descriptive interval that excludes zero is still not, by itself, a significance claim this software will print.
