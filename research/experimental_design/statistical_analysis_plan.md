# S0 statistical analysis plan

Date: 1 December 2026. Status: primary-author decisions recorded in D013. Not a result. Not co-author approval. Not a freeze of the formal sample size. Protocol 1.0.0 is unchanged.

## Episodes and pairing

The generator writes each episode once. The seven primary arms receive that episode. The ablation `evidence_bound_no_manifest` receives the same episode and is summarized separately. A workload checksum identifies the shared episode list. Arms do not draw their own episodes.

The independent unit is the seed. Episodes inside a seed are dependent. Intervals and effect sizes use one summary per seed per arm, not the episode count as a sample size.

## Estimands

For each metric in the S0 section of `evaluation_metrics.md`, the seed summary is the metric computed on that seed's episodes. The paired contrast between arm A and arm B is the difference of those seed summaries, A minus B, on the shared seed.

The matched contrast is `evidence_bound_auth` minus `evidence_bound_no_manifest`. It measures the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. It is reported separately from the seven primary mechanisms. It does not establish superiority over a fully hardened conventional conditional authorization mechanism. The seven-arm `conditional_authorization` contrast stays in the seven-arm report.

## Intervals and effect sizes

Across seeds, report the mean paired difference and a Student-t interval around that mean. The interval is descriptive. It is not a significance test and it is not a claim of a minimal effect.

The effect size is that mean divided by the standard deviation of the paired differences. If fewer than two seeds have a defined difference, the mean, the interval, and the effect size are undefined.

A seed whose metric is undefined, because a denominator was zero, is omitted from that contrast. It is counted in a missing-seed line. It is not filled with zero.

## Sensitivity

Repeat the matched contrast within each volatility level. Repeat it after removing episodes whose evidence changed between permission and commit, and report that analysis beside the main analysis. Report `ambiguous_permission_rate` and `ambiguous_execution_rate` beside the validity rates. Do not move ambiguous episodes into the validity denominators.

## Sample size

The formal transaction count stays unfrozen. After the statistical pilot, the justification uses the observed standard deviation of the seed-level paired differences on the primary contrast. The candidate formal grid remains 1,000 transactions per volatility level per seed, ten seeds, and volatility 0, 0.05, 0.10, 0.20, and 0.30. That grid is not adopted until the pilot deviations and this justification have been reviewed.

The statistical pilot configuration, approved by the primary author, is 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30. It evaluates the seven primary mechanisms. The ablation is evaluated on the same episodes and reported separately. Seed identifiers are still unset. This configuration does not freeze the formal workload. The readiness script in `s0_implementation_plan.md` is a separate deterministic pass.
