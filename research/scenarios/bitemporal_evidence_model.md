# Bitemporal evidence model

Status: provisional query rules, updated 30 November 2026. Not implemented. Protocol 1.0.0 is unchanged.

Accepted for the S0 design, and not yet code: intervals are half-open; timestamps are UTC; `as_of` orders by recorded timestamp and then by an authoritative revision sequence; two current covering rows that remain tied are `ambiguous` and are not silently ordered. Sample size is not frozen. See `research/experimental_design/workload_parameters.yaml`. `research/scenarios/bitemporal_evidence.md` remains the earlier proposal and is not replaced. Working names for the clocks are in `research/problem_identification/temporal_concepts.md`. No definition here is attributed to a Zotero item.

## Axes

- Business-effective time (VT): `vt_from`, `vt_to`.
- System-recorded time (TT): `tt_recorded`, `tt_superseded`.
- Human approval time `t_a` and execution time `t_e` are instants on the approval episode clock. They are query parameters. They are not columns of a coverage row.
- Date of service is the VT point October 10.

## Queries

`as_of(t, DOS)` returns the row with `tt_recorded <= t < tt_superseded` and `vt_from <= DOS < vt_to`. Timestamps are UTC. Among current matches, order by `tt_recorded` and then by the authoritative revision sequence. If more than one row is still current and covers DOS, return `ambiguous` and do not choose one.

`retroactive_revision(old, new)` appends `new` with a later `tt_recorded` and a VT interval that contains DOS, and sets `old.tt_superseded` to that same TT instant. It does not delete `old`. It does not change DOS.

`non_covering_recording` appends a row whose VT interval does not contain DOS and does not supersede the covering row.

`restatement` appends a row with the same payload and the same VT interval as the covering row. Version identity changes. Payload identity does not. Whether that ends a snapshot-bound approval depends on the semantics in `research/solution_objectives/approval_semantics.md`.

## Approval capture

At t_a the manifest stores the payloads returned by `as_of(t_a, DOS)` for the coverage order, eligibility, and authorization. At t_e the same query is run again. Comparing those two results is a predicate check. It is not the business-validity rule unless the co-authors explicitly make it so.

## Implemented model

Protocol 1.0.0 stores `effective_day`, `termination_day`, one integer version, and one `execution_day`. Mutations replace the current snapshot. There is no `tt_recorded`. This file does not add those columns to the code.
