// ==UserScript==
// @name         Scholar & arXiv Helper — 1-Click GB/T 7714, BibTeX & Table CSV Exporter
// @name:zh-CN   Scholar & arXiv 科研效率助手（一键 GB/T 7714 引用 / BibTeX / 论文表格导出 CSV）
// @namespace    https://dreamt-deer-waking-fish.github.io/sciplot-studio/
// @version      1.0.0
// @description  100% free open-source academic helper: 1-click GB/T 7714 & BibTeX citation copy on arXiv & Google Scholar, plus 1-click HTML paper table CSV export for reproducible plotting.
// @description:zh-CN 开源免费科研助手：在 arXiv 与 Google Scholar 页面一键复制规范 GB/T 7714 中文国标引用与 BibTeX，一键将 arXiv HTML 论文实验结果表格导出为干净 CSV！
// @author       NovaDev Works (SciPlot Studio)
// @homepageURL  https://dreamt-deer-waking-fish.github.io/sciplot-studio/
// @supportURL   https://github.com/Dreamt-Deer-Waking-Fish/sciplot-studio/issues
// @license      MIT
// @match        https://arxiv.org/abs/*
// @match        https://arxiv.org/html/*
// @match        https://ar5iv.labs.arxiv.org/html/*
// @match        https://scholar.google.com/*
// @match        https://scholar.google.com.hk/*
// @grant        GM_setClipboard
// @run-at       document-idle
// ==/UserScript==

