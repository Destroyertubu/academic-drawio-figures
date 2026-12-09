#!/usr/bin/env python3
"""
test_v20_hybrid_and_planner.py — Comprehensive Verification Suite for Workstream C (v20):
  1. `composite_figure_toolkit.py`: unified `asset_policy` (`hybrid_publication` vs `vector_only`),
     backward-compatible `strict_pure_vector=True` / `verify_zero_raster_pdf()`, Matplotlib
     `AxesImage` & per-artist `rasterized=True` support, SVG `<image>` panel composition, and
     `verify_pdf_asset_policy()`.
  2. `multi_engine_toolkit.py`: `asset_policy` threading in `audit_svg()` and `render_diagram()`,
     genre- & task-aware hue-count (`color_semantics`) and oblique-line (`diagram_genre` /
     `edge_semantics`) checks, dangling/reversed edge detection, and 3-tier `layered_audit`.
  3. `figure_design_planner.py`: 100% stdlib JSON + YAML loading, `validate_figure_spec()`,
     4-way `route_entity_asset()`, `build_isolated_ai_asset_prompt()`,
     `check_revision_preservation()`, and CLI subcommands (`validate-spec`, `route-assets`,
     `ai-prompt`, `check-revision`).
"""

from __future__ import annotations

import base64
import copy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = SKILL_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

import composite_figure_toolkit as cft
import figure_design_planner as fdp
import multi_engine_toolkit as met


def _make_png_data_uri(width: int = 48, height: int = 36, color: tuple[int, int, int] = (44, 92, 148)) -> str:
    im = Image.new("RGB", (width, height), color)
    buf = io.BytesIO()
    im.save(buf, format="PNG")
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def _sample_flagship_spec() -> dict:
    return {
        "id": "fig1_kv_pager",
        "main_claim": "Paged KV-cache indexing eliminates external fragmentation while preserving O(1) block lookup.",
        "evidence_refs": ["§3.2", "Eq. 4", "src/kv_pager.py:L42-L98"],
        "medium": "paper",
        "target_size": {"slot": "double", "width_in": 7.0, "height_in": 3.6},
        "asset_policy": "hybrid_publication",
        "complexity": "flagship",
        "reader_questions": [
            "How do logical token positions map onto non-contiguous physical KV blocks?",
            "Why does block-level copy-on-write avoid duplicate prefix memory across beams?",
        ],
        "reference_figures": [
            {
                "source": "Kwon et al. SOSP 2023 Fig. 2 (PagedAttention)",
                "reading_path": "Left logical token sequence -> center block table -> right physical GPU HBM frames",
                "area_allocation": "70% primary mechanism trace, 30% beam sharing inset",
                "borrowable_encoding": "Slotted page cells with explicit fill state and indexed pointer arrows",
                "non_transferable_content": "Specific vLLM request prompt text and benchmark numbers",
            },
            {
                "source": "Dao et al. NeurIPS 2022 Fig. 1 (FlashAttention SRAM/HBM tiling)",
                "reading_path": "Top memory hierarchy pyramid -> bottom tiled block dataflow",
                "area_allocation": "35% hierarchy bandwidth context, 65% tiled inner-loop execution",
                "borrowable_encoding": "Proportional capacity vs bandwidth encoding across HBM and SRAM",
                "non_transferable_content": "Softmax rescaling equations specific to attention kernel fusion",
            },
        ],
        "candidates": [
            {
                "id": "cand_a",
                "organization_logic": "global_plus_zoom",
                "summary": "Left global serving scheduler overview; right zoomed concrete 4-slot KV page table trace",
            },
            {
                "id": "cand_b",
                "organization_logic": "baseline_vs_intervention_evidence",
                "summary": "Top contiguous waste bottleneck vs middle paged indirection vs bottom throughput payoff",
            },
            {
                "id": "cand_c",
                "organization_logic": "object_trace_through_stages",
                "summary": "Single shared prompt prefix traced end-to-end from logical tokens through CoW fork",
            },
        ],
        "entities": [
            {"id": "gpu_hbm", "label": "H100 GPU HBM", "category": "symbolic_illustration", "asset_uri": "iconify:lucide:cpu"},
            {"id": "logical_tokens", "label": "Logical Token Slots [0..7]", "category": "exact_mechanism", "shape": "[B, T]"},
            {"id": "block_table", "label": "KV Page Table", "category": "exact_mechanism"},
            {"id": "phys_blocks", "label": "Physical KV Frames", "category": "exact_mechanism"},
            {"id": "mem_trace", "label": "Observed HBM Allocation Trace", "category": "empirical_evidence", "provenance": "observed"},
        ],
        "relations": [
            {"source": "logical_tokens", "target": "block_table", "label": "block_idx"},
            {"source": "block_table", "target": "phys_blocks", "label": "phys_frame_ptr"},
            {"source": "phys_blocks", "target": "gpu_hbm", "label": "resident_in"},
        ],
        "assets": [
            {
                "id": "gpu_icon",
                "entity_id": "gpu_hbm",
                "role": "symbolic_illustration",
                "source": "iconify:lucide",
                "author": "Lucide Contributors",
                "license": "ISC",
                "provenance": "curated",
                "format": "svg",
            },
            {
                "id": "hbm_capture",
                "entity_id": "mem_trace",
                "role": "empirical_evidence",
                "source": "logs/hbm_profiler_run42.png",
                "license": "author_original",
                "provenance": "observed",
                "format": "png",
            },
        ],
        "data": {
            "dataset_id": "sharegpt_run42",
            "provenance": "observed",
            "units": "GB",
            "raw_values": [14.2, 14.5, 14.1, 14.4],
            "plot_kind": "paired_lines",
        },
        "revision_constraints": {
            "preserve": ["main_claim", "relation:logical_tokens->block_table", "term:KV Page Table"],
        },
    }


