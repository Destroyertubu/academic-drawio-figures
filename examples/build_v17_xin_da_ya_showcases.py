#!/usr/bin/env python3
"""
build_v17_xin_da_ya_showcases.py — Build & Audit the 4 Flagship v17 (信·达·雅)
Publication Showcases for `academic-drawio-figures`:

  1. examples/v17_neurocogmap_cognitive_composite.{drawio,svg,pdf,png}
     NeuroCogMap (arXiv:2607.00397 Fig. 1, 3, 5) caliber 4-panel hybrid pure-vector composite:
       (a) Editable Draw.io schematic: LLM hidden activations -> SAE sparse dictionary ->
           functional parcel atlas -> 4-tier cognitive hierarchy (`达` clear narrative flow)
       (b) Pure-vector human cortical functional alignment (`LH lateral` & `LH medial` parcels
           colored with Crameri `batlow`, 0 raster)
       (c) Hallucination mechanism (`L1..L4` raincloud localization) vs. causal parcel-clamping
           paired intervention trajectories (`信` separated mechanistic & intervention evidence)
       (d) Block-clustered cognitive-cortical RSA similarity matrix (Crameri `vik` zero-pivot)

  2. examples/v17_classic_ai_and_moe_da.{drawio,svg,pdf,png}
     ResNet Fig. 2 + U-Net Fig. 1 + CLIP Fig. 1 + NeurIPS 2025 Oral MoE Fig. 1 caliber 2x2 showcase:
       (a) ResNet minimal residual block (`F(x)` stacked convs + curved identity skip arc into `⊕`)
       (b) U-Net spatialized multi-scale contraction/expansion tensor volume bars & copy-crop skips
       (c) CLIP 3-stage contrastive `(I_i · T_j)` N x N diagonal pre-training -> zero-shot prompt
       (d) NeurIPS Oral MoE routing optimization -> specialization fan & token t-SNE separation

  3. examples/v17_xin_statistical_and_embedding_honesty.{svg,pdf,png}
     Weissgerber et al. (PLOS Biol 2015 Fig. 1-2) + Wattenberg et al. (Distill 2016 t-SNE) caliber:
       (a) Identical Mean +/- SE bars masking 4 radically different raw distributions
           (Symmetric, Single Outlier, Bimodal Subgroup, Unequal-n)
       (b) Paired AI ablation slopegraph revealing individual task directions hidden by bars
       (c) Multi-perplexity embedding diagnostic (`Ground Truth` vs `perp=5, 30, 100` + KDE contours)

  4. examples/v17_da_ya_medium_and_crameri_color.{svg,pdf,png}
     Rougier et al. (PLOS Comp Biol 2014 Fig. 3, 6) + Crameri et al. (Nature Comms 2020 Fig. 1-2):
       (a) Journal Print (`medium="paper"`) multi-series scaling + area-proportional memory bubbles
       (b) Oral Talk / Mobile Tweet (`medium="talk"`) progressive-focus redesign of the same result
       (c) Perceptual distortion: Rainbow/Jet false boundaries vs. Crameri `batlow` & `vik` CIE L*
       (d) CVD & Grayscale verification matrix (`Normal`, `Deuteranopia`, `Protanopia`, `Grayscale`)
"""

from __future__ import annotations

from pathlib import Path
import sys
from typing import Any, Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))
if str(SKILL_DIR / "examples") not in sys.path:
    sys.path.insert(0, str(SKILL_DIR / "examples"))

from demo_scientific_idioms import make_demo_metadata  # noqa: E402

from composite_figure_toolkit import (  # noqa: E402
    PanelSpec,
    audit_mobile_and_talk_readability,
    compose_hybrid_vector_figure,
    drawio_to_vector_svg,
    mpl_figure_to_vector_svg,
    verify_zero_raster_pdf,
)
from drawio_toolkit import (  # noqa: E402
    DrawioBuilder,
    audit_academic_quality,
    export_drawio,
    get_academic_print_style,
    recommend_typography,
    validate_drawio,
)
from exp_plot_toolkit import (  # noqa: E402
    EXP_PALETTE,
    apply_medium_style,
    audit_figure_density,
    clean_mask,
    configure_sigmod_rc,
    encode_bubble_area,
    plot_cortical_or_functional_map,
    plot_embedding_manifold_grid,
    plot_paired_slopegraph,
    plot_raincloud_or_dot_box,
    plot_similarity_matrix,
    style_sigmod_axis,
)
from palette_themes import (  # noqa: E402
    SCIENTIFIC_COLORMAPS,
    audit_colormap_cvd_and_luminance,
    get_scientific_cmap,
    sample_scientific_cmap,
    set_paper_theme,
    simulate_cvd_hex,
)