(function () {
  "use strict";

  const STUDIO_URL = "https://dreamt-deer-waking-fish.github.io/sciplot-studio/";

  function copyText(text, label) {
    if (typeof GM_setClipboard === "function") {
      GM_setClipboard(text, "text");
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text);
    } else {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    showToast(label || "Copied!");
  }

  function showToast(msg) {
    let el = document.getElementById("sciplot-helper-toast");
    if (!el) {
      el = document.createElement("div");
      el.id = "sciplot-helper-toast";
      Object.assign(el.style, {
        position: "fixed",
        bottom: "22px",
        right: "22px",
        background: "#0F172A",
        color: "#F8FAFC",
        border: "1px solid #38BDF8",
        padding: "9px 15px",
        borderRadius: "8px",
        fontSize: "13px",
        fontWeight: "600",
        fontFamily: "system-ui, -apple-system, sans-serif",
        boxShadow: "0 8px 24px rgba(0,0,0,0.28)",
        zIndex: "999999",
        transition: "opacity 0.2s",
      });
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.style.opacity = "1";
    clearTimeout(el._timer);
    el._timer = setTimeout(() => {
      el.style.opacity = "0";
    }, 2200);
  }

  function cleanText(s) {
    return (s || "").replace(/\s+/g, " ").trim();
  }

  function makeButton(label, onClick, accent) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = label;
    Object.assign(btn.style, {
      background: accent ? "#2563EB" : "#F1F5F9",
      color: accent ? "#FFFFFF" : "#0F172A",
      border: accent ? "1px solid #1D4ED8" : "1px solid #CBD5E1",
      borderRadius: "6px",
      padding: "4px 10px",
      marginRight: "6px",
      marginTop: "4px",
      fontSize: "12px",
      fontWeight: "600",
      cursor: "pointer",
      fontFamily: "system-ui, -apple-system, sans-serif",
    });
    btn.addEventListener("click", onClick);
    return btn;
  }

  function formatAuthorsGBT(authors) {
    if (!authors.length) return "Unknown";
    const formatted = authors.slice(0, 3).map((name) => {
      const parts = name.trim().split(/\s+/);
      if (parts.length < 2) return name.toUpperCase();
      const last = parts[parts.length - 1].toUpperCase();
      const initials = parts
        .slice(0, -1)
        .map((p) => p[0].toUpperCase())
        .join(" ");
      return `${last} ${initials}`;
    });
    return authors.length > 3 ? `${formatted.join(", ")}, et al.` : formatted.join(", ");
  }

  function buildBibKey(authors, year, title) {
    const firstLast = (authors[0] || "paper").trim().split(/\s+/).pop().replace(/[^a-zA-Z0-9]/g, "").toLowerCase();
    const firstWord = (title.match(/[a-zA-Z]{3,}/) || ["work"])[0].toLowerCase();
    return `${firstLast}${year}${firstWord}`;
  }

  function initArxivAbs() {
    const titleEl = document.querySelector("h1.title");
    if (!titleEl) return;

    const title = cleanText(titleEl.textContent.replace(/^Title:\s*/i, ""));
    const authors = Array.from(document.querySelectorAll(".authors a")).map((a) => cleanText(a.textContent));
    const idMatch = window.location.pathname.match(/\/abs\/([^/?#]+)/);
    const arxivId = idMatch ? idMatch[1] : "unknown";
    const dateline = cleanText((document.querySelector(".dateline") || {}).textContent || "");
    const yearMatch = dateline.match(/\b(19|20)\d{2}\b/);
    const year = yearMatch ? yearMatch[0] : String(new Date().getFullYear());
    const abstractText = cleanText(((document.querySelector("blockquote.abstract") || {}).textContent || "").replace(/^Abstract:\s*/i, ""));

    const gbt = `${formatAuthorsGBT(authors)}. ${title}[J/OL]. arXiv preprint arXiv:${arxivId}, ${year}. https://arxiv.org/abs/${arxivId}.`;
    const bibKey = buildBibKey(authors, year, title);
    const bibtex = `@article{${bibKey},\n  title={${title}},\n  author={${authors.join(" and ")}},\n  journal={arXiv preprint arXiv:${arxivId}},\n  year={${year}},\n  url={https://arxiv.org/abs/${arxivId}}\n}`;

    const bar = document.createElement("div");
    Object.assign(bar.style, {
      margin: "10px 0 14px",
      padding: "10px 12px",
      background: "#F8FAFC",
      border: "1px solid #CBD5E1",
      borderRadius: "8px",
      display: "flex",
      flexWrap: "wrap",
      alignItems: "center",
      gap: "4px",
    });

    const tag = document.createElement("span");
    tag.textContent = "Scholar Helper:";
    Object.assign(tag.style, { fontSize: "12px", fontWeight: "700", color: "#334155", marginRight: "6px" });
    bar.appendChild(tag);

    bar.appendChild(makeButton("Copy GB/T 7714", () => copyText(gbt, "Copied GB/T 7714 citation!"), true));
    bar.appendChild(makeButton("Copy BibTeX", () => copyText(bibtex, "Copied BibTeX entry!"), false));
    bar.appendChild(makeButton("Copy Title + Abstract", () => copyText(`${title}\n\n${abstractText}`, "Copied Title + Abstract!"), false));

    const studioLink = document.createElement("a");
    studioLink.href = STUDIO_URL;
    studioLink.target = "_blank";
    studioLink.rel = "noopener";
    studioLink.textContent = "SciPlot Studio ↗";
    Object.assign(studioLink.style, {
      marginLeft: "auto",
      fontSize: "12px",
      color: "#2563EB",
      fontWeight: "600",
      textDecoration: "none",
    });
    bar.appendChild(studioLink);

    titleEl.insertAdjacentElement("afterend", bar);
  }

  function tableToCsv(table) {
    const rows = Array.from(table.querySelectorAll("tr"));
    return rows
      .map((tr) => {
        const cells = Array.from(tr.querySelectorAll("th, td")).map((cell) => {
          const val = cleanText(cell.innerText || cell.textContent || "");
          return `"${val.replace(/"/g, '""')}"`;
        });
        return cells.join(",");
      })
      .filter((line) => line.length > 0)
      .join("\r\n");
  }

  function downloadCsv(csvContent, filename) {
    const blob = new Blob(["\uFEFF" + csvContent], { type: "text/csv;charset=utf-8;" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(url);
  }

  function initPaperTables() {
    const tables = Array.from(document.querySelectorAll("table"));
    let count = 0;
    tables.forEach((tbl) => {
      if (tbl.querySelectorAll("tr").length < 2) return;
      count += 1;
      const idx = count;
      const wrap = document.createElement("div");
      Object.assign(wrap.style, { margin: "6px 0", display: "flex", gap: "6px", alignItems: "center" });
      wrap.appendChild(
        makeButton(`Export Table #${idx} CSV`, () => {
          downloadCsv(tableToCsv(tbl), `arxiv_table_${idx}.csv`);
          showToast(`Exported arxiv_table_${idx}.csv`);
        }, true)
      );
      wrap.appendChild(
        makeButton("Copy CSV", () => {
          copyText(tableToCsv(tbl), `Copied Table #${idx} as CSV!`);
        }, false)
      );
      tbl.parentNode.insertBefore(wrap, tbl);
    });
  }

  function initGoogleScholar() {
    const items = document.querySelectorAll(".gs_r.gs_or.gs_scl");
    items.forEach((item) => {
      if (item.dataset.sciplotEnhanced) return;
      item.dataset.sciplotEnhanced = "1";
      const titleAnchor = item.querySelector(".gs_rt a, .gs_rt");
      const metaEl = item.querySelector(".gs_a");
      const footer = item.querySelector(".gs_fl");
      if (!titleAnchor || !footer) return;

      const title = cleanText(titleAnchor.textContent.replace(/^\[[A-Z]+\]\s*/, ""));
      const url = titleAnchor.href || window.location.href;
      const meta = cleanText(metaEl ? metaEl.textContent : "");
      const metaParts = meta.split(" - ");
      const rawAuthors = (metaParts[0] || "Unknown").split(",").map((s) => cleanText(s.replace(/…/g, ""))).filter(Boolean);
      const yearMatch = meta.match(/\b(19|20)\d{2}\b/);
      const year = yearMatch ? yearMatch[0] : String(new Date().getFullYear());
      const venue = cleanText((metaParts[1] || "Preprint").replace(/,?\s*(19|20)\d{2}.*$/, ""));

      const gbt = `${formatAuthorsGBT(rawAuthors)}. ${title}[J]. ${venue}, ${year}.`;
      const bibKey = buildBibKey(rawAuthors, year, title);
      const bibtex = `@article{${bibKey},\n  title={${title}},\n  author={${rawAuthors.join(" and ")}},\n  journal={${venue}},\n  year={${year}},\n  url={${url}}\n}`;

      const mkLink = (txt, fn) => {
        const a = document.createElement("a");
        a.href = "javascript:void(0)";
        a.textContent = txt;
        a.style.marginLeft = "8px";
        a.style.fontWeight = "600";
        a.addEventListener("click", (e) => {
          e.preventDefault();
          fn();
        });
        return a;
      };

      footer.appendChild(mkLink("[GB/T 7714]", () => copyText(gbt, "Copied GB/T 7714!")));
      footer.appendChild(mkLink("[Quick BibTeX]", () => copyText(bibtex, "Copied BibTeX!")));
    });
  }

  const host = window.location.hostname;
  const path = window.location.pathname;
  if (host === "arxiv.org" && path.startsWith("/abs/")) {
    initArxivAbs();
  } else if ((host === "arxiv.org" || host === "ar5iv.labs.arxiv.org") && path.includes("/html/")) {
    initPaperTables();
  } else if (host.startsWith("scholar.google.")) {
    initGoogleScholar();
  }
})();
