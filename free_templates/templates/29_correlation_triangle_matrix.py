"""
Hybrid Lower-Bubble / Upper-Numeric Correlation Matrix with p-Stars
Journal Style: Nature | SciPlot Studio Pro (Template #29)
Usage: python templates/29_correlation_triangle_matrix.py [--out output.png] [--dpi 600] [--vector]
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
import matplotlib.patches as patches
from matplotlib.path import Path as MplPath
from scipy import stats
from sklearn.decomposition import PCA

from utils.sciplot_fonts import apply_journal_style, save_pub_figure, get_project_paths

def build_figure() -> plt.Figure:
    apply_journal_style("nature")
    _, _, data_dir, _ = get_project_paths()
    df = pd.read_csv(data_dir / "correlation_features.csv").drop(columns=["cohort"])
    cols = list(df.columns)
    n = len(cols)
    r_mat = np.zeros((n, n))
    p_mat = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            r, p = stats.pearsonr(df.iloc[:, i], df.iloc[:, j])
            r_mat[i, j], p_mat[i, j] = r, p

    fig, ax = plt.subplots(figsize=(4.9, 4.3))
    cmap = plt.colormaps["RdBu_r"]
    norm = plt.Normalize(-1, 1)

    for i in range(n):
        for j in range(n):
            r, p = r_mat[i, j], p_mat[i, j]
            if i == j:
                ax.text(j, i, cols[i], ha="center", va="center", fontsize=6.6, fontweight="bold", color="#0F172A")
            elif i > j:
                # Lower triangle: proportional colored circles
                rad = 0.42 * np.sqrt(abs(r))
                circ = patches.Circle((j, i), radius=rad, facecolor=cmap(norm(r)), edgecolor="#334155", lw=0.45)
                ax.add_patch(circ)
            else:
                # Upper triangle: exact r + significance stars
                stars = "***" if p < 0.001 else ("**" if p < 0.01 else ("*" if p < 0.05 else ""))
                ax.text(j, i, f"{r:.2f}\n{stars}", ha="center", va="center", fontsize=6.4,
                        color=cmap(norm(r)) if abs(r) > 0.35 else "#475569", fontweight="bold" if stars else "normal")

    ax.set_xlim(-0.55, n - 0.45)
    ax.set_ylim(n - 0.45, -0.55)
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(cols, rotation=35, ha="right", fontsize=7.0)
    ax.set_yticklabels(cols, fontsize=7.0)
    ax.set_aspect("equal")
    for k in np.arange(-0.5, n, 1.0):
        ax.axhline(k, color="#E2E8F0", lw=0.5)
        ax.axvline(k, color="#E2E8F0", lw=0.5)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    cbar = fig.colorbar(sm, ax=ax, fraction=0.042, pad=0.03)
    cbar.set_label("Pearson $r$", fontsize=7.5)
    ax.set_title("Biomarker Correlation Matrix (Lower: Circle Size, Upper: $r$ & $p$)")
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "29_correlation_triangle_matrix.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
