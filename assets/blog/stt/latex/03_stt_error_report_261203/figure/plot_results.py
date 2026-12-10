#!/usr/bin/env python3
"""Draw report-width vector figures from the aggregate CSV files."""

import csv
from pathlib import Path
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


FIGURES = Path(__file__).resolve().parent
DATA = FIGURES.parent / "data"
METRICS = (("cer", "CER"), ("wer", "WER"), ("similarity", "Mean similarity"))
LENGTH_GROUPS = ("≤10", "10–20", "20–30", "30–60", "60–120", ">120")
METRIC_COLORS = ("#146C94", "#A34B17", "#187A6D")
METRIC_MARKERS = ("o", "s", "^")
SPEECH_AXIS = "Human speech duration (s)"
TAIL_AXIS = "Maximum additional audio after speech (s)"


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def draw_metric(ax, rows, metric_index):
    metric, label = METRICS[metric_index]
    values = [float(row[f"{metric}_percent"] or "nan") for row in rows]
    ax.plot(range(len(rows)), values, color=METRIC_COLORS[metric_index], marker=METRIC_MARKERS[metric_index],
            label=label, markersize=3.5, linewidth=1.5)


def format_axis(ax, ticks):
    ax.set_xticks(range(len(ticks)), ticks)
    ax.tick_params(axis="both", length=2.5, color="#6a7781")
    ax.grid(axis="y", color="#e2e8ec", linewidth=0.65)
    ax.set_axisbelow(True)


def plot_tail_comparison(first, second, filename, series_labels):
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.2), layout="constrained")
    tails = [row["nominal_tail_seconds"] for row in first]
    for (metric, label), ax in zip(METRICS, axes):
        ax.plot([float(row[f"{metric}_percent"]) for row in first], "o-", color="#146C94",
                label=series_labels[0], markersize=3.5, linewidth=1.5)
        ax.plot([float(row[f"{metric}_percent"]) for row in second], "s--", color="#A34B17",
                label=series_labels[1], markersize=3.5, linewidth=1.5)
        ax.set_title(f"{label} (%)", loc="left", fontweight="semibold")
        format_axis(ax, tails)
        ax.locator_params(axis="y", nbins=5)
        ax.margins(y=.15)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncol=len(labels), frameon=False)
    fig.supxlabel(TAIL_AXIS, fontsize=9)
    fig.savefig(FIGURES / filename)
    plt.close(fig)


def plot_server_local(rows):
    project = Path(__file__).resolve().parents[3]
    sys.path.insert(0, str(project / "code/02_fine_tuning"))
    from stt_evaluation.cer_breakdown import ERROR_TYPES, plot_error_profiles

    runs = (("pro6000", "Pro6000"), ("local", "RTX 5090"))
    comparison = {}
    for run, _ in runs:
        comparison[run] = [
            {"nominal_tail_seconds": row["tail"],
             **{f"{metric}_percent": row[f"{run}_{metric}_percent"] for metric, _ in METRICS}}
            for row in rows
        ]
    plot_tail_comparison(comparison["pro6000"], comparison["local"],
                         "pro6000_vs_local_scores.pdf", ("Pro6000", "RTX 5090"))

    lookup = {
        (index, metric): {run: float(row[f"{run}_{metric}_percent"]) for run, _ in runs}
        for index, row in enumerate(rows)
        for metric in ("cer", *ERROR_TYPES)
    }
    plot_error_profiles(lookup, [row["tail"] for row in rows], FIGURES, "pro6000_vs_local_cer",
                        TAIL_AXIS, panels=runs, formats=("pdf",))


def plot_metric_panels(rows, tick_labels, x_label, filename, *, rotate=False):
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.0), layout="constrained")
    for index, ax in enumerate(axes):
        draw_metric(ax, rows, index)
        ax.set_title(f"{METRICS[index][1]} (%)", loc="left", fontweight="semibold")
        format_axis(ax, tick_labels)
        if rotate:
            ax.tick_params(axis="x", labelrotation=35)
        ax.locator_params(axis="y", nbins=5)
        ax.margins(y=.14)

    fig.supxlabel(x_label, fontsize=9)
    fig.savefig(FIGURES / filename)
    plt.close(fig)


def plot_duration_by_tail(rows):
    lookup = {(int(row["nominal_tail_seconds"]), row["speech_duration_group_seconds"]): row for row in rows}
    fig, axes = plt.subplots(4, 2, figsize=(6.3, 7.0), sharex=True, sharey=True, layout="constrained")
    for tail, ax in enumerate(axes.flat[:7]):
        condition = [lookup[tail, group] for group in LENGTH_GROUPS]
        for index in range(len(METRICS)):
            draw_metric(ax, condition, index)
        ax.set_title(f"{tail} s after speech", loc="left", fontweight="semibold")
        format_axis(ax, LENGTH_GROUPS)
        ax.set_yticks((0, 25, 50, 75, 100))
        ax.set_ylim(0, 103)
    axes[2, 1].tick_params(axis="x", labelbottom=True)
    axes[3, 1].set_axis_off()

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="outside upper center", ncol=len(labels), frameon=False)
    fig.supylabel("Score (%)", fontsize=9)
    fig.supxlabel(SPEECH_AXIS, fontsize=9)
    fig.savefig(FIGURES / "error_rates_by_speech_duration_and_tail.pdf")
    plt.close(fig)


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 9,
                         "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
    overall = sorted(read_csv("error_rates_by_tail.csv"), key=lambda row: int(row["nominal_tail_seconds"]))
    speaker_means = sorted(read_csv("speaker_mean_by_tail.csv"), key=lambda row: int(row["nominal_tail_seconds"]))
    pooled = {row["speech_duration_group_seconds"]: row for row in read_csv("error_rates_by_speech_duration.csv")}
    plot_tail_comparison(overall, speaker_means, "error_trends_by_tail.pdf",
                         ("All responses", "Mean across participants"))
    plot_server_local(sorted(read_csv("pro6000_vs_local.csv"), key=lambda row: int(row["tail"])))
    plot_metric_panels([pooled[group] for group in LENGTH_GROUPS], LENGTH_GROUPS, SPEECH_AXIS,
                       "error_rates_by_speech_duration.pdf", rotate=True)
    plot_duration_by_tail(read_csv("error_rates_by_speech_duration_and_tail.csv"))


if __name__ == "__main__":
    main()
