#!/usr/bin/env python3
"""
build_v18_moe_oral_plate.py — Full-Scale NeurIPS 2025 Oral MoE Figure 1 Parity Plate
(`v18_moe_oral_optimization_to_evidence.{svg,pdf,png}`).

Demonstrates how to translate abstract mathematical optimization objectives
(`Routing Diversification L_v` + `Expert Specialization L_o`) into a complete,
100% pure-vector (`0` raster `/Image` XObjects) multi-evidence visual proof:
  - Top: Crisp display equations for L_v and L_o
  - Left-Top: Before-vs-After Numerical Routing Score Matrix with zoom brackets
  - Center-Top: 64-Expert Token Load Balance with Variance Drop arrow
  - Left-Bottom: Sorted Feature-Dimension Routing Variance Spectrum
  - Center-Bottom: 500-Step Training Weight Variance Growth vs. Collapse
  - Right: Conceptual Venn Overlap -> Repulsion + High-Density 2,400-pt 3-Arm t-SNE!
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

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
EXAMPLES_DIR = SKILL_DIR / "examples"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
if str(EXAMPLES_DIR) not in sys.path:
    sys.path.insert(0, str(EXAMPLES_DIR))

from palette_themes import EXP_PALETTE, set_paper_theme
from exp_plot_toolkit import configure_sigmod_rc
import scientific_idioms as si
from demo_scientific_idioms import demo_dense_3arm_tsne, demo_moe_routing_dynamics


def _draw_routing_score_matrix(ax, font_size: float = 5.1) -> None:
    """Clean pure-vector Before-vs-After numerical routing score matrix (MoE Fig. 1 left-top)."""
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    # Back faded card: Before Training matrix
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.06, 0.34), 0.85, 0.60, boxstyle="round,pad=0.01,rounding_size=0.025",
        facecolor="#F4F6F9", edgecolor="#94A3B8", lw=0.70, zorder=1,
    ))
    ax.text(0.48, 0.88, "Before Training  (Uniform / Collapsed Routing Scores)",
            ha="center", va="top", fontsize=font_size - 0.1, fontweight="bold", color="#64748B", zorder=2)
    back_rows = [
        ["2.81e-3", "2.79e-3", r"$\cdots$", "2.84e-3", "2.76e-3"],
        ["3.12e-3", "3.09e-3", r"$\cdots$", "3.15e-3", "3.08e-3"],
    ]
    for r_i, row in enumerate(back_rows):
        for c_i, val in enumerate(row):
            is_math = val.startswith("$")
            ax.text(0.22 + c_i * 0.155, 0.77 - r_i * 0.105, val,
                    ha="center", va="center", fontsize=font_size - (0.0 if is_math else 0.5),
                    family="sans-serif" if is_math else "monospace",
                    color="#64748B", zorder=2)

    # Front foreground card: After Training (Ours) sharp discriminative routing scores
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.11, 0.04), 0.87, 0.58, boxstyle="round,pad=0.01,rounding_size=0.025",
        facecolor="#FFFFFF", edgecolor="#374151", lw=0.90, zorder=3,
    ))
    ax.text(0.55, 0.57, "After Training — Ours  (High Inter-Expert Variance)",
            ha="center", va="top", fontsize=font_size, fontweight="bold", color="#8C2D40", zorder=4)

    # Large crisp square matrix brackets inside front card
    for bx, dx in ((0.145, 0.018), (0.945, -0.018)):
        ax.plot([bx + dx, bx, bx, bx + dx], [0.47, 0.47, 0.08, 0.08], color="#1F2937", lw=0.95, zorder=5)

    front_rows = [
        ("2.96e-2", "1.42e-4", r"$\cdots$", "8.39e-2", "1.98e-4"),
        ("1.78e-4", "5.16e-2", r"$\cdots$", "2.11e-4", "4.82e-2"),
        (r"$\vdots$", r"$\vdots$", r"$\ddots$", r"$\vdots$", r"$\vdots$"),
        ("6.41e-2", "2.05e-4", r"$\cdots$", "3.14e-4", "7.12e-2"),
    ]
    hi_cells = {(0, 0), (0, 3), (1, 1), (1, 4), (3, 0), (3, 4)}
    for r_i, row in enumerate(front_rows):
        yy = 0.425 - r_i * 0.102
        for c_i, val in enumerate(row):
            xx = 0.225 + c_i * 0.160
            is_hi = (r_i, c_i) in hi_cells
            is_math = val.startswith("$")
            if is_hi:
                ax.add_patch(mpatches.FancyBboxPatch(
                    (xx - 0.065, yy - 0.036), 0.130, 0.072,
                    boxstyle="round,pad=0.002,rounding_size=0.012",
                    facecolor="#F5E6EA", edgecolor="#C87A88", lw=0.45, zorder=4,
                ))
            ax.text(xx, yy, val, ha="center", va="center",
                    fontsize=font_size + (0.6 if is_math else -0.35),
                    family="sans-serif" if is_math else "monospace",
                    fontweight="bold" if is_hi else "normal",
                    color="#7C1D2E" if is_hi else "#475569", zorder=5)

    # Clean downward transition badge on left margin (zero overlap with matrix numbers!)
    ax.annotate(
        "", xy=(0.085, 0.53), xytext=(0.085, 0.84),
        arrowprops=dict(arrowstyle="-|>", color="#5A6370", lw=2.8, mutation_scale=12), zorder=6,
    )
    ax.text(0.085, 0.70, "Train\n(Ours)", ha="center", va="center",
            fontsize=font_size - 0.4, fontweight="bold", color="#111111",
            bbox=dict(boxstyle="round,pad=0.12", fc="#E8ECF2", ec="#64748B", lw=0.6), zorder=7)
    ax.text(0.022, 0.48, "Routing Score Metric", ha="center", va="center", rotation=90,
            fontsize=font_size + 0.7, fontweight="bold", color="#111111")


def build_plate3_moe_oral() -> Dict[str, int]:
    import fitz

    set_paper_theme("editorial_nature")
    configure_sigmod_rc(scale=0.95)
    # Authentic NeurIPS Oral panoramic ratio (11.2 x 4.18 in, W/H=2.68) -> crisp outer margins, zero empty sky!
    fig = plt.figure(figsize=(11.2, 4.18), dpi=230, facecolor="#FFFFFF")

    # Balanced dual-card top mathematical objective strip (y: 0.848..0.988) -> eliminates empty top voids cleanly!
    ax_eq = fig.add_axes([0.008, 0.844, 0.984, 0.148])
    ax_eq.set_xlim(0.0, 1.0); ax_eq.set_ylim(0.0, 1.0); ax_eq.axis("off")
    for x0, w, col_acc, hdr, eq_str, gloss in (
        (
            0.004, 0.486, "#8C2D40",
            r"$\mathbf{(a)\ Routing\ Diversification\ (\mathcal{L}_v):}$",
            r"$\mathcal{L} = \sum_{i=1}^{N}\sum_{j=1}^{n}\left(\tilde{x}_{ij}\cdot s_{ij} + \alpha f_i s_{ij} - \gamma \frac{1}{n}(s_{ij}-\bar{s}_j)^2\right) + \beta \mathcal{L}_o$",
            "Maximizes inter-expert\nrouting score variance",
        ),
        (
            0.506, 0.490, "#2B5B84",
            r"$\mathbf{(b)\ Expert\ Specialization\ (\mathcal{L}_o):}$",
            r"$\mathcal{L} = \alpha \mathcal{L}_{\mathrm{aux}} + \gamma \mathcal{L}_v + \sum_{i=1}^{N}\left(s_{ij} g_{y_i} + \beta \sum_{k \neq j}^{n}\frac{\tilde{x}_{ik}\tilde{x}_{ij}^\top}{\langle \tilde{x}_{ik},\tilde{x}_{ik}\rangle + \epsilon}\tilde{x}_{ij}\right) x_i^\top$",
            "Orthogonalizes expert\ntoken subspaces",
        ),
    ):
        ax_eq.add_patch(mpatches.FancyBboxPatch(
            (x0, 0.06), w, 0.88, boxstyle="round,pad=0.006,rounding_size=0.025",
            facecolor="#FAFBFD", edgecolor="#DCE3EC", linewidth=0.75, zorder=1,
        ))
        ax_eq.text(x0 + 0.012, 0.90, hdr, ha="left", va="top", fontsize=7.6, color="#111111", zorder=2)
        ax_eq.text(x0 + 0.014, 0.36, eq_str, ha="left", va="center", fontsize=8.1, color="#1F2937", zorder=2)
        ax_eq.text(
            x0 + w - 0.012, 0.50, gloss, ha="right", va="center",
            fontsize=5.6, fontweight="bold", fontstyle="italic", color=col_acc,
            bbox=dict(boxstyle="round,pad=0.22", fc="#FFFFFF", ec="#E2E8F0", lw=0.60), zorder=3,
        )

    # Left-Top: Routing Score Matrix (Before -> After Training)
    ax_mat = fig.add_axes([0.006, 0.466, 0.354, 0.362])
    _draw_routing_score_matrix(ax_mat, font_size=5.7)

    # Center-Top: 64-Expert Token Load Balance (clean vertical separation from bottom ax_train title!)
    ax_load = fig.add_axes([0.398, 0.506, 0.228, 0.296])
    # Left-Bottom: Sorted Feature-Dimension Routing Variance Spectrum
    ax_spec = fig.add_axes([0.056, 0.096, 0.288, 0.296])
    # Center-Bottom: 500-Step Training Weight Variance Divergence
    ax_train = fig.add_axes([0.398, 0.096, 0.228, 0.296])
    si.plot_moe_routing_dynamics(
        ax_load, ax_spec, ax_train, demo_moe_routing_dynamics(seed=2025), font_size=5.6
    )

    # Dashed zoom projection rays connecting Routing Matrix bottom corners to bottom variance spectra
    for (x0, y0), (x1, y1) in (
        ((0.048, 0.480), (0.056, 0.402)),
        ((0.350, 0.480), (0.398, 0.402)),
    ):
        fig.lines.append(plt.Line2D([x0, x1], [y0, y1], transform=fig.transFigure,
                                    color="#64748B", lw=0.80, ls="--", alpha=0.82))

    # Subtle vertical separator between Quantitative Dynamics & Representation Specialization
    fig.lines.append(plt.Line2D([0.636, 0.636], [0.036, 0.828], transform=fig.transFigure,
                                color="#CBD5E1", lw=0.85, ls="--"))

    # Right-Left: Conceptual Venn Overlap -> Repulsion Contrast
    ax_venn = fig.add_axes([0.642, 0.060, 0.118, 0.758])
    si.plot_venn_specialization_contrast(ax_venn, font_size=5.7)

    # Right-Main: High-Density 2,400-pt 3-Expert t-SNE Token Embedding Separation
    ax_tsne = fig.add_axes([0.790, 0.098, 0.200, 0.700])
    si.plot_dense_3arm_tsne(
        ax_tsne, demo_dense_3arm_tsne(n_per_expert=800, seed=2025), font_size=5.6
    )
    ax_tsne.text(0.50, 1.03, "Top-3 Experts Token Embedding (t-SNE)",
                 transform=ax_tsne.transAxes, ha="center", va="bottom",
                 fontsize=6.3, fontweight="bold", color="#111111")

    stem = "v18_moe_oral_optimization_to_evidence"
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
    build_plate3_moe_oral()
