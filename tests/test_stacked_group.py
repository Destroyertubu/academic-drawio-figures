"""Regression checks for native stacked-module grouping (stdlib only).

Run with ``python -B -m unittest discover -s tests -p test_stacked_group.py``.
DRAWIO_TOOLKIT_PATH may point to an isolated toolkit copy before applying a patch.
"""

import importlib.util
import os
from pathlib import Path
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
TOOLKIT_PATH = Path(os.environ.get("DRAWIO_TOOLKIT_PATH", str(SCRIPTS / "drawio_toolkit.py")))
SPEC = importlib.util.spec_from_file_location("_stacked_group_toolkit", TOOLKIT_PATH)
toolkit = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = toolkit
SPEC.loader.exec_module(toolkit)


class StackedGroupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def write_diagram(self, builder, name="diagram.drawio"):
        path = Path(self.tmp.name) / name
        path.write_text(builder.to_xml_string(), encoding="utf-8")
        return path

    def test_group_is_native_borderless_and_layers_remain_editable(self):
        b = toolkit.DrawioBuilder("test", "test", 240, 120)
        front_id = b.add_stacked_module(20, 20, 90, 70, icon="gpu_chip", cid="stack")
        cells = {cell.attrib["id"]: cell for cell in b.cells}
        self.assertEqual(front_id, "stack")
        group = cells["stack_group"]
        style = toolkit.parse_style(group.attrib["style"])
        self.assertEqual(style.get("group"), "1")
        self.assertEqual(style.get("fillColor"), "none")
        self.assertEqual(style.get("strokeColor"), "none")
        self.assertEqual(group.attrib["value"], "")
        self.assertEqual(group.attrib["parent"], "1")
        self.assertEqual(group.attrib.get("connectable"), "0")
        for layer_id in ("stack", "stack_bg1", "stack_bg2"):
            cell = cells[layer_id]
            self.assertEqual(cell.attrib["vertex"], "1")
            self.assertEqual(cell.attrib["parent"], "stack_group")
            layer_style = toolkit.parse_style(cell.attrib["style"])
            self.assertNotEqual(layer_style.get("shape"), "image")
            self.assertNotEqual(layer_style.get("editable"), "0")
            self.assertNotEqual(layer_style.get("locked"), "1")
        self.assertEqual(cells["stack_ico"].attrib["parent"], "stack")
        self.assertEqual(toolkit.validate_drawio(self.write_diagram(b)), [])

    def test_front_absolute_geometry_and_return_id_remain_compatible(self):
        for layers in (1, 2, 3, 4, 5):
            for dx, dy in ((5, -4), (-5, 4), (-5, -4), (5, 4), (0, 0)):
                for nested in (False, True):
                    with self.subTest(layers=layers, dx=dx, dy=dy, nested=nested):
                        b = toolkit.DrawioBuilder("test", "test", 500, 300)
                        parent = "1"
                        ox, oy = (60, 40) if nested else (0, 0)
                        if nested:
                            parent = b.add_rect(ox, oy, 300, 200, cid="outer")
                        result = b.add_stacked_module(
                            20, 30, 90, 70, layers=layers, dx=dx, dy=dy,
                            cid="stack", parent=parent,
                        )
                        count = max(2, min(4, layers))
                        sx, sy = abs(dx) * (count - 1), abs(dy) * (count - 1)
                        expected = (ox + 20 + (sx if dx < 0 else 0),
                                    oy + 30 + (sy if dy < 0 else 0),
                                    max(18, 90 - sx), max(16, 70 - sy))
                        self.assertEqual(result, "stack")
                        self.assertEqual(b._resolve_bbox(result), expected)
                        self.assertEqual(b._cell_boxes["stack_group"][4], parent)

    def test_group_move_moves_every_layer_and_icon_with_edge_source(self):
        b = toolkit.DrawioBuilder("test", "test", 500, 300)
        b.add_rect(40, 30, 300, 220, cid="outer")
        front = b.add_stacked_module(20, 20, 90, 70, icon="gpu_chip", cid="stack", parent="outer")
        b.add_rect(380, 80, 70, 40, cid="target")
        b.add_edge(front, "target", cid="edge")
        original = self.write_diagram(b)
        _, _, _, before = toolkit.parse_drawio(original)
        tree = ET.parse(original)
        group = tree.find(".//mxCell[@id='stack_group']/mxGeometry")
        group.set("x", str(float(group.attrib["x"]) + 17))
        group.set("y", str(float(group.attrib["y"]) + 11))
        moved = Path(self.tmp.name) / "moved.drawio"
        tree.write(moved, encoding="utf-8", xml_declaration=True)
        _, _, _, after = toolkit.parse_drawio(moved)
        for cell_id in ("stack_group", "stack", "stack_bg1", "stack_bg2", "stack_ico"):
            self.assertEqual((after[cell_id].abs_x - before[cell_id].abs_x,
                              after[cell_id].abs_y - before[cell_id].abs_y), (17, 11))
        old_edge = toolkit.compute_edge_polyline(before["edge"], before)
        new_edge = toolkit.compute_edge_polyline(after["edge"], after)
        self.assertEqual(new_edge[0], (old_edge[0][0] + 17, old_edge[0][1] + 11))
        self.assertEqual(new_edge[-1], old_edge[-1])

    def test_existing_front_edge_anchors_are_preserved(self):
        b = toolkit.DrawioBuilder("test", "test", 240, 120)
        front = b.add_stacked_module(20, 20, 90, 70, cid="stack")
        b.add_rect(150, 40, 60, 35, cid="target")
        b.add_edge(front, "target", cid="edge")
        _, _, _, cells = toolkit.parse_drawio(self.write_diagram(b))
        self.assertEqual(cells["edge"].source, "stack")
        self.assertEqual(toolkit._shape_anchor(cells["stack"], 1, 0.5), (110, 59))
        self.assertEqual(toolkit._shape_anchor(cells["stack"], 0.5, 0), (60, 20))
        self.assertEqual(toolkit.compute_edge_polyline(cells["edge"], cells),
                         [(110, 59), (150, 57.5)])

    def test_renderer_matches_ungrouped_layers_without_a_visible_frame(self):
        b = toolkit.DrawioBuilder("test", "test", 240, 120)
        front = b.add_stacked_module(20, 20, 90, 70, label="GPU", icon="gpu_chip", cid="stack")
        b.add_rect(150, 40, 60, 35, label="Next", cid="target")
        b.add_edge(front, "target", cid="edge")
        grouped = self.write_diagram(b)
        tree = ET.parse(grouped)
        root = tree.find(".//mxGraphModel/root")
        group = root.find("mxCell[@id='stack_group']")
        geometry = group.find("mxGeometry")
        gx, gy = float(geometry.attrib["x"]), float(geometry.attrib["y"])
        for cell in root.findall("mxCell"):
            if cell.attrib.get("parent") == "stack_group":
                cell.set("parent", group.attrib["parent"])
                child_geometry = cell.find("mxGeometry")
                child_geometry.set("x", str(float(child_geometry.attrib["x"]) + gx))
                child_geometry.set("y", str(float(child_geometry.attrib["y"]) + gy))
        root.remove(group)
        ungrouped = Path(self.tmp.name) / "ungrouped.drawio"
        tree.write(ungrouped, encoding="utf-8", xml_declaration=True)
        actual = toolkit.build_master_svg(grouped)
        expected = toolkit.build_master_svg(ungrouped)
        self.assertEqual(actual[:3], expected[:3])
        self.assertEqual(re.sub(r">\s+<", "><", actual[3]),
                         re.sub(r">\s+<", "><", expected[3]))


if __name__ == "__main__":
    unittest.main()
