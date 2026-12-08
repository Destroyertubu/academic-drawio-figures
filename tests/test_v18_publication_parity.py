#!/usr/bin/env python3
"""
test_v18_publication_parity.py — Automated Regression & Publication Visual Parity
Test Suite for `academic-drawio-figures` v18.

Verifies:
  1. All 6 full-scale v18 benchmark plates exist and are 100% pure-vector
     (`0` PyMuPDF `/Image` XObjects, `0` raw `/Subtype /Image`, `0` `<image>` in SVG)
     with rich vector geometry (`drawings >= 200` on Draw.io plates, `>= 4,000` on
     scientific/cortical/manifold plates).
  2. Both v18 native editable `.drawio` plates (`v18_classic_ai_unet_resnet_transformer.drawio`
     and `v18_classic_ai_clip_and_gradcam.drawio`) pass `validate_drawio == []`,
     `cartoon_score == 0`, `crowded_cell_count == 0`, and positive craft check
     `visual_craft_metrics["craft_tier"] == "high"`.
  3. All 9 new v18 Draw.io primitives (`78` total `add_*` methods) & 14 new
     `scientific_idioms.py` pure-vector idioms execute cleanly.
  4. `exp_plot_toolkit.plot_cortical_or_functional_map` defaults to `style="inflated_3d"`
     (`n_triangles >= 2000`) while keeping backward-compatible `parcel_scores`.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import fitz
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
import scientific_idioms as si
from composite_figure_toolkit import verify_zero_raster_pdf


V18_PLATES = [
    ("v18_neurocogmap_overview_and_structure", 5000, True, "composite"),
    ("v18_neurocogmap_hallucination_and_cortex", 10000, True, "composite"),
    ("v18_moe_oral_optimization_to_evidence", 2500, True, "composite"),
    ("v18_classic_ai_unet_resnet_transformer", 200, False, "architecture"),
    ("v18_classic_ai_clip_and_gradcam", 3000, True, "architecture"),
    ("v18_xin_da_ya_methodology_masterclass", 3500, True, "composite"),
]


class TestV18PublicationParity(unittest.TestCase):
    def test_01_all_six_v18_plates_pure_vector_and_rich(self) -> None:
        for stem, min_drawings, has_svg, _genre in V18_PLATES:
            pdf_p = EXAMPLES_DIR / f"{stem}.pdf"
            png_p = EXAMPLES_DIR / f"{stem}.png"
            self.assertTrue(pdf_p.exists(), f"Missing PDF: {pdf_p}")
            self.assertTrue(png_p.exists(), f"Missing PNG: {png_p}")
            vpdf = verify_zero_raster_pdf(pdf_p)
            self.assertTrue(vpdf["pure_vector_ok"], f"{stem} failed pure_vector_ok: {vpdf}")
            self.assertEqual(vpdf["pdf_images"], 0, f"{stem} has raster fitz images")
            self.assertEqual(vpdf["raw_image_xobjects"], 0, f"{stem} has raw /Subtype /Image")
            self.assertGreaterEqual(
                vpdf["pdf_drawings"], min_drawings,
                f"{stem} drawing count {vpdf['pdf_drawings']} below parity floor {min_drawings}",
            )
            if has_svg:
                svg_p = EXAMPLES_DIR / f"{stem}.svg"
                self.assertTrue(svg_p.exists(), f"Missing SVG: {svg_p}")
                self.assertEqual(svg_p.read_text(encoding="utf-8").count("<image"), 0, f"{stem}.svg has <image>")

    def test_02_v18_editable_drawio_plates_zero_defects_high_craft(self) -> None:
        for stem in ("v18_classic_ai_unet_resnet_transformer", "v18_classic_ai_clip_and_gradcam"):
            d_p = EXAMPLES_DIR / f"{stem}.drawio"
            self.assertTrue(d_p.exists(), f"Missing drawio: {d_p}")
            issues = dt.validate_drawio(str(d_p))
            self.assertEqual(issues, [], f"{stem} validation issues: {issues}")
            qa = dt.audit_academic_quality(str(d_p), figure_genre="ai_mechanism")
            self.assertEqual(qa["cartoon_score"], 0, f"{stem} cartoon_score={qa['cartoon_score']}")
            self.assertEqual(qa["crowded_cell_count"], 0, f"{stem} crowded_cell_count={qa['crowded_cell_count']}")
            craft = qa["visual_craft_metrics"]
            self.assertEqual(craft["craft_tier"], "high", f"{stem} craft={craft}")
            self.assertFalse(craft["box_only_monotony_risk"], f"{stem} box_only_monotony_risk=True")

    def test_03_drawio_v18_primitive_count_and_apis(self) -> None:
        add_methods = [m for m in dir(dt.DrawioBuilder) if m.startswith("add_")]
        self.assertGreaterEqual(len(add_methods), 78, f"Expected >=78 add_* methods, found {len(add_methods)}")
        for req in (
            "add_trapezoid_encoder",
            "add_vector_rail",
            "add_fork_fan_edges",
            "add_stacked_card_deck",
            "add_unet_paired_stage",
            "add_isometric_plane_stack",
            "add_isometric_hierarchy_pyramid",
            "add_transformer_block",
            "add_sine_pe_node",
        ):
            self.assertTrue(hasattr(dt.DrawioBuilder, req), f"Missing DrawioBuilder.{req}")

    def test_04_3d_inflated_cortex_default_and_zero_raster(self) -> None:
        fig, ax = plt.subplots(figsize=(3.2, 2.2))
        res = ept.plot_cortical_or_functional_map(
            ax,
            {"Prefrontal": 0.48, "Temporal": 0.52, "Occipital": -0.35},
            view="lateral", hemisphere="LH", cmap="neurocog_div",
        )
        self.assertGreaterEqual(res["n_triangles"], 2000)
        self.assertIn("parcel_scores", res)
        self.assertAlmostEqual(res["parcel_scores"]["Prefrontal"], 0.48, places=4)
        plt.close(fig)

    def test_05_scientific_idioms_exports_present(self) -> None:
        for fn in (
            "plot_3d_inflated_cortex",
            "plot_circular_chord_connectome",
            "plot_alluvial_sankey_flow",
            "plot_layer_parcel_bubble_matrix",
            "plot_radial_polar_grouped_bars",
            "plot_ci_forest_shift",
            "plot_mirrored_correspondence_bars",
            "plot_split_lower_triangle_rsa_pair",
            "plot_correspondence_card_grid",
            "plot_isometric_layer_stack",
            "plot_isometric_hierarchy_pyramid",
            "plot_venn_specialization_contrast",
            "plot_dense_3arm_tsne",
            "plot_moe_routing_dynamics",
            "plot_rougier_paper_vs_talk_dynamical",
            "plot_gradcam_attribution_grid",
            "draw_standalone_vector_colorbar",
        ):
            self.assertTrue(hasattr(si, fn), f"Missing scientific_idioms.{fn}")
            self.assertTrue(hasattr(ept, fn), f"Missing exp_plot_toolkit re-export {fn}")

    def test_06_all_six_v18_plates_pass_two_sided_spatial_balance(self) -> None:
        """Law 22 Goldilocks Gate: every flagship plate sits in `balanced` (neither sparse nor cramped!)."""
        for stem, _min_d, _has_svg, genre in V18_PLATES:
            png_p = EXAMPLES_DIR / f"{stem}.png"
            bal = ept.audit_spatial_balance(png_p, genre=genre)
            self.assertEqual(
                bal["status"], "balanced",
                f"{stem} failed Goldilocks spatial balance ({genre}): "
                f"status={bal['status']} sparse={bal['sparse_issues']} cramped={bal['cramped_issues']}",
            )
            self.assertTrue(bal["balanced"], f"{stem} balanced flag False")
            self.assertEqual(bal["sparse_issues"], [], f"{stem} sparse_issues={bal['sparse_issues']}")
            self.assertEqual(bal["cramped_issues"], [], f"{stem} cramped_issues={bal['cramped_issues']}")

    def test_07_spatial_balance_auditor_catches_both_extremes(self) -> None:
        """Anti-Pendulum Verification: catches `too_sparse`, `too_cramped`, and `mixed_imbalance`."""
        import tempfile
        from PIL import Image, ImageDraw

        with tempfile.TemporaryDirectory() as td:
            # 1. Realistic sparse / anemic layout: 4 small boxes near corners, vast empty white desert
            sparse_p = Path(td) / "sparse.png"
            im_s = Image.new("RGB", (800, 600), (255, 255, 255))
            dr_s = ImageDraw.Draw(im_s)
            for box in ([40, 40, 140, 95], [660, 40, 760, 95], [40, 505, 140, 560], [660, 505, 760, 560]):
                dr_s.rectangle(box, fill=(255, 255, 255), outline=(30, 40, 55), width=2)
            im_s.save(sparse_p)
            r_sparse = ept.audit_spatial_balance(sparse_p, genre="composite")
            self.assertEqual(r_sparse["status"], "too_sparse", f"Expected too_sparse, got {r_sparse}")
            self.assertTrue(len(r_sparse["sparse_issues"]) >= 1)
            self.assertEqual(r_sparse["cramped_issues"], [])
            self.assertFalse(r_sparse["balanced"])

            # 2. Artificially crammed wall-to-wall canvas: zero breathing room, heavy ink everywhere
            cramp_p = Path(td) / "cramped.png"
            im_c = Image.new("RGB", (800, 600), (255, 255, 255))
            dr_c = ImageDraw.Draw(im_c)
            for y in range(2, 598, 12):
                dr_c.rectangle([2, y, 798, y + 7], fill=(45, 65, 95), outline=(15, 20, 30), width=1)
            im_c.save(cramp_p)
            r_cramp = ept.audit_spatial_balance(cramp_p, genre="composite")
            self.assertEqual(r_cramp["status"], "too_cramped", f"Expected too_cramped, got {r_cramp}")
            self.assertTrue(len(r_cramp["cramped_issues"]) >= 1)
            self.assertEqual(r_cramp["sparse_issues"], [])
            self.assertFalse(r_cramp["balanced"])

            # 3. Mixed imbalance: one tiny dense dark island marooned inside an empty white sea
            mix_p = Path(td) / "mixed.png"
            im_m = Image.new("RGB", (800, 600), (255, 255, 255))
            dr_m = ImageDraw.Draw(im_m)
            dr_m.rectangle([340, 260, 460, 340], fill=(120, 140, 165), outline=(20, 30, 45), width=2)
            im_m.save(mix_p)
            r_mix = ept.audit_spatial_balance(mix_p, genre="composite")
            self.assertEqual(r_mix["status"], "mixed_imbalance", f"Expected mixed_imbalance, got {r_mix}")
            self.assertTrue(len(r_mix["sparse_issues"]) >= 1 and len(r_mix["cramped_issues"]) >= 1)
            self.assertFalse(r_mix["balanced"])

    def test_08_correspondence_idiom_forbids_prose_only_cards(self) -> None:
        """Anti-Prose-Box Gate: case-study correspondence panels must embed visual evidence triads."""
        fig, ax = plt.subplots(figsize=(5.0, 3.2))
        res = si.plot_correspondence_card_grid(ax, [
            {
                "badge": "A", "title": "Dorsal Attention", "subtitle": "Spatial layout",
                "left_hdr": "RH_DorsAttn_Post_3", "left_name": "Visuospatial WM",
                "right_hdr": "LLM_Parcel_147", "right_name": "Spatial Reason.",
                "rank": "1", "sim": "0.734",
            },
            {
                "badge": "B", "title": "Control System", "subtitle": "Conflict monitor",
                "left_hdr": "RH_Cont_Par_1", "left_name": "Executive Monitor",
                "right_hdr": "LLM_Parcel_158", "right_name": "Conflict Detect.",
                "rank": "2", "sim": "0.741",
            },
        ], ncols=1)
        self.assertFalse(res["has_prose_only_cards"])
        self.assertGreaterEqual(res["visual_elements"], 6)
        self.assertGreaterEqual(len(ax.child_axes), 6)
        plt.close(fig)


if __name__ == "__main__":
    unittest.main()
