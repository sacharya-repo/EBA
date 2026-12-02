# S0 v0.7 decisions

Date: 1 December 2026. The four items below were approved by the primary author and recorded as D013. That approval is not co-author approval, not a protocol freeze, and not authorization to implement.

## D-P07-1 — Approved with clarification

`evidence_bound_no_manifest` remains an ablation. The contrast measures the combined effect of manifest-based evidence binding and the commit-time enforcement of that binding. Transaction boundaries, reviewer-condition validation, and the other applicable concurrency controls are equivalent on the matched pair. The contrast does not establish superiority over a fully hardened conventional conditional authorization mechanism.

## D-P07-2 — Approved

`reapproval_required` is recorded. No later human decision is simulated. The metric name is reapproval requirement rate. It does not stand for human effort or a completed reapproval.

## D-P07-3 — Approved

Permission-time and commit-time ambiguity have separate classifications and denominators. Permissions involving ambiguous evidence and durable commits involving ambiguous evidence are reported separately.

## D-P07-4 — Approved

The functional readiness pilot is the deterministic script. The statistical pilot is 100 episodes per volatility level per seed, three seeds, and volatility 0.00, 0.10, and 0.30. It runs the seven primary mechanisms. The ablation is evaluated on the same episodes and reported separately. The formal workload stays unfrozen until that pilot is reviewed.

No further primary-author choice is open inside v0.7. Co-author review of this package is still open. The request is in `coauthor_approval_package_s0_v0.7.md`.
