"""Publication figures.

Data figures are drawn only from recorded outputs. Conceptual diagrams are
labeled as diagrams. Wall-clock figures are labeled as single-host measurements.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

MECHANISM_STYLE = {
    "M0": {"color": "black", "linestyle": "-", "marker": "o", "label": "M0 conventional"},
    "M1": {"color": "0.35", "linestyle": "--", "marker": "s", "label": "M1 time-bound"},
    "M2": {"color": "0.55", "linestyle": "-.", "marker": "^", "label": "M2 version-bound"},
    "M3": {"color": "black", "linestyle": ":", "marker": "D", "label": "M3 dependency-aware"},
}

plt.rcParams.update(
    {
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 12,
        "legend.fontsize": 8,
        "figure.dpi": 120,
        "savefig.dpi": 300,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def save_figure(figure: plt.Figure, stem: Path) -> list[Path]:
    stem.parent.mkdir(parents=True, exist_ok=True)
    paths = []
    for suffix in (".pdf", ".svg", ".png"):
        path = stem.with_suffix(suffix)
        figure.savefig(path, bbox_inches="tight")
        paths.append(path)
    plt.close(figure)
    return paths


def _empty(stem: Path, message: str) -> list[Path]:
    figure, axis = plt.subplots(figsize=(6.6, 3.4))
    axis.axis("off")
    axis.text(0.5, 0.5, message, ha="center", va="center", wrap=True)
    return save_figure(figure, stem)


def _style_for(name: str) -> dict[str, str]:
    return MECHANISM_STYLE.get(
        name,
        {"color": "0.2", "linestyle": "-", "marker": "o", "label": name},
    )


def plot_conceptual_invalidation(stem: Path) -> list[Path]:
    figure, axis = plt.subplots(figsize=(6.8, 3.2))
    axis.set_xlim(0, 10)
    axis.set_ylim(0, 4)
    axis.axis("off")
    axis.set_title("Conceptual diagram: approval can be stale at execution")
    events = [
        (1.0, "Proposal\nbound to E0"),
        (3.5, "Human\napproval"),
        (6.0, "Evidence\nbecomes E1"),
        (8.5, "Execution\nattempt"),
    ]
    for x_pos, text in events:
        axis.scatter([x_pos], [2.2], s=40, color="black", zorder=3)
        axis.text(x_pos, 1.15, text, ha="center", va="top")
    axis.plot([1, 8.5], [2.2, 2.2], color="black", linewidth=1)
    axis.annotate(
        "TOCTOU window",
        xy=(6.0, 2.35),
        xytext=(4.6, 3.3),
        arrowprops={"arrowstyle": "->", "color": "black"},
        ha="center",
    )
    axis.text(
        5,
        0.25,
        "Diagram only. Not an experimental result.",
        ha="center",
        fontsize=8,
    )
    return save_figure(figure, stem)


def plot_conceptual_architecture(stem: Path) -> list[Path]:
    figure, axis = plt.subplots(figsize=(6.8, 4.2))
    axis.set_xlim(0, 12)
    axis.set_ylim(0, 8)
    axis.axis("off")
    axis.set_title("Conceptual diagram: evidence-bound approval")
    boxes = [
        (0.6, 5.6, "Agent\nproposal"),
        (3.4, 5.6, "Evidence\nrecords"),
        (6.4, 5.6, "Human\nreviewer"),
        (3.4, 3.0, "Signed approval\nand manifest"),
        (6.6, 3.0, "Execution\ngate"),
        (9.2, 3.0, "SQLite\ncommit"),
    ]
    for x_pos, y_pos, text in boxes:
        patch = FancyBboxPatch(
            (x_pos, y_pos),
            2.2,
            1.3,
            boxstyle="round,pad=0.05,rounding_size=0.08",
            linewidth=1,
            edgecolor="black",
            facecolor="white",
        )
        axis.add_patch(patch)
        axis.text(x_pos + 1.1, y_pos + 0.65, text, ha="center", va="center", fontsize=8)
    for start, end in (
        ((2.8, 6.2), (3.4, 6.2)),
        ((5.6, 6.2), (6.4, 6.2)),
        ((7.5, 5.6), (5.2, 4.3)),
        ((4.5, 3.6), (6.6, 3.6)),
        ((8.8, 3.6), (9.2, 3.6)),
    ):
        axis.add_patch(FancyArrowPatch(start, end, arrowstyle="->", mutation_scale=10, linewidth=1))
    axis.text(6, 0.6, "Diagram only. Not an experimental result.", ha="center", fontsize=8)
    return save_figure(figure, stem)


def plot_metric_lines(
    summary,
    metric: str,
    stem: Path,
    ylabel: str,
    title: str,
    empty_message: str,
) -> list[Path]:
    if summary is None or summary.empty:
        return _empty(stem, empty_message)
    subset = summary.loc[(summary["metric"] == metric) & (summary["status"] == "ok")]
    subset = subset.loc[subset["mechanism"].isin(MECHANISM_STYLE)]
    if subset.empty:
        return _empty(stem, empty_message)
    figure, axis = plt.subplots(figsize=(6.6, 3.8))
    for mechanism, style in MECHANISM_STYLE.items():
        rows = subset.loc[subset["mechanism"] == mechanism].sort_values("volatility_bp")
        if rows.empty:
            continue
        x_values = rows["volatility_bp"].to_numpy() / 100
        y_values = rows["mean"].to_numpy()
        plot_style = {key: style[key] for key in ("color", "linestyle", "marker")}
        axis.plot(x_values, y_values, label=style["label"], **plot_style)
        if {"ci95_low", "ci95_high"}.issubset(rows.columns):
            lower = rows["ci95_low"].to_numpy()
            upper = rows["ci95_high"].to_numpy()
            if lower is not None and not rows["ci95_low"].isna().all():
                axis.fill_between(
                    x_values, lower, upper, color=style["color"], alpha=0.08, linewidth=0
                )
    axis.set_xlabel("Evidence volatility (%)")
    axis.set_ylabel(ylabel)
    axis.set_title(title)
    axis.set_ylim(-0.05, 1.05)
    axis.legend(frameon=False)
    axis.grid(axis="y", color="0.85", linewidth=0.6)
    return save_figure(figure, stem)


def plot_reapproval(summary, stem: Path) -> list[Path]:
    return plot_metric_lines(
        summary,
        "reapproval_rate",
        stem,
        "Reapproval rate",
        "Reapproval rate by evidence volatility",
        "No experiment results available.\n"
        "Run an experiment before interpreting reapproval burden.",
    )


def plot_change_class(class_summary, stem: Path) -> list[Path]:
    message = (
        "No experiment results available.\n"
        "Run an experiment before interpreting relevant and irrelevant changes."
    )
    if class_summary is None or class_summary.empty:
        return _empty(stem, message)
    classes = ["irrelevant_only", "relevant_business_valid", "relevant_business_invalid"]
    subset = class_summary.loc[
        (class_summary["metric"] == "reapproval_rate")
        & (class_summary["status"] == "ok")
        & (class_summary["change_class"].isin(classes))
        & (class_summary["mechanism"].isin(MECHANISM_STYLE))
    ]
    if subset.empty:
        return _empty(stem, message)
    figure, axis = plt.subplots(figsize=(6.8, 3.8))
    mechanisms = [name for name in MECHANISM_STYLE if name in set(subset["mechanism"])]
    width = 0.18
    positions = list(range(len(classes)))
    for offset, mechanism in enumerate(mechanisms):
        style = MECHANISM_STYLE[mechanism]
        heights = []
        for change_class in classes:
            match = subset.loc[
                (subset["mechanism"] == mechanism) & (subset["change_class"] == change_class),
                "mean",
            ]
            heights.append(float(match.iloc[0]) if not match.empty else float("nan"))
        xs = [pos + (offset - (len(mechanisms) - 1) / 2) * width for pos in positions]
        axis.bar(xs, heights, width=width, color=style["color"], label=style["label"], linewidth=0)
    axis.set_xticks(
        positions,
        ["Irrelevant only", "Relevant,\nbusiness valid", "Relevant,\nbusiness invalid"],
    )
    axis.set_ylabel("Reapproval rate")
    axis.set_ylim(0, 1.05)
    axis.set_title("Reapproval by evidence-change class")
    axis.legend(frameon=False, ncol=2)
    return save_figure(figure, stem)


def plot_latency(samples, stem: Path, host_note: str) -> list[Path]:
    message = (
        "No wall-clock benchmark is available.\n"
        "Latency is not invented when a benchmark has not been run."
    )
    if samples is None or samples.empty:
        return _empty(stem, message)
    figure, axis = plt.subplots(figsize=(6.8, 3.8))
    scenarios = list(dict.fromkeys(samples["scenario_id"].tolist()))
    mechanisms = [name for name in MECHANISM_STYLE if name in set(samples["mechanism"])]
    width = 0.18
    for offset, mechanism in enumerate(mechanisms):
        style = MECHANISM_STYLE[mechanism]
        centers = []
        medians = []
        lows = []
        highs = []
        for index, scenario_id in enumerate(scenarios):
            values = samples.loc[
                (samples["mechanism"] == mechanism) & (samples["scenario_id"] == scenario_id),
                "validation_ns",
            ].to_numpy()
            if values.size == 0:
                continue
            centers.append(index + (offset - (len(mechanisms) - 1) / 2) * width)
            medians.append(float(np_median_ms(values)))
            lows.append(float(np_percentile_ms(values, 5)))
            highs.append(float(np_percentile_ms(values, 95)))
        if not centers:
            continue
        yerr = [
            [median - low for median, low in zip(medians, lows, strict=True)],
            [high - median for median, high in zip(medians, highs, strict=True)],
        ]
        axis.errorbar(
            centers,
            medians,
            yerr=yerr,
            fmt=style["marker"],
            color=style["color"],
            linestyle="none",
            label=style["label"],
            capsize=3,
        )
    axis.set_xticks(range(len(scenarios)), scenarios)
    axis.set_ylabel("Validation time (ms)")
    axis.set_title("Host-specific validation time")
    axis.legend(frameon=False, ncol=2)
    figure.text(0.01, 0.01, host_note, fontsize=7)
    return save_figure(figure, stem)


def np_median_ms(values) -> float:
    import numpy as np

    return float(np.median(values) / 1_000_000)


def np_percentile_ms(values, percentile: float) -> float:
    import numpy as np

    return float(np.percentile(values, percentile) / 1_000_000)


def _tex_number(value: object) -> str:
    if value is None:
        return ""
    try:
        number = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return ""
    if number != number:
        return ""
    return f"{number:.4f}"


def write_latex_table(summary, metric: str, path: Path, caption: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if summary is None or summary.empty:
        path.write_text(
            "% No experiment results available. This table was not filled with invented numbers.\n",
            encoding="utf-8",
        )
        return
    subset = summary.loc[(summary["metric"] == metric) & (summary["status"] == "ok")].copy()
    lines = [
        "% Generated from recorded experiment output. Review before citing.",
        "\\begin{table}",
        "\\caption{" + caption + "}",
        "\\begin{tabular}{llrrrr}",
        "Volatility & Mechanism & Mean & Median & CI low & CI high \\\\",
        "\\hline",
    ]
    if subset.empty:
        lines.append("\\multicolumn{6}{l}{No defined values for this metric.} \\\\")
    else:
        for row in subset.sort_values(["volatility_bp", "mechanism"]).itertuples(index=False):
            lines.append(
                f"{row.volatility_bp / 100:.1f}\\% & {row.mechanism} & {_tex_number(row.mean)} & "
                f"{_tex_number(row.median)} & {_tex_number(getattr(row, 'ci95_low', None))} & "
                f"{_tex_number(getattr(row, 'ci95_high', None))} \\\\"
            )
    lines.extend(["\\end{tabular}", "\\end{table}", ""])
    path.write_text("\n".join(lines), encoding="utf-8")
