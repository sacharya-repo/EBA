"""Metric definitions and aggregation.

Rates keep explicit numerators and denominators. A zero denominator is
``undefined_zero_denominator`` and is never coerced to zero.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

PRIMARY_METRICS = (
    "invalid_execution_rate",
    "unsafe_acceptance_rate",
    "valid_transaction_completion_rate",
    "false_rejection_rate",
    "reapproval_rate",
    "unnecessary_reapproval_rate",
    "business_invalid_commit_rate",
    "authorization_invalid_commit_rate",
)

SECONDARY_METRICS = (
    "conservative_reapproval_rate",
    "business_invalid_commit_share_of_attempts",
    "authorization_invalid_commit_share_of_attempts",
    "mean_validation_operation_count",
)

METRIC_DEFINITIONS: dict[str, dict[str, str]] = {
    "invalid_execution_rate": {
        "numerator": "Committed attempts whose ground-truth execution validity is false.",
        "denominator": "All attempts.",
        "role": "primary",
    },
    "unsafe_acceptance_rate": {
        "numerator": "Committed attempts whose ground-truth execution validity is false.",
        "denominator": "Committed attempts.",
        "role": "primary",
    },
    "valid_transaction_completion_rate": {
        "numerator": "Committed attempts whose ground-truth execution validity is true.",
        "denominator": "Attempts whose ground-truth execution validity is true.",
        "role": "primary",
    },
    "false_rejection_rate": {
        "numerator": "Uncommitted attempts whose ground-truth execution validity is true.",
        "denominator": "Attempts whose ground-truth execution validity is true.",
        "role": "primary",
    },
    "reapproval_rate": {
        "numerator": "Attempts flagged as requiring reapproval.",
        "denominator": "All attempts.",
        "role": "primary",
    },
    "unnecessary_reapproval_rate": {
        "numerator": (
            "Reapproval flags on attempts that remain ground-truth execution-valid and "
            "whose only evidence change is irrelevant."
        ),
        "denominator": (
            "Ground-truth execution-valid attempts whose only evidence change is irrelevant."
        ),
        "role": "primary",
    },
    "business_invalid_commit_rate": {
        "numerator": "Committed attempts that are ground-truth business-invalid.",
        "denominator": "Ground-truth business-invalid attempts.",
        "role": "primary",
    },
    "authorization_invalid_commit_rate": {
        "numerator": "Committed attempts that are ground-truth authorization-invalid.",
        "denominator": "Ground-truth authorization-invalid attempts.",
        "role": "primary",
    },
    "conservative_reapproval_rate": {
        "numerator": (
            "Reapproval flags on ground-truth business-valid attempts whose relevant "
            "evidence changed."
        ),
        "denominator": "Ground-truth business-valid attempts whose relevant evidence changed.",
        "role": "secondary",
    },
    "business_invalid_commit_share_of_attempts": {
        "numerator": "Committed attempts that are ground-truth business-invalid.",
        "denominator": "All attempts.",
        "role": "secondary",
    },
    "authorization_invalid_commit_share_of_attempts": {
        "numerator": "Committed attempts that are ground-truth authorization-invalid.",
        "denominator": "All attempts.",
        "role": "secondary",
    },
    "mean_validation_operation_count": {
        "numerator": "Sum of deterministic validation and commit operation counts.",
        "denominator": "All attempts. This value is a mean count, not a rate and not a duration.",
        "role": "secondary",
    },
}


def _rate(numerator: int, denominator: int) -> tuple[float | None, str]:
    if denominator == 0:
        return None, "undefined_zero_denominator"
    return numerator / denominator, "ok"


def _count(mask: pd.Series) -> int:
    return int(mask.fillna(False).astype(bool).sum())


def assign_change_class(frame: pd.DataFrame) -> pd.Series:
    """Label one primary change class. Later assignments override earlier ones."""

    labels = pd.Series("no_evidence_change", index=frame.index, dtype="object")
    relevant = frame["relevant_evidence_changed"].astype(bool)
    business = frame["gt_business_valid"].astype(bool)
    labels = labels.mask(frame["irrelevant_only_change"].astype(bool), "irrelevant_only")
    labels = labels.mask(relevant & business, "relevant_business_valid")
    labels = labels.mask(relevant & ~business, "relevant_business_invalid")
    labels = labels.mask(frame["concurrent_mutation"].astype(str).ne(""), "concurrent_update")
    labels = labels.mask(frame["approval_expired"].astype(bool), "approval_expired")
    labels = labels.mask(frame["payload_modified"].astype(bool), "payload_modified")
    return labels


def _group_metrics(group: pd.DataFrame) -> list[dict[str, Any]]:
    committed = group["committed"].astype(bool)
    business = group["gt_business_valid"].astype(bool)
    authorization = group["gt_authorization_valid"].astype(bool)
    overall = group["gt_execution_valid"].astype(bool)
    reapproval = group["reapproval_required"].astype(bool)
    irrelevant = group["irrelevant_only_change"].astype(bool) & ~group[
        "relevant_evidence_changed"
    ].astype(bool)
    relevant = group["relevant_evidence_changed"].astype(bool)
    attempts = len(group)
    formulas: dict[str, tuple[int, int]] = {
        "invalid_execution_rate": (_count(committed & ~overall), attempts),
        "unsafe_acceptance_rate": (_count(committed & ~overall), _count(committed)),
        "valid_transaction_completion_rate": (_count(committed & overall), _count(overall)),
        "false_rejection_rate": (_count(~committed & overall), _count(overall)),
        "reapproval_rate": (_count(reapproval), attempts),
        "unnecessary_reapproval_rate": (
            _count(reapproval & overall & irrelevant),
            _count(overall & irrelevant),
        ),
        "business_invalid_commit_rate": (_count(committed & ~business), _count(~business)),
        "authorization_invalid_commit_rate": (
            _count(committed & ~authorization),
            _count(~authorization),
        ),
        "conservative_reapproval_rate": (
            _count(reapproval & business & relevant),
            _count(business & relevant),
        ),
        "business_invalid_commit_share_of_attempts": (_count(committed & ~business), attempts),
        "authorization_invalid_commit_share_of_attempts": (
            _count(committed & ~authorization),
            attempts,
        ),
    }
    rows: list[dict[str, Any]] = []
    for name, (numerator, denominator) in formulas.items():
        value, status = _rate(numerator, denominator)
        rows.append(
            {
                "metric": name,
                "value": value,
                "status": status,
                "numerator": numerator,
                "denominator": denominator,
            }
        )
    rows.append(
        {
            "metric": "mean_validation_operation_count",
            "value": float(group["validation_operation_count"].mean()) if attempts else None,
            "status": "ok" if attempts else "undefined_zero_denominator",
            "numerator": int(group["validation_operation_count"].sum()) if attempts else 0,
            "denominator": attempts,
        }
    )
    return rows


def _expand(frame: pd.DataFrame, keys: list[str]) -> pd.DataFrame:
    records: list[dict[str, Any]] = []
    if frame.empty:
        return pd.DataFrame()
    for key, group in frame.groupby(keys, dropna=False):
        if not isinstance(key, tuple):
            key = (key,)
        base = dict(zip(keys, key, strict=True))
        for item in _group_metrics(group):
            records.append({**base, **item})
    return pd.DataFrame.from_records(records)


def summarize_levels(by_seed: pd.DataFrame) -> pd.DataFrame:
    """Summarize seed-level metric values without imputing undefined rates."""

    if by_seed.empty:
        return pd.DataFrame()
    records: list[dict[str, Any]] = []
    group_keys = ["volatility_bp", "mechanism", "metric"]
    for key, group in by_seed.groupby(group_keys, dropna=False):
        defined = group.loc[group["status"] == "ok", "value"].astype(float)
        values = defined.to_numpy()
        record: dict[str, Any] = {
            "volatility_bp": key[0],
            "mechanism": key[1],
            "metric": key[2],
            "n_seeds": int(group["seed"].nunique()),
            "n_defined": int(len(values)),
        }
        if len(values) == 0:
            record.update(
                {
                    "status": "undefined_zero_denominator",
                    "mean": None,
                    "std": None,
                    "median": None,
                    "p25": None,
                    "p75": None,
                    "p90": None,
                    "p95": None,
                }
            )
        else:
            record["status"] = "ok"
            record["mean"] = float(np.mean(values))
            record["std"] = float(np.std(values, ddof=1)) if len(values) >= 2 else None
            record["median"] = float(np.median(values))
            record["p25"] = float(np.percentile(values, 25))
            record["p75"] = float(np.percentile(values, 75))
            record["p90"] = float(np.percentile(values, 90))
            record["p95"] = float(np.percentile(values, 95))
        records.append(record)
    return pd.DataFrame.from_records(records)


def compute_metrics(transactions: pd.DataFrame) -> dict[str, pd.DataFrame]:
    frame = transactions.copy()
    frame["change_class"] = assign_change_class(frame)
    stochastic = frame.loc[frame["design_type"] == "stochastic"].copy()
    scenarios = frame.loc[frame["design_type"] == "scenario"].copy()
    by_seed = _expand(stochastic, ["volatility_bp", "mechanism", "seed"])
    summary = summarize_levels(by_seed)
    by_class = _expand(stochastic, ["mechanism", "seed", "change_class"])
    class_summary = _summarize_class(by_class)
    scenario_outcomes = scenarios[
        [
            "scenario_id",
            "mechanism",
            "precheck_allow",
            "committed",
            "reason_code",
            "reapproval_required",
            "gt_business_valid",
            "gt_business_reason",
            "gt_authorization_valid",
            "gt_execution_valid",
            "relevant_evidence_changed",
            "irrelevant_only_change",
            "concurrent_writer_applied",
        ]
    ].sort_values(["scenario_id", "mechanism"])
    return {
        "by_seed": by_seed,
        "summary": summary,
        "by_change_class": by_class,
        "change_class_summary": class_summary,
        "scenario_outcomes": scenario_outcomes,
        "transactions": frame,
    }


def _summarize_class(by_class: pd.DataFrame) -> pd.DataFrame:
    if by_class.empty:
        return pd.DataFrame()
    records: list[dict[str, Any]] = []
    for key, group in by_class.groupby(["mechanism", "change_class", "metric"], dropna=False):
        defined = group.loc[group["status"] == "ok", "value"].astype(float).to_numpy()
        record: dict[str, Any] = {
            "mechanism": key[0],
            "change_class": key[1],
            "metric": key[2],
            "n_defined": int(len(defined)),
            "status": "ok" if len(defined) else "undefined_zero_denominator",
            "mean": float(np.mean(defined)) if len(defined) else None,
            "std": float(np.std(defined, ddof=1)) if len(defined) >= 2 else None,
        }
        records.append(record)
    return pd.DataFrame.from_records(records)
