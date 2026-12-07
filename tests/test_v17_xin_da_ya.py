"""Regression and quality tests for the v17 (信·达·雅) showcases and auditing suite."""

from __future__ import annotations

from pathlib import Path
import re
import sys
import unittest

import fitz

SKILL_DIR = Path(__file__).resolve().parents[1]
EXAMPLES_DIR = SKILL_DIR / "examples"
SCRIPTS_DIR = SKILL_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from composite_figure_toolkit import (  # noqa: E402
    audit_mobile_and_talk_readability,
    verify_zero_raster_pdf,
)
from drawio_toolkit import (  # noqa: E402
    audit_academic_quality,
    validate_drawio,
)
from palette_themes import (  # noqa: E402
    SCIENTIFIC_COLORMAPS,
    audit_colormap_cvd_and_luminance,
)


V17_SHOWCASE_STEMS = (
    "v17_neurocogmap_cognitive_composite",
    "v17_classic_ai_and_moe_da",
    "v17_xin_statistical_and_embedding_honesty",
    "v17_da_ya_medium_and_crameri_color",
)

V17_DRAWIO_GENRES = (
    ("v17_neurocogmap_cognitive_composite.drawio", "cognitive_composite"),
    ("v17_classic_ai_and_moe_da.drawio", "ai_mechanism"),
)


class V17XinDaYaTests(unittest.TestCase):
    def test_all_four_v17_pdfs_exist_and_contain_zero_raster_images(self) -> None:
        for stem in V17_SHOWCASE_STEMS:
            with self.subTest(showcase=stem):
                pdf_path = EXAMPLES_DIR / f"{stem}.pdf"
                svg_path = EXAMPLES_DIR / f"{stem}.svg"
                png_path = EXAMPLES_DIR / f"{stem}.png"

                self.assertTrue(pdf_path.is_file(), f"Missing PDF: {pdf_path}")
                self.assertTrue(svg_path.is_file(), f"Missing SVG: {svg_path}")
                self.assertTrue(png_path.is_file(), f"Missing PNG: {png_path}")

                # 1. Raw PDF byte scan for /Subtype /Image XObjects
                raw_bytes = pdf_path.read_bytes()
                self.assertTrue(raw_bytes.startswith(b"%PDF-"), f"Invalid PDF header: {pdf_path}")
                raw_image_hits = re.findall(rb"/Subtype\s*/Image\b", raw_bytes)
                self.assertEqual(len(raw_image_hits), 0, f"Raster /Image XObject found in {pdf_path.name}")

                # 2. PyMuPDF (fitz) page & image XObject inspection
                doc = fitz.open(str(pdf_path))
                try:
                    self.assertEqual(len(doc), 1, f"Expected 1-page PDF for {pdf_path.name}")
                    page = doc[0]
                    self.assertEqual(len(page.get_images()), 0, f"fitz detected raster images in {pdf_path.name}")
                    self.assertGreater(len(page.get_drawings()), 50, f"Too few vector drawings in {pdf_path.name}")
                finally:
                    doc.close()

                # 3. Toolkit verifier + SVG pure-vector check
                rep = verify_zero_raster_pdf(pdf_path, strict=True)
                self.assertTrue(rep["pure_vector_ok"])
                self.assertEqual(rep["pdf_images"], 0)
                self.assertEqual(rep["raw_image_xobjects"], 0)

                svg_text = svg_path.read_text(encoding="utf-8")
                self.assertIsNone(
                    re.search(r"<image\b", svg_text, flags=re.IGNORECASE),
                    f"Embedded <image> tag found in {svg_path.name}",
                )

    def test_v17_drawio_files_pass_validation_and_academic_quality(self) -> None:
        for filename, genre in V17_DRAWIO_GENRES:
            with self.subTest(drawio=filename, genre=genre):
                drawio_path = EXAMPLES_DIR / filename
                self.assertTrue(drawio_path.is_file(), f"Missing Draw.io source: {drawio_path}")

                val_res = validate_drawio(drawio_path)
                if isinstance(val_res, dict):
                    ok = bool(val_res.get("ok", False))
                    issues = val_res.get("issues", [])
                else:
                    issues = list(val_res)
                    ok = len(issues) == 0
                self.assertTrue(ok, f"{filename} failed validate_drawio: {issues}")

                aq = audit_academic_quality(drawio_path, figure_genre=genre)
                self.assertEqual(aq.get("figure_genre"), genre)
                self.assertEqual(
                    aq.get("cartoon_score"),
                    0,
                    f"{filename} triggered cartoon look: {aq.get('cartoon_triggers')}",
                )
                self.assertFalse(
                    bool(aq.get("text_crowding_warning")),
                    f"{filename} triggered text crowding: {aq.get('crowded_cells')}",
                )

    def test_crameri_colormaps_pass_and_jet_fails_cvd_luminance_audit(self) -> None:
        for cmap_name in ("batlow", "vik", "roma", "lipari"):
            with self.subTest(cmap=cmap_name):
                self.assertIn(cmap_name, SCIENTIFIC_COLORMAPS)
                kind = str(SCIENTIFIC_COLORMAPS[cmap_name]["kind"])
                res = audit_colormap_cvd_and_luminance(cmap_name, kind=kind)
                self.assertTrue(
                    bool(res.get("passed")),
                    f"Crameri colormap {cmap_name!r} ({kind}) unexpectedly failed: {res}",
                )
                self.assertEqual(res.get("warnings"), [])

        jet_res = audit_colormap_cvd_and_luminance("jet", kind="sequential")
        self.assertFalse(bool(jet_res.get("passed")), f"Rainbow 'jet' must fail scientific audit: {jet_res}")
        self.assertGreater(len(jet_res.get("warnings", [])), 0)

    def test_mobile_and_talk_readability_auditor_runs_cleanly(self) -> None:
        for stem in V17_SHOWCASE_STEMS:
            pdf_path = EXAMPLES_DIR / f"{stem}.pdf"
            with self.subTest(showcase=stem):
                rep_mobile = audit_mobile_and_talk_readability(pdf_path, medium="social_mobile")
                self.assertEqual(rep_mobile["medium"], "social_mobile")
                self.assertEqual(rep_mobile["viewport_logical_px"], 390)
                self.assertIn(
                    rep_mobile["grade"],
                    ("A_native_glanceable", "B_legible_standard", "C_dense_print_pinch_zoom", "F_illegible"),
                )
                self.assertGreater(rep_mobile["contrast_ratio"], 4.5)
                self.assertIsNotNone(rep_mobile["effective_median_css_px"])

        rep_talk = audit_mobile_and_talk_readability(
            EXAMPLES_DIR / "v17_da_ya_medium_and_crameri_color.pdf",
            medium="talk",
        )
        self.assertEqual(rep_talk["medium"], "talk")
        self.assertEqual(rep_talk["viewport_logical_px"], 960)
        self.assertGreater(rep_talk["stroke_survival_ratio"], 0.5)


if __name__ == "__main__":
    unittest.main()
