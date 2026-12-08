#!/usr/bin/env python3
"""
build_v18_neurocogmap_plates.py — Full-Scale Nature-Caliber NeuroCogMap Masterpiece Plates:
  1. `v18_neurocogmap_overview_and_structure.{svg,pdf,png}`
     (Matches NeuroCogMap arXiv:2607.00397 Figure 1: Human vs LLM alignment with 3D
      cortical trajectories, isometric LLM layers -> 2D SAE parcel cloud -> 3-stage
      filtering -> 4-tier isometric hierarchy pyramid, and full-width structural
      connectome + Layer x Parcel bubble matrix + 4-stage cubic-Bezier alluvial ribbons!)
  2. `v18_neurocogmap_hallucination_and_cortex.{svg,pdf,png}`
     (Matches NeuroCogMap Figure 3 + Figure 5: Circular Bezier chord connectome,
      half-plane 95% CI forest shift plot, radial polar AUROC chart with center inset,
      2x2 3D Blinn-Phong inflated human cortical hemispheres, mirrored semantic/judge
      bars, paired correspondence cards, and paired lower-triangle bracketed RSA strip!)

Every output is 100% pure-vector (`0` raster `/Image` XObjects in PDF & `0` `<image>` in SVG).
"""

from __future__ import annotations

import math
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
from matplotlib.path import Path as MplPath
import matplotlib.pyplot as plt
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
EXAMPLES_DIR = SKILL_DIR / "examples"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from palette_themes import EXP_PALETTE, set_paper_theme
from exp_plot_toolkit import configure_sigmod_rc
import scientific_idioms as si


def _panel_hdr(fig: plt.Figure, x: float, y: float, letter: str, title: str, fs: float = 8.4) -> None:
    fig.text(x, y, letter, ha="left", va="top", fontsize=fs + 1.0, fontweight="bold", color="#111111")
    fig.text(x + 0.017, y, title, ha="left", va="top", fontsize=fs, fontweight="bold", color="#111111")


def _draw_chevron_band(ax, stages: List[Tuple[str, str]], title: str) -> None:
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")
    ax.text(0.01, 0.96, title, ha="left", va="top", fontsize=6.4, fontweight="bold", color="#111111")
    n = len(stages)
    w = 0.96 / n
    tip = 0.036
    y0, y1 = 0.10, 0.72
    ym = 0.5 * (y0 + y1)
    for i, (txt, col) in enumerate(stages):
        x0 = 0.02 + i * w
        x1 = x0 + w - 0.012
        if i == 0:
            poly = [(x0, y0), (x1 - tip, y0), (x1, ym), (x1 - tip, y1), (x0, y1)]
        else:
            poly = [(x0, y0), (x1 - tip, y0), (x1, ym), (x1 - tip, y1), (x0, y1), (x0 + tip, ym)]
        ax.add_patch(mpatches.Polygon(
            poly, closed=True, facecolor=col, edgecolor="#FFFFFF", linewidth=1.2, alpha=0.82, zorder=2,
        ))
        ax.text(x0 + 0.52 * w, ym, txt, ha="center", va="center",
                fontsize=5.5, fontweight="bold", color="#1F2937", linespacing=1.15, zorder=3)


def _draw_mini_neural_circuit(ax, active_nodes: List[Tuple[int, int]], active_edges: List[Tuple[Tuple[int, int], Tuple[int, int]]], accent: str) -> None:
    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.08, 1.08)
    ax.axis("off")
    xs = [0.10, 0.37, 0.64, 0.91]
    ys = [0.16, 0.39, 0.62, 0.85]
    # Background faint dense lattice
    for li in range(3):
        for y0 in ys:
            for y1 in ys:
                ax.plot([xs[li], xs[li + 1]], [y0, y1], color="#CBD5E1", lw=0.45, alpha=0.65, zorder=1)
    # Highlighted active circuit trace
    for (l0, n0), (l1, n1) in active_edges:
        ax.plot([xs[l0], xs[l1]], [ys[n0], ys[n1]], color="#111827", lw=1.35, zorder=3)
    active_set = set(active_nodes)
    for li, x in enumerate(xs):
        for ni, y in enumerate(ys):
            is_act = (li, ni) in active_set
            ax.add_patch(mpatches.Circle(
                (x, y), radius=0.058,
                facecolor=accent if is_act else "#E2E8F0",
                edgecolor="#1F2937" if is_act else "#94A3B8",
                linewidth=0.75 if is_act else 0.50, zorder=4,
            ))


def _verify_and_save(fig: plt.Figure, stem: str) -> Dict[str, int]:
    import fitz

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
    assert n_fitz == 0 and raw_pdf == 0 and raw_svg == 0, f"{stem} has rasters: {n_fitz}, {raw_pdf}, {raw_svg}"
    print(f"[OK] {stem}: drawings={n_draw}, pdf_imgs={n_fitz}, raw_pdf_imgs={raw_pdf}, svg_imgs={raw_svg}")
    return {"drawings": n_draw, "pdf_imgs": n_fitz}


