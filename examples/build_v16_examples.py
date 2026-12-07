#!/usr/bin/env python3
"""
build_v16_examples.py — Generate & Audit the v16 Adaptive Framing Reference Showcase:

  examples/v16_adaptive_framing_showcase.{drawio,pdf,png}
    Flagship F3 Hybrid Framing systems architecture demonstrating authentic OSDI / SOSP /
    SIGMOD adaptive framing (`add_boundary_frame` + `add_borderless_zone` + `add_divider_line`):
      - Solid hairline (`F2`) physical GPU Device (`title_pos="top_outside"`)
      - Dashed (`F1`) logical Host DRAM Control Plane (`title_pos="top_border_pill"`)
      - Solid hairline (`F2`) physical NVMe Storage Node (`title_pos="top_left_inset"`)
      - Borderless internal sub-stages, orthogonal connectors, concrete 4 KiB byte strip,
        and addressable NVMe extent slot rails (`max_border_nesting_depth <= 2`,
        `framing_mode == "F3_hybrid_framed"`, `cartoon_score == 0`, 18/18 gates passing).
"""

from __future__ import annotations

import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from palette_themes import set_paper_theme  # noqa: E402
from drawio_toolkit import (  # noqa: E402
    DrawioBuilder,
    audit_paper_color_harmony,
    export_drawio,
    get_academic_print_style,
    recommend_typography,
    recommended_box_size,
)
from exp_plot_toolkit import audit_figure_density  # noqa: E402


def _add_card(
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
    icon_size: float = 19.0,
    fill: str = "#FFFFFF",
    stroke: str = "#1F2937",
    stroke_width: float = 0.85,
    title_size: float = 12.2,
    subtitle_size: float = 10.8,
    bold_title: bool = False,
    cid: str,
) -> str:
    """Sharp OSDI/SIGMOD academic-print module card with fine-line SVG icon."""
    t_html = f"<b>{title}</b>" if bold_title else title
    lbl = (
        f"{t_html}<br/>"
        f"<span style='font-weight:400;font-size:{subtitle_size:.1f}px;color:#374151;'>{subtitle}</span>"
    )
    lpad = icon_size + 11.0
    rw, rh = recommended_box_size(
        f"{title}\n{subtitle}",
        font_size=title_size,
        bold=bold_title,
        icon_w=icon_size + 6.0,
    )
    eff_w = max(w, float(rw))
    eff_h = max(h, float(rh))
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
    b._emit_vertex(cid, lbl, st, x, y, eff_w, eff_h, "1")
    b.add_icon(
        6.0,
        max(2.5, (eff_h - icon_size) / 2.0),
        icon_size,
        icon_size,
        icon,
        accent=icon_accent,
        cid=f"{cid}_ico",
        parent=cid,
        role="decor",
    )
    return cid


def _abs_x(b: DrawioBuilder, cid: str, frac: float = 0.5) -> float:
    x, _, w, _, par = b._cell_boxes[cid]
    while par and par != "1" and par in b._cell_boxes:
        px, _, _, _, par = b._cell_boxes[par]
        x += px
    return round(x + frac * w, 1)


def _abs_y(b: DrawioBuilder, cid: str, frac: float = 0.5) -> float:
    _, y, _, h, par = b._cell_boxes[cid]
    while par and par != "1" and par in b._cell_boxes:
        _, py, _, _, par = b._cell_boxes[par]
        y += py
    return round(y + frac * h, 1)


