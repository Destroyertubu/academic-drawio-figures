#!/usr/bin/env python3
"""
test_v20_drawio_policy.py — Comprehensive Unit & Integration Test Suite for Workstream B
(`drawio_toolkit.py` v20):
  1. Unified `asset_policy` (`"hybrid_publication"` | `"vector_only"`) & `strict_pure_vector`
     backward compatibility + `DrawioBuilder.add_asset_image` (pure-stdlib PNG/JPEG/SVG header
     dimension & effective print DPI inspection, hard empirical-evidence provenance gate,
     manifest & XML metadata, structural vector enforcement).
  2. Three-tier `layered_audit` (`scientific_correctness`, `readability_and_integrity`,
     `style_and_composition`) + semantics-aware oblique edge routing (`edge_semantics`).
  3. De-gamified `craft_tier` / `primitive_inventory` / `explanatory_readiness` for
     `complexity="auxiliary"` diagrams.
  4. DiagramEval + PaperBanana-Interact `audit_semantic_graph` (MoE fork/merge + active/inactive
     experts, feedback loops, dangling/reversed edges, multi-turn `preserve_relations`).
"""

from __future__ import annotations

import base64
import inspect
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zlib

sys.dont_write_bytecode = True

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = SKILL_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import drawio_toolkit as dt


