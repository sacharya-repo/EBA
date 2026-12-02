# Implementation readiness checklist

Date: 1 December 2026. Status: not authorized. Primary-author decision D013 is not permission to implement. Co-author approval is still open. Protocol 1.0.0, the copay modules, the frozen tests, and `results/raw/` stay as they are.

A later implementation is acceptable only when every acceptance criterion below holds. Until then, none of the commands in the last section is run.

## Files to create

| Path | Role |
| --- | --- |
| `config/s0_readiness.yaml` | Deterministic seven-case script. No volatility draw. Seven primary mechanism names. Ablation `evidence_bound_no_manifest` marked separate |
| `config/s0_statistical_pilot.yaml` | 100 episodes per volatility level per seed, three seeds, volatility 0.00, 0.10, and 0.30. `seed_ids` left empty until assigned. Same mechanism split |
| `src/eba_research/s0/__init__.py` | Package marker. Copay imports stay outside this package |
| `src/eba_research/s0/config.py` | Loader for the two YAML files. Rejects `protocol_version: "1.0.0"` |
| `src/eba_research/s0/evidence.py` | Half-open `as_of`. Unique, missing, and ambiguous per evidence type, at a named time |
| `src/eba_research/s0/conditions.py` | Conjunction of `eq` and `contains_dos` only |
| `src/eba_research/s0/intent.py` | Episode intent written before any arm runs |
| `src/eba_research/s0/oracle.py` | `P`, `B`, `H`, `I`, and `V`. Does not import an arm |
| `src/eba_research/s0/mechanisms.py` | Seven primary arms and the ablation. Does not import the oracle |
| `src/eba_research/s0/generator.py` | One episode list per seed. Does not import the oracle or an arm |
| `src/eba_research/s0/metrics.py` | S0 numerators and denominators, including `reapproval_requirement_rate`, `ambiguous_permission_rate`, and `ambiguous_execution_rate` |
| `src/eba_research/s0/runner.py` | Writes only under the requested output root |
| `tests/s0/test_oracle_independence.py` | Import boundary |
| `tests/s0/test_check_matrix.py` | Trace against `mechanism_check_matrix.csv` |
| `tests/s0/test_readiness_cases.py` | Signed readiness expectations |
| `tests/s0/test_metrics.py` | Zero-denominator behavior and the separate ambiguity reports |

`fixtures/s0_readiness_expected.yaml` is created by the independent reviewer, not by the implementation.

## Files to modify

`src/eba_research/cli.py` only. Add `s0-readiness` and `s0-statistical-pilot`. Both require `--config` and `--output-root`. If `--output-root` is omitted, or the path is `results/raw` or `results/processed` or a directory inside either, the command exits without writing.

## Files not modified

`src/eba_research/approval_mechanisms.py`, `ground_truth.py`, `business_rules.py`, `metrics.py`, `transaction_engine.py`, `scenario_generator.py`, `models.py`, `experiment_runner.py`, `config/standard.yaml`, `config/smoke.yaml`, `config/extended.yaml`, `config/ablation.yaml`, `tests/unit/test_protocol.py`, `tests/integration/test_experiment_run.py`, `tests/scenarios/expected_outcomes.yaml`, `results/raw/`, and `manuscript/`.

## Acceptance criteria

1. Recorded authorization to implement exists. D013 alone does not satisfy this criterion.
2. `s0.oracle` does not import `s0.mechanisms` or `eba_research.approval_mechanisms`. No arm imports `s0.oracle` or `eba_research.ground_truth`.
3. One hashed episode list is replayed through all seven primary arms. The ablation receives that list and its summary is a separate table.
4. The ablation trace matches `evidence_bound_auth` on `transaction_boundary`, `reviewer_defined_conditions`, and `idempotency`. It differs on `dependency_field_hashes` and `manifest_commit_time_enforcement`, taken together. The result text does not claim superiority over a fully hardened conventional conditional authorization mechanism.
5. Signed readiness fixtures match permission, `P`, durable commit, and `V`.
6. Validity rates omit episodes that are ambiguous at the time the rate uses. `ambiguous_permission_rate` and `ambiguous_execution_rate` are both present.
7. `reapproval_requirement_rate` counts `reapproval_required`. No second review is executed.
8. A zero denominator is stored as undefined.
9. `uv run pytest tests/unit/test_protocol.py tests/integration/test_experiment_run.py` passes without edits to those tests.
10. The statistical-pilot command refuses to start while `seed_ids` is empty.
11. Output is not under `results/raw/` or `results/processed/`. The run label is readiness or statistical-pilot. It is not a formal result.

## Commands after those criteria are met

The current `eba run` command writes protocol 1.0.0 profiles to `results/raw`. It is not an S0 command.

Functional readiness pilot:

```
uv run eba s0-readiness --config config/s0_readiness.yaml --output-root results/s0_readiness
```

Statistical pilot, after seed identifiers are assigned in `config/s0_statistical_pilot.yaml`:

```
uv run eba s0-statistical-pilot --config config/s0_statistical_pilot.yaml --output-root results/s0_statistical_pilot
```

Copay regression, which does not start either pilot:

```
uv run pytest tests/unit/test_protocol.py tests/integration/test_experiment_run.py
```

S0 tests:

```
uv run pytest tests/s0
```

These commands are not available yet. Do not run `uv run eba run` as a substitute.
