"""Paired, seed-level summaries.

Seeds are the pairing unit because mechanisms replay the same workload.
Transactions inside a seed are not treated as independent samples. Intervals
are descriptive. This module does not declare statistical significance.
"""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd
from scipy import stats

from eba_research.metrics import PRIMARY_METRICS

PAIRS = (
    ("M3", "M0"),
    ("M3", "M1"),
    ("M3", "M2"),
    ("M2", "M0"),
    ("M2", "M1"),
    ("M1", "M0"),
)

INTERPRETATION = (
    "Descriptive Student t interval across paired seed-level rates. "
    "This is not a hypothesis test and is not a claim of statistical significance."
)


def descriptive_t_interval(values: list[float] | np.ndarray) -> dict[str, Any]:
    array = np.asarray(values, dtype=float)
    array = array[~np.isnan(array)]
    count = int(array.size)
    if count == 0:
        return {
            "n": 0,
            "mean": None,
            "std": None,
            "ci95_low": None,
            "ci95_high": None,
            "status": "undefined_no_observations",
            "interpretation": INTERPRETATION,
        }
    mean = float(np.mean(array))
    if count < 2:
        return {
            "n": count,
            "mean": mean,
            "std": None,
            "ci95_low": None,
            "ci95_high": None,
            "status": "undefined_fewer_than_2_seeds",
            "interpretation": INTERPRETATION,
        }
    deviation = float(np.std(array, ddof=1))
    if deviation == 0:
        return {
            "n": count,
            "mean": mean,
            "std": 0.0,
            "ci95_low": mean,
            "ci95_high": mean,
            "status": "zero_variance",
            "interpretation": INTERPRETATION,
        }
    scale = float(stats.sem(array, ddof=1))
    low, high = stats.t.interval(0.95, count - 1, loc=mean, scale=scale)
    return {
        "n": count,
        "mean": mean,
        "std": deviation,
        "ci95_low": float(low),
        "ci95_high": float(high),
        "status": "ok",
        "interpretation": INTERPRETATION,
    }


def paired_differences(by_seed: pd.DataFrame) -> pd.DataFrame:
    if by_seed.empty:
        return pd.DataFrame()
    records: list[dict[str, Any]] = []
    usable = by_seed.loc[by_seed["metric"].isin(PRIMARY_METRICS)].copy()
    for volatility, vol_group in usable.groupby("volatility_bp", dropna=False):
        for metric, metric_group in vol_group.groupby("metric", dropna=False):
            for left_name, right_name in PAIRS:
                left = metric_group.loc[metric_group["mechanism"] == left_name]
                right = metric_group.loc[metric_group["mechanism"] == right_name]
                merged = left.merge(right, on="seed", suffixes=("_left", "_right"))
                if merged.empty:
                    continue
                both_ok = (merged["status_left"] == "ok") & (merged["status_right"] == "ok")
                defined = merged.loc[both_ok]
                diffs = (defined["value_left"] - defined["value_right"]).astype(float).to_numpy()
                summary = descriptive_t_interval(diffs)
                records.append(
                    {
                        "volatility_bp": int(volatility),
                        "metric": metric,
                        "comparison": f"{left_name}_minus_{right_name}",
                        "mechanism_left": left_name,
                        "mechanism_right": right_name,
                        "n_pairs": summary["n"],
                        "mean_difference": summary["mean"],
                        "std_difference": summary["std"],
                        "ci95_low": summary["ci95_low"],
                        "ci95_high": summary["ci95_high"],
                        "status": summary["status"],
                        "interpretation": INTERPRETATION,
                    }
                )
    return pd.DataFrame.from_records(records)


def rate_intervals(summary: pd.DataFrame, by_seed: pd.DataFrame) -> pd.DataFrame:
    """Attach a descriptive cross-seed interval to each summarized rate."""

    if summary.empty:
        return summary
    intervals: list[dict[str, Any]] = []
    for row in summary.itertuples(index=False):
        matched = by_seed.loc[
            (by_seed["volatility_bp"] == row.volatility_bp)
            & (by_seed["mechanism"] == row.mechanism)
            & (by_seed["metric"] == row.metric)
            & (by_seed["status"] == "ok"),
            "value",
        ]
        interval = descriptive_t_interval(matched.astype(float).to_numpy())
        intervals.append(interval)
    attached = summary.copy()
    attached["ci95_low"] = [item["ci95_low"] for item in intervals]
    attached["ci95_high"] = [item["ci95_high"] for item in intervals]
    attached["interval_status"] = [item["status"] for item in intervals]
    attached["interpretation"] = INTERPRETATION
    return attached