def _make_stdlib_png(width: int, height: int, rgb: tuple[int, int, int] = (58, 110, 165)) -> bytes:
    """Create a valid RGB PNG byte stream using 100% Python stdlib (`struct` + `zlib`)."""
    def _chunk(tag: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    row = b"\x00" + bytes(rgb) * width
    idat = zlib.compress(row * height, level=6)
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


def _make_minimal_jpeg_header_stream(width: int, height: int) -> bytes:
    """Build a minimal valid JPEG SOI + APP0 + SOF0 + SOS + EOI header stream for stdlib SOF dimension tests."""
    soi = b"\xff\xd8"
    app0_payload = b"JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    app0 = b"\xff\xe0" + struct.pack(">H", len(app0_payload) + 2) + app0_payload
    # SOF0 (0xFFC0): length=11, precision=8, height, width, n_components=1, comp_id=1, sampling=0x11, quant=0
    sof0_payload = struct.pack(">BHHBBBB", 8, height, width, 1, 1, 0x11, 0)
    sof0 = b"\xff\xc0" + struct.pack(">H", len(sof0_payload) + 2) + sof0_payload
    eoi = b"\xff\xd9"
    return soi + app0 + sof0 + eoi


class TestV20DrawioPolicy(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.td = Path(self._tmp.name)

    def _write_drawio(self, builder: dt.DrawioBuilder, name: str = "fig.drawio") -> Path:
        p = self.td / name
        p.write_text(builder.to_xml_string(), encoding="utf-8")
        return p

    # ------------------------------------------------------------------
    # 1. Unified `asset_policy` & `add_asset_image`
    # ------------------------------------------------------------------
    def test_01_asset_policy_defaults_backward_compat_and_validation(self) -> None:
        for fn in (
            dt.DrawioBuilder.__init__,
            dt.validate_drawio,
            dt.audit_academic_quality,
            dt.export_drawio,
        ):
            sig = inspect.signature(fn)
            self.assertIn("asset_policy", sig.parameters)
            self.assertEqual(sig.parameters["asset_policy"].default, "hybrid_publication")

        # Default is hybrid_publication
        b_def = dt.DrawioBuilder("d1", "Default Policy", 400, 240)
        self.assertEqual(b_def.asset_policy, "hybrid_publication")

        # strict_pure_vector=True maps to vector_only when asset_policy is not explicitly passed
        b_spv = dt.DrawioBuilder("d2", "Legacy Strict Vector", 400, 240, strict_pure_vector=True)
        self.assertEqual(b_spv.asset_policy, "vector_only")

        # Explicit asset_policy="hybrid_publication" overrides strict_pure_vector=True
        b_ovr = dt.DrawioBuilder(
            "d3", "Explicit Hybrid", 400, 240,
            asset_policy="hybrid_publication", strict_pure_vector=True,
        )
        self.assertEqual(b_ovr.asset_policy, "hybrid_publication")

        # Unknown policy raises ValueError across entrypoints
        with self.assertRaises(ValueError):
            dt.DrawioBuilder("bad", "Bad Policy", 300, 200, asset_policy="allow_anything")
        p_def = self._write_drawio(b_def)
        with self.assertRaises(ValueError):
            dt.validate_drawio(p_def, asset_policy="unknown_mode")
        with self.assertRaises(ValueError):
            dt.audit_academic_quality(p_def, asset_policy="unknown_mode")

    def test_02_add_asset_image_png_jpeg_svg_dpi_and_manifest(self) -> None:
        hi_png = self.td / "empirical_sample_360.png"
        hi_png.write_bytes(_make_stdlib_png(360, 270))
        lo_png = self.td / "low_res_64.png"
        lo_png.write_bytes(_make_stdlib_png(64, 48))
        hi_jpg = self.td / "microscopy_400.jpg"
        hi_jpg.write_bytes(_make_minimal_jpeg_header_stream(400, 300))
        vec_svg = self.td / " clean_icon.svg"
        vec_svg.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'
            '<circle cx="12" cy="12" r="9" fill="#EBF1F6" stroke="#1F2937" stroke-width="1.5"/></svg>',
            encoding="utf-8",
        )

        b = dt.DrawioBuilder("hybrid1", "Multimodal Hybrid Diagram", 540, 240)
        # 96x72 px box = 1.0 x 0.75 in -> 360x270 px gives exactly 360.0 DPI (>= 300)
        c_png = b.add_asset_image(
            "emp_cam", 24, 52, 96, 72, hi_png,
            role="empirical_evidence",
            source="val_set/sample_042.png",
            provenance="observed",
            target_dpi=300,
            semantic_check="real Grad-CAM overlay",
        )
        b.add_text(24, 128, 96, 18, "Input Sample", font_size=9.2, cid="emp_lbl")
        enc = b.add_rect(190, 62, 120, 52, "Vision Encoder", cid="enc_box")
        out = b.add_rect(380, 62, 120, 52, "Logit Head", cid="head_box")
        b.add_orthogonal_edge(c_png, enc, label="patches")
        b.add_orthogonal_edge(enc, out, label="cls")

        # Pure-vector SVG asset
        b.add_asset_image(
            "sym_svg", 232, 146, 36, 36, vec_svg,
            role="symbolic_illustration",
            source="local_svg",
            author="Author",
            license="CC BY 4.0",
            provenance="curated",
        )
        # JPEG asset: 400x300 in 96x72 box -> 400.0 DPI
        b.add_asset_image(
            "emp_jpg", 392, 134, 96, 72, hi_jpg,
            role="empirical_evidence",
            provenance="observed",
        )

        self.assertEqual(len(b.asset_manifest), 3)
        m_png = b.asset_manifest[0]
        self.assertEqual(m_png["cell_id"], "emp_cam")
        self.assertEqual(m_png["asset_format"], "png")
        self.assertEqual((m_png["pixel_width"], m_png["pixel_height"]), (360, 270))
        self.assertAlmostEqual(m_png["effective_dpi"], 360.0, places=1)
        self.assertFalse(m_png["low_dpi"])
        self.assertEqual(m_png["editable_granularity"], "object_level_hybrid")
        self.assertEqual(b.asset_manifest[1]["editable_granularity"], "full_vector_paths")
        self.assertEqual(b.asset_manifest[2]["asset_format"], "jpeg")
        self.assertAlmostEqual(b.asset_manifest[2]["effective_dpi"], 400.0, places=1)

        p = self._write_drawio(b, "hybrid_ok.drawio")
        # Default hybrid_publication passes validate_drawio with 0 issues and 0 warnings
        self.assertEqual(dt.validate_drawio(p), [])
        v_rep = dt.validate_drawio(p, return_report=True)
        assert isinstance(v_rep, dict)
        self.assertTrue(v_rep["ok"])
        self.assertEqual(v_rep["editable_granularity"], "object_level_hybrid")
        self.assertEqual(v_rep["warnings"], [])

        # SVG master renderer preserves vector shapes/text/markers AND embeds <image> for raster cells
        _, _, _, svg_str = dt.build_master_svg(p)
        self.assertIn('<image id="img_emp_cam"', svg_str)
        self.assertIn("data:image/png;base64,", svg_str)
        self.assertIn("Vision Encoder", svg_str)

        qa = dt.audit_academic_quality(p, genre="multimodal")
        self.assertEqual(qa["editable_granularity"], "object_level_hybrid")
        self.assertFalse(qa["low_asset_dpi_warning"])
        self.assertTrue(qa["layered_audit"]["hard_gates_passed"])

        # vector_only strictly rejects the same hybrid file
        vec_issues = dt.validate_drawio(p, asset_policy="vector_only")
        self.assertTrue(any("NON_SVG_IMAGE" in i for i in vec_issues), vec_issues)
        spv_issues = dt.validate_drawio(p, strict_pure_vector=True)
        self.assertTrue(any("NON_SVG_IMAGE" in i for i in spv_issues), spv_issues)

        # Low-DPI asset (< 300 DPI) emits LOW_ASSET_DPI warning in hybrid_publication
        b_lo = dt.DrawioBuilder("hybrid_lo", "Low DPI Warning", 360, 180)
        b_lo.add_asset_image("lo_img", 20, 40, 96, 72, lo_png, role="symbolic_illustration", provenance="curated")
        n_dst = b_lo.add_rect(190, 52, 120, 48, "Module")
        b_lo.add_orthogonal_edge("lo_img", n_dst)
        p_lo = self._write_drawio(b_lo, "hybrid_lo.drawio")
        self.assertEqual(dt.validate_drawio(p_lo), [])
        rep_lo = dt.validate_drawio(p_lo, return_report=True)
        assert isinstance(rep_lo, dict)
        self.assertTrue(any("LOW_ASSET_DPI" in w for w in rep_lo["warnings"]), rep_lo)
        qa_lo = dt.audit_academic_quality(p_lo)
        self.assertTrue(qa_lo["low_asset_dpi_warning"])
        self.assertTrue(any("LOW_ASSET_DPI" in w for w in qa_lo["asset_warnings"]))

    def test_03_hard_scientific_boundary_forbids_generated_empirical_evidence(self) -> None:
        png_p = self.td / "fake_gradcam.png"
        png_p.write_bytes(_make_stdlib_png(320, 320))

        b = dt.DrawioBuilder("sci_gate", "Empirical Boundary", 360, 200)
        for bad_prov in ("generated", "ai_generated", "synthetic"):
            with self.assertRaisesRegex(ValueError, "empirical_evidence"):
                b.add_asset_image(
                    "bad_emp", 20, 20, 96, 96, png_p,
                    role="empirical_evidence",
                    provenance=bad_prov,
                )

        # vector_only builder rejects PNG/JPEG and SVG-with-<image> immediately at add_asset_image
        b_vec = dt.DrawioBuilder("vec_gate", "Vector Only", 360, 200, asset_policy="vector_only")
        with self.assertRaisesRegex(ValueError, "vector_only"):
            b_vec.add_asset_image("r1", 20, 20, 80, 80, png_p, role="symbolic_illustration")

        b64_png = base64.b64encode(png_p.read_bytes()).decode("ascii")
        svg_with_raster = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            f'<image width="64" height="64" href="data:image/png;base64,{b64_png}"/></svg>'
        )
        with self.assertRaisesRegex(ValueError, "vector_only"):
            b_vec.add_asset_image("r2", 20, 20, 80, 80, svg_with_raster, role="symbolic_illustration")

        # Hand-tampered XML with asset_role="empirical_evidence" and asset_provenance="generated"
        # must fail BOTH validate_drawio AND layered_audit["scientific_correctness"]!
        b_tamper = dt.DrawioBuilder("tamper", "Tampered XML", 360, 180)
        b_tamper.add_asset_image("ok_first", 24, 40, 96, 96, png_p, role="empirical_evidence", provenance="observed")
        b_tamper.add_rect(180, 64, 120, 48, "Classifier", cid="cls")
        b_tamper.add_orthogonal_edge("ok_first", "cls")
        tampered_xml = b_tamper.to_xml_string().replace(
            'asset_provenance="observed"', 'asset_provenance="generated"'
        )
        p_tamper = self.td / "tampered.drawio"
        p_tamper.write_text(tampered_xml, encoding="utf-8")

        t_issues = dt.validate_drawio(p_tamper)
        self.assertTrue(any("GENERATED_EMPIRICAL_ASSET" in i for i in t_issues), t_issues)
        qa_t = dt.audit_academic_quality(p_tamper)
        self.assertFalse(qa_t["layered_audit"]["scientific_correctness"]["passed"])
        self.assertFalse(qa_t["layered_audit"]["hard_gates_passed"])

    def test_04_hybrid_publication_still_forbids_flattened_raster_diagrams_and_structural_raster(self) -> None:
        png_p = self.td / "full_dump.png"
        png_p.write_bytes(_make_stdlib_png(1200, 800))

        # 1. Raster cell misused for a structural role ("connector" / "math" / "text")
        b = dt.DrawioBuilder("struct_gate", "Structural Gate", 400, 200)
        with self.assertRaisesRegex(ValueError, "native editable Draw.io vector"):
            b.add_asset_image("bad_conn", 20, 20, 100, 40, png_p, role="connector")

        # 2. Full-canvas flattened raster screenshot with 0 native editable vector text/shapes/edges
        b_flat = dt.DrawioBuilder("flat_dump", "Flattened Dump", 400, 250)
        b_flat.add_asset_image("dump", 5, 5, 390, 240, png_p, role="symbolic_illustration")
        p_flat = self._write_drawio(b_flat, "flat_dump.drawio")
        flat_issues = dt.validate_drawio(p_flat)
        self.assertTrue(any("FLATTENED_RASTER_DIAGRAM_FORBIDDEN" in i for i in flat_issues), flat_issues)

    # ------------------------------------------------------------------
    # 2. Three-Tier Layered Audit & Semantics-Aware Oblique Edge Routing
    # ------------------------------------------------------------------
    def test_05_edge_semantics_allows_topology_geometry_projection_oblique_edges(self) -> None:
        # Topology / geometry oblique straight edges pass without oblique penalty
        b_topo = dt.DrawioBuilder("topo1", "Mesh Topology & Geometric Rays", 460, 260)
        n_a = b_topo.add_ellipse(180, 24, 84, 40, "Hub Node", cid="hub")
        n_b = b_topo.add_ellipse(36, 168, 88, 40, "Peer L", cid="peer_l")
        n_c = b_topo.add_ellipse(320, 168, 88, 40, "Peer R", cid="peer_r")
        b_topo.add_edge(
            n_a, n_b, exit_xy=(0.25, 1.0), entry_xy=(0.5, 0.0),
            orthogonal=False, rounded=False, edge_semantics="topology", cid="e_topo",
        )
        b_topo.add_edge(
            n_a, n_c, exit_xy=(0.75, 1.0), entry_xy=(0.5, 0.0),
            orthogonal=False, rounded=False, edge_semantics="geometry", cid="e_geom",
        )
        b_topo.add_edge(
            n_b, n_c, exit_xy=(1.0, 0.35), entry_xy=(0.0, 0.65),
            orthogonal=False, rounded=False, edge_semantics="projection", cid="e_proj",
        )
        p_topo = self._write_drawio(b_topo, "topo.drawio")
        self.assertEqual(dt.validate_drawio(p_topo), [])

        # Verify SVG carries data-edge-semantics for downstream multi-engine auditing
        svg_root = ET.fromstring(dt.build_master_svg(p_topo)[3])
        sem_vals = [
            el.attrib.get("data-edge-semantics")
            for el in svg_root.iter()
            if "data-edge-semantics" in el.attrib
        ]
        self.assertEqual(sorted(sem_vals), ["geometry", "projection", "topology"])

        qa_topo = dt.audit_academic_quality(p_topo, genre="systems")
        self.assertEqual(qa_topo["oblique_edge_count"], 0)
        self.assertEqual(qa_topo["semantic_oblique_edge_count"], 3)
        self.assertFalse(qa_topo["crooked_or_nonuniform_edge_warning"])
        self.assertTrue(qa_topo["layered_audit"]["hard_gates_passed"])

        # Same oblique diagonal tagged as `dataflow` in a flowchart/pipeline STILL flags oblique warning
        b_flow = dt.DrawioBuilder("flow1", "Slanted Pipeline Defect", 360, 200)
        s1 = b_flow.add_rect(24, 24, 96, 40, "Stage A")
        s2 = b_flow.add_rect(210, 112, 96, 40, "Stage B")
        b_flow.add_edge(s1, s2, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.5), orthogonal=False, edge_semantics="dataflow")
        qa_flow = dt.audit_academic_quality(self._write_drawio(b_flow, "flow_bad.drawio"))
        self.assertTrue(qa_flow["crooked_or_nonuniform_edge_warning"])
        self.assertEqual(qa_flow["oblique_edge_count"], 1)

        with self.assertRaises(ValueError):
            b_flow.add_edge(s1, s2, edge_semantics="wormhole")

    def test_06_three_tier_layered_audit_separates_hard_gates_from_style_advisories(self) -> None:
        # (A) Dangling edge -> fails `scientific_correctness` (hard gate) without crashing parser
        b_dang = dt.DrawioBuilder("dang", "Dangling Edge", 360, 180)
        a = b_dang.add_rect(24, 60, 100, 44, "Encoder", cid="enc")
        b_dang.add_rect(220, 60, 100, 44, "Decoder", cid="dec")
        b_dang.add_edge(a, "nonexistent_target", cid="e_dangling")
        p_dang = self._write_drawio(b_dang, "dangling.drawio")

        d_issues = dt.validate_drawio(p_dang)
        self.assertTrue(any("DANGLING_EDGE" in i for i in d_issues), d_issues)
        qa_dang = dt.audit_academic_quality(p_dang)
        self.assertFalse(qa_dang["layered_audit"]["scientific_correctness"]["passed"])
        self.assertFalse(qa_dang["layered_audit"]["hard_gates_passed"])

        # (B) Broken image data URI + severe text overlap -> fails `readability_and_integrity`
        b_read = dt.DrawioBuilder("read_fail", "Readability Failure", 360, 180)
        b_read.add_text(40, 40, 120, 20, "Overlapping Label Alpha", cid="t1")
        b_read.add_text(52, 42, 120, 20, "Overlapping Label Beta", cid="t2")
        b_read._emit_vertex(
            "bad_img", "", ["shape=image", "image=data:image/png;base64,NOT_VALID_PNG_BYTES=="],
            200, 40, 80, 60,
        )
        p_read = self._write_drawio(b_read, "read_fail.drawio")
        qa_read = dt.audit_academic_quality(p_read)
        self.assertFalse(qa_read["layered_audit"]["readability_and_integrity"]["passed"])
        self.assertFalse(qa_read["layered_audit"]["hard_gates_passed"])

        # Tiny unreadable font (5.0 px -> ~3.3 pt) also fails `readability_and_integrity`
        b_tiny = dt.DrawioBuilder("tiny_f", "Tiny Font", 360, 140)
        b_tiny.add_rect(40, 40, 120, 44, "Microscopic Label", font_size=5.0)
        qa_tiny = dt.audit_academic_quality(self._write_drawio(b_tiny, "tiny.drawio"))
        self.assertTrue(qa_tiny["tiny_font_warning"])
        self.assertFalse(qa_tiny["layered_audit"]["readability_and_integrity"]["passed"])

        # (C) Style advisory (4 chromatic hues in strict `systems` genre, zero overlaps, valid graph):
        # `scientific_correctness` & `readability_and_integrity` PASS (`hard_gates_passed=True`),
        # while `style_and_composition` reports non-blocking advisory!
        b_style = dt.DrawioBuilder("style_adv", "Multi-Hue Systems Diagram", 620, 140)
        fills = ["#DCE8F5", "#F5E1DA", "#DFF0E2", "#EAE0F5"]
        prev_id = None
        for idx, fl in enumerate(fills):
            nid = b_style.add_rect(20 + idx * 148, 44, 112, 46, f"Stage {idx + 1}", fill=fl, stroke="#1F2937")
            if prev_id is not None:
                b_style.add_orthogonal_edge(prev_id, nid)
            prev_id = nid
        p_style = self._write_drawio(b_style, "style_adv.drawio")
        qa_sys = dt.audit_academic_quality(p_style, genre="systems")
        la_sys = qa_sys["layered_audit"]
        self.assertTrue(la_sys["scientific_correctness"]["passed"])
        self.assertTrue(la_sys["readability_and_integrity"]["passed"])
        self.assertTrue(la_sys["hard_gates_passed"])
        self.assertEqual(la_sys["style_and_composition"]["severity"], "advisory")
        self.assertFalse(la_sys["style_and_composition"]["blocking"])
        self.assertTrue(any("hue_clutter_warning" in w for w in la_sys["style_and_composition"]["advisories"]))

        # Switching genre to `ai_mechanism` permits <=4 semantic hues cleanly!
        qa_ai = dt.audit_academic_quality(p_style, genre="ai_mechanism")
        self.assertFalse(qa_ai["hue_clutter_warning"])

    # ------------------------------------------------------------------
    # 3. De-gamified `craft_tier` for Minimal Auxiliary Diagrams
    # ------------------------------------------------------------------
    def test_07_auxiliary_complexity_degamifies_craft_tier_without_3d_primitives(self) -> None:
        b_aux = dt.DrawioBuilder("aux1", "Minimal 3-Step Auxiliary Pipeline", 480, 140)
        n1 = b_aux.add_rect(24, 46, 110, 44, "Raw Logs")
        n2 = b_aux.add_rect(184, 46, 110, 44, "Parser")
        n3 = b_aux.add_rect(344, 46, 110, 44, "Parquet Table")
        b_aux.add_orthogonal_edge(n1, n2, label="lines")
        b_aux.add_orthogonal_edge(n2, n3, label="rows")
        p_aux = self._write_drawio(b_aux, "aux.drawio")

        qa_aux = dt.audit_academic_quality(p_aux, complexity="auxiliary", genre="systems")
        self.assertFalse(qa_aux["box_monotony_warning"])
        self.assertFalse(qa_aux["whitespace_bloat_warning"])
        craft = qa_aux["visual_craft_metrics"]
        self.assertFalse(craft["box_only_monotony_risk"])
        self.assertFalse(craft["penalized_for_minimalism"])
        self.assertEqual(craft["craft_tier"], "concise_clean")
        self.assertTrue(qa_aux["explanatory_readiness"]["ready"])
        self.assertFalse(qa_aux["explanatory_readiness"]["requires_decorative_3d_primitives"])
        self.assertEqual(qa_aux["primitive_inventory"]["purpose"], "neutral_descriptive_inventory")
        self.assertTrue(qa_aux["layered_audit"]["hard_gates_passed"])

    # ------------------------------------------------------------------
    # 4. `audit_semantic_graph` (DiagramEval + PaperBanana-Interact)
    # ------------------------------------------------------------------
    def test_08_audit_semantic_graph_moe_fork_merge_and_active_inactive_experts(self) -> None:
        b = dt.DrawioBuilder("moe_sem", "MoE Top-2 Conditional Routing & Merge", 620, 240)
        b.add_moe_routing_fan(
            20, 24, 380, 188,
            tokens=["t<sub>1</sub>", "t<sub>2</sub>"],
            router_label="Top-k Router",
            experts=["Expert 1", "Expert 2", "Expert 3", "Expert 4"],
            active_routes=[
                {"tok": 0, "exp": 0, "weight": 0.72, "label": "0.72", "accent": True},
                {"tok": 0, "exp": 2, "weight": 0.28, "label": "0.28"},
                {"tok": 1, "exp": 2, "weight": 0.64, "label": "0.64"},
            ],
            show_inactive_edges=True,
            cid="moe",
        )
        comb = b.add_rect(476, 94, 116, 48, "Weighted Combine", cid="combine")
        b.add_orthogonal_edge("moe_exp_0", comb, label="0.72·E1")
        b.add_orthogonal_edge("moe_exp_2", comb, label="0.92·E3")

        spec = {
            "entities": [
                "t1",
                "t2",
                "Top-k Router",
                {"label": "Expert 1", "active": True},
                {"label": "Expert 2", "active": False},
                {"label": "Expert 3", "active": True},
                {"label": "Expert 4", "active": False},
                "Weighted Combine",
            ],
            "relations": [
                ("t1", "Top-k Router"),
                ("t2", "Top-k Router"),
                ("Top-k Router", "Expert 1", "0.72"),
                ("Top-k Router", "Expert 3", "0.28"),
                ("Expert 1", "Weighted Combine"),
                ("Expert 3", "Weighted Combine"),
            ],
            "require_fork": True,
            "require_merge": True,
        }
        res = dt.audit_semantic_graph(b.to_xml_string(), expected_spec=spec)
        self.assertTrue(res["passed"], f"MoE semantic graph audit failed: {res['issues']}")
        self.assertEqual(res["node_coverage"], 1.0)
        self.assertEqual(res["edge_accuracy"], 1.0)
        self.assertTrue(res["has_fork"])
        self.assertTrue(res["has_merge"])
        self.assertIn("moe_router", res["fork_nodes"])
        self.assertIn("combine", res["merge_nodes"])
        self.assertIn("moe_exp_1", res["inactive_nodes"])
        self.assertIn("moe_exp_3", res["inactive_nodes"])
        self.assertIn("moe_exp_0", res["active_nodes"])
        self.assertIn("moe_exp_2", res["active_nodes"])

        # Confirm edges unpack cleanly as 4-tuples `(source_id, target_id, label, semantics)` AND as dicts
        unpacked = [(s, t, lbl, sem) for (s, t, lbl, sem) in res["edges"]]
        self.assertEqual(unpacked, res["edge_tuples"])
        self.assertTrue(any(e["source_id"] == "moe_router" and e["label"] == "0.72" for e in res["edges"]))

    def test_09_audit_semantic_graph_feedback_loops_and_revision_preservation(self) -> None:
        # Turn 1: Confirmed architecture with a feedback loop (Generator -> Verifier -> Generator)
        def _build_revision(*, swap_icon_and_layout: bool = False, reverse_arrow: bool = False, drop_feedback: bool = False) -> str:
            b = dt.DrawioBuilder("rev_fig", "Iterative Verification Loop", 560, 220)
            y_row = 96 if swap_icon_and_layout else 56
            ico_name = "shield" if swap_icon_and_layout else "gpu"
            inp = b.add_icon_card(24, y_row, 128, 48, "Prompt Input", icon=ico_name, cid="prompt")
            gen = b.add_rect(210, y_row, 124, 48, "Candidate Generator", cid="gen")
            ver = b.add_rect(396, y_row, 124, 48, "Symbolic Verifier", cid="ver")
            b.add_orthogonal_edge(inp, gen, label="query")
            if reverse_arrow:
                b.add_orthogonal_edge(ver, gen, label="draft")
            else:
                b.add_orthogonal_edge(gen, ver, label="draft")
            if not drop_feedback:
                b.add_uniform_arc_edge(ver, gen, label="critique", side="top", curvature=0.24)
            return b.to_xml_string()

        preserve_spec = {
            "entities": ["Prompt Input", "Candidate Generator", "Symbolic Verifier"],
            "preserve_relations": [
                ("Prompt Input", "Candidate Generator", "query"),
                ("Candidate Generator", "Symbolic Verifier", "draft"),
                ("Symbolic Verifier", "Candidate Generator", "critique"),
            ],
            "require_feedback_loop": True,
        }

        # Valid Turn 2 edit: swapping icon + shifting Y layout preserves all confirmed relations & feedback loop
        res_ok = dt.audit_semantic_graph(_build_revision(swap_icon_and_layout=True), expected_spec=preserve_spec)
        self.assertTrue(res_ok["passed"], res_ok["issues"])
        self.assertTrue(res_ok["preserved_relations_ok"])
        self.assertTrue(res_ok["has_feedback_loop"])

        # Defective Turn 2A: accidentally dropping feedback edge
        res_drop = dt.audit_semantic_graph(_build_revision(drop_feedback=True), expected_spec=preserve_spec)
        self.assertFalse(res_drop["passed"])
        self.assertFalse(res_drop["preserved_relations_ok"])
        self.assertEqual(len(res_drop["violated_preserved_relations"]), 1)

        # Defective Turn 2B: reversing `Candidate Generator -> Symbolic Verifier` (when feedback is also absent)
        rev_spec = {
            "entities": ["Prompt Input", "Candidate Generator", "Symbolic Verifier"],
            "relations": [
                ("Prompt Input", "Candidate Generator"),
                ("Candidate Generator", "Symbolic Verifier"),
            ],
        }
        res_rev = dt.audit_semantic_graph(
            _build_revision(reverse_arrow=True, drop_feedback=True),
            expected_spec=rev_spec,
        )
        self.assertFalse(res_rev["passed"])
        self.assertEqual(len(res_rev["reversed_relations"]), 1)

        # Also verify `audit_academic_quality(..., expected_spec=...)` propagates missing/reversed relations into `scientific_correctness`
        p_rev = self.td / "rev_bad.drawio"
        p_rev.write_text(_build_revision(reverse_arrow=True, drop_feedback=True), encoding="utf-8")
        qa_rev = dt.audit_academic_quality(p_rev, expected_spec=rev_spec)
        self.assertFalse(qa_rev["layered_audit"]["scientific_correctness"]["passed"])

    def test_10_export_drawio_hybrid_pdf_vs_vector_only_and_object_wrapper(self) -> None:
        png_p = self.td / "real_cam.png"
        png_p.write_bytes(_make_stdlib_png(360, 270))

        b = dt.DrawioBuilder("exp_hyb", "Hybrid PDF Export", 420, 180)
        img_id = b.add_asset_image(
            "cam_asset", 24, 44, 96, 72, png_p,
            role="empirical_evidence", provenance="observed",
        )
        dst = b.add_rect(220, 56, 150, 48, "Vector Prediction Head")
        b.add_orthogonal_edge(img_id, dst, label="score")
        p_hyb = self._write_drawio(b, "export_hyb.drawio")

        # vector_only export blocks before browser invocation
        with self.assertRaises(AssertionError):
            dt.export_drawio(p_hyb, asset_policy="vector_only")
        with self.assertRaises(AssertionError):
            dt.export_drawio(p_hyb, verify_pdf_pure_vector=True)

        # hybrid_publication export succeeds (including 1-page hybrid PDF when Chrome is present)
        try:
            _chrome = dt.find_chrome_binary()
        except Exception:
            _chrome = ""
        if _chrome:
            pdf_out = self.td / "hybrid_out.pdf"
            info = dt.export_drawio(p_hyb, pdf_path=pdf_out, asset_policy="hybrid_publication")
            self.assertEqual(info["asset_policy"], "hybrid_publication")
            self.assertEqual(info["editable_granularity"], "object_level_hybrid")
            self.assertGreaterEqual(int(info["pdf_images"]), 1)
            self.assertGreaterEqual(int(info["pdf_drawings"]), 1)
            self.assertGreaterEqual(int(info["pdf_fonts"]), 1)
        else:
            info = dt.export_drawio(p_hyb, asset_policy="hybrid_publication")
            self.assertEqual(info["editable_granularity"], "object_level_hybrid")

        # Also verify `<object>` wrapper with `asset_role` / `asset_provenance` parses & validates
        obj_xml = (
            '<mxfile host="app.diagrams.net" type="device" compressed="false">'
            '<diagram id="obj1" name="Obj"><mxGraphModel pageWidth="300" pageHeight="160">'
            '<root><mxCell id="0"/><mxCell id="1" parent="0"/>'
            '<object id="obj_bad" label="" asset_role="empirical_evidence" asset_provenance="generated">'
            '<mxCell style="shape=image;image=data:image/png;base64,'
            + base64.b64encode(png_p.read_bytes()).decode("ascii")
            + ';" vertex="1" parent="1"><mxGeometry x="20" y="20" width="80" height="60" as="geometry"/></mxCell>'
            '</object></root></mxGraphModel></diagram></mxfile>'
        )
        obj_issues = dt.validate_drawio(obj_xml)
        self.assertTrue(any("GENERATED_EMPIRICAL_ASSET" in i for i in obj_issues), obj_issues)


if __name__ == "__main__":
    unittest.main()
