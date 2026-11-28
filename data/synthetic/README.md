# Synthetic data

This directory receives JSON exports from:

```bash
uv run eba generate-data --profile smoke
```

Exports are gitignored except this file. Identifiers use the `synthetic-` prefix. Do not place real member, patient, employer, or client files here.

The experiment runner regenerates workloads from the profile and seed. It does not need these exports. Use them when you want to inspect a workload without executing mechanisms.
