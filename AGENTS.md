# Agent notes

This repository is a research workspace. The researcher writes the claims.

- Keep synthetic identifiers. Do not add real patient, member, or client data.
- Do not add an LLM call to the experiment path.
- Do not invent citations, verified-reading status, or manuscript prose.
- Do not change ground-truth authorization so that it copies M3 evidence checks. That would make the comparison circular.
- Do not remove checks from M0, M1, or M2 to improve M3.
- Do not overwrite `results/raw/<run-id>/`. Write derived exports under `results/processed/`.
- Run `uv run pytest` and `uv run ruff check .` after code changes.
- Smoke outputs are development results. Say so when you mention them.
- The vendored `manuscript/llncs.cls` and `manuscript/splncs04.bst` are unmodified upstream files. Do not edit them.
- Do not commit or push unless the researcher asks.
