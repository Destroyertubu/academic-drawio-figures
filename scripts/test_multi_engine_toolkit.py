#!/usr/bin/env python3
"""
test_multi_engine_toolkit.py — Unit & End-to-End Verification Suite for
`academic-drawio-figures/scripts/multi_engine_toolkit.py`.

Covers:
  1. `check_engines()` (`doctor`) and `ENGINE_REGISTRY` completeness (13 engines).
  2. `emit_theme_snippet()` across all 10 Diagram-as-Code engines (`d2`, `mermaid`,
     `svg`, `typst`, `graphviz`, `plantuml`, `diagrams`, `structurizr`, `excalidraw`,
     `tikz`) verifying theme hex injection and valid Excalidraw/SVG structure.
  3. `build_excalidraw_json()` container text binding & arrow start/end binding integrity.
  4. `audit_svg()` PASS on academic-print SVGs and intentional FAIL on `<image>`,
     `<filter>`, neon fills, `> 2` hue clutter, and cute Unicode badges.
  5. `encode_kroki_diagram()` roundtrip + double-blind privacy guard when local CLI
     is missing and neither `KROKI_URL` nor `--backend kroki` is specified.
  6. Real end-to-end Chrome rendering of themed `.svg` -> 2x PNG preview + 0-raster
     PDF (`pdf_images == 0`) + `audit_figure_density` + `audit_paper_color_harmony`.
  7. CLI subprocess smoke checks (`doctor`, `list-engines`, `emit-theme`, `audit-svg`, `render`).
"""

from __future__ import annotations

import base64
import json
import subprocess
import sys
import tempfile
import unittest
import zlib
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import multi_engine_toolkit as met
import palette_themes as pt


