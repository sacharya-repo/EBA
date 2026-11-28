# Reproducibility

## What is required to match

A second run from the same `effective_config.yaml`, the same HMAC key, and the same locked dependency set should match:

- workload checksums
- `decision_logical_sha256` over the decision columns listed in `provenance.py`

Those columns include mechanism decisions, ground-truth labels, change flags, and operation counts. They exclude wall-clock times.

## What is not required to match

- `latency_samples.csv` and `latency_benchmark.json`
- PNG bytes, which can vary with Matplotlib
- Git dirty state

Record the host from `provenance.json` next to any latency number you publish.

## How to rerun

```bash
uv sync --all-groups
uv run eba reproduce --run-id RUN_ID
```

The command writes a new directory. It leaves the source run untouched. Exit code 0 means the decision hash matched.

`EBA_HMAC_KEY`, if exported, overrides the YAML key before the run starts. The effective config saved in the run contains the key actually used so the run can be repeated from that file. Keep production secrets out of that field. The default value is a synthetic experiment key.

## Environment captured in each run

Git commit and dirty flag, Python version, package versions, operating system, and, on macOS, `hw.model`, CPU brand, and memory size when `sysctl` succeeds.

## Determinism notes

NumPy `PCG64` is used for workload draws. Integer cents avoid float hashing. Dict key order is normalized by canonical JSON. Reproducibility is claimed for the same lockfile and protocol version, which is recorded in the manifest.
