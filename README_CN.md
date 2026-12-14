# SciPlot Studio — 顶刊科研绘图配色、中英宋体混排与 600 DPI Python 代码工坊

**免费在线交互工作台**：**https://dreamt-deer-waking-fish.github.io/sciplot-studio/**  
English Documentation: [README.md](README.md)

> **告别 Matplotlib 默认丑蓝橙、中文字体乱码与负号方块！**  
> 面向 Nature / Science / Cell / IEEE / NeurIPS / The Lancet 期刊与中文硕博学位论文，提供零上传在线顶刊配色与源码生成器，彻底解决 **中文宋体 (`SimSun`) + 英文/数字 `Times New Roman` 逐字混排** 以及 **600 DPI 可编辑矢量 PDF/SVG (`pdf.fonttype = 42`)** 导出难题。

---

## 实测对比：默认 Matplotlib vs. SciPlot Nature 顶刊风格

![Before vs After](assets/before_after_comparison.png)

---

## 本开源仓库免费包含内容（MIT 协议）

1. **零 CDN 在线交互式绘图工作台**（[点击直达 GitHub Pages](https://dreamt-deer-waking-fish.github.io/sciplot-studio/)）：
   - 内置 6 大顶刊规范（Nature NPG、Science AAAS、Cell 色盲友好 Okabe-Ito、IEEE Transactions、NeurIPS/ICML、The Lancet）；
   - 8 类高频科研图实时 SVG 预览 + 一键复制/下载可运行 Python 源码与 `.mplstyle` 样式表；
   - 支持一键切换「宋体 SimSun + Times New Roman 混排」配置与 600 DPI 矢量导出。
2. **6 套可立即运行的入门模板源码（`free_templates/`）**：
   - `01_grouped_bar_significance.py` — 分组误差柱状图 + 散点 + 显著性星号支架
   - `11_ablation_line_ci_band.py` — 多种子消融实验折线 + 95% 置信区间带
   - `12_multi_model_roc_curves.py` — 多模型 ROC 曲线 + AUC + 高敏感度局部放大图
   - `21_volcano_diff_expression.py` — RNA-seq 差异表达火山图 + 智能基因名标注
   - `29_correlation_triangle_matrix.py` — 下三角气泡 + 上三角数值与显著性星号相关矩阵
   - `44_chinese_english_mixed_font_showcase.py` — 中文宋体 + Times New Roman 混排 600 DPI 专题样例
3. **免费开源油猴脚本（`userscript/scholar-arxiv-helper.user.js`）**：
   - 纯开源无混淆，支持在 **arXiv** 与 **Google Scholar** 一键复制规范 **GB/T 7714 国标引用** 与 **BibTeX**，并一键导出 arXiv HTML 论文实验表格为 CSV！

### 30 秒本地运行
```bash
git clone https://github.com/Dreamt-Deer-Waking-Fish/sciplot-studio.git
cd sciplot-studio
pip install matplotlib seaborn numpy pandas scipy scikit-learn
python free_templates/templates/44_chinese_english_mixed_font_showcase.py --dpi 600 --vector
```

---

## SciPlot Studio Pro — 全部 45 套实测可跑顶刊模板全景图（45/45 本机验证通过）

![45 Templates Contact Sheet](assets/contact_sheet_45_web.jpg)

### 附赠 10 套非实证概念架构/流程图矢量素材包（SVG + 300 DPI PNG）
严格遵循 Nature / Science / Cell / IEEE 学术配图规范（仅用于概念方法框图与研究流程图，可直接导入 PowerPoint / Illustrator / Draw.io 编辑文字与配色）：

![10 Diagram Assets](assets/diagram_pack_preview.png)

---

## 获取 Pro 全集、¥9.90 六合一全家桶与 24h 加急精修服务

- 🔥 **【限时早鸟最划算】2026 年终效率全家桶 6 合 1（¥9.90 / ~$1.50 USD，限量 50 份，原价 ¥144）**：一次性包含 **全套 45 个 SciPlot Pro 源码 + 10 套架构图** + 账单体检官 Pro + 发票合合 v2 + Vault/Dev Wrapped + RuleForge AI 套件，**免登录微信/支付宝扫码 3 秒自动下载**！  
  👉 [**小星火 ¥9.90 立即拿下 6 合 1 全家桶**](https://xiaostarfire.com/creators/novadev-studio/products/novadev-2026-all-access-pass/)
- 🎨 **【本店热度 #1】24h 顶刊科研配图加急精修服务（¥99.00 / ~$14.80 USD）**：零风险「先发脱敏 CSV/草图至 `novadev.works@tutamail.com` → 12–24h 看 600 DPI 水印预览图 → 满意再付款」；交付 2 张专属精修图矢量终稿 + 可复现 Python 源码 + **免费获赠全套 45 个 Pro 模板库**！  
  👉 [**小星火预约 24h 加急精修**](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-redraw-service-v1/)
- 📦 **SciPlot Studio Pro 独立全集（¥29.90 / ~$4.50 USD）**：45 套独立可跑源码 + 6 套 `.mplstyle` + 跨平台中英混排工具 + 9 份样例 CSV + 45 张实拍成图与零 CDN 离线画廊 + 10 套矢量架构图素材  
  👉 [**小星火获取独立 Pro 全集**](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-studio-pro-v1/)

> **海外用户直达链接（Direct Stripe Card / Apple Pay Guest Checkout）**：[All-Access Pass (?lang=en)](https://xiaostarfire.com/creators/novadev-studio/products/novadev-2026-all-access-pass/?lang=en) · [SciPlot Pro (?lang=en)](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-studio-pro-v1/?lang=en) · [24h Redraw (?lang=en)](https://xiaostarfire.com/creators/novadev-studio/products/sciplot-redraw-service-v1/?lang=en)
