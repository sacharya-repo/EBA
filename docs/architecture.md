# Architecture

The package `eba_research` is a single-process simulator.

```text
scenario_generator
    synthetic world, mutations, seeded workloads
        |
        v
execution_gate
    decide() in approval_mechanisms
    TransactionEngine SQLite commit
    ground_truth.evaluate()
        |
        v
metrics and statistics
        |
        v
results/raw/<run-id>/
```

## Module responsibilities

| Module | Responsibility |
| --- | --- |
| `models` | Records and experiment configuration |
| `synthetic_data` | Entity factories and named mutations |
| `agent_simulator` | Copay proposals |
| `reviewer_simulator` | Reviewer identity |
| `evidence_manifest` | Canonical hashes and dependency comparison |
| `approval_artifact` | Operation hash, HMAC sign, and verify |
| `business_rules` | Synthetic permission rules for ground truth |
| `approval_mechanisms` | M0–M3 and ablation presets |
| `transaction_engine` | SQLite idempotency and conditional commit |
| `ground_truth` | Business and authorization labels |
| `execution_gate` | One episode, one mechanism |
| `scenario_generator` | S1–S11 and stochastic workloads |
| `experiment_runner` | Immutable run directories |
| `metrics` | Numerators, denominators, undefined rates |
| `statistics` | Paired seed-level descriptive intervals |
| `visualization` | Diagrams and result figures |
| `provenance` | Git, host, package versions, checksums |
| `cli` | `eba` commands |

## Why ground truth is separate

`approval_mechanisms.py` does not import `business_rules` or `ground_truth`. M3 compares dependency hashes and an HMAC. It does not re-evaluate the business rule. A relevant field can change while the rule still permits the correction. That case is S9 and S9b.

## Commit race

Validation reads the in-memory snapshot. For a concurrent episode, a second SQLite connection commits the mutated rows. The committing connection then starts `BEGIN IMMEDIATE` and, in conditional mode, re-reads dependency fields. Write-only mode updates the benefit row without that re-read. Both modes reject a repeated idempotency key.

## Ablations

`AB_EXPIRY`, `AB_OPERATION`, `AB_VERSION`, `AB_FIELD`, `AB_ATOMIC`, and `AB_NO_ATOMIC` are flag presets. `AB_NO_ATOMIC` uses M3's prechecks and the write-only commit. `config/ablation.yaml` turns them on for a small development grid.
