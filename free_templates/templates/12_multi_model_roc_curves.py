"""
Multi-Model ROC Curves with AUC Scores and High-Sensitivity Zoom Inset
Journal Style: Lancet | SciPlot Studio Pro (Template #12)
Usage: python templates/12_multi_model_roc_curves.py [--out output.png] [--dpi 600] [--vector]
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
    colors = apply_journal_style("lancet")
    _, _, data_dir, _ = get_project_paths()
    df = pd.read_csv(data_dir / "model_predictions.csv")
    y_true = df["y_true"].values
    models = [
        ("SciFormer (Ours)", "SciFormer_prob"),
        ("XGBoost", "XGBoost_prob"),
        ("Random Forest", "RandomForest_prob"),
        ("Logistic Reg.", "LogisticReg_prob"),
    ]

    fig, ax = plt.subplots(figsize=(4.6, 3.8))
    axins = ax.inset_axes([0.46, 0.14, 0.48, 0.44])

    for i, (label, col) in enumerate(models):
        fpr, tpr, _ = roc_curve(y_true, df[col].values)
        score = auc(fpr, tpr)
        ax.plot(fpr, tpr, color=colors[i], lw=2.0 if i == 0 else 1.5, label=f"{label} (AUC = {score:.3f})")
        axins.plot(fpr, tpr, color=colors[i], lw=1.7 if i == 0 else 1.2)

    ax.plot([0, 1], [0, 1], color="#94A3B8", ls="--", lw=1.0, label="Chance (AUC = 0.500)")
    axins.set_xlim(0.0, 0.25)
    axins.set_ylim(0.65, 1.00)
    axins.tick_params(labelsize=6.2)
    axins.grid(True, ls=":", lw=0.5, color="#CBD5E1")
    ax.indicate_inset_zoom(axins, edgecolor="#64748B", lw=0.8)

    ax.set_xlabel("False Positive Rate (1 − Specificity)")
    ax.set_ylabel("True Positive Rate (Sensitivity)")
    ax.set_title("Multi-Model Receiver Operating Characteristic (ROC)")
    ax.legend(loc="lower right", bbox_to_anchor=(0.99, 0.60), fontsize=6.9, frameon=True, facecolor="white", edgecolor="#E2E8F0")
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "12_multi_model_roc_curves.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
