"""
RNA-Seq Differential Expression Volcano Plot with Gene Callouts
Journal Style: Nature | SciPlot Studio Pro (Template #21)
Usage: python templates/21_volcano_diff_expression.py [--out output.png] [--dpi 600] [--vector]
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
from scipy import stats, optimize
from scipy.cluster import hierarchy

from utils.sciplot_fonts import apply_journal_style, save_pub_figure, get_project_paths

def build_figure() -> plt.Figure:
    colors = apply_journal_style("nature")
    _, _, data_dir, _ = get_project_paths()
    df = pd.read_csv(data_dir / "diff_expression_rnaseq.csv")
    df["nlog10p"] = -np.log10(np.clip(df["padj"].values, 1e-12, 1.0))

    fc_thr = 1.0
    p_thr = -np.log10(0.05)
    up = (df["log2FoldChange"] >= fc_thr) & (df["nlog10p"] >= p_thr)
    dn = (df["log2FoldChange"] <= -fc_thr) & (df["nlog10p"] >= p_thr)
    ns = ~(up | dn)

    fig, ax = plt.subplots(figsize=(5.0, 3.5))
    ax.scatter(df.loc[ns, "log2FoldChange"], df.loc[ns, "nlog10p"], s=9, color="#CBD5E1", alpha=0.65, lw=0, label=f"NS (n={ns.sum()})")
    ax.scatter(df.loc[dn, "log2FoldChange"], df.loc[dn, "nlog10p"], s=14, color=colors[3], alpha=0.82, lw=0, label=f"Down (n={dn.sum()})")
    ax.scatter(df.loc[up, "log2FoldChange"], df.loc[up, "nlog10p"], s=14, color=colors[0], alpha=0.85, lw=0, label=f"Up (n={up.sum()})")

    ax.axvline(fc_thr, color="#475569", ls="--", lw=0.8)
    ax.axvline(-fc_thr, color="#475569", ls="--", lw=0.8)
    ax.axhline(p_thr, color="#475569", ls="--", lw=0.8)

    # Annotate top 8 significant named genes with non-overlapping vertical offsets
    top_hits = df[(up | dn) & (~df["gene"].str.startswith("GENE"))].nlargest(8, "nlog10p")
    for k, (_, row) in enumerate(top_hits.iterrows()):
        dx = 0.25 if row["log2FoldChange"] > 0 else -0.25
        ha = "left" if row["log2FoldChange"] > 0 else "right"
        dy = 0.25 if (k % 2 == 0) else -0.35
        ax.annotate(
            row["gene"],
            xy=(row["log2FoldChange"], row["nlog10p"]),
            xytext=(row["log2FoldChange"] + dx, row["nlog10p"] + dy),
            fontsize=6.9, fontweight="bold", ha=ha, color="#0F172A",
            arrowprops=dict(arrowstyle="-", color="#64748B", lw=0.6)
        )

    ax.set_xlabel("$\\log_2$ Fold Change (Treated / Control)")
    ax.set_ylabel("$-\\log_{10}(\\mathrm{Adjusted\\ } p\\text{-value})$")
    ax.set_title("Differential Gene Expression Volcano Plot")
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=7.0)
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "21_volcano_diff_expression.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