def build_v16_adaptive_framing_showcase() -> DrawioBuilder:
    set_paper_theme("morandi_sigmod")
    AP = get_academic_print_style("steel_coral")
    TY = recommend_typography(880.0, "sigconf_2col")
    T1, T2, T3, T4 = TY["tier1_px"], TY["tier2_px"], TY["tier3_px"], TY["tier4_px"]
    S = str(AP["stroke"])
    INK = str(AP["ink"])
    SW = float(AP["stroke_width"])
    EW = float(AP["edge_width"])
    ASZ = float(AP.get("edge_arrow_size", 4.5))

    b = DrawioBuilder(
        "v16-adaptive-framing",
        "F3 Hybrid Framing: Physical Nodes + Dashed Control Plane + Borderless Internals",
        896,
        382,
    )

    # =========================================================================
    # 1. LEFT PHYSICAL BOUNDARY (F2 Solid Hairline, top_outside label): GPU Node
    # =========================================================================
    b.add_boundary_frame(
        14, 30, 242, 272,
        title="GPU Device",
        subtitle="(P2P DMA Endpoint)",
        border_style="solid",
        title_pos="top_outside",
        fill=str(AP["wash_pri"]),
        stroke=S,
        stroke_width=0.95,
        arc_size=0,
        title_size=T1,
        subtitle_size=T4,
        icon="gpu_chip",
        icon_accent="blue",
        icon_size=15.0,
        cid="dom_gpu",
    )
    g_sel = _add_card(
        b, 28, 44, 214, 46,
        "Sparse Page Selector", "Quest / Top-K",
        icon="attention_matrix", icon_accent="blue", icon_size=19.0,
        fill=str(AP["white"]), stroke=S, stroke_width=SW,
        title_size=T2, subtitle_size=T3, bold_title=False, cid="g_sel",
    )
    b.add_divider_line(
        28, 102, 242, 102, dashed=True, color="#9CA3AF", stroke_width=0.75,
        label="Staging Plane", label_color="#4B5563", label_size=T4,
        label_bg=str(AP["wash_pri"]), cid="div_gpu",
    )
    g_hbm = _add_card(
        b, 28, 114, 214, 48,
        "Ping-Pong HBM Buffer", "Registered P2P Target",
        icon="hbm_stack", icon_accent="blue", icon_size=19.0,
        fill=str(AP["pri_mid"]), stroke=S, stroke_width=0.95,
        title_size=T2, subtitle_size=T3, bold_title=True, cid="g_hbm",
    )
    g_deq = _add_card(
        b, 28, 178, 214, 46,
        "Zero-Copy Unpack", "Bit-Plane Gather",
        icon="bit_planes", icon_accent="blue", icon_size=19.0,
        fill=str(AP["white"]), stroke=S, stroke_width=SW,
        title_size=T2, subtitle_size=T3, bold_title=False, cid="g_deq",
    )
    g_sdpa = _add_card(
        b, 28, 240, 214, 46,
        "Exact SDPA Kernel", "RoPE + Causal Mask",
        icon="transformer_stack", icon_accent="blue", icon_size=19.0,
        fill=str(AP["white"]), stroke=S, stroke_width=SW,
        title_size=T2, subtitle_size=T3, bold_title=False, cid="g_sdpa",
    )
    b.add_edge(g_hbm, g_deq, (0.5, 1.0), (0.5, 0.0), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False, cid="e_g_hd")
    b.add_edge(g_deq, g_sdpa, (0.5, 1.0), (0.5, 0.0), stroke=S, stroke_width=EW, end_size=ASZ, rounded=False, cid="e_g_ds")

    # =========================================================================
    # 2. CENTER LOGICAL BOUNDARY (F1 Dashed, top_border_pill): Host Control Plane
    # =========================================================================
    b.add_boundary_frame(
        282, 30, 304, 272,
        title="Host Control Plane",
        subtitle="(Bounded DRAM)",
        border_style="dashed",
        title_pos="top_border_pill",
        fill=str(AP["wash_neutral"]),
        stroke="#64748B",
        stroke_width=0.9,
        arc_size=0,
        title_size=T1,
        subtitle_size=T4,
        pill_fill="#FFFFFF",
        icon="page_pool",
        icon_accent="slate",
        icon_size=14.0,
        cid="dom_host",
    )
    # Borderless internal group inside Host Control Plane (zero nested borders -> F3 Hybrid!)
    b.add_borderless_zone(
        294, 48, 280, 114,
        title="", fill=str(AP["white"]), accent_bar="none", arc_size=0, cid="hz_ctrl",
    )
    h_idx = _add_card(
        b, 300, 54, 152, 46,
        "Versioned LPET", "CoW Map",
        icon="bplus_tree", icon_accent="blue", icon_size=19.0,
        fill=str(AP["pri_lt"]), stroke=S, stroke_width=SW,
        title_size=T2, subtitle_size=T3, bold_title=False, cid="h_idx",
    )
    h_roi = _add_card(
        b, 300, 108, 152, 46,
        "Cost & Hazard", "ROI Filter",
        icon="checkpoint_delta", icon_accent="blue", icon_size=19.0,
        fill=str(AP["white"]), stroke=S, stroke_width=SW,
        title_size=T2, subtitle_size=T3, bold_title=False, cid="h_roi",
    )
    h_qos = b.add_rect(
        470, 54, 98, 46,
        "3-Class QoS<br/><span style='font-weight:400;font-size:10.8px;color:#374151;'>C1 / C2 / C3</span>",
        fill=str(AP["acc_lt"]), stroke=S, stroke_width=SW, arc_size=0,
        font_size=T2, font_color=INK, cid="h_qos",
    )
    h_pace = b.add_rect(
        470, 108, 98, 46,
        "Write Pacer<br/><span style='font-weight:400;font-size:10.8px;color:#374151;'>Slack + Yield</span>",
        fill=str(AP["white"]), stroke=S, stroke_width=SW, arc_size=0,
        font_size=T2, font_color=INK, cid="h_pace",
    )

    b.add_divider_line(
        294, 170, 574, 170, dashed=True, color="#9CA3AF", stroke_width=0.75,
        label="Bounded Write Staging", label_color="#4B5563", label_size=T4,
        label_bg=str(AP["wash_neutral"]), cid="div_host",
    )
    h_comp = b.add_rect(
        294, 184, 280, 44,
        "Background C3 Compactor<br/><span style='font-weight:400;font-size:10.8px;color:#374151;'>Co-Activation Band Pack</span>",
        fill=str(AP["white"]), stroke=S, stroke_width=SW, arc_size=0,
        font_size=T2, font_color=INK, cid="h_comp",
    )
    h_quota, _ = b.add_slot_rail(
        294, 240, 280, 48,
        slots=["S0", "S1", "S2", "Free", "Free"],
        title="DRAM Staging Pool (Hard Quota)", title_pos="top",
        fills=[str(AP["acc_mid"]), str(AP["acc_mid"]), str(AP["acc_mid"]), str(AP["white"]), str(AP["white"])],
        strokes=[S] * 5, dimmed_indices=[3, 4],
        stroke_width=SW, font_size=T4, title_size=T3, cid="h_quota",
    )
    b.add_edge(h_roi, h_comp, (0.20, 1.0), (0.14, 0.0), stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False, cid="e_rc")

    # =========================================================================
    # 3. RIGHT PHYSICAL BOUNDARY (F2 Solid Hairline, top_left_inset): NVMe Storage
    # =========================================================================
    b.add_boundary_frame(
        612, 30, 254, 272,
        title="NVMe Storage",
        subtitle="(O_DIRECT)",
        border_style="solid",
        title_pos="top_left_inset",
        fill=str(AP["wash_acc"]),
        stroke=S,
        stroke_width=0.95,
        arc_size=0,
        title_size=T1,
        subtitle_size=T4,
        icon="nvme_ssd_stack",
        icon_accent="coral",
        icon_size=15.0,
        cid="dom_ssd",
    )
    s_l0, s_l0_slots = b.add_slot_rail(
        626, 62, 226, 44,
        slots=["P1", "P2", "P4", "P6"],
        title="L0 Base Append Pool (Cold Unchanged)", title_pos="top",
        fills=[str(AP["white"])] * 4, strokes=[S] * 4,
        dimmed_indices=[0, 1, 2, 3], stroke_width=SW, font_size=T3, title_size=T4, cid="s_l0",
    )
    s_l1, s_l1_slots = b.add_slot_rail(
        626, 114, 226, 44,
        slots=["P0", "P3", "P5", "P7"],
        title="L1 CoW Contiguous Super-Extents", title_pos="top",
        fills=[str(AP["pri_mid"])] * 4, strokes=[S] * 4,
        stroke_width=SW, font_size=T3, title_size=T4, cid="s_l1",
    )
    s_strip = b.add_memory_strip(
        626, 174, 226, 52,
        segments=[
            ("Tag", 0.9, str(AP["acc_mid"])),
            ("ExpB", 1.2, str(AP["acc_lt"])),
            ("ExpD", 1.7, str(AP["pri_mid"])),
            ("Mant", 1.9, str(AP["pri_lt"])),
            ("Hdr", 1.5, str(AP["slate_lt"])),
        ],
        ticks=[(0.0, "0B"), (0.38, "Delta"), (0.72, "Mant"), (1.0, "4KiB")],
        tag_colors=[str(AP["acc"]), str(AP["acc_ln"]), str(AP["pri"]), str(AP["pri_ln"]), str(AP["slate"])],
        wavy_end=True, stroke=S, font_size=T4, cid="s_strip",
    )
    s_q = b.add_rect(
        626, 240, 226, 46,
        "3-Class NVMe Queues<br/><span style='font-weight:400;font-size:10.4px;color:#374151;'>C1 Sync | C2 Pace | C3</span>",
        fill=str(AP["white"]), stroke=S, stroke_width=SW, arc_size=0,
        font_size=T2, font_color=INK, cid="s_q",
    )

    # =========================================================================
    # 4. CROSS-BOUNDARY ORTHOGONAL INTERCONNECTS
    # =========================================================================
    # Control Lookup: GPU Sparse Selector -> Host LPET
    b.add_edge(
        g_sel, h_idx, (1.0, 0.5), (0.0, 0.35),
        waypoints=[(270, _abs_y(b, g_sel, 0.5)), (270, _abs_y(b, h_idx, 0.35))],
        stroke=S, stroke_width=EW, dashed=True, end_size=ASZ, rounded=False, cid="e_sel_idx",
    )
    # C2/C3 Writes: Host Compactor -> NVMe L1 (routed cleanly at y=206 gap)
    b.add_edge(
        h_comp, s_l1_slots[0], (1.0, 0.35), (0.0, 0.5),
        waypoints=[(596, _abs_y(b, h_comp, 0.35)), (596, _abs_y(b, s_l1_slots[0], 0.5))],
        stroke=str(AP["acc_dk"]), stroke_width=1.4, end_size=ASZ, rounded=False, cid="e_comp_l1",
    )
    # C2 Staging Flush: Host Staging Pool -> NVMe L0
    b.add_edge(
        h_quota, s_l0_slots[0], (1.0, 0.35), (0.0, 0.5),
        waypoints=[(592, _abs_y(b, h_quota, 0.35)), (592, _abs_y(b, s_l0_slots[0], 0.5))],
        stroke=str(AP["acc_dk"]), stroke_width=1.35, end_size=ASZ, rounded=False, cid="e_q_l0",
    )
    # QoS Telemetry / Queue Rate Pacing: Host Write Pacer -> NVMe Queues
    b.add_edge(
        h_pace, s_q, (1.0, 0.5), (0.0, 0.5),
        waypoints=[(601, _abs_y(b, h_pace, 0.5)), (601, _abs_y(b, s_q, 0.5))],
        stroke=str(AP["acc_dk"]), stroke_width=EW, dashed=True, end_size=ASZ, rounded=False, cid="e_qos_sq",
    )
    # Zero-SM C1 P2P Read DMA: NVMe L1 CoW CSE -> GPU Ping-Pong HBM (routed outside dom_ssd & along y=314 bypass bus!)
    p2p_x0 = _abs_x(b, s_l1_slots[1], 0.5)
    b.add_edge(
        s_l1_slots[1], g_hbm, (0.5, 1.0), (1.0, 0.5),
        waypoints=[(p2p_x0, 166), (878, 166), (878, 314), (270, 314), (270, _abs_y(b, g_hbm, 0.5))],
        stroke=str(AP["pri_dk"]), stroke_width=1.8, end_size=ASZ, rounded=False, cid="e_p2p_dma",
    )

    # =========================================================================
    # 5. BOTTOM DIVIDER & INLINE LEGEND
    # =========================================================================
    b.add_divider_line(14, 326, 866, 326, dashed=False, color="#D1D5DB", stroke_width=0.75, cid="div_bot")
    b.add_legend(
        14, 333,
        [
            ("heavy", str(AP["pri_dk"]), "C1 Zero-SM P2P DMA"),
            ("solid", str(AP["acc_dk"]), "C2/C3 O_DIRECT Writes"),
            ("dashed", S, "LPET / QoS Control"),
            ("box", str(AP["white"]), "F2 Physical Boundary", S),
            ("dashed_box", str(AP["wash_neutral"]), "F1 Dashed Control", "#64748B"),
        ],
        gap=16.0, font_size=T4, cid="leg_v16",
    )
    b.add_subcaption(
        14, 358, 852,
        "F3 Hybrid Framing: Solid F2 hardware boundaries + dashed F1 control scope + borderless internals",
        font_size=TY["subcaption_px"], font_color=INK,
    )
    return b