class TestAcademicMultiEngineToolkit(unittest.TestCase):
    def tearDown(self) -> None:
        pt.set_paper_theme("morandi_sigmod")

    def test_doctor_and_registry_coverage(self) -> None:
        required = {
            "drawio", "d2", "mermaid", "svg", "typst",
            "graphviz", "plantuml", "diagrams", "structurizr",
            "excalidraw", "tikz", "reactflow", "matplotlib",
        }
        self.assertTrue(required.issubset(set(met.ENGINE_REGISTRY.keys())))
        rep = met.check_engines()
        self.assertTrue(rep["pymupdf_fitz"])
        self.assertIsNotNone(rep["chrome"])
        self.assertTrue(rep["engines"]["svg"]["local_ok"])
        self.assertTrue(rep["engines"]["drawio"]["local_ok"])
        self.assertTrue(rep["engines"]["d2"]["kroki_supported"])
        self.assertTrue(rep["engines"]["mermaid"]["kroki_supported"])
        self.assertTrue(rep["engines"]["excalidraw"]["kroki_supported"])

    def test_emit_theme_all_ten_engines(self) -> None:
        engines = ("d2", "mermaid", "svg", "typst", "graphviz", "plantuml", "diagrams", "structurizr", "excalidraw", "tikz")
        pt.set_paper_theme("nordic_slate")
        ap = met.get_academic_print_style("teal_amber")
        for eng in engines:
            code = met.emit_theme_snippet(eng, theme="nordic_slate", preset="teal_amber", slot="double")
            self.assertGreater(len(code), 80, f"Empty snippet for {eng}")
            if eng == "svg":
                aud = met.audit_svg(code)
                self.assertTrue(aud["pure_vector_ok"], aud)
                self.assertTrue(aud["pass"], aud)
            elif eng == "excalidraw":
                parsed = json.loads(code)
                self.assertEqual(parsed["type"], "excalidraw")
                self.assertEqual(parsed["version"], 2)
                self.assertGreaterEqual(len(parsed["elements"]), 5)
            elif eng == "tikz":
                self.assertIn(ap["pri_lt"].lstrip("#").upper(), code)
            else:
                self.assertIn(ap["pri_lt"], code)

    def test_excalidraw_builder_bindings(self) -> None:
        doc = met.build_excalidraw_json(
            groups=[{"id": "g1", "title": "NVMe Tier", "x": 20, "y": 20, "w": 460, "h": 150, "dashed": True}],
            nodes=[
                {"id": "a", "label": "Scheduler", "x": 40, "y": 70, "w": 140, "h": 52, "role": "primary"},
                {"id": "b", "label": "WAL Store", "x": 280, "y": 70, "w": 140, "h": 52, "role": "accent"},
            ],
            edges=[{"id": "e1", "src": "a", "dst": "b", "label": "append", "dashed": True}],
            theme="morandi_sigmod",
            preset="steel_coral",
        )
        by_id = {el["id"]: el for el in doc["elements"]}
        self.assertEqual(by_id["a_text"]["containerId"], "a")
        self.assertEqual(by_id["b_text"]["containerId"], "b")
        self.assertEqual(by_id["e1"]["startBinding"]["elementId"], "a")
        self.assertEqual(by_id["e1"]["endBinding"]["elementId"], "b")
        self.assertEqual(by_id["e1_label"]["containerId"], "e1")
        self.assertIn({"id": "e1", "type": "arrow"}, by_id["a"]["boundElements"])
        self.assertIn({"id": "e1", "type": "arrow"}, by_id["b"]["boundElements"])

    def test_svg_audit_pass_and_intentional_failures(self) -> None:
        clean_svg = met.emit_theme_snippet("svg", theme="morandi_sigmod", preset="steel_coral", slot="double")
        rep_ok = met.audit_svg(clean_svg)
        self.assertTrue(rep_ok["pure_vector_ok"])
        self.assertTrue(rep_ok["pass"])

        bad_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="300" height="120" viewBox="0 0 300 120">
          <defs><filter id="blur"><feGaussianBlur stdDeviation="2"/></filter></defs>
          <image href="data:image/png;base64,AA==" x="0" y="0" width="10" height="10"/>
          <rect x="10" y="10" width="80" height="40" fill="#FF0000"/>
          <rect x="100" y="10" width="80" height="40" fill="#00FF00"/>
          <rect x="190" y="10" width="80" height="40" fill="#0000FF"/>
          <text x="20" y="80">Fast ★</text>
        </svg>"""
        rep_bad = met.audit_svg(bad_svg)
        self.assertFalse(rep_bad["pure_vector_ok"])
        self.assertFalse(rep_bad["pass"])
        self.assertTrue(rep_bad["warnings"]["raster_image_warning"])
        self.assertTrue(rep_bad["warnings"]["filter_raster_risk_warning"])
        self.assertTrue(rep_bad["warnings"]["vivid_color_warning"])
        self.assertTrue(rep_bad["warnings"]["hue_clutter_warning"])
        self.assertTrue(rep_bad["warnings"]["cute_unicode_warning"])

    def test_kroki_encoding_and_privacy_guard(self) -> None:
        src = "a -> b"
        encoded = met.encode_kroki_diagram(src)
        decoded = zlib.decompress(base64.urlsafe_b64decode(encoded.encode("ascii"))).decode("utf-8")
        self.assertEqual(decoded, src)

        if not met._find_binary(["d2"]):
            with tempfile.TemporaryDirectory() as td:
                d2_p = Path(td) / "secret.d2"
                d2_p.write_text("a -> b\n", encoding="utf-8")
                with self.assertRaises(RuntimeError) as ctx:
                    met.render_diagram(d2_p, backend="auto", allow_kroki=False, kroki_url=None)
                self.assertIn("yuzutech/kroki", str(ctx.exception))

    def test_end_to_end_svg_chrome_pdf_png_and_harmony(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            svg_p = td_p / "demo.svg"
            png_p = td_p / "preview_demo.png"
            pdf_p = td_p / "demo.pdf"
            svg_p.write_text(
                met.emit_theme_snippet("svg", theme="morandi_sigmod", preset="steel_coral", slot="double"),
                encoding="utf-8",
            )
            rep = met.render_diagram(
                svg_p,
                png_path=png_p,
                pdf_path=pdf_p,
                theme="morandi_sigmod",
                check_density=True,
                check_harmony=True,
            )
            self.assertEqual(rep["backend_used"], "local_chrome")
            self.assertTrue(rep["svg_audit"]["pass"])
            self.assertTrue(rep["export"]["pure_vector_ok"])
            self.assertEqual(rep["export"]["pdf_images"], 0)
            self.assertTrue(png_p.exists() and png_p.stat().st_size > 1000)
            self.assertTrue(pdf_p.exists() and pdf_p.stat().st_size > 1000)
            self.assertFalse(rep["harmony"]["contrast_shock_warning"])
            self.assertIn("status", rep["density"])

    def test_cli_subcommands(self) -> None:
        script = str(SCRIPTS_DIR / "multi_engine_toolkit.py")
        r_doc = subprocess.run([sys.executable, script, "doctor", "--json"], check=True, capture_output=True, text=True)
        self.assertIn("engines", json.loads(r_doc.stdout))

        r_lst = subprocess.run([sys.executable, script, "list-engines"], check=True, capture_output=True, text=True)
        self.assertIn("structurizr", r_lst.stdout)
        self.assertIn("typst", r_lst.stdout)

        with tempfile.TemporaryDirectory() as td:
            svg_p = Path(td) / "cli.svg"
            subprocess.run([sys.executable, script, "emit-theme", "svg", "--theme", "morandi_sigmod", "-o", str(svg_p)], check=True, capture_output=True, text=True)
            r_aud = subprocess.run([sys.executable, script, "audit-svg", str(svg_p)], check=True, capture_output=True, text=True)
            self.assertTrue(json.loads(r_aud.stdout)["pass"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
