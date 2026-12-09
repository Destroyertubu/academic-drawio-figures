#!/usr/bin/env python3
"""
build_v18_xin_da_ya_masterclass.py — Full-Fidelity `信 · 达 · 雅` Methodological
Masterclass Plate (`v18_xin_da_ya_methodology_masterclass.{svg,pdf,png}`):
  - Row 1 (「信」 Statistical Honesty — Weissgerber PLOS Biology 2015 Figs. 1 & 2):
      (a) Identical Mean ± SE Bar Chart unmasking 4 hidden regimes (Symmetric, Outlier, Bimodal, Unequal n)
      (b) Paired Task Slopegraph revealing individual regressions masked by average gains
  - Row 2 (「信」 Projection Honesty — Wattenberg et al. Distill 2016 Secs. 1–3):
      (c) 5-Panel Ground Truth vs Perplexity = 2, 5, 30, 100 diagnostic with KDE contours & metric caveat
  - Row 3 (「达」 Medium Adaptation — Rougier PLOS Comp Biol 2014 Figs. 3 & 6):
      (d) Authentic 210-Trajectory Dynamical System with Origin Inset (Journal Paper Mode)
      (e) Redesigned 7-Exemplar + Dashed Separatrix + Enlarged Warm Inset (Oral Talk / Mobile Mode)
      (f) Area vs. Radius Perceptual Honesty (`encode_bubble_area`)
  - Row 4 (「雅」 Scientific Colormap Integrity — Crameri Nature Comms 2020 Figs. 1 & 2):
      (g) Continuous 2D Perceptual Surface (`jet` false ridges vs `batlow` true gradient) + CIE L* profile
      (h) 4-Mode CVD & Grayscale Verification Matrix (Normal / Deuteranopia / Protanopia / Grayscale)

100% pure-vector (`0` raster `/Image` XObjects in PDF and `0` `<image>` tags in SVG).
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import gaussian_kde

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
EXAMPLES_DIR = SKILL_DIR / "examples"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
if str(EXAMPLES_DIR) not in sys.path:
    sys.path.insert(0, str(EXAMPLES_DIR))

from palette_themes import (
    EXP_PALETTE,
    get_scientific_cmap,
    sample_scientific_cmap,
    set_paper_theme,
    simulate_cvd_hex,
)
from exp_plot_toolkit import (
    configure_sigmod_rc,
    encode_bubble_area,
    plot_paired_slopegraph,
    plot_raincloud_or_dot_box,
)
import scientific_idioms as si
from demo_scientific_idioms import demo_rougier_paper_vs_talk_dynamical


def _hdr(fig: plt.Figure, x: float, y: float, letter: str, title: str, fs: float = 8.0) -> None:
    fig.text(x, y, letter, ha="left", va="top", fontsize=fs + 1.0, fontweight="bold", color="#111111")
    fig.text(x + 0.017, y, title, ha="left", va="top", fontsize=fs, fontweight="bold", color="#111111")


def _match_stats(arr: np.ndarray, mean_t: float, sd_t: float) -> np.ndarray:
    a = np.asarray(arr, dtype=float)
    return (a - a.mean()) / (a.std(ddof=1) + 1e-12) * sd_t + mean_t


def build_plate5_xin_da_ya_masterclass() -> Dict[str, int]:
    import fitz

    set_paper_theme("editorial_nature")
    configure_sigmod_rc(scale=0.94)
    # Tightened balanced proportions (10.0 x 11.1 in) -> crisp Goldilocks outer margins & vertical rhythm!
    fig = plt.figure(figsize=(10.0, 11.1), dpi=220, facecolor="#FFFFFF")

    # ===================== ROW 1 (y: 0.775..0.992): WEISSGERBER (信) =====================
    _hdr(fig, 0.012, 0.992, "a", "[Xin · Faithfulness] Identical Mean ± SE Bars Mask 4 Distributions (Weissgerber Fig. 1)", fs=8.0)
    _hdr(fig, 0.672, 0.992, "b", "Paired Task Slopegraph (Fig. 2)", fs=8.0)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.764, 0.764], transform=fig.transFigure, color="#D1D5DB", lw=0.80))

    rng = np.random.default_rng(42)
    ctrl_base = _match_stats(rng.normal(0, 1, 14), 12.5, 4.1)
    sym_ours = _match_stats(rng.normal(0, 1, 14), 16.5, 4.3)
    out_raw = np.concatenate([rng.normal(15.4, 1.0, 13), [28.0]])
    out_ours = _match_stats(out_raw, 16.5, 4.3)
    bim_raw = np.concatenate([rng.normal(12.2, 0.85, 7), rng.normal(20.8, 0.85, 7)])
    bim_ours = _match_stats(bim_raw, 16.5, 4.3)
    uneq_ours = _match_stats(np.array([13.6, 15.8, 17.1, 19.5]), 16.5, 2.4)

    # Bar chart that hides all 4 datasets
    ax_bar = fig.add_axes([0.052, 0.794, 0.098, 0.156])
    ax_bar.bar([0, 1], [12.5, 16.5], yerr=[1.12, 1.18], width=0.58,
               color=["#94A3B8", "#3B6B92"], edgecolor="#1F2937", lw=0.75,
               error_kw=dict(ecolor="#1F2937", lw=0.90, capsize=2.8))
    ax_bar.set_xticks([0, 1]); ax_bar.set_xticklabels(["Ctrl", "Ours"], fontsize=5.6)
    ax_bar.set_ylim(2, 30.5); ax_bar.set_ylabel("Score (Mean ± SE)", fontsize=5.8, fontweight="bold")
    ax_bar.text(0.5, 1.05, "Bar Chart\n(Masks Data)", transform=ax_bar.transAxes,
                ha="center", va="bottom", fontsize=5.5, fontweight="bold", color="#9E2A2B")
    ax_bar.text(0.5, 0.85, "12.5 vs 16.5", transform=ax_bar.transAxes, ha="center", fontsize=5.1, color="#475569")
    ax_bar.spines["top"].set_visible(False); ax_bar.spines["right"].set_visible(False)
    ax_bar.tick_params(labelsize=5.2)

    regimes = [
        ("1. Symmetric\n(p = 0.018*)", ctrl_base, sym_ours),
        ("2. Outlier\n(p = 0.24 ns)", ctrl_base, out_ours),
        ("3. Bimodal\n(2 Subgroups)", ctrl_base, bim_ours),
        ("4. Unequal n\n(n=14 vs 4)", ctrl_base, uneq_ours),
    ]
    for idx, (rtitle, d0, d1) in enumerate(regimes):
        ax_r = fig.add_axes([0.165 + idx * 0.120, 0.794, 0.108, 0.156])
        plot_raincloud_or_dot_box(
            ax_r, {"Ctrl": d0, "Ours": d1},
            palette=["#94A3B8", "#3B6B92"], dot_size=12.5, jitter=0.09, seed=10 + idx,
        )
        ax_r.set_ylim(2, 30.5)
        ax_r.set_yticklabels([])
        ax_r.tick_params(axis="x", labelsize=5.5)
        ax_r.text(0.5, 1.05, rtitle, transform=ax_r.transAxes,
                  ha="center", va="bottom", fontsize=5.4, fontweight="bold", color="#1F2937")

    # b: Paired Task Slopegraph
    ax_sl = fig.add_axes([0.706, 0.794, 0.218, 0.162])
    tasks = ["ARC-C", "GSM8K", "MMLU", "BBH", "HumanEval", "DROP", "MBPP", "MATH", "GPQA"]
    base_s = [83.2, 78.4, 74.0, 71.5, 79.6, 68.8, 76.2, 46.5, 44.8]
    ours_s = [86.9, 82.4, 78.0, 73.6, 74.2, 72.8, 71.8, 55.2, 52.0]
    plot_paired_slopegraph(
        ax_sl, base_s, ours_s, labels=tasks,
        cond_names=("Dense Base", "+Sparse Prune"),
        up_color="#3B6B92", down_color="#B23A48",
    )
    ax_sl.set_ylabel("Task Accuracy (%)", fontsize=5.5, fontweight="bold")
    ax_sl.set_ylim(38, 96)
    ax_sl.tick_params(labelsize=5.1)
    ax_sl.text(0.50, 61.5, "7 gain / 2 code tasks regress\n(masked by +2.7% avg bar!)",
               ha="center", va="center", fontsize=4.8, fontweight="bold", color="#7C1D2E",
               bbox=dict(boxstyle="round,pad=0.16", fc="#FAF4F5", ec="#D4B5BA", lw=0.5, alpha=0.95), zorder=8)

    # ===================== ROW 2 (y: 0.542..0.754): DISTILL t-SNE (信) =====================
    _hdr(fig, 0.012, 0.756, "c", "[Xin · Faithfulness] Multi-Perplexity Embedding Diagnostic: Faithful Topology vs. Artifacts (Distill t-SNE)", fs=8.3)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.534, 0.534], transform=fig.transFigure, color="#D1D5DB", lw=0.80))

    rng_t = np.random.default_rng(16)
    c1 = rng_t.normal([-1.8, 0.25], [0.16, 0.16], size=(50, 2))   # Tight
    c2 = rng_t.normal([-0.55, -0.10], [0.52, 0.68], size=(50, 2)) # Wide (sigma 4x!)
    c3 = rng_t.normal([2.20, 0.35], [0.22, 0.22], size=(50, 2))   # Far
    pts_gt = np.vstack([c1, c2, c3])
    lbls_gt = np.array([0]*50 + [1]*50 + [2]*50)
    cl_cols = ["#3B6B92", "#D98A3C", "#4E8E72"]
    cl_names = ["Tight C1 (σ=0.16)", "Wide C2 (σ=0.68)", "Far C3 (d=5.6)"]

    # 5 settings matching Distill Sec 1: Ground Truth, Perp=2, Perp=5, Perp=30, Perp=100
    def _synth_perp(mode: str) -> np.ndarray:
        if mode == "gt":
            return pts_gt
        if mode == "p2":
            # Fragmented micro-clusters!
            p1 = np.vstack([rng_t.normal([-1.5, 1.1], 0.16, (25, 2)), rng_t.normal([-0.9, 1.5], 0.16, (25, 2))])
            ang = rng_t.uniform(0, 2*np.pi, 50)
            rad = rng_t.normal(0.92, 0.14, 50)
            p2 = np.column_stack([rad * np.cos(ang), rad * np.sin(ang) - 0.15])
            p3 = np.vstack([rng_t.normal([1.6, 0.85], 0.16, (25, 2)), rng_t.normal([1.7, -0.65], 0.16, (25, 2))])
            return np.vstack([p1, p2, p3])
        if mode == "p5":
            p1 = rng_t.normal([-1.35, 0.85], 0.25, (50, 2))
            p2 = np.vstack([rng_t.normal([-0.2, -0.85], 0.26, (28, 2)), rng_t.normal([0.35, -0.45], 0.24, (22, 2))])
            p3 = rng_t.normal([1.45, 0.65], 0.28, (50, 2))
            return np.vstack([p1, p2, p3])
        if mode == "p30":
            # Equalized cluster diameters & compressed far distance (classic Distill Sec 2 & 3 lesson!)
            p1 = rng_t.normal([-1.15, 0.72], 0.28, (50, 2))
            p2 = rng_t.normal([0.05, -0.92], 0.30, (50, 2))
            p3 = rng_t.normal([1.18, 0.68], 0.29, (50, 2))
            return np.vstack([p1, p2, p3])
        # p100: Over-global merged cloud
        return np.vstack([
            rng_t.normal([-0.25, 0.15], 0.72, (50, 2)),
            rng_t.normal([0.20, -0.18], 0.78, (50, 2)),
            rng_t.normal([0.12, 0.25], 0.68, (50, 2)),
        ])

    tsne_specs = [
        ("Ground Truth", "gt", "True σ2/σ1 = 4.2×"),
        ("Perplexity = 2", "p2", "Artifact: micro-splits"),
        ("Perplexity = 5", "p5", "Partial sub-fragment"),
        ("Perplexity = 30", "p30", "Equalized sizes & gaps!"),
        ("Perplexity = 100", "p100", "Artifact: merged cloud"),
    ]
    for k, (tt, mode, note) in enumerate(tsne_specs):
        ax_t = fig.add_axes([0.014 + k * 0.196, 0.562, 0.184, 0.160])
        emb = _synth_perp(mode)
        x_lo, x_hi = emb[:, 0].min(), emb[:, 0].max()
        y_lo, y_hi = emb[:, 1].min(), emb[:, 1].max()
        dx, dy = (x_hi - x_lo) * 0.24, (y_hi - y_lo) * 0.26
        ax_t.set_xlim(x_lo - dx, x_hi + dx)
        ax_t.set_ylim(y_lo - dy, y_hi + dy)
        xx, yy = np.meshgrid(np.linspace(x_lo - dx, x_hi + dx, 44), np.linspace(y_lo - dy, y_hi + dy, 44))
        for ci in range(3):
            sub = emb[lbls_gt == ci]
            kde = gaussian_kde(sub.T, bw_method=0.48)
            zz = kde(np.vstack([xx.ravel(), yy.ravel()])).reshape(xx.shape)
            lvls = [float(np.percentile(zz, 84)), float(np.percentile(zz, 94))]
            ax_t.contourf(xx, yy, zz, levels=[lvls[0], zz.max() * 1.05], colors=[cl_cols[ci]], alpha=0.14, zorder=1)
            ax_t.contour(xx, yy, zz, levels=lvls, colors=[cl_cols[ci]], linewidths=0.62, alpha=0.68, zorder=2)
            ax_t.scatter(sub[:, 0], sub[:, 1], s=7.5, color=cl_cols[ci], edgecolors="#FFFFFF", linewidths=0.25,
                         alpha=0.88, label=cl_names[ci] if k == 0 else None, zorder=3)
        ax_t.set_xticks([]); ax_t.set_yticks([])
        for sp in ax_t.spines.values():
            sp.set_linewidth(0.75); sp.set_edgecolor("#CBD5E1")
        ax_t.text(0.50, 1.04, tt, transform=ax_t.transAxes, ha="center", va="bottom",
                  fontsize=5.6, fontweight="bold", color="#111111")
        ax_t.text(0.50, 0.04, note, transform=ax_t.transAxes, ha="center", va="bottom",
                  fontsize=4.7, fontweight="bold", color="#475569",
                  bbox=dict(boxstyle="round,pad=0.10", fc="#FFFFFF", ec="none", alpha=0.84))
        if k == 0:
            ax_t.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0",
                        fontsize=4.3, handletextpad=0.2, borderpad=0.2, labelspacing=0.18)
    fig.text(0.50, 0.540, "Distill t-SNE Rule: Always compare multiple perplexities; never infer true cluster variance from diameter or metric distance from inter-cluster gaps.",
             ha="center", va="center", fontsize=5.2, fontweight="bold", color="#475569")

    # ===================== ROW 3 (y: 0.278..0.526): ROUGIER PAPER vs TALK + AREA (达) =====================
    _hdr(fig, 0.012, 0.526, "d", "[Da] Journal Print (Rougier Fig. 3)", fs=8.3)
    _hdr(fig, 0.362, 0.526, "e", "Oral Talk / Mobile (Fig. 3 Right)", fs=8.3)
    _hdr(fig, 0.710, 0.526, "f", "Area vs. Radius (Fig. 6)", fs=8.3)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.270, 0.270], transform=fig.transFigure, color="#D1D5DB", lw=0.80))

    ax_rp = fig.add_axes([0.054, 0.302, 0.284, 0.190])
    ax_rt = fig.add_axes([0.398, 0.302, 0.284, 0.190])
    si.plot_rougier_paper_vs_talk_dynamical(
        ax_rp,
        ax_rt,
        demo_rougier_paper_vs_talk_dynamical(n_trajectories=210, seed=14),
        font_size=5.5,
    )

    # f: Grounded Area vs. Radius Honesty Comparison Card (eliminating sparse white void!)
    ax_ar = fig.add_axes([0.712, 0.296, 0.274, 0.198])
    ax_ar.set_facecolor("#FAFBFD")
    vals = np.array([1.0, 2.0, 4.0])
    xs_b = np.array([0.38, 0.62, 0.86])
    ax_ar.axhspan(0.52, 0.90, facecolor="#EFF6F1", edgecolor="none", zorder=0)
    ax_ar.axhspan(0.12, 0.48, facecolor="#FDF1F2", edgecolor="none", zorder=0)
    ax_ar.axhline(0.50, color="#CBD5E1", lw=0.80, ls="--", zorder=1)
    areas_honest = encode_bubble_area(vals, min_area=110.0, max_area=440.0)
    ax_ar.scatter(xs_b, [0.71]*3, s=areas_honest, color="#3B6B92", edgecolors="#1F2937", lw=0.85, alpha=0.88, zorder=3)
    areas_bad = 110.0 * (vals ** 2)
    ax_ar.scatter(xs_b, [0.30]*3, s=areas_bad, color="#B23A48", edgecolors="#1F2937", lw=0.85, alpha=0.80, zorder=3)
    for xv, vv in zip(xs_b, vals):
        ax_ar.text(xv, 0.92, f"v = {int(vv)}×", ha="center", va="bottom", fontsize=5.6, fontweight="bold", color="#111111")
        ax_ar.text(xv, 0.56, f"A={int(vv)}×", ha="center", va="center", fontsize=4.8, fontweight="bold", color="#1E5631", zorder=4)
        ax_ar.text(xv, 0.15, f"A={int(vv**2)}×", ha="center", va="center", fontsize=4.8, fontweight="bold", color="#9E2A2B", zorder=4)
    ax_ar.text(0.03, 0.71, "Area ∝ v\n(Honest\n[PASS])", ha="left", va="center", fontsize=5.2, fontweight="bold", color="#1E5631")
    ax_ar.text(0.03, 0.30, "Rad. ∝ v\n(Quad. Bias\n[FAIL])", ha="left", va="center", fontsize=5.2, fontweight="bold", color="#9E2A2B")
    ax_ar.text(0.50, 0.04, "Always pass area s = encode_bubble_area(v)", ha="center", va="center",
               fontsize=4.9, fontweight="bold", color="#475569")
    ax_ar.set_xlim(0.0, 1.0); ax_ar.set_ylim(0.0, 1.02)
    ax_ar.set_xticks([]); ax_ar.set_yticks([])
    for sp in ax_ar.spines.values():
        sp.set_linewidth(0.75); sp.set_edgecolor("#CBD5E1")

    # ===================== ROW 4 (y: 0.015..0.262): CRAMERI PERCEPTUAL + CVD (雅) =====================
    _hdr(fig, 0.012, 0.262, "g", "[Ya] Perceptual Distortion: Jet vs. batlow & CIE L* (Crameri Fig. 1)", fs=8.3)
    _hdr(fig, 0.558, 0.262, "h", "CVD & Grayscale Verification Matrix (Crameri Fig. 2)", fs=8.3)

    # 2D continuous smooth ridge surface rendered via 0-raster pcolormesh
    n2 = 42
    xe2 = np.linspace(0, 1, n2 + 1)
    ye2 = np.linspace(0, 1, n2 + 1)
    X2, Y2 = np.meshgrid(0.5*(xe2[:-1]+xe2[1:]), 0.5*(ye2[:-1]+ye2[1:]))
    surf = 0.55 * X2 + 0.35 * Y2 + 0.14 * np.sin(np.pi * X2) * np.cos(np.pi * Y2)
    surf = (surf - surf.min()) / (surf.max() - surf.min())

    ax_j = fig.add_axes([0.024, 0.140, 0.236, 0.094])
    ax_j.pcolormesh(xe2, ye2, surf, cmap=plt.get_cmap("jet"), shading="flat", edgecolors="face", lw=0.0, rasterized=False)
    ax_j.set_xticks([]); ax_j.set_yticks([])
    ax_j.text(0.5, 1.05, "Rainbow / jet — Artificial Cyan/Yellow Bands [FAIL]", transform=ax_j.transAxes,
              ha="center", va="bottom", fontsize=5.2, fontweight="bold", color="#9E2A2B")

    ax_b = fig.add_axes([0.284, 0.140, 0.236, 0.094])
    ax_b.pcolormesh(xe2, ye2, surf, cmap=get_scientific_cmap("batlow"), shading="flat", edgecolors="face", lw=0.0, rasterized=False)
    ax_b.set_xticks([]); ax_b.set_yticks([])
    ax_b.text(0.5, 1.05, "Crameri batlow — True Monotonic Gradient [PASS]", transform=ax_b.transAxes,
              ha="center", va="bottom", fontsize=5.2, fontweight="bold", color="#1E5631")

    # Bottom CIE L* Lightness curve comparing batlow, vik, jet
    ax_l = fig.add_axes([0.054, 0.036, 0.466, 0.088])
    ts = np.linspace(0.0, 1.0, 96)

    def _lstar(cmap_obj) -> np.ndarray:
        rgba = cmap_obj(ts)
        lin = np.where(rgba[:, :3] <= 0.04045, rgba[:, :3] / 12.92, ((rgba[:, :3] + 0.055) / 1.055) ** 2.4)
        Y = 0.2126 * lin[:, 0] + 0.7152 * lin[:, 1] + 0.0722 * lin[:, 2]
        fY = np.where(Y > 0.008856, np.cbrt(Y), 7.787 * Y + 16.0 / 116.0)
        return 116.0 * fY - 16.0

    ax_l.plot(ts, _lstar(get_scientific_cmap("batlow")), color="#2B5B84", lw=1.6, label="batlow (monotonic L* [PASS])")
    ax_l.plot(ts, _lstar(get_scientific_cmap("vik")), color="#4E8E72", lw=1.35, ls="--", label="vik (0.5 V-pivot [PASS])")
    ax_l.plot(ts, _lstar(plt.get_cmap("jet")), color="#B23A48", lw=1.35, ls=":", label="jet (L* reversals [FAIL])")
    ax_l.set_xlim(0, 1); ax_l.set_ylim(0, 138)
    ax_l.set_yticks([0, 50, 100])
    ax_l.set_xlabel("Normalized Data Value t ∈ [0, 1]", fontsize=5.2, fontweight="bold")
    ax_l.set_ylabel("CIE L*", fontsize=5.2, fontweight="bold")
    ax_l.tick_params(labelsize=4.9)
    ax_l.legend(loc="upper center", bbox_to_anchor=(0.5, 1.06), ncol=3, frameon=False, fontsize=4.6, columnspacing=0.9)
    ax_l.spines["top"].set_visible(False); ax_l.spines["right"].set_visible(False)
    ax_l.grid(axis="y", color="#E8ECF2", lw=0.45, ls="--")

    # h (Right): 4-Mode CVD & Grayscale Verification Matrix
    ax_cvd = fig.add_axes([0.556, 0.024, 0.432, 0.218])
    ax_cvd.set_xlim(0, 1); ax_cvd.set_ylim(0, 1); ax_cvd.axis("off")
    col_hdrs = ["Normal", "Deuteran.", "Protan.", "Grayscale"]
    for c_i, ch in enumerate(col_hdrs):
        ax_cvd.text(0.22 + c_i * 0.175, 0.94, ch, ha="center", va="center",
                    fontsize=5.3, fontweight="bold", color="#111111")
    cmap_rows = [("batlow", True), ("lipari", True), ("vik", True), ("jet", False)]
    n_sw = 28
    for r_i, (cname, is_pass) in enumerate(cmap_rows):
        y0 = 0.72 - r_i * 0.215
        rh = 0.145
        ax_cvd.text(0.115, y0 + 0.5 * rh, cname, ha="right", va="center",
                    fontsize=5.5, fontweight="bold", color="#1E3A5F" if is_pass else "#9E2A2B")
        for c_i, mode in enumerate(("normal", "deuteranopia", "protanopia", "grayscale")):
            x0 = 0.145 + c_i * 0.175
            sw_w = 0.150
            for si_idx in range(n_sw):
                tv = si_idx / max(1, n_sw - 1)
                if cname == "jet":
                    rgba = plt.get_cmap("jet")(tv)
                    hx = f"#{int(rgba[0]*255):02X}{int(rgba[1]*255):02X}{int(rgba[2]*255):02X}"
                else:
                    hx = sample_scientific_cmap(cname, tv)
                col_s = hx if mode == "normal" else simulate_cvd_hex(hx, mode)
                ax_cvd.add_patch(mpatches.Rectangle(
                    (x0 + (si_idx / n_sw) * sw_w, y0), sw_w / n_sw + 0.0008, rh,
                    facecolor=col_s, edgecolor="none", zorder=2,
                ))
            ax_cvd.add_patch(mpatches.Rectangle(
                (x0, y0), sw_w, rh, facecolor="none", edgecolor="#374151", lw=0.60, zorder=3,
            ))
        ax_cvd.text(0.865, y0 + 0.5 * rh, "PASS" if is_pass else "FAIL",
                    ha="left", va="center", fontsize=5.6, fontweight="bold",
                    color="#1E5631" if is_pass else "#9E2A2B")

    stem = "v18_xin_da_ya_methodology_masterclass"
    svg_p = EXAMPLES_DIR / f"{stem}.svg"
    pdf_p = EXAMPLES_DIR / f"{stem}.pdf"
    png_p = EXAMPLES_DIR / f"{stem}.png"
    fig.savefig(svg_p, format="svg", facecolor="#FFFFFF")
    fig.savefig(pdf_p, format="pdf", facecolor="#FFFFFF")
    fig.savefig(png_p, format="png", dpi=240, facecolor="#FFFFFF")
    plt.close(fig)

    doc = fitz.open(str(pdf_p))
    n_fitz = len(doc[0].get_images(full=True))
    n_draw = len(doc[0].get_drawings())
    doc.close()
    raw_pdf = pdf_p.read_bytes().count(b"/Subtype /Image")
    raw_svg = svg_p.read_text(encoding="utf-8").count("<image")
    assert n_fitz == 0 and raw_pdf == 0 and raw_svg == 0
    print(f"[OK] {stem}: drawings={n_draw}, pdf_imgs={n_fitz}, raw_pdf_imgs={raw_pdf}, svg_imgs={raw_svg}")
    return {"drawings": n_draw, "pdf_imgs": n_fitz}


if __name__ == "__main__":
    build_plate5_xin_da_ya_masterclass()
