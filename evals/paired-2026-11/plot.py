"""Render the README timing chart from the public records. Requires matplotlib."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt

STUDY = Path(__file__).resolve().parent
OUTPUT = STUDY / "elapsed-time.png"


def main():
    runs = json.loads((STUDY / "results.json").read_text(encoding="utf-8"))["runs"]
    fig, ax = plt.subplots(figsize=(7.4, 3.3), layout="constrained")
    fig.set_facecolor("#f7f8fc")
    ax.set_facecolor("#f7f8fc")
    colors = {"plain": "#536784", "amc": "#6743ad"}
    labels = {"plain": "Ordinary agent", "amc": "With AMC"}
    positions = {"plain": 0.16, "amc": -0.16}
    for arm in ("plain", "amc"):
        totals = [
            sum(r["elapsed_seconds"] for r in runs if r["arm"] == arm and r["host"] == model) / 60
            for model in ("luna", "haiku")
        ]
        bars = ax.barh([1 + positions[arm], positions[arm]], totals, height=0.23,
                       color=colors[arm], label=labels[arm], zorder=3)
        ax.bar_label(bars, labels=[f"{value:.1f}" for value in totals], padding=5, fontsize=11)

    ax.set_yticks([1, 0], ["Luna (high)", "Haiku"], fontsize=12)
    ax.set_ylim(-0.5, 1.5)
    ax.set_xlim(left=0, right=ax.get_xlim()[1] * 1.11)
    ax.set_xlabel("Total elapsed minutes across three tasks", fontsize=11)
    ax.grid(axis="x", color="#dbe0e9", zorder=0)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=6)
    fig.legend(*ax.get_legend_handles_labels(), loc="outside upper center", ncols=2, frameon=False)
    fig.savefig(OUTPUT, dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
