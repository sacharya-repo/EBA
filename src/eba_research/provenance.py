"""Environment, git state, and checksums recorded with every run."""

from __future__ import annotations

import hashlib
import json
import platform
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

from eba_research.evidence_manifest import content_hash

TRACKED_PACKAGES = (
    "pydantic",
    "numpy",
    "pandas",
    "pyarrow",
    "pyyaml",
    "scipy",
    "matplotlib",
    "pytest",
    "ruff",
    "streamlit",
)

DECISION_COLUMNS = [
    "transaction_id",
    "mechanism",
    "scenario_id",
    "design_type",
    "seed",
    "volatility_bp",
    "transaction_index",
    "precheck_allow",
    "committed",
    "reason_code",
    "reapproval_required",
    "gt_business_valid",
    "gt_business_reason",
    "gt_authorization_valid",
    "gt_execution_valid",
    "gt_integrity_ok",
    "gt_reviewer_ok",
    "gt_approved_flag_ok",
    "gt_operation_ok",
    "gt_target_ok",
    "gt_expiry_ok",
    "relevant_evidence_changed",
    "irrelevant_only_change",
    "payload_modified",
    "approval_expired",
    "evidence_mutation",
    "concurrent_mutation",
    "concurrent_writer_applied",
    "validation_operation_count",
]


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


def logical_decision_hash(frame) -> str:
    """Hash decision fields independently of parquet or CSV byte layout."""

    subset = frame[DECISION_COLUMNS].copy()
    for column in (
        "precheck_allow",
        "committed",
        "reapproval_required",
        "gt_business_valid",
        "gt_authorization_valid",
        "gt_execution_valid",
        "gt_integrity_ok",
        "gt_reviewer_ok",
        "gt_approved_flag_ok",
        "gt_operation_ok",
        "gt_target_ok",
        "gt_expiry_ok",
        "relevant_evidence_changed",
        "irrelevant_only_change",
        "payload_modified",
        "approval_expired",
        "concurrent_writer_applied",
    ):
        subset[column] = subset[column].astype(bool)
    subset["validation_operation_count"] = subset["validation_operation_count"].astype(int)
    subset["seed"] = subset["seed"].astype(int)
    subset["volatility_bp"] = subset["volatility_bp"].astype(int)
    subset["transaction_index"] = subset["transaction_index"].astype(int)
    subset = subset.sort_values(["transaction_id", "mechanism"]).reset_index(drop=True)
    records = json.loads(subset.to_json(orient="records"))
    return content_hash(records)


def _run_git(args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)


def git_state(cwd: Path | None = None) -> dict[str, Any]:
    root = cwd or project_root()
    probe = _run_git(["git", "rev-parse", "--is-inside-work-tree"], root)
    if probe.returncode != 0 or probe.stdout.strip() != "true":
        return {"available": False, "commit_sha": None, "dirty": None}
    sha = _run_git(["git", "rev-parse", "HEAD"], root)
    branch = _run_git(["git", "rev-parse", "--abbrev-ref", "HEAD"], root)
    status = _run_git(["git", "status", "--porcelain"], root)
    remote = _run_git(["git", "config", "--get", "remote.origin.url"], root)
    lines = [line for line in status.stdout.splitlines() if line]
    return {
        "available": True,
        "commit_sha": sha.stdout.strip() if sha.returncode == 0 else None,
        "commit_error": None if sha.returncode == 0 else sha.stderr.strip(),
        "branch": branch.stdout.strip(),
        "dirty": bool(lines),
        "porcelain_count": len(lines),
        "porcelain_preview": lines[:200],
        "remote_url": remote.stdout.strip() or None,
    }


def _sysctl(name: str) -> str:
    if sys.platform != "darwin":
        return "unavailable"
    result = subprocess.run(["sysctl", "-n", name], text=True, capture_output=True, check=False)
    if result.returncode != 0:
        return "unavailable"
    return result.stdout.strip() or "unavailable"


def environment_snapshot() -> dict[str, Any]:
    packages: dict[str, str] = {}
    for name in TRACKED_PACKAGES:
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            packages[name] = "not-installed"
    return {
        "python_version": sys.version,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor() or "unavailable",
        "hw_model": _sysctl("hw.model"),
        "cpu_brand": _sysctl("machdep.cpu.brand_string"),
        "memory_bytes": _sysctl("hw.memsize"),
        "packages": packages,
    }