class TestV20CompositeHybridPolicy(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.td = Path(self._tmp.name)

    def test_mpl_hybrid_allows_axes_image_and_rasterized_scatter_while_vector_only_rejects(self) -> None:
        img = np.linspace(0.1, 0.9, 24 * 24, dtype=np.float32).reshape(24, 24)

        # 1. Default hybrid_publication permits ax.imshow + per-artist rasterized scatter while keeping <text>
        fig_h, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.2, 1.8))
        ax1.imshow(img, cmap="Blues")
        ax1.set_title("Observed Sample")
        rng = np.random.default_rng(7)
        pts = rng.normal(size=(200, 2))
        ax2.scatter(pts[:, 0], pts[:, 1], s=8, rasterized=True)
        ax2.set_xlabel("Latent dim 1")
        svg_hybrid = cft.mpl_figure_to_vector_svg(fig_h)
        self.assertIn("<image", svg_hybrid)
        self.assertIn("Observed Sample", svg_hybrid)
        self.assertIn("<text", svg_hybrid)

        # 2. asset_policy="vector_only" rejects AxesImage
        fig_v, ax_v = plt.subplots(figsize=(2.2, 1.8))
        ax_v.imshow(img, cmap="Blues")
        with self.assertRaises(ValueError):
            cft.mpl_figure_to_vector_svg(fig_v, asset_policy="vector_only")
        plt.close(fig_v)

        # 3. Backward compatibility: strict_pure_vector=True or sanitize_rasters=True maps to vector_only
        fig_b, ax_b = plt.subplots(figsize=(2.2, 1.8))
        ax_b.imshow(img, cmap="Blues")
        with self.assertRaises(ValueError):
            cft.mpl_figure_to_vector_svg(fig_b, strict_pure_vector=True)
        plt.close(fig_b)

        fig_s, ax_s = plt.subplots(figsize=(2.2, 1.8))
        ax_s.scatter([0, 1], [0, 1], rasterized=True)
        with self.assertRaises(ValueError):
            cft.mpl_figure_to_vector_svg(fig_s, sanitize_rasters=True)
        plt.close(fig_s)

        # 4. Whole-figure rasterization is rejected even under hybrid_publication
        fig_all, ax_all = plt.subplots(figsize=(2.2, 1.8))
        ax_all.plot([0, 1], [0, 1])
        fig_all.set_rasterized(True)
        with self.assertRaises(ValueError):
            cft.mpl_figure_to_vector_svg(fig_all, asset_policy="hybrid_publication")
        plt.close(fig_all)

    def test_compose_hybrid_pdf_and_strict_zero_raster_backward_compatibility(self) -> None:
        png_uri = _make_png_data_uri(96, 72)
        hybrid_panel_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="220" height="140" viewBox="0 0 220 140">
          <rect x="6" y="6" width="208" height="128" fill="#F8FAFC" stroke="#334155" stroke-width="1"/>
          <image href="{png_uri}" x="16" y="24" width="96" height="72"/>
          <text x="124" y="58" font-family="Helvetica, Arial, sans-serif" font-size="11" fill="#111827">Empirical Frame</text>
          <line x1="112" y1="60" x2="122" y2="60" stroke="#334155" stroke-width="1"/>
        </svg>"""
        vector_panel_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="220" height="140" viewBox="0 0 220 140">
          <rect x="10" y="20" width="190" height="90" fill="#EFF6FF" stroke="#1E3A8A" stroke-width="1"/>
          <text x="105" y="70" text-anchor="middle" font-family="Helvetica, Arial, sans-serif" font-size="11" fill="#111827">Vector Decoder</text>
        </svg>"""

        panels = [
            cft.PanelSpec("a", hybrid_panel_svg, x_in=0.05, y_in=0.05, w_in=3.3, h_in=2.1, title="Input Sample"),
            cft.PanelSpec("b", vector_panel_svg, x_in=3.50, y_in=0.05, w_in=3.3, h_in=2.1, title="Vector Mechanism"),
        ]

        # vector_only and legacy strict_pure_vector=True reject <image> panels
        with self.assertRaises(ValueError):
            cft.compose_hybrid_vector_figure(panels, self.td / "fail_vo.svg", asset_policy="vector_only")
        with self.assertRaises(ValueError):
            cft.compose_hybrid_vector_figure(panels, self.td / "fail_spv.svg", strict_pure_vector=True)

        # Default hybrid_publication succeeds and reports object_level_hybrid
        out_svg = self.td / "hybrid_ok.svg"
        out_pdf = self.td / "hybrid_ok.pdf"
        out_png = self.td / "hybrid_ok.png"
        rep = cft.compose_hybrid_vector_figure(
            panels,
            out_svg,
            out_pdf=out_pdf,
            out_png=out_png,
            width_in=6.9,
            height_in=2.25,
        )
        self.assertEqual(rep["asset_policy"], "hybrid_publication")
        self.assertGreaterEqual(rep["raster_xobject_count"], 1)
        self.assertEqual(rep["editable_granularity"], "object_level_hybrid")
        self.assertTrue(rep["passed"])
        self.assertTrue(rep["vector_text_or_axes_intact"])
        self.assertFalse(rep["pure_vector_ok"])

        # Direct call to verify_zero_raster_pdf STILL strictly enforces 0 /Image XObjects!
        with self.assertRaises(AssertionError):
            cft.verify_zero_raster_pdf(out_pdf)

        # verify_pdf_asset_policy passes under hybrid_publication and fails under vector_only
        pol_h = cft.verify_pdf_asset_policy(out_pdf, asset_policy="hybrid_publication")
        self.assertTrue(pol_h["passed"])
        self.assertEqual(pol_h["editable_granularity"], "object_level_hybrid")
        self.assertGreaterEqual(pol_h["raster_xobject_count"], 1)

        pol_v = cft.verify_pdf_asset_policy(out_pdf, asset_policy="vector_only")
        self.assertFalse(pol_v["passed"])
        self.assertIn("RASTER_XOBJECT_FORBIDDEN_IN_VECTOR_ONLY", pol_v["issues"][0])

        # Pure-vector composite under hybrid_publication reports full_vector_paths
        pure_panels = [
            cft.PanelSpec("a", vector_panel_svg, x_in=0.05, y_in=0.05, w_in=3.3, h_in=2.1, title="Pure Vector"),
        ]
        pure_pdf = self.td / "pure_ok.pdf"
        rep_pure = cft.compose_hybrid_vector_figure(
            pure_panels, self.td / "pure_ok.svg", out_pdf=pure_pdf, width_in=3.45, height_in=2.25
        )
        self.assertEqual(rep_pure["raster_xobject_count"], 0)
        self.assertEqual(rep_pure["editable_granularity"], "full_vector_paths")
        self.assertTrue(rep_pure["pure_vector_ok"])
        self.assertTrue(cft.verify_zero_raster_pdf(pure_pdf)["pure_vector_ok"])

        # All-raster flat PDF (0 fonts, 0 text spans, 0 drawings) must fail even under hybrid_publication
        flat_pdf = self.td / "flat_raster_only.pdf"
        im = Image.new("RGB", (120, 80), (180, 200, 220))
        img_bytes = io.BytesIO()
        im.save(img_bytes, format="PNG")
        doc = fitz.open()
        page = doc.new_page(width=240, height=160)
        page.insert_image(page.rect, stream=img_bytes.getvalue())
        doc.save(str(flat_pdf))
        doc.close()
        pol_flat = cft.verify_pdf_asset_policy(flat_pdf, asset_policy="hybrid_publication")
        self.assertFalse(pol_flat["passed"])
        self.assertIn("NO_VECTOR_TEXT_OR_AXES_INTACT", pol_flat["issues"])


