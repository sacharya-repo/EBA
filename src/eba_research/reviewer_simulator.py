"""Select a synthetic reviewer identity.

The unauthorized identity is used only when a scenario asks for it. The
stochastic workload uses the configured default reviewer.
"""

from __future__ import annotations

from eba_research.models import ExperimentConfig

UNAUTHORIZED_REVIEWER_ID = "synthetic-reviewer-unauthorized"


def select_reviewer(config: ExperimentConfig, *, unauthorized: bool = False) -> str:
    if unauthorized:
        return UNAUTHORIZED_REVIEWER_ID
    return config.default_reviewer_id
