#!/usr/bin/env python3
"""
build_v14_examples.py — Generate & Audit the v14 Reference Visual Deliverables:

  1. examples/v14_icon_gallery.{drawio,pdf,png}
     Full showcase of all 20 new v14 fine-line academic-print scientific icons
     (`V14_NEW_ICONS` — 0.80–1.05px dark-ink linework, sharp rx=0 geometry, 0 rasters)
     plus a live 4-variant demonstration of `make_stacked_layer_svg(...)`.

  2. examples/v14_borderless_showcase.{drawio,pdf,png}
     Flagship v14 Authentic Academic Print Architecture Figure (OSDI / SIGMOD / VLDB
     style calibrated against real accepted papers — zero cartoon dashboard banners,
     borderless tint zones, hairline divider lines, native stacked modules, sharp
     0.85px ink contours, compact arrows, concrete bit-plane memory strip, <=2 hues).
     Passes ALL 16/16 Draw.io gates + `exp_plot_toolkit.audit_figure_density` + 0 rasters.
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from palette_themes import set_paper_theme  # noqa: E402
from icon_library import (  # noqa: E402
    ICON_CATALOG,
    V14_NEW_ICONS,
    make_stacked_layer_svg,
)
from drawio_toolkit import (  # noqa: E402
    DrawioBuilder,
    audit_paper_color_harmony,
    export_drawio,
    get_academic_print_style,
)
from exp_plot_toolkit import audit_figure_density  # noqa: E402


def _add_print_card(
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
    icon_size: float = 21.0,
    fill: str = "#FFFFFF",
    stroke: str = "#1F2937",
    stroke_width: float = 0.85,
    bold_title: bool = False,
    cid: str,
) -> str:
    """Crisp sharp-cornered OSDI/SIGMOD academic print module with embedded fine-line SVG icon."""
    t_html = f"<b>{title}</b>" if bold_title else title
    lbl = (
        f"{t_html}<br/>"
        f"<span style='font-weight:400;font-size:9.8px;color:#374151;'>{subtitle}</span>"
    )
    lpad = icon_size + 11.0
    st = [
        "rounded=0",
        "arcSize=0",
        f"fillColor={fill}",
        f"strokeColor={stroke}",
        f"strokeWidth={stroke_width:g}",
        "shadow=0",
        f"textLeftPad={lpad:.1f}",
        *b._text_style_tokens("#111827", 11.0, False, "left", "middle", 3),
    ]
    b._emit_vertex(cid, lbl, st, x, y, w, h, "1")
    b.add_icon(
        6.0,
        max(2.5, (h - icon_size) / 2.0),
        icon_size,
        icon_size,
        icon,
        accent=icon_accent,
        cid=f"{cid}_ico",
        parent=cid,
        role="decor",
    )
    return cid


def build_v14_icon_gallery() -> DrawioBuilder:
    """
    796 x 452 px pure-vector gallery of all 20 v14 fine-line academic-print icons
    grouped into 4 tight borderless rows + bottom live `make_stacked_layer_svg()` strip.
    """
    set_paper_theme("morandi_sigmod")
    ST = get_academic_print_style("steel_coral")
    b = DrawioBuilder(
        "v14-icon-gallery",
        "v14 Scientific & Stacked Composite Icon Library (20 Fine-Line Academic Print Icons)",
        796,
        452,
    )

    # Clean typographic figure header (zero colored rounded banner!)
    b.add_clean_section_header(
        10, 6, 776,
        "v14 Scientific &amp; Stacked Composite Icon Library",
        subtitle="20 Fine-Line Academic Print Vector Icons (0.80–1.05px dark ink, rx=0) + make_stacked_layer_svg()",
        h=22.0, rule="bottom", rule_color=ST["stroke"], rule_width=0.85,
        title_size=10.6, subtitle_size=9.2, cid="gal_hdr",
    )

    groups = [
        (
            "Graph Theory & Neural Architectures (5)",
            "#F5F6F8",
            ST["pri_dk"],
            [
                ("neural_net", "blue"),
                ("gnn_graph", "blue"),
                ("attention_matrix", "blue"),
                ("transformer_stack", "blue"),
                ("moe_experts_stack", "coral"),
            ],
        ),
        (
            "Compute Silicon, Accelerators & 3D Tensors (5)",
            "#F4F7FA",
            ST["pri_dk"],
            [
                ("gpu_chip", "blue"),
                ("gpu_card_stack", "blue"),
                ("simd_register_stack", "blue"),
                ("mma_tile_3d", "blue"),
                ("tensor_stack", "blue"),
            ],
        ),
        (
            "Stacked Memory, Storage & Progressive Bit-Planes (5)",
            "#F8F6F4",
            ST["acc_dk"],
            [
                ("kv_cache_pages", "coral"),
                ("hbm_stack", "blue"),
                ("nvme_ssd_stack", "coral"),
                ("bit_planes", "coral"),
                ("checkpoint_delta", "coral"),
            ],
        ),
        (
            "Vector Retrieval & Database Internals (5)",
            "#F5F6F8",
            ST["pri_dk"],
            [
                ("embedding_space", "blue"),
                ("vector_index", "blue"),
                ("bplus_tree", "blue"),
                ("page_pool", "coral"),
                ("chained_hash_buckets", "blue"),
            ],
        ),
    ]

    listed = [name for _, _, _, items in groups for name, _ in items]
    assert set(listed) == set(V14_NEW_ICONS) and len(listed) == 20

    row_y = 33.0
    row_h = 82.0
    row_gap = 6.0
    col_w = 152.0

    for g_idx, (g_title, g_fill, g_bar, items) in enumerate(groups):
        b.add_borderless_zone(
            10, row_y, 776, row_h,
            title=g_title, fill=g_fill, accent_bar="left",
            accent_color=g_bar, accent_thickness=2.0, arc_size=0,
            title_color="#111827", title_size=9.4, title_align="left",
            cid=f"row_zone_{g_idx}",
        )
        for c_idx, (ic_name, ic_acc) in enumerate(items):
            cx = 20.0 + c_idx * col_w
            short_lbl = ICON_CATALOG[ic_name][2]
            b.add_icon(
                cx + (col_w - 34.0) / 2.0, row_y + 18.0, 34.0, 34.0,
                ic_name, accent=ic_acc, cid=f"ico_{ic_name}", role="miniature",
            )
            b.add_text(
                cx + 2.0, row_y + 53.0, col_w - 4.0, 26.0,
                f"{ic_name}<br/><span style='font-size:9.0px;color:#4B5563;'>{short_lbl}</span>",
                font_color="#111827", font_size=9.3, bold=False,
                align="center", valign="top", cid=f"lbl_{ic_name}", role="decor",
            )
        row_y += row_h + row_gap

    # Bottom strip: live parametric `make_stacked_layer_svg()` demo (4 variants)
    strip_y = row_y + 2.0  # y = 387
    b.add_divider_line(10, strip_y, 786, strip_y, dashed=False, color=ST["stroke"], stroke_width=0.80, cid="div_synth")
    b.add_text(
        10, strip_y + 4.0, 776, 16.0,
        "<b>Parametric Stack Synthesizer</b> "
        "<span style='font-weight:400;font-size:9.2px;color:#4B5563;'>"
        "make_stacked_layer_svg(layers=2..4, shape='rect'|'iso', header_bar=bool)</span>",
        font_color="#111827", font_size=9.5, bold=False, align="left", valign="middle",
        cid="synth_hdr", role="decor",
    )

    synth_demos = [
        (
            "layers=2, shape='rect'",
            make_stacked_layer_svg(layers=2, dx=3.0, dy=-2.6, accent="blue", shape="rect", front_fill="white"),
        ),
        (
            "layers=3, rect + header_bar",
            make_stacked_layer_svg(layers=3, dx=2.6, dy=-2.4, accent="blue", shape="rect", front_fill="white", header_bar=True),
        ),
        (
            "layers=3, shape='iso'",
            make_stacked_layer_svg(layers=3, dy=5.0, accent="coral", shape="iso", front_fill="lt"),
        ),
        (
            "layers=4, shape='iso'",
            make_stacked_layer_svg(layers=4, dy=4.4, accent="blue", shape="iso", front_fill="mid"),
        ),
    ]
    demo_w = 192.0
    for idx, (caption, raw_svg) in enumerate(synth_demos):
        dx0 = 14.0 + idx * demo_w
        b.add_icon(dx0 + 6.0, strip_y + 23.0, 34.0, 34.0, raw_svg, cid=f"synth_ico_{idx}", role="miniature")
        b.add_text(
            dx0 + 44.0, strip_y + 25.0, demo_w - 46.0, 30.0,
            caption, font_color="#111827", font_size=9.3, bold=False,
            align="left", valign="middle", cid=f"synth_lbl_{idx}", role="decor",
        )

    return b


def build_v14_borderless_showcase() -> DrawioBuilder:
    """
    840 x 334 px Flagship v14 Authentic Academic Print Architecture Figure:
      - Zero colored rounded dashboard header banners (`add_clean_section_header` only)
      - Borderless soft tint zones (`add_borderless_zone`, `strokeColor=none`, `arc_size=0`)
      - Hairline vertical & horizontal dividers (`add_divider_line`)
      - Native sharp stacked modules (`add_stacked_module`, `arc_size=0`, `stroke_width=0.85`)
      - 11 fine-line v14 scientific vector icons + FastLanes/Zeno-style bit-plane strip
      - 100% dead-orthogonal zero-tilt zero-crossing edges with sharp compact arrowheads (4.4px)
      - Passes ALL 16/16 Draw.io gates (cartoon_score=0, border_spam=False, whitespace_bloat=False).
    """
    set_paper_theme("morandi_sigmod")
    ST = get_academic_print_style("steel_coral")
    b = DrawioBuilder(
        "v14-borderless-showcase",
        "v14 Academic Print Showcase: Tiered LLM Serving & Progressive Bit-Plane KV Engine",
        840,
        334,
    )

    S = ST["stroke"]           # #1F2937
    INK = ST["ink"]            # #111827
    SUB = ST["ink_sub"]        # #374151
    SW = ST["stroke_width"]    # 0.85
    EW = ST["edge_width"]      # 0.95
    ASZ = ST["arrow_size"]     # 4.4

    # ==========================================================================
    # STAGE 1 (LEFT): Query & Routing (x = 10..192, w = 182)
    # Aligned column center for Stage 1 front cards: cx1 = 97.0
    # ==========================================================================
    b.add_clean_section_header(
        10, 6, 182, "1. Query &amp; Routing",
        h=22.0, rule="bottom", rule_color=S, rule_width=0.85,
        title_color=INK, title_size=12.8, cid="hdr_s1",
    )
    b.add_borderless_zone(
        10, 32, 182, 264, title="", fill="#F5F6F8",
        accent_bar="none", arc_size=0, cid="zone_s1",
    )

    # Center x = 97.0 -> [22 .. 172] (w=150)
    act_q = b.add_icon_tile(
        22, 36, 150, 62,
        "Prompt &amp; Vector Query<br/><span style='font-size:9.8px;color:#374151;'>Hybrid Prefill + k-NN</span>",
        icon="neural_net", icon_accent="blue", icon_size=28.0,
        font_size=11.0, font_color=INK, bold=False, cid="act_query",
    )

    # Front card x=19, w=156 -> center = 97.0, y=120..162 (h=42 -> snug ~58% fill!)
    op_router = _add_print_card(
        b, 19, 120, 156, 42,
        "Prefix Router", "Cost-Aware Gate",
        icon="vector_index", icon_accent="blue", icon_size=21.0,
        fill="#FFFFFF", stroke=S, stroke_width=SW, cid="op_router",
    )

    # Stacked module (layers=3, dx=4.0, dy=-3.0 -> span_x=8, span_y=6):
    # w=164 -> front w=156 at x=19..175 (center = 97.0!! Exact vertical alignment!)
    # y=194, h=50 -> front y=200..244 (fh=44)
    stk_dir = b.add_stacked_module(
        19, 194, 164, 50,
        "KV Page Directory<br/><span style='font-size:9.8px;color:#374151;'>Sharded B+-Tree Map</span>",
        layers=3, dx=4.0, dy=-3.0,
        fill="#FFFFFF", stroke=S, back_fills=["#F5F6F8", "#E7ECF2"],
        stroke_width=SW, arc_size=0, icon="bplus_tree", icon_accent="blue",
        icon_size=21.0, font_color=INK, font_size=11.0, bold=False, cid="stk_kv_dir",
    )

    b.add_text(
        16, 260, 170, 24,
        "Zero-copy virtual-to-physical ID",
        font_color=SUB, font_size=9.5, bold=False, align="center", valign="middle",
        cid="note_s1", role="decor",
    )

    # Vertical dashed hairline separator 1
    b.add_divider_line(202, 10, 202, 294, dashed=True, color="#6B7280", stroke_width=0.80, cid="div_v1")

    # ==========================================================================
    # STAGE 2 (CENTER): GPU Compute & Resident KV Plane (x = 212..608, w = 396)
    # Upper compute row: all 3 front cards span EXACTLY y = 48..92 (h=44, center y = 70.0!)
    # ==========================================================================
    b.add_clean_section_header(
        212, 6, 396, "2. GPU Compute &amp; Resident KV Plane",
        subtitle="On-Chip Progressive Decode",
        h=22.0, rule="bottom", rule_color=ST["pri_dk"], rule_width=0.90,
        title_color=INK, title_size=12.8, subtitle_size=9.8, cid="hdr_s2",
    )
    b.add_borderless_zone(
        212, 32, 396, 264, title="", fill="#F4F7FA",
        accent_bar="none", arc_size=0, cid="zone_s2",
    )

    # stk_tf: layers=3, dx=3.5, dy=-3.0 -> span_x=7, span_y=6
    # y=42, h=50 -> front card y=48..92 (center y=70.0), front x=220..332
    stk_tf = b.add_stacked_module(
        220, 42, 119, 50,
        "Transformer<br/><span style='font-size:9.8px;color:#374151;'>L0..L31 Stack</span>",
        layers=3, dx=3.5, dy=-3.0,
        fill="#FFFFFF", stroke=S, back_fills=["#F5F6F8", "#E6EDF4"],
        stroke_width=SW, arc_size=0, icon="transformer_stack", icon_accent="blue",
        icon_size=20.0, font_color=INK, font_size=11.0, bold=False, cid="stk_tf",
    )

    # op_attn: y=48..92 (h=44 -> EXACTLY aligned with stk_tf & stk_moe front cards! center y=70.0)
    # x=356..470 (w=114, center x=413.0)
    op_attn = _add_print_card(
        b, 356, 48, 114, 44,
        "Fused Attn", "Bit-Plane Score",
        icon="attention_matrix", icon_accent="blue", icon_size=20.0,
        fill="#E8EFF6", stroke=S, stroke_width=0.90, bold_title=True, cid="op_attn",
    )

    # stk_moe: y=42, h=50 -> front card y=48..92 (center y=70.0), front x=492..594
    stk_moe = b.add_stacked_module(
        492, 42, 109, 50,
        "MoE FFNs<br/><span style='font-size:9.8px;color:#374151;'>Top-k Pool</span>",
        layers=3, dx=3.5, dy=-3.0,
        fill="#FFFFFF", stroke=S, back_fills=["#F5F6F8", "#E6EDF4"],
        stroke_width=SW, arc_size=0, icon="moe_experts_stack", icon_accent="blue",
        icon_size=20.0, font_color=INK, font_size=11.0, bold=False, cid="stk_moe",
    )

    # Internal horizontal hairline bus divider (clean dashed wire + right-aligned tag so vertical arrow at x=402 has zero overlap!)
    b.add_divider_line(
        220, 115, 600, 115, dashed=True, color="#6B7280", stroke_width=0.80, cid="div_h_gpu",
    )
    b.add_text(
        466, 105, 134, 20,
        "Warp / HBM Bus",
        font_color=SUB, font_size=9.5, bold=False, align="center", valign="middle",
        fill="#F4F7FA", cid="lbl_bus_tag", role="decor",
    )

    # Lower On-Chip Silicon + Resident Progressive KV Slab
    # stk_kv: layers=3, dx=4.0, dy=-3.0 -> span_x=8, span_y=6
    # x=220, w=206 -> front x=220..418 (overlaps op_attn x=356..470 -> dead-vertical wire at x=402!)
    # y=138, h=52 -> front y=144..190 (center y=167.0)
    stk_kv = b.add_stacked_module(
        220, 138, 206, 52,
        "Resident KV Pages<br/><span style='font-size:9.8px;color:#374151;'>HBM3e Bit-Plane Slabs</span>",
        layers=3, dx=4.0, dy=-3.0,
        fill="#FFFFFF", stroke=S, back_fills=["#FBF2EE", "#F3E1DA"],
        stroke_width=SW, arc_size=0, icon="kv_cache_pages", icon_accent="coral",
        icon_size=21.0, font_color=INK, font_size=11.0, bold=False, cid="stk_kv_hbm",
    )

    # ico_bp: y=135..199 (h=64 -> center y=167.0, exact dead-horizontal alignment with stk_kv!)
    ico_bp = b.add_icon_tile(
        476, 135, 124, 64,
        "Bit-Plane Cut<br/><span style='font-size:9.8px;color:#374151;'>Hot vs. Cold Tail</span>",
        icon="bit_planes", icon_accent="coral", icon_size=28.0,
        font_size=11.0, font_color=INK, bold=False, cid="ico_bitplanes",
    )

    # Bottom row of Stage 2: Twin Silicon Tile (SM + Tensor MMA) + Concrete Bit-Plane Tape
    b.add_icon_tile(
        220, 210, 102, 74,
        "SM + Tensor MMA<br/><span style='font-size:9.5px;color:#374151;'>Warp 16x16 Tile</span>",
        icons=[("gpu_chip", "blue"), ("mma_tile_3d", "blue")], icon_size=26.0, icon_gap=8.0,
        font_size=10.5, font_color=INK, bold=False, cid="ico_hw_pair",
    )

    # Concrete FastLanes/Zeno-style Bit-Plane Memory Strip (byte-addressable 128B slab)
    b.add_memory_strip(
        332, 212, 268, 48,
        segments=[
            ("S+Exp", 0.90, "#E8EFF6"),
            ("M0..1 Hot", 1.15, "#FBF2EE"),
            ("M2..3 Cold", 1.25, "#FFFFFF"),
            ("Outlier", 0.75, "#F5F6F8"),
        ],
        ticks=[(0.0, "0B"), (0.22, "32B"), (0.50, "64B"), (0.81, "112B"), (1.0, "128B")],
        stroke=S, font_size=10.0, cid="strip_bitplanes",
    )
    b.add_text(
        332, 264, 268, 22,
        "Hot Read: S+Exp+M0..1 (64B)  |  Tail: M2..3",
        font_color=SUB, font_size=9.5, bold=False, align="center", valign="middle",
        cid="note_strip", role="decor",
    )

    # Vertical dashed hairline separator 2
    b.add_divider_line(618, 10, 618, 294, dashed=True, color="#6B7280", stroke_width=0.80, cid="div_v2")

    # ==========================================================================
    # STAGE 3 (RIGHT): Tiered Cold Storage (x = 628..830, w = 202)
    # Aligned column center for Stage 3 front cards: cx3 = 725.0 (x=638..812, w=174)
    # ==========================================================================
    b.add_clean_section_header(
        628, 6, 202, "3. Tiered Cold Storage",
        h=22.0, rule="bottom", rule_color=ST["acc_dk"], rule_width=0.90,
        title_color=INK, title_size=12.8, cid="hdr_s3",
    )
    b.add_borderless_zone(
        628, 32, 202, 264, title="", fill="#F8F6F4",
        accent_bar="none", arc_size=0, cid="zone_s3",
    )

    # op_dram: x=638..812 (w=174, center = 725.0), y=46..88 (h=42 -> snug ~58% fill!)
    op_dram = _add_print_card(
        b, 638, 46, 174, 42,
        "Host DRAM / CXL", "Pinned Tail Frames",
        icon="page_pool", icon_accent="blue", icon_size=21.0,
        fill="#FFFFFF", stroke=S, stroke_width=SW, cid="op_dram",
    )

    # stk_nvme: layers=3, dx=4.0, dy=-3.0 -> span_x=8, span_y=6
    # x=638, w=182 -> front x=638..812 (center = 725.0!! Exact dead-vertical alignment!)
    # y=132, h=52 -> front y=138..184 (rear top y=132 -> generous 44px clear vertical gap from op_dram!)
    stk_nvme = b.add_stacked_module(
        638, 132, 182, 52,
        "NVMe SSD Array<br/><span style='font-size:9.8px;color:#374151;'>PCIe Gen5 Cold Slabs</span>",
        layers=3, dx=4.0, dy=-3.0,
        fill="#FFFFFF", stroke=S, back_fills=["#F5F6F8", "#E9ECEF"],
        stroke_width=SW, arc_size=0, icon="nvme_ssd_stack", icon_accent="coral",
        icon_size=21.0, font_color=INK, font_size=11.0, bold=False, cid="stk_nvme",
    )

    # op_ckpt: x=638..812 (w=174, center = 725.0), y=228..270 (h=42 -> generous 44px gap below stk_nvme!)
    op_ckpt = _add_print_card(
        b, 638, 228, 174, 42,
        "Delta Checkpoints", "Bit-Exact XOR Snapshots",
        icon="checkpoint_delta", icon_accent="coral", icon_size=21.0,
        fill="#FBF2EE", stroke=S, stroke_width=SW, cid="op_ckpt",
    )

    # ==========================================================================
    # 100% DEAD-ORTHOGONAL FINE-LINE EDGES (0.0 deg tilt, 0 crossings, 4.4px tips)
    # ==========================================================================
    # Stage 1 dead-vertical flow (all centered at x = 97.0)
    b.add_edge(act_q, op_router, (0.5, 1.0), (0.5, 0.0), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False)
    b.add_edge(op_router, stk_dir, (0.5, 1.0), (0.5, 0.0), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False)

    # Stage 1 -> Stage 2 orthogonal elbows (matching exact front-box y-centers!)
    # op_router y=120..162 (0.5 -> 141.0); stk_tf front y=48..92 (0.5 -> 70.0)
    b.add_edge(
        op_router, stk_tf, (1.0, 0.5), (0.0, 0.5),
        waypoints=[(202.0, 141.0), (202.0, 70.0)],
        stroke=S, stroke_width=EW, end_size=ASZ, rounded=False,
    )
    # stk_dir front y=200..244 (0.5 -> 222.0); stk_kv front y=144..190 (0.5 -> 167.0)
    b.add_edge(
        stk_dir, stk_kv, (1.0, 0.5), (0.0, 0.5),
        waypoints=[(202.0, 222.0), (202.0, 167.0)],
        stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False,
    )

    # Stage 2 dead-horizontal compute flow (all 3 front centers at y = 70.0!)
    b.add_edge(stk_tf, op_attn, (1.0, 0.5), (0.0, 0.5), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False)
    b.add_edge(op_attn, stk_moe, (1.0, 0.5), (0.0, 0.5), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False)

    # Resident KV -> Fused Attn: dead-vertical at x = 402.0!
    # stk_kv front x=220..418 (w=198): (402-220)/198 = 0.9192
    # op_attn x=356..470 (w=114): (402-356)/114 = 0.4035
    b.add_edge(
        stk_kv, op_attn, (0.9192, 0.0), (0.4035, 1.0),
        stroke=S, stroke_width=EW, end_size=ASZ, rounded=False,
        edge_label="Hot E+M0..1", label_pos=0.48, label_offset=(-42.0, 0.0),
        label_font_size=9.3, label_color=INK, label_bg="#F4F7FA",
    )
    # stk_kv -> ico_bp: dead-horizontal at y = 167.0!
    b.add_edge(stk_kv, ico_bp, (1.0, 0.5), (0.0, 0.5), stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False)

    # Stage 3 -> Stage 2 async prefetch (op_dram y=67.0 -> ico_bp y=167.0)
    b.add_edge(
        op_dram, ico_bp, (0.0, 0.5), (1.0, 0.5),
        waypoints=[(618.0, 67.0), (618.0, 167.0)],
        stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False,
    )

    # Stage 3 dead-vertical storage flow (all centered at x = 725.0!)
    b.add_edge(
        stk_nvme, op_dram, (0.5, 0.0), (0.5, 1.0),
        stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False,
        edge_label="DMA&#160;Read", label_pos=0.52, label_offset=(36.0, 0.0),
        label_font_size=9.3, label_color=SUB,
    )
    b.add_edge(
        stk_nvme, op_ckpt, (0.5, 1.0), (0.5, 0.0),
        stroke=S, stroke_width=EW, end_size=ASZ, rounded=False,
        edge_label="Delta&#160;Flush", label_pos=0.48, label_offset=(38.0, 0.0),
        label_font_size=9.3, label_color=SUB,
    )

    # ==========================================================================
    # COMPACT BOTTOM PRINT LEGEND (hairline top rule, zero framed box)
    # ==========================================================================
    b.add_divider_line(10, 304, 830, 304, dashed=False, color="#D1D5DB", stroke_width=0.75, cid="div_leg")
    b.add_legend(
        18, 310,
        items=[
            ("solid", S, "Hot Compute / Flush Path"),
            ("dashed", S, "Async Bit-Plane / Page Prefetch"),
            ("box", "#E8EFF6", "Active Compute / Index", S),
            ("box", "#FBF2EE", "Progressive KV / Delta Tier", S),
        ],
        orientation="horizontal", gap=22.0, item_h=16.0, font_size=9.3, frame=False, cid="leg_main",
    )

    return b


def main() -> int:
    ex_dir = SKILL_DIR / "examples"
    ex_dir.mkdir(parents=True, exist_ok=True)

    specs = [
        ("v14_icon_gallery", build_v14_icon_gallery(), False),
        ("v14_borderless_showcase", build_v14_borderless_showcase(), True),
    ]

    pdf_paths = []
    for stem, builder, strict_arch in specs:
        xml_p = ex_dir / f"{stem}.drawio"
        png_p = ex_dir / f"{stem}.png"
        pdf_p = ex_dir / f"{stem}.pdf"
        xml_p.write_text(builder.to_xml_string(), encoding="utf-8")
        res = export_drawio(xml_p, png_path=png_p, pdf_path=pdf_p)
        aq = res["academic_quality"]
        dens = audit_figure_density(png_p)
        pdf_paths.append(pdf_p)

        print(f"\n==================== {stem} ====================")
        print(f"Canvas        : {res['width']}x{res['height']} | PDF rasters: {res['pdf_images']}")
        print(f"Actors/Words  : actors={aq['actor_count']} | total_words={aq['total_words']}")
        print(f"Hues          : {aq['distinct_hue_sectors']} {aq['hue_sectors']} (clutter={aq['hue_clutter_warning']})")
        print(f"Typography    : med={aq['est_printed_font_pt']:.2f}pt | min={aq['min_printed_font_pt']:.2f}pt (tiny={aq['tiny_font_warning']})")
        print(f"Shape Variety : rich={aq['rich_shape_count']} | box_like={aq['box_like_ratio']*100:.0f}% (mono={aq['box_monotony_warning']})")
        print(
            f"Gate 14 Space : whitespace_bloat={aq.get('whitespace_bloat_warning')} "
            f"| fg_cov={aq.get('canvas_fg_coverage', 0):.2f} "
            f"| dead_rect={aq.get('worst_container_dead_rect', 0):.2f} "
            f"| offenders={aq.get('whitespace_bloat_containers', [])}"
        )
        print(
            f"Gate 15 Border: border_spam={aq.get('border_spam_warning')} "
            f"| max_depth={aq.get('max_border_nesting_depth')} "
            f"| bordered_zone_ratio={aq.get('bordered_zone_ratio', 0):.2f}"
        )
        print(
            f"Gate 16 Print : cartoon_look={aq.get('cartoon_look_warning')} "
            f"| score={aq.get('cartoon_score')} | triggers={aq.get('cartoon_triggers', [])}"
        )
        print(
            f"Gate 17 Crowd : text_crowding={aq.get('text_crowding_warning')} "
            f"| crowded={aq.get('crowded_cell_count')} severe={aq.get('severe_crowded_count')} "
            f"| spread={aq.get('font_hierarchy_spread_pt')}pt tiers={aq.get('distinct_font_tiers')}"
        )
        print(
            f"Gate 18 Load  : info_overload={aq.get('information_overload_warning')} "
            f"| words={aq.get('all_visible_words')} ({aq.get('words_per_sqin')} w/in2) "
            f"| eval_hits={aq.get('eval_metric_hits', [])} | fg_status={aq.get('fg_goldilocks_status')}"
        )
        print(
            f"Pixel Density : status={dens['status']} | coarse_fg={dens['coarse_fg_coverage']:.3f} "
            f"| dead_rect={dens['max_dead_rect_frac']:.3f} | warnings={dens.get('warnings', [])}"
        )

        all_warn_keys = [k for k in aq if k.endswith("_warning")]
        warn_flags = {k: aq[k] for k in all_warn_keys if aq[k]}
        print(f"Active Warns  : {warn_flags if warn_flags else f'NONE (0/{len(all_warn_keys)} warnings!)'}")
        assert res["pdf_images"] == 0, f"{stem}: raster /Image XObject detected!"

        if strict_arch:
            assert not warn_flags, f"{stem} failed Draw.io gates: {warn_flags} | details={aq}"
            assert dens["status"] == "PASS", f"{stem} failed audit_figure_density: {dens}"

    harmony = audit_paper_color_harmony(pdf_paths)
    print("\n==================== CROSS-FIGURE HARMONY ====================")
    print(harmony)
    assert harmony.get("harmony_pass", True), f"Color harmony check failed: {harmony}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
