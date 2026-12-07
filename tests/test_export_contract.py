"""Regression checks for reported export status and observable SVG/XML semantics.

Run with: python -B -m unittest discover -s tests -p test_export_contract.py -v
No Chrome, network access, or installed draw.io instance is required.
"""

from contextlib import redirect_stdout
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import drawio_toolkit as toolkit


NS = {"svg": "http://www.w3.org/2000/svg"}


class DiagramFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)

    def edge_file(self, end="block", start="none", extra_style=""):
        builder = toolkit.DrawioBuilder("test", "Test", 200, 100)
        builder.add_free_edge((20, 50), (180, 50), end_arrow=end, start_arrow=start, rounded=False)
        edge = builder.cells[-1]
        edge.set("style", edge.get("style", "") + extra_style)
        path = self.directory / "test.drawio"
        path.write_text(builder.to_xml_string(), encoding="utf-8")
        return path

    def svg(self, path):
        return ET.fromstring(toolkit.build_master_svg(path)[3])


class ExportContractTests(DiagramFixture):
    def quality_report(self, source, **warnings):
        # Preserve the auditor's real schema; control only the gate outcomes under test.
        report = toolkit.audit_academic_quality(source)
        for key in report:
            if key.endswith("_warning"):
                report[key] = False
        report.update(warnings)
        return report

    def test_strict_warnings_block_browser_and_output_creation(self):
        source = self.edge_file()
        png = self.directory / "not-created" / "preview.png"
        pdf = self.directory / "not-created" / "figure.pdf"
        quality = self.quality_report(source, text_crowding_warning=True)
        with patch.object(toolkit, "audit_academic_quality", return_value=quality), \
                patch.object(toolkit, "find_chrome_binary") as find_browser, \
                patch.object(toolkit.subprocess, "run") as run_browser:
            with self.assertRaisesRegex(ValueError, "strict_quality.*text_crowding_warning"):
                toolkit.export_drawio(source, png_path=png, pdf_path=pdf, strict_quality=True)
        find_browser.assert_not_called()
        run_browser.assert_not_called()
        self.assertFalse(png.parent.exists())

    def test_default_reports_warnings_and_unperformed_reviews(self):
        source = self.edge_file()
        quality = self.quality_report(source, tiny_font_warning=True, text_crowding_warning=True)
        with patch.object(toolkit, "audit_academic_quality", return_value=quality), \
                patch.object(toolkit, "find_chrome_binary") as find_browser:
            result = toolkit.export_drawio(source)
        self.assertEqual(result["quality_warnings"], ["text_crowding_warning", "tiny_font_warning"])
        self.assertEqual(result["quality_status"], "warnings_require_review")
        self.assertEqual(result["renderer"], "toolkit_svg")
        self.assertEqual(result["density_audit"], "not_run")
        self.assertEqual(result["visual_review"], "not_run")
        find_browser.assert_not_called()

    def test_no_heuristic_warnings_is_not_visual_approval(self):
        source = self.edge_file()
        with patch.object(toolkit, "audit_academic_quality", return_value=self.quality_report(source)):
            result = toolkit.export_drawio(source, strict_quality=True)
        self.assertEqual(result["quality_status"], "no_heuristic_warnings")
        self.assertEqual(result["quality_warnings"], [])
        self.assertEqual(result["visual_review"], "not_run")

    def test_cli_export_does_not_claim_pass(self):
        source = self.edge_file()
        png = self.directory / "preview.png"
        quality = self.quality_report(source, tiny_font_warning=True)

        def browser_stub(command, **kwargs):
            # Stand in for the external browser, leaving the real exporter and CLI intact.
            target = next(arg.split("=", 1)[1] for arg in command if arg.startswith("--screenshot="))
            Path(target).write_bytes(b"test-browser-output")

        output = io.StringIO()
        with patch.object(sys, "argv", ["drawio_toolkit.py", "--validate-and-export", str(source), "--png", str(png)]), \
                patch.object(toolkit, "audit_academic_quality", return_value=quality), \
                patch.object(toolkit, "find_chrome_binary", return_value="test-browser"), \
                patch.object(toolkit.subprocess, "run", side_effect=browser_stub), redirect_stdout(output):
            status = toolkit.main()
        self.assertEqual(status, 0)
        self.assertTrue(png.exists())
        self.assertIn("[EXPORTED]", output.getvalue())
        self.assertIn("tiny_font_warning", output.getvalue())
        self.assertIn("density_audit=not_run", output.getvalue())
        self.assertIn("visual_review=not_run", output.getvalue())
        self.assertNotIn("[PASS]", output.getvalue())

    def test_cli_strict_flag_reaches_export_boundary(self):
        source = self.edge_file()
        quality = self.quality_report(source, tiny_font_warning=True)
        with patch.object(sys, "argv", ["drawio_toolkit.py", "--validate-and-export", str(source), "--strict-quality"]), \
                patch.object(toolkit, "audit_academic_quality", return_value=quality), \
                patch.object(toolkit, "find_chrome_binary") as find_browser:
            with self.assertRaisesRegex(ValueError, "strict_quality"):
                toolkit.main()
        find_browser.assert_not_called()


