#!/usr/bin/env python3
"""
build_examples.py (v11) — Generate Publication-Grade v11 Reference Examples for the
`academic-drawio-figures` skill (`examples/`), combining:

  - Empirically calibrated SIGMOD/VLDB/ICDE/OSDI/SOSP printed typography (~5.5–6.8 pt) &
    snug container-to-text proportions (60–84% vertical fill)
  - 111 handcrafted 32×32 Morandi duotone pure-vector SVG icons across 9 categories
  - v10 Anti-Box-itis native Draw.io elements: borderless pictorial icon tiles,
    open split stages with dashed dividers, bold block stage arrows, curved labeled
    feedback loops, straddling bridge banners, 3-layer stacked worker containers,
    tokenized slot queues, inline pointer callouts, and 3D container icons
  - v11 Prose-to-Figure Mechanism Archetypes (empirically backed by 30 systems papers):
    multi-party RPC sequence lifelines, Baseline-vs-Ours contrast pairs with pure-vector
    status badges, Gantt/swimlane timelines with bubbles & span brackets, addressable
    virtual-to-physical slot rails, bitfield/pointer memory strips with trapezoidal zoom
    callouts, hop-latency dimension bars, syntax-styled SQL/DSL code snippets with leader
    annotations, sharded split-node radix/operator DAGs, lifecycle FSMs & inline legends
  - Strictly 0 v11 audit warnings across ALL 12 gates and 0 raster /Image XObjects

Outputs:
  1. icon_gallery.{drawio,png,pdf}                 — Full 111-icon Morandi duotone catalog (9 categories)
  2. ex1_llm_serving_arch.{drawio,png,pdf}         — 100% Planar Tiered LLM + DB Architecture
  3. ex2_query_format_pipeline.{drawio,png,pdf}    — Symmetric 1×2 Format & Retrieval Example
  4. ex3_multimodal_platform_arch.{drawio,png,pdf} — Industrial Multimodal Platform Showcase (Anti-Box-itis)
  5. ex4_protocol_and_memory_map.{drawio,png,pdf}  — v11 Distributed RPC Lifelines, Slot Map & Wire Zoom
  6. ex5_timeline_and_code_dag.{drawio,png,pdf}    — v11 Scheduling Contrast Gantt & Code-to-Sharded DAG/FSM
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from drawio_toolkit import (  # noqa: E402
    PALETTE as P,
    DrawioBuilder,
    build_icon_gallery_diagram,
    export_drawio,
    get_figure_palette,
    svg_sub,
)


def build_ex1_llm_serving_arch() -> DrawioBuilder:
    """
    Reference Architecture Example 1 (860 x 336 px, v12 strict 2-Hue `steel_coral`):
    ~80% neutral white/stone/slate canvas + Steel-Blue tonal ladder (GPU compute/hot path)
    + single Dusty Coral accent (live CDC / version fence write path).
    """
    FP = get_figure_palette("steel_coral")
    b = DrawioBuilder("ex1-arch-v12", "v12 Reference: Tiered LLM + DB Serving Architecture (Strict 2-Hue)", 860, 336)

    # ---- Left Borderless Hardware Rails (calm charcoal titles + primary/neutral bars) ----
    b.add_hardware_rail(
        4, 10, 68, 206, icon="gpu_cluster", title="GPU HBM",
        subtitle="Tensor Cores<br/>&amp; KV Pool", accent_color=FP["pri_dk"], icon_accent="blue", cid="rail_gpu", icon_size=26.0,
    )
    b.add_hardware_rail(
        4, 234, 68, 92, icon="server_node", title="Host Tier",
        subtitle="DRAM / NVMe<br/>&amp; S3 Cold", accent_color=FP["rule_dk"], icon_accent="slate", cid="rail_host", icon_size=26.0,
    )

    # ---- External Entry Actors (Borderless Pictorial Icon Tiles) ----
    act_q = b.add_icon_tile(
        78, 34, 76, 68,
        "<b>Hybrid SQL</b><br/><span style='font-size:9.2px;color:#4A525E;'>+ Prompt</span>",
        icon="query_sql", icon_accent="blue", icon_size=30.0, font_size=10.2, cid="act_query",
    )
    act_u = b.add_icon_tile(
        78, 130, 76, 68,
        "<b>CDC / LoRA</b><br/><span style='font-size:9.2px;color:#4A525E;'>Live Stream</span>",
        icon="stream_events", icon_accent="coral", icon_size=30.0, font_size=10.2, cid="act_stream",
    )

    # ---- GPU Execution Plane (Nested Titled Group with Snug Header) ----
    b.add_titled_group(
        164, 8, 688, 212,
        "GPU-Resident Execution Plane (Certified Query Routing &amp; Fused Kernels)",
        cid="grp_gpu", header_fill=FP["pri_mid"], header_color=FP["pri_dk"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24, title_size=11.4,
        title_align="left", icon="gpu", icon_accent="blue", icon_size=15.5,
    )

    # Row 1 (y=42..88, h=46 — neutral -> pri_lt -> pri_mid tonal progression!)
    c_cbo = b.add_icon_card(
        174, 42, 152, 46, "Dual-Algebra CBO", "Cost &amp; SNR Router",
        icon="compiler_ir", icon_accent="slate", icon_size=20.0, icon_well=False,
        fill=FP["white"], stroke=FP["stroke"], title_color=FP["ink"],
        title_size=11.0, subtitle_size=9.8, cid="c_cbo",
    )
    c_flt = b.add_icon_card(
        352, 42, 148, 46, "Bit-Packed Scan", "FOR/Δ → 32b Mask",
        icon="funnel", icon_accent="blue", icon_size=20.0, icon_well=False,
        fill=FP["pri_lt"], stroke=FP["pri_ln"], stroke_width=1.2, title_color=FP["pri_dk"],
        title_size=11.0, subtitle_size=9.8, cid="c_flt",
    )
    c_attn = b.add_icon_card(
        526, 42, 160, 46, "Progressive Attn", "Box∩Ball · INT4",
        icon="attention_head", icon_accent="blue", icon_size=20.0, icon_well=False,
        fill=FP["pri_mid"], stroke=FP["pri_dk"], stroke_width=1.45, title_color=FP["pri_dk"],
        title_size=11.0, subtitle_size=9.8, cid="c_attn",
    )
    c_out = b.add_accent_callout(
        708, 42, 134, 46,
        f"<b style='color:{FP['pri_dk']};'>Certified Out</b><br/>"
        f"<span style='font-size:9.8px;color:{FP['ink']};'>ô + Bound E<sub>head</sub></span>",
        cid="c_out", accent_color=FP["pri"], fill=FP["pri_lt"],
        font_size=11.0, icon="check_cert", icon_accent="blue", icon_size=20.0,
    )

    # Row 2 (y=126..208) — Single warm coral accent for Version Fence + blue tonal data structures
    c_fence = b.add_icon_card(
        174, 142, 162, 46, "Version Fence",
        "Lazy Drift / DAG Fuse",
        icon="epoch_fence", icon_accent="coral", icon_size=20.0, icon_well=False,
        fill=FP["acc_lt"], stroke=FP["acc_dk"], stroke_width=1.25, title_color=FP["acc_dk"],
        title_size=11.0, subtitle_size=9.8, cid="c_fence",
    )
    c_meta = b.add_struct_table(
        356, 126, 162, 78,
        headers=["Page", "Epoch", "Mask", f"Bound u{svg_sub('p')}"],
        rows=[["P0", "v42", "0xFF", "Box∩Ball"], ["P1", "v42", "0x00", "Skip (0B)"], ["P2", "v42", "0x3F", "INT4 4×"]],
        col_widths=[0.18, 0.22, 0.23, 0.37],
        header_fill=FP["slate_bg"],
        row_fills=[FP["pri_lt"], FP["slate_lt"], FP["pri_lt"]],
        cid="tbl_meta", font_size=9.4,
    )
    c_kv = b.add_cube(
        536, 138, 134, 54,
        "<b>Paged KV + SSM</b><br/><span style='font-size:9.8px;'>128B INT4 Slabs</span>",
        fill=FP["pri_mid"], stroke=FP["pri_dk"], font_size=10.8, cid="cube_kv",
    )
    c_grid = b.add_matrix_grid(
        692, 134, 150, 62, rows=4, cols=6, cut_after_col=2,
        cell_colors={(r, c): (FP["acc_mid"] if r == 0 else FP["pri_mid"]) for r in range(4) for c in range(3)},
        cid="grid_prune",
    )

    # ---- Host Memory & Persistent Storage Tier (Calm Neutral Dashed Group) ----
    b.add_dashed_group(
        78, 234, 774, 94, title="", cid="grp_host",
        fill=FP["stone_lt"], stroke=FP["rule_dk"], stroke_width=1.15, arc_size=6,
    )
    c_dram = b.add_icon_card(
        166, 256, 178, 46, "Host Pinned DRAM", "FP8 Checkpoints",
        icon="shared_mem", icon_accent="slate", icon_size=21.0, icon_well=False,
        fill=FP["white"], stroke=FP["rule_dk"], title_color=FP["ink"],
        title_size=11.0, subtitle_size=9.8, cid="c_dram",
    )
    c_exam = b.add_icon_card(
        356, 256, 162, 46, "Property Examiner", "Probes P1–P3",
        icon="db_search", icon_accent="slate", icon_size=21.0, icon_well=False,
        fill=FP["white"], stroke=FP["rule_dk"], title_color=FP["ink"],
        title_size=11.0, subtitle_size=9.8, cid="c_exam",
    )
    c_nvme = b.add_cylinder(
        536, 252, 134, 54,
        "<b>Cold NVMe O<sub>4</sub></b><br/><span style='font-size:9.8px;'>PCIe Compressed</span>",
        fill=FP["white"], top_fill=FP["slate_bg"], stroke=FP["stroke"], font_size=10.8, cid="cyl_nvme",
    )
    c_s3 = b.add_icon_tile(
        700, 244, 142, 72,
        "<b>Object Store (S3)</b><br/><span style='font-size:9.2px;color:#4A525E;'>Cold Checkpoints</span>",
        icon="cloud_upload", icon_accent="blue", icon_size=32.0, font_size=10.2, cid="act_s3",
    )

    # ---- 100% PLANAR ZERO-CROSSING EDGES + STEP BADGES ----
    b.add_edge(act_q, c_cbo, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.50), stroke=FP["stroke"], stroke_width=1.45)
    b.add_edge(c_cbo, c_flt, stroke=FP["pri_dk"], stroke_width=1.5)
    b.add_edge(c_flt, c_attn, stroke=FP["pri_dk"], stroke_width=1.55)
    b.add_edge(c_attn, c_out, stroke=FP["pri_dk"], stroke_width=1.55)

    b.add_edge(act_u, c_fence, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.50), stroke=FP["acc_dk"], stroke_width=1.5)
    b.add_edge(c_fence, c_meta, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.50), stroke=FP["acc_dk"], stroke_width=1.45, dashed=True)

    b.add_edge(c_meta, c_flt, exit_xy=(0.50, 0.0), entry_xy=(0.57, 1.0), stroke=FP["pri_dk"], stroke_width=1.4)
    b.add_edge(c_kv, c_attn, exit_xy=(0.50, 0.0), entry_xy=(0.48, 1.0), stroke=FP["pri_dk"], stroke_width=1.4)
    b.add_edge(c_grid, c_kv, exit_xy=(0.0, 0.50), entry_xy=(1.0, 0.50), stroke=FP["acc_dk"], stroke_width=1.35, dashed=True)

    b.add_edge(c_dram, c_fence, exit_xy=(0.50, 0.0), entry_xy=(0.50, 1.0), stroke=FP["stroke"], stroke_width=1.4, dashed=True)
    b.add_edge(c_exam, c_meta, exit_xy=(0.50, 0.0), entry_xy=(0.50, 1.0), stroke=FP["stroke"], stroke_width=1.35, dashed=True)
    b.add_edge(c_nvme, c_kv, exit_xy=(0.50, 0.0), entry_xy=(0.50, 1.0), stroke=FP["stroke"], stroke_width=1.35, dashed=True)
    b.add_edge(c_s3, c_nvme, exit_xy=(0.0, 0.50), entry_xy=(1.0, 0.50), stroke=FP["pri"], stroke_width=1.35, dashed=True)

    b.add_step_badge(339, 65, "1", r=8.0)
    b.add_step_badge(513, 65, "2", r=8.0)
    b.add_step_badge(697, 65, "3", r=8.0, fill=FP["pri_dk"])
    b.add_step_badge(255, 226, "4", r=8.0, fill=FP["stroke"])
    return b


def build_ex2_query_format_pipeline() -> DrawioBuilder:
    """
    Reference Example Figure 2 (860 x 298 px, v12 strict 2-Hue `steel_coral`):
    Symmetric 1x2 Worked Format & Retrieval Example with Steel-Blue tonal primary
    + Dusty Coral/Rose accent for skipped suffix & early-exit pruning cut.
    """
    FP = get_figure_palette("steel_coral")
    b = DrawioBuilder("ex2-format-v12", "v12 Reference: 1x2 Worked Format & Retrieval Example (Strict 2-Hue)", 860, 298)

    # ---------------- PANEL (a): Left (x=8..424, y=8..264) ----------------
    b.add_titled_group(
        8, 8, 416, 256,
        "Bit-Progressive Layout &amp; Early-Exit Pruning",
        cid="grp_fmt", header_fill=FP["pri_mid"], header_color=FP["pri_dk"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24, title_size=11.3,
        title_align="left", icon="quant_bits", icon_accent="blue", icon_size=15.5,
    )
    b.add_memory_strip(
        20, 40, 392, 46,
        segments=[
            ("Epoch", 2.0, FP["slate_bg"]),
            ("Scale", 1.8, FP["pri_lt"]),
            (f"Hot Prefix S{svg_sub('0')} (1B)", 4.6, FP["pri_mid"]),
            (f"Cold Suffix S{svg_sub('1+')} (3B)", 5.6, FP["acc_lt"]),
        ],
        ticks=[(0.0, "0B"), (0.27, "16B"), (0.60, "64B"), (1.0, "128B")],
        font_size=10.0, cid="strip_wire",
    )
    b.add_curly_brace(126, 88, 129, 9, direction="down", stroke=FP["pri_dk"])
    b.add_text(126, 97, 129, 16, f"<b style='color:{FP['pri_dk']};'>SRAM Hot Path</b>", font_size=9.8)
    b.add_curly_brace(257, 88, 155, 9, direction="down", stroke=FP["acc_dk"])
    b.add_text(257, 97, 155, 16, f"<b style='color:{FP['acc_dk']};'>Skipped 94.2%</b>", font_size=9.8)

    b.add_dashed_group(20, 120, 392, 134, title="Warp-Coalesced Bit-Plane Pruning", title_size=10.2, fill=FP["stone_lt"], stroke=FP["rule_dk"])
    c_mat = b.add_matrix_grid(
        30, 146, 174, 96, rows=4, cols=8, cut_after_col=3,
        cell_colors={(r, c): (FP["pri_mid"] if c < 2 else FP["pri_lt"]) for r in range(4) for c in range(4)},
        cid="mat_lanes",
    )
    c_cut = b.add_icon_card(
        228, 148, 174, 42, "Early-Exit Gate", "Bound &gt; Top-k Cut",
        icon="scissors", icon_accent="red", icon_size=20.0, icon_well=False,
        fill=FP["white"], stroke=FP["alt_dk"], title_color=FP["alt_dk"],
        title_size=10.8, subtitle_size=9.6, cid="c_cut",
    )
    c_ver = b.add_accent_callout(
        228, 198, 174, 42,
        f"<b style='color:{FP['pri_dk']};'>Exact Top-k</b><br/><span style='font-size:9.6px;'>0% Drop · 3.8× BW</span>",
        accent_color=FP["pri"], fill=FP["pri_lt"], font_size=10.6,
        icon="shield", icon_accent="blue", icon_size=20.0, cid="c_ver",
    )
    b.add_edge(c_mat, c_cut, exit_xy=(1.0, 0.25), entry_xy=(0.0, 0.50), stroke=FP["alt"], stroke_width=1.4)
    b.add_edge(c_mat, c_ver, exit_xy=(1.0, 0.76), entry_xy=(0.0, 0.50), stroke=FP["pri_dk"], stroke_width=1.4)

    b.add_subcaption(8, 270, 416, "(a) Cacheline-aligned bit-progressive layout &amp; warp pruning", font_size=11.0)

    # ---------------- PANEL (b): Right (x=436..852, y=8..264) ----------------
    b.add_titled_group(
        436, 8, 416, 256,
        "Hybrid Graph Retrieval &amp; Multi-Model Routing",
        cid="grp_ret", header_fill=FP["slate_bg"], header_color=FP["ink"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24, title_size=11.3,
        title_align="left", icon="hnsw_graph", icon_accent="blue", icon_size=15.5,
    )
    c_in = b.add_icon_tile(
        444, 58, 68, 70,
        "<b>Query q</b><br/><span style='font-size:9.2px;color:#4A525E;'>+ Filter φ</span>",
        icon="vector_embed", icon_accent="blue", icon_size=30.0, font_size=10.2, cid="act_qvec",
    )
    b.add_dashed_group(526, 40, 138, 92, title="HNSW + B+ Index", title_size=10.0, fill=FP["stone_lt"], stroke=FP["rule_dk"])
    c_g = b.add_graph_mini(536, 64, 118, 58, cid="g_hnsw")
    c_rte = b.add_icon_card(
        686, 64, 156, 54, "Adaptive Router", "SNR &amp; SLA Switch<br/>SQL / Small / LLM",
        icon="switch", icon_accent="coral", icon_size=21.0, icon_well=False,
        fill=FP["acc_lt"], stroke=FP["acc_dk"], title_color=FP["acc_dk"],
        title_size=10.8, subtitle_size=9.6, cid="c_rte",
    )
    c_llm = b.add_icon_card(
        448, 154, 192, 54, "Transformer Decode", "Paged KV + Speculative<br/>k* ≤ 25 Safe Batch",
        icon="transformer", icon_accent="blue", icon_size=21.0, icon_well=False,
        fill=FP["pri_mid"], stroke=FP["pri_dk"], title_color=FP["pri_dk"],
        title_size=10.8, subtitle_size=9.6, cid="c_llm",
    )
    c_lora = b.add_icon_card(
        654, 154, 188, 54, "LoRA + MoE Pool", "Merged Adapter Kernels<br/>Top-2 Sparse Experts",
        icon="lora_adapter", icon_accent="blue", icon_size=21.0, icon_well=False,
        fill=FP["pri_lt"], stroke=FP["pri_ln"], title_color=FP["pri_dk"],
        title_size=10.8, subtitle_size=9.6, cid="c_lora",
    )
    b.add_accent_callout(
        448, 218, 394, 36,
        f"<b style='color:{FP['ink']};'>SLA Invariant</b><br/>"
        f"<span style='font-size:9.8px;color:{FP['ink_sub']};'>Zero batch collapse · Pure-vector export</span>",
        accent_color=FP["pri"], fill=FP["stone_lt"], font_size=10.6,
        icon="gauge_perf", icon_accent="blue", icon_size=20.0, cid="c_sla",
    )

    b.add_edge(c_in, c_g, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.50), stroke=FP["stroke"], stroke_width=1.4)
    b.add_edge(c_g, c_rte, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.50), stroke=FP["acc_dk"], stroke_width=1.45)
    b.add_edge(
        c_rte, c_llm, exit_xy=(0.25, 1.0), entry_xy=(0.75, 0.0),
        waypoints=[(666, 138)], stroke=FP["pri_dk"], stroke_width=1.45,
        curved=True, edge_label="Dense", label_pos=0.22, label_offset=(12.0, 11.0),
        label_font_size=9.2, label_color=FP["pri_dk"],
    )
    b.add_edge(
        c_rte, c_lora, exit_xy=(0.68, 1.0), entry_xy=(0.58, 0.0),
        waypoints=[(780, 136)], stroke=FP["stroke"], stroke_width=1.45,
        curved=True, edge_label="MoE", label_pos=0.50, label_offset=(20.0, 0.0),
        label_font_size=9.2, label_color=FP["ink"],
    )

    b.add_subcaption(436, 270, 416, "(b) Hybrid graph retrieval, adaptive router &amp; neural backends", font_size=11.0)
    return b


def build_ex3_multimodal_platform_arch() -> DrawioBuilder:
    """
    Reference Architecture Example 3 (860 x 308 px, v12 strict 2-Hue `teal_amber`):
    Demonstrates the alternative `teal_amber` 2-Hue preset (Sage-Teal primary tonal ladder
    + single Muted Ochre accent for Adaptive Query Execution & GPU pod + ~80% neutral canvas)
    with full Anti-Box-itis grammar — ALL 13 v12 audit gates PASS!
    """
    FP = get_figure_palette("teal_amber")
    b = DrawioBuilder("ex3-multimodal-v12", "v12 Showcase: Multimodal Cloud Analytics & Streaming Platform (Strict 2-Hue)", 860, 308)

    # ==================== STAGE 1: Data & Storage Layer (x=10..208) ====================
    b.add_split_stage(
        10, 14, 198, 220, title="", split_ratio=0.49, orientation="horizontal",
        dashed_divider=True, fill=FP["white"], stroke=FP["stroke"], stroke_width=1.25,
        arc_size=12, cid="st_data",
    )
    b.add_icon_tile(
        18, 24, 68, 88, label="Structured",
        icon="table_grid", icon_accent="slate", icon_size=34.0, label_pos="top",
        fill=FP["white"], stroke=FP["rule_dk"], stroke_width=1.05, arc_size=10,
        font_size=10.0, bold=True, cid="t_struct",
    )
    b.add_icon_tile(
        92, 24, 108, 88, label="Multimodal",
        icons=[("audio_note", "teal"), ("image_frame", "amber"), ("video_cam", "slate")],
        icon_size=26.0, icon_gap=5.0, label_pos="top",
        fill=FP["white"], stroke=FP["rule_dk"], stroke_width=1.05, arc_size=10,
        font_size=10.0, bold=True, cid="t_multi",
    )
    b.add_icon_tile(
        14, 130, 62, 96, label="Lake<br/>Table",
        icon="table_analytics", icon_accent="slate", icon_size=34.0, label_pos="bottom",
        fill="none", stroke="none", font_size=9.8, cid="t_lake",
    )
    b.add_icon_tile(
        78, 130, 62, 96, label="Object<br/>Store",
        icon="cloud_upload", icon_accent="teal", icon_size=34.0, label_pos="bottom",
        fill="none", stroke="none", font_size=9.8, cid="t_oss",
    )
    t_cat = b.add_icon_tile(
        142, 130, 62, 96, label="Data<br/>Catalog",
        icon="catalog_list", icon_accent="teal", icon_size=34.0, label_pos="bottom",
        fill="none", stroke="none", font_size=9.8, cid="t_cat",
    )

    # Bold Stage Block Arrow #1
    b.add_block_arrow(
        213, 88, 28, 28, direction="right",
        fill=FP["slate_dk"], stroke=FP["ink"], stroke_width=1.2, cid="ba_1",
    )

    # ==================== STAGE 2: User Interface (x=247..355) ====================
    b.add_split_stage(
        247, 14, 108, 220, title="User Interface", orientation="none",
        fill=FP["stone_lt"], stroke=FP["rule_dk"], stroke_width=1.2, arc_size=14,
        title_pos="top", title_size=10.4, cid="st_ui",
    )
    b.add_rect(
        257, 48, 88, 44,
        "<b>DataFrame</b><br/><span style='font-size:9.3px;'>pandas API</span>",
        fill=FP["white"], stroke=FP["rule_dk"], stroke_width=1.1, arc_size=5,
        font_size=10.2, font_color=FP["ink"], cid="ui_df",
    )
    b.add_rect(
        257, 108, 88, 44,
        "<b>Python UDF</b><br/><span style='font-size:9.3px;'>Custom Ops</span>",
        fill=FP["pri_lt"], stroke=FP["pri_dk"], stroke_width=1.1, arc_size=5,
        font_size=10.2, font_color=FP["pri_dk"], cid="ui_udf",
    )
    b.add_rect(
        257, 168, 88, 44,
        "<b>AI Function</b><br/><span style='font-size:9.3px;'>LLM / Vision</span>",
        fill=FP["acc_lt"], stroke=FP["acc_dk"], stroke_width=1.1, arc_size=5,
        font_size=10.2, font_color=FP["acc_dk"], cid="ui_ai",
    )

    # Bold Stage Block Arrow #2
    b.add_block_arrow(
        361, 88, 28, 28, direction="right",
        fill=FP["slate_dk"], stroke=FP["ink"], stroke_width=1.2, cid="ba_2",
    )

    # ==================== STAGE 3: Planner & Adaptive Execution (x=395..597) ====================
    b.add_split_stage(
        395, 14, 202, 220, title="", orientation="none",
        fill=FP["white"], stroke=FP["stroke"], stroke_width=1.25, arc_size=12, cid="st_plan",
    )
    b.add_zone(
        405, 24, 182, 110, title="", fill=FP["stone_lt"], stroke=FP["rule_dk"],
        stroke_width=1.0, dashed=False, arc_size=4, cid="z_planner",
    )
    b.add_text(
        405, 27, 182, 18, "<b>Query Planner</b>",
        font_size=10.4, font_color=FP["ink"], align="center", valign="middle", cid="t_qplan",
    )
    b.add_icon(411, 61, 30, 30, "db_search", accent="teal", cid="ico_dbs", role="decor")
    p_log = b.add_rect(
        445, 56, 62, 42, "<b>Logical<br/>Plan</b>",
        fill=FP["white"], stroke=FP["rule_dk"], stroke_width=1.1, arc_size=6,
        font_size=10.0, font_color=FP["ink"], cid="p_log",
    )
    p_phy = b.add_rect(
        521, 56, 60, 42, "<b>Physical<br/>Plan</b>",
        fill=FP["pri_lt"], stroke=FP["pri_dk"], stroke_width=1.1, arc_size=6,
        font_size=10.0, font_color=FP["pri_dk"], cid="p_phy",
    )
    b.add_edge(p_log, p_phy, stroke=FP["stroke"], stroke_width=1.35)

    # Straddling Bridge Banner (single focal warm ochre accent!)
    br_aqe = b.add_bridge_banner(
        419, 121, 154, 26, "Adaptive Query Execution",
        fill=FP["white"], stroke=FP["acc_dk"], stroke_width=1.35, arc_size=4,
        font_size=10.2, font_color=FP["acc_dk"], cid="br_aqe",
    )

    b.add_rect(
        405, 164, 88, 46, "<b>Intermediate<br/>Data</b>",
        fill=FP["slate_lt"], stroke=FP["rule_dk"], stroke_width=1.1, arc_size=6,
        font_size=10.0, font_color=FP["ink"], cid="p_idm",
    )
    b.add_rect(
        499, 164, 88, 46, "<b>Task<br/>Dispatch</b>",
        fill=FP["slate_lt"], stroke=FP["rule_dk"], stroke_width=1.1, arc_size=6,
        font_size=10.0, font_color=FP["ink"], cid="p_dsp",
    )

    # Bold Stage Block Arrow #3
    b.add_block_arrow(
        606, 72, 28, 28, direction="right",
        fill=FP["slate_dk"], stroke=FP["ink"], stroke_width=1.2, cid="ba_3",
    )

    # ==================== STAGE 4: 3-Layer Stacked Worker Container (x=642..850) ====================
    s4 = b.add_stacked_container(
        642, 14, 208, 220, title="Distributed Engine (×N)", layers=3, offset=5.0,
        fill=FP["white"], back_fill=FP["white"], stroke=FP["stroke"], back_stroke=FP["rule_dk"],
        stroke_width=1.25, arc_size=10, title_pos="top", title_size=10.2, cid="st_eng",
    )
    w_cpu = b.add_icon_tile(
        650, 62, 54, 76, label="CPU<br/>Pod",
        icon="container_cube", icon_accent="teal", icon_size=30.0, label_pos="bottom",
        fill=FP["pri_lt"], stroke=FP["pri_dk"], stroke_width=1.1, arc_size=6,
        font_size=9.6, bold=True, font_color=FP["pri_dk"], cid="w_cpu",
    )
    q_rec = b.add_slot_queue(
        714, 88, 40, 24, slots=2,
        slot_colors=[FP["pri_mid"], FP["pri_mid"]], slot_strokes=[FP["pri_dk"], FP["pri_dk"]],
        label="<i>Q</i><sub>rec</sub>", label_pos="top_right", label_offset=(2.0, 0.0),
        font_size=9.6, cid="q_rec",
    )
    w_gpu = b.add_icon_tile(
        764, 62, 54, 76, label="GPU<br/>Pod",
        icon="container_cube", icon_accent="amber", icon_size=30.0, label_pos="bottom",
        fill=FP["acc_lt"], stroke=FP["acc_dk"], stroke_width=1.1, arc_size=6,
        font_size=9.6, bold=True, font_color=FP["acc_dk"], cid="w_gpu",
    )
    b.add_ellipsis(829, 100, dot_r=1.8, gap=4.6, color=FP["ink"], cid="dots_eng")

    r_shm = b.add_rect(
        660, 182, 152, 38,
        "<b>Tensor Pool</b><br/><span style='font-size:9.2px;'>/dev/shm Zero-Copy</span>",
        fill=FP["pri_mid"], stroke=FP["pri_dk"], stroke_width=1.1, arc_size=6,
        font_size=10.0, font_color=FP["pri_dk"], cid="r_shm",
    )

    b.add_edge(w_cpu, q_rec, stroke=FP["stroke"], stroke_width=1.35)
    b.add_edge(q_rec, w_gpu, stroke=FP["stroke"], stroke_width=1.35)
    b.add_edge(
        q_rec, w_cpu, exit_xy=(0.35, 0.0), entry_xy=(0.5, 0.0),
        waypoints=[(728, 49), (677, 49)], stroke=FP["acc_dk"], stroke_width=1.3, dashed=True, cid="e_bp",
    )
    b.add_edge(w_cpu, r_shm, exit_xy=(0.5, 1.0), entry_xy=(0.112, 0.0), stroke=FP["stroke"], stroke_width=1.3)
    b.add_edge(r_shm, w_gpu, exit_xy=(0.862, 0.0), entry_xy=(0.5, 1.0), stroke=FP["stroke"], stroke_width=1.3)

    b.add_callout_label((730, 111), (712, 150), "handles", italic=True, font_size=9.4, text_w=46.0, cid="cl_handles")
    b.add_callout_label((744, 182), (758, 158), "data", italic=True, font_size=9.4, text_w=34.0, cid="cl_data")

    b.add_edge(
        br_aqe, s4, exit_xy=(1.0, 0.50), entry_xy=(0.0, 0.524),
        stroke=FP["acc_dk"], stroke_width=1.35, dashed=True,
        start_arrow="block", end_arrow="block",
        edge_label="Runtime<br/>Stats", label_pos=0.68, label_offset=(0.0, 18.0),
        label_font_size=9.4, label_color=FP["ink_sub"], cid="e_stats",
    )

    # ==================== BOTTOM CORRIDOR: Curved Metadata Loop + Legend ====================
    b.add_edge(
        t_cat, br_aqe, exit_xy=(0.50, 1.0), entry_xy=(0.0, 0.50),
        waypoints=[(188, 268), (294, 282), (366, 258), (382, 166), (400, 134)],
        stroke=FP["pri_dk"], stroke_width=1.4, dashed=True, curved=True,
        edge_label="Catalog Metadata", label_pos=0.33, label_offset=(0.0, -11.0),
        label_font_size=9.6, label_color=FP["pri_dk"], cid="e_cat_fb",
    )

    ly = 278
    b.add_free_edge((470, ly), (502, ly), stroke=FP["stroke"], stroke_width=1.4, role="decor", cid="leg_a1")
    b.add_text(505, ly - 8, 66, 16, "Data Flow", font_size=9.6, font_color=FP["ink"], align="left", role="decor")
    b.add_free_edge((582, ly), (614, ly), stroke=FP["pri_dk"], stroke_width=1.4, dashed=True, role="decor", cid="leg_a2")
    b.add_text(617, ly - 8, 96, 16, "Metadata / Stats", font_size=9.6, font_color=FP["ink"], align="left", role="decor")
    b.add_free_edge((724, ly), (756, ly), stroke=FP["acc_dk"], stroke_width=1.4, dashed=True, role="decor", cid="leg_a3")
    b.add_text(759, ly - 8, 86, 16, "Backpressure", font_size=9.6, font_color=FP["ink"], align="left", role="decor")

    return b


def build_ex4_protocol_and_memory_map() -> DrawioBuilder:
    """
    Reference v12 Mechanism Showcase 4 (860 x 336 px, strict 2-Hue `steel_coral`):
      (a) 4-lifeline Live-Migration & 2PC Protocol (Steel-Blue data stream + Coral WAL/migration span)
      (b) Virtual->Physical slot rails + trapezoidal zoom lens + bitfield wire strip + hop budget
    """
    FP = get_figure_palette("steel_coral")
    b = DrawioBuilder("ex4-protocol-mem-v12", "v12 Showcase: Protocol Lifelines, Slot Map & Wire Header Zoom (Strict 2-Hue)", 860, 336)

    # ---------------- PANEL (a): Left (x=10..438, y=10..302) ----------------
    b.add_titled_group(
        10, 10, 428, 292, "Live-Migration &amp; Replicated Commit Protocol (§4)",
        cid="grp_proto", header_fill=FP["pri_mid"], header_color=FP["pri_dk"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24.0, title_size=10.6,
        title_align="left", icon="live_migrate", icon_accent="blue", icon_size=15.5,
    )
    b.add_sequence_diagram(
        18, 42, 412, 224,
        actors=[
            ("Router", "slate", "switch"),
            ("Sched", "slate", "scheduler"),
            ("Src", "coral", "server_node"),
            ("Dst", "blue", "gpu_card"),
        ],
        messages=[
            {"src": 0, "dst": 1, "y": 0.08, "label": "Route Req", "step": "1", "stroke": FP["stroke"], "label_pos": 0.58},
            {"src": 1, "dst": 2, "y": 0.24, "label": "Pin Epoch", "step": "2", "stroke": FP["stroke"], "label_pos": 0.58},
            {"src": 2, "dst": 2, "y": 0.37, "label": "Flush<br/>WAL", "self_loop": True, "loop_w": 16.0, "stroke": FP["acc_dk"], "label_offset": (4.0, 0.0)},
            {"src": 2, "dst": 3, "y": 0.58, "y_end": 0.67, "label": "Stream KV", "step": "3", "stroke": FP["pri_dk"], "stroke_width": 2.3, "label_pos": 0.58, "label_offset": (4.0, -13.0), "label_bg": None},
            {"src": 3, "dst": 1, "y": 0.79, "label": "Commit Ack", "step": "4", "dashed": True, "stroke": FP["pri_dk"], "label_pos": 0.54},
            {"src": 1, "dst": 0, "y": 0.93, "label": "Switch Route", "step": "5", "dashed": True, "stroke": FP["stroke"], "label_pos": 0.54},
        ],
        activations=[
            (1, 0.06, 0.28, FP["slate_lt"], FP["stroke"]),
            (2, 0.22, 0.64, FP["acc_lt"], FP["acc_dk"]),
            (3, 0.58, 0.84, FP["pri_lt"], FP["pri_dk"]),
        ],
        spans=[
            {"y0": 0.24, "y1": 0.79, "side": "right", "label": "2PC /<br/>Migrate", "stroke": FP["acc_dk"], "dashed": True},
        ],
        time_axis=True, actor_h=27.0, actor_w=72.0, span_right_w=62.0,
        font_size=9.8, msg_font_size=9.2, cid="seq_mig",
    )
    b.add_legend(
        22, 276,
        [
            ("solid", FP["stroke"], "Control RPC"),
            ("heavy", FP["pri_dk"], "KV Data Stream"),
            ("dashed", FP["acc_dk"], "WAL / Migrate"),
        ],
        gap=16.0, font_size=9.4, cid="leg_proto",
    )
    b.add_subcaption(10, 308, 428, "(a) Multi-party RPC lifelines, slanted KV stream &amp; migration span", font_size=10.6)

    # ---------------- PANEL (b): Right (x=448..850, y=10..302) ----------------
    b.add_titled_group(
        448, 10, 402, 292, "Virtual→Physical Slab Map &amp; Wire Header (§5)",
        cid="grp_mem", header_fill=FP["slate_bg"], header_color=FP["ink"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24.0, title_size=10.6,
        title_align="left", icon="page_table", icon_accent="blue", icon_size=15.5,
    )
    _, v_slots = b.add_slot_rail(
        458, 42, 322, 30, slots=["V0", "V1", "V2", "V3"],
        title="Virtual", title_pos="left",
        fills=[FP["pri_mid"], FP["pri_lt"], FP["acc_lt"], FP["stone_lt"]],
        strokes=[FP["pri_dk"], FP["pri_ln"], FP["acc_dk"], FP["rule_dk"]],
        dimmed_indices=[3], font_size=9.8, title_size=9.8, cid="rail_virt",
    )
    _, p_slots = b.add_slot_rail(
        458, 108, 322, 30, slots=["P0", "P1", "P2", "P3"],
        title="Phys.", title_pos="left",
        fills=[FP["pri_lt"], FP["stone_lt"], FP["pri_mid"], FP["acc_lt"]],
        strokes=[FP["pri_ln"], FP["rule_dk"], FP["pri_dk"], FP["acc_dk"]],
        dimmed_indices=[1], font_size=9.8, title_size=9.8, cid="rail_phys",
    )
    b.add_mapping_links(
        v_slots, p_slots,
        [
            (0, 2, FP["pri_dk"], False, ""),
            (1, 0, FP["stroke"], False, ""),
            (2, 3, FP["acc_dk"], True, ""),
        ],
        direction="vertical", stroke_width=1.35, cid_prefix="map_vp",
    )
    b.add_status_badge(842, 57, kind="check", r=6.5, label="Hit", accent="blue", align_x="right", font_size=9.2, cid="sb_hit")
    b.add_status_badge(842, 123, kind="cross", r=6.5, label="Free", accent="red", align_x="right", font_size=9.2, cid="sb_free")

    # Trapezoidal zoom-in rays magnifying physical slab P2 into the 10-byte wire header + payload strip
    b.add_zoom_callout(
        p_slots[2], (462, 173, 376, 68), style="trapezoid",
        fill=FP["pri_lt"], fill_opacity=0.45, stroke=FP["pri_dk"], direction="down", cid="zm_slab",
    )
    b.add_memory_strip(
        462, 174, 376, 68,
        segments=[
            ("L", 0.65, FP["acc_mid"]),
            ("H", 0.75, FP["acc_lt"]),
            ("Size (28b)", 2.25, FP["pri_mid"]),
            ("RevPtr (48b)", 2.55, FP["pri_lt"]),
            ("Payload Data...", 3.20, FP["slate_lt"]),
        ],
        top_pins=[(0, "1b", FP["acc_dk"]), (1, "2b", FP["acc_dk"])],
        pointers=[(3, 4, "bottom", "offset ptr", True, FP["pri_dk"])],
        tag_colors=[FP["acc"], FP["acc_ln"], FP["pri"], FP["pri_ln"], FP["slate"]],
        wavy_end=True, font_size=9.6, cid="mstrip_hdr",
    )
    b.add_dimension_bar(
        466, 248,
        [(74, "4ns Port", FP["stroke"]), (66, "2ns Arb", FP["pri_dk"]), (168, "19ns CXL.mem", FP["acc_dk"])],
        total_label="= 25ns", font_size=9.4, cid="dim_cxl",
    )
    b.add_phase_strip(
        458, 279, 384,
        [(0.16, "(I)", "Map Page"), (0.50, "(II)", "Decode Hdr"), (0.85, "(III)", "Hop Budget")],
        h=18.0, font_size=9.2, cid="pstrip_mem",
    )
    b.add_subcaption(448, 308, 402, "(b) Virtual→physical map, zoom header &amp; CXL hop latency", font_size=10.6)
    return b


def build_ex5_timeline_and_code_dag() -> DrawioBuilder:
    """
    Reference v12 Mechanism Showcase 5 (860 x 336 px, strict 2-Hue `steel_coral`):
      (a) Vertical Baseline-vs-Ours Contrast Pair (neutral baseline + coral stall vs. blue tonal chunked prefill)
      (b) Declarative SQL/AI code snippet -> sharded Radix/Operator DAG + 3-state Slot Lifecycle FSM
    """
    FP = get_figure_palette("steel_coral")
    b = DrawioBuilder("ex5-timeline-dag-v12", "v12 Showcase: Scheduling Contrast Gantt & Code-to-Sharded DAG (Strict 2-Hue)", 860, 336)

    # ---------------- PANEL (a): Left (x=10..428, y=10..302) ----------------
    panels = b.add_contrast_pair(
        10, 10, 418, 292,
        left_title="Baseline: Unchunked FCFS",
        right_title="Ours: Chunked Prefill (§3.2)",
        orientation="vertical", gap=28.0, bridge_label="Chunk Prefill",
        left_status=("cross", "TBT Stalled"), right_status=("check", "No Stalls"),
        left_accent="slate", right_accent="blue", header_h=24.0, title_size=10.4,
        cid="cp_sched",
    )
    p0, p1 = panels[0], panels[1]
    b.add_timeline_lanes(
        float(p0["x"]), float(p0["y"]), float(p0["w"]) - 50.0, float(p0["h"]),
        lanes=[{
            "label": "Batch",
            "blocks": [
                {"t0": 0.0, "t1": 2.0, "text": "A<sub>d</sub>,B<sub>d</sub>", "fill": FP["pri_lt"], "stroke": FP["pri_dk"]},
                {"t0": 2.0, "t1": 6.4, "text": "C<sub>p</sub> (Long Prefill)", "fill": FP["slate_bg"], "stroke": FP["stroke"]},
                {"t0": 6.4, "t1": 8.2, "text": "Stall", "fill": FP["alt_lt"], "stroke": FP["alt_dk"], "kind": "bubble", "hatch": "red"},
                {"t0": 8.2, "t1": 10.0, "text": "A<sub>d</sub>", "fill": FP["pri_lt"], "stroke": FP["pri_dk"], "kind": "chevron"},
            ],
        }],
        t_max=10.0, label_w=42.0, show_axis=True, axis_label="Time",
        events=[{"t": 2.0, "label": "C arrives", "pos": "top", "color": FP["alt_dk"]}],
        spans=[{"t0": 2.0, "t1": 8.2, "pos": "bottom", "label": "Stalled TBT", "stroke": FP["alt_dk"]}],
        block_font_size=9.8, font_size=9.8, cid="tl_fcfs",
    )
    b.add_curly_brace(
        float(p0["x"]) + float(p0["w"]) - 46.0, float(p0["y"]) + 18.0, 9.0, 34.0,
        direction="right", stroke=FP["alt_dk"], label="TBT↑", label_w=36.0,
        label_font_size=9.2, label_bold=True, cid="br_tbt_bad",
    )
    b.add_timeline_lanes(
        float(p1["x"]), float(p1["y"]), float(p1["w"]) - 50.0, float(p1["h"]),
        lanes=[{
            "label": "Batch",
            "blocks": [
                {"t0": 0.0, "t1": 1.8, "text": "A<sub>d</sub>,B<sub>d</sub>", "fill": FP["pri_lt"], "stroke": FP["pri_dk"]},
                {"t0": 1.8, "t1": 4.2, "text": "C<sub>p1</sub>+A<sub>d</sub>", "fill": FP["pri_mid"], "stroke": FP["pri_dk"]},
                {"t0": 4.2, "t1": 6.6, "text": "C<sub>p2</sub>+A<sub>d</sub>", "fill": FP["pri_mid"], "stroke": FP["pri_dk"]},
                {"t0": 6.6, "t1": 8.8, "text": "A<sub>d</sub>,C<sub>d</sub>", "fill": FP["pri_ln"], "stroke": FP["pri_dk"], "kind": "chevron"},
            ],
        }],
        t_max=10.0, label_w=42.0, show_axis=True, axis_label="Time",
        events=[{"t": 1.8, "label": "C arrives", "pos": "top", "color": FP["pri_dk"]}],
        spans=[{"t0": 1.8, "t1": 4.2, "pos": "bottom", "label": "Smooth TBT", "stroke": FP["pri_dk"]}],
        block_font_size=9.8, font_size=9.8, cid="tl_chunk",
    )
    b.add_curly_brace(
        float(p1["x"]) + float(p1["w"]) - 46.0, float(p1["y"]) + 18.0, 9.0, 34.0,
        direction="right", stroke=FP["pri_dk"], label="SLA✓", label_w=36.0,
        label_font_size=9.2, label_bold=True, cid="br_tbt_ok",
    )
    b.add_subcaption(10, 308, 418, "(a) Baseline-vs-Ours scheduling Gantt with bubbles &amp; TBT spans", font_size=10.6)

    # ---------------- PANEL (b): Right (x=440..850, y=10..302) ----------------
    b.add_titled_group(
        440, 10, 410, 292, "Annotated SQL → Sharded Radix DAG &amp; FSM (§4–§5)",
        cid="grp_codedag", header_fill=FP["pri_mid"], header_color=FP["pri_dk"],
        body_fill=FP["white"], stroke=FP["rule_dk"], header_h=24.0, title_size=10.6,
        title_align="left", icon="radix_tree", icon_accent="blue", icon_size=15.5,
    )
    b.add_code_snippet(
        450, 40, 390, 84,
        lines=[
            "SELECT reg, AI_SUM(doc)",
            "FROM lake_docs",
            "WHERE yr >= 2025",
            "GROUP BY reg LIMIT 5;",
        ],
        language="sql", title="Declarative Multimodal Query", line_numbers=True,
        highlight_lines=[0, 2],
        annotations=[(0, "Radix Reuse (§4)", "blue"), (2, "Bit-Filter (§3)", "slate")],
        annotation_w=112.0, accent="blue", font_size=9.6, title_size=9.6, cid="code_sql",
    )

    b.add_dashed_group(
        450, 134, 224, 158, title="Sharded Radix / Op DAG", title_size=9.8,
        fill=FP["stone_lt"], stroke=FP["rule_dk"], cid="grp_dag",
    )
    b.add_tree_dag(
        458, 158, 208, 126,
        nodes=[
            {"id": "top", "nx": 0.50, "ny": 0.0,  "label": "Merge (G0, G1)", "shape": "split", "w": 112, "h": 25, "fills": (FP["pri_lt"], FP["pri_mid"])},
            {"id": "hit", "nx": 0.0,  "ny": 0.50, "label": "Prefix Hit", "state": "hit", "w": 74, "h": 24},
            {"id": "new", "nx": 1.0,  "ny": 0.50, "label": "New Plan", "state": "new", "w": 74, "h": 24},
            {"id": "ev",  "nx": 0.50, "ny": 1.0,  "label": "LRU Evict", "state": "evicted", "w": 78, "h": 24},
        ],
        edges=[
            {"src": "top", "dst": "hit", "label": "hit",   "stroke": FP["pri_dk"], "exit_xy": (0.28, 1.0), "entry_xy": (0.50, 0.0), "label_offset": (-16.0, -2.0)},
            {"src": "top", "dst": "new", "label": "miss",  "stroke": FP["stroke"], "exit_xy": (0.72, 1.0), "entry_xy": (0.50, 0.0), "label_offset": (18.0, -2.0)},
            {"src": "hit", "dst": "ev",  "label": "stale", "stroke": FP["alt_dk"], "dashed": True, "exit_xy": (0.50, 1.0), "entry_xy": (0.30, 0.0), "label_offset": (-20.0, 2.0)},
        ],
        font_size=9.8, edge_font_size=9.0, cid="dag_radix",
    )

    b.add_dashed_group(
        684, 134, 156, 158, title="Slot Lifecycle FSM", title_size=9.8,
        fill=FP["stone_lt"], stroke=FP["rule_dk"], cid="grp_fsm",
    )
    b.add_state_machine(
        694, 158, 136, 126,
        states=[
            {"id": "idle", "nx": 0.58, "ny": 0.0,  "label": "Idle",  "kind": "initial",  "w": 56, "h": 24, "accent": "slate"},
            {"id": "busy", "nx": 0.58, "ny": 0.50, "label": "Busy",  "kind": "accept",   "r": 21, "accent": "blue"},
            {"id": "dead", "nx": 0.58, "ny": 1.0,  "label": "Evict", "kind": "terminal", "w": 56, "h": 22, "accent": "red"},
        ],
        transitions=[
            {"src": "idle", "dst": "busy", "label": "alloc", "curved": True, "bulge": -11.0, "exit_xy": (0.24, 1.0), "entry_xy": (0.24, 0.05), "stroke": FP["pri_dk"], "label_offset": (-20.0, -1.0)},
            {"src": "busy", "dst": "idle", "label": "done",  "curved": True, "bulge": -11.0, "exit_xy": (0.76, 0.05), "entry_xy": (0.76, 1.0), "stroke": FP["stroke"], "label_offset": (20.0, -1.0)},
            {"src": "busy", "dst": "dead", "label": "OOM",   "curved": False, "stroke": FP["alt_dk"], "dashed": True, "label_offset": (20.0, 0.0)},
        ],
        font_size=9.8, edge_font_size=9.0, cid="fsm_slot",
    )
    b.add_subcaption(440, 308, 410, "(b) Annotated SQL → sharded radix DAG &amp; lifecycle FSM", font_size=10.6)
    return b


def main() -> int:
    ex_dir = SKILL_DIR / "examples"
    ex_dir.mkdir(parents=True, exist_ok=True)

    specs = [
        ("icon_gallery", build_icon_gallery_diagram(), False),
        ("ex1_llm_serving_arch", build_ex1_llm_serving_arch(), True),
        ("ex2_query_format_pipeline", build_ex2_query_format_pipeline(), True),
        ("ex3_multimodal_platform_arch", build_ex3_multimodal_platform_arch(), True),
        ("ex4_protocol_and_memory_map", build_ex4_protocol_and_memory_map(), True),
        ("ex5_timeline_and_code_dag", build_ex5_timeline_and_code_dag(), True),
    ]
    for stem, builder, check_v12 in specs:
        xml_p = ex_dir / f"{stem}.drawio"
        png_p = ex_dir / f"{stem}.png"
        pdf_p = ex_dir / f"{stem}.pdf"
        xml_p.write_text(builder.to_xml_string(), encoding="utf-8")
        res = export_drawio(xml_p, png_path=png_p, pdf_path=pdf_p)
        aq = res["academic_quality"]
        print(
            f"[PASS] {stem:30s} | {res['width']}x{res['height']} | actors={aq['actor_count']:2d} "
            f"| hues={aq['distinct_hue_sectors']} {aq['hue_sectors']} "
            f"| rich={aq['rich_shape_count']:2d} box={aq['box_like_ratio']*100:2.0f}% "
            f"| med={aq['est_printed_font_pt']:4.2f}pt min={aq['min_printed_font_pt']:4.2f}pt "
            f"| words={aq['total_words']:3d} "
            f"| v12_warn=(hue={aq['hue_clutter_warning']},vivid={aq['vivid_color_warning']},"
            f"tiny={aq['tiny_font_warning']},bloat={aq['bloated_container_warning']},"
            f"box_mono={aq['box_monotony_warning']},code={aq['code_snippet_overload_warning']}) | pdf_img={res['pdf_images']}"
        )
        assert not aq["vivid_color_warning"], f"{stem} vivid warning: {aq['vivid_fills']} / {aq['vivid_strokes']}"
        assert not aq["subcaption_position_warning"], f"{stem} subcap warning"
        assert not aq["polygon_overuse_warning"], f"{stem} poly warning"
        assert not aq["box_monotony_warning"], f"{stem} box monotony: {aq}"
        assert not aq["code_snippet_overload_warning"], f"{stem} code overload: {aq['overloaded_code_snippets']}"
        if check_v12:
            assert not aq["hue_clutter_warning"], f"{stem} hue clutter ({aq['distinct_hue_sectors']}): {aq['hue_sector_details']}"
            assert not aq["complexity_warning"], f"{stem} complexity: {aq['actor_count']}"
            assert not aq["tiny_font_warning"], f"{stem} tiny font: {aq['est_printed_font_pt']} / {aq['min_printed_font_pt']}"
            assert not aq["bloated_container_warning"], f"{stem} bloated: {aq['bloated_containers']}"
            assert not aq["cramped_container_warning"], f"{stem} cramped: {aq['cramped_containers']}"
            assert not aq["verbose_box_warning"], f"{stem} verbose boxes: {aq['verbose_boxes']}"
            assert not aq["bullet_list_warning"], f"{stem} bullet boxes: {aq['bullet_boxes']}"
            assert not aq["text_overload_warning"], f"{stem} text overload: {aq['total_words']}"
        assert res["pdf_images"] == 0, f"{stem} raster image detected!"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