# ==============================================================================
# PLATE 1: NEUROCOGMAP OVERVIEW & INTERNAL STRUCTURE (Figure 1 Parity)
# ==============================================================================

def build_plate1_neurocogmap_overview() -> Dict[str, int]:
    set_paper_theme("editorial_nature")
    configure_sigmod_rc(scale=0.95)
    # Tightened balanced proportions (10.0 x 10.35 in) -> Goldilocks outer margin & zero sparse sky!
    fig = plt.figure(figsize=(10.0, 10.35), dpi=220, facecolor="#FFFFFF")

    # ---------------- ROW 1 (y: 0.770..0.992): Panel a — Human vs LLM Alignment ----------------
    _panel_hdr(fig, 0.012, 0.992, "a", "Cognitive and Neural Alignment in Human and LLM", fs=8.8)

    fig.lines.append(plt.Line2D([0.50, 0.50], [0.776, 0.962], transform=fig.transFigure,
                                color="#CBD5E1", lw=0.90, ls="-"))
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.764, 0.764], transform=fig.transFigure,
                                color="#D1D5DB", lw=0.80))

    # Left: Human Cognitive Process chevrons + 3 enlarged 3D-shaded cortical trajectories
    ax_hc = fig.add_axes([0.016, 0.892, 0.470, 0.072])
    _draw_chevron_band(ax_hc, [
        ("1. Symbol Parsing &\nTask Framing", "#E6D598"),
        ("2. Relational Integration\n& Hypothesis Formation", "#DFB3B3"),
        ("3. Control &\nCommitment", "#B5D5D6"),
    ], "Human Cognitive Process")
    fig.text(0.020, 0.888, "Human Neuro-Level Cortical Dynamics", ha="left", va="top",
             fontsize=6.4, fontweight="bold", color="#374151")

    human_stage_scores = [
        {"Occipital": 0.55, "Temporal": 0.48, "Prefrontal": -0.15, "Parietal": 0.10, "Motor": -0.25},
        {"Prefrontal": 0.52, "Parietal": 0.56, "Temporal": 0.38, "Occipital": -0.20, "Motor": -0.10},
        {"Prefrontal": 0.60, "Frontal": 0.54, "Motor": 0.28, "Parietal": 0.25, "Occipital": -0.35},
    ]
    cortical_arcs = [
        ([(0.82, 0.45), (0.62, 0.36), (0.36, 0.44), (0.20, 0.56)], "#1F2937"),
        ([(0.22, 0.66), (0.48, 0.74), (0.70, 0.65), (0.55, 0.40)], "#1F2937"),
        ([(0.20, 0.60), (0.38, 0.76), (0.64, 0.72), (0.42, 0.50)], "#1F2937"),
    ]
    for k in range(3):
        ax_b = fig.add_axes([0.015 + k * 0.158, 0.768, 0.156, 0.114])
        si.plot_3d_inflated_cortex(
            ax_b, human_stage_scores[k], view="lateral", hemisphere="LH",
            cmap="neurocog_div", vmin=-0.6, vmax=0.6, n_grid=56, sulcal_strength=0.22,
        )
        arc_pts = si._catmull_rom(cortical_arcs[k][0], closed=False, n_seg=12)
        ax_b.plot(arc_pts[:, 0], arc_pts[:, 1], color="#111827", lw=1.55, alpha=0.90, zorder=7)
        ax_b.annotate("", xy=tuple(arc_pts[-1]), xytext=tuple(arc_pts[-3]),
                      arrowprops=dict(arrowstyle="-|>", color="#111827", lw=1.45, mutation_scale=8.5), zorder=8)

    # Right: LLM Cognitive Capabilities chevrons + 3 enlarged active neural circuit traces
    ax_lc = fig.add_axes([0.514, 0.892, 0.472, 0.072])
    _draw_chevron_band(ax_lc, [
        ("1. Comprehension\n& Interpretation", "#E6D598"),
        ("2. Abstract\nReasoning", "#DFB3B3"),
        ("3. Judgment &\nVerification", "#B5D5D6"),
    ], "LLM Cognitive Capabilities")
    fig.text(0.518, 0.888, "LLM Neuro-Level Latent Circuits", ha="left", va="top",
             fontsize=6.4, fontweight="bold", color="#374151")

    circuit_specs = [
        ([(0, 0), (1, 1), (2, 2), (3, 1)], [((0, 0), (1, 1)), ((1, 1), (2, 2)), ((2, 2), (3, 1))], "#7BAEB0"),
        ([(0, 2), (1, 3), (2, 1), (3, 2)], [((0, 2), (1, 3)), ((1, 3), (2, 1)), ((2, 1), (3, 2))], "#CE8FA0"),
        ([(0, 1), (1, 2), (2, 3), (3, 3)], [((0, 1), (1, 2)), ((1, 2), (2, 3)), ((2, 3), (3, 3))], "#DFC98A"),
    ]
    for k, (anodes, aedges, acc) in enumerate(circuit_specs):
        ax_c = fig.add_axes([0.518 + k * 0.158, 0.774, 0.148, 0.104])
        _draw_mini_neural_circuit(ax_c, anodes, aedges, acc)

    # ---------------- ROW 2 (y: 0.486..0.752): Panel b — NeuroCogMap Construction ----------------
    _panel_hdr(fig, 0.012, 0.754, "b", "NeuroCogMap Construction: Functional Atlas → Cognitive Atlas → 4-Tier Hierarchy", fs=8.8)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.484, 0.484], transform=fig.transFigure,
                                color="#D1D5DB", lw=0.80))

    for sx, stxt in ((0.102, "1. Sparse Feature Extraction"), (0.362, "2. Functional Atlas (270 Parcels)"),
                     (0.625, "3. Cognitive Atlas Filtering"), (0.875, "4. Cognitive Hierarchy")):
        fig.text(sx, 0.728, stxt, ha="center", va="top", fontsize=6.6, fontweight="bold", color="#374151")

    # b1: Isometric 3D LLM Layer Stack
    ax_iso = fig.add_axes([0.014, 0.504, 0.172, 0.208])
    si.plot_isometric_layer_stack(ax_iso, n_planes=6, title="LLM Layers (L1..L32)", font_size=5.8)

    fig.add_artist(mpatches.FancyArrowPatch(
        (0.188, 0.608), (0.214, 0.608), transform=fig.transFigure,
        arrowstyle="-|>", mutation_scale=11, color="#374151", lw=1.15,
    ))

    # b2: Rich 7-cluster 2D SAE Feature Parcel Cloud
    ax_cloud = fig.add_axes([0.238, 0.506, 0.252, 0.204])
    rng = np.random.default_rng(2026)
    cloud_specs = [
        ("Parcel #1", (-1.55, 0.45), "#C87A88", (-2.15, 0.85)),
        ("Parcel #2", (-0.15, 1.35), "#D8B86A", (-0.05, 1.98)),
        ("Parcel #3", (1.45, 0.78), "#6A9E9F", (1.92, 1.15)),
        ("Parcel #4", (0.88, -0.58), "#8EB4CE", (1.68, -0.45)),
        ("Parcel #5", (0.25, -1.48), "#B87B8C", (1.18, -1.78)),
        ("Parcel #6", (-1.05, -1.30), "#8CB382", (-1.75, -1.75)),
        ("Parcel #7", (-0.28, -0.05), "#A98EC2", (-1.58, -0.42)),
    ]
    for pname, (mx, my), pcol, (lx, ly) in cloud_specs:
        px = rng.normal(mx, 0.34, size=110)
        py = rng.normal(my, 0.30, size=110)
        ax_cloud.scatter(px, py, s=3.2, color=pcol, alpha=0.72, edgecolors="none", zorder=2)
        ax_cloud.plot([mx, lx], [my, ly], color=pcol, lw=0.65, ls="--", alpha=0.85, zorder=3)
        ax_cloud.text(
            lx, ly, pname, ha="center", va="center", fontsize=5.1, fontweight="bold", color="#111827",
            bbox=dict(boxstyle="round,pad=0.14", fc="#FFFFFF", ec=pcol, lw=0.75, alpha=0.95), zorder=4,
        )
    ax_cloud.set_xlim(-2.85, 2.75)
    ax_cloud.set_ylim(-2.35, 2.45)
    ax_cloud.set_xticks([])
    ax_cloud.set_yticks([])
    for sp in ("top", "right"):
        ax_cloud.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax_cloud.spines[sp].set_linewidth(0.75)
        ax_cloud.spines[sp].set_color("#4B5563")
    ax_cloud.set_xlabel("SAE Feature UMAP 1", fontsize=5.2, color="#4B5563", labelpad=2.0)
    ax_cloud.set_ylabel("UMAP 2", fontsize=5.2, color="#4B5563", labelpad=2.0)

    # Arrow b2 -> b3
    fig.add_artist(mpatches.FancyArrowPatch(
        (0.492, 0.600), (0.520, 0.600), transform=fig.transFigure,
        arrowstyle="-|>", mutation_scale=11, color="#374151", lw=1.1,
    ))

    # b3: 3-Stage Cognitive Filtering Mini-Plots stacked neatly inside soft rounded frame
    ax_fbox = fig.add_axes([0.526, 0.498, 0.198, 0.214])
    ax_fbox.set_xlim(0, 1)
    ax_fbox.set_ylim(0, 1)
    ax_fbox.axis("off")
    ax_fbox.add_patch(mpatches.FancyBboxPatch(
        (0.02, 0.02), 0.96, 0.96, boxstyle="round,pad=0.01,rounding_size=0.04",
        facecolor="#FAFBFD", edgecolor="#94A3B8", lw=0.85, zorder=1,
    ))
    ax_f1 = fig.add_axes([0.544, 0.640, 0.162, 0.048])
    bx = np.arange(8)
    bh = [0.22, 0.35, 0.52, 0.88, 0.96, 0.64, 0.40, 0.25]
    bcols = ["#CBD5E1", "#CBD5E1", "#CBD5E1", "#9DC29B", "#6A9E9F", "#CE8FA0", "#CBD5E1", "#CBD5E1"]
    ax_f1.bar(bx, bh, color=bcols, edgecolor="#374151", lw=0.45, width=0.72)
    ax_f1.axhline(0.58, color="#9E3B4A", lw=0.80, ls="--")
    ax_f1.set_xticks([]); ax_f1.set_yticks([])
    ax_f1.spines["top"].set_visible(False); ax_f1.spines["right"].set_visible(False)
    ax_f1.text(0.5, 1.08, "1. Activation Filtering", transform=ax_f1.transAxes,
               ha="center", va="bottom", fontsize=5.5, fontweight="bold", color="#1F2937")
    ax_f2 = fig.add_axes([0.544, 0.574, 0.162, 0.046])
    ax_f2.set_xlim(0, 1); ax_f2.set_ylim(0, 1); ax_f2.axis("off")
    for yy in (0.15, 0.42, 0.68, 0.92):
        ax_f2.add_patch(mpatches.Circle((0.18, yy), 0.062, fc="#E6BAC6", ec="#374151", lw=0.55, zorder=3))
        ax_f2.add_patch(mpatches.Circle((0.82, yy), 0.062, fc="#B6D4D6", ec="#374151", lw=0.55, zorder=3))
    for y0, y1 in ((0.15, 0.42), (0.42, 0.15), (0.68, 0.92), (0.92, 0.68), (0.68, 0.42)):
        ax_f2.plot([0.23, 0.77], [y0, y1], color="#4B5563", lw=0.70, zorder=2)
    ax_f2.text(0.5, 1.04, "2. Semantic Matching", transform=ax_f2.transAxes,
               ha="center", va="bottom", fontsize=5.5, fontweight="bold", color="#1F2937")
    ax_f3 = fig.add_axes([0.544, 0.508, 0.162, 0.046])
    tx = np.linspace(0, 1, 40)
    ax_f3.plot(tx, 0.88 * np.exp(-3.4 * tx) + 0.08, color="#374151", lw=1.10)
    ax_f3.fill_between(tx, 0.08, 0.88 * np.exp(-3.4 * tx) + 0.08, color="#DFC98A", alpha=0.38)
    ax_f3.axvline(0.32, color="#9E3B4A", lw=0.80, ls="--")
    ax_f3.set_xticks([]); ax_f3.set_yticks([])
    ax_f3.spines["top"].set_visible(False); ax_f3.spines["right"].set_visible(False)
    ax_f3.text(0.5, 1.06, "3. Causal Inhibition Test", transform=ax_f3.transAxes,
               ha="center", va="bottom", fontsize=5.5, fontweight="bold", color="#1F2937")

    fig.add_artist(mpatches.FancyArrowPatch(
        (0.728, 0.608), (0.758, 0.608), transform=fig.transFigure,
        arrowstyle="-|>", mutation_scale=11, color="#374151", lw=1.15,
    ))

    # b4: 4-Tier Isometric Cognitive Hierarchy Pyramid
    ax_pyr = fig.add_axes([0.760, 0.496, 0.228, 0.218])
    si.plot_isometric_hierarchy_pyramid(ax_pyr, font_size=5.8)

    # ---------------- ROW 3 (y: 0.012..0.474): Panel c — Internal Structure Panorama ----------------
    _panel_hdr(fig, 0.012, 0.474, "c", "Internal Structure of NeuroCogMap: Structural Connectome, Layer-Parcel Density & Alluvial Hierarchy", fs=8.8)

    # c1 (Left): Structural Arc Connectome + Layer x Parcel Proportional Bubble Matrix
    ax_mat = fig.add_axes([0.010, 0.016, 0.358, 0.436])
    rng_m = np.random.default_rng(77)
    n_p, n_l = 22, 16
    counts = np.zeros((n_p, n_l))
    for r in range(n_p):
        center_l = 2.5 + (r / n_p) * 11.5
        for c in range(n_l):
            if rng_m.random() < 0.50:
                val = np.exp(-0.5 * ((c - center_l) / 3.5) ** 2) * rng_m.uniform(0.40, 1.35)
                if val > 0.14:
                    counts[r, c] = val * 5.0
    row_cols = [si.NATURE_PASTEL_4[min(3, int(r * 4 / n_p))] for r in range(n_p)]
    arcs = []
    for _ in range(42):
        i, j = sorted(rng_m.choice(n_p, size=2, replace=False))
        arcs.append((int(i), int(j), "act" if rng_m.random() < 0.72 else "inh"))
    si.plot_layer_parcel_bubble_matrix(ax_mat, counts, row_cols, arcs, font_size=5.6)

    # c2 (Right): 4-Stage Alluvial / Sankey Ribbon Flow spanning fuller height above snug note cards!
    ax_sankey = fig.add_axes([0.368, 0.098, 0.620, 0.354])
    p_cols = ["#9DC29B", "#8CB382", "#DFC98A", "#D4B46A", "#CE8FA0", "#B87B8C", "#7BAEB0", "#5C9192"]
    s0 = [(f"P#{i * 11}", float(rng_m.uniform(0.9, 1.4)), p_cols[i]) for i in range(8)]
    s1 = [(f"C{i+1}", float(rng_m.uniform(1.0, 1.4)), p_cols[(i * 2) % 8]) for i in range(6)]
    s2 = [
        ("Syntax", 1.1, "#9DC29B"),
        ("Entity Bind", 1.2, "#DFC98A"),
        ("Math/Logic", 1.3, "#CE8FA0"),
        ("Contradict.", 1.2, "#B87B8C"),
        ("Robustness", 1.3, "#7BAEB0"),
        ("Safety", 1.1, "#5C9192"),
    ]
    s3 = [
        ("Perception\nLayer", 1.7, "#9DC29B"),
        ("Representation\nLayer", 1.9, "#DFC98A"),
        ("Abstraction\nLayer", 2.1, "#CE8FA0"),
        ("Application\nLayer", 2.0, "#7BAEB0"),
    ]
    f01 = [(i, min(5, max(0, int(i * 6 / 8) + d)), float(rng_m.uniform(0.35, 0.9)), None)
           for i in range(8) for d in (0, 1) if 0 <= int(i * 6 / 8) + d < 6]
    f12 = [(i, j, float(rng_m.uniform(0.30, 0.85)), None)
           for i in range(6) for j in range(max(0, i - 1), min(6, i + 2))]
    f23 = [
        (0, 0, 1.0, "#9DC29B"), (0, 1, 0.3, "#9DC29B"),
        (1, 0, 0.4, "#DFC98A"), (1, 1, 1.0, "#DFC98A"),
        (2, 1, 0.4, "#CE8FA0"), (2, 2, 1.1, "#CE8FA0"),
        (3, 2, 1.0, "#B87B8C"), (3, 3, 0.5, "#B87B8C"),
        (4, 2, 0.3, "#7BAEB0"), (4, 3, 1.1, "#7BAEB0"),
        (5, 3, 1.0, "#5C9192"),
    ]
    si.plot_alluvial_sankey_flow(
        ax_sankey, [s0, s1, s2, s3], [f01, f12, f23],
        stage_titles=["Functional → Cognitive Atlas", "Cognitive Atlas → Capabilities", "Capabilities → Hierarchy"],
        stage_x=[0.07, 0.32, 0.57, 0.80],
        ribbon_alpha=0.50, font_size=5.6,
    )

    # Bottom-right snug warm-cream callout note cards (ZERO hollow belly, ZERO text spillover!)
    ax_notes = fig.add_axes([0.382, 0.014, 0.604, 0.078])
    ax_notes.set_xlim(0, 1); ax_notes.set_ylim(0, 1); ax_notes.axis("off")
    for nx0, nw, hdr, body in (
        (0.004, 0.482, "Parcel #14: Contradiction Analysis",
         "Links: P#1, P#2, P#31  |  Layers: L4–L7, L11, L15\n"
         "Detects premise–hypothesis conflict & negation."),
        (0.506, 0.488, "Ability #6: Robustness Capability",
         "Parcels: P#14 (Conflict), P#23 (Concept), P#69\n"
         "Preserves factual stability under perturbations."),
    ):
        ax_notes.add_patch(mpatches.FancyBboxPatch(
            (nx0, 0.06), nw, 0.88, boxstyle="round,pad=0.01,rounding_size=0.04",
            facecolor="#FAF7F0", edgecolor="#D8C9A8", linewidth=0.80, zorder=2,
        ))
        ax_notes.text(nx0 + 0.016, 0.85, hdr, ha="left", va="top",
                      fontsize=5.8, fontweight="bold", color="#1F2937", zorder=3)
        ax_notes.text(nx0 + 0.016, 0.56, body, ha="left", va="top",
                      fontsize=5.1, color="#475569", linespacing=1.30, zorder=3)

    return _verify_and_save(fig, "v18_neurocogmap_overview_and_structure")


