#!/usr/bin/env python3
"""
build_v18_classic_ai_plates.py — Full-Fidelity Classic AI Architecture Masterpiece Plates:
  - Plate 4A (`v18_classic_ai_unet_resnet_transformer.{drawio,pdf,png}`):
      100% Native Editable Draw.io + 0-Raster PDF combining:
        (a) ResNet Minimal Residual & Bottleneck Blocks (He et al. Fig. 2 & Fig. 5)
        (b) Transformer Macro N× Encoder-Decoder + Micro Scaled Dot-Product Attention (Vaswani Figs. 1–2)
        (c) Full-Scale 5-Level Ronneberger U-Net (Fig. 1: paired double-conv slabs, dashed crop boxes,
            white|blue flush concatenation, vertical rotated resolution labels, 5-arrow legend!)
  - Plate 4B (`v18_classic_ai_clip_and_gradcam.{drawio,svg,pdf,png}`):
      Hybrid Pure-Vector Plate uniting:
        (a) Full-Fidelity Native Editable CLIP (1)-(3) Contrastive -> Prompt -> Zero-Shot (Radford Fig. 1:
            trapezoid encoders, stacked decks, bus-forking T_1..T_N & I_1..I_N rails, N×N diagonal grid)
        (b) Controlled Grad-CAM Category ('Cat' vs 'Dog') x Method Attribution Grid (Selvaraju Fig. 1,
            0-raster pcolormesh Crameri batlow + explicit semantic colorbar!)
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Dict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
EXAMPLES_DIR = SKILL_DIR / "examples"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))
if str(EXAMPLES_DIR) not in sys.path:
    sys.path.insert(0, str(EXAMPLES_DIR))

from palette_themes import set_paper_theme
from drawio_toolkit import (
    DrawioBuilder,
    audit_academic_quality,
    export_drawio,
    get_academic_print_style,
    validate_drawio,
)
from exp_plot_toolkit import configure_sigmod_rc
from composite_figure_toolkit import (
    PanelSpec,
    compose_hybrid_vector_figure,
    drawio_to_vector_svg,
    mpl_figure_to_vector_svg,
    verify_zero_raster_pdf,
)
import scientific_idioms as si
from demo_scientific_idioms import demo_gradcam_attribution_grid


# ==============================================================================
# PLATE 4A: FULL-FIDELITY RESNET + TRANSFORMER (MACRO+MICRO) + 5-LEVEL U-NET
# ==============================================================================

def build_plate4a_unet_resnet_transformer() -> Dict[str, object]:
    set_paper_theme("editorial_nature")
    AP = get_academic_print_style("steel_coral")

    # Tighter, balanced canvas (900 x 722) -> crisp Goldilocks outer margins & zero empty floor!
    W, H = 900, 722
    b = DrawioBuilder("v18_classic_ai_a", "ResNet Transformer U-Net", W, H)

    # Top row divider & horizontal row rule
    b.add_divider_line(342, 10, 342, 354, color="#CBD5E1", dashed=False, stroke_width=0.90)
    b.add_divider_line(10, 366, W - 10, 366, color="#CBD5E1", dashed=False, stroke_width=0.95)

    # ---------- (a) ResNet Minimal Residual & Bottleneck Blocks (x: 10..330, y: 8..354) ----------
    b.add_clean_section_header(14, 8, 316, "(a)  ResNet Residual & Bottleneck (U11)", title_size=11.5, rule="none")

    # Left: Standard 2-Layer Residual Block
    rx1 = 36
    r_in = b.add_rect(rx1, 40, 94, 26, "Input <b>x</b>", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=9.6, arc_size=0)
    r_c1 = b.add_rect(rx1 - 8, 88, 110, 32, "3×3 Conv, 64 + BN", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=9.2, arc_size=0)
    r_c2 = b.add_rect(rx1 - 8, 152, 110, 32, "3×3 Conv, 64 + BN", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=9.2, arc_size=0)
    r_op = b.add_math_op_node(rx1 + 36, 210, symbol="⊕", size=22, stroke="#1F2937", fill="#FFFFFF", font_size=11.0)
    r_out = b.add_rect(rx1 - 6, 256, 106, 28, "<b>F(x) + x</b>  (ReLU)", fill=AP["pri_mid"], stroke="#1F2937", stroke_width=0.95, font_size=9.2, arc_size=0)
    b.add_edge(r_in, r_c1, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#1F2937", stroke_width=0.95, end_size=4.2)
    b.add_edge(r_c1, r_c2, edge_label="ReLU", exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#1F2937", stroke_width=0.95, end_size=4.2, label_font_size=8.6, label_offset=(21.0, 0.0))
    b.add_edge(r_c2, r_op, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#1F2937", stroke_width=0.95, end_size=4.2)
    b.add_edge(r_op, r_out, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#1F2937", stroke_width=0.95, end_size=4.2)
    b.add_skip_arc(r_in, r_op, side="right", offset=13, label="x (id.)", stroke=AP["pri_dk"], stroke_width=1.10, curved=True, label_font_size=8.2, label_bg="#FFFFFF")
    b.add_text(6, 130, 22, 18, "<b>F(x)</b>", font_size=9.0, font_color="#1F2937", align="center")
    b.add_text(rx1 - 8, 288, 110, 18, "Basic Residual Block", font_size=8.6, font_color="#4B5563", align="center")

    # Right: Bottleneck 3-Layer Block (compact x=188 so W_s x clears the (a)|(b) divider cleanly!)
    rx2 = 188
    b_in = b.add_rect(rx2, 40, 94, 26, "256-d Input <b>x</b>", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=9.4, arc_size=0)
    b_c1 = b.add_rect(rx2 - 6, 82, 106, 26, "1×1, 64 (Reduce)", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=8.8, arc_size=0)
    b_c2 = b.add_rect(rx2 - 6, 122, 106, 26, "3×3, 64 (Spatial)", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=8.8, arc_size=0)
    b_c3 = b.add_rect(rx2 - 6, 162, 106, 26, "1×1, 256 (Expand)", fill="#FFFFFF", stroke="#1F2937", stroke_width=0.95, font_size=8.8, arc_size=0)
    b_op = b.add_math_op_node(rx2 + 36, 210, symbol="⊕", size=22, stroke="#1F2937", fill="#FFFFFF", font_size=11.0)
    b_out = b.add_rect(rx2 - 6, 256, 106, 28, "<b>H(x)</b> 256-d Out", fill=AP["acc_mid"], stroke="#1F2937", stroke_width=0.95, font_size=9.2, arc_size=0)
    for u, v in ((b_in, b_c1), (b_c1, b_c2), (b_c2, b_c3), (b_c3, b_op), (b_op, b_out)):
        b.add_edge(u, v, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#1F2937", stroke_width=0.95, end_size=4.2)
    b.add_skip_arc(b_in, b_op, side="right", offset=15, label="W_s x", dashed=True, stroke=AP["acc_dk"], stroke_width=1.10, curved=True, label_font_size=8.3, label_bg="#FFFFFF")
    b.add_text(rx2 - 6, 288, 106, 18, "Bottleneck Block", font_size=8.6, font_color="#4B5563", align="center")

    # Grounding motivation callout strip beneath ResNet (concise -> zero crowding!)
    b.add_rect(
        18, 312, 308, 38,
        "<b>Residual Law:</b> Identity shortcut avoids degradation;<br/>1×1→3×3→1×1 bottleneck saves compute.",
        fill="#F8FAFC", stroke="#CBD5E1", stroke_width=0.75, font_size=8.4, font_color="#374151", arc_size=3, role="decor",
    )

    # ---------- (b) Transformer Macro N× Encoder-Decoder + Micro Scaled Dot-Product Attention ----------
    b.add_clean_section_header(350, 8, 538, "(b)  Transformer Macro N× Architecture & Micro Attention Zoom (U11)", title_size=11.5, rule="none")

    enc = b.add_transformer_block(396, 104, 140, 168, role="encoder", nx_label="N×", font_size=8.8)
    dec = b.add_transformer_block(566, 66, 140, 206, role="decoder", nx_label="N×", font_size=8.8)

    enc_cx = b._resolve_bbox(enc["in_id"])[0] + 0.5 * b._resolve_bbox(enc["in_id"])[2]
    dec_cx = b._resolve_bbox(dec["in_id"])[0] + 0.5 * b._resolve_bbox(dec["in_id"])[2]
    enc_add = b.add_math_op_node(enc_cx - 9, 288, symbol="+", size=18, stroke="#1F2937", fill="#FFFFFF", font_size=10.0)
    enc_pe = b.add_sine_pe_node(enc_cx - 46, 287, size=20, label="Positional\nEncoding", label_side="left", font_size=8.2)
    enc_emb = b.add_rect(enc_cx - 47, 322, 94, 28, "Input<br/>Embedding", fill="#F8E1E5", stroke="#7F4F59", stroke_width=0.85, font_size=8.6, arc_size=3)
    b.add_edge(enc_pe, enc_add, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), stroke="#1F2937", stroke_width=0.85, end_arrow="none")
    b.add_edge(enc_emb, enc_add, exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.90, end_size=4.0)
    b.add_edge(enc_add, enc["in_id"], exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.90, end_size=4.0)

    dec_add = b.add_math_op_node(dec_cx - 9, 288, symbol="+", size=18, stroke="#1F2937", fill="#FFFFFF", font_size=10.0)
    dec_pe = b.add_sine_pe_node(dec_cx + 26, 287, size=20, label="Positional\nEncoding", label_side="right", font_size=8.2)
    dec_emb = b.add_rect(dec_cx - 47, 322, 94, 28, "Output<br/>Embedding", fill="#F8E1E5", stroke="#7F4F59", stroke_width=0.85, font_size=8.6, arc_size=3)
    b.add_edge(dec_pe, dec_add, exit_xy=(0.0, 0.5), entry_xy=(1.0, 0.5), stroke="#1F2937", stroke_width=0.85, end_arrow="none")
    b.add_edge(dec_emb, dec_add, exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.90, end_size=4.0)
    b.add_edge(dec_add, dec["in_id"], exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.90, end_size=4.0)

    dec_out_cx = b._resolve_bbox(dec["out_id"])[0] + 0.5 * b._resolve_bbox(dec["out_id"])[2]
    dec_lin = b.add_rect(dec_out_cx - 44, 38, 88, 18, "Linear + Softmax", fill="#D9EFE2", stroke="#3B6B54", stroke_width=0.85, font_size=8.2, arc_size=3)
    b.add_edge(dec["out_id"], dec_lin, exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.90, end_size=4.0)

    enc_out_cx = b._resolve_bbox(enc["out_id"])[0] + 0.5 * b._resolve_bbox(enc["out_id"])[2]
    dec_k_x = b._cell_anchor_world(dec["cross_k_id"], 0.25, 1.0)[0]
    b.add_edge(
        enc["out_id"], dec["cross_k_id"],
        exit_xy=(0.5, 0.0), entry_xy=(0.25, 1.0),
        waypoints=[(enc_out_cx, 88), (550, 88), (550, 202), (dec_k_x, 202)],
        orthogonal=True,
        stroke="#1F2937", stroke_width=0.95, end_size=4.2,
    )

    # Micro Zoom Panel on right (x: 742..888): Scaled Dot-Product Attention (Vaswani Fig. 2!)
    b.add_boundary_frame(742, 46, 146, 304, "Scaled Dot-Product", border_style="dashed", stroke="#64748B", fill="#FAFBFD", title_size=9.0, title_pos="top_border_pill")
    a_mm2 = b.add_rect(773, 82, 84, 24, "MatMul", fill="#E7DFEE", stroke="#6A547D", stroke_width=0.85, font_size=8.8, arc_size=3)
    a_sm = b.add_rect(773, 126, 84, 24, "SoftMax", fill="#D9EFE2", stroke="#3B6B54", stroke_width=0.85, font_size=8.8, arc_size=3)
    a_mk = b.add_rect(773, 170, 84, 24, "Mask (opt.)", fill="#F4DFDF", stroke="#8A4B52", stroke_width=0.85, font_size=8.6, arc_size=3)
    a_sc = b.add_rect(773, 214, 84, 24, "Scale (1/√d_k)", fill="#FFF2CC", stroke="#8C7332", stroke_width=0.85, font_size=8.4, arc_size=3)
    a_mm1 = b.add_rect(773, 258, 84, 24, "MatMul", fill="#E7DFEE", stroke="#6A547D", stroke_width=0.85, font_size=8.8, arc_size=3)
    for u, v in ((a_mm1, a_sc), (a_sc, a_mk), (a_mk, a_sm), (a_sm, a_mm2)):
        b.add_edge(u, v, exit_xy=(0.5, 0.0), entry_xy=(0.5, 1.0), stroke="#1F2937", stroke_width=0.85, end_size=4.0)
    q_nd = b.add_rect(752, 312, 28, 22, "<b>Q</b>", fill="#FFFFFF", stroke="#4B5563", stroke_width=0.80, font_size=9.0, arc_size=2)
    k_nd = b.add_rect(801, 312, 28, 22, "<b>K</b>", fill="#FFFFFF", stroke="#4B5563", stroke_width=0.80, font_size=9.0, arc_size=2)
    v_nd = b.add_rect(850, 312, 28, 22, "<b>V</b>", fill="#FFFFFF", stroke="#4B5563", stroke_width=0.80, font_size=9.0, arc_size=2)
    b.add_orthogonal_edge(q_nd, a_mm1, exit_xy=(0.5, 0.0), entry_xy=(0.28, 1.0), channel_pos=296, stroke="#1F2937", stroke_width=0.85, end_size=4.0)
    b.add_orthogonal_edge(k_nd, a_mm1, exit_xy=(0.5, 0.0), entry_xy=(0.72, 1.0), channel_pos=296, stroke="#1F2937", stroke_width=0.85, end_size=4.0)
    b.add_edge(v_nd, a_mm2, exit_xy=(0.5, 0.0), entry_xy=(1.0, 0.5), waypoints=[(864, 94)], stroke="#1F2937", stroke_width=0.85, end_size=4.0)

    # ---------- (c) FULL 5-LEVEL RONNEBERGER U-NET (Authentic Ronneberger Proportions + Right Legend Column!) ----------
    b.add_clean_section_header(14, 376, 872, "(c)  Full 5-Level U-Net Spatialized Architecture: Paired Conv Slabs, Copy-and-Crop & Concatenation (U12)", title_size=11.5, rule="none")

    # Authentic tighter Ronneberger U-canyon (x: 44..672) + crisp right-hand legend/encoding column (x: 716..888)
    # -> eliminates stretched 655px empty center desert while keeping serene breathing room!
    e1 = b.add_unet_paired_stage(44,  420, bar_w=12, bar_h=112, channels=["1", "64", "64"], res_labels=["572²", "570²", "568²"], mode="encoder", gap=11, has_crop_box=True, font_size=8.5)
    e2 = b.add_unet_paired_stage(122, 496, bar_w=15, bar_h=82,  channels=["128", "128"], res_labels=["284²", "280²"], mode="encoder", gap=11, has_crop_box=True, font_size=8.5)
    e3 = b.add_unet_paired_stage(190, 562, bar_w=18, bar_h=56,  channels=["256", "256"], res_labels=["140²", "136²"], mode="encoder", gap=11, has_crop_box=True, font_size=8.5)
    e4 = b.add_unet_paired_stage(258, 616, bar_w=22, bar_h=38,  channels=["512", "512"], res_labels=["68²", "64²"], mode="encoder", gap=11, has_crop_box=True, font_size=8.5)

    bn = b.add_unet_paired_stage(328, 672, bar_w=30, bar_h=24,  channels=["1024", "1024"], res_labels=["32²", "28²"], mode="bottleneck", gap=13, font_size=8.5)

    d4 = b.add_unet_paired_stage(424, 616, bar_w=20, bar_h=38,  channels=["512", "512"], res_labels=["56²", "52²"], mode="decoder", gap=11, font_size=8.5)
    d3 = b.add_unet_paired_stage(510, 562, bar_w=16, bar_h=56,  channels=["256", "256"], res_labels=["104²", "100²"], mode="decoder", gap=11, font_size=8.5)
    d2 = b.add_unet_paired_stage(584, 496, bar_w=14, bar_h=82,  channels=["128", "128"], res_labels=["200²", "196²"], mode="decoder", gap=11, font_size=8.5)
    d1 = b.add_unet_paired_stage(648, 420, bar_w=11, bar_h=112, channels=["64", "64", "2"], res_labels=["392²", "390²", "388²"], mode="decoder", gap=11, final_conv_1x1=True, font_size=8.5)

    b.add_text(4,   460, 36, 34, "Input<br/>tile", font_size=8.6, font_color="#374151", align="center")
    b.add_text(720, 454, 42, 38, "Output<br/>seg.<br/>map", font_size=8.6, font_color="#374151", align="center")

    # Subtle architectural phase signposts inside the upper U-arch (zero clutter, high pedagogical clarity!)
    b.add_text(168, 422, 150, 26, "<b>Contracting Path</b><br/>Context capture (↓ H×W, ↑ C)", font_size=8.2, font_color="#475569", align="center")
    b.add_text(448, 422, 152, 26, "<b>Expanding Path</b><br/>Precise localization (↑ H×W, ↓ C)", font_size=8.2, font_color="#475569", align="center")

    c_pool = "#8F252B"
    for src_st, dst_st in ((e1, e2), (e2, e3), (e3, e4), (e4, bn)):
        sx, sy, sw, sh = b._resolve_bbox(src_st["last_id"])
        dx, dy, dw, dh = b._resolve_bbox(dst_st["first_id"])
        b.add_edge(
            src_st["last_id"], dst_st["first_id"],
            exit_xy=(0.5, 1.0), entry_xy=(0.0, 0.28),
            waypoints=[(sx + 0.5 * sw, dy + 0.28 * dh)],
            stroke=c_pool, stroke_width=1.35, end_size=4.5,
        )

    c_up = "#1E6F3D"
    for src_st, dst_st in ((bn, d4), (d4, d3), (d3, d2), (d2, d1)):
        sx, sy, sw, sh = b._resolve_bbox(src_st["last_id"])
        dx, dy, dw, dh = b._resolve_bbox(dst_st["upconv_id"])
        b.add_edge(
            src_st["last_id"], dst_st["upconv_id"],
            exit_xy=(1.0, 0.5), entry_xy=(0.5, 1.0),
            waypoints=[(dx + 0.5 * dw, sy + 0.5 * sh)],
            stroke=c_up, stroke_width=1.35, end_size=4.5,
        )

    c_skip = "#7C8794"
    skip_labels = ["copy and crop (568² → 392²)", "copy and crop (280² → 200²)", "", ""]
    for idx_s, (src_st, dst_st) in enumerate(((e1, d1), (e2, d2), (e3, d3), (e4, d4))):
        b.add_edge(
            src_st["last_id"], dst_st["concat_id"],
            edge_label=skip_labels[idx_s],
            exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5),
            stroke=c_skip, stroke_width=1.20, end_size=4.5, label_font_size=8.4,
        )

    # Bottom-left bullet-free architectural symmetry note balancing the lower U-step
    b.add_rect(
        14, 642, 214, 68,
        "<b>Spatialized Encoding (U12)</b><br/>Slab height ∝ log(H×W); width ∝ log(C).<br/>White|Blue concat retains boundary detail.",
        fill="#F8FAFC", stroke="#CBD5E1", stroke_width=0.80, font_size=8.2, font_color="#374151", align="left", spacing=6, arc_size=3, role="decor",
    )

    # Right-hand vertical Operation Legend column (cleanly balances the full width alongside U-Net!)
    b.add_divider_line(766, 416, 766, 710, color="#E2E8F0", dashed=True, stroke_width=0.85)
    b.add_text(776, 418, 116, 18, "<b>U-Net Operations</b>", font_size=9.0, font_color="#1F2937", align="left")
    b.add_legend(
        776, 442,
        [
            ("heavy", "#1B3A7A", "conv 3×3, ReLU"),
            ("heavy", c_skip,    "copy and crop"),
            ("heavy", c_pool,    "max pool 2×2"),
            ("heavy", c_up,      "up-conv 2×2"),
            ("heavy", "#246B65", "conv 1×1"),
        ],
        orientation="vertical", gap=5.0, item_h=17.0, font_size=8.5, frame=False,
    )
    b.add_rect(
        776, 570, 116, 72,
        "<b>Skip-Crop Rule</b><br/>Dashed white crop aligns<br/>valid-conv border sizes<br/>before channel concat.",
        fill="#FAFBFD", stroke="#CBD5E1", stroke_width=0.75, font_size=8.0, font_color="#475569", align="left", spacing=5, arc_size=3, role="decor",
    )
    b.add_rect(
        776, 652, 116, 56,
        "<b>5-Level Depth</b><br/>Channels: 64 → 1024<br/>Spatial: 572² → 28²",
        fill="#FAFBFD", stroke="#CBD5E1", stroke_width=0.75, font_size=8.0, font_color="#475569", align="left", spacing=5, arc_size=3, role="decor",
    )

    stem = "v18_classic_ai_unet_resnet_transformer"
    d_p = EXAMPLES_DIR / f"{stem}.drawio"
    pdf_p = EXAMPLES_DIR / f"{stem}.pdf"
    png_p = EXAMPLES_DIR / f"{stem}.png"
    d_p.write_text(b.to_xml_string(), encoding="utf-8")
    issues = validate_drawio(str(d_p))
    qa = audit_academic_quality(str(d_p), figure_genre="ai_mechanism")
    exp = export_drawio(d_p, png_path=png_p, pdf_path=pdf_p, figure_genre="ai_mechanism")
    vpdf = verify_zero_raster_pdf(pdf_p)
    print(f"[OK] {stem}: issues={len(issues)} cartoon={qa['cartoon_score']} crowded={qa['crowded_cell_count']} craft={qa['visual_craft_metrics']['craft_tier']} pdf={vpdf}")
    if issues:
        print("  validate issues:", issues[:5])
    return {"issues": issues, "qa": qa, "pdf": vpdf}


# ==============================================================================
# PLATE 4B: FULL-FIDELITY CLIP (1)-(3) + GRAD-CAM CONTROLLED ATTRIBUTION GRID
# ==============================================================================

def build_plate4b_clip_and_gradcam() -> Dict[str, object]:
    set_paper_theme("editorial_nature")
    configure_sigmod_rc(scale=0.92)

    # 1. Full-width 100% Native Editable CLIP (1)-(3) Diagram (.drawio -> pure-vector SVG)
    CW, CH = 880, 326
    b = DrawioBuilder("v18_clip_a", "CLIP 3-Stage Contrastive to Zero-Shot", CW, CH)

    # (1) Contrastive pre-training (x: 16..452)
    b.add_clean_section_header(18, 10, 428, "(1) Contrastive pre-training", title_size=11.0, rule="none")

    txt_deck = b.add_stacked_card_deck(
        22, 40, 94, 48, front_label='"Pepper the<br/>aussie pup"', n_cards=3, dx=4, dy=4,
        fill="#FFFFFF", back_fill="#F5F3F7", stroke="#4B5563", font_size=8.4, font_family="Courier New",
    )
    txt_enc = b.add_trapezoid_encoder(
        134, 32, 66, 64, label="Text<br/>Encoder", direction="right", taper=0.22,
        fill="#E4D9EC", stroke="#374151", stroke_width=0.90, font_size=9.2,
    )
    b.add_orthogonal_edge(txt_deck, txt_enc, stroke="#4B5563", stroke_width=0.95, end_size=4.2)

    img_deck = b.add_stacked_card_deck(
        22, 186, 94, 52, front_label="Batch Images<br/>(Cat / Pup)", n_cards=3, dx=4, dy=4,
        fill="#F4F8F2", back_fill="#E7F0E4", stroke="#4B5563", font_size=8.4, font_family="Helvetica",
    )
    img_enc = b.add_trapezoid_encoder(
        134, 180, 66, 64, label="Image<br/>Encoder", direction="right", taper=0.22,
        fill="#D9EBD7", stroke="#374151", stroke_width=0.90, font_size=9.2,
    )
    b.add_orthogonal_edge(img_deck, img_enc, stroke="#4B5563", stroke_width=0.95, end_size=4.2)

    # Horizontal T_1..T_N vector rail + Vertical I_1..I_N vector rail flanking the 5x5 contrastive grid!
    cs = 32
    gx, gy = 278, 136
    t_rail = b.add_vector_rail(gx, gy - 32, ["T₁", "T₂", "T₃", "...", "Tₙ"], orientation="horizontal", cell_w=cs, cell_h=26, fill="#E4D9EC", stroke="#6B5B7B", font_size=9.0)
    i_rail = b.add_vector_rail(gx - 34, gy, ["I₁", "I₂", "I₃", "⋮", "Iₙ"], orientation="vertical", cell_w=28, cell_h=cs, fill="#D9EBD7", stroke="#537A5A", font_size=9.0)

    # Orthogonal bus-fork edges from encoders -> vector slots!
    b.add_fork_fan_edges(txt_enc, t_rail["cell_ids"], orientation="horizontal_bus", bus_offset=18, stroke="#4B5563", stroke_width=0.85, end_size=3.8)
    b.add_fork_fan_edges(img_enc, i_rail["cell_ids"], orientation="vertical_bus", bus_offset=18, stroke="#4B5563", stroke_width=0.85, end_size=3.8)

    # 5x5 Inner-Product Contrastive Matrix Grid (I_1·T_1 .. I_N·T_N with ... / ⋮ / ⋱!)
    # Draw cells directly using native clean grid matching exact rail pitch cs=32!
    r_toks = ["I₁", "I₂", "I₃", "...", "Iₙ"]
    c_toks = ["T₁", "T₂", "T₃", "...", "Tₙ"]
    for ri, rt in enumerate(r_toks):
        for ci, ct in enumerate(c_toks):
            cx = gx + ci * cs
            cy = gy + ri * cs
            is_diag = (ri == ci)
            if rt == "..." and ct == "...":
                txt = "⋱"
            elif rt == "...":
                txt = "⋮"
            elif ct == "...":
                txt = "⋯"
            else:
                txt = f"<b>{rt}·{ct}</b>" if is_diag else f"{rt}·{ct}"
            b.add_rect(
                cx, cy, cs, cs, txt,
                fill="#D4E5F7" if is_diag else "#FFFFFF",
                stroke="#2B5B84" if is_diag else "#94A3B8",
                stroke_width=0.95 if is_diag else 0.65,
                font_size=8.4, font_color="#111111" if is_diag else "#4B5563",
                arc_size=0, role="decor",
            )

    b.add_text(218, 304, 240, 16, "Maximize N diagonal pairs; suppress N²−N off-diagonals", font_size=8.2, font_color="#4B5563", align="center")

    # Vertical dashed divider between Pre-training (1) and Zero-Shot Transfer (2)+(3)
    b.add_divider_line(466, 12, 466, 316, color="#CBD5E1", dashed=True, stroke_width=0.90)

    # (2) Create dataset classifier from label text (top-right: x: 480..866, y: 10..158)
    b.add_clean_section_header(480, 10, 384, "(2) Create dataset classifier from label text", title_size=11.0, rule="none")
    cls_ids = []
    for k, cl in enumerate(("plane", "car", "dog", "bird")):
        cid = b.add_rect(486, 40 + k * 24, 52, 20, cl, fill="#FAF7FC", stroke="#4B5563", stroke_width=0.75, font_size=8.4, font_color="#1F2937", arc_size=2, role="decor")
        cls_ids.append(cid)
    prompt_box = b.add_rect(562, 66, 98, 38, '"A photo of<br/>a {object}."', fill="#FFFFFF", stroke="#1F2937", stroke_width=0.90, font_size=8.6, arc_size=0)
    b.add_fork_fan_edges(prompt_box, cls_ids, orientation="vertical_bus", bus_offset=12, reverse=True, stroke="#4B5563", stroke_width=0.85, end_size=4.0)
    txt_enc2 = b.add_trapezoid_encoder(
        682, 53, 66, 64, label="Text<br/>Encoder", direction="right", taper=0.22,
        fill="#E4D9EC", stroke="#374151", stroke_width=0.90, font_size=9.2,
    )
    b.add_edge(prompt_box, txt_enc2, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), stroke="#4B5563", stroke_width=0.95, end_size=4.2)

    # (3) Use for zero-shot prediction (bottom-right: x: 480..866, y: 158..318)
    b.add_clean_section_header(480, 152, 384, "(3) Use for zero-shot prediction", title_size=11.0, rule="none")
    test_img = b.add_rect(486, 204, 56, 46, "Test<br/>Image<br/>(Dog)", fill="#F4F8F2", stroke="#374151", stroke_width=0.85, font_size=8.4, arc_size=2)
    img_enc2 = b.add_trapezoid_encoder(
        562, 195, 62, 64, label="Image<br/>Encoder", direction="right", taper=0.22,
        fill="#D9EBD7", stroke="#374151", stroke_width=0.90, font_size=9.0,
    )
    b.add_edge(test_img, img_enc2, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), stroke="#4B5563", stroke_width=0.95, end_size=4.2)
    i1_box = b.add_rect(642, 213, 28, 28, "<b>I₁</b>", fill="#D9EBD7", stroke="#374151", stroke_width=0.85, font_size=9.2, arc_size=0, role="decor")
    b.add_edge(img_enc2, i1_box, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), stroke="#4B5563", stroke_width=0.95, end_size=4.2)

    # Zero-shot classifier weight rail T_1..T_N directly above cosine dot-product row I_1·T_1..I_1·T_N!
    z_rail_t = b.add_vector_rail(694, 178, ["T₁", "T₂", "T₃", "...", "Tₙ"], orientation="horizontal", cell_w=32, cell_h=24, fill="#E4D9EC", stroke="#6B5B7B", font_size=8.8)
    z_rail_dot = b.add_vector_rail(694, 213, ["I₁·T₁", "I₁·T₂", "I₁·T₃", "...", "I₁·Tₙ"], orientation="horizontal", cell_w=32, cell_h=28, fill="#FFFFFF", stroke="#64748B", highlight_indices=[2], highlight_fill="#D4E5F7", highlight_stroke="#2B5B84", font_size=8.2)
    b.add_fork_fan_edges(txt_enc2, z_rail_t["cell_ids"], orientation="horizontal_bus", bus_offset=36, stroke="#4B5563", stroke_width=0.85, end_size=3.8)
    b.add_edge(i1_box, z_rail_dot["cell_ids"][0], exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), stroke="#4B5563", stroke_width=0.90, end_size=4.0)

    out_pred = b.add_rect(726, 268, 96, 32, '<b>"A photo of<br/>a dog."</b>', fill="#FAF4F0", stroke="#8C4A3B", stroke_width=0.95, font_size=8.8, arc_size=0)
    b.add_edge(z_rail_dot["cell_ids"][2], out_pred, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0), stroke="#2B5B84", stroke_width=1.10, end_size=4.4)

    stem = "v18_classic_ai_clip_and_gradcam"
    d_p = EXAMPLES_DIR / f"{stem}.drawio"
    d_p.write_text(b.to_xml_string(), encoding="utf-8")
    issues = validate_drawio(str(d_p))
    qa = audit_academic_quality(str(d_p), figure_genre="ai_mechanism")
    clip_svg = drawio_to_vector_svg(d_p)

    # 2. Bottom Panel: Full-Width 4-Column Grad-CAM Controlled `Cat x Dog x Method` Grid (zero blank left strip!)
    fig_gc = plt.figure(figsize=(7.2, 2.55), dpi=220, facecolor="#FFFFFF")
    axes_gc = np.empty((2, 4), dtype=object)
    for r in range(2):
        for c in range(4):
            axes_gc[r, c] = fig_gc.add_axes([0.055 + c * 0.212, 0.50 - r * 0.415, 0.192, 0.375])
    si.plot_gradcam_attribution_grid(
        axes_gc,
        demo_gradcam_attribution_grid(include_input_col=True),
        cmap="batlow",
        font_size=5.8,
    )
    ax_gcb = fig_gc.add_axes([0.905, 0.11, 0.018, 0.74])
    si.draw_standalone_vector_colorbar(
        ax_gcb, "batlow", 0.0, 1.0, label="Attribution Intensity",
        orientation="vertical", ticks=[0.0, 0.5, 1.0], fontsize=5.6,
    )
    fig_gc.text(
        0.47, 0.012,
        "Color-Semantics Rule (Grad-CAM + Crameri): Fixed input ('Cat & Dog'), shared monotonic batlow scale [0, 1]; compare class selectivity across methods.",
        ha="center", va="bottom", fontsize=5.4, fontweight="bold", color="#475569",
    )
    gradcam_svg = mpl_figure_to_vector_svg(fig_gc)

    # 3. Compose into ONE Tightly Balanced 0-Raster Pure-Vector Publication Plate!
    svg_p = EXAMPLES_DIR / f"{stem}.svg"
    pdf_p = EXAMPLES_DIR / f"{stem}.pdf"
    png_p = EXAMPLES_DIR / f"{stem}.png"
    res = compose_hybrid_vector_figure(
        panels=[
            PanelSpec(
                panel_id="a", svg_path_or_str=clip_svg,
                x_in=0.04, y_in=0.04, w_in=7.22, h_in=2.84,
                title="CLIP: Contrastive Pre-training → Prompt Classifier → Zero-Shot Transfer (U13)",
                label_style="nature_lower", header_h_in=0.20,
            ),
            PanelSpec(
                panel_id="b", svg_path_or_str=gradcam_svg,
                x_in=0.04, y_in=3.00, w_in=7.22, h_in=2.72,
                title="Grad-CAM: Controlled Fixed-Input ('Cat' vs. 'Dog') × Method Attribution Matrix (U14)",
                label_style="nature_lower", header_h_in=0.20,
            ),
        ],
        out_svg=svg_p, out_pdf=pdf_p, out_png=png_p,
        width_in=7.30, height_in=5.76,
        outer_pad_in=0.025,
        divider_rules=[(0.04, 2.94, 7.26, 2.94)],
    )
    vpdf = verify_zero_raster_pdf(pdf_p)
    print(f"[OK] {stem}: clip_issues={len(issues)} cartoon={qa['cartoon_score']} craft={qa['visual_craft_metrics']['craft_tier']} pdf={vpdf}")
    if issues:
        print("  clip validate issues:", issues[:5])
    return {"issues": issues, "qa": qa, "pdf": vpdf, "res": res}


if __name__ == "__main__":
    build_plate4a_unet_resnet_transformer()
    build_plate4b_clip_and_gradcam()
