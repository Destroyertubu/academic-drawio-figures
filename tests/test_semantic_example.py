"""The framing alternative must preserve the existing mechanism and geometry."""
from pathlib import Path
import sys
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from build_semantic_framing_example import (
    build_semantic_framing_example, build_v16_adaptive_framing_showcase,
    OPEN_OPERATORS, parse_style,
)


class SemanticExampleTests(unittest.TestCase):
    def test_restyling_preserves_labels_shapes_connections_and_geometry(self):
        original = {c.get("id"): c for c in build_v16_adaptive_framing_showcase().cells}
        updated = {c.get("id"): c for c in build_semantic_framing_example().cells}
        self.assertEqual(original.keys(), updated.keys())
        for cid, cell in original.items():
            revised = updated[cid]
            if cid not in OPEN_OPERATORS:
                self.assertEqual(ET.tostring(cell), ET.tostring(revised), cid)
            else:
                for key in set(cell.attrib) - {"style"}:
                    self.assertEqual(cell.get(key), revised.get(key), (cid, key))
                self.assertEqual([ET.tostring(c) for c in cell], [ET.tostring(c) for c in revised], cid)
                before, after = parse_style(cell.get("style")), parse_style(revised.get("style"))
                self.assertEqual(after["fillColor"], "none")
                self.assertEqual(after["strokeColor"], "none")
                for key in set(before) - {"fillColor", "strokeColor"}:
                    self.assertEqual(before[key], after[key], (cid, key))


if __name__ == "__main__":
    unittest.main()