class TestV20MultiEngineLayeredAndGenreAudit(unittest.TestCase):
    def test_hybrid_vs_vector_only_and_broken_or_generated_empirical_images(self) -> None:
        valid_png = _make_png_data_uri(40, 30)
        hybrid_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="320" height="120" viewBox="0 0 320 120">
          <rect x="0" y="0" width="320" height="120" fill="#FFFFFF"/>
          <image href="{valid_png}" x="20" y="25" width="60" height="45" data-role="empirical_evidence" data-provenance="observed"/>
          <rect x="140" y="25" width="140" height="45" fill="#E8EEF5" stroke="#334155" stroke-width="1"/>
          <text x="210" y="52" text-anchor="middle" font-size="11" fill="#111827">Vision Encoder</text>
          <line x1="80" y1="47.5" x2="140" y2="47.5" stroke="#334155" stroke-width="1"/>
        </svg>"""

        rep_h = met.audit_svg(hybrid_svg, asset_policy="hybrid_publication")
        self.assertTrue(rep_h["hard_pass"])
        self.assertTrue(rep_h["pass"])
        self.assertFalse(rep_h["pure_vector_ok"])
        self.assertEqual(rep_h["editable_granularity"], "object_level_hybrid")
        self.assertTrue(rep_h["layered_audit"]["scientific_correctness"]["passed"])
        self.assertTrue(rep_h["layered_audit"]["readability_and_integrity"]["passed"])

        rep_vo = met.audit_svg(hybrid_svg, asset_policy="vector_only")
        self.assertFalse(rep_vo["hard_pass"])
        self.assertTrue(rep_vo["warnings"]["raster_image_warning"])
        self.assertFalse(rep_vo["layered_audit"]["readability_and_integrity"]["passed"])

        # Empty href or zero-width <image> fails readability_and_integrity
        broken_svg = hybrid_svg.replace(f'href="{valid_png}"', 'href=""')
        rep_brk = met.audit_svg(broken_svg, asset_policy="hybrid_publication")
        self.assertFalse(rep_brk["hard_pass"])
        self.assertTrue(rep_brk["warnings"]["broken_image_warning"])
        self.assertFalse(rep_brk["layered_audit"]["readability_and_integrity"]["passed"])

        # Generated empirical <image> fails scientific_correctness
        gen_emp_svg = hybrid_svg.replace('data-provenance="observed"', 'data-provenance="generated"')
        rep_gen = met.audit_svg(gen_emp_svg, asset_policy="hybrid_publication")
        self.assertFalse(rep_gen["hard_pass"])
        self.assertFalse(rep_gen["layered_audit"]["scientific_correctness"]["passed"])

    def test_genre_aware_oblique_edges_hue_semantics_and_dangling_or_reversed_failures(self) -> None:
        topo_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="360" height="200" viewBox="0 0 360 200">
          <defs>
            <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
              <path d="M 0 1 L 9 5 L 0 9 z" fill="#334155"/>
            </marker>
          </defs>
          <rect x="0" y="0" width="360" height="200" fill="#FFFFFF"/>
          <circle id="router" cx="60" cy="100" r="24" fill="#E6EEF7" stroke="#2F557F"/>
          <text x="60" y="104" text-anchor="middle" font-size="10" fill="#111827">Router</text>
          <circle id="exp1" cx="240" cy="45" r="24" fill="#F6EAE6" stroke="#9B4D3A"/>
          <text x="240" y="49" text-anchor="middle" font-size="10" fill="#111827">Expert 1</text>
          <circle id="exp2" cx="240" cy="155" r="24" fill="#E7F2EE" stroke="#2F6B57"/>
          <text x="240" y="159" text-anchor="middle" font-size="10" fill="#111827">Expert 2</text>
          <circle id="exp3" cx="320" cy="100" r="20" fill="#F2ECF8" stroke="#5B4682"/>
          <text x="320" y="104" text-anchor="middle" font-size="10" fill="#111827">Aggregator</text>
          <line x1="82" y1="90" x2="218" y2="53" stroke="#334155" marker-end="url(#arr)"/>
          <line x1="82" y1="110" x2="218" y2="147" stroke="#334155" marker-end="url(#arr)"/>
          <line x1="262" y1="56" x2="302" y2="90" stroke="#334155" marker-end="url(#arr)"/>
        </svg>"""

        # Default flowchart/systems genre + accent_focus flags >2 hues and oblique lines as advisory style warnings
        rep_sys = met.audit_svg(topo_svg, diagram_genre="systems", color_semantics="accent_focus")
        self.assertTrue(rep_sys["hard_pass"])
        self.assertTrue(rep_sys["warnings"]["oblique_line_warning"])
        self.assertTrue(rep_sys["warnings"]["hue_clutter_warning"])
        self.assertFalse(rep_sys["layered_audit"]["style_and_composition"]["passed"])

        # Topology genre + categorical_multi color_semantics passes all 3 tiers cleanly!
        rep_topo = met.audit_svg(
            topo_svg,
            diagram_genre="topology",
            color_semantics="categorical_multi",
            expected_relations=[("Router", "Expert 1"), ("Router", "Expert 2"), ("Expert 1", "Aggregator")],
        )
        self.assertTrue(rep_topo["hard_pass"])
        self.assertTrue(rep_topo["pass"])
        self.assertFalse(rep_topo["warnings"]["oblique_line_warning"])
        self.assertFalse(rep_topo["warnings"]["hue_clutter_warning"])
        self.assertTrue(rep_topo["layered_audit"]["scientific_correctness"]["passed"])
        self.assertTrue(rep_topo["layered_audit"]["style_and_composition"]["passed"])

        # Reversed edge fails scientific_correctness even in topology genre
        rep_rev = met.audit_svg(
            topo_svg,
            diagram_genre="topology",
            color_semantics="categorical_multi",
            expected_relations=[("Expert 1", "Router")],
        )
        self.assertFalse(rep_rev["hard_pass"])
        self.assertFalse(rep_rev["layered_audit"]["scientific_correctness"]["passed"])
        self.assertEqual(len(rep_rev["layered_audit"]["scientific_correctness"]["reversed_edges"]), 1)

        # Dangling edge pointing into empty space fails scientific_correctness
        dangling_svg = topo_svg.replace(
            "</svg>",
            '<line x1="82" y1="100" x2="155" y2="10" stroke="#334155" data-source="router" data-target="nonexistent_node"/></svg>',
        )
        rep_dng = met.audit_svg(dangling_svg, diagram_genre="topology", color_semantics="categorical_multi")
        self.assertFalse(rep_dng["hard_pass"])
        self.assertFalse(rep_dng["layered_audit"]["scientific_correctness"]["passed"])
        self.assertGreaterEqual(len(rep_dng["layered_audit"]["scientific_correctness"]["dangling_edges"]), 1)