def main() -> int:
    ex_dir = Path(__file__).resolve().parent
    stem = "v16_adaptive_framing_showcase"
    builder = build_v16_adaptive_framing_showcase()
    xml_p = ex_dir / f"{stem}.drawio"
    png_p = ex_dir / f"{stem}.png"
    pdf_p = ex_dir / f"{stem}.pdf"
    xml_p.write_text(builder.to_xml_string(), encoding="utf-8")

    res = export_drawio(xml_p, png_path=png_p, pdf_path=pdf_p, tight_crop_pdf=True, verify_pdf_pure_vector=True)
    aq = res["academic_quality"]
    dens = audit_figure_density(pdf_p)
    harmony = audit_paper_color_harmony([pdf_p], theme_name="morandi_sigmod")
    warn_flags = [k for k, v in aq.items() if k.endswith("_warning") and bool(v)]

    print(f"==================== {stem} ====================")
    print(f"Size         : {res['width']}x{res['height']} | pdf_images={res['pdf_images']}")
    print(f"Framing      : mode={aq.get('framing_mode')} | boundary_frames={aq.get('boundary_frame_count')} | max_depth={aq.get('max_border_nesting_depth')}")
    print(f"Cartoon      : score={aq.get('cartoon_score')} | triggers={aq.get('cartoon_triggers')}")
    print(f"Goldilocks   : status={aq.get('fg_goldilocks_status')} | fg_cov={aq.get('canvas_fg_coverage')} | dead={aq.get('worst_container_dead_rect')}")
    print(f"Crowding     : crowded={aq.get('crowded_cell_count')} severe={aq.get('severe_crowded_count')} | {aq.get('crowded_cells')}")
    print(f"Typography   : tiers={aq.get('distinct_font_tiers')} spread={aq.get('font_hierarchy_spread_pt')}pt")
    print(f"Density      : {dens['status']} | warnings={dens.get('warnings')}")
    print(f"Harmony      : {harmony}")
    print(f"Active Warns : {warn_flags}")

    assert res["pdf_images"] == 0, "Raster /Image XObject detected!"
    assert not warn_flags, f"Failed Draw.io gates: {warn_flags} | {aq}"
    assert aq.get("cartoon_score", 99) == 0, f"Cartoon score != 0: {aq.get('cartoon_triggers')}"
    assert aq.get("framing_mode") == "F3_hybrid_framed", f"Expected F3_hybrid_framed, got {aq.get('framing_mode')}"
    assert aq.get("fg_goldilocks_status") == "goldilocks", f"Expected goldilocks, got {aq.get('fg_goldilocks_status')}"
    assert dens["status"] == "PASS", f"Density failed: {dens}"
    assert not harmony.get("contrast_shock_warning"), f"Harmony failed: {harmony}"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
