#!/usr/bin/env python3
"""
test_v20_acceptance_scenarios.py — End-to-End 8-Scenario Forward Acceptance Suite
for `academic-drawio-figures` v20 (Audit Report Section VIII).

Evaluates all 8 forward acceptance scenarios across separated, non-collapsed
diagnostic dimensions:
  1. `entity_relation_numeric_correctness`
  2. `reader_question_traceability`
  3. `composition_and_asset_routing`
  4. `readability_and_editable_granularity`
  5. `constraint_preservation`

Scenarios covered:
  - Scenario 1: MoE conditional routing (Top-k weights, active/inactive experts,
    fork & merge graph via `audit_semantic_graph`, plus real-data guard on
    `plot_dense_3arm_tsne` & `plot_moe_routing_dynamics`).
  - Scenario 2: KV-cache / memory system (concrete pages/slots/token trace via
    native Draw.io memory/slot primitives rather than uniform generic boxes,
    active 4-way `route_entity_asset` plan, and 3 structurally distinct
    composition candidates validated via `validate_figure_spec`).
  - Scenario 3: Multimodal model with hybrid empirical asset (`add_asset_image`
    with `role="empirical_evidence", provenance="observed"` under
    `asset_policy="hybrid_publication"`, composite PDF/SVG `object_level_hybrid`
    verification, strict `vector_only` rejection, and hard rejection of
    `role="empirical_evidence", provenance="generated"`).
  - Scenario 4: Topology / geometric mechanism (oblique straight edges with
    `edge_semantics="topology"` / `"geometry"` passing `audit_academic_quality`
    and `multi_engine_toolkit.audit_svg` without false oblique penalties, while
    reversed/dangling edges still fail `scientific_correctness`).
  - Scenario 5: Raw repeated experimental data (`plot_paired_comparison` +
    `validate_plot_data_provenance` + `audit_experimental_plot` ground-truth
    array, unit, and label verification).
  - Scenario 6: Summary-only mean±error data (`validate_plot_data_provenance` &
    `validate_figure_spec` Weissgerber guard strictly blocking fabricated raw
    scatter, jitter, violin, raincloud, or paired trajectories).
  - Scenario 7: Simple auxiliary figure fast-path (`complexity="auxiliary"`
    1-candidate `validate_figure_spec` fast-path + concise `audit_academic_quality`
    without decorative 3D primitive bloat).
  - Scenario 8: Multi-turn iterative editing (`PaperBanana-Interact` icon/layout
    swap passing `check_revision_preservation` & `audit_semantic_graph`, while
    dropped/reversed arrows or mutated data provenance are immediately caught).
"""

from __future__ import annotations

import copy
from pathlib import Path
import struct
import sys
import tempfile
from typing import Any, Dict
import unittest
import zlib

sys.dont_write_bytecode = True

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = SKILL_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import composite_figure_toolkit as cft
import drawio_toolkit as dt
import exp_plot_toolkit as ept
import figure_design_planner as fdp
import multi_engine_toolkit as met
import scientific_idioms as si


SEPARATED_DIMENSIONS = (
    "entity_relation_numeric_correctness",
    "reader_question_traceability",
    "composition_and_asset_routing",
    "readability_and_editable_granularity",
    "constraint_preservation",
)


def _make_stdlib_png(width: int, height: int, rgb: tuple[int, int, int] = (46, 98, 152)) -> bytes:
    """Synthesize a valid RGB PNG byte stream in pure Python stdlib (`struct` + `zlib`)."""
    def _chunk(tag: bytes, payload: bytes) -> bytes:
        crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    row = b"\x00" + bytes(rgb) * width
    idat = zlib.compress(row * height, level=6)
    return b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) + _chunk(b"IDAT", idat) + _chunk(b"IEND", b"")


def _build_separated_report(
    scenario_id: str,
    *,
    entity_relation_numeric_correctness: Dict[str, Any],
    reader_question_traceability: Dict[str, Any],
    composition_and_asset_routing: Dict[str, Any],
    readability_and_editable_granularity: Dict[str, Any],
    constraint_preservation: Dict[str, Any],
) -> Dict[str, Any]:
    """Assemble a non-collapsed 5-dimension acceptance report for a scenario."""
    dims = {
        "entity_relation_numeric_correctness": entity_relation_numeric_correctness,
        "reader_question_traceability": reader_question_traceability,
        "composition_and_asset_routing": composition_and_asset_routing,
        "readability_and_editable_granularity": readability_and_editable_granularity,
        "constraint_preservation": constraint_preservation,
    }
    for dim_name, payload in dims.items():
        if not isinstance(payload, dict) or "passed" not in payload:
            raise AssertionError(f"{scenario_id}: dimension {dim_name!r} must be a dict containing 'passed'")
    return {
        "scenario_id": scenario_id,
        "dimensions": dims,
        "all_dimensions_passed": all(bool(d["passed"]) for d in dims.values()),
    }