# ==============================================================================
# PLATE 2: NEUROCOGMAP HALLUCINATION EVIDENCE & 3D HUMAN CORTEX (Figs. 3 & 5)
# ==============================================================================

def build_plate2_neurocogmap_hallucination_and_cortex() -> Dict[str, int]:
    set_paper_theme("editorial_nature")
    configure_sigmod_rc(scale=0.95)
    # Tightened Goldilocks proportions (10.0 x 10.45 in) -> crisp balanced outer margins & fuller visual weight!
    fig = plt.figure(figsize=(10.0, 10.45), dpi=220, facecolor="#FFFFFF")

    # ---------------- ROW 1 (y: 0.676..0.992): Hallucination Multi-Evidence (信) ----------------
    _panel_hdr(fig, 0.012, 0.992, "a", "Trace Circuit-Level Hallucination Pathology", fs=8.5)
    _panel_hdr(fig, 0.342, 0.992, "b", "Hallucination-Related Parcel Shifts (95% CI)", fs=8.5)
    _panel_hdr(fig, 0.684, 0.992, "c", "Hallucination AUROC (Gemma2-9B-IT)", fs=8.5)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.668, 0.668], transform=fig.transFigure,
                                color="#D1D5DB", lw=0.80))

    # a: Enlarged Circular Bezier Chord Connectome with confident visual presence
    ax_ch = fig.add_axes([0.008, 0.696, 0.326, 0.278])
    ch_nodes = [
        "Celebrity\nKnowl.", "Veracity\nCheck", "Fact\nExtract", "Action\nPlan",
        "Neutral\nInfer.", "Affirm.\nDetect", "Answer\nSelect", "Geog.\nFact",
        "Binary\nConfirm", "Geog.\nRetr.", "Country\nID", "Factual\nRetr.",
    ]
    ch_edges = [
        (1, 6, 0.92, "pos_act"), (1, 11, 0.85, "pos_act"), (2, 8, 0.62, "pos_inh"),
        (0, 10, 0.95, "neg_act"), (0, 9, 0.78, "neg_act"), (7, 10, 0.66, "neg_act"),
        (3, 8, 0.50, "pos_act"), (4, 11, 0.58, "pos_inh"), (5, 9, 0.60, "neg_inh"),
        (2, 6, 0.74, "pos_act"),
    ]
    si.plot_circular_chord_connectome(ax_ch, ch_nodes, ch_edges, center_title="Truthful QA", font_size=5.3)
    ax_cl = fig.add_axes([0.016, 0.673, 0.310, 0.022])
    ax_cl.set_xlim(0, 1); ax_cl.set_ylim(0, 1); ax_cl.axis("off")
    ax_cl.plot([0.02, 0.09], [0.5, 0.5], color="#5C9192", lw=1.8)
    ax_cl.text(0.11, 0.5, "Truth > Halluc", va="center", fontsize=5.1, fontweight="bold", color="#1F2937")
    ax_cl.plot([0.39, 0.46], [0.5, 0.5], color="#C7A659", lw=1.8)
    ax_cl.text(0.48, 0.5, "Halluc > Truth", va="center", fontsize=5.1, fontweight="bold", color="#1F2937")
    ax_cl.plot([0.75, 0.81], [0.5, 0.5], color="#4B5563", lw=1.1, ls="--")
    ax_cl.text(0.83, 0.5, "Inhib.", va="center", fontsize=5.1, color="#1F2937")

    # b: 95% CI Forest Parcel Shift Plot
    ax_ci = fig.add_axes([0.382, 0.738, 0.296, 0.230])
    ci_labels = [
        "Binary Fact-Check", "Outcome Detect", "Social Norm", "Conceptual Retr.",
        "Wiki Fact Retr.", "Entity Recall", "Geog. Fact", "Celebrity Knowl.", "Country ID",
    ]
    ci_means = [56.0, 32.0, 18.0, 12.0, 4.5, -10.0, -14.5, -22.0, -34.0]
    ci_half = [24.0, 16.0, 9.0, 7.5, 5.5, 6.5, 7.0, 9.5, 16.5]
    ci_stars = ["**", "*", "**", "*", "", "***", "**", "***", "**"]
    si.plot_ci_forest_shift(ax_ci, ci_labels, ci_means, ci_half, sig_stars=ci_stars, font_size=5.4)

    # c: Radial Polar Grouped AUROC Chart with Center Inset Average
    si.plot_radial_polar_grouped_bars(
        fig, (0.692, 0.698, 0.294, 0.270),
        ["HaluEval", "MedHallu", "Dolly", "NQ-Open", "SciQ", "TruthfulQA"],
        {
            "Entropy": [0.56, 0.61, 0.53, 0.51, 0.58, 0.55],
            "SelfCheck": [0.66, 0.69, 0.62, 0.60, 0.66, 0.64],
            "Probing": [0.75, 0.78, 0.71, 0.72, 0.77, 0.74],
            "NeuroCogMap": [0.89, 0.92, 0.86, 0.85, 0.90, 0.91],
        },
        ["#E8C4CC", "#DFC98A", "#9DC29B", "#B86E84"],
        errs_by_method={
            "Entropy": [0.03]*6, "SelfCheck": [0.03]*6, "Probing": [0.025]*6, "NeuroCogMap": [0.02]*6
        },
        title="",
        font_size=5.3,
    )
    ax_pl = fig.add_axes([0.694, 0.673, 0.292, 0.022])
    ax_pl.set_xlim(0, 1); ax_pl.set_ylim(0, 1); ax_pl.axis("off")
    for k, (ml, mc) in enumerate(zip(("Entropy", "SelfCheck", "Probing", "NeuroCogMap"),
                                     ("#E8C4CC", "#DFC98A", "#9DC29B", "#B86E84"))):
        xp = 0.01 + k * 0.252
        ax_pl.add_patch(mpatches.Rectangle((xp, 0.25), 0.046, 0.50, fc=mc, ec="#1F2937", lw=0.50))
        ax_pl.text(xp + 0.058, 0.5, ml, va="center", fontsize=4.9, fontweight="bold" if k == 3 else "normal", color="#1F2937")

    # ---------------- ROW 2 (y: 0.340..0.658): 3D Human Cortex + Mirrored Bars ----------------
    _panel_hdr(fig, 0.012, 0.658, "d", "Prediction of Human Cortical Responses (3D Inflated Surfaces)", fs=8.6)
    _panel_hdr(fig, 0.638, 0.658, "e", "Cortical Networks & Cognitive Correspondences", fs=8.6)
    fig.lines.append(plt.Line2D([0.012, 0.988], [0.334, 0.334], transform=fig.transFigure,
                                color="#D1D5DB", lw=0.80))

    # d1 (Left): Horizontal Model Comparison Bars
    ax_mbar = fig.add_axes([0.088, 0.376, 0.184, 0.246])
    m_names = ["WordRate", "Word2Vec", "BERT", "Lang (Std)", "NeuroCogMap"]
    m_vals = [0.123, 0.158, 0.219, 0.367, 0.412]
    m_errs = [0.048, 0.052, 0.068, 0.072, 0.064]
    m_cols = ["#E8B7BE", "#9CC095", "#DFC98A", "#6A9E9F", "#B86E84"]
    m_ps = ["P < 0.001", "P < 0.001", "P < 0.001", "P = 0.018", "Ref."]
    ys_m = np.arange(len(m_names))
    ax_mbar.barh(ys_m, m_vals, xerr=m_errs, height=0.60, color=m_cols, edgecolor="#1F2937",
                 linewidth=0.65, error_kw=dict(ecolor="#1F2937", lw=0.80, capsize=2.2), zorder=3)
    for y_i, v_i, e_i, p_i in zip(ys_m, m_vals, m_errs, m_ps):
        ax_mbar.text(
            v_i + e_i + 0.024, y_i, f"r={v_i:.3f} ({p_i})", va="center", ha="left",
            fontsize=5.0, color="#1F2937", fontweight="bold" if y_i == 4 else "normal",
            bbox=dict(boxstyle="round,pad=0.06", fc="#FFFFFF", ec="none", alpha=0.95),
            zorder=5,
        )
    ax_mbar.set_yticks(ys_m)
    ax_mbar.set_yticklabels(m_names, fontsize=5.6, fontweight="bold")
    ax_mbar.set_xlim(0.0, 0.88)
    ax_mbar.set_xticks([0.0, 0.2, 0.4, 0.6])
    ax_mbar.tick_params(axis="x", labelsize=5.2)
    ax_mbar.set_xlabel("Mean Cortical Encoding r", fontsize=5.6, fontweight="bold")
    ax_mbar.invert_yaxis()
    ax_mbar.spines["top"].set_visible(False)
    ax_mbar.spines["right"].set_visible(False)
    ax_mbar.grid(axis="x", color="#E8ECF2", lw=0.45, ls="--", zorder=0)

    # d2 (Center): Enlarged 2x2 3D Blinn-Phong Inflated Cortical Hemispheres + Colorbar (generous clearance to Panel e!)
    std_scores = {"Prefrontal": 0.18, "Frontal": 0.22, "Motor": -0.22, "Sensory": -0.28, "Parietal": 0.14, "Temporal": 0.36, "Occipital": -0.35}
    ncm_scores = {"Prefrontal": 0.54, "Frontal": 0.44, "Motor": -0.10, "Sensory": -0.16, "Parietal": 0.48, "Temporal": 0.58, "Occipital": -0.30}
    fig.text(0.428, 0.636, "Language (Standard)", ha="center", va="top", fontsize=6.1, fontweight="bold", color="#374151")
    fig.text(0.428, 0.494, "NeuroCogMap", ha="center", va="top", fontsize=6.2, fontweight="bold", color="#8C2D40")

    for r_i, sc_map in enumerate((std_scores, ncm_scores)):
        y_top = 0.502 if r_i == 0 else 0.354
        for c_i, hemi in enumerate(("LH", "RH")):
            ax_br = fig.add_axes([0.282 + c_i * 0.144, y_top, 0.143, 0.118])
            si.plot_3d_inflated_cortex(
                ax_br, sc_map, view="lateral", hemisphere=hemi,
                cmap="neurocog_div", vmin=-0.60, vmax=0.60, n_grid=68, sulcal_strength=0.21,
                title=f"{hemi} lateral" if r_i == 0 else None,
            )
    ax_cb = fig.add_axes([0.576, 0.380, 0.013, 0.220])
    si.draw_standalone_vector_colorbar(
        ax_cb, "neurocog_div", -0.60, 0.60,
        label="Correlation r", orientation="vertical",
        ticks=[-0.60, 0.00, 0.60], fontsize=5.2,
    )

    # e (Right): Mirrored Bi-Directional Correspondence Bar Chart
    ax_mir = fig.add_axes([0.688, 0.364, 0.300, 0.262])
    nets = ["Vis", "SomMot", "DorsAt", "SalVen", "Limbic", "Cont", "Default"]
    si.plot_mirrored_correspondence_bars(
        ax_mir, nets,
        top10_vals=[0.42, 0.41, 0.43, 0.42, 0.37, 0.41, 0.43],
        bot10_vals=[0.40, 0.41, 0.38, 0.39, 0.38, 0.37, 0.39],
        judge_scores=[0.16, 0.20, 0.34, 0.40, 0.34, 0.43, 0.46],
        partial_frac=[0.29, 0.05, 0.60, 0.83, 0.60, 0.85, 0.88],
        sig_stars=["*", "", "***", "**", "", "**", "***"],
        font_size=5.3,
    )

    # ---------------- ROW 3 (y: 0.014..0.324): Visual-Evidence Correspondences + Paired RSA ----------------
    _panel_hdr(fig, 0.012, 0.324, "f", "Visual-Evidence Human–LLM Correspondence Case Studies", fs=8.5)
    _panel_hdr(fig, 0.488, 0.324, "g", "Representational Similarity Analysis (RSA) by Network", fs=8.5)

    # f (Left): 2 Visual-Evidence Correspondence Triads (3D Cortical ROI <-> Null-vs-Obs Sim Gauge <-> LLM L1..L32 Profile!)
    ax_cards = fig.add_axes([0.012, 0.014, 0.460, 0.288])
    si.plot_correspondence_card_grid(ax_cards, [
        {
            "badge": "A", "title": "Dorsal Attention System", "subtitle": "Spatial cognition & layout",
            "left_hdr": "RH_DorsAttn_Post_3", "left_name": "Visuospatial WM",
            "right_hdr": "LLM_Parcel_147", "right_name": "Spatial Reason.",
            "hemisphere": "RH", "roi_centers": [(0.66, 0.67, 0.115)], "roi_accent": "#C8734B",
            "rank": "1", "sim": "0.734", "null_mean": 0.29, "null_std": 0.085,
            "layer_peak": 20.5, "layer_width": 4.0, "tier_idx": 2, "tier_color": "#CE8FA0",
            "concepts": "grid · spatial · shape",
        },
        {
            "badge": "B", "title": "Frontoparietal Control", "subtitle": "Executive & conflict monitor",
            "left_hdr": "RH_Cont_Par_1", "left_name": "Executive Monitor",
            "right_hdr": "LLM_Parcel_158", "right_name": "Conflict Detect.",
            "hemisphere": "RH", "roi_centers": [(0.26, 0.64, 0.105), (0.60, 0.66, 0.092)], "roi_accent": "#B86E84",
            "rank": "2", "sim": "0.741", "null_mean": 0.30, "null_std": 0.088,
            "layer_peak": 26.5, "layer_width": 3.6, "tier_idx": 3, "tier_color": "#7BAEB0",
            "concepts": "premise · conflict · risk",
        },
    ], ncols=1, font_size=5.3)

    # g (Right): 3 Enlarged Matched Pairs of Lower-Triangle RSA Matrices
    rng_r = np.random.default_rng(108)

    def _make_rsa_pair(n_sz: int, corr: float) -> Tuple[np.ndarray, np.ndarray]:
        z = rng_r.normal(0.0, 1.0, size=(n_sz, 4))
        for b in range(0, n_sz, max(2, n_sz // 3)):
            z[b:b + max(2, n_sz // 3), :] += rng_r.normal(0, 1.4, size=(1, 4))
        h = np.corrcoef(z)
        noise = np.corrcoef(rng_r.normal(0, 1, size=(n_sz, 6)))
        m = corr * h + (1.0 - corr) * noise
        np.fill_diagonal(h, 1.0)
        np.fill_diagonal(m, 1.0)
        return np.clip(h, -0.15, 1.0), np.clip(m, -0.15, 1.0)

    h1, m1 = _make_rsa_pair(7, 0.55)
    h2, m2 = _make_rsa_pair(6, 0.82)
    h3, m3 = _make_rsa_pair(8, 0.88)

    ax_top_list, ax_bot_list = [], []
    for k in range(3):
        x_slot = 0.534 + k * 0.142
        ax_top_list.append(fig.add_axes([x_slot, 0.178, 0.106, 0.108]))
        ax_bot_list.append(fig.add_axes([x_slot, 0.024, 0.106, 0.108]))
    si.plot_split_lower_triangle_rsa_pair(
        ax_top_list, ax_bot_list,
        ["LH SalVentAttn", "LH Cont", "RH Cont"],
        [h1, h2, h3], [m1, m2, m3],
        [0.473, 0.618, 0.774], ["0.012", "1.4e-5", "3.1e-8"],
        bracket_specs=[
            [("ParOper", 0, 1), ("FrOper", 2, 3), ("Med", 4, 6)],
            [("Par", 0, 1), ("PFCl", 2, 3), ("Cing", 4, 5)],
            [("PFCl", 0, 2), ("PFCmp", 3, 5), ("PCun", 6, 7)],
        ],
        cmap="vik", vmin=-0.15, vmax=1.0, font_size=5.2,
    )
    ax_rcb = fig.add_axes([0.942, 0.038, 0.014, 0.238])
    si.draw_standalone_vector_colorbar(
        ax_rcb, "vik", -0.15, 1.0, label="RSA Similarity",
        orientation="vertical", ticks=[0.0, 0.5, 1.0], fontsize=5.1,
    )

    return _verify_and_save(fig, "v18_neurocogmap_hallucination_and_cortex")


if __name__ == "__main__":
    build_plate1_neurocogmap_overview()
    build_plate2_neurocogmap_hallucination_and_cortex()
