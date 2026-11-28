"""Shared fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest

from eba_research.experiment_runner import load_config
from eba_research.provenance import project_root

ROOT = project_root()


@pytest.fixture(scope="session")
def protocol_config():
    config = load_config(ROOT / "config" / "smoke.yaml")
    assert config.ground_truth_expiry_in_authorization is True
    return config


@pytest.fixture(scope="session")
def expected_outcomes() -> dict:
    import yaml

    path = Path(__file__).parent / "scenarios" / "expected_outcomes.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8"))