class ArrowRenderingTests(DiagramFixture):
    def test_supported_types_have_distinct_visible_geometry(self):
        geometry = {}
        for kind in ("block", "classic", "open", "oval", "diamond"):
            with self.subTest(kind=kind):
                path = self.edge_file(end=kind)
                self.assertEqual(toolkit.validate_drawio(path), [])
                root = self.svg(path)
                markers = root.findall(".//svg:marker", NS)
                self.assertEqual(len(markers), 1)
                shape = list(markers[0])[0]
                geometry[kind] = (shape.tag, tuple(sorted(shape.attrib.items())))
                self.assertIn("marker-end", root.find("svg:path", NS).attrib)
                if kind == "oval":
                    self.assertTrue(shape.tag.endswith("ellipse"))
                else:
                    self.assertTrue(shape.tag.endswith("path"))
                if kind == "open":
                    self.assertEqual(shape.get("fill"), "none")
        self.assertEqual(len(set(geometry.values())), 5)

    def test_none_has_no_marker_and_block_keeps_end_only(self):
        root = self.svg(self.edge_file(end="none"))
        self.assertEqual(root.findall(".//svg:marker", NS), [])
        for path in root.findall(".//svg:path", NS):
            self.assertNotIn("marker-start", path.attrib)
            self.assertNotIn("marker-end", path.attrib)
        root = self.svg(self.edge_file())
        self.assertEqual(len(root.findall(".//svg:marker", NS)), 1)
        edge = root.find("svg:path", NS)
        self.assertIn("marker-end", edge.attrib)
        self.assertNotIn("marker-start", edge.attrib)

    def test_start_and_end_have_independent_geometry_and_size(self):
        root = self.svg(self.edge_file(
            end="diamond", start="oval", extra_style="startFill=1;endFill=1;startSize=8;endSize=4;",
        ))
        edge = root.find("svg:path", NS)
        markers = {marker.get("id"): marker for marker in root.findall(".//svg:marker", NS)}
        start = markers[edge.get("marker-start")[5:-1]]
        end = markers[edge.get("marker-end")[5:-1]]
        self.assertNotEqual(list(start)[0].get("fill"), "none")
        self.assertNotEqual(list(end)[0].get("fill"), "none")
        self.assertTrue(list(start)[0].tag.endswith("ellipse"))
        self.assertTrue(list(end)[0].tag.endswith("path"))
        self.assertEqual(float(start.get("markerWidth")), 8)
        self.assertEqual(float(end.get("markerWidth")), 4)
        self.assertEqual(start.get("orient"), "auto-start-reverse")

    def test_open_and_none_accept_zero_fill(self):
        for kind in ("open", "none"):
            with self.subTest(kind=kind):
                source = self.edge_file(end=kind, start=kind, extra_style="startFill=0;endFill=0;")
                self.assertEqual(toolkit.validate_drawio(source), [])
                root = self.svg(source)
                markers = root.findall(".//svg:marker", NS)
                if kind == "none":
                    self.assertEqual(markers, [])
                else:
                    self.assertTrue(markers)
                    self.assertTrue(all(list(marker)[0].get("fill") == "none" for marker in markers))

    def test_hollow_closed_arrows_fail_before_browser_or_output(self):
        for kind in ("block", "classic", "oval", "diamond"):
            for side in ("start", "end"):
                with self.subTest(kind=kind, side=side):
                    source = self.edge_file(**{side: kind}, extra_style=f"{side}Fill=0;")
                    issues = toolkit.validate_drawio(source)
                    self.assertTrue(any("UNSUPPORTED_HOLLOW_ARROW" in issue and "native draw.io" in issue for issue in issues))
                    with self.assertRaisesRegex(ValueError, "UNSUPPORTED_HOLLOW_ARROW"):
                        toolkit.build_master_svg(source)
                    output = self.directory / "not-created" / "preview.png"
                    with patch.object(toolkit, "find_chrome_binary") as find_browser:
                        with self.assertRaisesRegex(AssertionError, "UNSUPPORTED_HOLLOW_ARROW"):
                            toolkit.export_drawio(source, png_path=output)
                    find_browser.assert_not_called()
                    self.assertFalse(output.parent.exists())

    def test_unsupported_types_are_rejected_instead_of_substituted(self):
        for side in ("start", "end"):
            with self.subTest(side=side):
                path = self.edge_file(**{side: "not-a-supported-arrow"})
                issues = toolkit.validate_drawio(path)
                self.assertTrue(any("UNSUPPORTED_ARROW" in issue and f"{side}Arrow" in issue for issue in issues))
                with self.assertRaisesRegex(ValueError, "UNSUPPORTED_ARROW"):
                    toolkit.build_master_svg(path)
                with patch.object(toolkit, "find_chrome_binary") as find_browser:
                    with self.assertRaisesRegex(AssertionError, "UNSUPPORTED_ARROW"):
                        toolkit.export_drawio(path, png_path=self.directory / "must-not-exist.png")
                find_browser.assert_not_called()


