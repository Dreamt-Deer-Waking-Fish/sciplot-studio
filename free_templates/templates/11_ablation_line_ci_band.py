"""
Multi-Seed Ablation Training Curves with 95% Shaded Confidence Bands
Journal Style: NeurIPS | SciPlot Studio Pro (Template #11)
Usage: python templates/11_ablation_line_ci_band.py [--out output.png] [--dpi 600] [--vector]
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
from sklearn.metrics import roc_curve, auc, precision_recall_curve, average_precision_score, confusion_matrix
from sklearn.calibration import calibration_curve

from utils.sciplot_fonts import apply_journal_style, save_pub_figure, get_project_paths

def build_figure() -> plt.Figure:
    colors = apply_journal_style("neurips")
    _, _, data_dir, _ = get_project_paths()
    df = pd.read_csv(data_dir / "training_curves.csv")

    fig, ax = plt.subplots(figsize=(5.1, 3.2))
    variants = ["Full Model (Ours)", "w/o Contrastive Loss", "w/o Curriculum", "Vanilla Transformer"]
    markers = ["o", "s", "^", "D"]

    for idx, v in enumerate(variants):
        sub = df[df["variant"] == v].groupby("epoch")["val_acc"].agg(["mean", "sem"]).reset_index()
        ci = 1.96 * sub["sem"]
        ax.plot(
            sub["epoch"], sub["mean"] * 100, color=colors[idx], lw=2.0 if idx == 0 else 1.5,
            marker=markers[idx], markevery=8, markersize=4.5, label=v
        )
        ax.fill_between(sub["epoch"], (sub["mean"] - ci) * 100, (sub["mean"] + ci) * 100, color=colors[idx], alpha=0.16, lw=0)

    ax.annotate(
        "+4.7% over strongest ablation",
        xy=(96, 92.2), xytext=(55, 68),
        arrowprops=dict(arrowstyle="->", color=colors[0], lw=1.1, connectionstyle="arc3,rad=0.18"),
        fontsize=7.6, fontweight="bold", color=colors[0],
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=colors[0], lw=0.75)
    )
    ax.set_xlabel("Training Epoch")
    ax.set_ylabel("Validation Accuracy (%)")
    ax.set_xlim(0, 100)
    ax.set_ylim(30, 98)
    ax.set_title("Ablation Study Convergence Curves (Mean ± 95% CI, 7 Seeds)")
    ax.legend(loc="lower right", frameon=True)
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "11_ablation_line_ci_band.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
