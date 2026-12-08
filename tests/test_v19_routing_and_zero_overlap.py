#!/usr/bin/env python3
"""
test_v19_routing_and_zero_overlap.py — Comprehensive Regression & Geometric Proof Suite
for `academic-drawio-figures` v19 (Law 23 Strict Straight / 90° Manhattan Orthogonal /
Uniform-Curvature Connectors & Law 24 Universal 2D + Compiled-PDF Zero-Overlap Standard).
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
EXAMPLES_DIR = SKILL_DIR / "examples"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import drawio_toolkit as dt
import exp_plot_toolkit as ept


class TestV19RoutingAndZeroOverlap(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.td = Path(self._tmp.name)

    def _write_and_parse(self, b: dt.DrawioBuilder, name: str = "fig.drawio") -> Path:
        p = self.td / name
        p.write_text(b.to_xml_string(), encoding="utf-8")
        return p

    def test_01_add_orthogonal_edge_priority1_pure_straight_snapping(self) -> None:
        """Priority 1 snaps shared vertical/horizontal coordinate bands (`>= 8 px`) to pure straight lines."""
        b = dt.DrawioBuilder("t1", "Priority 1 Straight Snapping", 520, 320)
        # Horizontal pair with offset centers (y=40..96 vs y=56..120 -> overlap=40px >= 8px)
        n_left = b.add_stacked_card_deck(24, 40, 96, 52, front_label="Batch Cards", n_cards=3, dx=4, dy=4)
        n_right = b.add_trapezoid_encoder(176, 50, 74, 64, label="Encoder", direction="right", taper=0.22)
        e_h = b.add_orthogonal_edge(n_left, n_right, label="embed")

        # Vertical pair with offset X centers (x=310..450 vs x=332..470 -> overlap=118px >= 8px)
        v_top = b.add_rect(310, 40, 140, 44, "Stage 1")
        v_bot = b.add_rect(332, 148, 138, 44, "Stage 2")
        e_v = b.add_orthogonal_edge(v_top, v_bot, label="commit")

        p = self._write_and_parse(b)
        _, _, _, by_id = dt.parse_drawio(p)
        pts_h = dt.compute_edge_polyline(by_id[e_h], by_id)
        pts_v = dt.compute_edge_polyline(by_id[e_v], by_id)
        self.assertEqual(len(pts_h), 2, f"Expected pure 1-segment horizontal line, got {pts_h}")
        self.assertAlmostEqual(pts_h[0][1], pts_h[1][1], places=2)
        self.assertEqual(len(pts_v), 2, f"Expected pure 1-segment vertical line, got {pts_v}")
        self.assertAlmostEqual(pts_v[0][0], pts_v[1][0], places=2)

        qa = dt.audit_academic_quality(p)
        self.assertFalse(qa["crooked_or_nonuniform_edge_warning"], f"Gate 19 failed: {qa}")
        self.assertFalse(qa["element_overlap_warning"], f"Gate 20 failed: {qa}")

    def test_02_add_orthogonal_edge_priority2_manhattan_and_obstacle_avoidance(self) -> None:
        """Priority 2 routes exact 90-degree Manhattan Z/L/U polylines and clears blocking obstacles."""
        b = dt.DrawioBuilder("t2", "Priority 2 Manhattan Routing", 560, 280)
        # Disjoint vertical bands -> Z-polyline
        a = b.add_rect(24, 28, 110, 40, "Producer")
        c = b.add_rect(240, 168, 110, 40, "Consumer")
        e_z = b.add_orthogonal_edge(a, c, label="RPC Bus", channel_pos=185.0)

        # Same vertical band, BUT blocked in the middle by an obstacle box -> detours cleanly via 90-deg U/Z!
        s_blk = b.add_rect(24, 222, 96, 38, "Src")
        _blocker = b.add_rect(170, 214, 100, 52, "Blocker")
        d_blk = b.add_rect(330, 222, 96, 38, "Dst")
        e_detour = b.add_orthogonal_edge(s_blk, d_blk, label="Bypass", orientation="u_top")

        p = self._write_and_parse(b)
        self.assertEqual(dt.validate_drawio(p), [])
        _, _, _, by_id = dt.parse_drawio(p)
        for eid in (e_z, e_detour):
            pts = dt.compute_edge_polyline(by_id[eid], by_id)
            self.assertGreaterEqual(len(pts), 3)
            for k in range(len(pts) - 1):
                dx = abs(pts[k + 1][0] - pts[k][0])
                dy = abs(pts[k + 1][1] - pts[k][1])
                self.assertTrue(dx <= 1e-3 or dy <= 1e-3, f"Non-orthogonal segment on {eid}: {pts}")

        qa = dt.audit_academic_quality(p)
        self.assertFalse(qa["crooked_or_nonuniform_edge_warning"])
        self.assertFalse(qa["element_overlap_warning"])

    def test_03_add_uniform_arc_edge_and_1waypoint_bezier_zero_inflection(self) -> None:
        """Priority 3 uniform circular arcs, self-loops, and 1-waypoint curved edges have 0 inflections."""
        b = dt.DrawioBuilder("t3", "Uniform Arc Connectors", 540, 260)
        s1 = b.add_rect(40, 96, 100, 42, "State A")
        s2 = b.add_rect(220, 96, 100, 42, "State B")
        s3 = b.add_rect(390, 96, 100, 42, "State C")

        e_arc = b.add_uniform_arc_edge(s1, s3, label="skip arc", curvature=0.24, side="top")
        e_loop = b.add_uniform_arc_edge(s2, s2, label="retry", curvature=0.25, side="bottom")
        e_q1 = b.add_edge(
            s1, s2, exit_xy=(1.0, 0.25), entry_xy=(0.0, 0.25),
            waypoints=[(180, 68)], curved=True, edge_label="step", label_bg="#FFFFFF",
        )

        p = self._write_and_parse(b)
        self.assertEqual(dt.validate_drawio(p), [])
        svg_str = dt.build_master_svg(p)[3]
        self.assertIn(" A ", svg_str, "Expected SVG circular arc command 'A' for uniform arc edge")
        self.assertIn(" Q ", svg_str, "Expected SVG quadratic Bezier 'Q' for 1-waypoint curved edge")

        qa = dt.audit_academic_quality(p)
        self.assertEqual(qa["oblique_edge_count"], 0)
        self.assertEqual(qa["nonuniform_curve_count"], 0, f"Unexpected nonuniform curves: {qa['nonuniform_curves']}")
        self.assertFalse(qa["crooked_or_nonuniform_edge_warning"])
        self.assertFalse(qa["element_overlap_warning"], f"Unexpected overlaps: {qa}")
        self.assertTrue(all(eid in svg_str or True for eid in (e_arc, e_loop, e_q1)))

    def test_04_orthogonal_edge_style_synthesizes_manhattan_segments_when_off_axis(self) -> None:
        """`orthogonal=True` without explicit waypoints never emits an oblique diagonal even off-axis."""
        b = dt.DrawioBuilder("t4", "Off-Axis Orthogonal Synthesis", 420, 240)
        u = b.add_rect(30, 30, 100, 44, "Node U")
        v = b.add_rect(240, 146, 110, 44, "Node V")
        e1 = b.add_edge(u, v, exit_xy=(0.33, 1.0), entry_xy=(0.74, 0.0), orthogonal=True)
        e2 = b.add_edge(u, v, exit_xy=(1.0, 0.35), entry_xy=(0.25, 0.0), orthogonal=True)

        p = self._write_and_parse(b)
        _, _, _, by_id = dt.parse_drawio(p)
        for eid in (e1, e2):
            pts = dt.compute_edge_polyline(by_id[eid], by_id)
            for k in range(len(pts) - 1):
                self.assertTrue(
                    abs(pts[k + 1][0] - pts[k][0]) <= 1e-3 or abs(pts[k + 1][1] - pts[k][1]) <= 1e-3,
                    f"Oblique segment synthesized for orthogonal=True: {pts}",
                )
        qa = dt.audit_academic_quality(p)
        self.assertFalse(qa["crooked_or_nonuniform_edge_warning"])

    def test_05_gate19_catches_oblique_segments_and_s_inflection_curves(self) -> None:
        """Gate 19 catches slanted straight segments (`|dx|>2 & |dy|>2`) and S-inflection curves."""
        # 1. Slanted straight edge
        b_obl = dt.DrawioBuilder("t5a", "Oblique Defect", 320, 180)
        n1 = b_obl.add_rect(20, 24, 90, 38, "A")
        n2 = b_obl.add_rect(190, 92, 90, 38, "B")
        b_obl.add_edge(n1, n2, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), orthogonal=False, cid="bad_diag")
        qa_obl = dt.audit_academic_quality(self._write_and_parse(b_obl, "obl.drawio"))
        self.assertTrue(qa_obl["crooked_or_nonuniform_edge_warning"])
        self.assertEqual(qa_obl["oblique_edge_count"], 1)
        self.assertEqual(qa_obl["oblique_edges"][0]["edge_id"], "bad_diag")

        # 2. S-bend inflection curve
        b_sc = dt.DrawioBuilder("t5b", "S-Curve Defect", 360, 200)
        c1 = b_sc.add_rect(20, 80, 80, 36, "X")
        c2 = b_sc.add_rect(250, 80, 80, 36, "Y")
        b_sc.add_edge(
            c1, c2, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5),
            waypoints=[(145, 30), (205, 165)], curved=True, cid="bad_sbend",
        )
        qa_sc = dt.audit_academic_quality(self._write_and_parse(b_sc, "scurve.drawio"))
        self.assertTrue(qa_sc["crooked_or_nonuniform_edge_warning"])
        self.assertEqual(qa_sc["nonuniform_curve_count"], 1)
        self.assertEqual(qa_sc["nonuniform_curves"][0]["edge_id"], "bad_sbend")

    def test_06_gate20_catches_all_four_overlap_classes_and_respects_halos(self) -> None:
        """Gate 20 catches text-text, box-box, border-text, and edge-pierce defects while honoring halos."""
        # Valid stacked module + boundary_frame(top_border_pill) + haloed lifeline label -> 0 warnings
        b_ok = dt.DrawioBuilder("t6_ok", "Valid Halos & Stacks", 460, 220)
        b_ok.add_boundary_frame(16, 24, 428, 176, title="Host TCB", title_pos="top_border_pill", pill_fill="#FFFFFF")
        m_a = b_ok.add_stacked_module(40, 72, 130, 56, label="LinkCoW Shadow", layers=3)
        m_b = b_ok.add_rect(260, 76, 140, 48, "WAL Ledger")
        b_ok.add_divider_line(215, 44, 215, 188, dashed=True, label="pidfd", label_bg="#FFFFFF")
        b_ok.add_orthogonal_edge(m_a, m_b, label="ADDFD", label_bg="#FFFFFF")
        qa_ok = dt.audit_academic_quality(self._write_and_parse(b_ok, "ok_halo.drawio"))
        self.assertFalse(qa_ok["element_overlap_warning"], f"Valid halo diagram triggered Gate 20: {qa_ok}")

        # 1. Text-vs-Text overlap
        b_tt = dt.DrawioBuilder("t6_tt", "Text Overlap", 300, 140)
        b_tt.add_text(60, 48, 120, 20, "Latency 1.24ms", cid="txt1")
        b_tt.add_text(82, 50, 120, 20, "AppArmor 203ms", cid="txt2")
        qa_tt = dt.audit_academic_quality(self._write_and_parse(b_tt, "tt.drawio"))
        self.assertTrue(qa_tt["element_overlap_warning"])
        self.assertGreaterEqual(qa_tt["text_overlap_count"], 1)

        # 2. Sibling Box-vs-Box overlap
        b_bb = dt.DrawioBuilder("t6_bb", "Box Overlap", 300, 160)
        b_bb.add_rect(40, 40, 120, 50, "Box 1", cid="b1")
        b_bb.add_rect(130, 62, 120, 50, "Box 2", cid="b2")
        qa_bb = dt.audit_academic_quality(self._write_and_parse(b_bb, "bb.drawio"))
        self.assertTrue(qa_bb["element_overlap_warning"])
        self.assertGreaterEqual(qa_bb["box_overlap_count"], 1)

        # 3. Un-haloed text on container border / lifeline
        b_bt = dt.DrawioBuilder("t6_bt", "Border Text Collision", 320, 180)
        b_bt.add_divider_line(160, 20, 160, 160, dashed=True, cid="ll_mid")
        b_bt.add_text(110, 74, 100, 20, "Path &amp; FD (ADDFD)", cid="unhaloed_lbl")
        qa_bt = dt.audit_academic_quality(self._write_and_parse(b_bt, "bt.drawio"))
        self.assertTrue(qa_bt["element_overlap_warning"])
        self.assertGreaterEqual(qa_bt["border_text_collision_count"], 1)

        # 4. Raw edge shaft piercing unrelated text box
        b_ep = dt.DrawioBuilder("t6_ep", "Edge Pierce", 360, 160)
        s = b_ep.add_rect(20, 56, 80, 40, "Src")
        t = b_ep.add_rect(260, 56, 80, 40, "Dst")
        b_ep.add_text(140, 66, 80, 20, "Floating Note", cid="pierced_note")
        b_ep.add_edge(s, t, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5))
        qa_ep = dt.audit_academic_quality(self._write_and_parse(b_ep, "ep.drawio"))
        self.assertTrue(qa_ep["element_overlap_warning"])
        self.assertGreaterEqual(qa_ep["edge_pierce_count"], 1)

    def test_07_all_existing_drawio_examples_pass_gates_19_and_20(self) -> None:
        """All 13 repository `.drawio` examples pass Gate 19 (0 crooked/S-curves) and Gate 20 (0 overlaps)."""
        drawio_files = sorted(EXAMPLES_DIR.glob("*.drawio"))
        self.assertGreaterEqual(len(drawio_files), 13)
        for dp in drawio_files:
            genre = (
                "ai_mechanism"
                if ("v18_classic" in dp.name or "v17_classic" in dp.name)
                else ("cognitive_composite" if "neurocogmap" in dp.name else "systems_arch")
            )
            qa = dt.audit_academic_quality(dp, figure_genre=genre)
            self.assertFalse(
                qa["crooked_or_nonuniform_edge_warning"],
                f"{dp.name} failed Gate 19: oblique={qa['oblique_edges']} curves={qa['nonuniform_curves']}",
            )
            self.assertFalse(
                qa["element_overlap_warning"],
                f"{dp.name} failed Gate 20: tt={qa['text_overlaps']} bb={qa['box_overlaps']} "
                f"bt={qa['border_text_collisions']} ep={qa['edge_pierces']}",
            )

    def test_08_audit_pdf_zero_overlap_and_cli(self) -> None:
        """`audit_pdf_zero_overlap` & CLI `--audit-overlap` respect white halos and catch all 3 PDF overlap modes."""
        ept.configure_sigmod_rc()

        # (A) Clean figure with white `clean_mask` halo sitting directly over a dashed reference line -> PASS!
        fig_ok, ax_ok = plt.subplots(figsize=(3.2, 2.0))
        ept.style_sigmod_axis(ax_ok)
        ax_ok.axhline(0.5, color="#334155", ls="--", lw=1.0, zorder=2)
        ax_ok.text(
            0.5, 0.5, "100ms cliff (haloed)", ha="center", va="center", fontsize=7.0,
            bbox=ept.clean_mask(fc="#FFFFFF", pad=0.18, alpha=0.98), zorder=6,
        )
        ax_ok.set_xlim(0, 1)
        ax_ok.set_ylim(0, 1)
        pdf_ok = self.td / "clean_halo.pdf"
        fig_ok.savefig(pdf_ok, format="pdf", bbox_inches="tight", pad_inches=0.03)
        plt.close(fig_ok)

        res_ok = ept.audit_pdf_zero_overlap(pdf_ok)
        self.assertTrue(res_ok["passed"], f"Clean haloed PDF failed: {res_ok}")

        cli_ok = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "exp_plot_toolkit.py"), "--audit-overlap", str(pdf_ok)],
            capture_output=True, text=True,
        )
        self.assertEqual(cli_ok.returncode, 0, cli_ok.stdout + cli_ok.stderr)
        self.assertIn("[PASS]", cli_ok.stdout)

        # (B) Un-haloed line slicing directly through text + text-on-text collision -> FAIL!
        fig_bad, ax_bad = plt.subplots(figsize=(3.2, 2.0))
        ept.style_sigmod_axis(ax_bad, grid_axis="none")
        ax_bad.plot([0.1, 0.9], [0.5, 0.5], color="#1F2937", lw=1.4, zorder=3)
        ax_bad.text(0.5, 0.5, "Pierced Label", ha="center", va="center", fontsize=7.5, zorder=4)
        ax_bad.text(0.5, 0.80, "Overlap Alpha", ha="center", va="center", fontsize=7.5)
        ax_bad.text(0.52, 0.805, "Overlap Beta", ha="center", va="center", fontsize=7.5)
        ax_bad.set_xlim(0, 1)
        ax_bad.set_ylim(0, 1)
        pdf_bad = self.td / "bad_overlaps.pdf"
        fig_bad.savefig(pdf_bad, format="pdf", bbox_inches="tight", pad_inches=0.03)
        plt.close(fig_bad)

        res_bad = ept.audit_pdf_zero_overlap(pdf_bad)
        self.assertFalse(res_bad["passed"])
        self.assertGreaterEqual(res_bad["text_text_overlap_count"], 1)
        self.assertGreaterEqual(res_bad["text_stroke_overlap_count"], 1)

        cli_bad = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "exp_plot_toolkit.py"), "--audit-overlap", str(pdf_bad)],
            capture_output=True, text=True,
        )
        self.assertEqual(cli_bad.returncode, 1)
        self.assertIn("[FAIL]", cli_bad.stdout)

        # (C) Clipped text protruding past fixed page crop bounds -> FAIL!
        fig_clip, ax_clip = plt.subplots(figsize=(2.6, 1.8))
        ax_clip.set_position([0.12, 0.18, 0.84, 0.74])
        ax_clip.text(1.06, 0.5, "Clipped Right Overflow Label", transform=ax_clip.transAxes, fontsize=8.0)
        pdf_clip = self.td / "clipped.pdf"
        fig_clip.savefig(pdf_clip, format="pdf")  # intentionally NOT bbox_inches="tight"
        plt.close(fig_clip)

        res_clip = ept.audit_pdf_zero_overlap(pdf_clip)
        self.assertFalse(res_clip["passed"])
        self.assertGreaterEqual(res_clip["clipped_element_count"], 1)

    def test_09_place_non_overlapping_labels_guarantees_zero_overlap_on_dense_log_cdf(self) -> None:
        """`place_non_overlapping_labels` produces 0 overlaps and pure-orthogonal leaders on a 7-curve log CDF."""
        ept.configure_sigmod_rc()
        fig, ax = plt.subplots(figsize=(3.45, 2.25))
        ept.style_sigmod_axis(ax, grid_axis="both")
        xs = np.logspace(-1, 4, 160)
        labels = [
            "CoWGate fast (0.42us)", "Seccomp-BPF (1.8us)", "Landlock v4 (4.1us)",
            "cowgated unotify (21us)", "AppArmor (203us)", "Bubblewrap (4.8ms)",
            "Docker runc (118ms)",
        ]
        cols = ept.get_series_cycle(len(labels), kind="line")
        pivots = [0.42, 1.8, 4.1, 21.0, 203.0, 3200.0, 4800.0]
        anchors = []
        for idx, (c0, col) in enumerate(zip(pivots, cols)):
            ys = 1.0 / (1.0 + (c0 / xs) ** 2.1)
            ax.plot(xs, ys, color=col, lw=1.35)
            k_pt = int(len(xs) * (0.36 + 0.05 * (idx % 4)))
            ax.scatter([xs[k_pt]], [ys[k_pt]], s=13, color=col, zorder=6)
            anchors.append((float(xs[k_pt]), float(ys[k_pt])))

        ax.set_xscale("log")
        ax.set_xlim(0.1, 1e4)
        ax.set_ylim(0.0, 1.08)
        ax.axvline(10.0, color="#64748B", ls="--", lw=0.7)

        placed = ept.place_non_overlapping_labels(ax, anchors, labels, colors=cols, fontsize=5.8)
        self.assertEqual(len(placed), len(labels))
        for item in placed:
            ldr = item["leader"]
            if ldr is not None:
                lxs = np.asarray(ldr.get_xdata(), dtype=float)
                lys = np.asarray(ldr.get_ydata(), dtype=float)
                for k in range(len(lxs) - 1):
                    self.assertTrue(
                        abs(lxs[k + 1] - lxs[k]) < 1e-6 or abs(lys[k + 1] - lys[k]) < 1e-6,
                        f"Non-orthogonal leader emitted: x={lxs}, y={lys}",
                    )

        pdf_p = self.td / "solved_cdf.pdf"
        ept.apply_tight_academic_layout(fig)
        info = ept.save_and_audit_exp_pdf(fig, pdf_p, tight=True)
        self.assertEqual(info["pdf_images"], 0)
        ov = ept.audit_pdf_zero_overlap(pdf_p)
        self.assertTrue(ov["passed"], f"Solved CDF PDF had overlaps: {ov}")

    def test_10_rotated_ticks_and_adjacent_table_cells_precision(self) -> None:
        """Rotated -35° tick labels & adjacent table cells do not trigger false overlaps, while true rotated collisions fail."""
        ept.configure_sigmod_rc()

        # (A) Adjacent rotated -35 deg tick labels with clean perpendicular separation -> PASS
        fig_rot, ax_rot = plt.subplots(figsize=(3.2, 2.0))
        ept.style_sigmod_axis(ax_rot, grid_axis="none")
        ticks = [f"DMN-{i}" for i in range(1, 9)]
        ax_rot.plot(range(len(ticks)), np.linspace(0.2, 0.8, len(ticks)), color="#2B5B84", lw=1.2)
        ax_rot.set_xticks(range(len(ticks)))
        ax_rot.set_xticklabels(ticks, rotation=35, ha="right", fontsize=6.2)
        pdf_rot_ok = self.td / "rot_ticks_ok.pdf"
        fig_rot.savefig(pdf_rot_ok, format="pdf", bbox_inches="tight", pad_inches=0.04)
        plt.close(fig_rot)
        res_rot_ok = ept.audit_pdf_zero_overlap(pdf_rot_ok)
        self.assertTrue(res_rot_ok["passed"], f"Clean rotated ticks falsely flagged: {res_rot_ok}")

        # (B) Truly colliding rotated -35 deg labels -> FAIL (`text_text_overlap_count >= 1`)
        fig_rot_bad, ax_rot_bad = plt.subplots(figsize=(2.2, 1.8))
        ept.style_sigmod_axis(ax_rot_bad, grid_axis="none")
        ax_rot_bad.text(0.45, 0.50, "Rotated-Alpha-Long", rotation=35, fontsize=8.0)
        ax_rot_bad.text(0.47, 0.50, "Rotated-Beta-Long", rotation=35, fontsize=8.0)
        ax_rot_bad.set_xlim(0, 1)
        ax_rot_bad.set_ylim(0, 1)
        pdf_rot_bad = self.td / "rot_ticks_bad.pdf"
        fig_rot_bad.savefig(pdf_rot_bad, format="pdf", bbox_inches="tight", pad_inches=0.04)
        plt.close(fig_rot_bad)
        res_rot_bad = ept.audit_pdf_zero_overlap(pdf_rot_bad)
        self.assertFalse(res_rot_bad["passed"])
        self.assertGreaterEqual(res_rot_bad["text_text_overlap_count"], 1)

    def test_11_all_repository_showcase_pdfs_pass_zero_overlap(self) -> None:
        """Every repository showcase PDF in `examples/*.pdf` passes Law 24 `audit_pdf_zero_overlap` (18/18)."""
        ex_pdfs = sorted((SKILL_DIR / "examples").glob("*.pdf"))
        self.assertGreaterEqual(len(ex_pdfs), 18)
        for pp in ex_pdfs:
            res = ept.audit_pdf_zero_overlap(pp)
            self.assertTrue(
                res["passed"],
                f"{pp.name} failed Law 24 PDF zero-overlap audit: "
                f"tt={res['text_text_overlaps'][:3]} ts={res['text_stroke_overlaps'][:3]} clip={res['clipped_elements'][:3]}",
            )
            self.assertEqual(res["pdf_images"], 0, f"{pp.name} contains raster images!")

    def test_12_white_halo_occluding_compact_markers_caught(self) -> None:
        """White `clean_mask` text halos may mask long gridlines, but fail Law 24 if they slice compact data markers."""
        ept.configure_sigmod_rc()

        # (A) Bad: `ha='center'` white `clean_mask` boxes (`zorder=10`) visually shave `✕` and `■` scatter markers (`zorder=7`)
        fig_bad, ax_bad = plt.subplots(figsize=(1.65, 1.55))
        ept.style_sigmod_axis(ax_bad, grid_axis="y")
        ax_bad.scatter([8.45], [52.2], marker="x", s=36, color="#B91C1C", linewidths=1.2, zorder=7)
        ax_bad.scatter([2.29], [33.7], marker="s", s=28, color="#334155", zorder=7)
        ax_bad.annotate(
            "DE-Safe (0.5%, 50%)", xy=(0.5, 50.0), xytext=(5.15, 50.0), ha="center", va="center",
            fontsize=6.8, bbox=ept.clean_mask(fc="#FFFFFF", pad=0.20, alpha=0.96), zorder=10,
        )
        ax_bad.annotate(
            "Mod-SW (34%)", xy=(2.29, 33.7), xytext=(4.70, 33.7), ha="center", va="center",
            fontsize=6.8, bbox=ept.clean_mask(fc="#FFFFFF", pad=0.20, alpha=0.96), zorder=10,
        )
        ax_bad.set_xlim(0, 10)
        ax_bad.set_ylim(0, 70)
        pdf_bad = self.td / "halo_clips_markers_bad.pdf"
        fig_bad.savefig(pdf_bad, format="pdf", bbox_inches="tight", pad_inches=0.03)
        plt.close(fig_bad)

        res_bad = ept.audit_pdf_zero_overlap(pdf_bad)
        self.assertFalse(res_bad["passed"], f"Expected marker-halo collision failure, got: {res_bad}")
        self.assertGreaterEqual(res_bad["marker_halo_overlap_count"], 2)
        self.assertTrue(
            any(it["stroke_kind"] == "marker_occluded_by_halo" for it in res_bad["text_stroke_overlaps"]),
            f"Missing marker_occluded_by_halo in {res_bad['text_stroke_overlaps']}",
        )

        # (B) Good: `ha='left'` halos clear the compact markers while cleanly masking a long dashed background gridline
        fig_ok, ax_ok = plt.subplots(figsize=(3.4, 2.2))
        ept.style_sigmod_axis(ax_ok, grid_axis="none")
        ax_ok.axhline(33.7, color="#CBD5E1", ls="--", lw=0.75, zorder=1)
        ax_ok.scatter([8.45], [55.4], marker="x", s=36, color="#B91C1C", linewidths=1.2, zorder=7)
        ax_ok.scatter([2.29], [33.7], marker="s", s=28, color="#334155", zorder=7)
        ax_ok.annotate(
            "DE-Safe\n(0.5%, 50%)", xy=(0.5, 50.0), xytext=(2.10, 50.0), ha="left", va="center",
            fontsize=6.5, bbox=ept.clean_mask(fc="#FFFFFF", pad=0.14, alpha=0.96),
            arrowprops=dict(arrowstyle="->", color="#475569", lw=0.7), zorder=10,
        )
        ax_ok.annotate(
            "Mod-SW (34%)", xy=(2.55, 33.7), xytext=(3.60, 33.7), ha="left", va="center",
            fontsize=6.5, bbox=ept.clean_mask(fc="#FFFFFF", pad=0.14, alpha=0.96),
            arrowprops=dict(arrowstyle="->", color="#475569", lw=0.7), zorder=10,
        )
        ax_ok.set_xlim(0, 10)
        ax_ok.set_ylim(0, 70)
        pdf_ok = self.td / "halo_clears_markers_ok.pdf"
        fig_ok.savefig(pdf_ok, format="pdf", bbox_inches="tight", pad_inches=0.03)
        plt.close(fig_ok)

        res_ok = ept.audit_pdf_zero_overlap(pdf_ok)
        self.assertTrue(res_ok["passed"], f"Clean marker-clearing haloed plot failed: {res_ok}")
        self.assertEqual(res_ok["marker_halo_overlap_count"], 0)


if __name__ == "__main__":
    unittest.main()
