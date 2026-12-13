"""
SciPlot Studio Pro — Cross-Platform Publication Typography & Export Helper
==========================================================================
Solves the top 3 headaches in Matplotlib / Seaborn paper figures:
1. Mixed Chinese + English fonts (SimSun / Songti for CJK + Times New Roman for ASCII/digits)
   with zero missing-glyph tofu boxes across Windows / macOS / Linux.
2. Minus-sign rendering fix (axes.unicode_minus = False) & STIX math typography.
3. True 600 DPI publication export with editable TrueType fonts in PDF/SVG
   (pdf.fonttype = 42, svg.fonttype = 'none') for Adobe Illustrator / Inkscape post-editing.
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable, List, Optional, Tuple

import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt

# Authentic journal color palettes (curated for contrast & colorblind accessibility)
PALETTES = {
    "nature": ["#E64B35", "#4DBBD5", "#00A087", "#3C5488", "#F39B7F", "#8491B4", "#91D1C2", "#DC0000", "#7E6148"],
    "science": ["#3B4992", "#EE0000", "#008B45", "#631879", "#008280", "#BB0021", "#5F559B", "#A20056", "#808180"],
    "cell": ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#332288", "#882255"],
    "ieee": ["#004488", "#DDAA33", "#BB5566", "#228833", "#66CCEE", "#AA3377", "#4477AA", "#EE6677"],
    "neurips": ["#2563EB", "#EA580C", "#059669", "#DC2626", "#7C3AED", "#0891B2", "#D97706", "#DB2777"],
    "lancet": ["#00468B", "#ED0000", "#42B540", "#0099B4", "#925E9F", "#FDAF91", "#AD002A", "#ADB6B6"],
}


def get_project_paths() -> Tuple[Path, Path, Path, Path]:
    """Return (root_dir, styles_dir, datasets_dir, gallery_dir)."""
    root = Path(__file__).resolve().parent.parent
    return root, root / "styles", root / "datasets", root / "gallery"


def _installed_fonts() -> set:
    return {f.name for f in fm.fontManager.ttflist}


def configure_mixed_cjk_fonts(mode: str = "sans") -> List[str]:
    """
    Configure Matplotlib per-glyph font fallback so English/numbers use crisp
    Times New Roman / Arial while Chinese characters cleanly fall back to
    SimSun / Songti / Microsoft YaHei / Noto CJK without missing-glyph warnings.

    Parameters
    ----------
    mode : {'sans', 'serif', 'cjk_thesis'}
        - 'sans': Arial/Helvetica + Microsoft YaHei / Noto Sans SC (Nature/Science/Cell/NeurIPS)
        - 'serif': Times New Roman + SimSun / STSong / Noto Serif SC (IEEE/dissertations)
        - 'cjk_thesis': Strict Times New Roman (ASCII) + SimSun/STSong (Chinese) + STIX math
    """
    available = _installed_fonts()

    if mode in ("serif", "cjk_thesis"):
        # Prefer standard weights first to avoid variable-font weight warnings on Windows
        primary = ["Times New Roman", "SimSun", "STSong", "Songti SC", "DejaVu Serif"]
        chosen = [f for f in primary if f in available]
        if not any(c in chosen for c in ("SimSun", "STSong", "Songti SC")):
            for extra in ("Noto Serif SC", "Noto Serif CJK SC"):
                if extra in available:
                    chosen.append(extra)
        chosen = chosen or ["DejaVu Serif"]
        # Passing a list directly to font.family enables true per-glyph fallback in Matplotlib 3.6+
        # so ASCII/digits use Times New Roman while CJK glyphs seamlessly use SimSun / STSong!
        mpl.rcParams["font.family"] = chosen
        mpl.rcParams["font.serif"] = chosen
        mpl.rcParams["mathtext.fontset"] = "stix"
    else:
        primary = ["Arial", "Helvetica", "Microsoft YaHei", "PingFang SC", "DejaVu Sans"]
        chosen = [f for f in primary if f in available]
        if not any(c in chosen for c in ("Microsoft YaHei", "PingFang SC")):
            for extra in ("Noto Sans SC", "Noto Sans CJK SC", "SimHei"):
                if extra in available:
                    chosen.append(extra)
        chosen = chosen or ["DejaVu Sans"]
        mpl.rcParams["font.family"] = chosen
        mpl.rcParams["font.sans-serif"] = chosen
        mpl.rcParams["mathtext.fontset"] = "dejavusans"

    mpl.rcParams["axes.unicode_minus"] = False
    mpl.rcParams["pdf.fonttype"] = 42
    mpl.rcParams["ps.fonttype"] = 42
    mpl.rcParams["svg.fonttype"] = "none"
    return chosen


def apply_journal_style(journal: str = "nature", font_mode: Optional[str] = None) -> List[str]:
    """Apply one of the 6 bundled .mplstyle sheets and return its hex color palette."""
    key = journal.lower().strip()
    _, styles_dir, _, _ = get_project_paths()
    style_path = styles_dir / f"{key}.mplstyle"
    plt.rcdefaults()
    if style_path.exists():
        plt.style.use(str(style_path))
    if font_mode is None:
        font_mode = "serif" if key == "ieee" else "sans"
    configure_mixed_cjk_fonts(mode=font_mode)
    return PALETTES.get(key, PALETTES["nature"])


def add_panel_label(ax: plt.Axes, label: str = "a", x: float = -0.14, y: float = 1.07, fontsize: float = 11.0) -> None:
    """Add bold lowercase/uppercase Nature-style panel identifier (a, b, c...)."""
    ax.text(
        x, y, label,
        transform=ax.transAxes,
        fontsize=fontsize,
        fontweight="bold",
        va="top",
        ha="left",
        color="#111111",
    )


def add_sig_bracket(
    ax: plt.Axes,
    x1: float,
    x2: float,
    y: float,
    h: float,
    text: str = "***",
    color: str = "#222222",
    lw: float = 0.9,
    fontsize: float = 7.8,
) -> None:
    """Draw a crisp publication significance bracket between x1 and x2."""
    ax.plot([x1, x1, x2, x2], [y, y + h, y + h, y], lw=lw, color=color, clip_on=False)
    ax.text(
        (x1 + x2) * 0.5,
        y + h + h * 0.15,
        text,
        ha="center",
        va="bottom",
        color=color,
        fontsize=fontsize,
        fontweight="bold" if "*" in text else "normal",
    )


def save_pub_figure(
    fig: plt.Figure,
    out_path: os.PathLike | str,
    dpi: int = 300,
    also_vector: bool = False,
) -> List[Path]:
    """
    Save figure cleanly at publication resolution.
    Pass `also_vector=True` to additionally export 600 DPI editable PDF & SVG.
    """
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    saved: List[Path] = []

    fig.savefig(target, dpi=dpi, bbox_inches="tight", facecolor="white")
    saved.append(target)

    if also_vector:
        stem = target.with_suffix("")
        for ext in (".pdf", ".svg"):
            vec_path = stem.with_suffix(ext)
            fig.savefig(vec_path, dpi=600, bbox_inches="tight", facecolor="white")
            saved.append(vec_path)

    plt.close(fig)
    return saved
