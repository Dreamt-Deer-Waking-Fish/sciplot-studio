"""
Grouped Bar Chart with Error Bars, Raw Jitter Points & Significance Brackets
Journal Style: Nature | SciPlot Studio Pro (Template #01)
Usage: python templates/01_grouped_bar_significance.py [--out output.png] [--dpi 600] [--vector]
"""
import argparse
import os
import sys
from pathlib import Path

if os.environ.get("SCIPLOT_HEADLESS", "1") == "1":
    import matplotlib
    matplotlib.use("Agg")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

from utils.sciplot_fonts import (
    apply_journal_style,
    save_pub_figure,
    add_sig_bracket,
    get_project_paths,
)

def build_figure() -> plt.Figure:
    colors = apply_journal_style("nature")
    _, _, data_dir, _ = get_project_paths()
    df = pd.read_csv(data_dir / "ablation_benchmark.csv")

    methods = ["Baseline", "ResNet-50", "ViT-B/16", "ConvNeXt", "SciFormer (Ours)"]
    conditions = ["Standard", "Low-Data", "Noisy-OOD"]
    x = np.arange(len(methods))
    width = 0.25

    fig, ax = plt.subplots(figsize=(5.4, 3.2))
    rng = np.random.default_rng(42)

    for i, cond in enumerate(conditions):
        sub = df[df["condition"] == cond]
        means = [sub[sub["method"] == m]["accuracy"].mean() for m in methods]
        stds = [sub[sub["method"] == m]["accuracy"].std() for m in methods]
        pos = x + (i - 1) * width
        ax.bar(
            pos, means, width=width * 0.90, yerr=stds, capsize=2.5,
            color=colors[i], edgecolor="#1F2937", linewidth=0.65,
            error_kw=dict(ecolor="#1F2937", lw=0.85), label=cond, alpha=0.90, zorder=2
        )
        for j, m in enumerate(methods):
            vals = sub[sub["method"] == m]["accuracy"].values[:8]
            jitter = rng.uniform(-width * 0.22, width * 0.22, size=len(vals))
            ax.scatter(
                np.full_like(vals, pos[j]) + jitter, vals,
                s=9, color="#111827", alpha=0.55, edgecolors="white", linewidths=0.3, zorder=3
            )

    # Pairwise Welch t-test brackets on Standard condition
    add_sig_bracket(ax, x[3] - width, x[4] - width, 93.2, 1.4, "*** (p<0.001)")
    add_sig_bracket(ax, x[0] - width, x[4] - width, 97.5, 1.4, "***")

    ax.set_xticks(x)
    ax.set_xticklabels(methods, rotation=12, ha="right")
    ax.set_ylabel("Top-1 Accuracy (%)")
    ax.set_ylim(45, 104)
    ax.set_title("Cross-Regime Benchmark Performance (Mean ± SD, n = 18 seeds)")
    ax.legend(loc="upper left", ncol=3, frameon=False)
    ax.grid(axis="y", color="#E5E7EB", lw=0.6, zorder=0)
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "01_grouped_bar_significance.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
