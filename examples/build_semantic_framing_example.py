#!/usr/bin/env python3
"""A framing alternative derived from the existing v16 showcase.

This is a controlled style comparison, not evidence of improved paper acceptance
or a model-generation benchmark. Labels, geometry, and connections stay intact.
"""
from pathlib import Path
import argparse
import json

from build_v16_examples import build_v16_adaptive_framing_showcase
from drawio_toolkit import parse_style, validate_drawio, audit_academic_quality


# These cells denote operations. Keep frames for the three device domains,
# the HBM buffer, the LPET map, and the concrete storage/queue structures.
OPEN_OPERATORS = frozenset({
    "g_sel", "g_deq", "g_sdpa", "h_roi", "h_qos", "h_pace", "h_comp",
})


def build_semantic_framing_example():
    builder = build_v16_adaptive_framing_showcase()
    found = set()
    for cell in builder.cells:
        if cell.get("id") in OPEN_OPERATORS:
            style = parse_style(cell.get("style", ""))
            style.update(fillColor="none", strokeColor="none")
            cell.set("style", ";".join(f"{k}={v}" for k, v in style.items()) + ";")
            found.add(cell.get("id"))
    if found != OPEN_OPERATORS:
        raise ValueError("The v16 source changed; review operator identities before restyling.")
    return builder


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="Destination .drawio source")
    args = parser.parse_args()
    builder = build_semantic_framing_example()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(builder.to_xml_string(), encoding="utf-8")
    issues = validate_drawio(args.output)
    if issues:
        raise ValueError("Structural issues: " + "; ".join(issues))
    quality = audit_academic_quality(args.output)
    print(json.dumps({
        "source": str(args.output),
        "changed_operator_frames": sorted(OPEN_OPERATORS),
        "structural_issues": issues,
        "quality_warnings": sorted(k for k, v in quality.items() if k.endswith("_warning") and v),
        "visual_review": "not_run",
    }, indent=2))


if __name__ == "__main__":
    main()
