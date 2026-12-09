#!/usr/bin/env python3
"""
test_v20_data_isolation.py — Workstream A (P0 Real-Data vs. Demo-Data Isolation &
Experimental Plot Integrity) Automated Test Suite for `academic-drawio-figures` v20.

Covers:
  1. Production `scripts/scientific_idioms.py` contains zero internal RNG / fake-data
     generators and strictly raises `ValueError` on `None`/empty data or
     `provenance="generated"`.
  2. Real experimental arrays plot faithfully through `plot_dense_3arm_tsne`,
     `plot_moe_routing_dynamics`, `plot_gradcam_attribution_grid`,
     `plot_rougier_paper_vs_talk_dynamical`, `plot_mirrored_correspondence_bars`,
     and `plot_3d_inflated_cortex` without fabricating `"Our Train"` / `"W/O Train"`,
     random paired lines, or Gaussian Cat/Dog blobs.
  3. `examples/demo_scientific_idioms.py` provides explicit `synthetic_demo` showcase
     builders with canonical `DEMO_METADATA` (`is_demo=True`, `provenance="synthetic_demo"`,
     `demo_notice="Illustrative synthetic data for visual layout demonstration only"`).
  4. `exp_plot_toolkit.validate_plot_data_provenance` enforces Weissgerber statistical
     honesty (blocking scatter/jitter/violin/raincloud from summary-only stats and
     blocking paired lines without `paired_ids`, plus rejecting `provenance="generated"`).
  5. `exp_plot_toolkit.plot_paired_comparison`, `select_variable_colormap`, and
     PlotGen-inspired 3-track `audit_experimental_plot`.
"""

from __future__ import annotations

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
for _p in (SCRIPTS_DIR, EXAMPLES_DIR):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import demo_scientific_idioms as dsi
import exp_plot_toolkit as ept
import scientific_idioms as si
from composite_figure_toolkit import verify_zero_raster_pdf
from palette_themes import audit_colormap_cvd_and_luminance


EXPECTED_DEMO_NOTICE = "Illustrative synthetic data for visual layout demonstration only"