class NativePaddingTests(DiagramFixture):
    def emitted_style(self, tokens):
        builder = toolkit.DrawioBuilder("test", "Test", 200, 100)
        builder._emit_vertex("card", "Label", tokens, 10, 10, 100, 50)
        cell = ET.fromstring(builder.to_xml_string()).find(".//mxCell[@id='card']")
        return dict(part.split("=", 1) for part in cell.get("style").split(";") if "=" in part)

    def test_custom_padding_emits_native_spacing_and_retains_custom_values(self):
        tokens = ["textLeftPad=24.5", "textTopPad=8", "textRightPad=12", "textBottomPad=6", "fontSize=10"]
        style = self.emitted_style(tokens)
        self.assertEqual(style["spacingLeft"], "24.5")
        self.assertEqual(style["spacingTop"], "8")
        self.assertEqual(style["spacingRight"], "12")
        self.assertEqual(style["spacingBottom"], "6")
        self.assertEqual(style["textLeftPad"], "24.5")
        self.assertEqual(style["textTopPad"], "8")
        self.assertEqual(style["textRightPad"], "12")
        self.assertEqual(style["textBottomPad"], "6")
        self.assertEqual(tokens, ["textLeftPad=24.5", "textTopPad=8", "textRightPad=12", "textBottomPad=6", "fontSize=10"])

    def test_explicit_native_spacing_is_not_overwritten_or_added_twice(self):
        style = self.emitted_style([
            "spacingLeft=5", "spacingTop=0", "spacingRight=7", "spacingBottom=4",
            "textLeftPad=24", "textTopPad=8", "textRightPad=30", "textBottomPad=12",
        ])
        self.assertEqual(style["spacingLeft"], "5")
        self.assertEqual(style["spacingTop"], "0")
        self.assertEqual(style["spacingRight"], "7")
        self.assertEqual(style["spacingBottom"], "4")

    def test_no_padding_leaves_native_spacing_unset(self):
        self.assertEqual(self.emitted_style(["fontSize=10", "spacing=4"]), {"fontSize": "10", "spacing": "4"})

    def rendered_label(self, tokens, legacy=False):
        builder = toolkit.DrawioBuilder("test", "Test", 200, 100)
        builder._emit_vertex("card", "Label", tokens, 10, 10, 100, 50)
        if legacy:
            # Simulate an existing file that predates the native-spacing aliases.
            builder.cells[0].set("style", ";".join(tokens) + ";")
        path = self.directory / "label.drawio"
        path.write_text(builder.to_xml_string(), encoding="utf-8")
        return self.svg(path).find(".//svg:foreignObject", NS)

    def test_svg_prefers_native_side_spacing_and_preserves_base_inset(self):
        label = self.rendered_label([
            "spacing=3", "spacingLeft=5", "spacingTop=2", "spacingRight=7", "spacingBottom=4",
            "textLeftPad=24", "textTopPad=8", "textRightPad=30", "textBottomPad=12",
        ])
        self.assertEqual([float(label.get(k)) for k in ("x", "y", "width", "height")], [15, 12, 88, 44])
        self.assertIn("padding:1px 3px;", list(label)[0].get("style"))
        zero = self.rendered_label(["spacingLeft=0", "spacingTop=0", "textLeftPad=24", "textTopPad=8"])
        self.assertEqual([float(zero.get(k)) for k in ("x", "y", "width", "height")], [10, 10, 100, 50])

    def test_legacy_custom_padding_and_mirrored_padding_have_same_svg_geometry(self):
        tokens = ["spacing=3", "textLeftPad=5", "textTopPad=2", "textRightPad=7", "textBottomPad=4"]
        legacy = self.rendered_label(tokens, legacy=True)
        mirrored = self.rendered_label(tokens)
        self.assertEqual(ET.tostring(legacy), ET.tostring(mirrored))
        self.assertEqual([float(legacy.get(k)) for k in ("x", "y", "width", "height")], [15, 12, 88, 44])

    def test_left_label_icon_tile_emits_right_spacing(self):
        builder = toolkit.DrawioBuilder("test", "Test", 200, 100)
        builder.add_icon_tile(10, 10, 120, 60, label="GPU", label_pos="left", icon_size=24, cid="tile")
        cell = ET.fromstring(builder.to_xml_string()).find(".//mxCell[@id='tile']")
        style = dict(part.split("=", 1) for part in cell.get("style").split(";") if "=" in part)
        self.assertEqual(style["textRightPad"], "32")
        self.assertEqual(style["spacingRight"], "32")


if __name__ == "__main__":
    unittest.main()