class TestV20FigureDesignPlanner(unittest.TestCase):
    def test_validate_figure_spec_flagship_auxiliary_and_rejections(self) -> None:
        spec = _sample_flagship_spec()
        res = fdp.validate_figure_spec(spec)
        self.assertTrue(res["valid"], res["errors"])
        self.assertFalse(res["fast_path"])
        self.assertEqual(res["candidate_count"], 3)
        self.assertEqual(res["reference_figure_count"], 2)

        # Auxiliary 1-candidate fast-path (no reference_figures overhead required)
        aux_spec = {
            "id": "fig_aux_fsm",
            "main_claim": "Lease timeout transitions follower state directly to candidate election.",
            "evidence_refs": ["§4.3"],
            "medium": "paper",
            "target_size": "single_column",
            "asset_policy": "vector_only",
            "complexity": "auxiliary",
            "reader_questions": ["When does a follower start a new election term?"],
            "candidates": [
                {"id": "c1", "organization_logic": "state_transition_chain", "summary": "3-state horizontal FSM"}
            ],
            "entities": [
                {"id": "follower", "label": "Follower", "category": "exact_mechanism"},
                {"id": "candidate", "label": "Candidate", "category": "exact_mechanism"},
            ],
            "relations": [{"source": "follower", "target": "candidate", "label": "timeout"}],
        }
        res_aux = fdp.validate_figure_spec(aux_spec)
        self.assertTrue(res_aux["valid"], res_aux["errors"])
        self.assertTrue(res_aux["fast_path"])

        # Flagship with cosmetic color/theme-only candidates must fail
        bad_cosmetic = copy.deepcopy(spec)
        bad_cosmetic["candidates"] = [
            {"id": "c1", "organization_logic": "blue_morandi_theme", "layout": "3_boxes_lr", "theme": "morandi_sigmod"},
            {"id": "c2", "organization_logic": "coral_dark_palette", "layout": "3_boxes_lr", "theme": "nordic_slate"},
        ]
        res_cos = fdp.validate_figure_spec(bad_cosmetic)
        self.assertFalse(res_cos["valid"])
        self.assertTrue(any("COSMETIC" in err for err in res_cos["errors"]), res_cos["errors"])

        # Flagship missing reference_figures must fail
        bad_noref = copy.deepcopy(spec)
        bad_noref["reference_figures"] = bad_noref["reference_figures"][:1]
        self.assertFalse(fdp.validate_figure_spec(bad_noref)["valid"])

        # Generated empirical asset or summary-only violin plot must fail
        bad_emp = copy.deepcopy(spec)
        bad_emp["assets"][1]["provenance"] = "generated"
        bad_emp["data"] = {"mean": [0.8, 0.9], "std": [0.02, 0.03], "plot_kind": "violin", "provenance": "observed"}
        res_emp = fdp.validate_figure_spec(bad_emp)
        self.assertFalse(res_emp["valid"])
        self.assertTrue(any("FORBIDDEN_GENERATED_EMPIRICAL_ASSET" in e for e in res_emp["errors"]))
        self.assertTrue(any("SUMMARY_ONLY_RAW_PLOT_VIOLATION" in e for e in res_emp["errors"]))

    def test_four_way_route_entity_asset_across_domains_and_fallbacks(self) -> None:
        # 1. Exact mechanism (explicit & inferred KV pages/indices)
        r_mech = fdp.route_entity_asset({"id": "kv_pages", "label": "KV Cache Pages & Slot Indices"}, domain="cs_ai")
        self.assertEqual(r_mech["semantic_category"], "exact_mechanism")
        self.assertEqual(r_mech["route"], "native_geometry_or_code")
        self.assertFalse(r_mech["ai_generation_allowed"])

        # 2. Empirical evidence -> verified_user_data_only, strictly forbids generated provenance
        r_emp = fdp.route_entity_asset({"id": "gradcam", "label": "Grad-CAM Overlay", "category": "empirical_evidence"})
        self.assertEqual(r_emp["route"], "verified_user_data_only")
        self.assertFalse(r_emp["ai_generation_allowed"])
        with self.assertRaises(ValueError):
            fdp.route_entity_asset({"id": "fake_cam", "category": "empirical_evidence", "provenance": "generated"})

        # 3. Symbolic illustration in cs_ai vs bio_med/neuro + fallback behavior
        r_gpu = fdp.route_entity_asset({"id": "gpu_node", "label": "H100 GPU"}, domain="cs_ai", image_gen_available=False)
        self.assertEqual(r_gpu["semantic_category"], "symbolic_illustration")
        self.assertEqual([s["source"] for s in r_gpu["retrieval_priority"]], ["iconify", "svgrepo"])
        self.assertEqual(r_gpu["fallback_route"], "local_icon_or_geometric_fallback")

        r_bio = fdp.route_entity_asset(
            {"id": "cortex_probe", "label": "Neuropixels Probe", "category": "symbolic_illustration"},
            domain="neuro",
            image_gen_available=True,
        )
        self.assertEqual(
            [s["source"] for s in r_bio["retrieval_priority"]],
            ["bioicons", "scidraw", "servier_medical_art", "biorender"],
        )
        self.assertEqual(r_bio["fallback_route"], "generate_isolated_ai_asset")

        # Bespoke symbolic object with library_match_found=False triggers fallback directly
        r_bespoke_ai = fdp.route_entity_asset(
            {"id": "custom_rig", "label": "Custom Dual-Photon Chamber", "category": "symbolic_illustration", "library_match_found": False},
            domain="bio_med",
            image_gen_available=True,
        )
        self.assertEqual(r_bespoke_ai["route"], "generate_isolated_ai_asset")
        self.assertIn("ai_asset_prompt", r_bespoke_ai)
        self.assertGreaterEqual(len(r_bespoke_ai["semantic_checklist"]), 4)

        r_bespoke_offline = fdp.route_entity_asset(
            {"id": "custom_rig", "label": "Custom Dual-Photon Chamber", "category": "symbolic_illustration", "library_match_found": False},
            domain="bio_med",
            image_gen_available=False,
        )
        self.assertEqual(r_bespoke_offline["route"], "local_icon_or_geometric_fallback")

        # 4. Uncertain / missing
        r_unc = fdp.route_entity_asset({"id": "unverified_bus", "category": "uncertain_or_missing"})
        self.assertEqual(r_unc["route"], "explicit_placeholder_or_omit")

    def test_isolated_ai_asset_prompt_discipline(self) -> None:
        prompt = fdp.build_isolated_ai_asset_prompt(
            "Cryo-EM specimen stage",
            ["copper mesh grid", "cryogenic transfer tip"],
            view_angle="front-isometric",
        )
        self.assertIsInstance(prompt, str)
        low = prompt.lower()
        for token in ("text", "letters", "numbers", "axes", "arrows", "semantic checklist"):
            self.assertIn(token, low)
        self.assertGreaterEqual(len(prompt.semantic_checklist), 4)

        with self.assertRaises(ValueError):
            fdp.build_isolated_ai_asset_prompt("Grad-CAM attribution heatmap", ["red blob"])

    def test_revision_preservation_allows_icon_layout_swap_and_catches_semantic_drift(self) -> None:
        turn1 = _sample_flagship_spec()

        # Benign icon swap + panel layout change must PASS
        turn2_ok = copy.deepcopy(turn1)
        turn2_ok["entities"][0]["asset_uri"] = "svgrepo:server-rack-cc-by"
        turn2_ok["selected_candidate"] = "cand_b"
        turn2_ok["layout"] = "top_to_bottom_3tier"
        rep_ok = fdp.check_revision_preservation(turn1, turn2_ok)
        self.assertTrue(rep_ok["passed"], rep_ok)

        # Reversing a confirmed relation + changing data provenance must FAIL
        turn2_bad = copy.deepcopy(turn1)
        turn2_bad["relations"][0] = {"source": "block_table", "target": "logical_tokens", "label": "block_idx"}
        turn2_bad["data"]["provenance"] = "generated"
        turn2_bad["entities"].pop()  # drops mem_trace
        rep_bad = fdp.check_revision_preservation(turn1, turn2_bad)
        self.assertFalse(rep_bad["passed"])
        self.assertIn("mem_trace", rep_bad["dropped_entities"])
        self.assertEqual(len(rep_bad["reversed_relations"]), 1)
        self.assertGreaterEqual(len(rep_bad["data_provenance_changes"]), 1)
        self.assertGreaterEqual(len(rep_bad["violated_preserve_constraints"]), 1)

    def test_yaml_loading_and_cli_subcommands(self) -> None:
        yaml_spec = """---
# Minimal v20 YAML Figure IR fast-path fixture
id: fig_yaml_aux
main_claim: "Ring buffer head/tail pointers advance lock-free via atomic CAS."
evidence_refs:
  - "§3.4"
  - "src/ring.rs:L88"
medium: paper
target_size: single_column
asset_policy: hybrid_publication
complexity: auxiliary
reader_questions:
  - "How do producer head and consumer tail avoid false sharing?"
candidates:
  - id: c1
    organization_logic: circular_slot_trace
    summary: "8-slot ring with cache-line padding callout"
entities:
  - id: ring_slots
    label: "Ring Buffer Slots [0..7]"
    category: exact_mechanism
  - id: nic_port
    label: "RDMA NIC"
    category: symbolic_illustration
relations:
  - source: nic_port
    target: ring_slots
    label: "DMA write"
"""
        script = str(SCRIPTS_DIR / "figure_design_planner.py")
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            yaml_p = td_p / "spec.yaml"
            yaml_p.write_text(yaml_spec, encoding="utf-8")

            r_val = subprocess.run(
                [sys.executable, "-B", script, "validate-spec", str(yaml_p)],
                check=True, capture_output=True, text=True,
            )
            val_json = json.loads(r_val.stdout)
            self.assertTrue(val_json["valid"])
            self.assertTrue(val_json["fast_path"])

            r_rte = subprocess.run(
                [sys.executable, "-B", script, "route-assets", str(yaml_p), "--domain", "cs_ai"],
                check=True, capture_output=True, text=True,
            )
            rte_json = json.loads(r_rte.stdout)
            self.assertEqual(rte_json["entity_count"], 2)

            r_aip = subprocess.run(
                [
                    sys.executable, "-B", script, "ai-prompt",
                    "--object", "Microfluidic droplet junction",
                    "--structures", "oil inlet,aqueous channel,droplet pinch-off",
                    "--json",
                ],
                check=True, capture_output=True, text=True,
            )
            aip_json = json.loads(r_aip.stdout)
            self.assertIn("semantic_checklist", aip_json)

            next_yaml_p = td_p / "spec_turn2.yaml"
            next_yaml_p.write_text(yaml_spec.replace("RDMA NIC", "RDMA NIC").replace("circular_slot_trace", "linear_unrolled_trace"), encoding="utf-8")
            r_rev = subprocess.run(
                [sys.executable, "-B", script, "check-revision", str(yaml_p), str(next_yaml_p)],
                check=True, capture_output=True, text=True,
            )
            self.assertTrue(json.loads(r_rev.stdout)["passed"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