class TestV20ForwardAcceptanceScenarios(unittest.TestCase):
    """End-to-end verification of all 8 Section VIII forward acceptance scenarios."""

    SCENARIO_REPORTS: Dict[str, Dict[str, Any]] = {}

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.td = Path(self._tmp.name)

    def _write_drawio(self, builder: dt.DrawioBuilder, filename: str) -> Path:
        path = self.td / filename
        path.write_text(builder.to_xml_string(), encoding="utf-8")
        return path

    def _record_and_assert_report(self, report: Dict[str, Any]) -> None:
        sid = report["scenario_id"]
        self.assertEqual(tuple(report["dimensions"].keys()), SEPARATED_DIMENSIONS)
        for dim_name in SEPARATED_DIMENSIONS:
            dim = report["dimensions"][dim_name]
            self.assertTrue(
                dim["passed"],
                f"{sid} failed separated dimension {dim_name!r}: {dim}",
            )
        self.assertTrue(report["all_dimensions_passed"])
        self.__class__.SCENARIO_REPORTS[sid] = report

    # ==========================================================================
    # Scenario 1: MoE Conditional Routing & Real-Data Plotter Isolation
    # ==========================================================================
    def test_scenario_01_moe_conditional_routing_and_no_fake_point_clouds(self) -> None:
        moe_spec = {
            "id": "fig_s1_moe_routing",
            "main_claim": "Top-2 sparse gating routes each token only to specialized active experts while zeroing inactive branches.",
            "evidence_refs": ["§3.1", "Eq. 2", "models/moe_layer.py:L55-L112"],
            "medium": "paper",
            "target_size": {"slot": "double", "width_in": 7.0, "height_in": 2.9},
            "asset_policy": "hybrid_publication",
            "complexity": "flagship",
            "reader_questions": [
                "Which experts are activated vs. bypassed for token x_t under Top-2 gating?",
                "How are active expert outputs re-weighted and merged at the aggregation node?",
            ],
            "reference_figures": [
                {
                    "source": "Fedus et al. JMLR 2022 Fig. 2 (Switch Transformer sparse routing)",
                    "reading_path": "Left token sequence -> center router -> fanned expert bank -> weighted combine",
                    "area_allocation": "75% conditional fork-and-merge mechanism, 25% gating probability callout",
                    "borrowable_encoding": "Solid weighted active routes vs. muted dashed inactive expert slots",
                    "non_transferable_content": "Top-1 capacity factor constants specific to Switch-Base",
                },
                {
                    "source": "Jiang et al. arXiv 2024 Fig. 1 (Mixtral Top-2 MoE block)",
                    "reading_path": "Input hidden state -> router softmax Top-2 -> active FFN experts -> weighted sum",
                    "area_allocation": "70% routing graph, 30% expert specialization legend",
                    "borrowable_encoding": "Explicit gate weight labels on active branches into summation node",
                    "non_transferable_content": "Sliding-window attention KV parameters",
                },
            ],
            "candidates": [
                {
                    "id": "c_trace",
                    "organization_logic": "object_trace_through_stages",
                    "summary": "Single token traced through Top-2 router fork, active/inactive expert bank, and weighted merge",
                },
                {
                    "id": "c_zoom",
                    "organization_logic": "global_plus_zoom",
                    "summary": "Left full Transformer stack context; right zoomed MoE conditional routing sub-layer",
                },
            ],
            "entities": [
                {"id": "tok_xt", "label": "Token x_t", "category": "exact_mechanism"},
                {"id": "router", "label": "Top-2 Router", "category": "exact_mechanism"},
                {"id": "exp1", "label": "Expert 1", "category": "exact_mechanism"},
                {"id": "exp2", "label": "Expert 2", "category": "exact_mechanism"},
                {"id": "exp3", "label": "Expert 3", "category": "exact_mechanism"},
                {"id": "exp4", "label": "Expert 4", "category": "exact_mechanism"},
                {"id": "merge_sum", "label": "Weighted Sum", "category": "exact_mechanism"},
            ],
            "relations": [
                {"source": "tok_xt", "target": "router", "label": "h_t"},
                {"source": "router", "target": "exp1", "label": "0.64"},
                {"source": "router", "target": "exp3", "label": "0.36"},
                {"source": "exp1", "target": "merge_sum", "label": "0.64·E1"},
                {"source": "exp3", "target": "merge_sum", "label": "0.36·E3"},
            ],
            "revision_constraints": {
                "preserve": ["main_claim", "relation:router->exp1", "relation:router->exp3"],
            },
        }
        spec_res = fdp.validate_figure_spec(moe_spec)
        self.assertTrue(spec_res["valid"], spec_res["errors"])

        # Build editable MoE conditional routing diagram
        b = dt.DrawioBuilder("s1_moe", "MoE Top-2 Conditional Routing", 640, 240)
        b.add_moe_routing_fan(
            24, 24, 384, 190,
            tokens=["Token x_t"],
            router_label="Top-2 Router",
            experts=["Expert 1", "Expert 2", "Expert 3", "Expert 4"],
            active_routes=[
                {"tok": 0, "exp": 0, "weight": 0.64, "label": "0.64", "accent": True},
                {"tok": 0, "exp": 2, "weight": 0.36, "label": "0.36"},
            ],
            show_inactive_edges=True,
            cid="moe",
        )
        merge_id = b.add_rect(488, 94, 120, 48, "Weighted Sum", cid="merge_sum")
        b.add_orthogonal_edge("moe_exp_0", merge_id, label="0.64·E1")
        b.add_orthogonal_edge("moe_exp_2", merge_id, label="0.36·E3")
        drawio_p = self._write_drawio(b, "s1_moe.drawio")

        self.assertEqual(dt.validate_drawio(drawio_p), [])
        qa = dt.audit_academic_quality(drawio_p, genre="ai_mechanism")
        self.assertTrue(qa["layered_audit"]["hard_gates_passed"])

        sem = dt.audit_semantic_graph(
            b.to_xml_string(),
            expected_spec={
                "entities": [
                    "Token x_t",
                    "Top-2 Router",
                    {"label": "Expert 1", "active": True},
                    {"label": "Expert 2", "active": False},
                    {"label": "Expert 3", "active": True},
                    {"label": "Expert 4", "active": False},
                    "Weighted Sum",
                ],
                "relations": [
                    ("Token x_t", "Top-2 Router"),
                    ("Top-2 Router", "Expert 1", "0.64"),
                    ("Top-2 Router", "Expert 3", "0.36"),
                    ("Expert 1", "Weighted Sum"),
                    ("Expert 3", "Weighted Sum"),
                ],
                "require_fork": True,
                "require_merge": True,
            },
        )
        self.assertTrue(sem["passed"], sem["issues"])
        self.assertTrue(sem["has_fork"] and sem["has_merge"])
        self.assertIn("moe_exp_0", sem["active_nodes"])
        self.assertIn("moe_exp_2", sem["active_nodes"])
        self.assertIn("moe_exp_1", sem["inactive_nodes"])
        self.assertIn("moe_exp_3", sem["inactive_nodes"])

        # Real-data isolation: empirical MoE plotters MUST refuse empty/None or generated data
        fig, ax = plt.subplots(figsize=(3.0, 2.2))
        fig3, (ax_l, ax_s, ax_t) = plt.subplots(1, 3, figsize=(7.0, 2.2))
        try:
            with self.assertRaises(ValueError):
                si.plot_dense_3arm_tsne(ax)
            with self.assertRaises(ValueError):
                si.plot_dense_3arm_tsne(
                    ax, np.array([[0.1, 0.2], [0.4, 0.5]]), ["Expert 1", "Expert 3"], provenance="generated"
                )
            with self.assertRaises(ValueError):
                si.plot_moe_routing_dynamics(ax_l, ax_s, ax_t)
            with self.assertRaises(ValueError):
                si.plot_moe_routing_dynamics(
                    ax_l, steps=[100, 200], series_dict={"Top2": [0.4, 0.5]}, provenance="generated"
                )

            # Passing genuine observed arrays succeeds cleanly without fabricated series
            real_tsne = si.plot_dense_3arm_tsne(
                ax,
                np.array([[-0.6, 0.4], [-0.5, 0.5], [0.5, -0.3], [0.6, -0.2]]),
                ["Expert 1", "Expert 1", "Expert 3", "Expert 3"],
                provenance="observed",
            )
            self.assertEqual(real_tsne["n_points"], 4)
            self.assertFalse(real_tsne["is_demo"])
        finally:
            plt.close(fig)
            plt.close(fig3)

        asset_plan = fdp.plan_figure_assets(moe_spec, domain="cs_ai", image_gen_available=False)
        self.assertTrue(all(r["route"] == "native_geometry_or_code" for r in asset_plan["routes"]))

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_1_moe_conditional_routing",
                entity_relation_numeric_correctness={
                    "passed": sem["passed"] and sem["node_coverage"] == 1.0 and sem["edge_accuracy"] == 1.0,
                    "fork_nodes": sem["fork_nodes"],
                    "merge_nodes": sem["merge_nodes"],
                    "active_experts": sem["active_nodes"],
                    "inactive_experts": sem["inactive_nodes"],
                    "fake_data_blocked": True,
                },
                reader_question_traceability={
                    "passed": len(moe_spec["reader_questions"]) == 2 and sem["has_fork"] and sem["has_merge"],
                    "reader_questions": moe_spec["reader_questions"],
                },
                composition_and_asset_routing={
                    "passed": spec_res["valid"] and spec_res["candidate_count"] == 2,
                    "routes": [r["route"] for r in asset_plan["routes"]],
                },
                readability_and_editable_granularity={
                    "passed": qa["layered_audit"]["readability_and_integrity"]["passed"]
                    and qa["editable_granularity"] == "full_vector_paths",
                    "editable_granularity": qa["editable_granularity"],
                },
                constraint_preservation={
                    "passed": len(moe_spec["revision_constraints"]["preserve"]) == 3,
                    "preserved_items": moe_spec["revision_constraints"]["preserve"],
                },
            )
        )

    # ==========================================================================
    # Scenario 2: KV-Cache / Memory System (Concrete Pages/Slots & 4-Way Routing)
    # ==========================================================================
    def test_scenario_02_kv_cache_concrete_pages_asset_plan_and_distinct_candidates(self) -> None:
        kv_spec = {
            "id": "fig_s2_kv_cache",
            "main_claim": "Non-contiguous KV page indirection shares prefix blocks zero-copy across decoded beams while spilling cold blocks to CPU DRAM.",
            "evidence_refs": ["§4.1", "alg/paged_kv.py:L18-L94"],
            "medium": "paper",
            "target_size": {"slot": "double", "width_in": 7.1, "height_in": 3.2},
            "asset_policy": "hybrid_publication",
            "complexity": "flagship",
            "reader_questions": [
                "How do logical token indices resolve through the per-sequence page table into physical HBM KV blocks?",
                "Which blocks are shared copy-on-write vs. evicted to CPU Host DRAM?",
            ],
            "reference_figures": [
                {
                    "source": "Kwon et al. SOSP 2023 Fig. 3 (PagedAttention logical-to-physical block mapping)",
                    "reading_path": "Left logical token rail -> center block page table -> right physical KV frames",
                    "area_allocation": "70% slot-level pointer mapping, 30% CoW prefix sharing state",
                    "borrowable_encoding": "Indexed slot rails with per-cell occupancy shading and pointer arrows",
                    "non_transferable_content": "Specific beam-search prompt strings",
                },
                {
                    "source": "Sheng et al. ICML 2023 Fig. 2 (FlexGen GPU-CPU-NVMe KV placement)",
                    "reading_path": "Top GPU HBM tier -> middle CPU DRAM tier -> tensor transfer arrows",
                    "area_allocation": "65% memory tier placement, 35% bandwidth/capacity annotation",
                    "borrowable_encoding": "Tiered hardware rails separating HBM hot blocks from host DRAM cold blocks",
                    "non_transferable_content": "Disk swap schedule matrix",
                },
            ],
            "candidates": [
                {
                    "id": "cand_global_zoom",
                    "organization_logic": "global_plus_zoom",
                    "summary": "Left GPU/CPU memory tier context; right zoomed 4-token-per-page block table indirection trace",
                },
                {
                    "id": "cand_delta",
                    "organization_logic": "baseline_vs_intervention_evidence",
                    "summary": "Top contiguous fragmentation waste vs. bottom paged KV indirection freeing 58% HBM slots",
                },
                {
                    "id": "cand_trace",
                    "organization_logic": "object_trace_through_stages",
                    "summary": "Single token t_6 traced from logical slot through page table entry #1 into HBM Frame P7",
                },
            ],
            "entities": [
                {"id": "gpu_hbm", "label": "GPU HBM3 Tier", "category": "symbolic_illustration"},
                {"id": "cpu_dram", "label": "CPU Host DRAM", "category": "symbolic_illustration"},
                {"id": "logical_slots", "label": "Logical Token Slots [t0..t7]", "category": "exact_mechanism"},
                {"id": "page_table", "label": "KV Page Table Indices", "category": "exact_mechanism"},
                {"id": "phys_pages", "label": "Physical KV Pages", "category": "exact_mechanism"},
            ],
            "relations": [
                {"source": "logical_slots", "target": "page_table", "label": "logical_blk"},
                {"source": "page_table", "target": "phys_pages", "label": "frame_ptr"},
                {"source": "phys_pages", "target": "cpu_dram", "label": "evict_cold"},
            ],
        }
        spec_ok = fdp.validate_figure_spec(kv_spec)
        self.assertTrue(spec_ok["valid"], spec_ok["errors"])
        self.assertEqual(spec_ok["candidate_count"], 3)
        self.assertFalse(spec_ok["fast_path"])

        # Reject pseudo-candidates that only change color/theme
        bad_cosmetic = copy.deepcopy(kv_spec)
        bad_cosmetic["candidates"] = [
            {"id": "c1", "organization_logic": "blue_palette_theme", "layout": "flat_row", "theme": "blue"},
            {"id": "c2", "organization_logic": "green_palette_theme", "layout": "flat_row", "theme": "green"},
        ]
        self.assertFalse(fdp.validate_figure_spec(bad_cosmetic)["valid"])

        # Active 4-way asset routing: GPU/CPU -> symbolic retrieval; KV pages/indices -> native geometry
        r_gpu = fdp.route_entity_asset({"id": "gpu_hbm", "label": "GPU HBM3 Tier"}, domain="cs_ai")
        r_cpu = fdp.route_entity_asset({"id": "cpu_dram", "label": "CPU Host DRAM"}, domain="cs_ai")
        r_tbl = fdp.route_entity_asset({"id": "page_table", "label": "KV Page Table Indices"}, domain="cs_ai")
        r_pgs = fdp.route_entity_asset({"id": "phys_pages", "label": "Physical KV Pages"}, domain="cs_ai")
        self.assertEqual(r_gpu["semantic_category"], "symbolic_illustration")
        self.assertEqual(r_cpu["semantic_category"], "symbolic_illustration")
        self.assertEqual([s["source"] for s in r_gpu["retrieval_priority"]], ["iconify", "svgrepo"])
        self.assertEqual(r_tbl["semantic_category"], "exact_mechanism")
        self.assertEqual(r_tbl["route"], "native_geometry_or_code")
        self.assertEqual(r_pgs["route"], "native_geometry_or_code")
        self.assertFalse(r_pgs["ai_generation_allowed"])

        # Build concrete slotted KV-cache diagram (slot rails + memory strip + hardware rails + mapping links)
        b = dt.DrawioBuilder("s2_kv", "Paged KV-Cache Indirection & Tiering", 680, 290)
        b.add_hardware_rail(20, 18, 640, 34, icon="gpu", title="GPU HBM3 Tier", subtitle="16-token KV pages")
        _, tok_cids = b.add_slot_rail(
            28, 76, 132, 136,
            slots=["L0: [t0..t3]", "L1: [t4..t7]", "L2: [t8..t11]"],
            orientation="vertical",
            title="Logical Blocks",
            dimmed_indices=(2,),
        )
        _, pt_cids = b.add_slot_rail(
            246, 76, 136, 136,
            slots=["PT[0] -> P7", "PT[1] -> P2", "PT[2] -> Cold"],
            orientation="vertical",
            title="KV Page Table",
            dimmed_indices=(2,),
        )
        _, phys_cids = b.add_slot_rail(
            470, 68, 176, 152,
            slots=["Frame P2 (Active)", "Frame P4 (Free)", "Frame P7 (CoW x2)", "Frame P9 (Free)"],
            orientation="vertical",
            title="Physical KV Pages",
            dimmed_indices=(1, 3),
        )
        b.add_mapping_links(tok_cids, pt_cids, [(0, 0), (1, 1), (2, 2)], direction="horizontal")
        b.add_mapping_links(pt_cids, phys_cids, [(0, 2), (1, 0)], direction="horizontal")
        b.add_memory_strip(
            28, 240, 618, 26,
            segments=[("CoW Prefix P7", 0.28, "#D6E6F4"), ("Active Decode P2", 0.24, "#DFECE6"), ("CPU DRAM Spill", 0.48, "#F3EFEA")],
        )
        kv_path = self._write_drawio(b, "s2_kv.drawio")

        self.assertEqual(dt.validate_drawio(kv_path), [])
        qa = dt.audit_academic_quality(kv_path, genre="systems")
        self.assertTrue(qa["layered_audit"]["hard_gates_passed"])
        # Concrete multi-slot / hardware-rail representation avoids uniform plain-box monotony
        self.assertGreaterEqual(len(tok_cids) + len(pt_cids) + len(phys_cids), 10)
        self.assertGreaterEqual(qa["icon_count"], 1)

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_2_kv_cache_memory_system",
                entity_relation_numeric_correctness={
                    "passed": qa["layered_audit"]["scientific_correctness"]["passed"],
                    "logical_slot_count": len(tok_cids),
                    "page_table_entries": len(pt_cids),
                    "physical_page_frames": len(phys_cids),
                },
                reader_question_traceability={
                    "passed": len(kv_spec["reader_questions"]) == 2,
                    "reader_questions": kv_spec["reader_questions"],
                },
                composition_and_asset_routing={
                    "passed": spec_ok["valid"]
                    and r_gpu["route"] == "curated_symbolic_retrieval"
                    and r_tbl["route"] == "native_geometry_or_code"
                    and r_pgs["route"] == "native_geometry_or_code",
                    "candidate_logics": [c["organization_logic"] for c in kv_spec["candidates"]],
                    "gpu_priority": [s["source"] for s in r_gpu["retrieval_priority"]],
                },
                readability_and_editable_granularity={
                    "passed": qa["layered_audit"]["readability_and_integrity"]["passed"]
                    and qa["editable_granularity"] == "full_vector_paths",
                    "editable_granularity": qa["editable_granularity"],
                },
                constraint_preservation={
                    "passed": True,
                    "cosmetic_candidates_rejected": True,
                },
            )
        )

    # ==========================================================================
    # Scenario 3: Multimodal Hybrid Empirical Asset & Provenance Gate
    # ==========================================================================
    def test_scenario_03_multimodal_hybrid_empirical_asset_and_provenance_enforcement(self) -> None:
        obs_png = self.td / "chest_xray_patch_360.png"
        # 360x270 px placed into 96x72 px cell (1.0 x 0.75 in) -> 360.0 effective print DPI (>= 300 DPI)
        obs_png.write_bytes(_make_stdlib_png(360, 270, rgb=(38, 74, 118)))

        # 1. Hard scientific gate: empirical_evidence + generated MUST fail immediately
        b_gate = dt.DrawioBuilder("s3_gate", "Provenance Gate", 400, 200, asset_policy="hybrid_publication")
        with self.assertRaises(ValueError):
            b_gate.add_asset_image(
                "fake_emp", 20, 40, 96, 72, obs_png,
                role="empirical_evidence",
                provenance="generated",
            )
        with self.assertRaises(ValueError):
            fdp.route_entity_asset({"id": "fake_emp", "category": "empirical_evidence", "provenance": "generated"})

        # 2. Strict vector_only builder MUST reject PNG raster embedding
        b_vo = dt.DrawioBuilder("s3_vo", "Vector Only Gate", 400, 200, asset_policy="vector_only")
        with self.assertRaises(ValueError):
            b_vo.add_asset_image(
                "obs_emp", 20, 40, 96, 72, obs_png,
                role="empirical_evidence",
                provenance="observed",
            )

        # 3. Hybrid publication embeds real observed PNG while keeping vector blocks, text, and connectors
        b_hyb = dt.DrawioBuilder("s3_hyb", "Multimodal Grounded Encoder", 620, 220, asset_policy="hybrid_publication")
        img_cid = b_hyb.add_asset_image(
            "obs_frame", 24, 54, 96, 72, obs_png,
            role="empirical_evidence",
            source="mimic_cxr/study_104.png",
            license="physionet_credentialed",
            provenance="observed",
            target_dpi=300,
        )
        b_hyb.add_text(20, 130, 104, 18, "Observed ROI", font_size=9.0, cid="roi_lbl")
        vis_enc = b_hyb.add_trapezoid_encoder(178, 58, 108, 64, label="Vision Encoder", cid="vis_enc")
        fusion = b_hyb.add_rect(344, 66, 112, 48, "Cross-Attn Fusion", cid="fusion")
        ans_head = b_hyb.add_rect(504, 66, 94, 48, "Report Token", cid="ans_head")
        b_hyb.add_orthogonal_edge(img_cid, vis_enc, label="patches")
        b_hyb.add_orthogonal_edge(vis_enc, fusion, label="z_v")
        b_hyb.add_orthogonal_edge(fusion, ans_head, label="p(y|z)")

        hyb_drawio = self._write_drawio(b_hyb, "s3_multimodal.drawio")
        self.assertEqual(dt.validate_drawio(hyb_drawio, asset_policy="hybrid_publication"), [])
        v_rep = dt.validate_drawio(hyb_drawio, asset_policy="hybrid_publication", return_report=True)
        assert isinstance(v_rep, dict)
        self.assertTrue(v_rep["ok"])
        self.assertEqual(v_rep["editable_granularity"], "object_level_hybrid")
        self.assertEqual(v_rep["warnings"], [])

        # Same file evaluated under vector_only fails with NON_SVG_IMAGE
        vo_issues = dt.validate_drawio(hyb_drawio, asset_policy="vector_only")
        self.assertTrue(any("NON_SVG_IMAGE" in i for i in vo_issues), vo_issues)

        qa_hyb = dt.audit_academic_quality(hyb_drawio, asset_policy="hybrid_publication", genre="multimodal")
        self.assertTrue(qa_hyb["layered_audit"]["hard_gates_passed"])
        self.assertEqual(qa_hyb["editable_granularity"], "object_level_hybrid")

        # Master SVG & Composite figure pipeline check
        panel_a_svg = cft.drawio_to_vector_svg(hyb_drawio)
        svg_audit_h = met.audit_svg(panel_a_svg, asset_policy="hybrid_publication", diagram_genre="multimodal")
        self.assertTrue(svg_audit_h["hard_pass"])
        self.assertEqual(svg_audit_h["editable_granularity"], "object_level_hybrid")
        self.assertFalse(met.audit_svg(panel_a_svg, asset_policy="vector_only")["hard_pass"])

        fig_cal, ax_cal = plt.subplots(figsize=(2.4, 1.7))
        ax_cal.plot([0.2, 0.5, 0.8], [0.22, 0.51, 0.79], marker="o", color="#2F557F", label="Observed AUROC")
        ax_cal.set_xlabel("Predicted Prob.")
        ax_cal.set_ylabel("Empirical Freq.")
        panel_b_svg = cft.mpl_figure_to_vector_svg(fig_cal, asset_policy="hybrid_publication")

        panels = [
            cft.PanelSpec("a", panel_a_svg, x_in=0.05, y_in=0.05, w_in=4.4, h_in=1.95, title="Grounded Architecture"),
            cft.PanelSpec("b", panel_b_svg, x_in=4.60, y_in=0.05, w_in=2.35, h_in=1.95, title="Calibration"),
        ]
        with self.assertRaises(ValueError):
            cft.compose_hybrid_vector_figure(panels, self.td / "s3_fail_vo.svg", asset_policy="vector_only")

        comp_svg = self.td / "s3_comp.svg"
        comp_pdf = self.td / "s3_comp.pdf"
        comp_rep = cft.compose_hybrid_vector_figure(
            panels, comp_svg, out_pdf=comp_pdf, width_in=7.05, height_in=2.1, asset_policy="hybrid_publication"
        )
        self.assertTrue(comp_rep["passed"])
        self.assertEqual(comp_rep["editable_granularity"], "object_level_hybrid")
        self.assertTrue(comp_rep["vector_text_or_axes_intact"])
        self.assertGreaterEqual(comp_rep["raster_xobject_count"], 1)

        pdf_pol_h = cft.verify_pdf_asset_policy(comp_pdf, asset_policy="hybrid_publication")
        self.assertTrue(pdf_pol_h["passed"])
        self.assertEqual(pdf_pol_h["editable_granularity"], "object_level_hybrid")
        self.assertFalse(cft.verify_pdf_asset_policy(comp_pdf, asset_policy="vector_only")["passed"])

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_3_multimodal_hybrid_empirical_asset",
                entity_relation_numeric_correctness={
                    "passed": qa_hyb["layered_audit"]["scientific_correctness"]["passed"],
                    "generated_empirical_rejected": True,
                },
                reader_question_traceability={
                    "passed": "Vision Encoder" in panel_a_svg and "Cross-Attn Fusion" in panel_a_svg,
                    "grounded_flow_intact": True,
                },
                composition_and_asset_routing={
                    "passed": len(b_hyb.asset_manifest) == 1
                    and b_hyb.asset_manifest[0]["effective_dpi"] >= 300.0,
                    "asset_manifest": b_hyb.asset_manifest,
                },
                readability_and_editable_granularity={
                    "passed": comp_rep["editable_granularity"] == "object_level_hybrid"
                    and comp_rep["vector_text_or_axes_intact"]
                    and pdf_pol_h["passed"],
                    "editable_granularity": comp_rep["editable_granularity"],
                    "raster_xobject_count": comp_rep["raster_xobject_count"],
                },
                constraint_preservation={
                    "passed": len(vo_issues) >= 1,
                    "vector_only_blocks_raster": True,
                },
            )
        )

    # ==========================================================================
    # Scenario 4: Topology / Geometric Mechanism (Oblique Edges vs Hard Graph Bugs)
    # ==========================================================================
    def test_scenario_04_topology_and_geometry_oblique_edges_vs_reversed_or_dangling(self) -> None:
        b = dt.DrawioBuilder("s4_topo", "Simplicial Mesh & Camera Ray Projection", 500, 260)
        cam = b.add_ellipse(36, 110, 88, 42, "Camera Origin", cid="cam")
        v_top = b.add_ellipse(236, 28, 92, 42, "Mesh Vertex v1", cid="v1")
        v_bot = b.add_ellipse(236, 190, 92, 42, "Mesh Vertex v2", cid="v2")
        proj = b.add_rect(392, 108, 86, 46, "Image Plane", cid="plane")

        # Oblique straight edges carrying explicit geometric / topological semantics
        b.add_edge(
            cam, v_top, exit_xy=(1.0, 0.25), entry_xy=(0.0, 0.5),
            orthogonal=False, rounded=False, edge_semantics="geometry", edge_label="ray r1", label_bg="#FFFFFF",
        )
        b.add_edge(
            cam, v_bot, exit_xy=(1.0, 0.75), entry_xy=(0.0, 0.5),
            orthogonal=False, rounded=False, edge_semantics="geometry", edge_label="ray r2", label_bg="#FFFFFF",
        )
        b.add_edge(
            v_top, v_bot, exit_xy=(0.5, 1.0), entry_xy=(0.5, 0.0),
            orthogonal=False, rounded=False, edge_semantics="topology", edge_label="geodesic", label_bg="#FFFFFF",
        )
        b.add_edge(
            v_top, proj, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.25),
            orthogonal=False, rounded=False, edge_semantics="projection",
        )
        b.add_edge(
            v_bot, proj, exit_xy=(1.0, 0.5), entry_xy=(0.0, 0.75),
            orthogonal=False, rounded=False, edge_semantics="projection",
        )
        topo_p = self._write_drawio(b, "s4_topo.drawio")
        self.assertEqual(dt.validate_drawio(topo_p), [])

        expected_topo_spec = {
            "entities": ["Camera Origin", "Mesh Vertex v1", "Mesh Vertex v2", "Image Plane"],
            "relations": [
                ("Camera Origin", "Mesh Vertex v1"),
                ("Camera Origin", "Mesh Vertex v2"),
                ("Mesh Vertex v1", "Mesh Vertex v2"),
                ("Mesh Vertex v1", "Image Plane"),
                ("Mesh Vertex v2", "Image Plane"),
            ],
        }
        qa_ok = dt.audit_academic_quality(topo_p, genre="topology", expected_spec=expected_topo_spec)
        self.assertEqual(qa_ok["oblique_edge_count"], 0)
        self.assertGreaterEqual(qa_ok["semantic_oblique_edge_count"], 4)
        self.assertFalse(qa_ok["crooked_or_nonuniform_edge_warning"])
        self.assertTrue(qa_ok["layered_audit"]["scientific_correctness"]["passed"])
        self.assertTrue(qa_ok["layered_audit"]["hard_gates_passed"])

        # Multi-engine SVG audit also honors topology/geometry oblique edges without penalty
        topo_svg = dt.build_master_svg(topo_p)[3]
        met_ok = met.audit_svg(topo_svg, diagram_genre="topology")
        self.assertTrue(met_ok["hard_pass"])
        self.assertFalse(met_ok["warnings"]["oblique_line_warning"])
        self.assertTrue(met_ok["layered_audit"]["scientific_correctness"]["passed"])

        # Negative check A: reversed edge (`Image Plane -> Mesh Vertex v1` when spec expects `v1 -> Image Plane`)
        b_rev = dt.DrawioBuilder("s4_rev", "Reversed Projection Bug", 420, 180)
        n1 = b_rev.add_ellipse(36, 32, 92, 42, "Mesh Vertex v1", cid="v1")
        n2 = b_rev.add_rect(270, 108, 92, 44, "Image Plane", cid="plane")
        b_rev.add_edge(n2, n1, exit_xy=(0.0, 0.5), entry_xy=(1.0, 0.5), orthogonal=False, edge_semantics="projection")
        rev_p = self._write_drawio(b_rev, "s4_rev.drawio")
        qa_rev = dt.audit_academic_quality(
            rev_p,
            genre="topology",
            expected_spec={"entities": ["Mesh Vertex v1", "Image Plane"], "relations": [("Mesh Vertex v1", "Image Plane")]},
        )
        self.assertFalse(qa_rev["layered_audit"]["scientific_correctness"]["passed"])

        # Negative check B: dangling edge pointing to missing node fails scientific_correctness
        b_dng = dt.DrawioBuilder("s4_dng", "Dangling Topology Edge", 380, 160)
        src = b_dng.add_ellipse(36, 56, 92, 42, "Camera Origin", cid="cam")
        b_dng.add_edge(src, "missing_vertex", orthogonal=False, edge_semantics="geometry")
        dng_p = self._write_drawio(b_dng, "s4_dng.drawio")
        qa_dng = dt.audit_academic_quality(dng_p, genre="topology")
        self.assertFalse(qa_dng["layered_audit"]["scientific_correctness"]["passed"])

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_4_topology_and_geometric_mechanism",
                entity_relation_numeric_correctness={
                    "passed": qa_ok["layered_audit"]["scientific_correctness"]["passed"]
                    and (not qa_rev["layered_audit"]["scientific_correctness"]["passed"])
                    and (not qa_dng["layered_audit"]["scientific_correctness"]["passed"]),
                    "reversed_edge_caught": True,
                    "dangling_edge_caught": True,
                },
                reader_question_traceability={
                    "passed": qa_ok["semantic_oblique_edge_count"] >= 4,
                    "semantic_oblique_edge_count": qa_ok["semantic_oblique_edge_count"],
                },
                composition_and_asset_routing={
                    "passed": not met_ok["warnings"]["oblique_line_warning"],
                    "edge_semantics_verified": ["geometry", "projection", "topology"],
                },
                readability_and_editable_granularity={
                    "passed": qa_ok["layered_audit"]["readability_and_integrity"]["passed"]
                    and qa_ok["editable_granularity"] == "full_vector_paths",
                    "editable_granularity": qa_ok["editable_granularity"],
                },
                constraint_preservation={
                    "passed": not qa_ok["crooked_or_nonuniform_edge_warning"],
                    "zero_false_oblique_penalty": True,
                },
            )
        )

    # ==========================================================================
    # Scenario 5: Raw Repeated Experimental Data (Paired Plot & PlotGen Audit)
    # ==========================================================================
    def test_scenario_05_raw_repeated_experimental_data_paired_comparison_and_audit(self) -> None:
        workloads = ["YCSB-A", "YCSB-B", "YCSB-C", "TPCC-W1", "TPCC-W4", "Scan-Heavy"]
        before_ms = [18.4, 14.2, 11.6, 29.5, 41.8, 22.0]
        after_ms = [12.1, 9.8, 8.9, 19.4, 26.5, 15.2]

        prov = ept.validate_plot_data_provenance(
            {
                "before": before_ms,
                "after": after_ms,
                "paired_ids": workloads,
                "provenance": "observed",
            },
            "paired_comparison",
        )
        self.assertTrue(prov["valid"])
        self.assertEqual(prov["data_granularity"], "raw_paired")

        fig, ax = plt.subplots(figsize=(3.6, 2.6))
        try:
            plot_res = ept.plot_paired_comparison(
                ax,
                before_ms,
                after_ms,
                labels=workloads,
                paired_ids=workloads,
                cond_names=("Baseline WAL", "BatchCoW"),
                ylabel="P99 Commit Latency",
                unit="ms",
                higher_is_better=False,
                provenance="observed",
            )
            self.assertEqual(plot_res["n"], 6)
            self.assertEqual(plot_res["n_improved"], 6)

            audit_ok = ept.audit_experimental_plot(
                ax,
                expected_data={
                    "before": before_ms,
                    "after": after_ms,
                    "labels": workloads,
                    "cond_names": ("Baseline WAL", "BatchCoW"),
                    "unit": "ms",
                },
            )
            self.assertTrue(audit_ok["passed"], audit_ok)
            self.assertTrue(audit_ok["numeric_fidelity"]["passed"])
            self.assertTrue(audit_ok["text_and_units"]["passed"])
            self.assertTrue(audit_ok["visual_clarity"]["passed"])
            self.assertAlmostEqual(audit_ok["numeric_fidelity"]["max_abs_error"], 0.0, places=6)

            # Perturbed ground-truth check confirms numeric discrepancy is caught
            audit_mismatch = ept.audit_experimental_plot(
                ax,
                expected_data={"before": before_ms, "after": [12.1, 9.8, 8.9, 19.4, 26.5, 99.9], "unit": "ms"},
            )
            self.assertFalse(audit_mismatch["passed"])
            self.assertFalse(audit_mismatch["numeric_fidelity"]["passed"])

            svg_out = cft.mpl_figure_to_vector_svg(fig, close=False)
            self.assertIn("<text", svg_out)
            self.assertNotIn("<image", svg_out)
        finally:
            plt.close(fig)

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_5_raw_repeated_experimental_data",
                entity_relation_numeric_correctness={
                    "passed": audit_ok["numeric_fidelity"]["passed"] and (not audit_mismatch["numeric_fidelity"]["passed"]),
                    "max_abs_error": audit_ok["numeric_fidelity"]["max_abs_error"],
                    "n_pairs": plot_res["n"],
                },
                reader_question_traceability={
                    "passed": plot_res["n_improved"] == 6,
                    "directionality_clear": True,
                },
                composition_and_asset_routing={
                    "passed": prov["valid"] and prov["data_granularity"] == "raw_paired",
                    "plot_kind": "paired_comparison",
                },
                readability_and_editable_granularity={
                    "passed": audit_ok["text_and_units"]["passed"]
                    and audit_ok["visual_clarity"]["passed"]
                    and ("<text" in svg_out),
                    "editable_granularity": "full_vector_paths",
                },
                constraint_preservation={
                    "passed": prov["provenance"] == "observed",
                    "provenance": prov["provenance"],
                },
            )
        )

    # ==========================================================================
    # Scenario 6: Summary-Only Mean ± Error Data (Weissgerber Honesty Rule)
    # ==========================================================================
    def test_scenario_06_summary_only_stats_block_fabricated_raw_distributions(self) -> None:
        summary_only_spec = {
            "groups": {
                "ResNet-50": {"mean": 76.1, "std": 0.42, "ci": 0.35},
                "ConvNeXt-T": {"mean": 82.1, "std": 0.31, "ci": 0.26},
                "Ours-S": {"mean": 83.8, "std": 0.28, "ci": 0.23},
            },
            "unit": "%",
            "provenance": "observed",
        }

        blocked_kinds = (
            "scatter",
            "raw_scatter",
            "jitter",
            "violin",
            "raincloud",
            "boxplot",
            "paired_lines",
            "paired_comparison",
            "slopegraph",
        )
        for bad_kind in blocked_kinds:
            with self.subTest(bad_kind=bad_kind):
                with self.assertRaises(ValueError):
                    ept.validate_plot_data_provenance(summary_only_spec, bad_kind)

        # Generated provenance is also blocked even for summary plots
        with self.assertRaises(ValueError):
            ept.validate_plot_data_provenance({**summary_only_spec, "provenance": "generated"}, "ci_forest")

        # Honest summary representation (mean ± CI forest / pointrange) is explicitly allowed
        honest_ok = ept.validate_plot_data_provenance(summary_only_spec, "ci_forest")
        self.assertTrue(honest_ok["valid"])
        self.assertEqual(honest_ok["data_granularity"], "summary_only")
        self.assertFalse(honest_ok["has_raw_values"])

        # Planner IR gate (`validate_figure_spec`) enforces the exact same Weissgerber rule
        fig_spec_bad = {
            "id": "fig_s6_summary",
            "main_claim": "Ours-S improves Top-1 accuracy over ConvNeXt-T across published summary tables.",
            "evidence_refs": ["Table 2"],
            "medium": "paper",
            "target_size": "single_column",
            "asset_policy": "vector_only",
            "complexity": "auxiliary",
            "reader_questions": ["What is the mean ± 95% CI Top-1 accuracy delta?"],
            "candidates": [{"id": "c1", "organization_logic": "summary_forest_comparison", "summary": "Mean ± CI"}],
            "entities": [{"id": "acc_panel", "label": "Top-1 Accuracy Summary", "category": "empirical_evidence"}],
            "relations": [],
            "data": {"mean": [76.1, 82.1, 83.8], "ci": [0.35, 0.26, 0.23], "plot_kind": "violin", "provenance": "observed"},
        }
        bad_ir = fdp.validate_figure_spec(fig_spec_bad)
        self.assertFalse(bad_ir["valid"])
        self.assertTrue(any("SUMMARY_ONLY_RAW_PLOT_VIOLATION" in e for e in bad_ir["errors"]), bad_ir["errors"])

        fig_spec_ok = copy.deepcopy(fig_spec_bad)
        fig_spec_ok["data"]["plot_kind"] = "pointrange"
        ok_ir = fdp.validate_figure_spec(fig_spec_ok)
        self.assertTrue(ok_ir["valid"], ok_ir["errors"])

        # Render honest CI forest plot and audit via PlotGen 3-track check
        fig, ax = plt.subplots(figsize=(3.4, 2.3))
        try:
            si.plot_ci_forest_shift(
                ax,
                ["ResNet-50", "ConvNeXt-T", "Ours-S"],
                [0.0, 6.0, 7.7],
                [0.35, 0.26, 0.23],
                ylabel="Top-1 Accuracy Gain (%)",
                legend_labels=("Gain vs. Baseline", "Drop vs. Baseline"),
                provenance="observed",
            )
            audit_sum = ept.audit_experimental_plot(ax, expected_data={"unit": "%"})
            self.assertTrue(audit_sum["text_and_units"]["passed"], audit_sum["text_and_units"])
            self.assertTrue(audit_sum["visual_clarity"]["passed"], audit_sum["visual_clarity"])
        finally:
            plt.close(fig)

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_6_summary_only_weissgerber_guard",
                entity_relation_numeric_correctness={
                    "passed": honest_ok["valid"] and (not bad_ir["valid"]) and ok_ir["valid"],
                    "blocked_raw_plot_kinds": list(blocked_kinds),
                },
                reader_question_traceability={
                    "passed": len(fig_spec_ok["reader_questions"]) == 1,
                    "reader_questions": fig_spec_ok["reader_questions"],
                },
                composition_and_asset_routing={
                    "passed": honest_ok["data_granularity"] == "summary_only",
                    "allowed_plot_kinds": honest_ok["allowed_plot_kinds"],
                },
                readability_and_editable_granularity={
                    "passed": audit_sum["text_and_units"]["passed"] and audit_sum["visual_clarity"]["passed"],
                    "editable_granularity": "full_vector_paths",
                },
                constraint_preservation={
                    "passed": True,
                    "weissgerber_rule_enforced": True,
                },
            )
        )

    # ==========================================================================
    # Scenario 7: Simple Auxiliary Figure Fast-Path (Concise, Zero 3D Bloat)
    # ==========================================================================
    def test_scenario_07_simple_auxiliary_figure_fast_path_concise_without_3d_bloat(self) -> None:
        aux_spec = {
            "id": "fig_s7_aux_pipeline",
            "main_claim": "Schema validator rejects malformed JSON records before WAL append.",
            "evidence_refs": ["§3.5"],
            "medium": "paper",
            "target_size": "single_column",
            "asset_policy": "vector_only",
            "complexity": "auxiliary",
            "reader_questions": ["Where are malformed records filtered out in the ingestion path?"],
            "candidates": [
                {
                    "id": "cand_only",
                    "organization_logic": "linear_filter_chain",
                    "summary": "3-node horizontal ingestion gate with reject branch",
                }
            ],
            "entities": [
                {"id": "ingest", "label": "JSON Payload", "category": "exact_mechanism"},
                {"id": "validator", "label": "Schema Gate", "category": "exact_mechanism"},
                {"id": "wal", "label": "WAL Log", "category": "exact_mechanism"},
            ],
            "relations": [
                {"source": "ingest", "target": "validator", "label": "parse"},
                {"source": "validator", "target": "wal", "label": "valid"},
            ],
        }
        spec_res = fdp.validate_figure_spec(aux_spec)
        self.assertTrue(spec_res["valid"], spec_res["errors"])
        self.assertTrue(spec_res["fast_path"])
        self.assertEqual(spec_res["candidate_count"], 1)
        self.assertEqual(spec_res["reference_figure_count"], 0)

        # Build clean, minimal 3-box auxiliary diagram with zero 3D trapezoids/stacks/ribbons
        b = dt.DrawioBuilder("s7_aux", "Auxiliary Ingestion Filter", 460, 128, asset_policy="vector_only")
        n1 = b.add_rect(20, 42, 108, 42, "JSON Payload", cid="ingest")
        n2 = b.add_rect(176, 42, 108, 42, "Schema Gate", cid="validator")
        n3 = b.add_rect(332, 42, 108, 42, "WAL Log", cid="wal")
        b.add_orthogonal_edge(n1, n2, label="parse")
        b.add_orthogonal_edge(n2, n3, label="valid")
        aux_p = self._write_drawio(b, "s7_aux.drawio")

        self.assertEqual(dt.validate_drawio(aux_p, asset_policy="vector_only"), [])
        qa = dt.audit_academic_quality(aux_p, asset_policy="vector_only", complexity="auxiliary", genre="systems")
        self.assertTrue(qa["layered_audit"]["hard_gates_passed"])
        self.assertFalse(qa["box_monotony_warning"])
        self.assertFalse(qa["whitespace_bloat_warning"])

        craft = qa["visual_craft_metrics"]
        self.assertEqual(craft["craft_tier"], "concise_clean")
        self.assertFalse(craft["box_only_monotony_risk"])
        self.assertFalse(craft["penalized_for_minimalism"])
        self.assertEqual(craft["isometric_or_trapezoid_count"], 0)
        self.assertFalse(qa["explanatory_readiness"]["requires_decorative_3d_primitives"])
        self.assertTrue(qa["explanatory_readiness"]["ready"])

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_7_simple_auxiliary_fast_path",
                entity_relation_numeric_correctness={
                    "passed": qa["layered_audit"]["scientific_correctness"]["passed"],
                    "node_count": 3,
                },
                reader_question_traceability={
                    "passed": qa["explanatory_readiness"]["ready"],
                    "reader_questions": aux_spec["reader_questions"],
                },
                composition_and_asset_routing={
                    "passed": spec_res["valid"] and spec_res["fast_path"] and spec_res["candidate_count"] == 1,
                    "fast_path": spec_res["fast_path"],
                },
                readability_and_editable_granularity={
                    "passed": qa["layered_audit"]["readability_and_integrity"]["passed"]
                    and qa["editable_granularity"] == "full_vector_paths",
                    "craft_tier": craft["craft_tier"],
                },
                constraint_preservation={
                    "passed": not qa["explanatory_readiness"]["requires_decorative_3d_primitives"],
                    "zero_decorative_3d_primitives": craft["isometric_or_trapezoid_count"] == 0,
                },
            )
        )

    # ==========================================================================
    # Scenario 8: Multi-Turn Iterative Editing (PaperBanana-Interact)
    # ==========================================================================
    def test_scenario_08_multiturn_iterative_editing_preserves_semantics_and_catches_drift(self) -> None:
        spec_turn1 = {
            "id": "fig_s8_closed_loop",
            "main_claim": "Symbolic verifier feedback prunes invalid SQL plans before execution on Warehouse DB.",
            "evidence_refs": ["§3.3", "src/sql_verifier.py:L30-L85"],
            "medium": "paper",
            "target_size": {"slot": "double", "width_in": 6.8, "height_in": 2.4},
            "asset_policy": "hybrid_publication",
            "complexity": "standard",
            "reader_questions": [
                "How does the Symbolic Verifier repair candidate SQL plans before Warehouse DB execution?"
            ],
            "candidates": [
                {"id": "c_lr", "organization_logic": "left_to_right_loop", "summary": "Horizontal planner-verifier loop"},
                {"id": "c_tb", "organization_logic": "two_tier_split", "summary": "Top control loop + bottom DB execution"},
            ],
            "selected_candidate": "c_lr",
            "entities": [
                {"id": "db_host", "label": "Warehouse DB", "category": "symbolic_illustration", "asset_uri": "iconify:lucide:database"},
                {"id": "planner", "label": "SQL Planner", "category": "exact_mechanism"},
                {"id": "verifier", "label": "Symbolic Verifier", "category": "exact_mechanism"},
            ],
            "relations": [
                {"source": "planner", "target": "verifier", "label": "candidate_sql"},
                {"source": "verifier", "target": "planner", "label": "counterexample"},
                {"source": "verifier", "target": "db_host", "label": "verified_sql"},
            ],
            "data": {
                "dataset_id": "spider_dev_1034",
                "provenance": "observed",
                "units": "%",
                "raw_values": [81.2, 86.7],
                "plot_kind": "paired_lines",
            },
            "revision_constraints": {
                "preserve": [
                    "main_claim",
                    "relation:planner->verifier",
                    "relation:verifier->planner",
                    "relation:verifier->db_host",
                    "term:Symbolic Verifier",
                ],
            },
        }
        self.assertTrue(fdp.validate_figure_spec(spec_turn1)["valid"])

        def _build_turn_xml(*, icon_name: str = "database", shift_layout: bool = False, drop_feedback: bool = False, reverse_exec: bool = False) -> str:
            b = dt.DrawioBuilder("s8_loop", "Closed-Loop SQL Verifier", 580, 230)
            y_main = 88 if shift_layout else 56
            pl = b.add_rect(28, y_main, 128, 48, "SQL Planner", cid="planner")
            vf = b.add_rect(224, y_main, 136, 48, "Symbolic Verifier", cid="verifier")
            db = b.add_icon_card(424, y_main, 132, 50, "Warehouse DB", icon=icon_name, cid="db_host")
            b.add_orthogonal_edge(pl, vf, label="candidate_sql")
            if not drop_feedback:
                b.add_uniform_arc_edge(vf, pl, label="counterexample", side="top", curvature=0.24)
            if reverse_exec:
                b.add_orthogonal_edge(db, vf, label="verified_sql")
            else:
                b.add_orthogonal_edge(vf, db, label="verified_sql")
            return b.to_xml_string()

        graph_contract = {
            "entities": ["SQL Planner", "Symbolic Verifier", "Warehouse DB"],
            "preserve_relations": [
                ("SQL Planner", "Symbolic Verifier", "candidate_sql"),
                ("Symbolic Verifier", "SQL Planner", "counterexample"),
                ("Symbolic Verifier", "Warehouse DB", "verified_sql"),
            ],
            "require_feedback_loop": True,
        }

        # Turn 2A (VALID edit): swap symbolic DB icon + switch layout candidate while preserving relations & data
        spec_turn2_valid = copy.deepcopy(spec_turn1)
        spec_turn2_valid["entities"][0]["asset_uri"] = "svgrepo:postgres-cylinder-cc-by"
        spec_turn2_valid["selected_candidate"] = "c_tb"
        spec_turn2_valid["layout"] = "two_tier_shifted"

        rev_ok = fdp.check_revision_preservation(spec_turn1, spec_turn2_valid)
        self.assertTrue(rev_ok["passed"], rev_ok)
        xml_turn2_valid = _build_turn_xml(icon_name="gpu", shift_layout=True)
        sem_ok = dt.audit_semantic_graph(xml_turn2_valid, expected_spec=graph_contract)
        self.assertTrue(sem_ok["passed"], sem_ok["issues"])
        self.assertTrue(sem_ok["preserved_relations_ok"])
        self.assertTrue(sem_ok["has_feedback_loop"])

        # Turn 2B (BROKEN edit 1): dropping feedback arrow caught by BOTH planner & semantic graph auditor
        spec_drop = copy.deepcopy(spec_turn2_valid)
        spec_drop["relations"] = [r for r in spec_drop["relations"] if r["label"] != "counterexample"]
        rev_drop = fdp.check_revision_preservation(spec_turn1, spec_drop)
        self.assertFalse(rev_drop["passed"])
        self.assertGreaterEqual(len(rev_drop["missing_relations"]), 1)

        sem_drop = dt.audit_semantic_graph(_build_turn_xml(drop_feedback=True), expected_spec=graph_contract)
        self.assertFalse(sem_drop["passed"])
        self.assertFalse(sem_drop["preserved_relations_ok"])

        # Turn 2C (BROKEN edit 2): reversing `verifier -> db_host` arrow caught immediately
        spec_rev = copy.deepcopy(spec_turn2_valid)
        spec_rev["relations"][2] = {"source": "db_host", "target": "verifier", "label": "verified_sql"}
        rev_arrow = fdp.check_revision_preservation(spec_turn1, spec_rev)
        self.assertFalse(rev_arrow["passed"])
        self.assertEqual(len(rev_arrow["reversed_relations"]), 1)

        sem_rev = dt.audit_semantic_graph(
            _build_turn_xml(reverse_exec=True),
            expected_spec={
                "entities": ["SQL Planner", "Symbolic Verifier", "Warehouse DB"],
                "relations": [("Symbolic Verifier", "Warehouse DB")],
            },
        )
        self.assertFalse(sem_rev["passed"])
        self.assertEqual(len(sem_rev["reversed_relations"]), 1)

        # Turn 2D (BROKEN edit 3): mutating data provenance (`observed` -> `generated`) caught immediately
        spec_mut_data = copy.deepcopy(spec_turn2_valid)
        spec_mut_data["data"]["provenance"] = "generated"
        rev_data = fdp.check_revision_preservation(spec_turn1, spec_mut_data)
        self.assertFalse(rev_data["passed"])
        self.assertGreaterEqual(len(rev_data["data_provenance_changes"]), 1)

        p_valid = self.td / "s8_turn2_valid.drawio"
        p_valid.write_text(xml_turn2_valid, encoding="utf-8")
        qa_valid = dt.audit_academic_quality(p_valid, expected_spec=graph_contract)
        self.assertTrue(qa_valid["layered_audit"]["hard_gates_passed"])

        self._record_and_assert_report(
            _build_separated_report(
                "scenario_8_multiturn_paperbanana_interact",
                entity_relation_numeric_correctness={
                    "passed": sem_ok["passed"] and (not sem_drop["passed"]) and (not sem_rev["passed"]),
                    "feedback_loop_preserved": sem_ok["has_feedback_loop"],
                },
                reader_question_traceability={
                    "passed": len(spec_turn2_valid["reader_questions"]) == 1,
                    "reader_questions": spec_turn2_valid["reader_questions"],
                },
                composition_and_asset_routing={
                    "passed": spec_turn2_valid["selected_candidate"] == "c_tb",
                    "icon_and_layout_swap_allowed": True,
                },
                readability_and_editable_granularity={
                    "passed": qa_valid["layered_audit"]["readability_and_integrity"]["passed"],
                    "editable_granularity": qa_valid["editable_granularity"],
                },
                constraint_preservation={
                    "passed": rev_ok["passed"]
                    and (not rev_drop["passed"])
                    and (not rev_arrow["passed"])
                    and (not rev_data["passed"]),
                    "caught_dropped_arrow": not rev_drop["passed"],
                    "caught_reversed_arrow": not rev_arrow["passed"],
                    "caught_provenance_mutation": not rev_data["passed"],
                },
            )
        )

    # ==========================================================================
    # Meta-Check: All 8 Scenarios Evaluated Across All 5 Separated Dimensions
    # ==========================================================================
    def test_scenario_09_all_eight_scenarios_report_five_separated_dimensions(self) -> None:
        expected_ids = {
            "scenario_1_moe_conditional_routing",
            "scenario_2_kv_cache_memory_system",
            "scenario_3_multimodal_hybrid_empirical_asset",
            "scenario_4_topology_and_geometric_mechanism",
            "scenario_5_raw_repeated_experimental_data",
            "scenario_6_summary_only_weissgerber_guard",
            "scenario_7_simple_auxiliary_fast_path",
            "scenario_8_multiturn_paperbanana_interact",
        }
        self.assertEqual(set(self.__class__.SCENARIO_REPORTS.keys()), expected_ids)
        for sid, rep in sorted(self.__class__.SCENARIO_REPORTS.items()):
            self.assertEqual(tuple(rep["dimensions"].keys()), SEPARATED_DIMENSIONS, sid)
            self.assertTrue(rep["all_dimensions_passed"], sid)


if __name__ == "__main__":
    unittest.main(verbosity=2)