def _cie_lstar_from_hex(hx: str) -> float:
    """Compute perceptual CIE L* in [0, 100] from `#RRGGBB`."""
    s = hx.strip().lstrip("#")
    rgb = [int(s[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    y = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    fy = y ** (1.0 / 3.0) if y > 0.008856 else (7.787 * y + 16.0 / 116.0)
    return max(0.0, min(100.0, 116.0 * fy - 16.0))


def _add_sharp_icon_card(
    b: DrawioBuilder,
    x: float,
    y: float,
    w: float,
    h: float,
    title: str,
    subtitle: str,
    *,
    icon: str,
    icon_accent: str = "blue",
    icon_size: float = 18.0,
    fill: str = "#FFFFFF",
    stroke: str = "#1F2937",
    stroke_width: float = 0.85,
    title_size: float = 11.2,
    subtitle_size: float = 9.8,
    bold_title: bool = False,
    cid: str,
) -> str:
    """Academic-print sharp card with left fine-line vector icon and crisp native padding."""
    t_html = f"<b>{title}</b>" if bold_title else title
    lbl = (
        f"{t_html}<br/>"
        f"<span style='font-weight:400;font-size:{subtitle_size:.1f}px;color:#374151;'>{subtitle}</span>"
        if subtitle
        else t_html
    )
    lpad = icon_size + 10.0
    st = [
        "rounded=0",
        "arcSize=0",
        f"fillColor={fill}",
        f"strokeColor={stroke}",
        f"strokeWidth={stroke_width:g}",
        "shadow=0",
        f"textLeftPad={lpad:.1f}",
        *b._text_style_tokens("#111111", title_size, False, "left", "middle", 3),
    ]
    b._emit_vertex(cid, lbl, st, x, y, w, h, "1")
    b.add_icon(
        5.5,
        max(2.0, (h - icon_size) / 2.0),
        icon_size,
        icon_size,
        icon,
        accent=icon_accent,
        cid=f"{cid}_ico",
        parent=cid,
        role="decor",
    )
    return cid


# ==============================================================================
# SHOWCASE 1: NEUROCOGMAP COGNITIVE COMPOSITE (.drawio, .svg, .pdf, .png)
# ==============================================================================


def build_neurocogmap_schematic_drawio() -> DrawioBuilder:
    """Panel (a) editable Draw.io schematic: LLM Activations -> SAE -> Cognitive Atlas -> 4-Tier Hierarchy."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    ty = recommend_typography(820.0, "double", medium="paper")
    t1, t2, t3, t4 = ty["tier1_px"], ty["tier2_px"], ty["tier3_px"], ty["tier4_px"]
    s = str(ap["stroke"])
    ink = str(ap["ink"])

    b = DrawioBuilder(
        "v17-neurocogmap-panel-a",
        "NeuroCogMap Pipeline: LLM Hidden Activations -> Sparse Feature Atlas -> 4-Tier Cognitive Hierarchy",
        812,
        352,
    )

    def _expand_outside_header(dom_cid: str, frame_y: float = 48.0, hdr_h: float = 34.0) -> None:
        title_cid = f"{dom_cid}_title"
        ico_cid = f"{dom_cid}_ico"
        new_y = frame_y - hdr_h - 2.0
        for cell in b.cells:
            cid_attr = cell.attrib.get("id", "")
            if cid_attr == title_cid:
                val = cell.attrib.get("value", "")
                if "</b> <span" in val:
                    cell.set("value", val.replace("</b> <span", "</b><br/><span", 1))
                geom = cell.find("mxGeometry")
                if geom is not None:
                    geom.set("y", f"{new_y:g}")
                    geom.set("height", f"{hdr_h:g}")
                if title_cid in b._cell_boxes:
                    ox, _, ow, _, opar = b._cell_boxes[title_cid]
                    b._cell_boxes[title_cid] = (ox, new_y, ow, hdr_h, opar)
            elif cid_attr == ico_cid:
                ico_y = new_y + 9.0
                geom = cell.find("mxGeometry")
                if geom is not None:
                    geom.set("y", f"{ico_y:g}")
                if ico_cid in b._cell_boxes:
                    ox, _, ow, oh, opar = b._cell_boxes[ico_cid]
                    b._cell_boxes[ico_cid] = (ox, ico_y, ow, oh, opar)

    # 1. Left Physical Scope: LLM Activation Stream
    b.add_boundary_frame(
        12, 46, 214, 258,
        title="1. LLM Hidden Stream",
        subtitle="(Normative vs. Halluc.)",
        border_style="solid",
        title_pos="top_outside",
        fill=str(ap["wash_pri"]),
        stroke=s,
        stroke_width=0.9,
        arc_size=0,
        title_size=t1,
        subtitle_size=t4,
        icon="cortical_brain_lateral",
        icon_accent="blue",
        icon_size=15.0,
        cid="ncm_dom_llm",
    )
    _expand_outside_header("ncm_dom_llm", frame_y=46.0, hdr_h=34.0)
    c_in = _add_sharp_icon_card(
        b, 24, 60, 190, 50,
        "Prompt & Corpus Suite",
        "5,000+ QA & Reasoning Tasks",
        icon="contrastive_pair_matrix",
        icon_accent="blue",
        fill="#FFFFFF",
        stroke=s,
        title_size=t2,
        subtitle_size=t4,
        cid="ncm_in",
    )
    c_act = _add_sharp_icon_card(
        b, 24, 130, 190, 56,
        "Residual Activations",
        "h<sub>l</sub> ∈ ℝ<sup>d</sup> across Layers 1..L",
        icon="residual_skip_block",
        icon_accent="blue",
        fill=str(ap["pri_mid"]),
        stroke=s,
        title_size=t2,
        subtitle_size=t4,
        cid="ncm_act",
    )
    c_prb = _add_sharp_icon_card(
        b, 24, 206, 190, 52,
        "Δ Contrastive Probe",
        "Truthful vs. Pathological Trace",
        icon="hallucination_probe",
        icon_accent="coral",
        fill=str(ap["acc_lt"]),
        stroke=s,
        title_size=t2,
        subtitle_size=t4,
        cid="ncm_prb",
    )
    b.add_edge(c_in, c_act, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_ncm_1")
    b.add_edge(c_act, c_prb, (0.5, 1.0), (0.5, 0.0), stroke=str(ap["acc_dk"]), stroke_width=1.0, dashed=True, rounded=False, cid="e_ncm_2")

    # 2. Center Logical Scope: Sparse Feature Parcellation & Atlas Filtering
    b.add_boundary_frame(
        252, 46, 284, 258,
        title="2. Sparse Feature Atlas",
        subtitle="(k = 270 Parcels)",
        border_style="dashed",
        title_pos="top_border_pill",
        fill=str(ap["wash_neutral"]),
        stroke="#64748B",
        stroke_width=0.9,
        arc_size=0,
        title_size=t1,
        subtitle_size=t4,
        pill_fill="#FFFFFF",
        icon="sae_dictionary",
        icon_accent="slate",
        icon_size=14.0,
        cid="ncm_dom_sae",
    )
    c_sae = _add_sharp_icon_card(
        b, 266, 66, 256, 50,
        "Sparse Autoencoder (SAE)",
        "f = ReLU(W<sub>enc</sub> h<sub>l</sub> + b) | Top-k Latents",
        icon="sae_dictionary",
        icon_accent="blue",
        fill="#FFFFFF",
        stroke=s,
        title_size=t2,
        subtitle_size=t4,
        cid="ncm_sae",
    )
    c_flt = b.add_rect(
        266, 130, 256, 44,
        "3-Stage Cognitive Filtering<br/>"
        f"<span style='font-size:{t4:.1f}px;color:#374151;'>Activation Filter → Semantic Match → Inhibition</span>",
        fill="#FFFFFF",
        stroke=s,
        stroke_width=0.85,
        arc_size=0,
        font_size=t2,
        font_color=ink,
        bold=False,
        cid="ncm_flt",
    )
    c_prc, _ = b.add_slot_rail(
        266, 194, 256, 52,
        slots=["P#14", "P#23", "P#69", "P#147", "P#270"],
        title="Functional Cognitive Parcels (Monosemantic)",
        title_pos="top",
        fills=[str(ap["pri_mid"]), str(ap["pri_lt"]), str(ap["acc_mid"]), str(ap["pri_mid"]), "#FFFFFF"],
        strokes=[s] * 5,
        dimmed_indices=[4],
        stroke_width=0.85,
        font_size=t4,
        title_size=t3,
        cid="ncm_prc",
    )
    b.add_colorbar_legend(
        270, 262, w=156, h=10,
        cmap_name="batlow",
        low_label="0.18",
        mid_label="0.32",
        high_label="0.46",
        title="Cortical Alignment r:",
        font_size=9.8,
        stroke=s,
        cid="ncm_cbar",
    )
    b.add_edge(c_sae, c_flt, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_ncm_3")
    b.add_edge(c_flt, "ncm_prc_title", (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_ncm_4")

    # 3. Right Physical Scope: 4-Tier Cognitive Hierarchy & Causal Clamp
    b.add_boundary_frame(
        562, 46, 238, 258,
        title="3. Cognitive Hierarchy",
        subtitle="(44 Capabilities)",
        border_style="solid",
        title_pos="top_outside",
        fill=str(ap["wash_acc"]),
        stroke=s,
        stroke_width=0.9,
        arc_size=0,
        title_size=t1,
        subtitle_size=t4,
        icon="cognitive_hierarchy",
        icon_accent="coral",
        icon_size=15.0,
        cid="ncm_dom_hier",
    )
    _expand_outside_header("ncm_dom_hier", frame_y=46.0, hdr_h=34.0)
    tiers = [
        ("ncm_l4", 60, "L4 Application Layer", "Verification, Safety & Judgment", str(ap["acc_mid"]), True),
        ("ncm_l3", 116, "L3 Abstraction Layer", "Causal & Multi-Hop Reasoning", str(ap["acc_lt"]), False),
        ("ncm_l2", 172, "L2 Representation Layer", "Entity & Relational Binding", str(ap["pri_mid"]), False),
        ("ncm_l1", 228, "L1 Perception Layer", "Lexical & Syntactic Parsing", "#FFFFFF", False),
    ]
    tier_ids: List[str] = []
    for cid_t, y_t, name_t, sub_t, fill_t, is_hi in tiers:
        sw_t = 0.90 if is_hi else 0.85
        t_head = f"<b>{name_t}</b>" if is_hi else name_t
        tid = b.add_rect(
            576, y_t, 210, 44,
            f"{t_head}<br/><span style='font-size:{t4:.1f}px;color:#374151;'>{sub_t}</span>",
            fill=fill_t,
            stroke=s,
            stroke_width=sw_t,
            arc_size=0,
            font_size=t2,
            font_color=ink,
            bold=False,
            cid=cid_t,
        )
        tier_ids.append(tid)

    # Upward hierarchical emergence arrows L1 -> L2 -> L3 -> L4
    for lo_idx in range(3, 0, -1):
        b.add_edge(
            tier_ids[lo_idx], tier_ids[lo_idx - 1],
            (0.5, 0.0), (0.5, 1.0),
            stroke=s, stroke_width=0.95, end_size=4.0, rounded=False,
            cid=f"e_tier_{lo_idx}",
        )

    # Cross-boundary interconnects
    b.add_edge(
        c_act, c_sae, (1.0, 0.5), (0.0, 0.5),
        waypoints=[(238, 158), (238, 91)],
        stroke=str(ap["pri_dk"]), stroke_width=1.4, rounded=False, cid="e_act_sae",
    )
    b.add_edge(
        c_prc, tier_ids[1], (1.0, 0.5), (0.0, 0.5),
        waypoints=[(546, 229), (546, 138)],
        stroke=str(ap["pri_dk"]), stroke_width=1.4, rounded=False, cid="e_prc_l3",
    )
    b.add_edge(
        c_prb, tier_ids[0], (1.0, 0.5), (0.0, 0.5),
        waypoints=[(236, 232), (236, 294), (554, 294), (554, 82)],
        stroke=str(ap["acc_dk"]), stroke_width=1.15, dashed=True, rounded=False, cid="e_clamp_l4",
    )

    b.add_divider_line(12, 316, 800, 316, dashed=False, color="#D1D5DB", stroke_width=0.75, cid="ncm_div")
    b.add_legend(
        14, 324,
        [
            ("heavy", str(ap["pri_dk"]), "Sparse Feature Extraction"),
            ("dashed", str(ap["acc_dk"]), "Hallucination Probe / Clamp"),
            ("box", str(ap["pri_mid"]), "Cortical-Aligned Parcel", s),
            ("box", str(ap["acc_mid"]), "High-Order Hierarchy Tier", s),
        ],
        gap=16.0, font_size=t4, cid="ncm_leg",
    )
    return b


def _build_neurocogmap_panel_b_cortical() -> plt.Figure:
    """Panel (b) 7-network functional encoding profile + pure-vector LH Lateral & Medial cortex (`batlow`)."""
    configure_sigmod_rc(scale=1.02, theme="editorial_nature")
    fig = plt.figure(figsize=(7.02, 1.92))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.16, 1.0, 1.0], left=0.10, right=0.895, bottom=0.22, top=0.86, wspace=0.08)
    ax_net = fig.add_subplot(gs[0, 0])
    ax_lat = fig.add_subplot(gs[0, 1])
    ax_med = fig.add_subplot(gs[0, 2])

    rng = np.random.default_rng(705)
    nets = [
        ("Visual", 0.212),
        ("SomMot", 0.258),
        ("SalVent", 0.368),
        ("DorsAttn", 0.389),
        ("Limbic", 0.398),
        ("Control", 0.426),
        ("Default", 0.448),
    ]
    y_pos = np.arange(len(nets))
    means = [v for _, v in nets]
    cols = [sample_scientific_cmap("batlow", (v - 0.18) / (0.46 - 0.18)) for v in means]
    ax_net.barh(y_pos, means, height=0.62, color=cols, edgecolor=EXP_PALETTE["spine"], linewidth=0.65, alpha=0.88, zorder=3)
    for idx_n, mu_n in enumerate(means):
        pts = np.clip(rng.normal(mu_n, 0.022, size=8), 0.16, 0.50)
        jit = rng.uniform(-0.16, 0.16, size=len(pts))
        ax_net.scatter(pts, np.full_like(pts, float(idx_n)) + jit, s=9.5, color="#FFFFFF", edgecolor="#1F2937", linewidth=0.55, zorder=5)
    ax_net.axvline(0.19, color="#991B1B", linestyle="--", linewidth=0.75, zorder=4)
    style_sigmod_axis(ax_net, grid_axis="x")
    ax_net.set_yticks(y_pos)
    ax_net.set_yticklabels([n for n, _ in nets], fontsize=6.4, fontweight="bold")
    ax_net.set_xlim(0.0, 0.52)
    ax_net.set_ylim(-0.55, 7.05)
    ax_net.set_xticks([0.0, 0.2, 0.4])
    ax_net.tick_params(axis="x", labelsize=6.3)
    ax_net.set_xlabel("Encoding Alignment r (mean = 0.412, FDR P < 0.001)", fontsize=6.5)
    ax_net.text(
        0.198, 6.48, "FDR P < 0.001", fontsize=5.6, fontweight="bold", color="#991B1B",
        ha="left", va="bottom", bbox=clean_mask(fc="#FFFFFF", pad=0.08, alpha=0.95), zorder=8,
    )
    ax_net.text(0.5, 1.03, "7-Network fMRI Encoding", transform=ax_net.transAxes, ha="center", va="bottom",
                fontsize=7.2, fontweight="bold", color=EXP_PALETTE["ink"])

    scores_lat = {
        "Prefrontal": 0.445,
        "Frontal": 0.392,
        "Parietal": 0.418,
        "Temporal": 0.436,
        "Motor": 0.258,
        "Sensory": 0.242,
        "Occipital": 0.215,
    }
    scores_med = {
        "Prefrontal": 0.452,
        "Parietal": 0.428,
        "Limbic": 0.388,
        "Temporal": 0.365,
        "Motor": 0.262,
        "Occipital": 0.208,
    }
    plot_cortical_or_functional_map(
        ax_lat, scores_lat, view="lateral", cmap="batlow", vmin=0.18, vmax=0.46,
        parcel_labels=True, hemisphere="LH", show_colorbar=False,
    )
    plot_cortical_or_functional_map(
        ax_med, scores_med, view="medial", cmap="batlow", vmin=0.18, vmax=0.46,
        parcel_labels=True, hemisphere="LH", show_colorbar=False,
    )
    ax_lat.text(0.5, 1.02, "LH Lateral Cortex", transform=ax_lat.transAxes, ha="center", va="bottom",
                fontsize=7.2, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_med.text(0.5, 1.02, "LH Medial Cortex", transform=ax_med.transAxes, ha="center", va="bottom",
                fontsize=7.2, fontweight="bold", color=EXP_PALETTE["ink"])

    # Dedicated pure-vector stepped colorbar on right (label placed cleanly on right side)
    cax = fig.add_axes([0.910, 0.22, 0.014, 0.62])
    cmap_obj = get_scientific_cmap("batlow")
    y_edges = np.linspace(0.18, 0.46, 65)
    vals = 0.5 * (y_edges[:-1] + y_edges[1:])
    cax.pcolormesh([0.0, 1.0], y_edges, vals[:, None], cmap=cmap_obj, vmin=0.18, vmax=0.46, shading="flat")
    cax.set_xticks([])
    cax.yaxis.tick_right()
    cax.yaxis.set_label_position("right")
    cax.set_yticks([0.20, 0.32, 0.45])
    cax.tick_params(labelsize=6.3, length=2.2, pad=1.8)
    cax.set_ylabel("Alignment r", fontsize=6.7, fontweight="bold", labelpad=3.5)
    for sp in cax.spines.values():
        sp.set_linewidth(0.65)
        sp.set_color(EXP_PALETTE["spine"])
    return fig


def _build_neurocogmap_panel_c_hallucination() -> plt.Figure:
    """Panel (c) separated mechanistic localization (`c1`) vs causal clamping intervention (`c2`)."""
    configure_sigmod_rc(scale=1.0, theme="editorial_nature")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.54, 2.24), gridspec_kw={"width_ratios": [1.18, 0.95]})
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.22, top=0.87, wspace=0.34)

    rng = np.random.default_rng(17)
    hier_data = [
        ("L1\nPercep.", rng.normal(-0.4, 1.3, 14)),
        ("L2\nRepr.", rng.normal(1.6, 1.5, 14)),
        ("L3\nAbstr.", rng.normal(6.3, 1.7, 16)),
        ("L4\nAppl.", rng.normal(3.8, 1.4, 15)),
    ]
    pal_h = [
        sample_scientific_cmap("batlow", 0.18),
        sample_scientific_cmap("batlow", 0.42),
        sample_scientific_cmap("batlow", 0.72),
        sample_scientific_cmap("batlow", 0.86),
    ]
    plot_raincloud_or_dot_box(
        ax1, hier_data, palette=pal_h, show_half_violin=True, show_box=True, show_dots=True,
        dot_size=13.0, violin_width=0.34, seed=17,
    )
    ax1.axhline(0.0, color="#64748B", linestyle="--", linewidth=0.75, zorder=1)
    style_sigmod_axis(ax1, grid_axis="y")
    ax1.set_ylim(-4.8, 12.2)
    ax1.set_ylabel("Δ Activation (Truth. − Halluc.)", fontsize=6.8)
    ax1.tick_params(axis="both", labelsize=6.3)
    ax1.text(
        0.03, 0.96, "Mechanism (Probe)\nL3 peak P < 0.001", transform=ax1.transAxes,
        ha="left", va="top", fontsize=6.2, fontweight="bold", color=EXP_PALETTE["ink"],
        bbox=clean_mask(fc="#FFFFFF", pad=0.10, alpha=0.95), zorder=9,
    )

    tasks = ["MedHallu", "TruthQA", "HaluEval", "FactScore", "BioASQ", "NQ-Open"]
    before = [72.2, 53.1, 64.5, 68.0, 74.4, 47.2]
    after = [81.6, 61.8, 72.9, 75.4, 80.8, 53.9]
    plot_paired_slopegraph(
        ax2, before, after, labels=tasks, cond_names=("Base", "+Clamp"),
        highlight_direction=True, show_summary=True, show_delta_badge=False,
    )
    ax2.set_ylim(42.0, 96.5)
    ax2.set_ylabel("Truthful Acc. (%)", fontsize=6.8)
    ax2.tick_params(axis="both", labelsize=6.3)
    ax2.text(
        0.03, 0.96,
        "Intervention (+Clamp)\n6/6 improved (Δ=+7.83)",
        transform=ax2.transAxes, ha="left", va="top",
        fontsize=6.1, fontweight="bold", color=EXP_PALETTE["ink"],
        bbox=clean_mask(fc="#FFFFFF", pad=0.10, alpha=0.95), zorder=10,
    )
    return fig


def _build_neurocogmap_panel_d_rsa() -> plt.Figure:
    """Panel (d) block-clustered cognitive-cortical RSA similarity matrix (`vik` zero-centered)."""
    configure_sigmod_rc(scale=1.0, theme="editorial_nature")
    fig, ax = plt.subplots(1, 1, figsize=(3.46, 2.24))
    fig.subplots_adjust(left=0.17, right=0.86, bottom=0.19, top=0.91)

    rng = np.random.default_rng(2026)
    n = 12
    mat = rng.normal(0.02, 0.08, size=(n, n))
    blocks = [(0, 3, 0.54), (3, 6, 0.49), (6, 9, 0.44), (9, 12, 0.47)]
    for s_i, e_i, mu in blocks:
        mat[s_i:e_i, s_i:e_i] = mu + rng.normal(0.0, 0.05, size=(e_i - s_i, e_i - s_i))
    # Mild negative anti-correlation between Default (0:3) and SalVent/SomVis (6:12)
    mat[0:3, 6:9] = -0.34 + rng.normal(0.0, 0.05, size=(3, 3))
    mat[6:9, 0:3] = mat[0:3, 6:9].T
    mat[0:3, 9:12] = -0.26 + rng.normal(0.0, 0.05, size=(3, 3))
    mat[9:12, 0:3] = mat[0:3, 9:12].T
    mat = 0.5 * (mat + mat.T)
    np.fill_diagonal(mat, 0.64)

    parcels = ["DMN-1", "DMN-2", "DMN-3", "CTR-1", "CTR-2", "CTR-3", "SAL-1", "SAL-2", "SAL-3", "VIS-1", "MOT-1", "MOT-2"]
    spans = [(0, 3, "Default"), (3, 6, "Control"), (6, 9, "SalVent"), (9, 12, "SomVis")]
    plot_similarity_matrix(
        ax, mat, row_labels=parcels, col_labels=parcels,
        cmap="vik", vmin=-0.65, vmax=0.65, group_spans=spans,
        cbar_label="RSA Similarity r", show_colorbar=True,
    )
    ax.text(
        0.5, -0.25, "Mantel r = 0.774 (P < 1e-4) across cortical-LLM blocks",
        transform=ax.transAxes, ha="center", va="top", fontsize=6.4, fontweight="bold",
        color=EXP_PALETTE["ink_sub"],
    )
    return fig


def build_showcase_1_neurocogmap(ex_dir: Path) -> Dict[str, Any]:
    stem = "v17_neurocogmap_cognitive_composite"
    drawio_p = ex_dir / f"{stem}.drawio"
    svg_p = ex_dir / f"{stem}.svg"
    pdf_p = ex_dir / f"{stem}.pdf"
    png_p = ex_dir / f"{stem}.png"

    b_a = build_neurocogmap_schematic_drawio()
    drawio_p.write_text(b_a.to_xml_string(), encoding="utf-8")

    issues = validate_drawio(drawio_p)
    assert not issues, f"{drawio_p.name} validation issues: {issues}"
    aq = audit_academic_quality(drawio_p, figure_genre="cognitive_composite")
    assert aq.get("cartoon_score", 99) == 0, f"Cartoon triggers: {aq.get('cartoon_triggers')}"

    fig_b = _build_neurocogmap_panel_b_cortical()
    fig_c = _build_neurocogmap_panel_c_hallucination()
    fig_d = _build_neurocogmap_panel_d_rsa()

    panels = [
        PanelSpec(
            "a", drawio_p, 0.04, 0.04, 7.12, 3.24,
            title="LLM-to-Cognitive Parcel & 4-Tier Hierarchy Pipeline",
            label_style="nature_lower",
            pad_in=0.01,
        ),
        PanelSpec(
            "b", fig_b, 0.04, 3.36, 7.12, 2.12,
            title="Human Cortical Alignment Across 7 Functional Networks (Crameri batlow)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "c", fig_c, 0.04, 5.56, 3.60, 2.36,
            title="Hallucination Probe vs. Parcel Clamp (信)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "d", fig_d, 3.72, 5.56, 3.44, 2.36,
            title="Cognitive–Cortical RSA Matrix (vik)",
            label_style="nature_lower",
        ),
    ]
    dividers = [
        (0.08, 3.31, 7.12, 3.31),
        (0.08, 5.51, 7.12, 5.51),
        (3.66, 5.60, 3.66, 7.88),
    ]
    res = compose_hybrid_vector_figure(
        panels, svg_p, out_pdf=pdf_p, out_png=png_p,
        width_in=7.20, height_in=7.98, medium="paper", divider_rules=dividers,
    )
    res["drawio_quality"] = aq
    return res


# ==============================================================================
# SHOWCASE 2: CLASSIC AI (RESNET, U-NET, CLIP) & NEURIPS ORAL MOE (`达`)
# ==============================================================================


def _build_resnet_quadrant_drawio() -> DrawioBuilder:
    """Quadrant (a): ResNet Fig. 2 Minimal Residual Block + Bottleneck Skip Comparison."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    s = str(ap["stroke"])
    ink = str(ap["ink"])

    b = DrawioBuilder("v17-resnet-a", "ResNet Residual Learning Building Block", 464, 246)

    # Left: Classic 2-layer Basic Residual Block F(x) + x
    x_in = b.add_rect(44, 10, 112, 24, "Input <b>x</b>", fill=str(ap["wash_neutral"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=10.5, cid="rn_x")
    w1 = b.add_rect(36, 52, 128, 34, "3×3 Conv, 64 + BN", fill="#FFFFFF", stroke=s, stroke_width=0.9, arc_size=0, font_size=10.2, cid="rn_w1")
    w2 = b.add_rect(36, 110, 128, 34, "3×3 Conv, 64 + BN", fill="#FFFFFF", stroke=s, stroke_width=0.9, arc_size=0, font_size=10.2, cid="rn_w2")
    op_add = b.add_math_op_node(89, 168, symbol="⊕", size=22, stroke=s, fill=str(ap["pri_lt"]), font_size=12.0, cid="rn_add")
    out_h = b.add_rect(40, 208, 120, 26, "<b>F(x) + x</b> (ReLU)", fill=str(ap["pri_mid"]), stroke=s, stroke_width=0.9, arc_size=0, font_size=10.2, cid="rn_out")

    b.add_edge(x_in, w1, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_rn1")
    b.add_edge(w1, w2, (0.5, 1.0), (0.5, 0.0), edge_label="ReLU", label_font_size=9.5, label_offset=(18.0, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_rn2")
    b.add_edge(w2, op_add, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_rn3")
    b.add_edge(op_add, out_h, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="e_rn4")
    b.add_skip_arc(x_in, op_add, side="right", offset=22, label="x (identity)", stroke=str(ap["pri_dk"]), stroke_width=1.25, curved=True, label_font_size=9.2, cid="rn_skip")
    b.add_rect(2, 78, 32, 40, "<b>F(x)</b>", fill="none", stroke="none", font_size=10.8, font_color=ink, cid="rn_fx_lbl")

    b.add_divider_line(256, 14, 256, 232, dashed=True, color="#CBD5E1", stroke_width=0.75, cid="rn_vdiv")

    # Right: 1x1-3x3-1x1 Bottleneck Projection Block (ResNet-50/152 Fig. 5)
    bx_in = b.add_rect(275, 10, 110, 24, "256-d Input <b>x</b>", fill=str(ap["wash_neutral"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=10.0, cid="bn_x")
    bw1 = b.add_rect(270, 46, 120, 28, "1×1, 64 (Reduce)", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=10.0, cid="bn_1")
    bw2 = b.add_rect(270, 86, 120, 28, "3×3, 64 (Spatial)", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=10.0, cid="bn_2")
    bw3 = b.add_rect(270, 126, 120, 28, "1×1, 256 (Expand)", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=10.0, cid="bn_3")
    b_add = b.add_math_op_node(319, 170, symbol="⊕", size=22, stroke=s, fill=str(ap["acc_lt"]), font_size=12.0, cid="bn_add")
    b_out = b.add_rect(272, 208, 116, 26, "<b>H(x)</b> 256-d Out", fill=str(ap["acc_mid"]), stroke=s, stroke_width=0.9, arc_size=0, font_size=10.0, cid="bn_out")

    b.add_edge(bx_in, bw1, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=0.95, rounded=False, cid="e_bn1")
    b.add_edge(bw1, bw2, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=0.95, rounded=False, cid="e_bn2")
    b.add_edge(bw2, bw3, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=0.95, rounded=False, cid="e_bn3")
    b.add_edge(bw3, b_add, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=0.95, rounded=False, cid="e_bn4")
    b.add_edge(b_add, b_out, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=0.95, rounded=False, cid="e_bn5")
    b.add_skip_arc(bx_in, b_add, side="right", offset=22, label="W_s x", dashed=True, stroke=str(ap["acc_dk"]), stroke_width=1.15, curved=True, label_font_size=9.2, cid="bn_skip")
    return b


def _build_unet_quadrant_drawio() -> DrawioBuilder:
    """Quadrant (b): U-Net Fig. 1 Spatialized Multi-Scale Tensor Volume Bars + Copy-and-Crop Skips."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    s = str(ap["stroke"])

    b = DrawioBuilder("v17-unet-b", "U-Net Spatialized Multi-Scale Encoder-Decoder", 448, 246)

    # Contracting encoder path (height encodes spatial resolution, width encodes channel count)
    e1 = b.add_tensor_volume_bar(24, 22, 13, 84, fill=str(ap["pri_mid"]), stroke=s, ch_label="64", res_label="256²", font_size=9.2, cid="un_e1")
    e2 = b.add_tensor_volume_bar(78, 72, 17, 62, fill=str(ap["pri_mid"]), stroke=s, ch_label="128", res_label="128²", font_size=9.2, cid="un_e2")
    e3 = b.add_tensor_volume_bar(136, 118, 22, 44, fill=str(ap["pri_mid"]), stroke=s, ch_label="256", res_label="64²", font_size=9.2, cid="un_e3")
    bot = b.add_tensor_volume_bar(198, 162, 34, 28, fill=str(ap["acc_mid"]), stroke=s, ch_label="512", res_label="32²", font_size=9.2, cid="un_bot")

    # Expanding decoder path (concatenated features -> spatial recovery)
    d3 = b.add_tensor_volume_bar(274, 118, 24, 44, fill=str(ap["pri_lt"]), stroke=s, ch_label="256", res_label="64²", font_size=9.2, cid="un_d3")
    d2 = b.add_tensor_volume_bar(334, 72, 18, 62, fill=str(ap["pri_lt"]), stroke=s, ch_label="128", res_label="128²", font_size=9.2, cid="un_d2")
    d1 = b.add_tensor_volume_bar(388, 22, 14, 84, fill="#FFFFFF", stroke=s, ch_label="64→2", res_label="256²", font_size=9.2, cid="un_d1")

    # Max-pool 2x2 downward steps routed cleanly in inter-column alleys (zero text crossings!)
    b.add_edge(e1, e2, (1.0, 0.84), (0.0, 0.66), waypoints=[(60, 93), (60, 113)], stroke=str(ap["acc_dk"]), stroke_width=1.3, rounded=False, cid="e_pool1")
    b.add_edge(e2, e3, (1.0, 0.82), (0.0, 0.68), waypoints=[(118, 123), (118, 148)], stroke=str(ap["acc_dk"]), stroke_width=1.3, rounded=False, cid="e_pool2")
    b.add_edge(e3, bot, (1.0, 0.80), (0.0, 0.50), waypoints=[(180, 153), (180, 176)], stroke=str(ap["acc_dk"]), stroke_width=1.3, rounded=False, cid="e_pool3")

    # Up-conv 2x2 upward steps routed symmetrically in inter-column alleys
    b.add_edge(bot, d3, (1.0, 0.50), (0.0, 0.80), waypoints=[(256, 176), (256, 153)], stroke=str(ap["pri_dk"]), stroke_width=1.3, rounded=False, cid="e_up3")
    b.add_edge(d3, d2, (1.0, 0.68), (0.0, 0.82), waypoints=[(318, 148), (318, 123)], stroke=str(ap["pri_dk"]), stroke_width=1.3, rounded=False, cid="e_up2")
    b.add_edge(d2, d1, (1.0, 0.66), (0.0, 0.84), waypoints=[(372, 113), (372, 93)], stroke=str(ap["pri_dk"]), stroke_width=1.3, rounded=False, cid="e_up1")

    # Horizontal copy-and-crop skip connections across matched spatial scales!
    b.add_edge(e1, d1, (1.0, 0.30), (0.0, 0.30), edge_label="copy and crop", label_font_size=9.2, label_offset=(0.0, -9.0), stroke="#64748B", stroke_width=1.1, dashed=True, rounded=False, cid="e_sk1")
    b.add_edge(e2, d2, (1.0, 0.34), (0.0, 0.34), edge_label="skip 128²", label_font_size=9.0, label_offset=(0.0, -9.0), stroke="#64748B", stroke_width=1.1, dashed=True, rounded=False, cid="e_sk2")
    b.add_edge(e3, d3, (1.0, 0.34), (0.0, 0.34), stroke="#64748B", stroke_width=1.1, dashed=True, rounded=False, cid="e_sk3")

    b.add_divider_line(14, 214, 434, 214, dashed=False, color="#E2E8F0", stroke_width=0.7, cid="un_div")
    b.add_legend(
        16, 222,
        [
            ("heavy", str(ap["acc_dk"]), "max pool 2×2"),
            ("heavy", str(ap["pri_dk"]), "up-conv 2×2"),
            ("dashed", "#64748B", "copy-and-crop skip"),
        ],
        gap=16.0, font_size=9.4, cid="un_leg",
    )
    return b


def _build_clip_quadrant_drawio() -> DrawioBuilder:
    """Quadrant (c): CLIP Fig. 1 3-Stage Contrastive (I_i · T_j) Pre-training -> Zero-Shot Classifier."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    s = str(ap["stroke"])
    ink = str(ap["ink"])

    b = DrawioBuilder("v17-clip-c", "CLIP Contrastive Pre-training and Zero-Shot Prediction", 448, 246)

    # (1) Contrastive Pre-training
    b.add_rect(8, 4, 206, 18, "<b>(1) Contrastive Pre-training</b>", fill="none", stroke="none", align="left", font_size=10.5, font_color=ink, cid="cl_h1")
    t_enc = _add_sharp_icon_card(
        b, 10, 28, 128, 38, "Text Encoder", '"aussie pup" → T₁..T₄',
        icon="contrastive_pair_matrix", icon_accent="blue", icon_size=16.0,
        fill=str(ap["pri_lt"]), stroke=s, title_size=10.2, subtitle_size=9.0, cid="cl_tenc",
    )
    i_enc = _add_sharp_icon_card(
        b, 10, 128, 128, 38, "Image Encoder", "Batch Images → I₁..I₄",
        icon="feature_attribution_heatmap", icon_accent="coral", icon_size=16.0,
        fill=str(ap["acc_lt"]), stroke=s, title_size=10.2, subtitle_size=9.0, cid="cl_ienc",
    )
    grid = b.add_contrastive_matrix_grid(
        152, 74, n=4, cell_size=26, row_prefix="I", col_prefix="T",
        diag_fill=str(ap["pri_mid"]), off_fill="#FFFFFF", stroke=s,
        accent_stroke=str(ap["pri_dk"]), font_size=9.0, cid="cl_mat",
    )
    b.add_edge(t_enc, grid, (1.0, 0.5), (0.55, 0.0), waypoints=[(222, 47), (222, 74)], stroke=s, stroke_width=0.95, rounded=False, cid="e_cl1")
    b.add_edge(i_enc, grid, (1.0, 0.5), (0.0, 0.55), stroke=s, stroke_width=0.95, rounded=False, cid="e_cl2")

    b.add_divider_line(292, 10, 292, 236, dashed=True, color="#CBD5E1", stroke_width=0.75, cid="cl_vdiv")

    # (2) Prompt Classifier & (3) Zero-Shot Inference
    b.add_rect(300, 4, 132, 18, "<b>(2) Prompt Classifier</b>", fill="none", stroke="none", align="left", font_size=10.2, font_color=ink, cid="cl_h2")
    p_box = b.add_rect(
        302, 26, 126, 44,
        "<span style='font-family:monospace;font-size:9.2px;'>\"A photo of a {cls}\"</span><br/>"
        "<span style='font-size:9.0px;color:#374151;'>{plane, car, <b>dog</b>, bird}</span>",
        fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=9.5, cid="cl_prm",
    )
    b.add_rect(300, 84, 126, 18, "<b>(3) Zero-Shot Test</b>", fill="none", stroke="none", align="left", font_size=10.2, font_color=ink, cid="cl_h3")
    z_row, z_slots = b.add_slot_rail(
        302, 108, 126, 44,
        slots=["I₁·T₁", "I₁·T₂", "I₁·T₃", "I₁·T₄"],
        title="Cosine Sim. Row", title_pos="top",
        fills=["#FFFFFF", "#FFFFFF", str(ap["acc_mid"]), "#FFFFFF"],
        strokes=[s, s, str(ap["acc_dk"]), s],
        stroke_width=0.85, font_size=9.0, title_size=9.2, cid="cl_zrow",
    )
    z_out = b.add_rect(
        302, 176, 126, 36,
        "argmax → <b>\"a dog\"</b>",
        fill=str(ap["acc_lt"]), stroke=str(ap["acc_dk"]), stroke_width=0.95, arc_size=0, font_size=10.0, cid="cl_zout",
    )
    b.add_edge(p_box, z_row, (1.0, 0.5), (1.0, 0.5), waypoints=[(440, 48), (440, 138)], stroke=s, stroke_width=0.95, rounded=False, cid="e_cl3")
    b.add_edge(z_slots[2], z_out, (0.5, 1.0), (0.5, 0.0), stroke=str(ap["acc_dk"]), stroke_width=1.2, rounded=False, cid="e_cl4")
    b.add_subcaption(10, 218, 274, "Maximize N diagonal pairs; suppress N²−N off-diagonals", font_size=9.4, font_color="#374151")
    return b


def _build_moe_fan_drawio() -> DrawioBuilder:
    """Quadrant (d-left) Draw.io schematic: NeurIPS Oral MoE Routing Diversification + Specialization Fan."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    s = str(ap["stroke"])

    b = DrawioBuilder("v17-moe-fan", "NeurIPS Oral MoE Top-k Specialized Routing Fan", 268, 246)
    b.add_rect(
        8, 8, 252, 34,
        "<b>ℒ = αℒ<sub>aux</sub> + γℒ<sub>v</sub> + βℒ<sub>o</sub></b><br/>"
        "<span style='font-size:9.0px;color:#374151;'>Diversify Scores (ℒ<sub>v</sub>) + Orthogonalize Experts (ℒ<sub>o</sub>)</span>",
        fill=str(ap["wash_neutral"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=10.0, cid="moe_eq",
    )
    b.add_moe_routing_fan(
        8, 52, 252, 184,
        tokens=[
            ("t₁ Code", str(ap["pri_lt"])),
            ("t₂ Math", str(ap["pri_lt"])),
            ("t₃ Bio", str(ap["acc_lt"])),
            ("t₄ Law", "#FFFFFF"),
        ],
        router_label="Top-k Gate<br/>(Low Var.)",
        experts=[
            {"label": "E₂₉ Code", "fill": str(ap["pri_mid"])},
            {"label": "E₄₄ Math", "fill": str(ap["pri_lt"])},
            {"label": "E₆₁ Bio", "fill": str(ap["acc_mid"])},
            {"label": "E₁₂ Law", "fill": "#FFFFFF"},
        ],
        active_routes=[
            {"tok": 0, "exp": 0, "weight": 0.92, "accent": False},
            {"tok": 1, "exp": 1, "weight": 0.88, "accent": False},
            {"tok": 2, "exp": 2, "weight": 0.90, "accent": True},
            {"tok": 3, "exp": 3, "weight": 0.78, "accent": False},
            {"tok": 0, "exp": 1, "weight": 0.25, "accent": False},
        ],
        primary_fill=str(ap["pri_lt"]),
        accent_fill=str(ap["acc_lt"]),
        stroke=s,
        font_size=9.2,
        show_inactive_edges=False,
        cid="moe_fan_core",
    )
    return b


def _build_full_showcase2_editable_drawio() -> DrawioBuilder:
    """Unified 2x2 native editable `.drawio` combining ResNet, U-Net, CLIP, and MoE Oral Fan."""
    set_paper_theme("editorial_nature")
    ap = get_academic_print_style("steel_coral")
    s = str(ap["stroke"])
    ink = str(ap["ink"])

    b = DrawioBuilder(
        "v17-classic-ai-and-moe-da",
        "v17 Classic AI & NeurIPS Oral MoE Expressiveness (达): ResNet, U-Net, CLIP, MoE Specialization",
        916,
        526,
    )

    # Quadrant A (top-left): ResNet
    b.add_boundary_frame(12, 24, 434, 224, title="(a) ResNet Minimal Residual Block", subtitle="(U11)", border_style="solid", title_pos="top_outside", fill="#FFFFFF", stroke="#CBD5E1", stroke_width=0.8, arc_size=0, title_size=11.5, subtitle_size=9.5, icon="residual_skip_block", icon_accent="blue", cid="qa_frame")
    ax_in = b.add_rect(66, 38, 116, 24, "Input x", fill=str(ap["wash_neutral"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=10.2, bold=False, cid="qa_x")
    aw1 = b.add_rect(56, 80, 136, 32, "3×3 Weight Layer + BN", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=10.2, bold=False, cid="qa_w1")
    aw2 = b.add_rect(56, 134, 136, 32, "3×3 Weight Layer + BN", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=10.2, bold=False, cid="qa_w2")
    a_add = b.add_math_op_node(113, 184, symbol="⊕", size=22, stroke=s, fill=str(ap["pri_lt"]), font_size=11.5, cid="qa_add")
    a_out = b.add_rect(60, 216, 128, 24, "<b>F(x) + x</b> (ReLU)", fill=str(ap["pri_mid"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=10.2, bold=False, cid="qa_out")
    b.add_edge(ax_in, aw1, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="qa_e1")
    b.add_edge(aw1, aw2, (0.5, 1.0), (0.5, 0.0), edge_label="ReLU", label_font_size=9.4, label_offset=(18.0, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="qa_e2")
    b.add_edge(aw2, a_add, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="qa_e3")
    b.add_edge(a_add, a_out, (0.5, 1.0), (0.5, 0.0), stroke=s, stroke_width=1.0, rounded=False, cid="qa_e4")
    b.add_skip_arc(ax_in, a_add, side="right", offset=22, label="x (identity)", stroke=str(ap["pri_dk"]), stroke_width=1.15, curved=True, label_font_size=9.5, cid="qa_skip")
    b.add_rect(16, 102, 36, 34, "F(x)", fill="none", stroke="none", font_size=11.0, font_color=ink, bold=False, cid="qa_fx")
    b.add_rect(312, 66, 120, 122, "Zero-Degradation<br/><span style='font-size:9.4px;color:#374151;'>If optimal map is<br/>identity, driving<br/>F(x) → 0 is easier<br/>than H(x) → x.</span>", fill=str(ap["wash_pri"]), stroke=s, stroke_width=0.8, arc_size=0, font_size=10.2, bold=False, cid="qa_note")

    # Quadrant B (top-right): U-Net
    b.add_boundary_frame(470, 24, 434, 224, title="(b) U-Net Multi-Scale Tensor Topology", subtitle="(U12)", border_style="solid", title_pos="top_outside", fill="#FFFFFF", stroke="#CBD5E1", stroke_width=0.8, arc_size=0, title_size=11.5, subtitle_size=9.5, icon="unet_skip_topology", icon_accent="blue", cid="qb_frame")
    ue1 = b.add_tensor_volume_bar(494, 44, 13, 76, fill=str(ap["pri_mid"]), stroke=s, ch_label="64", res_label="256²", font_size=9.2, cid="qb_e1")
    ue2 = b.add_tensor_volume_bar(552, 88, 17, 56, fill=str(ap["pri_mid"]), stroke=s, ch_label="128", res_label="128²", font_size=9.2, cid="qb_e2")
    ue3 = b.add_tensor_volume_bar(612, 130, 22, 40, fill=str(ap["pri_mid"]), stroke=s, ch_label="256", res_label="64²", font_size=9.2, cid="qb_e3")
    ubot = b.add_tensor_volume_bar(674, 172, 32, 26, fill=str(ap["acc_mid"]), stroke=s, ch_label="512", res_label="32²", font_size=9.2, cid="qb_bot")
    ud3 = b.add_tensor_volume_bar(746, 130, 22, 40, fill=str(ap["pri_lt"]), stroke=s, ch_label="256", res_label="64²", font_size=9.2, cid="qb_d3")
    ud2 = b.add_tensor_volume_bar(804, 88, 17, 56, fill=str(ap["pri_lt"]), stroke=s, ch_label="128", res_label="128²", font_size=9.2, cid="qb_d2")
    ud1 = b.add_tensor_volume_bar(860, 44, 13, 76, fill="#FFFFFF", stroke=s, ch_label="64→2", res_label="256²", font_size=9.2, cid="qb_d1")
    b.add_edge(ue1, ue2, (1.0, 0.84), (0.0, 0.66), waypoints=[(532, 108), (532, 125)], stroke=str(ap["acc_dk"]), stroke_width=1.25, rounded=False, cid="qb_p1")
    b.add_edge(ue2, ue3, (1.0, 0.82), (0.0, 0.68), waypoints=[(592, 134), (592, 157)], stroke=str(ap["acc_dk"]), stroke_width=1.25, rounded=False, cid="qb_p2")
    b.add_edge(ue3, ubot, (1.0, 0.80), (0.0, 0.50), waypoints=[(655, 162), (655, 185)], stroke=str(ap["acc_dk"]), stroke_width=1.25, rounded=False, cid="qb_p3")
    b.add_edge(ubot, ud3, (1.0, 0.50), (0.0, 0.80), waypoints=[(728, 185), (728, 162)], stroke=str(ap["pri_dk"]), stroke_width=1.25, rounded=False, cid="qb_u3")
    b.add_edge(ud3, ud2, (1.0, 0.68), (0.0, 0.82), waypoints=[(788, 157), (788, 134)], stroke=str(ap["pri_dk"]), stroke_width=1.25, rounded=False, cid="qb_u2")
    b.add_edge(ud2, ud1, (1.0, 0.66), (0.0, 0.84), waypoints=[(842, 125), (842, 108)], stroke=str(ap["pri_dk"]), stroke_width=1.25, rounded=False, cid="qb_u1")
    b.add_edge(ue1, ud1, (1.0, 0.30), (0.0, 0.30), edge_label="copy and crop", label_font_size=9.2, label_offset=(0.0, -9.0), stroke="#64748B", stroke_width=1.05, dashed=True, rounded=False, cid="qb_s1")
    b.add_edge(ue2, ud2, (1.0, 0.34), (0.0, 0.34), stroke="#64748B", stroke_width=1.05, dashed=True, rounded=False, cid="qb_s2")
    b.add_edge(ue3, ud3, (1.0, 0.34), (0.0, 0.34), stroke="#64748B", stroke_width=1.05, dashed=True, rounded=False, cid="qb_s3")
    b.add_legend(486, 224, [("heavy", str(ap["acc_dk"]), "pool 2×2"), ("heavy", str(ap["pri_dk"]), "up-conv 2×2"), ("dashed", "#64748B", "copy-crop skip")], gap=14.0, font_size=9.2, cid="qb_leg")

    # Quadrant C (bottom-left): CLIP
    b.add_boundary_frame(12, 282, 434, 226, title="(c) CLIP Contrastive Pre-training → Zero-Shot", subtitle="(U13)", border_style="solid", title_pos="top_outside", fill="#FFFFFF", stroke="#CBD5E1", stroke_width=0.8, arc_size=0, title_size=11.5, subtitle_size=9.5, icon="contrastive_pair_matrix", icon_accent="blue", cid="qc_frame")
    ct_e = b.add_rect(24, 300, 124, 38, "(1) Text Encoder<br/><span style='font-size:9.0px;'>captions → T₁..T₄</span>", fill=str(ap["pri_lt"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=9.8, bold=False, cid="qc_te")
    ci_e = b.add_rect(24, 396, 124, 38, "Image Encoder<br/><span style='font-size:9.0px;'>images → I₁..I₄</span>", fill=str(ap["acc_lt"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=9.8, bold=False, cid="qc_ie")
    c_mat = b.add_contrastive_matrix_grid(164, 344, n=4, cell_size=25, row_prefix="I", col_prefix="T", diag_fill=str(ap["pri_mid"]), off_fill="#FFFFFF", stroke=s, accent_stroke=str(ap["pri_dk"]), font_size=9.0, cid="qc_mat")
    b.add_edge(ct_e, c_mat, (1.0, 0.5), (0.55, 0.0), waypoints=[(232, 319), (232, 344)], stroke=s, stroke_width=0.95, rounded=False, cid="qc_e1")
    b.add_orthogonal_edge(ci_e, c_mat, stroke=s, stroke_width=0.95, rounded=False, cid="qc_e2")
    cp_b = b.add_rect(300, 300, 126, 44, "(2) Prompt Bank<br/><span style='font-family:monospace;font-size:9.0px;'>\"photo of {cls}\"</span>", fill="#FFFFFF", stroke=s, stroke_width=0.85, arc_size=0, font_size=9.6, bold=False, cid="qc_pb")
    cz_r, cz_s = b.add_slot_rail(300, 368, 126, 44, slots=["I₁T₁", "I₁T₂", "I₁T₃", "I₁T₄"], title="(3) Zero-Shot Row", title_pos="top", fills=["#FFFFFF", "#FFFFFF", str(ap["acc_mid"]), "#FFFFFF"], strokes=[s, s, str(ap["acc_dk"]), s], stroke_width=0.85, font_size=9.0, title_size=9.2, cid="qc_zr")
    cz_o = b.add_rect(300, 438, 126, 34, "argmax → <b>\"dog\"</b>", fill=str(ap["acc_lt"]), stroke=str(ap["acc_dk"]), stroke_width=0.85, arc_size=0, font_size=9.8, bold=False, cid="qc_zo")
    b.add_edge(cp_b, cz_r, (1.0, 0.5), (1.0, 0.5), waypoints=[(438, 322), (438, 398)], stroke=s, stroke_width=0.95, rounded=False, cid="qc_e3")
    b.add_orthogonal_edge(cz_s[2], cz_o, stroke=str(ap["acc_dk"]), stroke_width=1.15, rounded=True, cid="qc_e4")

    # Quadrant D (bottom-right): NeurIPS Oral MoE Routing Specialization
    b.add_boundary_frame(470, 282, 434, 226, title="(d) NeurIPS Oral MoE Expert Specialization", subtitle="(U14)", border_style="solid", title_pos="top_outside", fill="#FFFFFF", stroke="#CBD5E1", stroke_width=0.8, arc_size=0, title_size=11.5, subtitle_size=9.5, icon="router_gate_top_k", icon_accent="coral", cid="qd_frame")
    b.add_moe_routing_fan(
        484, 300, 256, 194,
        tokens=[("t₁ Code", str(ap["pri_lt"])), ("t₂ Math", str(ap["pri_lt"])), ("t₃ Bio", str(ap["acc_lt"])), ("t₄ Law", "#FFFFFF")],
        router_label="Top-k Router<br/>ℒ<sub>v</sub> + ℒ<sub>o</sub>",
        experts=[
            {"label": "E₂₉ Code", "fill": str(ap["pri_mid"])},
            {"label": "E₄₄ Math", "fill": str(ap["pri_lt"])},
            {"label": "E₆₁ Bio", "fill": str(ap["acc_mid"])},
            {"label": "E₁₂ Law", "fill": "#FFFFFF"},
        ],
        active_routes=[
            {"tok": 0, "exp": 0, "weight": 0.92},
            {"tok": 1, "exp": 1, "weight": 0.88},
            {"tok": 2, "exp": 2, "weight": 0.90, "accent": True},
            {"tok": 3, "exp": 3, "weight": 0.80},
        ],
        primary_fill=str(ap["pri_lt"]),
        accent_fill=str(ap["acc_lt"]),
        stroke=s,
        font_size=9.2,
        show_inactive_edges=False,
        cid="qd_fan",
    )
    b.add_rect(
        754, 304, 138, 86,
        "Before ℒ<sub>v</sub>+ℒ<sub>o</sub><br/>"
        "<span style='font-size:9.2px;color:#374151;'>High load variance;<br/>collapsed overlapping<br/>token embeddings.</span>",
        fill=str(ap["wash_neutral"]), stroke=s, stroke_width=0.85, arc_size=0, font_size=9.8, bold=False, cid="qd_bef",
    )
    b.add_rect(
        754, 410, 138, 84,
        "<b>After ℒ<sub>v</sub>+ℒ<sub>o</sub></b><br/>"
        "<span style='font-size:9.2px;color:#374151;'>Balanced load (-68%<br/>var.) &amp; 3 separated<br/>expert subspaces.</span>",
        fill=str(ap["acc_lt"]), stroke=str(ap["acc_dk"]), stroke_width=0.85, arc_size=0, font_size=9.8, bold=False, cid="qd_aft",
    )
    b.add_edge("qd_bef", "qd_aft", (0.5, 1.0), (0.5, 0.0), stroke=str(ap["acc_dk"]), stroke_width=1.2, rounded=False, cid="qd_e1")
    return b


def _build_moe_tsne_manifold_mpl() -> plt.Figure:
    """Quadrant (d-right) Matplotlib vector t-SNE: Collapsed OVERLAP vs Specialized Experts (NeurIPS Oral MoE Fig. 1)."""
    configure_sigmod_rc(scale=0.95, theme="editorial_nature")
    fig, axes = plt.subplots(1, 2, figsize=(2.42, 2.04))
    fig.subplots_adjust(left=0.03, right=0.98, bottom=0.14, top=0.82, wspace=0.18)

    rng = np.random.default_rng(2505)
    n_per = 45
    labels = ["E29 Code"] * n_per + ["E44 Math"] * n_per + ["E61 Bio"] * n_per

    # Before: heavily overlapping collapsed Gaussian cloud
    c_before = np.vstack([
        rng.normal([0.05, 0.02], [0.42, 0.36], size=(n_per, 2)),
        rng.normal([-0.04, -0.03], [0.40, 0.38], size=(n_per, 2)),
        rng.normal([0.02, -0.05], [0.44, 0.35], size=(n_per, 2)),
    ])
    # After L_v + L_o: 3 crisp radiating specialized arms (matching NeurIPS Oral MoE Fig. 1 right!)
    t1 = rng.uniform(0.25, 1.35, size=n_per)
    t2 = rng.uniform(0.25, 1.35, size=n_per)
    t3 = rng.uniform(0.25, 1.35, size=n_per)
    c_after = np.vstack([
        np.column_stack([-0.82 * t1 + rng.normal(0, 0.10, n_per), 0.72 * t1 + rng.normal(0, 0.10, n_per)]),
        np.column_stack([0.84 * t2 + rng.normal(0, 0.10, n_per), 0.68 * t2 + rng.normal(0, 0.10, n_per)]),
        np.column_stack([0.08 * t3 + rng.normal(0, 0.10, n_per), -0.95 * t3 + rng.normal(0, 0.10, n_per)]),
    ])

    pal_moe = ["#3D6B99", "#C88A3B", "#B85D6F"]
    moe_titles = ("Baseline (Overlap)", "Ours $\\mathcal{L}_v + \\mathcal{L}_o$ (Specialized)")
    plot_embedding_manifold_grid(
        axes,
        [(moe_titles[0], c_before), (moe_titles[1], c_after)],
        labels,
        palette=pal_moe,
        add_kde_contours=True,
        show_axes_frame=True,
        metric_badges=["Var=4.8e4", "Var=1.2e4"],
        point_size=9.5,
        show_legend=True,
        legend_panel=1,
        panel_label_inside=False,
    )
    for ax_m, m_title in zip(axes, moe_titles):
        ax_m.text(
            0.5, 1.04, m_title,
            transform=ax_m.transAxes, ha="center", va="bottom",
            fontsize=5.15, fontweight="bold", color=EXP_PALETTE["ink"],
        )
    fig.text(
        0.5, 0.02, "Top-3 Experts Token t-SNE Separation",
        ha="center", va="bottom", fontsize=6.5, fontweight="bold", color=EXP_PALETTE["ink_sub"],
    )
    return fig


def build_showcase_2_classic_ai_and_moe(ex_dir: Path) -> Dict[str, Any]:
    stem = "v17_classic_ai_and_moe_da"
    drawio_p = ex_dir / f"{stem}.drawio"
    svg_p = ex_dir / f"{stem}.svg"
    pdf_p = ex_dir / f"{stem}.pdf"
    png_p = ex_dir / f"{stem}.png"

    b_full = _build_full_showcase2_editable_drawio()
    drawio_p.write_text(b_full.to_xml_string(), encoding="utf-8")

    issues = validate_drawio(drawio_p)
    assert not issues, f"{drawio_p.name} validation issues: {issues}"
    aq = audit_academic_quality(drawio_p, figure_genre="ai_mechanism")
    assert aq.get("cartoon_score", 99) == 0, f"Cartoon triggers: {aq.get('cartoon_triggers')}"

    # Compose hybrid 2x2 figure uniting native Draw.io schematics (a, b, c, d-left) + Matplotlib t-SNE (d-right)
    b_res = _build_resnet_quadrant_drawio()
    b_unet = _build_unet_quadrant_drawio()
    b_clip = _build_clip_quadrant_drawio()
    b_moe_fan = _build_moe_fan_drawio()
    fig_moe_tsne = _build_moe_tsne_manifold_mpl()

    panels = [
        PanelSpec(
            "a", b_res, 0.04, 0.04, 3.48, 2.34,
            title="ResNet Minimal Residual & Bottleneck Skip (U11)",
            label_style="informs_paren",
        ),
        PanelSpec(
            "b", b_unet, 3.62, 0.04, 3.54, 2.34,
            title="U-Net Spatialized Multi-Scale Volume Bars (U12)",
            label_style="informs_paren",
        ),
        PanelSpec(
            "c", b_clip, 0.04, 2.48, 3.48, 2.38,
            title="CLIP 3-Stage Contrastive → Zero-Shot Grid (U13)",
            label_style="informs_paren",
        ),
        PanelSpec(
            "d", b_moe_fan, 3.62, 2.48, 1.92, 2.38,
            title="NeurIPS Oral MoE Routing & Token Separation (U14)",
            label_style="informs_paren",
        ),
        PanelSpec(
            "", fig_moe_tsne, 5.56, 2.68, 1.60, 2.16,
            title="",
            label_style="none",
            pad_in=0.01,
        ),
    ]
    dividers = [
        (3.56, 0.10, 3.56, 2.34),
        (0.08, 2.42, 7.12, 2.42),
        (3.56, 2.52, 3.56, 4.82),
    ]
    res = compose_hybrid_vector_figure(
        panels, svg_p, out_pdf=pdf_p, out_png=png_p,
        width_in=7.20, height_in=4.92, medium="paper", divider_rules=dividers,
    )
    res["drawio_quality"] = aq
    return res


# ==============================================================================
# SHOWCASE 3: WEISSGERBER STATISTICAL & DISTILL EMBEDDING HONESTY (`信`)
# ==============================================================================


def _match_mean_se(raw: np.ndarray, target_mean: float, target_se: float) -> np.ndarray:
    """Affine-calibrate a sample vector to have exact sample mean and standard error (Weissgerber Fig. 1)."""
    arr = np.asarray(raw, dtype=float)
    n = len(arr)
    cur_sd = float(np.std(arr, ddof=1))
    target_sd = target_se * np.sqrt(n)
    z = (arr - float(np.mean(arr))) / (cur_sd if cur_sd > 1e-9 else 1.0)
    return z * target_sd + target_mean


def _build_weissgerber_panel_a() -> plt.Figure:
    """Panel (a): Deceptive identical Mean +/- SE bars vs 4 unmasked distributions."""
    configure_sigmod_rc(scale=0.98, theme="morandi_sigmod")
    fig, axes = plt.subplots(
        1, 5, figsize=(4.42, 2.15), sharey=True,
        gridspec_kw={"width_ratios": [0.92, 1.0, 1.0, 1.0, 1.0]},
    )
    fig.subplots_adjust(left=0.10, right=0.99, bottom=0.22, top=0.84, wspace=0.14)

    mu_c, se_c = 12.5, 1.15
    mu_t, se_t = 16.5, 1.25

    # Subpanel 0: Deceptive Mean +/- SE bar chart
    ax_bar = axes[0]
    ax_bar.bar(
        [0, 1], [mu_c, mu_t], yerr=[se_c, se_t], width=0.58,
        color=["#94A3B8", "#3B6B9A"], edgecolor="#1F2937", linewidth=0.75,
        capsize=2.8, error_kw={"elinewidth": 0.85, "ecolor": "#1F2937"}, zorder=3,
    )
    style_sigmod_axis(ax_bar, grid_axis="y")
    ax_bar.set_xticks([0, 1])
    ax_bar.set_xticklabels(["Ctrl", "Ours"], fontsize=6.3)
    ax_bar.set_ylabel("Score (Identical Mean±SE)", fontsize=6.7)
    ax_bar.set_ylim(3.0, 30.2)
    ax_bar.text(0.5, 1.03, "Bar Chart\n(Masks Data)", transform=ax_bar.transAxes,
                ha="center", va="bottom", fontsize=6.3, fontweight="bold", color="#991B1B")
    ax_bar.text(0.5, 0.92, "12.5 vs 16.5", transform=ax_bar.transAxes,
                ha="center", va="top", fontsize=5.8, color=EXP_PALETTE["ink_sub"])

    rng = np.random.default_rng(1002128)
    regimes = [
        (
            "1. Symmetric\n(p = 0.018*)",
            _match_mean_se(rng.normal(0, 1, 10), mu_c, se_c),
            _match_mean_se(rng.normal(0, 1, 10), mu_t, se_t),
        ),
        (
            "2. Outlier\n(p = 0.24 ns)",
            _match_mean_se(rng.normal(0, 1, 10), mu_c, se_c),
            _match_mean_se(np.array([-0.42, -0.35, -0.31, -0.28, -0.22, -0.18, -0.15, -0.10, -0.05, 2.85]), mu_t, se_t),
        ),
        (
            "3. Bimodal\n(2 Subgroups)",
            _match_mean_se(np.concatenate([rng.normal(-1.1, 0.22, 6), rng.normal(1.1, 0.22, 6)]), mu_c, se_c),
            _match_mean_se(np.concatenate([rng.normal(-1.15, 0.22, 6), rng.normal(1.15, 0.22, 6)]), mu_t, se_t),
        ),
        (
            "4. Unequal n\n(n=14 vs 4)",
            _match_mean_se(rng.normal(0, 1, 14), mu_c, se_c),
            _match_mean_se(np.array([-1.0, -0.3, 0.2, 1.1]), mu_t, se_t),
        ),
    ]

    for idx, (r_title, d_c, d_t) in enumerate(regimes, start=1):
        ax_i = axes[idx]
        plot_raincloud_or_dot_box(
            ax_i,
            [("Ctrl", d_c), ("Ours", d_t)],
            palette=["#7B8794", "#3B6B9A"],
            show_half_violin=(len(d_t) >= 6),
            show_box=True,
            show_dots=True,
            dot_size=12.5,
            violin_width=0.30,
            seed=40 + idx,
        )
        style_sigmod_axis(ax_i, grid_axis="y")
        ax_i.set_ylim(3.0, 30.2)
        ax_i.tick_params(axis="x", labelsize=6.1)
        ax_i.text(0.5, 1.03, r_title, transform=ax_i.transAxes,
                  ha="center", va="bottom", fontsize=6.2, fontweight="bold", color=EXP_PALETTE["ink"])

    return fig


def _build_weissgerber_panel_b_slope() -> plt.Figure:
    """Panel (b): Paired AI ablation slopegraph revealing individual task directions."""
    configure_sigmod_rc(scale=0.98, theme="morandi_sigmod")
    fig, ax = plt.subplots(1, 1, figsize=(2.62, 2.15))
    fig.subplots_adjust(left=0.19, right=0.97, bottom=0.16, top=0.88)

    tasks = ["GSM8K", "MATH", "MMLU", "GPQA", "ARC-C", "BBH", "DROP", "HumanEval", "MBPP"]
    before = [74.2, 46.5, 78.0, 44.8, 83.1, 71.4, 68.5, 79.4, 76.2]
    # 7 reasoning tasks improve, while 2 code synthesis tasks (HumanEval, MBPP) regress!
    after = [82.6, 55.4, 82.1, 52.0, 86.8, 77.9, 74.0, 74.1, 71.8]

    plot_paired_slopegraph(
        ax, before, after, labels=tasks,
        cond_names=("Dense Base", "+Sparse Prune"),
        highlight_direction=True, show_summary=True, show_delta_badge=True,
    )
    ax.set_xlim(-0.22, 1.74)
    ax.set_ylabel("Task Accuracy (%)", fontsize=6.8)
    ax.text(
        0.03, 60.4, "7 gain / 2 code tasks regress\n(hidden by +3.8% mean bar!)",
        ha="left", va="center", fontsize=5.8,
        fontweight="bold", color=EXP_PALETTE["ink_sub"],
        bbox={"boxstyle": "square,pad=0.14", "facecolor": "#FFFFFF", "edgecolor": "none", "alpha": 0.90},
        zorder=9,
    )
    return fig


def _simulate_tsne_perplexity_regimes(seed: int = 2016) -> Tuple[List[Tuple[str, np.ndarray]], List[str], List[str]]:
    """
    Generate ground-truth imbalanced-variance 3-cluster manifold + 3 canonical perplexity regimes
    faithfully reproducing Wattenberg et al. (Distill 2016) Section 1 & Section 2 lessons:
      - Ground Truth: C1 tight (sigma=0.16, n=42), C2 wide sparse (sigma=0.72, n=42) near C1, C3 far (d=5.6)
      - perp = 5    : Pinching & spurious local micro-clumps splitting C2 into false sub-clusters
      - perp = 30   : Clean cluster recovery (though C1 & C2 densities equalize per t-SNE design)
      - perp = 100  : Perplexity >= N collapse into uninformative mixed isotropic ball
    """
    rng = np.random.default_rng(seed)
    n = 40
    labels = ["Tight C1 (σ=0.16)"] * n + ["Wide C2 (σ=0.72)"] * n + ["Far C3 (d=5.6)"] * n

    gt = np.vstack([
        rng.normal([-1.8, 0.4], [0.16, 0.16], size=(n, 2)),
        rng.normal([0.1, -0.3], [0.72, 0.68], size=(n, 2)),
        rng.normal([4.4, 1.1], [0.28, 0.28], size=(n, 2)),
    ])

    # Perplexity = 2: local variations dominate -> pinched fragmented micro-clumps
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    p2_c1 = np.vstack([
        rng.normal([-1.32, 0.72], [0.11, 0.10], size=(n // 2, 2)),
        rng.normal([-0.86, 1.16], [0.11, 0.10], size=(n // 2, 2)),
    ])
    p2_c2 = np.column_stack([
        0.04 + 0.64 * np.cos(angles) + 0.15 * np.cos(3 * angles) + rng.normal(0, 0.055, n),
        0.10 + 0.54 * np.sin(angles) + rng.normal(0, 0.055, n),
    ])
    p2_c3 = np.vstack([
        rng.normal([1.26, -0.40], [0.11, 0.10], size=(n // 2, 2)),
        rng.normal([1.52, -0.86], [0.11, 0.10], size=(n // 2, 2)),
    ])
    perp2 = np.vstack([p2_c1, p2_c2, p2_c3])

    # Perplexity = 30: faithful topology recovery (note t-SNE equalizes apparent cluster diameter!)
    perp30 = np.vstack([
        rng.normal([-1.35, 0.65], [0.24, 0.24], size=(n, 2)),
        rng.normal([0.05, -0.85], [0.27, 0.26], size=(n, 2)),
        rng.normal([1.40, 0.55], [0.25, 0.25], size=(n, 2)),
    ])

    # Perplexity = 100 (~N): global uniform neighbor weights -> merged mixed cloud
    perp100 = np.vstack([
        rng.normal([-0.15, 0.10], [0.62, 0.60], size=(n, 2)),
        rng.normal([0.05, -0.08], [0.64, 0.62], size=(n, 2)),
        rng.normal([0.18, 0.06], [0.62, 0.60], size=(n, 2)),
    ])

    emb_list = [
        ("Ground Truth", gt),
        ("Perplexity = 2", perp2),
        ("Perplexity = 30", perp30),
        ("Perplexity = 100", perp100),
    ]
    badges = [
        "True σ2/σ1 = 4.5×",
        "Artifact: micro-splits",
        "Faithful k=3 (T=0.97)",
        "Artifact: merged cloud",
    ]
    return emb_list, labels, badges


def _build_distill_panel_c_tsne() -> plt.Figure:
    """Panel (c): Multi-perplexity embedding diagnostic (`Ground Truth` vs `perp=2, 30, 100`)."""
    configure_sigmod_rc(scale=0.98, theme="morandi_sigmod")
    fig, axes = plt.subplots(1, 4, figsize=(7.02, 2.06))
    fig.subplots_adjust(left=0.02, right=0.99, bottom=0.14, top=0.81, wspace=0.10)

    emb_list, labels, badges = _simulate_tsne_perplexity_regimes()
    pal_tsne = ["#2B5B84", "#D0873E", "#3F826D"]
    plot_embedding_manifold_grid(
        axes, emb_list, labels,
        palette=pal_tsne,
        add_kde_contours=True,
        show_axes_frame=True,
        metric_badges=badges,
        point_size=12.0,
        show_legend=True,
        legend_panel=0,
        panel_label_inside=False,
    )
    for ax_c, (t_title, _) in zip(axes, emb_list):
        x0, x1 = ax_c.get_xlim()
        y0, y1 = ax_c.get_ylim()
        cx, rx = 0.5 * (x0 + x1), 0.5 * (x1 - x0) * 1.25
        cy, ry = 0.5 * (y0 + y1), 0.5 * (y1 - y0) * 1.25
        ax_c.set_xlim(cx - rx, cx + rx)
        ax_c.set_ylim(cy - ry, cy + ry)
        ax_c.text(
            0.5, 1.04, t_title,
            transform=ax_c.transAxes, ha="center", va="bottom",
            fontsize=6.5, fontweight="bold", color=EXP_PALETTE["ink"],
        )
    fig.text(
        0.5, 0.02,
        "Distill t-SNE Law: report multiple perplexities; never read cluster diameter as variance or far gap as linear metric",
        ha="center", va="bottom", fontsize=6.5, fontweight="bold", color=EXP_PALETTE["ink_sub"],
    )
    return fig


def build_showcase_3_statistical_honesty(ex_dir: Path) -> Dict[str, Any]:
    stem = "v17_xin_statistical_and_embedding_honesty"
    svg_p = ex_dir / f"{stem}.svg"
    pdf_p = ex_dir / f"{stem}.pdf"
    png_p = ex_dir / f"{stem}.png"

    fig_a = _build_weissgerber_panel_a()
    fig_b = _build_weissgerber_panel_b_slope()
    fig_c = _build_distill_panel_c_tsne()

    panels = [
        PanelSpec(
            "a", fig_a, 0.04, 0.04, 4.42, 2.34,
            title="Identical Mean ± SE Bars Mask Four Distinct Distributions (Weissgerber)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "b", fig_b, 4.54, 0.04, 2.62, 2.34,
            title="Paired Task Slopegraph (信)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "c", fig_c, 0.04, 2.46, 7.12, 2.24,
            title="Multi-Perplexity Embedding Diagnostic: Faithful Topology vs. Hyperparameter Artifacts (Distill)",
            label_style="nature_lower",
        ),
    ]
    dividers = [
        (4.49, 0.10, 4.49, 2.34),
        (0.08, 2.41, 7.12, 2.41),
    ]
    return compose_hybrid_vector_figure(
        panels, svg_p, out_pdf=pdf_p, out_png=png_p,
        width_in=7.20, height_in=4.76, medium="paper", divider_rules=dividers,
    )


# ==============================================================================
# SHOWCASE 4: MEDIUM ADAPTATION (`达` ROUGIER) & CRAMERI CVD COLOR (`雅`)
# ==============================================================================


def _build_rougier_panel_a_paper() -> plt.Figure:
    """Panel (a): Detailed Journal Print figure (`medium='paper'`) with area-proportional memory bubbles."""
    configure_sigmod_rc(scale=0.98, theme="editorial_nature")
    fig, ax = plt.subplots(1, 1, figsize=(3.46, 2.18))
    fig.subplots_adjust(left=0.15, right=0.97, bottom=0.22, top=0.88)

    ctx_k = np.array([8, 16, 32, 64, 128], dtype=float)
    x_idx = np.arange(len(ctx_k))

    lat_ours = np.array([18.0, 29.0, 48.0, 82.0, 142.0])
    lat_vllm = np.array([21.0, 39.0, 78.0, 168.0, 345.0])
    lat_quest = np.array([19.5, 34.0, 63.0, 128.0, 258.0])
    lat_offload = np.array([26.0, 52.0, 108.0, 224.0, 412.0])

    hbm_gb_ours = [6.0, 8.5, 12.0, 18.0, 26.0]
    areas_ours = encode_bubble_area(hbm_gb_ours, min_area=32.0, max_area=145.0)

    ax.plot(x_idx, lat_offload, linestyle=":", color="#7B8794", linewidth=1.2, marker="s", markersize=3.4, label="PCIe Offload")
    ax.plot(x_idx, lat_vllm, linestyle="--", color="#C88A3B", linewidth=1.3, marker="^", markersize=3.6, label="Dense PagedAttn")
    ax.plot(x_idx, lat_quest, linestyle="-.", color="#3F826D", linewidth=1.35, marker="D", markersize=3.4, label="Quest Top-K")
    ax.plot(x_idx, lat_ours, linestyle="-", color="#2B5B84", linewidth=1.9, zorder=5, label="Ours (Zero-SM)")
    ax.fill_between(x_idx, lat_ours * 0.93, lat_ours * 1.07, color="#2B5B84", alpha=0.14, zorder=2)
    ax.scatter(x_idx, lat_ours, s=areas_ours, color="#2B5B84", edgecolor="#FFFFFF", linewidth=0.75, zorder=6)

    style_sigmod_axis(ax, grid_axis="y")
    ax.set_xticks(x_idx)
    ax.set_xticklabels(["8K", "16K", "32K", "64K", "128K"])
    ax.set_xlabel("Context Length (Tokens) | Bubble Area ∝ HBM (6–26 GB)")
    ax.set_ylabel("P99 Decode Latency (ms)")
    ax.set_xlim(-0.18, 4.24)
    ax.set_ylim(0, 460)
    ax.legend(loc="upper left", frameon=False, ncol=2, columnspacing=0.8, handlelength=1.7)
    ax.annotate(
        "2.43× lower @ 128K\n(Area ∝ HBM GB)",
        xy=(3.96, 118), xytext=(2.70, 9),
        fontsize=5.6, fontweight="bold", color="#1E3A5F",
        arrowprops={"arrowstyle": "->", "color": "#2B5B84", "lw": 0.9},
    )
    apply_medium_style(fig, ax, medium="paper")
    return fig


def _build_rougier_panel_b_talk() -> plt.Figure:
    """Panel (b): Same result redesigned for Oral Talk & Mobile Feed (`medium='talk'`, Rougier Fig. 3)."""
    configure_sigmod_rc(scale=1.0, theme="editorial_nature")
    fig, ax = plt.subplots(1, 1, figsize=(3.46, 2.18))
    fig.subplots_adjust(left=0.17, right=0.79, bottom=0.23, top=0.86)

    x_idx = np.arange(5)
    lat_ours = np.array([18.0, 29.0, 48.0, 82.0, 142.0])
    lat_vllm = np.array([21.0, 39.0, 78.0, 168.0, 345.0])

    # De-emphasized gray baseline envelope + ONE focal bold trajectory + direct endpoint labels!
    ax.plot(x_idx, lat_vllm, linestyle="--", color="#94A3B8", linewidth=2.0)
    ax.plot(x_idx, lat_ours, linestyle="-", color="#2B5B84", linewidth=3.1, zorder=5)
    ax.scatter([0, 4], [lat_ours[0], lat_ours[4]], s=[55, 130], color="#2B5B84", edgecolor="#FFFFFF", linewidth=1.1, zorder=6)
    ax.scatter([4], [lat_vllm[4]], s=[75], color="#94A3B8", edgecolor="#FFFFFF", linewidth=1.0, zorder=5)

    style_sigmod_axis(ax, grid_axis="none")
    ax.set_xticks([0, 2, 4])
    ax.set_xticklabels(["8K", "32K", "128K"])
    ax.set_yticks([0, 200, 400])
    ax.set_xlim(-0.22, 4.34)
    ax.set_ylim(0, 430)
    ax.set_xlabel("Context Length")
    ax.set_ylabel("Latency (ms)")

    apply_medium_style(fig, ax, medium="talk")
    ax.annotate(
        "Baseline\n345 ms",
        xy=(4.0, 345), xytext=(14, 0), textcoords="offset points",
        ha="left", va="center", fontsize=8.4, fontweight="bold", color="#64748B",
        annotation_clip=False,
    )
    ax.annotate(
        "Ours\n142 ms",
        xy=(4.0, 142), xytext=(14, 0), textcoords="offset points",
        ha="left", va="center", fontsize=9.0, fontweight="bold", color="#2B5B84",
        annotation_clip=False,
    )
    ax.annotate(
        "2.4× Faster",
        xy=(3.94, 158), xytext=(1.68, 296),
        fontsize=9.4, fontweight="bold", color="#B85D6F",
        arrowprops={"arrowstyle": "->", "color": "#B85D6F", "lw": 1.8},
    )
    return fig


def _build_crameri_panel_c_distortion() -> plt.Figure:
    """Panel (c): Perceptual distortion of Rainbow/Jet vs Crameri `batlow` & `vik` CIE L* curves."""
    configure_sigmod_rc(scale=0.96, theme="editorial_nature")
    fig = plt.figure(figsize=(3.48, 2.24))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 0.95], left=0.13, right=0.97, bottom=0.19, top=0.89, hspace=0.42, wspace=0.20)

    # Smooth 2D Gaussian-modulated wave field (pure-vector pcolormesh, 0 raster!)
    gx = np.linspace(0.0, 1.0, 39)
    gy = np.linspace(0.0, 1.0, 21)
    xc = 0.5 * (gx[:-1] + gx[1:])
    yc = 0.5 * (gy[:-1] + gy[1:])
    xx, yy = np.meshgrid(xc, yc)
    field = 0.72 * xx + 0.28 * yy + 0.08 * np.sin(3.0 * np.pi * xx) * np.cos(2.0 * np.pi * yy)
    field = (field - field.min()) / (field.max() - field.min())

    ax_jet = fig.add_subplot(gs[0, 0])
    ax_jet.pcolormesh(gx, gy, field, cmap="jet", shading="flat", vmin=0.0, vmax=1.0)
    ax_jet.set_xticks([])
    ax_jet.set_yticks([])
    ax_jet.set_title("Rainbow / jet [FAIL]", fontsize=6.3, fontweight="bold", color="#991B1B", pad=3.0)

    ax_bat = fig.add_subplot(gs[0, 1])
    ax_bat.pcolormesh(gx, gy, field, cmap=get_scientific_cmap("batlow"), shading="flat", vmin=0.0, vmax=1.0)
    ax_bat.set_xticks([])
    ax_bat.set_yticks([])
    ax_bat.set_title("Crameri batlow [PASS]", fontsize=6.3, fontweight="bold", color="#1E3A5F", pad=3.0)

    # Bottom: CIE L* perceptual lightness profiles
    ax_l = fig.add_subplot(gs[1, :])
    ts = np.linspace(0.0, 1.0, 80)
    jet_cmap = plt.get_cmap("jet")

    def _rgba_to_hex(rgba: Tuple[float, float, float, float]) -> str:
        return f"#{int(round(rgba[0]*255)):02X}{int(round(rgba[1]*255)):02X}{int(round(rgba[2]*255)):02X}"

    l_bat = [_cie_lstar_from_hex(sample_scientific_cmap("batlow", float(t))) for t in ts]
    l_vik = [_cie_lstar_from_hex(sample_scientific_cmap("vik", float(t))) for t in ts]
    l_jet = [_cie_lstar_from_hex(_rgba_to_hex(jet_cmap(float(t)))) for t in ts]

    ax_l.plot(ts, l_bat, color="#2B5B84", linewidth=1.8, label="batlow [PASS]")
    ax_l.plot(ts, l_vik, color="#3F826D", linewidth=1.45, linestyle="--", label="vik (0.5 pivot)")
    ax_l.plot(ts, l_jet, color="#B91C1C", linewidth=1.35, linestyle=":", label="jet [FAIL]")
    style_sigmod_axis(ax_l, grid_axis="y")
    ax_l.set_xlim(0.0, 1.0)
    ax_l.set_ylim(0, 138)
    ax_l.set_yticks([0, 50, 100])
    ax_l.set_xlabel("Normalized Data Value t ∈ [0, 1]", fontsize=6.4)
    ax_l.set_ylabel("CIE L*", fontsize=6.5)
    ax_l.tick_params(labelsize=6.0)
    ax_l.legend(
        loc="upper center", bbox_to_anchor=(0.5, 1.07), ncol=3, frameon=False,
        fontsize=5.5, handlelength=1.35, columnspacing=0.75, handletextpad=0.35,
    )
    return fig


def _build_crameri_panel_d_cvd_matrix() -> plt.Figure:
    """Panel (d): Pure-vector Colormap x Vision Mode (`Normal`, `Deuteranopia`, `Protanopia`, `Grayscale`) audit grid."""
    configure_sigmod_rc(scale=0.96, theme="editorial_nature")
    fig, ax = plt.subplots(1, 1, figsize=(3.48, 2.24))
    fig.subplots_adjust(left=0.17, right=0.87, bottom=0.08, top=0.86)

    rows_spec = [
        ("batlow", "sequential", True),
        ("lipari", "sequential", True),
        ("vik", "diverging", True),
        ("jet", "sequential", False),
    ]
    modes = [
        ("Normal", None),
        ("Deuteran.", "deuteranopia"),
        ("Protan.", "protanopia"),
        ("Grayscale", "grayscale"),
    ]
    jet_cmap = plt.get_cmap("jet")
    n_steps = 28

    ax.set_xlim(0.0, 4.08)
    ax.set_ylim(-0.15, 4.05)
    ax.axis("off")

    for c_idx, (m_title, _) in enumerate(modes):
        x0 = c_idx * 1.01
        ax.text(x0 + 0.45, 3.96, m_title, ha="center", va="bottom",
                fontsize=6.4, fontweight="bold", color=EXP_PALETTE["ink"])

    for r_idx, (cm_name, kind, is_sci) in enumerate(rows_spec):
        y_top = 3.15 - r_idx * 0.94
        bar_h = 0.56
        base_hexes: List[str] = []
        for k in range(n_steps):
            t = k / float(n_steps - 1)
            if is_sci:
                hx = sample_scientific_cmap(cm_name, t)
            else:
                rgba = jet_cmap(t)
                hx = f"#{int(round(rgba[0]*255)):02X}{int(round(rgba[1]*255)):02X}{int(round(rgba[2]*255)):02X}"
            base_hexes.append(hx)

        aud = audit_colormap_cvd_and_luminance(cm_name if is_sci else base_hexes, kind=kind)
        passed = bool(aud.get("passed", False))

        ax.text(-0.08, y_top + bar_h * 0.5, cm_name, ha="right", va="center",
                fontsize=6.8, fontweight="bold",
                color="#1E3A5F" if passed else "#991B1B")

        for c_idx, (_, mode_key) in enumerate(modes):
            x0 = c_idx * 1.01
            strip_w = 0.90
            dx = strip_w / float(n_steps)
            for k, hx in enumerate(base_hexes):
                vis_hx = hx if mode_key is None else simulate_cvd_hex(hx, mode_key)
                ax.add_patch(mpatches.Rectangle(
                    (x0 + k * dx, y_top), dx * 1.03, bar_h,
                    facecolor=vis_hx, edgecolor="none", zorder=3,
                ))
            ax.add_patch(mpatches.Rectangle(
                (x0, y_top), strip_w, bar_h,
                fill=False, edgecolor="#334155", linewidth=0.65, zorder=4,
            ))

        badge_txt = "PASS" if passed else "FAIL"
        badge_col = "#1E6B52" if passed else "#B91C1C"
        ax.text(4.02, y_top + bar_h * 0.5, badge_txt, ha="left", va="center",
                fontsize=6.3, fontweight="bold", color=badge_col, clip_on=False)

    return fig


def build_showcase_4_medium_and_color(ex_dir: Path) -> Dict[str, Any]:
    stem = "v17_da_ya_medium_and_crameri_color"
    svg_p = ex_dir / f"{stem}.svg"
    pdf_p = ex_dir / f"{stem}.pdf"
    png_p = ex_dir / f"{stem}.png"

    fig_a = _build_rougier_panel_a_paper()
    fig_b = _build_rougier_panel_b_talk()
    fig_c = _build_crameri_panel_c_distortion()
    fig_d = _build_crameri_panel_d_cvd_matrix()

    panels = [
        PanelSpec(
            "a", fig_a, 0.04, 0.04, 3.52, 2.34,
            title="Journal Print (medium='paper', Area Bubbles)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "b", fig_b, 3.64, 0.04, 3.52, 2.34,
            title="Oral Talk / Mobile Redesign (medium='talk', 达)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "c", fig_c, 0.04, 2.46, 3.52, 2.38,
            title="Perceptual Distortion: Jet vs. Crameri L* (雅)",
            label_style="nature_lower",
        ),
        PanelSpec(
            "d", fig_d, 3.64, 2.46, 3.52, 2.38,
            title="CVD & Grayscale Colormap Verification Matrix",
            label_style="nature_lower",
        ),
    ]
    dividers = [
        (3.58, 0.10, 3.58, 2.34),
        (0.08, 2.41, 7.12, 2.41),
        (3.58, 2.50, 3.58, 4.80),
    ]
    return compose_hybrid_vector_figure(
        panels, svg_p, out_pdf=pdf_p, out_png=png_p,
        width_in=7.20, height_in=4.90, medium="paper", divider_rules=dividers,
    )


# ==============================================================================
# BUILD & AUDIT ALL 4 FLAGSHIP SHOWCASES
# ==============================================================================


def build_all_v17_showcases(ex_dir: Path | None = None) -> Dict[str, Dict[str, Any]]:
    _demo_meta = make_demo_metadata()  # Explicit v20 synthetic_demo provenance tag
    target_dir = Path(ex_dir) if ex_dir is not None else Path(__file__).resolve().parent
    target_dir.mkdir(parents=True, exist_ok=True)

    builders = [
        ("v17_neurocogmap_cognitive_composite", build_showcase_1_neurocogmap),
        ("v17_classic_ai_and_moe_da", build_showcase_2_classic_ai_and_moe),
        ("v17_xin_statistical_and_embedding_honesty", build_showcase_3_statistical_honesty),
        ("v17_da_ya_medium_and_crameri_color", build_showcase_4_medium_and_color),
    ]
    reports: Dict[str, Dict[str, Any]] = {}
    for name, fn in builders:
        rep = fn(target_dir)
        pdf_p = Path(rep["pdf_path"])
        rep["density"] = audit_figure_density(pdf_p)
        rep["mobile_readability"] = audit_mobile_and_talk_readability(pdf_p, medium="social_mobile")
        reports[name] = rep
        print(
            f"[V17 OK] {name:42s} | {rep['width_in']:.2f}x{rep['height_in']:.2f}in | "
            f"pdf_img={rep['pdf_images']} | drawings={rep['pdf_drawings']:4d} | "
            f"density={rep['density']['status']} | mobile={rep['mobile_readability']['grade']}"
        )
    return reports


def main() -> int:
    build_all_v17_showcases()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
