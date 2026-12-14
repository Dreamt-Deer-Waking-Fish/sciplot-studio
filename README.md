# SciPlot Studio — Top-Journal Matplotlib & Seaborn Palette, CJK Mixed-Font & Code Generator

**Live Free Interactive Web App**: **https://dreamt-deer-waking-fish.github.io/sciplot-studio/**  
中文说明文档：[README_CN.md](README_CN.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB.svg)](#quick-start)
[![Journals](https://img.shields.io/badge/Styles-Nature%20%7C%20Science%20%7C%20Cell%20%7C%20IEEE%20%7C%20NeurIPS%20%7C%20Lancet-E64B35.svg)](https://dreamt-deer-waking-fish.github.io/sciplot-studio/)

> **Stop submitting default blue-and-orange Matplotlib plots to Nature, IEEE, NeurIPS, or your thesis committee.**  
> SciPlot Studio gives researchers an instant, zero-upload interactive palette & code workbench + solves the classic **Chinese `SimSun` (宋体) + English `Times New Roman` per-glyph mixed font**, minus-sign box bug, and **600 DPI editable vector PDF/SVG (`pdf.fonttype = 42`)** export.

---

## Before vs. After (Real Python Output)

![Before vs After SciPlot Studio Nature Style](assets/before_after_comparison.png)

---

## What Is Included Free in This Repository (MIT)

1. **Interactive Bilingual Web App (`index.html`)** — Hosted live on [GitHub Pages](https://dreamt-deer-waking-fish.github.io/sciplot-studio/) (100% zero-CDN, loads instantly worldwide):
   - 6 calibrated top-journal presets: **Nature (NPG)**, **Science (AAAS)**, **Cell (Okabe-Ito colorblind-safe)**, **IEEE Transactions**, **NeurIPS / ICML**, **The Lancet**.
   - 8 core free chart types with live SVG preview + 1-click copyable runnable Python & `.mplstyle` export.
   - Solved per-glyph CJK + Times New Roman typography (`plt.rcParams["font.family"] = ["Times New Roman", "SimSun", "STSong", "DejaVu Serif"]`).
2. **6 Runnable Starter Python Templates (`free_templates/`)**:
   - `01_grouped_bar_significance.py` — Grouped bar + SD error bars + jitter points + significance brackets
   - `11_ablation_line_ci_band.py` — Multi-seed ablation curves + 95% CI ribbons
   - `12_multi_model_roc_curves.py` — Multi-model ROC + AUC + zoom inset
   - `21_volcano_diff_expression.py` — RNA-seq differential expression Volcano plot
   - `29_correlation_triangle_matrix.py` — Lower-circle / upper-numeric correlation matrix with p-stars
   - `44_chinese_english_mixed_font_showcase.py` — Bilingual CN+EN SimSun + Times New Roman 600 DPI showcase
3. **Free Companion Userscript (`userscript/scholar-arxiv-helper.user.js`)**:
   - 100% open-source, un-obfuscated Tampermonkey/Violentmonkey script for **arXiv** & **Google Scholar**: 1-click **GB/T 7714** & **BibTeX** citation copy + 1-click **HTML paper table → CSV** export.

### Quick Start
```bash
git clone https://github.com/Dreamt-Deer-Waking-Fish/sciplot-studio.git
cd sciplot-studio
pip install matplotlib seaborn numpy pandas scipy scikit-learn
python free_templates/templates/01_grouped_bar_significance.py --dpi 600 --vector
python free_templates/templates/44_chinese_english_mixed_font_showcase.py --dpi 600 --vector
```

---

## SciPlot Studio Pro — All 45 Verified Templates + 10 Editable Architecture Diagrams

Need the full publication arsenal across **AI/ML, Bioinformatics, Clinical Biostatistics, Econometrics, Engineering, and Multi-Panel Nature Layouts**? Every single thumbnail below was genuinely rendered by running our 45 verified Python scripts (45/45 passing):

![All 45 Verified SciPlot Studio Pro Charts](assets/contact_sheet_45_web.jpg)

### Plus 10 Editable Non-Empirical Architecture & System Diagram Packs (SVG + 300 DPI PNG)
100% compliant with *Nature*, *Science*, *Cell*, and *IEEE* AI figure policies (strictly conceptual schematics for Method Figures & Graphical Abstracts—open directly in PowerPoint, Illustrator, or Draw.io to edit all text & colors):

![10 Editable Conceptual Diagram Packs](assets/diagram_pack_preview.png)

### Instant Download & 24h Custom Redraw Service

| Edition | What You Get | Price | Link |
| :--- | :--- | :---: | :--- |
| **Free Open Source** | Online 8-chart Studio + 6 starter `.py` scripts + Scholar/arXiv userscript | **Free (MIT)** | [Live Web App](https://dreamt-deer-waking-fish.github.io/sciplot-studio/) |
| **🔥 2026 6-in-1 All-Access Pass (Limited Early Bird)** | **Includes ALL 45 SciPlot Pro templates + 10 vector diagrams** PLUS 5 more offline Pro tools (BillWrapped, InvoiceMerge v2, Vault/Dev Wrapped, RuleForge AI Kit) | **¥9.90** *(~$1.50 USD · Save 93%)* | [**Get 6-in-1 Pass (Stripe) →**](https://xiaostarfire.com/creators/novadev-studio/products/novadev-2026-all-access-pass/?lang=en) |
| **SciPlot Studio Pro v1.0** | **45 runnable `.py` templates** + **6 `.mplstyle`** + CJK/Times font engine + 9 CSVs + 45 rendered PNGs + zero-CDN offline gallery + **10 editable vector architecture diagram packs** | **¥29.90** *(~$4.50 USD)* | [**Get Pro Pack (Stripe) →**](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-studio-pro-v1/?lang=en) |
| **🎨 24h Urgent Figure Redraw (#1 Most Popular)** | **2 custom data plots / architecture diagrams** redrawn at 600 DPI in 12–24h (preview watermarked PNG first, pay on approval!) + reproducible Python source + **ALL 45 Pro templates FREE** | **¥99.00** *(~$14.80 USD)* | [**Order 24h Redraw (Stripe) →**](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-redraw-service-v1/?lang=en) |

> **International Buyers**: All links above open directly in **English (`?lang=en`)** with **Stripe Credit/Debit Card & Apple Pay guest checkout (no account required)**.  
> **Preview-First Redraw Inquiries**: Email anonymized CSV or rough sketch to **`novadev.works@tutamail.com`**.

## Academic Integrity Notice
All empirical chart templates are 100% deterministic Python (`matplotlib`/`seaborn`/`scipy`/`scikit-learn`) visualizations driven strictly by user data. Conceptual architecture diagrams are explicitly non-empirical schematic templates. Never fabricate or alter experimental observations.
