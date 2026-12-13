"""
Bilingual CN+EN Mixed Font (宋体 SimSun + Times New Roman) Dissertation Showcase
Journal Style: Nature + GB/T Dissertation | SciPlot Studio Pro (Template #44)
Usage: python templates/44_chinese_english_mixed_font_showcase.py [--out output.png] [--dpi 600] [--vector]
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
from scipy import signal

from utils.sciplot_fonts import (
    apply_journal_style,
    configure_mixed_cjk_fonts,
    save_pub_figure,
    add_panel_label,
    get_project_paths,
)

def build_figure() -> plt.Figure:
    colors = apply_journal_style("nature", font_mode="cjk_thesis")
    configure_mixed_cjk_fonts("cjk_thesis")

    x = np.linspace(-2.5, 4.5, 180)
    y1 = 0.88 / (1.0 + np.exp(-1.35 * (x - 0.6))) + 0.06
    y2 = 0.76 / (1.0 + np.exp(-1.15 * (x - 1.1))) + 0.05
    y1_ci = 0.032 + 0.015 * np.exp(-((x - 0.8) ** 2) / 3.0)
    y2_ci = 0.038 + 0.015 * np.exp(-((x - 1.2) ** 2) / 3.0)

    fig, ax = plt.subplots(figsize=(5.1, 3.2))
    ax.plot(x, y1 * 100, color=colors[0], lw=1.9, label="本文方法 SciFormer (R² = 0.984)")
    ax.fill_between(x, (y1 - y1_ci) * 100, (y1 + y1_ci) * 100, color=colors[0], alpha=0.16)
    ax.plot(x, y2 * 100, color=colors[3], lw=1.7, ls="--", label="基线模型 Baseline (R² = 0.941)")
    ax.fill_between(x, (y2 - y2_ci) * 100, (y2 + y2_ci) * 100, color=colors[3], alpha=0.14)

    ax.axvline(0.0, color="#64748B", ls=":", lw=0.9)
    ax.annotate(
        "零负号乱码验证\nx = -2.0 dB, Δ = +12.6%",
        xy=(1.5, 76.0), xytext=(-2.2, 65.0),
        arrowprops=dict(arrowstyle="->", color=colors[0], lw=1.0),
        fontsize=7.6, bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=colors[0], lw=0.8)
    )

    ax.set_xlabel("信噪比增益 SNR (dB，含负数刻度检验)")
    ax.set_ylabel("系统识别准确率 Accuracy (%)")
    ax.set_title("中英文宋体 + Times New Roman 混排顶刊规范样例 (600 DPI 矢量)", fontweight="normal")
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E1")
    ax.grid(True, color="#E5E7EB", ls="--", lw=0.55)
    fig.tight_layout()
    return fig


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(get_project_paths()[3] / "44_chinese_english_mixed_font_showcase.png"))
    parser.add_argument("--dpi", type=int, default=240)
    parser.add_argument("--vector", action="store_true")
    args = parser.parse_args()
    save_pub_figure(build_figure(), args.out, dpi=args.dpi, also_vector=args.vector)


if __name__ == "__main__":
    main()