class TestV20DataIsolationAndPlotIntegrity(unittest.TestCase):
    def test_01_scientific_idioms_source_has_zero_rng_or_hardcoded_fake_series(self) -> None:
        src = (SCRIPTS_DIR / "scientific_idioms.py").read_text(encoding="utf-8")
        self.assertNotIn("default_rng", src, "scientific_idioms.py must not contain internal RNG")
        self.assertNotIn("np.random", src, "scientific_idioms.py must not invoke np.random")
        for forbidden_lit in ("cat_blob", "dog_blob", "_draw_cat_dog_scene_contours"):
            self.assertNotIn(forbidden_lit, src, f"Leak of synthetic demo literal {forbidden_lit!r}")

    def test_02_production_idioms_reject_missing_empty_or_generated_data(self) -> None:
        fig, ax = plt.subplots(figsize=(3.2, 2.4))
        fig3, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(7.2, 2.2))
        fig_gc, axes_gc = plt.subplots(2, 3, figsize=(5.4, 3.2))
        fig_r, (ax_rp, ax_rt) = plt.subplots(1, 2, figsize=(5.2, 2.4))
        try:
            # 1. plot_dense_3arm_tsne
            with self.assertRaises(ValueError):
                si.plot_dense_3arm_tsne(ax)
            with self.assertRaises(ValueError):
                si.plot_dense_3arm_tsne(ax, np.zeros((0, 2)), [])
            with self.assertRaises(ValueError):
                si.plot_dense_3arm_tsne(
                    ax,
                    np.array([[0.1, 0.2], [0.3, 0.4]]),
                    ["E0", "E1"],
                    provenance="generated",
                )

            # 2. plot_moe_routing_dynamics
            with self.assertRaises(ValueError):
                si.plot_moe_routing_dynamics(ax1, ax2, ax3)
            with self.assertRaises(ValueError):
                si.plot_moe_routing_dynamics(
                    None, None, ax3,
                    steps=[1, 2, 3],
                    series_dict={"RunA": [0.1, 0.2, 0.3]},
                    provenance="generated",
                )

            # 3. plot_gradcam_attribution_grid
            with self.assertRaises(ValueError):
                si.plot_gradcam_attribution_grid(axes_gc)
            with self.assertRaises(ValueError):
                si.plot_gradcam_attribution_grid(axes_gc, [])
            with self.assertRaises(ValueError):
                si.plot_gradcam_attribution_grid(
                    axes_gc,
                    [[np.ones((4, 4)), np.ones((4, 4)), np.ones((4, 4))]],
                    provenance="generated",
                )
            fig_gc4, axes_gc4 = plt.subplots(1, 4, figsize=(6.0, 1.8))
            try:
                with self.assertRaises(ValueError):
                    si.plot_gradcam_attribution_grid(
                        axes_gc4,
                        [[np.ones((4, 4)), np.ones((4, 4)), np.ones((4, 4))]],
                        include_input_col=True,
                    )
            finally:
                plt.close(fig_gc4)

            # 4. plot_rougier_paper_vs_talk_dynamical
            with self.assertRaises(ValueError):
                si.plot_rougier_paper_vs_talk_dynamical(ax_rp, ax_rt)
            with self.assertRaises(ValueError):
                si.plot_rougier_paper_vs_talk_dynamical(
                    ax_rp, ax_rt,
                    [([0.0, 1.0], [0.1, 0.9])],
                    [([0.0, 1.0], [0.1, 0.9])],
                    provenance="generated",
                )

            # 5. plot_3d_inflated_cortex & plot_mirrored_correspondence_bars
            with self.assertRaises(ValueError):
                si.plot_3d_inflated_cortex(ax)
            with self.assertRaises(ValueError):
                si.plot_3d_inflated_cortex(ax, {"Prefrontal": 0.4}, provenance="generated")
            with self.assertRaises(ValueError):
                si.plot_mirrored_correspondence_bars(ax)
        finally:
            for f in (fig, fig3, fig_gc, fig_r):
                plt.close(f)

    def test_03_real_data_plotting_never_fabricates_series_or_trajectories(self) -> None:
        # 1. Real 4-expert embedding coordinates -> only caller's labels appear
        coords = np.array([
            [-0.8, 0.5], [-0.7, 0.6],
            [0.6, 0.4], [0.7, 0.5],
            [0.1, -0.7], [0.2, -0.8],
            [-0.4, -0.4], [-0.5, -0.3],
        ])
        labels = ["CodeExp", "CodeExp", "MathExp", "MathExp", "BioExp", "BioExp", "SqlExp", "SqlExp"]
        fig, ax = plt.subplots(figsize=(3.2, 2.6))
        res_tsne = si.plot_dense_3arm_tsne(ax, coords, labels)
        self.assertEqual(res_tsne["n_points"], 8)
        self.assertEqual(res_tsne["provenance"], "observed")
        self.assertFalse(res_tsne["is_demo"])
        leg_texts = [t.get_text() for t in ax.get_legend().get_texts()]
        self.assertEqual(leg_texts, ["CodeExp", "MathExp", "BioExp", "SqlExp"])
        all_ax_txt = " ".join(t.get_text() for t in ax.texts)
        self.assertNotIn("OVERLAP", all_ax_txt)
        self.assertNotIn("Expert 29", " ".join(leg_texts))
        plt.close(fig)

        # 2. Real MoE routing dynamics -> only caller's series names appear
        fig_m, (ax_l, ax_s, ax_t) = plt.subplots(1, 3, figsize=(7.5, 2.3))
        steps = np.array([10.0, 20.0, 30.0, 40.0])
        res_moe = si.plot_moe_routing_dynamics(
            ax_l, ax_s, ax_t,
            expert_loads={"DenseRouter": [120, 310, 90, 280], "OrthoRouter": [198, 205, 196, 201]},
            spectrum_series={"OrthoRouter": [0.012, 0.009, 0.007], "DenseRouter": [0.005, 0.003, 0.002]},
            steps=steps,
            series_dict={"OrthoRouter": [0.0020, 0.0025, 0.0029, 0.0032], "DenseRouter": [0.0020, 0.0016, 0.0011, 0.0009]},
        )
        self.assertEqual(res_moe["experts"], 4)
        self.assertEqual(res_moe["steps"], 4)
        self.assertEqual(res_moe["provenance"], "observed")
        self.assertFalse(res_moe["is_demo"])
        train_leg = [t.get_text() for t in ax_t.get_legend().get_texts()]
        self.assertEqual(train_leg, ["OrthoRouter", "DenseRouter"])
        self.assertNotIn("Our Train", " ".join(t.get_text() for t in ax_l.get_legend().get_texts()))
        plt.close(fig_m)

        # 3. Mirrored correspondence bars without paired_parcels draws zero fake parcel lines
        fig_mb, ax_mb = plt.subplots(figsize=(3.4, 2.4))
        res_mb = si.plot_mirrored_correspondence_bars(
            ax_mb,
            groups=["NetA", "NetB"],
            top10_vals=[0.44, 0.39],
            bot10_vals=[0.36, 0.35],
            judge_scores=[0.31, 0.42],
            partial_frac=[0.65, 0.80],
        )
        self.assertFalse(res_mb["has_paired_parcels"])
        # Only 1 line should exist on ax_mb: the axhline(0.0) divider!
        self.assertEqual(len(ax_mb.get_lines()), 1)
        plt.close(fig_mb)

        # 4. Real attribution grid with real 2D image & real attribution heatmaps
        fig_g, axes_g = plt.subplots(1, 3, figsize=(4.8, 1.8))
        real_img = np.linspace(0.1, 0.9, 36).reshape(6, 6)
        attr_m1 = np.eye(6, dtype=float) * 0.8 + 0.1
        attr_m2 = np.flipud(attr_m1)
        res_g = si.plot_gradcam_attribution_grid(
            axes_g,
            [[attr_m1, attr_m2]],
            images=[real_img],
            row_labels=["Sample #42"],
            col_labels=["Observed Input", "Saliency", "Integrated Grad"],
        )
        self.assertEqual(res_g["rows"], 1)
        self.assertEqual(res_g["cols"], 3)
        self.assertEqual(res_g["provenance"], "observed")
        plt.close(fig_g)

    def test_04_demo_scientific_idioms_metadata_and_zero_raster_rendering(self) -> None:
        builders = [
            dsi.demo_dense_3arm_tsne(n_per_expert=60, seed=2025),
            dsi.demo_moe_routing_dynamics(seed=2025),
            dsi.demo_gradcam_attribution_grid(n_grid=16, include_input_col=True),
            dsi.demo_rougier_paper_vs_talk_dynamical(n_trajectories=24, seed=14),
            dsi.demo_mirrored_correspondence_bars(seed=7),
            dsi.demo_correspondence_cards(),
        ]
        for payload in builders:
            self.assertIs(payload.get("is_demo"), True)
            self.assertEqual(payload.get("provenance"), "synthetic_demo")
            self.assertEqual(payload.get("demo_notice"), EXPECTED_DEMO_NOTICE)
            self.assertEqual(payload.get("data_meta", {}).get("provenance"), "synthetic_demo")

        with tempfile.TemporaryDirectory() as td:
            pdf_p = Path(td) / "demo_check.pdf"
            fig = plt.figure(figsize=(8.0, 4.5))
            ax_t = fig.add_axes([0.05, 0.55, 0.26, 0.38])
            r1 = si.plot_dense_3arm_tsne(ax_t, dsi.demo_dense_3arm_tsne(n_per_expert=40))
            self.assertTrue(r1["is_demo"])
            self.assertEqual(r1["provenance"], "synthetic_demo")

            ax_l = fig.add_axes([0.38, 0.55, 0.25, 0.38])
            ax_s = fig.add_axes([0.70, 0.55, 0.25, 0.38])
            ax_tr = fig.add_axes([0.05, 0.08, 0.26, 0.36])
            r2 = si.plot_moe_routing_dynamics(ax_l, ax_s, ax_tr, dsi.demo_moe_routing_dynamics())
            self.assertTrue(r2["is_demo"])

            axes_gc = np.empty((2, 4), dtype=object)
            for rr in range(2):
                for cc in range(4):
                    axes_gc[rr, cc] = fig.add_axes([0.38 + cc * 0.14, 0.26 - rr * 0.18, 0.12, 0.15])
            r3 = si.plot_gradcam_attribution_grid(axes_gc, dsi.demo_gradcam_attribution_grid(n_grid=12))
            self.assertTrue(r3["is_demo"])

            fig.savefig(pdf_p, format="pdf")
            plt.close(fig)
            vpdf = verify_zero_raster_pdf(pdf_p)
            self.assertTrue(vpdf["pure_vector_ok"], f"Expected 0 rasters in demo PDF: {vpdf}")

    def test_05_validate_plot_data_provenance_enforces_weissgerber_honesty(self) -> None:
        summary_only = {
            "groups": {
                "Baseline": {"mean": 71.4, "std": 3.2, "ci": 1.8},
                "Ours": {"mean": 78.9, "std": 2.7, "ci": 1.5},
            },
            "provenance": "observed",
        }
        for bad_kind in ("scatter", "raw_scatter", "jitter", "violin", "raincloud", "boxplot", "paired_lines", "paired_comparison"):
            with self.subTest(bad_kind=bad_kind):
                with self.assertRaises(ValueError):
                    ept.validate_plot_data_provenance(summary_only, bad_kind)

        # Honest summary encoding passes cleanly
        ok_sum = ept.validate_plot_data_provenance(summary_only, "ci_forest")
        self.assertTrue(ok_sum["valid"])
        self.assertEqual(ok_sum["data_granularity"], "summary_only")
        self.assertFalse(ok_sum["has_raw_values"])

        # Raw observations without paired_ids pass raincloud/violin, but fail paired_lines
        raw_unpaired = {
            "raw_values": {
                "Baseline": [70.1, 72.4, 69.8, 73.3],
                "Ours": [77.5, 79.2, 78.8, 80.1],
            },
            "provenance": "observed",
        }
        ok_rain = ept.validate_plot_data_provenance(raw_unpaired, "raincloud")
        self.assertTrue(ok_rain["valid"])
        self.assertEqual(ok_rain["data_granularity"], "raw_observations")
        with self.assertRaises(ValueError):
            ept.validate_plot_data_provenance(raw_unpaired, "paired_lines")

        # Raw paired observations with valid unique paired_ids pass paired_comparison
        raw_paired = {
            "before": [70.1, 72.4, 69.8, 73.3],
            "after": [77.5, 79.2, 78.8, 80.1],
            "paired_ids": ["subj_1", "subj_2", "subj_3", "subj_4"],
            "provenance": "observed",
        }
        ok_pair = ept.validate_plot_data_provenance(raw_paired, "paired_comparison")
        self.assertTrue(ok_pair["valid"])
        self.assertTrue(ok_pair["has_paired_ids"])
        self.assertEqual(ok_pair["data_granularity"], "raw_paired")

        # Duplicate paired_ids or generated provenance strictly fail
        with self.assertRaises(ValueError):
            ept.validate_plot_data_provenance(
                {**raw_paired, "paired_ids": ["s1", "s1", "s3", "s4"]},
                "paired_comparison",
            )
        with self.assertRaises(ValueError):
            ept.validate_plot_data_provenance(
                {**raw_paired, "provenance": "generated"},
                "paired_comparison",
            )

    def test_06_select_variable_colormap_by_variable_nature_without_2hue_cap(self) -> None:
        cat6 = ept.select_variable_colormap("categorical", n_categories=6, cvd_safe=True)
        self.assertEqual(cat6["var_kind"], "categorical")
        self.assertEqual(len(cat6["colors"]), 6)
        self.assertEqual(cat6["n_distinct_colors"], 6)
        self.assertFalse(cat6["two_hue_cap_applied"])
        self.assertEqual(cat6["color_semantics"], "categorical_multi")

        cat10 = ept.select_variable_colormap("categorical", n_categories=10, cvd_safe=True)
        self.assertEqual(len(cat10["colors"]), 10)
        self.assertEqual(cat10["n_distinct_colors"], 10)
        self.assertFalse(cat10["two_hue_cap_applied"])

        for vk, expected_cmap in (
            ("sequential", "batlow"),
            ("diverging", "vik"),
            ("cyclic", "romao"),
        ):
            spec = ept.select_variable_colormap(vk, n_categories=5, cvd_safe=True)
            self.assertEqual(spec["name"], expected_cmap)
            self.assertTrue(spec["cvd_safe"])
            self.assertFalse(spec["two_hue_cap_applied"])
            cvd_audit = audit_colormap_cvd_and_luminance(spec["name"], kind=vk)
            self.assertTrue(cvd_audit["passed"], f"{vk} colormap failed CVD audit: {cvd_audit}")

        with self.assertRaises(ValueError):
            ept.select_variable_colormap("unknown_kind")

    def test_07_paired_comparison_and_plotgen_3track_experimental_audit(self) -> None:
        tasks = ["GSM8K", "MATH", "MMLU", "HumanEval", "GPQA"]
        before = [74.2, 46.5, 78.0, 79.4, 44.8]
        after = [82.6, 55.4, 82.1, 74.1, 52.0]

        # 1. Valid slope paired comparison passes all 3 audit tracks
        fig, ax = plt.subplots(figsize=(3.4, 2.5))
        res_p = ept.plot_paired_comparison(
            ax,
            before,
            after,
            labels=tasks,
            paired_ids=tasks,
            cond_names=("Dense Base", "Ours"),
            ylabel="Task Accuracy",
            unit="%",
        )
        self.assertEqual(res_p["n"], 5)
        self.assertEqual(res_p["n_improved"], 4)
        self.assertEqual(res_p["n_degraded"], 1)

        audit_ok = ept.audit_experimental_plot(
            ax,
            expected_data={
                "before": before,
                "after": after,
                "labels": tasks,
                "cond_names": ("Dense Base", "Ours"),
                "unit": "%",
            },
        )
        self.assertTrue(audit_ok["passed"], f"Expected clean pass, got {audit_ok}")
        self.assertTrue(audit_ok["numeric_fidelity"]["passed"])
        self.assertTrue(audit_ok["text_and_units"]["passed"])
        self.assertTrue(audit_ok["visual_clarity"]["passed"])
        self.assertAlmostEqual(audit_ok["numeric_fidelity"]["max_abs_error"], 0.0, places=6)

        # 2. Numeric tampering caught by Track 1 (numeric_fidelity)
        audit_bad_num = ept.audit_experimental_plot(
            ax,
            expected_data={"before": before, "after": [99.9, 55.4, 82.1, 74.1, 52.0]},
        )
        self.assertFalse(audit_bad_num["passed"])
        self.assertFalse(audit_bad_num["numeric_fidelity"]["passed"])

        # 3. Missing expected unit / bare uninformative axis label caught by Track 2 (text_and_units)
        ax.set_ylabel("y")
        audit_bad_txt = ept.audit_experimental_plot(ax, expected_data={"before": before, "after": after, "unit": "ms"})
        self.assertFalse(audit_bad_txt["passed"])
        self.assertFalse(audit_bad_txt["text_and_units"]["passed"])
        plt.close(fig)

        # 4. Difference mode also passes numeric & text/visual checks
        fig_d, ax_d = plt.subplots(figsize=(3.4, 2.3))
        res_d = ept.plot_paired_comparison(
            ax_d, before, after, labels=tasks, mode="difference", ylabel="Accuracy Gain", unit="%"
        )
        self.assertEqual(res_d["mode"], "difference")
        audit_d = ept.audit_experimental_plot(
            ax_d,
            expected_data={"before": before, "after": after, "labels": tasks, "unit": "%"},
        )
        self.assertTrue(audit_d["passed"], f"Difference mode failed audit: {audit_d}")

        # 5. Severe text-vs-text overlap caught by Track 3 (visual_clarity)
        ax_d.text(0.5, 0.5, "COLLIDING LABEL ALPHA", transform=ax_d.transAxes, ha="center", va="center", fontsize=9.0)
        ax_d.text(0.5, 0.5, "COLLIDING LABEL BETA", transform=ax_d.transAxes, ha="center", va="center", fontsize=9.0)
        audit_ov = ept.audit_experimental_plot(ax_d)
        self.assertFalse(audit_ov["passed"])
        self.assertFalse(audit_ov["visual_clarity"]["passed"])
        self.assertGreaterEqual(audit_ov["visual_clarity"]["text_overlap_count"], 1)
        plt.close(fig_d)

    def test_08_all_updated_example_build_scripts_import_cleanly(self) -> None:
        import importlib

        for mod_name in (
            "demo_scientific_idioms",
            "build_v17_xin_da_ya_showcases",
            "build_v18_classic_ai_plates",
            "build_v18_moe_oral_plate",
            "build_v18_neurocogmap_plates",
            "build_v18_xin_da_ya_masterclass",
        ):
            mod = importlib.import_module(mod_name)
            self.assertIsNotNone(mod)


if __name__ == "__main__":
    unittest.main()
