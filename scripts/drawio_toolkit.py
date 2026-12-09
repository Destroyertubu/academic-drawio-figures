#!/usr/bin/env python3
"""
drawio_toolkit.py (v18) — Reusable Pure-Vector Draw.io Builder ("Strict 2-Hue
Harmony, Prose-to-Figure Explanatory Archetypes, Anti-Box-itis & Publication-Grade
AI Architecture / Isometric Scientific Primitives") with 111
Handcrafted Morandi Duotone Systems/DB/AI/Multimodal Icons, Empirically Calibrated
Container-to-Text Proportions (21 SIGMOD/VLDB papers, n=577 boxes + 30 OSDI/SOSP/
NSDI/SIGMOD/VLDB/FAST/ASPLOS systems-paper prose-to-figure corpus), 13-Gate
Academic Auditor (incl. automated `hue_clutter_warning` enforcing `<= 2` hue
sectors per diagram), Unified 6-Theme Whole-Paper Palette + 7 Strict 2-Hue Diagram
Presets (`get_figure_palette`), Native Draw.io Mechanism Primitives, 2x Retina PNG
Renderer, and 0-Raster PDF Exporter.

Key v11 Capabilities (100% backward compatible with v7/v8/v9/v10):
  - Uncompressed native <mxfile> XML editable in Draw.io Desktop / VS Code / diagrams.net
  - v11 Prose-to-Figure Mechanism Primitives (empirically backed by 30 systems papers):
      * add_sequence_diagram()  — Multi-party RPC/2PC/migration lifelines, slanted arrows,
                                  activation bars, self-loops, step badges & phase spans
      * add_contrast_pair()     — Side-by-side / stacked Baseline-vs-Ours contrast wrapper
                                  with status badges, bridge arrow & aligned subcaptions
      * add_status_badge()      — Pure-vector Morandi `✓`/`✗`/`!`/`⊘` icons & verdict pills
      * add_timeline_lanes()    — Multi-lane Gantt & discrete-time swimlane grids with flush
                                  bars, hatched bubbles, chevrons, events & duration spans
      * add_span_bracket() & add_dimension_bar() — `|<-- TTFT -->|`, `|<- 4ns ->|<- 2ns ->|`
      * add_slot_rail() & add_mapping_links()    — Addressable native slot rails for
                                  Virtual->Physical page tables, hash buckets & resharding
      * add_memory_strip() v11  — Upgraded with intra-strip `pointers=`, `top_pins=`,
                                  per-byte `tag_colors=`, and `wavy_end=True`
      * add_zoom_callout()      — Translucent trapezoidal / dashed-ray macro->micro zoom lens
      * add_code_snippet()      — Pure-vector Morandi syntax-styled SQL/Python/JSON/C/CLI
                                  block with focal line highlights & right leader annotations
      * add_tree_dag()          — Native editable Radix/Prefix/Operator DAG builder with
                                  two-tone split sharded nodes & new/hit/evicted states
      * add_state_machine()     — Compact lifecycle FSM builder with double-ring accept states,
                                  curved bidirectional transitions & self-loops
      * add_ring_buffer()       — Live colorable segmented annular ring buffer w/ head/tail
      * add_legend() & add_phase_strip() — 1-line semantic wire/swatch legend & `(I)(II)(III)` footer
      * add_curly_brace() v11   — Now supports all 4 directions (`down`/`up`/`left`/`right`) + `label`
  - Preserved v7-v10 primitives:
      * add_block_arrow(), add_icon_tile(), add_split_stage(), add_stacked_container(),
        add_slot_queue(), add_callout_label(), add_bridge_banner(), add_cloud(),
        add_multi_doc(), add_chevron_flow(), add_ellipsis(), add_icon_card(),
        add_actor_node(), add_titled_group(), add_dashed_group(), add_zone(),
        add_accent_callout(), add_hardware_rail(), add_subcaption(), add_struct_table(),
        add_matrix_grid(), add_graph_mini(), add_vector_strip(), add_cylinder(),
        add_cube(), add_document(), add_stacked_cards()
  - Strict geometry validator (including Bezier curve-crossing sampling & parent-safe nested
    slot routing) + 12-Gate v11 academic quality auditor + 0-raster Chrome PDF exporter

CLI usage:
  python3 drawio_toolkit.py --validate-and-export fig.drawio --png preview_fig.png --pdf fig.pdf
  python3 drawio_toolkit.py --self-test [--png /tmp/selftest.png --pdf /tmp/selftest.pdf]
  python3 drawio_toolkit.py --list-icons
  python3 drawio_toolkit.py --icon-gallery examples/icon_gallery.drawio --png examples/icon_gallery.png --pdf examples/icon_gallery.pdf
"""

from __future__ import annotations

import argparse
import base64
import colorsys
import math
import os
import re
import shutil
import struct
import subprocess
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Set, Tuple, Union
from xml.dom import minidom

try:
    from palette_themes import (
        ACCENT_THEMES,
        COLOR_FAMILIES,
        FIGURE_PALETTE_PRESETS,
        PALETTE,
        THEME_NAMES,
        audit_paper_color_harmony,
        classify_hue_sector,
        get_active_theme,
        get_figure_palette,
        is_neutral_hex,
        list_figure_presets,
        list_themes,
        set_paper_theme,
    )
    from icon_library import (
        ICON_CATALOG,
        ICON_CATEGORIES,
        build_default_icons,
        list_icons,
        render_icon,
    )
    try:
        from icon_library import ICON_CATEGORY_META
    except ImportError:
        ICON_CATEGORY_META = {}
except ImportError:
    import importlib.util as _ilu
    _pt_spec = _ilu.spec_from_file_location("palette_themes", Path(__file__).resolve().parent / "palette_themes.py")
    assert _pt_spec and _pt_spec.loader
    _pt_mod = _ilu.module_from_spec(_pt_spec)
    _pt_spec.loader.exec_module(_pt_mod)
    ACCENT_THEMES = _pt_mod.ACCENT_THEMES
    COLOR_FAMILIES = _pt_mod.COLOR_FAMILIES
    FIGURE_PALETTE_PRESETS = _pt_mod.FIGURE_PALETTE_PRESETS
    PALETTE = _pt_mod.PALETTE
    THEME_NAMES = _pt_mod.THEME_NAMES
    audit_paper_color_harmony = _pt_mod.audit_paper_color_harmony
    classify_hue_sector = _pt_mod.classify_hue_sector
    get_active_theme = _pt_mod.get_active_theme
    get_figure_palette = _pt_mod.get_figure_palette
    is_neutral_hex = _pt_mod.is_neutral_hex
    list_figure_presets = _pt_mod.list_figure_presets
    list_themes = _pt_mod.list_themes
    set_paper_theme = _pt_mod.set_paper_theme

    _spec = _ilu.spec_from_file_location("icon_library", Path(__file__).resolve().parent / "icon_library.py")
    assert _spec and _spec.loader
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    ICON_CATALOG = _mod.ICON_CATALOG
    ICON_CATEGORIES = _mod.ICON_CATEGORIES
    ICON_CATEGORY_META = getattr(_mod, "ICON_CATEGORY_META", {})
    build_default_icons = _mod.build_default_icons
    list_icons = _mod.list_icons
    render_icon = _mod.render_icon

MUTED_PALETTE = PALETTE  # Explicit alias
FONT_STACK = "'Helvetica Neue', Helvetica, Arial, sans-serif"

# ==============================================================================
# v7 EMPIRICAL CONTAINER-TO-TEXT & PRINTED-SCALE PROPORTION HELPERS
# Calibrated against 21 published SIGMOD/VLDB papers (n = 577 leaf boxes):
#   - Published rendered figure font median: 6.01 pt (IQR 5.38-7.06 pt; 66-78% of 9pt body)
#   - Published leaf box horizontal text fill: 70.8% (2-line: 81.9%, 3+ line: 86.8%)
#   - Published leaf box vertical text fill  : 67.3% (2-line: 86.0%, 3+ line: 87.0%)
#   - Published padding: padX ~ 0.5-0.9 em, padY ~ 0.25-0.55 em
# Exact printed scaling equation:
#   printed_pt = drawio_font_px * (slot_pt / canvas_width_px)
# ==============================================================================

LATEX_SLOTS_PT: Dict[str, float] = {
    "double":       485.0,  # Canonical 2-column spanning figure* slot
    "single":       236.0,  # Canonical 1-column figure slot
    "sigconf_2col": 485.0,  # ~0.96 * 506 pt (ACM SIGMOD/SIGCOMM 2-col figure*)
    "sigconf_1col": 236.0,  # ~0.98 * 241 pt (ACM 2-col single-column figure)
    "acmsmall":     376.0,  # ~0.95 * 396 pt (PACMMOD single-column figure)
    "vldb_2col":    490.0,  # ~0.96 * 510 pt (PVLDB 2-col figure*)
    "vldb_1col":    238.0,  # ~0.98 * 244 pt (PVLDB single-column figure)
    "ieee_2col":    495.0,
    "ieee_1col":    244.0,
    "neurips_1col": 397.0,  # 5.5 in NeurIPS / ICML / ICLR textwidth
    "nature_2col":  518.0,  # 183 mm Nature / Nature Comms full-width composite
    "nature_1col":  252.0,  # 89 mm Nature / Nature Comms single-column figure
}

VALID_MEDIA: Tuple[str, ...] = ("paper", "talk", "poster", "social_mobile")
VALID_FIGURE_GENRES: Tuple[str, ...] = (
    "systems_arch",
    "ai_mechanism",
    "cognitive_composite",
    "talk_slide",
    "systems",
    "topology",
    "geometry",
    "graph",
    "projection",
    "multimodal",
    "bio_med",
)


class _DefaultPolicyStr(str):
    """Sentinel str equal to 'hybrid_publication' that detects omitted vs explicit kwargs."""


_DEFAULT_ASSET_POLICY: str = _DefaultPolicyStr("hybrid_publication")
VALID_ASSET_POLICIES: Tuple[str, ...] = ("hybrid_publication", "vector_only")
VALID_COMPLEXITIES: Tuple[str, ...] = ("flagship", "standard", "auxiliary")
VALID_EDGE_SEMANTICS: Tuple[str, ...] = (
    "dataflow",
    "controlflow",
    "topology",
    "geometry",
    "projection",
)
OBLIQUE_EXEMPT_EDGE_SEMANTICS = frozenset(("topology", "geometry", "projection"))
TOPOLOGY_GEOMETRY_GENRES = frozenset(("topology", "geometry", "graph", "projection"))
GENERATED_PROVENANCE_VALUES = frozenset((
    "generated",
    "ai_generated",
    "ai",
    "synthetic",
    "synthetic_generated",
    "synthetic_demo",
))
STRUCTURAL_VECTOR_ONLY_ROLES = frozenset((
    "text",
    "label",
    "math",
    "equation",
    "connector",
    "edge",
    "arrow",
    "structural_box",
    "container",
))

_GENRE_CANONICAL_MAP: Dict[str, str] = {
    "systems_arch": "systems_arch",
    "systems": "systems_arch",
    "ai_mechanism": "ai_mechanism",
    "ai": "ai_mechanism",
    "cs_ai": "ai_mechanism",
    "multimodal": "ai_mechanism",
    "cognitive_composite": "cognitive_composite",
    "cognitive": "cognitive_composite",
    "neuro": "cognitive_composite",
    "bio_med": "cognitive_composite",
    "talk_slide": "talk_slide",
    "talk": "talk_slide",
    "poster": "talk_slide",
    "social_mobile": "talk_slide",
    "topology": "ai_mechanism",
    "geometry": "ai_mechanism",
    "graph": "ai_mechanism",
    "projection": "ai_mechanism",
}


def _resolve_asset_policy(
    asset_policy: Optional[str] = _DEFAULT_ASSET_POLICY,
    strict_pure_vector: Optional[bool] = None,
) -> str:
    """Resolve v20 unified `asset_policy` with 100% `strict_pure_vector=True` backward compatibility."""
    was_default = (asset_policy is None) or isinstance(asset_policy, _DefaultPolicyStr)
    if strict_pure_vector is True and was_default:
        return "vector_only"
    pol = "hybrid_publication" if asset_policy is None else str(asset_policy).strip().lower()
    if pol not in VALID_ASSET_POLICIES:
        raise ValueError(
            f"Unsupported asset_policy {asset_policy!r}; expected one of {VALID_ASSET_POLICIES}"
        )
    return str(pol)


def _resolve_genre(figure_genre: str = "systems_arch", genre: Optional[str] = None) -> Tuple[str, str, bool]:
    """Return `(requested_genre, canonical_figure_genre, is_topology_or_geometry_genre)`."""
    raw = (genre if genre is not None else figure_genre) or "systems_arch"
    key = str(raw).strip().lower()
    if key not in _GENRE_CANONICAL_MAP:
        raise ValueError(
            f"Unsupported figure_genre/genre {raw!r}; expected one of {VALID_FIGURE_GENRES}"
        )
    return key, _GENRE_CANONICAL_MAP[key], (key in TOPOLOGY_GEOMETRY_GENRES)


def _validate_edge_semantics(edge_semantics: str) -> str:
    if not edge_semantics:
        return ""
    sem = str(edge_semantics).strip().lower()
    if sem not in VALID_EDGE_SEMANTICS:
        raise ValueError(
            f"Unsupported edge_semantics {edge_semantics!r}; expected one of {VALID_EDGE_SEMANTICS}"
        )
    return sem


def _inspect_png_dimensions(raw: bytes) -> Tuple[int, int]:
    """Extract `(width_px, height_px)` from a PNG IHDR chunk using pure Python stdlib."""
    if len(raw) < 24 or raw[:8] != b"\x89PNG\r\n\x1a\n" or raw[12:16] != b"IHDR":
        raise ValueError("Invalid or truncated PNG header")
    px_w, px_h = struct.unpack(">II", raw[16:24])
    if px_w <= 0 or px_h <= 0:
        raise ValueError(f"Invalid PNG pixel dimensions ({px_w}x{px_h})")
    return int(px_w), int(px_h)


def _inspect_jpeg_dimensions(raw: bytes) -> Tuple[int, int]:
    """Extract `(width_px, height_px)` from JPEG SOF marker segments using pure Python stdlib."""
    if len(raw) < 4 or raw[:2] != b"\xff\xd8":
        raise ValueError("Invalid or truncated JPEG SOI header")
    sof_markers = {
        0xC0, 0xC1, 0xC2, 0xC3,
        0xC5, 0xC6, 0xC7,
        0xC9, 0xCA, 0xCB,
        0xCD, 0xCE, 0xCF,
    }
    idx = 2
    n = len(raw)
    while idx < n:
        if raw[idx] != 0xFF:
            idx += 1
            continue
        while idx < n and raw[idx] == 0xFF:
            idx += 1
        if idx >= n:
            break
        marker = raw[idx]
        idx += 1
        if marker in (0xD8, 0x01) or (0xD0 <= marker <= 0xD7):
            continue
        if marker in (0xD9, 0xDA):
            break
        if idx + 2 > n:
            raise ValueError("Truncated JPEG segment length")
        seg_len = struct.unpack(">H", raw[idx:idx + 2])[0]
        if seg_len < 2 or idx + seg_len > n:
            raise ValueError("Corrupt JPEG segment length")
        if marker in sof_markers:
            if seg_len < 7:
                raise ValueError("Truncated JPEG SOF segment")
            px_h, px_w = struct.unpack(">HH", raw[idx + 3:idx + 7])
            if px_w <= 0 or px_h <= 0:
                raise ValueError(f"Invalid JPEG pixel dimensions ({px_w}x{px_h})")
            return int(px_w), int(px_h)
        idx += seg_len
    raise ValueError("Could not locate SOF dimensions in JPEG stream")


def _compute_effective_dpi(
    px_w: int,
    px_h: int,
    box_w: float,
    box_h: float,
    px_per_inch: float = 96.0,
) -> float:
    """Compute effective print DPI against Draw.io cell `(w, h)` (`96 px = 1 print inch`)."""
    w_in = max(1e-3, float(box_w) / px_per_inch)
    h_in = max(1e-3, float(box_h) / px_per_inch)
    return round(min(float(px_w) / w_in, float(px_h) / h_in), 1)


def _decode_and_inspect_image_asset(
    image_uri_or_path: Union[str, Path],
    box_w: float,
    box_h: float,
    *,
    asset_format_hint: str = "",
    allow_file_path: bool = True,
) -> Dict[str, Any]:
    """Decode/encode SVG, PNG, or JPEG data URIs or local files and compute effective print DPI."""
    fmt_hint = (asset_format_hint or "").strip().lower().lstrip(".")
    if fmt_hint == "jpg":
        fmt_hint = "jpeg"

    def _inspect_svg_text(svg_text: str, preserve_uri: str = "") -> Dict[str, Any]:
        cleaned = svg_text.strip()
        root = ET.fromstring(cleaned)
        has_img = any(
            el.tag.split("}")[-1].lower() == "image"
            for el in root.iter()
        )
        has_pat = any(
            el.tag.split("}")[-1].lower() == "pattern"
            for el in root.iter()
        )
        has_flt = any(
            el.tag.split("}")[-1].lower() == "filter"
            for el in root.iter()
        )
        uri_out = preserve_uri if preserve_uri else svg_to_drawio_uri(cleaned)
        return {
            "asset_format": "svg",
            "uri": uri_out,
            "is_raster": bool(has_img),
            "has_embedded_raster": bool(has_img),
            "has_pattern": bool(has_pat),
            "has_filter": bool(has_flt),
            "pixel_width": None,
            "pixel_height": None,
            "effective_dpi": None,
            "editable_granularity": "object_level_hybrid" if has_img else "full_vector_paths",
        }

    def _inspect_raster_bytes(raw_bytes: bytes, detected_fmt: str) -> Dict[str, Any]:
        if detected_fmt == "png":
            px_w, px_h = _inspect_png_dimensions(raw_bytes)
            mime = "image/png"
        elif detected_fmt == "jpeg":
            px_w, px_h = _inspect_jpeg_dimensions(raw_bytes)
            mime = "image/jpeg"
        else:
            raise ValueError(f"Unsupported raster asset format: {detected_fmt!r}")
        b64_s = base64.b64encode(raw_bytes).decode("ascii")
        eff_dpi = _compute_effective_dpi(px_w, px_h, box_w, box_h)
        return {
            "asset_format": detected_fmt,
            "uri": f"data:{mime};base64,{b64_s}",
            "is_raster": True,
            "has_embedded_raster": True,
            "has_pattern": False,
            "has_filter": False,
            "pixel_width": px_w,
            "pixel_height": px_h,
            "effective_dpi": eff_dpi,
            "editable_granularity": "object_level_hybrid",
        }

    if isinstance(image_uri_or_path, Path):
        if not allow_file_path:
            raise ValueError("File path not permitted in serialized XML URI")
        if not image_uri_or_path.is_file():
            raise ValueError(f"Asset image file not found: {image_uri_or_path}")
        raw_b = image_uri_or_path.read_bytes()
    else:
        src_s = str(image_uri_or_path).strip()
        if not src_s:
            raise ValueError("Empty image URI or path")
        if src_s.startswith("data:"):
            if "," not in src_s:
                raise ValueError("Malformed data URI: missing comma separator")
            header, payload = src_s.split(",", 1)
            h_low = header.lower()
            if h_low.startswith("data:image/svg+xml"):
                if ";utf8" in h_low or "%3c" in payload.lower() or payload.lstrip().startswith("<"):
                    svg_raw = urllib.parse.unquote(payload)
                else:
                    svg_raw = base64.b64decode(payload, validate=True).decode("utf-8")
                # Normalize to base64 URI so _inline_svg_data_uri can always decode cleanly
                norm_svg_uri = (
                    src_s
                    if (src_s.startswith("data:image/svg+xml,") or src_s.startswith("data:image/svg+xml;base64,"))
                    and not ("%3c" in payload.lower() or payload.lstrip().startswith("<"))
                    else svg_to_drawio_uri(svg_raw)
                )
                return _inspect_svg_text(svg_raw, preserve_uri=norm_svg_uri)
            if h_low.startswith("data:image/png"):
                raw_p = base64.b64decode(payload.strip(), validate=True)
                return _inspect_raster_bytes(raw_p, "png")
            if h_low.startswith("data:image/jpeg") or h_low.startswith("data:image/jpg"):
                raw_j = base64.b64decode(payload.strip(), validate=True)
                return _inspect_raster_bytes(raw_j, "jpeg")
            raise ValueError(f"Unsupported data URI media type: {header!r}")

        if src_s.startswith("<svg") or src_s.startswith("<?xml"):
            return _inspect_svg_text(src_s)
        if allow_file_path and (src_s in ICON_CATALOG or src_s in ICONS):
            return _inspect_svg_text(resolve_icon_svg(src_s))
        if not allow_file_path:
            raise ValueError(f"External or non-data image URI not supported: {src_s[:64]!r}")
        p_cand = Path(src_s)
        if not p_cand.is_file():
            raise ValueError(f"Asset image file does not exist: {src_s!r}")
        raw_b = p_cand.read_bytes()

    # Auto-detect local file bytes
    if raw_b[:8] == b"\x89PNG\r\n\x1a\n" or fmt_hint == "png":
        return _inspect_raster_bytes(raw_b, "png")
    if raw_b[:2] == b"\xff\xd8" or fmt_hint == "jpeg":
        return _inspect_raster_bytes(raw_b, "jpeg")
    txt_try = raw_b.decode("utf-8", errors="strict").lstrip("\ufeff").strip()
    if txt_try.startswith("<svg") or txt_try.startswith("<?xml") or fmt_hint == "svg":
        return _inspect_svg_text(txt_try)
    raise ValueError("Unrecognized image file format; expected SVG, PNG, or JPEG")

_MEDIUM_FALLBACK_PROFILES: Dict[str, Dict[str, float]] = {
    "paper": {
        "font_scale": 1.00,
        "stroke_scale": 1.00,
        "padding_scale": 1.00,
        "min_printed_pt": 5.8,
        "max_words_recommended": 45.0,
    },
    "social_mobile": {
        "font_scale": 1.38,
        "stroke_scale": 1.36,
        "padding_scale": 1.32,
        "min_printed_pt": 9.5,
        "max_words_recommended": 18.0,
    },
    "talk": {
        "font_scale": 1.45,
        "stroke_scale": 1.45,
        "padding_scale": 1.38,
        "min_printed_pt": 10.0,
        "max_words_recommended": 16.0,
    },
    "poster": {
        "font_scale": 1.72,
        "stroke_scale": 1.60,
        "padding_scale": 1.55,
        "min_printed_pt": 12.0,
        "max_words_recommended": 24.0,
    },
}


def printed_pt(font_px: float, canvas_w: float, slot_pt: float = 485.0) -> float:
    """Exact printed font size (pt) in compiled LaTeX PDF when canvas_w scales to slot_pt."""
    return font_px * (slot_pt / max(1.0, float(canvas_w)))


def font_px_for_printed_pt(target_pt: float, canvas_w: float, slot_pt: float = 485.0) -> float:
    """Exact Draw.io fontSize (px) needed to print at `target_pt` in a LaTeX slot of `slot_pt`."""
    return round(target_pt * (float(canvas_w) / max(1.0, float(slot_pt))), 1)


def recommend_typography(
    canvas_w: float = 860,
    slot: str = "double",
    medium: str = "paper",
) -> Dict[str, object]:
    """
    Return empirically calibrated v15/v17 4-Tier Draw.io font sizes & container ratios,
    with v17 `达` medium adaptation across `("paper", "talk", "poster", "social_mobile")`.
    Calibrated on N=30 accepted OSDI '25/'26 + ICDE figures (top-venue-composition-and-typography-study.md)
    and Rougier *Ten Simple Rules* Fig. 3 (journal vs. oral slide & mobile preview legibility):
      Tier 1 (Zone/Panel Header):      7.8 pt (paper baseline)
      Tier 2 (Primary Module Title):   7.0 pt
      Tier 3 (Subtitle / Micro Cell):  6.3 pt
      Tier 4 (Edge Label / Bit Ruler): 5.8 pt (>= 5.5 pt legibility floor)
      Subcaption ((a) ... (b) ...):    6.8 pt
    """
    if medium not in VALID_MEDIA:
        raise ValueError(f"Unsupported medium {medium!r}; expected one of {VALID_MEDIA}")
    slot_pt = LATEX_SLOTS_PT.get(slot, 485.0 if canvas_w >= 600 else 236.0)
    m_prof = dict(_MEDIUM_FALLBACK_PROFILES[medium])
    if medium != "paper":
        try:
            import palette_themes as _pt_dyn  # type: ignore
            _ext_fn = getattr(_pt_dyn, "get_medium_profile", None)
            if callable(_ext_fn):
                ext_p = _ext_fn(medium)
                if isinstance(ext_p, dict):
                    for k_src, k_dst in (
                        ("font_scale", "font_scale"),
                        ("stroke_scale", "stroke_scale"),
                        ("min_pt", "min_printed_pt"),
                        ("max_words_per_panel", "max_words_recommended"),
                    ):
                        if k_src in ext_p and isinstance(ext_p[k_src], (int, float)):
                            m_prof[k_dst] = float(ext_p[k_src])
        except Exception:
            pass

    f_scale = float(m_prof["font_scale"])
    p_scale = float(m_prof["padding_scale"])
    hdr = font_px_for_printed_pt(7.8 * f_scale, canvas_w, slot_pt)
    title = font_px_for_printed_pt(7.0 * f_scale, canvas_w, slot_pt)
    body = font_px_for_printed_pt(6.3 * f_scale, canvas_w, slot_pt)
    micro = font_px_for_printed_pt(5.8 * f_scale, canvas_w, slot_pt)
    subcap = font_px_for_printed_pt(6.8 * f_scale, canvas_w, slot_pt)
    out: Dict[str, object] = {
        "slot_pt": slot_pt,
        "scale": round(slot_pt / max(1.0, float(canvas_w)), 3),
        "header_px": hdr,
        "header_h": round(hdr * (1.95 if medium == "paper" else 2.15), 1),
        "title_px": title,
        "body_px": body,
        "micro_floor_px": micro,
        "subcaption_px": subcap,
        "tier1_px": hdr,
        "tier2_px": title,
        "tier3_px": body,
        "tier4_px": micro,
        "card_icon_px": round(title * 1.9, 1),
        "header_icon_px": round(hdr * 1.25, 1),
        "actor_icon_px": round(title * 2.5, 1),
        "medium": medium,
        "font_scale": round(f_scale, 3),
        "stroke_scale": round(float(m_prof["stroke_scale"]), 3),
        "padding_scale": round(p_scale, 3),
        "min_printed_pt": round(float(m_prof["min_printed_pt"]), 2),
        "recommended_pad_x": round(10.0 * p_scale, 1),
        "recommended_pad_y": round(7.0 * p_scale, 1),
        "max_words_recommended": int(round(float(m_prof["max_words_recommended"]))),
    }
    return out


def _decode_html_entities(s: str) -> str:
    return (
        s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
         .replace("&nbsp;", " ").replace("&times;", "×").replace("&rarr;", "→")
         .replace("&larr;", "←").replace("&harr;", "↔").replace("&ndash;", "–")
         .replace("&mdash;", "—").replace("&middot;", "·").replace("&le;", "≤")
         .replace("&ge;", "≥").replace("&minus;", "−").replace("&isin;", "∈")
         .replace("&notin;", "∉").replace("&Delta;", "Δ").replace("&tau;", "τ")
         .replace("&delta;", "δ").replace("&oplus;", "⊕").replace("&otimes;", "⊗")
    )


def _helvetica_char_width_em(ch: str) -> float:
    """Proportional Helvetica Neue / Arial glyph advance width in em (validated 0.00-0.03 vs Chromium PDF)."""
    if ch in "ilI|!.,;:'`·":
        return 0.28
    if ch in "fjrt()[]{}/\\-– ":
        return 0.34
    if ch in "mwMW@%&ΔΩ⊕⊗→←↔—":
        return 0.80
    if ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        return 0.66
    if ch in "0123456789+−=×≤≥<>~±∈∉":
        return 0.55
    if ord(ch) > 0x2E80:  # CJK full-width
        return 1.00
    return 0.52


def estimate_text_box_fit(
    text: str,
    w: float,
    h: float,
    font_size: float = 10.0,
    bold: bool = False,
    icon_w: float = 0.0,
    wrap: bool = True,
    spacing_x: float = 0.0,
    font_px: Optional[float] = None,
) -> Dict[str, object]:
    """
    v15 Calibrated Deterministic Text-to-Box Fit Estimator (validated 0.00-0.03 abs error vs PyMuPDF GT).
    Computes proportional Helvetica line width, exact ink height (1.08*fs_0 + sum_{i>=1}(1.32*fs_i)),
    silent `whiteSpace=wrap` line expansion, embedded-icon deduction, and breathing padding (px).
    """
    base_fs = float(font_px if font_px is not None else font_size)
    if not text:
        return {
            "est_w": 0.0, "est_h": 0.0, "est_h_wrap": 0.0,
            "n_lines": 0, "n_lines_wrap": 0, "words": 0, "plain_len": 0,
            "h_fill": 0.0, "v_fill": 0.0, "v_fill_wrap": 0.0,
            "h_pad": round(float(w) / 2.0, 2), "v_pad": round(float(h) / 2.0, 2),
            "fits": True, "med_font_px": base_fs, "min_font_px": base_fs,
            "plain_text": "",
        }
    raw_lines = re.split(r"<br\s*/?>|\n", text, flags=re.IGNORECASE)
    line_widths: List[float] = []
    line_fonts: List[float] = []
    line_sub_sup: List[bool] = []
    plain_lines: List[str] = []
    cur_fs = base_fs
    for ln in raw_lines:
        m_fs = re.findall(r"font-size\s*:\s*([0-9]+(?:\.[0-9]+)?)px", ln, flags=re.IGNORECASE)
        if m_fs:
            cur_fs = float(m_fs[-1])
        eff_fs = float(m_fs[0]) if m_fs else (base_fs if not line_fonts else cur_fs)
        has_sub = bool(re.search(r"<(sub|sup)\b", ln, flags=re.IGNORECASE))
        plain = _decode_html_entities(re.sub(r"<[^>]+>", "", ln)).strip()
        if not plain:
            continue
        is_b = bool(bold) or ("<b>" in ln or "<b " in ln or "font-weight:700" in ln or "font-weight:bold" in ln)
        lw = sum(_helvetica_char_width_em(ch) for ch in plain) * eff_fs * (1.06 if is_b else 1.0)
        if has_sub:
            lw *= 0.96
        line_widths.append(lw)
        line_fonts.append(eff_fs)
        line_sub_sup.append(has_sub)
        plain_lines.append(plain)

    if not line_widths:
        return {
            "est_w": 0.0, "est_h": 0.0, "est_h_wrap": 0.0,
            "n_lines": 0, "n_lines_wrap": 0, "words": 0, "plain_len": 0,
            "h_fill": 0.0, "v_fill": 0.0, "v_fill_wrap": 0.0,
            "h_pad": round(float(w) / 2.0, 2), "v_pad": round(float(h) / 2.0, 2),
            "fits": True, "med_font_px": base_fs, "min_font_px": base_fs,
            "plain_text": "",
        }

    est_w = max(line_widths)
    est_h = 1.08 * line_fonts[0] + sum(1.32 * fs_i for fs_i in line_fonts[1:])
    if any(line_sub_sup):
        est_h += 0.08 * line_fonts[-1]

    avail_w = max(4.0, float(w) - float(icon_w))
    wrap_avail_w = max(4.0, float(w) - float(icon_w) - max(4.0, float(spacing_x)))
    est_h_wrap = est_h
    n_lines_wrap = len(line_widths)
    if wrap:
        extra_h = 0.0
        for lw, eff_fs in zip(line_widths, line_fonts):
            if lw > wrap_avail_w * 1.01:
                wraps = max(1, int(math.ceil(lw / wrap_avail_w)))
                if wraps > 1:
                    extra_h += (wraps - 1) * 1.32 * eff_fs
                    n_lines_wrap += (wraps - 1)
        est_h_wrap = est_h + extra_h

    h_fill = est_w / avail_w
    v_fill = est_h / max(4.0, float(h))
    v_fill_wrap = est_h_wrap / max(4.0, float(h))
    h_pad = (avail_w - est_w) / 2.0
    v_pad = (float(h) - est_h_wrap) / 2.0
    plain_joined = " ".join(plain_lines)
    words = len(plain_joined.split())
    plain_len = len(plain_joined)
    sorted_fs = sorted(line_fonts)
    fits = (
        h_fill <= 0.85
        and v_fill_wrap <= 0.82
        and v_pad >= 2.0
        and (plain_len < 3 or h_pad >= 4.0)
    )
    return {
        "est_w": round(est_w, 1),
        "est_h": round(est_h, 1),
        "est_h_wrap": round(est_h_wrap, 1),
        "n_lines": len(line_widths),
        "n_lines_wrap": n_lines_wrap,
        "words": words,
        "plain_len": plain_len,
        "h_fill": round(h_fill, 3),
        "v_fill": round(v_fill, 3),
        "v_fill_wrap": round(v_fill_wrap, 3),
        "h_pad": round(h_pad, 2),
        "v_pad": round(v_pad, 2),
        "fits": fits,
        "med_font_px": sorted_fs[len(sorted_fs) // 2],
        "min_font_px": min(line_fonts),
        "plain_text": plain_joined,
    }


def recommended_box_size(
    text: str,
    font_size: float = 12.0,
    bold: bool = False,
    icon_w: float = 0.0,
    compact: bool = False,
    font_px: Optional[float] = None,
) -> Tuple[int, int]:
    """
    v15 Text-Driven Box Sizing Helper (Law 17 — eliminates border scraping before drawing).
    Primary card targets: h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10px, v_pad >= 7px.
    Compact micro-slot targets: h_fill <= 0.78, v_fill <= 0.75, h_pad >= 6px, v_pad >= 4px.
    """
    eff_fs = float(font_px if font_px is not None else font_size)
    fit = estimate_text_box_fit(text, w=2000.0, h=2000.0, font_size=eff_fs, bold=bold, icon_w=icon_w, wrap=False)
    h_pad_min = 6.0 if compact else 10.0
    v_pad_min = 4.0 if compact else 7.0
    max_hf = 0.78 if compact else 0.72
    max_vf = 0.75 if compact else 0.70
    rec_w = max(float(fit["est_w"]) / max_hf, float(fit["est_w"]) + 2.0 * h_pad_min) + float(icon_w)
    rec_h = max(float(fit["est_h"]) / max_vf, float(fit["est_h"]) + 2.0 * v_pad_min)
    return int(math.ceil(rec_w / 2.0) * 2), int(math.ceil(rec_h / 2.0) * 2)


def estimate_html_text_metrics(
    html_text: str, base_font_px: float, line_height: float = 1.18
) -> Tuple[float, float, int, float, float]:
    """
    Estimate rendered (text_w_px, text_h_px, n_lines, effective_median_font_px, min_font_px)
    from Draw.io HTML cell text containing `<br/>` and inline `font-size:Xpx` spans.
    """
    if not html_text:
        return 0.0, 0.0, 0, base_font_px, base_font_px
    raw_lines = re.split(r"<br\s*/?>", html_text, flags=re.IGNORECASE)
    line_heights: List[float] = []
    line_widths: List[float] = []
    line_fonts: List[float] = []
    cur_fs = base_font_px
    for ln in raw_lines:
        m_fs = re.findall(r"font-size\s*:\s*([0-9]+(?:\.[0-9]+)?)px", ln)
        if m_fs:
            cur_fs = float(m_fs[-1])
        # First line with <b> uses base_font_px unless explicitly overridden inside same line
        eff_fs = float(m_fs[0]) if m_fs else (base_font_px if len(line_fonts) == 0 else cur_fs)
        plain = re.sub(r"<[^>]+>", "", ln)
        plain = (
            plain.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
                 .replace("&nbsp;", " ").replace("&times;", "×").replace("&rarr;", "→")
                 .replace("&ndash;", "–").replace("&mdash;", "—").replace("&middot;", "·")
                 .replace("&le;", "≤").replace("&ge;", "≥").strip()
        )
        if not plain:
            continue
        is_bold = "<b>" in ln or "<b " in ln
        char_w = eff_fs * (0.54 if is_bold else 0.50)
        line_widths.append(len(plain) * char_w)
        line_heights.append(eff_fs * line_height)
        line_fonts.append(eff_fs)
    if not line_heights:
        return 0.0, 0.0, 0, base_font_px, base_font_px
    total_h = sum(line_heights)
    max_w = max(line_widths)
    sorted_fs = sorted(line_fonts)
    med_fs = sorted_fs[len(sorted_fs) // 2]
    return max_w, total_h, len(line_heights), med_fs, min(line_fonts)


def fit_box_height(
    html_text: str, base_font_px: float, min_h: float = 24.0, line_height: float = 1.18
) -> float:
    """Compute empirically snug SIGMOD/VLDB leaf container height (text_h/box_h ~ 68-82%)."""
    _, th, n_lines, med_fs, _ = estimate_html_text_metrics(html_text, base_font_px, line_height)
    pad = (0.85 if n_lines <= 1 else 0.72) * med_fs
    return round(max(min_h, th + pad), 1)


def find_chrome_binary() -> str:
    """Locate Chrome/Chromium on macOS or Linux."""
    candidates = [
        os.environ.get("CHROME_BIN", ""),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        shutil.which("google-chrome") or "",
        shutil.which("google-chrome-stable") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise FileNotFoundError(
        "Chrome/Chromium binary not found. Install Google Chrome or set CHROME_BIN."
    )


def hex_hsv(hex_col: str) -> Optional[Tuple[float, float, float]]:
    if not isinstance(hex_col, str):
        return None
    s = hex_col.strip()
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", s):
        return None
    r = int(s[1:3], 16) / 255.0
    g = int(s[3:5], 16) / 255.0
    b = int(s[5:7], 16) / 255.0
    return colorsys.rgb_to_hsv(r, g, b)


_CRAMERI_FALLBACK_STOPS: Dict[str, Tuple[str, ...]] = {
    "batlow": ("#011959", "#103F60", "#1B5C5A", "#3C6D4E", "#687B3E", "#9E893B", "#D29853", "#F4A67A", "#FACCFA"),
    "lipari": ("#031326", "#133155", "#2B517A", "#566C8C", "#85838F", "#B59A8B", "#DFB589", "#F7D59C", "#FDF5DA"),
    "navia":  ("#021326", "#0D3559", "#185A7D", "#287E8F", "#439F95", "#6DBE97", "#A1D89F", "#D5EDB8", "#FBF9E3"),
    "lajolla": ("#1A150E", "#462619", "#783822", "#AA4E29", "#D36C34", "#EA9349", "#F5BD6E", "#FAE2A0", "#FFFFCC"),
    "oslo":   ("#010409", "#0E243D", "#1E4670", "#33699B", "#528DC0", "#7BB0D9", "#A8D0EB", "#D5E8F5", "#FFFFFF"),
    "vik":    ("#001260", "#1D4E89", "#5989B5", "#A5C4DC", "#ECECEC", "#DFB399", "#C1744B", "#943615", "#590007"),
    "roma":   ("#7E1700", "#AC4D1B", "#D1894B", "#E8C38E", "#F4F0D8", "#B5DEC8", "#65B3B4", "#2B7D9E", "#1A3399"),
    "broc":   ("#2C194C", "#54457F", "#877BB0", "#C0BAD8", "#F1F1F1", "#C7CFAF", "#93A26D", "#5E7435", "#263C09"),
    "berlin": ("#9EB0FF", "#5776BE", "#27416E", "#131A24", "#190E0C", "#4B1D19", "#8E423B", "#D27971", "#FFACAC"),
    "romao":  ("#7E1700", "#C46D3B", "#E8C38E", "#B5DEC8", "#3D92A8", "#224697", "#53257E", "#7E1700"),
}


def _interp_hex_stops(stops: Sequence[str], t: float) -> str:
    """Linearly interpolate a list of `#RRGGBB` hex stops for `t in [0.0, 1.0]`."""
    clean = [s.strip() for s in stops if isinstance(s, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", s.strip())]
    if not clean:
        return "#DCE6F2"
    if len(clean) == 1:
        return clean[0].upper()
    tc = max(0.0, min(1.0, float(t)))
    pos = tc * (len(clean) - 1)
    i0 = min(len(clean) - 2, int(math.floor(pos)))
    frac = pos - i0
    c0, c1 = clean[i0], clean[i0 + 1]
    r = int(round((1.0 - frac) * int(c0[1:3], 16) + frac * int(c1[1:3], 16)))
    g = int(round((1.0 - frac) * int(c0[3:5], 16) + frac * int(c1[3:5], 16)))
    b = int(round((1.0 - frac) * int(c0[5:7], 16) + frac * int(c1[5:7], 16)))
    return f"#{max(0, min(255, r)):02X}{max(0, min(255, g)):02X}{max(0, min(255, b)):02X}"


def _sample_scientific_hex(cmap_name: str, t: float, stops: Optional[Sequence[str]] = None) -> str:
    """Sample `#RRGGBB` from explicit `stops`, `palette_themes.sample_scientific_cmap`, or Crameri fallback."""
    if stops is not None and len(stops) >= 2:
        return _interp_hex_stops(stops, t)
    try:
        import palette_themes as _pt_cmap  # type: ignore
        _fn = getattr(_pt_cmap, "sample_scientific_cmap", None)
        if callable(_fn):
            val = _fn(cmap_name, float(t))
            if isinstance(val, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", val.strip()):
                return val.strip().upper()
    except Exception:
        pass
    fb = _CRAMERI_FALLBACK_STOPS.get((cmap_name or "batlow").strip().lower(), _CRAMERI_FALLBACK_STOPS["batlow"])
    return _interp_hex_stops(fb, t)


def _blend_hex(hx: str, target_hx: str, alpha: float) -> str:
    """Blend `#RRGGBB` toward `target_hx` by `alpha in [0, 1]`."""
    s = (hx or "").strip()
    t = (target_hx or "").strip()
    if not (re.fullmatch(r"#[0-9A-Fa-f]{6}", s) and re.fullmatch(r"#[0-9A-Fa-f]{6}", t)):
        return hx
    a = max(0.0, min(1.0, float(alpha)))
    r = int(round((1.0 - a) * int(s[1:3], 16) + a * int(t[1:3], 16)))
    g = int(round((1.0 - a) * int(s[3:5], 16) + a * int(t[3:5], 16)))
    b = int(round((1.0 - a) * int(s[5:7], 16) + a * int(t[5:7], 16)))
    return f"#{r:02X}{g:02X}{b:02X}"


def _normalize_html_label(label: str) -> str:
    """Convert raw newlines in user labels to HTML `<br/>` for consistent Draw.io + SVG rendering."""
    if not label:
        return ""
    return str(label).replace("\r\n", "<br/>").replace("\n", "<br/>")


def _xml_escape_text(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _html_to_svg_tspans(html_str: str) -> str:
    """Convert inline HTML (`<sub>`, `<sup>`, `<b>`, `<i>`) into valid pure-SVG `<tspan>` markup."""
    if not html_str:
        return ""
    s = re.sub(r"<br\s*/?>", " ", html_str, flags=re.IGNORECASE)
    tokens = re.split(r"(</?(?:sub|sup|b|i)\b[^>]*>)", s, flags=re.IGNORECASE)
    out: List[str] = []
    stack: List[str] = []
    for tok in tokens:
        if not tok:
            continue
        m_open = re.fullmatch(r"<(sub|sup|b|i)\b[^>]*>", tok, flags=re.IGNORECASE)
        m_close = re.fullmatch(r"</(sub|sup|b|i)\s*>", tok, flags=re.IGNORECASE)
        if m_open:
            tag = m_open.group(1).lower()
            stack.append(tag)
            if tag == "sub":
                out.append('<tspan baseline-shift="sub" font-size="72%">')
            elif tag == "sup":
                out.append('<tspan baseline-shift="super" font-size="72%">')
            elif tag == "b":
                out.append('<tspan font-weight="700">')
            elif tag == "i":
                out.append('<tspan font-style="italic">')
        elif m_close:
            tag = m_close.group(1).lower()
            if stack and stack[-1] == tag:
                stack.pop()
                out.append("</tspan>")
        else:
            plain = _decode_html_entities(re.sub(r"<[^>]+>", "", tok))
            out.append(_xml_escape_text(plain))
    while stack:
        stack.pop()
        out.append("</tspan>")
    return "".join(out)


# ==============================================================================
# CALM DARK-OUTLINED + MUTED-PASTEL SYSTEMS SVG ICONS (24x24 viewBox)
# ==============================================================================

def svg_wrap(vb_w: float, vb_h: float, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{vb_w:g}" height="{vb_h:g}" '
        f'viewBox="0 0 {vb_w:g} {vb_h:g}" fill="none" stroke-linecap="round" '
        f'stroke-linejoin="round">{body}</svg>'
    )


def svg_sub(text: str) -> str:
    return f'<tspan baseline-shift="sub" font-size="74%">{text}</tspan>'


def svg_sup(text: str) -> str:
    return f'<tspan baseline-shift="super" font-size="74%">{text}</tspan>'


def svg_to_drawio_uri(svg_str: str) -> str:
    """Draw.io-canonical SVG data URI (no `;base64;` semicolon that breaks style parsing)."""
    b64 = base64.b64encode(svg_str.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml,{b64}"


def resolve_icon_svg(icon_name_or_svg: str, accent: Optional[str] = None) -> str:
    """Resolve an icon registry name (with optional Morandi accent override) or pass through raw SVG."""
    if icon_name_or_svg in ICON_CATALOG:
        return render_icon(icon_name_or_svg, accent=accent)
    if icon_name_or_svg in ICONS:
        return ICONS[icon_name_or_svg]
    return icon_name_or_svg


ICONS: Dict[str, str] = build_default_icons()


# ==============================================================================
# NATIVE UNCOMPRESSED DRAW.IO XML BUILDER (v5 CALM NESTING & DATA PRIMITIVES)
# ==============================================================================

class DrawioBuilder:
    """Build native Draw.io (<mxfile>) diagrams with calm academic styling and natural nesting."""

    def __init__(
        self,
        diagram_id: str,
        name: str,
        width: int,
        height: int,
        *,
        asset_policy: str = _DEFAULT_ASSET_POLICY,
        strict_pure_vector: Optional[bool] = None,
    ):
        self.diagram_id = diagram_id
        self.name = name
        self.width = int(width)
        self.height = int(height)
        self.asset_policy: str = _resolve_asset_policy(asset_policy, strict_pure_vector)
        self.asset_manifest: List[Dict[str, Any]] = []
        self.cells: List[ET.Element] = []
        self._cell_boxes: Dict[str, Tuple[float, float, float, float, str]] = {}
        self._seq = 10

    def _next_id(self, prefix: str = "c") -> str:
        self._seq += 1
        return f"{prefix}_{self._seq}"

    def _resolve_bbox(self, cid_or_rect: object) -> Tuple[float, float, float, float]:
        """Resolve either an explicit `(x, y, w, h)` tuple or a cell id into absolute `(x, y, w, h)`."""
        if isinstance(cid_or_rect, (tuple, list)) and len(cid_or_rect) == 4:
            return tuple(float(v) for v in cid_or_rect)  # type: ignore[return-value]
        cid = str(cid_or_rect)
        if cid not in self._cell_boxes:
            raise KeyError(f"Unknown cell id '{cid}' in _resolve_bbox")
        x, y, w, h, par = self._cell_boxes[cid]
        while par not in ("", "0", "1") and par in self._cell_boxes:
            px, py, _, _, par = self._cell_boxes[par]
            x += px
            y += py
        return (x, y, w, h)

    def _emit_vertex(
        self, cid: str, label: str, style_tokens: List[str],
        x: float, y: float, w: float, h: float, parent: str = "1",
    ) -> str:
        # Keep the toolkit renderer's padding and native draw.io labels in sync.
        # Explicit native spacing wins; do not add the same inset twice.
        style_tokens = list(style_tokens)
        style_values = dict(token.split("=", 1) for token in style_tokens if "=" in token)
        for side in ("Left", "Top", "Right", "Bottom"):
            custom, native = f"text{side}Pad", f"spacing{side}"
            if custom in style_values and native not in style_values:
                style_tokens.append(f"{native}={style_values[custom]}")
        cell = ET.Element(
            "mxCell",
            {"id": cid, "value": label, "style": ";".join(style_tokens) + ";", "vertex": "1", "parent": parent},
        )
        ET.SubElement(
            cell, "mxGeometry",
            {"x": f"{x:g}", "y": f"{y:g}", "width": f"{w:g}", "height": f"{h:g}", "as": "geometry"},
        )
        self.cells.append(cell)
        self._cell_boxes[cid] = (float(x), float(y), float(w), float(h), parent)
        return cid

    def _text_style_tokens(
        self, font_color: str, font_size: float, bold: bool,
        align: str, valign: str, spacing: int,
    ) -> List[str]:
        return [
            "whiteSpace=wrap",
            "html=1",
            "shadow=0",
            "fontFamily=Helvetica",
            f"fontSize={font_size}",
            f"fontStyle={1 if bold else 0}",
            f"fontColor={font_color}",
            f"align={align}",
            f"verticalAlign={valign}",
            f"spacing={spacing}",
        ]

    # --------------------------------------------------------------------------
    # 1. Authentic Top-Conference Enclosing & Controlled Nesting Primitives
    # --------------------------------------------------------------------------
    def add_titled_group(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        cid: Optional[str] = None,
        parent: str = "1",
        header_fill: str = PALETTE["amber_mid"],
        header_color: str = PALETTE["ink"],
        body_fill: str = PALETTE["white"],
        stroke: str = PALETTE["rule_dk"],
        stroke_width: float = 1.05,
        header_h: float = 21.0,
        arc_size: int = 5,
        title_size: float = 9.2,
        title_align: str = "center",
        icon: Optional[str] = None,
        icon_accent: Optional[str] = None,
        icon_size: float = 14.5,
    ) -> str:
        """
        HiState / SplitZip / Narwhal style clean nested container with a muted header strip
        and optional crisp inline header icon (`icon="gpu"`, `icon="database"`, ...).
        Rendered on Layer 0 (behind nested children) and skipped by sibling overlap checks.
        """
        cid = cid or self._next_id("tgrp")
        st = [
            "shape=titledGroup",
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            f"headerHeight={header_h:g}",
            f"headerFillColor={header_fill}",
            f"fillColor={body_fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            "role=zone",
            *self._text_style_tokens(header_color, title_size, True, title_align, "middle", 4),
        ]
        if icon:
            left_pad = icon_size + 11.0 if title_align == "left" else 0.0
            if left_pad > 0:
                st.append(f"textLeftPad={left_pad:g}")
                st.append(f"spacingLeft={left_pad:g}")
        self._emit_vertex(cid, title, st, x, y, w, h, parent)
        if icon:
            iy = max(1.5, (header_h - icon_size) / 2.0)
            self.add_icon(
                7.0, iy, icon_size, icon_size, icon, accent=icon_accent,
                cid=f"{cid}_ico", parent=cid, role="decor",
            )
        return cid

    def add_dashed_group(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["stone_lt"],
        stroke: str = PALETTE["rule_dk"],
        stroke_width: float = 1.05,
        arc_size: int = 6,
        title_color: str = PALETTE["ink_sub"],
        title_size: float = 9.0,
    ) -> str:
        """PolarKV / Narwhal / SIEVE style dashed subsystem/node boundary cleanly nesting children."""
        return self.add_zone(
            x, y, w, h, title=title, cid=cid or self._next_id("dgrp"), parent=parent,
            fill=fill, stroke=stroke, stroke_width=stroke_width, dashed=True,
            arc_size=arc_size, title_color=title_color, title_size=title_size,
        )

    def add_zone(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["stone_lt"],
        stroke: str = "none",
        stroke_width: float = 1.0,
        dashed: bool = True,
        arc_size: int = 6,
        title_color: str = PALETTE["ink_sub"],
        title_size: float = 9.0,
        borderless: bool = False,
    ) -> str:
        """Layer-0 ultra-soft tinted or dashed semantic grouping zone (cleanly nests children).
        Pass `borderless=True` (v14) to switch any legacy zone to strokeColor=none in one flag."""
        cid = cid or self._next_id("zone")
        eff_stroke = "none" if borderless else stroke
        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"fillColor={fill}",
            f"strokeColor={eff_stroke}",
            f"strokeWidth={0.0 if borderless else stroke_width}",
            f"arcSize={arc_size}",
            "role=zone",
            *self._text_style_tokens(title_color, title_size, True, "left", "top", 5),
        ]
        if borderless or eff_stroke == "none":
            st.append("semanticKind=borderless_zone")
        if dashed and eff_stroke != "none":
            st.extend(["dashed=1", "dashPattern=5 3"])
        return self._emit_vertex(cid, title, st, x, y, w, h, parent)

    def add_borderless_zone(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        fill: str = PALETTE["stone_lt"],
        accent_bar: str = "top",
        accent_color: Optional[str] = None,
        accent_thickness: float = 2.0,
        arc_size: int = 2,
        title_color: Optional[str] = None,
        title_size: float = 9.8,
        title_align: str = "left",
        icon: Optional[str] = None,
        icon_accent: str = "slate",
        icon_size: float = 14.0,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v14 Borderless-by-Default Logical Grouping Zone (Law 13):
        Defines a semantic region via ultra-light tint wash (`strokeColor=none`) plus an
        optional thin top or left accent rule (`accent_bar='top'|'left'|'none'`) and clean
        title — eliminating redundant box-in-box borders while keeping layout tight.
        """
        cid = cid or self._next_id("bzone")
        bar_mode = accent_bar if accent_bar in ("top", "left", "none") else "top"
        acol = accent_color or PALETTE["blue"]
        tcol = title_color or PALETTE["ink"]
        bar_pad_l = (accent_thickness + 5.0) if bar_mode == "left" else 4.0
        bar_pad_t = (accent_thickness + 2.0) if bar_mode == "top" else 2.0
        ico_pad = (icon_size + 6.0) if icon else 0.0
        st = [
            "shape=borderlessZone",
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            f"fillColor={fill}",
            "strokeColor=none",
            "strokeWidth=0",
            f"accentBar={bar_mode}",
            f"accentColor={acol}",
            f"accentThickness={accent_thickness:g}",
            "role=zone",
            "semanticKind=borderless_zone",
            *self._text_style_tokens(tcol, title_size, True, title_align, "top", 4),
        ]
        if title_align == "left":
            st.append(f"textLeftPad={bar_pad_l + ico_pad:.1f}")
        st.append(f"textTopPad={bar_pad_t:.1f}")
        self._emit_vertex(cid, title, st, x, y, w, h, parent)
        if icon:
            ix = (bar_pad_l + 3.0) if title_align == "left" else max(4.0, (w - icon_size) / 2.0)
            iy = bar_pad_t + 3.5
            self.add_icon(
                ix, iy, icon_size, icon_size, icon, accent=icon_accent,
                cid=f"{cid}_ico", parent=cid, role="decor",
            )
        return cid

    def add_boundary_frame(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        subtitle: str = "",
        border_style: str = "solid",
        title_pos: str = "top_left_inset",
        fill: str = "white",
        stroke: Optional[str] = None,
        stroke_width: float = 0.9,
        arc_size: int = 0,
        title_size: float = 10.2,
        title_color: Optional[str] = None,
        subtitle_size: float = 8.6,
        subtitle_color: str = "#4B5563",
        pill_fill: str = "#FFFFFF",
        pill_stroke: Optional[str] = None,
        pill_x: Optional[float] = None,
        icon: Optional[str] = None,
        icon_accent: str = "slate",
        icon_size: float = 14.0,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v16 Adaptive Academic Boundary Frame (Law 13 — F1 Dashed / F2 Solid / F3 Hybrid):
        Crisp OSDI/SOSP/SIGMOD hardware-tier, node, privilege, or deployment boundary
        without SaaS header banners. Supports:
          - `border_style`: `"solid"` (F2/F3 physical tier) | `"dashed"` (F1/F3 logical scope)
          - `title_pos`: `"top_left_inset"` | `"top_outside"` | `"top_border_pill"`
          - `fill`: `"white"` | `"wash"` | `"none"` | explicit `#HEX`
          - `stroke`: defaults to achromatic `"#1F2937"` (solid) or `"#64748B"` (dashed)
          - `arc_size`: `0` (sharp) or `2..6` (restrained outer rounding)
        """
        cid = cid or self._next_id("bframe")
        P = PALETTE
        b_style = border_style if border_style in ("solid", "dashed") else "solid"
        t_pos = title_pos if title_pos in ("top_left_inset", "top_outside", "top_border_pill") else "top_left_inset"
        if fill == "white":
            eff_fill = P["white"]
        elif fill == "wash":
            eff_fill = P["stone_lt"]
        elif fill == "none":
            eff_fill = "none"
        else:
            eff_fill = fill
        eff_stroke = stroke or ("#64748B" if b_style == "dashed" else "#1F2937")
        tcol = title_color or P["ink"]

        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            f"fillColor={eff_fill}",
            f"strokeColor={eff_stroke}",
            f"strokeWidth={stroke_width:g}",
            "shadow=0",
            "role=zone",
            "semanticKind=boundary_frame",
            f"borderStyle={b_style}",
            f"titlePos={t_pos}",
        ]
        if b_style == "dashed":
            st.extend(["dashed=1", "dashPattern=5 3"])
        self._emit_vertex(cid, "", st, x, y, w, h, parent)

        if title:
            html_lbl = (
                f"<b>{title}</b> "
                f"<span style='font-weight:400;font-size:{subtitle_size:g}px;color:{subtitle_color};'>"
                f"{subtitle}</span>"
                if subtitle
                else f"<b>{title}</b>"
            )
            ico_pad = (icon_size + 5.0) if icon else 0.0
            if t_pos == "top_outside":
                lbl_h = max(17.0, title_size + 6.0)
                ly = y - lbl_h - 2.0
                if icon:
                    self.add_icon(
                        x + 2.0, ly + max(0.0, (lbl_h - icon_size) / 2.0),
                        icon_size, icon_size, icon, accent=icon_accent,
                        cid=f"{cid}_ico", parent=parent, role="decor",
                    )
                self.add_text(
                    x + 2.0 + ico_pad, ly, max(24.0, w - 4.0 - ico_pad), lbl_h, html_lbl,
                    cid=f"{cid}_title", parent=parent, font_color=tcol, font_size=title_size,
                    bold=False, align="left", valign="bottom", role="decor",
                )
            elif t_pos == "top_border_pill":
                tw_title = estimate_html_text_metrics(f"<b>{title}</b>", title_size)[0]
                tw_sub = (4.5 + estimate_html_text_metrics(subtitle, subtitle_size)[0]) if subtitle else 0.0
                tw_est = tw_title * 1.07 + tw_sub
                pill_h = max(18.0, title_size + 7.0)
                pill_w = min(max(44.0, w - 20.0), tw_est + ico_pad + 20.0)
                px = float(pill_x) if pill_x is not None else (x + 12.0)
                py = y - pill_h / 2.0
                p_stroke = eff_stroke if pill_stroke is None else pill_stroke
                p_sw = 0.0 if str(p_stroke).lower() == "none" else max(0.7, stroke_width - 0.1)
                p_st = [
                    "rounded=1" if arc_size > 0 else "rounded=0",
                    f"arcSize={3 if arc_size > 0 else 0}",
                    f"fillColor={pill_fill}",
                    f"strokeColor={p_stroke}",
                    f"strokeWidth={p_sw:g}",
                    "shadow=0",
                    "role=decor",
                ]
                self._emit_vertex(f"{cid}_pill", "", p_st, px, py, pill_w, pill_h, parent)
                if icon:
                    self.add_icon(
                        px + 5.0, py + max(0.0, (pill_h - icon_size) / 2.0),
                        icon_size, icon_size, icon, accent=icon_accent,
                        cid=f"{cid}_ico", parent=parent, role="decor",
                    )
                self.add_text(
                    px + 5.0 + ico_pad, py, max(16.0, pill_w - 10.0 - ico_pad), pill_h, html_lbl,
                    cid=f"{cid}_title", parent=parent, font_color=tcol, font_size=title_size,
                    bold=False, align="left" if icon else "center", valign="middle", role="decor",
                )
            else:  # "top_left_inset"
                lbl_h = max(24.0, title_size + 12.0)
                if icon:
                    self.add_icon(
                        x + 7.0, y + 5.0,
                        icon_size, icon_size, icon, accent=icon_accent,
                        cid=f"{cid}_ico", parent=parent, role="decor",
                    )
                self.add_text(
                    x + 7.0 + ico_pad, y + 4.0, max(24.0, w - 14.0 - ico_pad), lbl_h, html_lbl,
                    cid=f"{cid}_title", parent=parent, font_color=tcol, font_size=title_size,
                    bold=False, align="left", valign="top", role="decor",
                )
        return cid

    def add_clean_section_header(
        self,
        x: float,
        y: float,
        w: float,
        title: str,
        subtitle: str = "",
        h: float = 20.0,
        rule: str = "bottom",
        rule_color: str = "#1F2937",
        rule_width: float = 0.85,
        title_color: str = "#111827",
        title_size: float = 10.0,
        subtitle_color: str = "#4B5563",
        subtitle_size: float = 8.4,
        align: str = "left",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v14 Authentic Academic Print Section Header (Law 15 — Anti-Cartoon):
        Pure white/transparent typographic heading with optional crisp hairline bottom/left
        rule (`rule='bottom'|'left'|'none'`). Replaces SaaS-dashboard colored rounded banners
        and header clipart icons with genuine OSDI / SIGMOD / VLDB print typography.
        """
        cid = cid or self._next_id("sechdr")
        if subtitle:
            html_lbl = (
                f"<b>{title}</b> "
                f"<span style='font-weight:400;font-size:{subtitle_size:g}px;color:{subtitle_color};'>"
                f"{subtitle}</span>"
            )
        else:
            html_lbl = f"<b>{title}</b>"
        lx = x + (5.0 if rule == "left" else 0.0)
        lw = max(16.0, w - (5.0 if rule == "left" else 0.0))
        self.add_text(
            lx, y, lw, h - (2.0 if rule == "bottom" else 0.0), html_lbl,
            cid=cid, parent=parent, font_color=title_color, font_size=title_size,
            bold=False, align=align, valign="middle", role="decor",
        )
        if rule == "bottom":
            self.add_free_edge(
                (x, y + h - 1.0), (x + w, y + h - 1.0),
                stroke=rule_color, stroke_width=rule_width, dashed=False,
                end_arrow="none", rounded=False, role="divider",
                cid=f"{cid}_rule", parent=parent,
            )
        elif rule == "left":
            self.add_free_edge(
                (x + 1.0, y + 2.0), (x + 1.0, y + h - 2.0),
                stroke=rule_color, stroke_width=max(1.8, rule_width * 2.0), dashed=False,
                end_arrow="none", rounded=False, role="divider",
                cid=f"{cid}_rule", parent=parent,
            )
        return cid

    def add_subcaption(
        self,
        x: float,
        y: float,
        w: float,
        label: str,
        h: float = 20.0,
        font_size: float = 9.5,
        font_color: str = PALETTE["ink"],
        bold: bool = False,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """Bottom-centered academic subfigure caption, e.g. `(a) Hierarchical Tiering`."""
        return self.add_text(
            x, y, w, h, label, cid=cid or self._next_id("subcap"), parent=parent,
            font_color=font_color, font_size=font_size, bold=bold,
            align="center", valign="top", role="subcaption",
        )

    # --------------------------------------------------------------------------
    # 1b. v10 Anti-Box-itis Stage Containers, Pictorial Tiles, Queues & Mediators
    # --------------------------------------------------------------------------
    def add_split_stage(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        split_ratio: float = 0.5,
        orientation: str = "horizontal",
        dashed_divider: bool = True,
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.25,
        divider_stroke: Optional[str] = None,
        arc_size: int = 12,
        title_pos: str = "top",
        title_size: float = 10.4,
        title_color: str = PALETTE["ink"],
        bold_title: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v10 Open Headerless Stage Envelope (Fig. 4 / Photon / Xorbits style):
        Clean rounded stage frame (`role=zone;semanticKind=split_stage`) with an optional
        internal dashed horizontal or vertical divider. Child tiles/modules sit cleanly
        inside with zero overlap errors, and edges still anchor cleanly to `cid`.
        """
        cid = cid or self._next_id("stage")
        valign = "bottom" if title_pos == "bottom" else "top"
        st = [
            "shape=splitStage",
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"splitOrientation={orientation}",
            f"splitRatio={split_ratio:g}",
            f"splitDashed={1 if dashed_divider else 0}",
            f"titlePos={title_pos}",
            "role=zone",
            "semanticKind=split_stage",
            *self._text_style_tokens(title_color, title_size, bold_title, "center", valign, 5),
        ]
        self._emit_vertex(cid, title, st, x, y, w, h, parent)
        dcol = divider_stroke or stroke
        if orientation == "horizontal":
            dy = round(h * max(0.05, min(0.95, split_ratio)), 1)
            self.add_free_edge(
                (0.0, dy), (w, dy), stroke=dcol, stroke_width=max(0.95, stroke_width - 0.15),
                dashed=dashed_divider, end_arrow="none", rounded=False,
                role="divider", cid=f"{cid}_div", parent=cid,
            )
        elif orientation == "vertical":
            dx = round(w * max(0.05, min(0.95, split_ratio)), 1)
            self.add_free_edge(
                (dx, 0.0), (dx, h), stroke=dcol, stroke_width=max(0.95, stroke_width - 0.15),
                dashed=dashed_divider, end_arrow="none", rounded=False,
                role="divider", cid=f"{cid}_div", parent=cid,
            )
        return cid

    def add_stacked_container(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str = "",
        layers: int = 3,
        offset: float = 5.0,
        fill: str = PALETTE["white"],
        back_fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        back_stroke: str = PALETTE["rule_dk"],
        stroke_width: float = 1.25,
        arc_size: int = 10,
        title_pos: str = "top",
        title_size: float = 10.4,
        title_color: str = PALETTE["ink"],
        bold_title: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v10 3-Layer Replicated Worker Container (Fig. 5 / Fangorn / ByteDance style):
        Upper-right offset stacked frames fitting strictly inside `(x, y, w, h)` so child
        operators, queues, and edges sit on top of the front frame with ZERO false overlap
        or edge-crossing errors.
        """
        cid = cid or self._next_id("stkgrp")
        layers = max(2, min(4, int(layers)))
        dx = offset * (layers - 1)
        fw, fh = max(24.0, w - dx), max(24.0, h - dx)
        for k in range(layers - 1, 0, -1):
            bx = x + k * offset
            by = y + (layers - 1 - k) * offset
            bg_st = [
                "rounded=1" if arc_size > 0 else "rounded=0",
                f"arcSize={arc_size}",
                f"fillColor={back_fill}",
                f"strokeColor={back_stroke}",
                f"strokeWidth={max(0.9, stroke_width - 0.25):g}",
                "role=zone",
                "stackBg=1",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_bg{k}", "", bg_st, bx, by, fw, fh, parent)
        valign = "bottom" if title_pos == "bottom" else "top"
        front_st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            "role=zone",
            "semanticKind=stacked_container",
            f"stackDx={dx:g}",
            *self._text_style_tokens(title_color, title_size, bold_title, "center", valign, 5),
        ]
        return self._emit_vertex(cid, title, front_st, x, y + dx, fw, fh, parent)

    def add_icon_tile(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        icon: str = "gpu",
        icon_accent: Optional[str] = None,
        icons: Optional[Sequence[Tuple[str, Optional[str]]]] = None,
        icon_size: float = 34.0,
        label_pos: str = "bottom",
        fill: str = "none",
        stroke: str = "none",
        stroke_width: float = 1.1,
        arc_size: int = 8,
        font_size: float = 9.6,
        font_color: str = PALETTE["ink"],
        bold: bool = False,
        icon_gap: float = 8.0,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v10 Borderless Pictorial Icon Tile / Multi-Icon Cluster (Fig. 4 style):
        Bold 28-44px pictorial icon(s) paired with a crisp label — borderless by default
        (`fill='none', stroke='none'`) or a clean tinted portrait slot (ZERO nested grey
        icon-well!). Supports `label_pos='bottom'|'top'|'left'|'right'` and multi-icon
        clusters via `icons=[('audio_note','blue'), ('image_frame','amber'), ...]`.
        """
        cid = cid or self._next_id("itile")
        if icons:
            icon_list: List[Tuple[str, Optional[str]]] = [
                (item, None) if isinstance(item, str) else (item[0], item[1] if len(item) > 1 else None)
                for item in icons
            ]
        else:
            icon_list = [(icon, icon_accent)]
        n_ico = max(1, len(icon_list))
        eff_size = float(icon_size)
        eff_gap = float(icon_gap) if n_ico > 1 else 0.0
        max_row_w = max(12.0, w - (8.0 if stroke != "none" else 2.0))
        if n_ico * eff_size + (n_ico - 1) * eff_gap > max_row_w:
            eff_gap = min(eff_gap, 4.0)
            if n_ico * eff_size + (n_ico - 1) * eff_gap > max_row_w:
                eff_size = max(12.0, (max_row_w - (n_ico - 1) * eff_gap) / n_ico)
        ico_row_w = n_ico * eff_size + (n_ico - 1) * eff_gap

        _, th, _, _, _ = estimate_html_text_metrics(label, font_size) if label else (0.0, 0.0, 0, font_size, font_size)
        lbl_h = (th + 4.0) if label else 0.0

        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            "semanticKind=icon_tile",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
        ]
        if role:
            st.append(f"role={role}")

        ico_positions: List[Tuple[float, float]] = []
        if label_pos == "top":
            st.extend(self._text_style_tokens(font_color, font_size, bold, "center", "top", 2))
            st.append("textTopPad=2")
            avail_y0 = (lbl_h + 4.0) if label else 3.0
            avail_h = max(eff_size, h - avail_y0 - 3.0)
            iy = avail_y0 + max(0.0, (avail_h - eff_size) / 2.0)
            sx0 = max(1.0, (w - ico_row_w) / 2.0)
            for i in range(n_ico):
                ico_positions.append((sx0 + i * (eff_size + eff_gap), iy))
        elif label_pos == "left":
            st.extend(self._text_style_tokens(font_color, font_size, bold, "left", "middle", 3))
            rpad = ico_row_w + 8.0
            st.append(f"textRightPad={rpad:g}")
            iy = max(2.0, (h - eff_size) / 2.0)
            sx0 = max(2.0, w - ico_row_w - 4.0)
            for i in range(n_ico):
                ico_positions.append((sx0 + i * (eff_size + eff_gap), iy))
        elif label_pos == "right":
            st.extend(self._text_style_tokens(font_color, font_size, bold, "left", "middle", 3))
            lpad = ico_row_w + 8.0
            st.append(f"textLeftPad={lpad:g}")
            st.append(f"spacingLeft={lpad:g}")
            iy = max(2.0, (h - eff_size) / 2.0)
            sx0 = 4.0
            for i in range(n_ico):
                ico_positions.append((sx0 + i * (eff_size + eff_gap), iy))
        else:  # "bottom"
            gap_v = 4.0 if label else 0.0
            content_h = eff_size + gap_v + lbl_h
            top_y = max(3.0, (h - content_h) / 2.0)
            st.extend(self._text_style_tokens(font_color, font_size, bold, "center", "top", 2))
            st.append(f"textTopPad={top_y + eff_size + 3.0:g}")
            sx0 = max(1.0, (w - ico_row_w) / 2.0)
            for i in range(n_ico):
                ico_positions.append((sx0 + i * (eff_size + eff_gap), top_y))

        self._emit_vertex(cid, label, st, x, y, w, h, parent)
        for idx, ((nm, acc), (ix, iy)) in enumerate(zip(icon_list, ico_positions)):
            self.add_icon(
                ix, iy, eff_size, eff_size, nm, accent=acc,
                cid=f"{cid}_ico{idx}", parent=cid, role="decor",
            )
        return cid

    def add_slot_queue(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        slots: int = 2,
        slot_colors: Optional[Sequence[str]] = None,
        slot_strokes: Optional[Sequence[str]] = None,
        filled: Optional[int] = None,
        label: str = "",
        label_pos: str = "bottom",
        label_offset: Tuple[float, float] = (0.0, 0.0),
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.1,
        arc_size: int = 22,
        font_size: float = 9.2,
        font_color: str = PALETTE["ink"],
        label_h: float = 16.0,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v10 Compact Tokenized FIFO Queue / Buffer Capsule (Fig. 5 style):
        Rounded white capsule holding `slots` colored square tokens (`[■][■]`) plus an
        optional math/text label above/below (`label_pos='bottom'|'top'|'top_right'|'bottom_right'`).
        Edges anchor directly to `(x, y, w, h)`.
        """
        cid = cid or self._next_id("squeue")
        slots = max(1, int(slots))
        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            "semanticKind=slot_queue",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            "shadow=0",
        ]
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, "", st, x, y, w, h, parent)

        pad_x, pad_y = 4.0, 3.5
        gap = 3.0 if slots > 1 else 0.0
        max_sw = (w - 2.0 * pad_x - gap * (slots - 1)) / slots
        max_sh = h - 2.0 * pad_y
        sq = max(4.0, min(max_sw, max_sh))
        row_w = slots * sq + gap * (slots - 1)
        sx0 = (w - row_w) / 2.0
        sy0 = (h - sq) / 2.0
        n_filled = slots if filled is None else max(0, min(slots, int(filled)))
        for i in range(slots):
            is_occ = i < n_filled
            if is_occ:
                scol = slot_colors[i % len(slot_colors)] if slot_colors else PALETTE["indigo_mid"]
                sstr = slot_strokes[i % len(slot_strokes)] if slot_strokes else PALETTE["indigo_dk"]
            else:
                scol = PALETTE["white"]
                sstr = PALETTE["rule_dk"]
            self.add_rect(
                sx0 + i * (sq + gap), sy0, sq, sq, label="",
                cid=f"{cid}_s{i}", parent=cid, fill=scol, stroke=sstr,
                stroke_width=0.95, arc_size=12, dashed=(not is_occ), role="decor",
            )
        if label:
            est_w, _, _, _, _ = estimate_html_text_metrics(label, font_size)
            lw = max(w + 26.0, est_w + 10.0)
            is_top = label_pos in ("top", "top_right", "top_left")
            if label_pos in ("top_right", "bottom_right"):
                lx = w * 0.45 + label_offset[0]
                l_align = "left"
            elif label_pos in ("top_left", "bottom_left"):
                lx = w * 0.55 - lw + label_offset[0]
                l_align = "right"
            else:
                lx = (w - lw) / 2.0 + label_offset[0]
                l_align = "center"
            ly = ((-label_h - 1.0) if is_top else (h + 1.5)) + label_offset[1]
            self.add_text(
                lx, ly, lw, label_h, label, cid=f"{cid}_lbl", parent=cid,
                font_color=font_color, font_size=font_size, align=l_align,
                valign="bottom" if is_top else "top", role="decor",
            )
        return cid

    def add_callout_label(
        self,
        p_target: Tuple[float, float],
        p_text: Tuple[float, float],
        label: str,
        italic: bool = True,
        dashed: bool = True,
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.15,
        font_size: float = 9.2,
        font_color: str = PALETTE["ink"],
        text_w: float = 56.0,
        text_h: float = 16.0,
        end_arrow: str = "block",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v10 Inline Dashed Pointer Annotation (Fig. 5 `*handles*` / `*data*` style):
        Borderless italic/plain label + short diagonal dashed leader arrow pointing
        directly to a queue token or memory pool without triggering overlaps/crossings.
        """
        cid = cid or self._next_id("clbl")
        tx_c, ty_c = float(p_text[0]), float(p_text[1])
        gx, gy = float(p_target[0]), float(p_target[1])
        dx, dy = gx - tx_c, gy - ty_c
        hw = max(6.0, text_w * 0.34)
        hh = max(5.0, text_h * 0.52)
        if abs(dx) > 1e-3 or abs(dy) > 1e-3:
            sx = abs(dx) / hw if hw > 0 else 0.0
            sy = abs(dy) / hh if hh > 0 else 0.0
            scale_t = 1.0 / max(sx, sy, 1.0)
            p_start = (tx_c + dx * min(0.75, scale_t), ty_c + dy * min(0.75, scale_t))
        else:
            p_start = (tx_c, ty_c)

        wps_cl: Optional[List[Tuple[float, float]]] = None
        if abs(gx - p_start[0]) > 1.5 and abs(gy - p_start[1]) > 1.5:
            if abs(gx - p_start[0]) >= abs(gy - p_start[1]):
                wps_cl = [(gx, p_start[1])]
            else:
                wps_cl = [(p_start[0], gy)]
        self.add_free_edge(
            p_start, (gx, gy), waypoints=wps_cl, stroke=stroke, stroke_width=stroke_width,
            dashed=dashed, end_arrow=end_arrow, rounded=bool(wps_cl),
            role="decor", cid=f"{cid}_arr", parent=parent,
        )
        lbl = f"<i>{label}</i>" if (italic and "<i" not in label.lower()) else label
        return self.add_text(
            tx_c - text_w / 2.0, ty_c - text_h / 2.0, text_w, text_h, lbl,
            cid=cid, parent=parent, font_color=font_color, font_size=font_size,
            align="center", valign="middle", role="decor",
        )

    def add_bridge_banner(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.25,
        arc_size: int = 4,
        font_size: float = 9.8,
        font_color: str = PALETTE["ink"],
        bold: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v10 Straddling Mediator Banner (Fig. 4 `Adaptive Query Execution` style):
        Renders cleanly on top of container/subzone borders (`overlay=1;semanticKind=bridge_banner`)
        without triggering sibling `OVERLAP` errors, while still counting as a real actor
        and accepting crisp edge anchors on all four sides.
        """
        cid = cid or self._next_id("bridge")
        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"arcSize={arc_size}",
            "overlay=1",
            "semanticKind=bridge_banner",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 3),
        ]
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_block_arrow(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        direction: str = "right",
        label: str = "",
        double_head: bool = False,
        fill: str = PALETTE["slate_bg"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.25,
        shaft_ratio: float = 0.45,
        head_ratio: float = 0.42,
        font_size: float = 9.2,
        font_color: str = PALETTE["ink"],
        bold: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v10 Bold Stage-Transition Block Arrow (Fig. 4 / ByteDance / Photon / Flink 2.0 style):
        Emits native `shape=mxgraph.arrows2.arrow` (or `twoWayArrow`) with crisp Morandi
        fill/stroke, supporting `right`/`left`/`down`/`up` and optional short centered label.
        """
        cid = cid or self._next_id("barrow")
        drawio_dir = {"right": "east", "left": "west", "down": "south", "up": "north"}.get(direction, "east")
        head_px = (w if direction in ("right", "left") else h) * head_ratio
        dy_val = max(0.15, min(0.80, 1.0 - shaft_ratio))
        st = [
            f"shape=mxgraph.arrows2.{'twoWayArrow' if double_head else 'arrow'}",
            f"dy={dy_val:g}",
            f"dx={round(head_px, 1):g}",
            "notch=0",
            f"direction={drawio_dir}",
            f"arrowDir={direction}",
            f"shaftRatio={shaft_ratio:g}",
            f"headRatio={head_ratio:g}",
            "semanticKind=block_arrow",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 2),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_cloud(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["blue_lt"],
        stroke: str = PALETTE["blue_dk"],
        stroke_width: float = 1.15,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.4,
        bold: bool = False,
        spacing: int = 4,
        role: str = "",
    ) -> str:
        """Native Draw.io cloud shape (`ellipse;shape=cloud`) for cloud/OSS/remote services."""
        cid = cid or self._next_id("cloud")
        st = [
            "ellipse",
            "shape=cloud",
            "semanticKind=cloud",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_multi_doc(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        layers: int = 3,
        offset: float = 4.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["stone_lt"],
        back_fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.15,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """Native Draw.io multi-document stack (`shape=mxgraph.flowchart.multi-document`) for Parquet/SSTable/file sets."""
        cid = cid or self._next_id("mdoc")
        layers = max(2, min(4, int(layers)))
        st = [
            "shape=mxgraph.flowchart.multi-document",
            "semanticKind=multi_doc",
            f"docLayers={layers}",
            f"docOffset={offset:g}",
            f"fillColor={fill}",
            f"backFillColor={back_fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_chevron_flow(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        labels: Sequence[str],
        fills: Optional[Sequence[str]] = None,
        strokes: Optional[Sequence[str]] = None,
        font_colors: Optional[Sequence[str]] = None,
        tip: float = 10.0,
        gap: float = 3.0,
        stroke_width: float = 1.1,
        font_size: float = 9.4,
        bold: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v10 Interlocking Native Chevron Stage Strip (`shape=step` children inside `cid`):
        Compact multi-stage pipeline strip returning anchor `cid` (individual steps addressable
        as `{cid}_0`, `{cid}_1`, ...).
        """
        cid = cid or self._next_id("chev")
        n = max(1, len(labels))
        default_fills = [PALETTE["blue_lt"], PALETTE["teal_lt"], PALETTE["amber_lt"], PALETTE["indigo_lt"], PALETTE["sage_lt"]]
        default_strokes = [PALETTE["blue_dk"], PALETTE["teal_dk"], PALETTE["amber_dk"], PALETTE["indigo_dk"], PALETTE["sage_dk"]]
        # Invisible parent container carrying semanticKind=chevron_flow
        pst = [
            "rounded=0",
            "semanticKind=chevron_flow",
            "fillColor=none",
            "strokeColor=none",
            "shadow=0",
        ]
        if role:
            pst.append(f"role={role}")
        self._emit_vertex(cid, "", pst, x, y, w, h, parent)

        eff_tip = min(tip, max(4.0, h * 0.35), max(4.0, (w / n) * 0.25))
        step_w = (w + (n - 1) * (eff_tip - gap)) / n
        for i, lbl in enumerate(labels):
            sx = i * (step_w - eff_tip + gap)
            fc = fills[i % len(fills)] if fills else default_fills[i % len(default_fills)]
            sc = strokes[i % len(strokes)] if strokes else default_strokes[i % len(default_strokes)]
            tc = font_colors[i % len(font_colors)] if font_colors else sc
            st = [
                "shape=step",
                "perimeter=stepPerimeter",
                "fixedSize=1",
                f"size={eff_tip:g}",
                f"chevronFirst={1 if i == 0 else 0}",
                f"fillColor={fc}",
                f"strokeColor={sc}",
                f"strokeWidth={stroke_width}",
                "role=decor",
                *self._text_style_tokens(tc, font_size, bold, "center", "middle", 2),
            ]
            self._emit_vertex(f"{cid}_{i}", lbl, st, sx, 0.0, step_w, h, cid)
        return cid

    def add_ellipsis(
        self,
        cx: float,
        cy: float,
        orientation: str = "horizontal",
        dot_r: float = 2.0,
        gap: float = 6.0,
        color: str = PALETTE["ink"],
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """Pure-vector 3-dot scale-out ellipsis (`...`, Fig. 4 / Fangorn / vLLM style)."""
        cid = cid or self._next_id("dots")
        span = 2.0 * gap + 2.0 * dot_r + 4.0
        thick = 2.0 * dot_r + 4.0
        if orientation == "vertical":
            w, h = thick, span
            pts = [(w / 2.0, h / 2.0 + k * gap) for k in (-1, 0, 1)]
        else:
            w, h = span, thick
            pts = [(w / 2.0 + k * gap, h / 2.0) for k in (-1, 0, 1)]
        body = "".join(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{dot_r:.1f}" fill="{color}" stroke="none"/>'
            for px, py in pts
        )
        return self.add_icon(
            cx - w / 2.0, cy - h / 2.0, w, h, svg_wrap(w, h, body),
            cid=cid, parent=parent, role="decor",
        )

    # --------------------------------------------------------------------------
    # 1c. v11 Prose-to-Figure Mechanism & Explanatory Archetype Primitives
    #     (Empirically grounded on 30 OSDI/SOSP/NSDI/SIGMOD/VLDB/FAST/ASPLOS papers)
    # --------------------------------------------------------------------------
    def _status_svg(self, kind: str, accent: Optional[str] = None) -> Tuple[str, Dict[str, str]]:
        # v12 2-Hue native defaults: check=blue (primary), cross/halt/prune=red/coral (single warm accent)
        default_acc = {
            "check": "blue",
            "cross": "red",
            "halt": "red",
            "prune": "coral",
            "warn": "coral",
        }.get(kind, "slate")
        th = ACCENT_THEMES.get(accent or default_acc, ACCENT_THEMES[default_acc])
        W = PALETTE["white"]
        bar, dk = th["bar"], th["dk"]
        if kind == "check":
            body = (
                f'<circle cx="10" cy="10" r="8.6" fill="{bar}" stroke="{dk}" stroke-width="1.4"/>'
                f'<path d="M5.6 10.3l2.9 3.0 5.9-6.2" stroke="{W}" stroke-width="2.1"/>'
            )
        elif kind == "cross":
            body = (
                f'<circle cx="10" cy="10" r="8.6" fill="{bar}" stroke="{dk}" stroke-width="1.4"/>'
                f'<path d="M6.4 6.4l7.2 7.2M13.6 6.4l-7.2 7.2" stroke="{W}" stroke-width="2.0"/>'
            )
        elif kind in ("halt", "prune"):
            body = (
                f'<circle cx="10" cy="10" r="8.6" fill="{bar}" stroke="{dk}" stroke-width="1.4"/>'
                f'<circle cx="10" cy="10" r="5.0" fill="none" stroke="{W}" stroke-width="1.65"/>'
                f'<line x1="6.6" y1="13.4" x2="13.4" y2="6.6" stroke="{W}" stroke-width="1.75"/>'
            )
        else:  # "warn"
            body = (
                f'<path d="M10 2.0L18.6 17.4H1.4z" fill="{bar}" stroke="{dk}" stroke-width="1.4" stroke-linejoin="round"/>'
                f'<line x1="10" y1="7.2" x2="10" y2="12.2" stroke="{W}" stroke-width="1.9"/>'
                f'<circle cx="10" cy="14.8" r="1.1" fill="{W}" stroke="none"/>'
            )
        return svg_wrap(20, 20, body), th

    def add_status_badge(
        self,
        cx: float,
        cy: float,
        kind: str = "check",
        r: float = 8.0,
        label: str = "",
        accent: Optional[str] = None,
        align_x: str = "center",
        font_size: float = 8.8,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "badge",
    ) -> str:
        """
        v11 Pure-Vector Morandi Status Badge (`check`/`cross`/`warn`/`halt`/`prune`):
        Renders either a crisp circular micro-badge (`label=""`) or a compact verdict pill
        (`[✓ No Stalls]`, `[✗ Stalled]`, `[! High Latency]`) with zero glyph font drift.
        `align_x`: `"center"` | `"left"` | `"right"` anchors the pill cleanly inside headers.
        """
        cid = cid or self._next_id("sbadge")
        ico_svg, th = self._status_svg(kind, accent=accent)
        if not label:
            return self.add_icon(
                cx - r, cy - r, 2.0 * r, 2.0 * r, ico_svg,
                cid=cid, parent=parent, role=role,
            )
        est_w, _, _, _, _ = estimate_html_text_metrics(label, font_size)
        ph = max(17.5, round(font_size * 1.92, 1))
        ico_d = min(ph - 4.0, max(11.0, 1.65 * r))
        pw = round(ico_d + est_w + 15.0, 1)
        if align_x == "right":
            px = cx - pw
        elif align_x == "left":
            px = cx
        else:
            px = cx - pw / 2.0
        py = cy - ph / 2.0
        lpad = ico_d + 6.0
        st = [
            "rounded=1",
            "arcSize=50",
            "semanticKind=status_badge",
            f"fillColor={th['lt']}",
            f"strokeColor={th['dk']}",
            "strokeWidth=1.05",
            f"textLeftPad={lpad:g}",
            f"spacingLeft={lpad:g}",
            *self._text_style_tokens(th["dk"], font_size, True, "left", "middle", 2),
        ]
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, label, st, px, py, pw, ph, parent)
        self.add_icon(
            3.5, (ph - ico_d) / 2.0, ico_d, ico_d, ico_svg,
            cid=f"{cid}_ico", parent=cid, role=role,
        )
        return cid

    def add_contrast_pair(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        panels: Optional[Sequence[Dict[str, object]]] = None,
        left_title: str = "",
        right_title: str = "",
        orientation: str = "horizontal",
        gap: float = 16.0,
        bridge_label: str = "",
        left_status: Optional[object] = None,
        right_status: Optional[object] = None,
        left_accent: str = "slate",
        right_accent: str = "blue",
        header_h: float = 24.0,
        subcaptions: Optional[Sequence[str]] = None,
        subcaption_h: float = 20.0,
        title_size: float = 10.2,
        subcaption_size: float = 10.0,
        arc_size: int = 6,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> List[Dict[str, object]]:
        """
        v11 Before-vs-After / Baseline-vs-Ours Contrast Wrapper (18/30 systems papers):
        Creates 2 (or N) aligned neutral-vs-focal titled frames with optional header status
        verdict badges (`("cross", "Stalled")` vs `("check", "No Stalls")`), an optional
        connecting transformation block arrow (`bridge_label`), and aligned bottom subcaptions.
        Returns a list of dicts `[{"cid", "x", "y", "w", "h", "outer"}, ...]` with exact
        usable inner rectangles for placing timelines, memory maps, or DAGs inside each panel.
        """
        cid = cid or self._next_id("contrast")
        P = PALETTE
        if panels:
            specs: List[Dict[str, object]] = [dict(p) for p in panels]
        else:
            specs = [
                {
                    "title": left_title,
                    "accent": left_accent,
                    "status": left_status,
                    "subcaption": subcaptions[0] if (subcaptions and len(subcaptions) > 0) else "",
                },
                {
                    "title": right_title,
                    "accent": right_accent,
                    "status": right_status,
                    "subcaption": subcaptions[1] if (subcaptions and len(subcaptions) > 1) else "",
                },
            ]
        n = max(1, len(specs))
        has_sub = any(bool(s.get("subcaption")) for s in specs)
        eff_gap = float(gap)
        if bridge_label and n == 2:
            eff_gap = max(eff_gap, 34.0 if orientation == "horizontal" else 28.0)

        body_total_h = h - (subcaption_h + 4.0 if (has_sub and orientation == "horizontal") else 0.0)
        out: List[Dict[str, object]] = []

        for idx, sp in enumerate(specs):
            acc_name = str(sp.get("accent", "slate"))
            th = ACCENT_THEMES.get(acc_name, ACCENT_THEMES["slate"])
            hfill = P["slate_bg"] if acc_name == "slate" else th["mid"]
            hcol = P["ink"] if acc_name == "slate" else th["dk"]
            bstroke = P["rule_dk"] if acc_name == "slate" else th["ln"]
            ptitle = str(sp.get("title", ""))
            psub = str(sp.get("subcaption", ""))
            pstatus = sp.get("status")
            p_icon = sp.get("icon")

            if orientation == "vertical":
                per_h = (h - eff_gap * (n - 1)) / n
                px = x
                py = y + idx * (per_h + eff_gap)
                pw = w
                ph = per_h - (subcaption_h + 2.0 if psub else 0.0)
            else:
                per_w = (w - eff_gap * (n - 1)) / n
                px = x + idx * (per_w + eff_gap)
                py = y
                pw = per_w
                ph = body_total_h

            pcid = f"{cid}_p{idx}"
            t_align = "left" if (pstatus is not None or p_icon) else "center"
            p_cell_id = self.add_titled_group(
                px, py, pw, ph, ptitle, cid=pcid, parent=parent,
                header_fill=hfill, header_color=hcol, body_fill=P["white"],
                stroke=bstroke, stroke_width=1.15, header_h=header_h,
                arc_size=arc_size, title_size=title_size, title_align=t_align,
                icon=str(p_icon) if p_icon else None, icon_accent=acc_name,
            )
            # Tag titledGroup with semanticKind=contrast_pair for v11 audit recognition
            for el in reversed(self.cells):
                if el.attrib.get("id") == p_cell_id:
                    el.attrib["style"] = el.attrib["style"] + "semanticKind=contrast_pair;"
                    break

            if pstatus is not None:
                if isinstance(pstatus, (tuple, list)):
                    skind = str(pstatus[0])
                    slbl = str(pstatus[1]) if len(pstatus) > 1 else ""
                    sacc = str(pstatus[2]) if len(pstatus) > 2 else None
                else:
                    skind, slbl, sacc = str(pstatus), "", None
                if sacc is None and skind == "check" and acc_name != "slate":
                    sacc = acc_name
                self.add_status_badge(
                    px + pw - 6.0, py + header_h / 2.0, kind=skind, r=7.0,
                    label=slbl, accent=sacc, align_x="right",
                    font_size=max(8.2, title_size - 1.4),
                    cid=f"{pcid}_st", parent=parent, role="badge",
                )

            if psub:
                self.add_subcaption(
                    px, py + ph + 3.0, pw, psub, h=subcaption_h,
                    font_size=subcaption_size, cid=f"{pcid}_sub", parent=parent,
                )

            out.append({
                "cid": p_cell_id,
                "x": round(px + 8.0, 1),
                "y": round(py + header_h + 6.0, 1),
                "w": round(max(10.0, pw - 16.0), 1),
                "h": round(max(10.0, ph - header_h - 12.0), 1),
                "outer": (round(px, 1), round(py, 1), round(pw, 1), round(ph, 1)),
            })

        if bridge_label and n == 2:
            o0 = out[0]["outer"]
            o1 = out[1]["outer"]
            if orientation == "horizontal":
                gx0 = float(o0[0]) + float(o0[2])  # type: ignore[index]
                gx1 = float(o1[0])  # type: ignore[index]
                gcx = (gx0 + gx1) / 2.0
                gcy = y + body_total_h / 2.0
                aw = min(24.0, max(14.0, (gx1 - gx0) - 6.0))
                self.add_block_arrow(
                    gcx - aw / 2.0, gcy - 10.0, aw, 20.0, direction="right",
                    fill=P["slate_dk"], stroke=P["ink"], stroke_width=1.1,
                    cid=f"{cid}_bridge", parent=parent,
                )
                est_w, _, _, _, _ = estimate_html_text_metrics(bridge_label, 8.8)
                lw = max(est_w + 8.0, 32.0)
                self.add_text(
                    gcx - lw / 2.0, gcy - 26.0, lw, 14.0, f"<b>{bridge_label}</b>",
                    font_size=8.8, font_color=P["ink_sub"], cid=f"{cid}_blbl", parent=parent, role="decor",
                )
            else:
                gy0 = float(o0[1]) + float(o0[3])  # type: ignore[index]
                gy1 = float(o1[1])  # type: ignore[index]
                gcx = x + w / 2.0
                gcy = (gy0 + gy1) / 2.0
                ah = min(20.0, max(12.0, (gy1 - gy0) - 6.0))
                self.add_block_arrow(
                    gcx - 12.0, gcy - ah / 2.0, 24.0, ah, direction="down",
                    fill=P["slate_dk"], stroke=P["ink"], stroke_width=1.1,
                    cid=f"{cid}_bridge", parent=parent,
                )
                est_w, _, _, _, _ = estimate_html_text_metrics(bridge_label, 8.8)
                lw = max(est_w + 10.0, 44.0)
                self.add_text(
                    gcx + 16.0, gcy - 7.5, lw, 15.0, f"<b>{bridge_label}</b>",
                    font_size=8.8, font_color=P["ink_sub"], align="left",
                    cid=f"{cid}_blbl", parent=parent, role="decor",
                )

        return out

    def add_span_bracket(
        self,
        p0: Tuple[float, float],
        p1: Tuple[float, float],
        label: str = "",
        stroke: Optional[str] = None,
        stroke_width: float = 1.1,
        dashed: bool = False,
        tick_len: float = 6.0,
        label_side: str = "auto",
        label_offset: float = 0.0,
        font_size: float = 8.8,
        font_color: Optional[str] = None,
        bold: bool = False,
        double_arrow: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Engineering Span / Duration Bracket (`|<-- TTFT -->|`, vertical `Migration time`):
        Draws a horizontal or vertical double-headed measurement span with perpendicular end
        ticks and an automatically positioned crisp label.
        """
        cid = cid or self._next_id("span")
        sc = stroke or PALETTE["stroke"]
        fc = font_color or sc
        x0, y0 = float(p0[0]), float(p0[1])
        x1, y1 = float(p1[0]), float(p1[1])
        is_horiz = abs(x1 - x0) >= abs(y1 - y0)
        ht = tick_len / 2.0

        # Main span wire
        self.add_free_edge(
            (x0, y0), (x1, y1), stroke=sc, stroke_width=stroke_width, dashed=dashed,
            start_arrow="block" if double_arrow else "none", end_arrow="block",
            rounded=False, role="decor", cid=f"{cid}_wire", parent=parent,
        )
        # End ticks
        if tick_len > 0:
            if is_horiz:
                self.add_free_edge((x0, y0 - ht), (x0, y0 + ht), stroke=sc, stroke_width=stroke_width, end_arrow="none", rounded=False, role="decor", cid=f"{cid}_t0", parent=parent)
                self.add_free_edge((x1, y1 - ht), (x1, y1 + ht), stroke=sc, stroke_width=stroke_width, end_arrow="none", rounded=False, role="decor", cid=f"{cid}_t1", parent=parent)
            else:
                self.add_free_edge((x0 - ht, y0), (x0 + ht, y0), stroke=sc, stroke_width=stroke_width, end_arrow="none", rounded=False, role="decor", cid=f"{cid}_t0", parent=parent)
                self.add_free_edge((x1 - ht, y1), (x1 + ht, y1), stroke=sc, stroke_width=stroke_width, end_arrow="none", rounded=False, role="decor", cid=f"{cid}_t1", parent=parent)

        if label:
            probe_lbl = f"<b>{label}</b>" if (bold and "<b" not in label.lower()) else label
            est_w, est_h, _, _, _ = estimate_html_text_metrics(probe_lbl, font_size)
            lw = max(28.0, est_w + 18.0)
            lh = max(14.0, est_h + 4.0)
            mx, my = (x0 + x1) / 2.0, (y0 + y1) / 2.0
            side = label_side
            if side == "auto":
                side = "bottom" if is_horiz else "right"
            if side == "top":
                tx, ty, al = mx - lw / 2.0, min(y0, y1) - lh - 2.0 + label_offset, "center"
            elif side == "bottom":
                tx, ty, al = mx - lw / 2.0, max(y0, y1) + 2.0 + label_offset, "center"
            elif side == "left":
                tx, ty, al = min(x0, x1) - lw - 4.0 + label_offset, my - lh / 2.0, "right"
            elif side == "right":
                tx, ty, al = max(x0, x1) + 4.0 + label_offset, my - lh / 2.0, "left"
            else:  # "center"
                tx, ty, al = mx - lw / 2.0, my - lh / 2.0 + label_offset, "center"
            self.add_text(
                tx, ty, lw, lh, label, cid=cid, parent=parent,
                font_color=fc, font_size=font_size, bold=bold, align=al, valign="middle",
                fill=PALETTE["white"] if side == "center" else "none", role="decor",
            )
            return cid
        return f"{cid}_wire"

    def add_dimension_bar(
        self,
        x: float,
        y: float,
        segments: Sequence[Tuple],
        tick_h: float = 7.0,
        label_pos: str = "bottom",
        total_label: str = "",
        font_size: float = 8.6,
        stroke: Optional[str] = None,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Per-Hop Hardware Latency / Byte Dimension Bar (`|<- 4ns ->|<- 2ns ->|<- 19ns ->|`):
        Modeled on Pond Figs. 1 & 7. `segments`: list of `(width_px, label)` or
        `(width_px, label, color_hex)`. Renders as a razor-crisp pure-vector SVG miniature.
        """
        cid = cid or self._next_id("dimbar")
        P = PALETTE
        base_sc = stroke or P["stroke"]
        seg_list: List[Tuple[float, str, str]] = []
        for s in segments:
            sw_i = float(s[0])
            slbl = str(s[1]) if len(s) > 1 else ""
            scol = str(s[2]) if (len(s) > 2 and s[2]) else base_sc
            seg_list.append((sw_i, slbl, scol))
        tot_w = sum(s[0] for s in seg_list)
        extra_r = 0.0
        if total_label:
            ew, _, _, _, _ = estimate_html_text_metrics(total_label, font_size)
            extra_r = ew + 14.0
        svg_w = max(20.0, tot_w + extra_r + 2.0)
        lbl_h = font_size + 5.0
        svg_h = tick_h + lbl_h + 4.0
        line_y = (lbl_h + tick_h / 2.0 + 1.0) if label_pos == "top" else (tick_h / 2.0 + 2.0)
        text_y = (lbl_h - 1.5) if label_pos == "top" else (line_y + tick_h / 2.0 + font_size + 1.0)

        body: List[str] = []
        cx = 1.0
        for sw_i, slbl, scol in seg_list:
            x0, x1 = cx, cx + sw_i
            # Left end tick
            body.append(f'<line x1="{x0:.1f}" y1="{line_y - tick_h/2:.1f}" x2="{x0:.1f}" y2="{line_y + tick_h/2:.1f}" stroke="{scol}" stroke-width="1.15"/>')
            # Double-headed horizontal line
            if sw_i >= 14.0:
                body.append(f'<line x1="{x0 + 3.8:.1f}" y1="{line_y:.1f}" x2="{x1 - 3.8:.1f}" y2="{line_y:.1f}" stroke="{scol}" stroke-width="1.15"/>')
                body.append(f'<polygon points="{x0 + 0.6:.1f},{line_y:.1f} {x0 + 4.8:.1f},{line_y - 2.3:.1f} {x0 + 4.8:.1f},{line_y + 2.3:.1f}" fill="{scol}"/>')
                body.append(f'<polygon points="{x1 - 0.6:.1f},{line_y:.1f} {x1 - 4.8:.1f},{line_y - 2.3:.1f} {x1 - 4.8:.1f},{line_y + 2.3:.1f}" fill="{scol}"/>')
            else:
                body.append(f'<line x1="{x0:.1f}" y1="{line_y:.1f}" x2="{x1:.1f}" y2="{line_y:.1f}" stroke="{scol}" stroke-width="1.15"/>')
            if slbl:
                body.append(
                    f'<text x="{(x0 + x1)/2:.1f}" y="{text_y:.1f}" text-anchor="middle" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="600" fill="{scol}">{slbl}</text>'
                )
            cx = x1
        # Final right end tick
        last_col = seg_list[-1][2] if seg_list else base_sc
        body.append(f'<line x1="{cx:.1f}" y1="{line_y - tick_h/2:.1f}" x2="{cx:.1f}" y2="{line_y + tick_h/2:.1f}" stroke="{last_col}" stroke-width="1.15"/>')
        if total_label:
            body.append(
                f'<text x="{cx + 7.0:.1f}" y="{line_y + font_size * 0.36:.1f}" text-anchor="start" '
                f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="700" fill="{P["ink"]}">{total_label}</text>'
            )
        return self.add_icon(x, y, svg_w, svg_h, svg_wrap(svg_w, svg_h, "".join(body)), cid=cid, parent=parent, role="miniature")

    def add_sequence_diagram(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        actors: Sequence[object],
        messages: Sequence[Dict[str, object]],
        activations: Optional[Sequence[Tuple]] = None,
        spans: Optional[Sequence[Dict[str, object]]] = None,
        time_axis: bool = False,
        actor_h: float = 28.0,
        actor_w: Optional[float] = None,
        span_right_w: float = 0.0,
        font_size: float = 9.4,
        msg_font_size: float = 8.8,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, object]:
        """
        v11 Multi-Party Protocol / RPC / Live-Migration Sequence Lifeline Builder:
        Modeled on TiDB Fig. 5, ServerlessLLM Fig. 4 & ClickHouse Fig. 6.
        - `actors`: list of `"Name"` or `("Name", accent)` or `("Name", accent, icon_name)`
        - `messages`: list of dicts `{"src", "dst", "y" (0..1), "y_end" (opt slanted),
          "label", "step" (opt circled badge), "dashed", "stroke", "stroke_width",
          "self_loop", "label_offset", "badge_fill"}`
        - `activations`: optional `[(actor_idx, y0_frac, y1_frac, fill_or_None), ...]`
        - `spans`: optional vertical phase brackets `[{"y0", "y1", "label", "side"|"x_frac", "stroke", "dashed"}]`
        """
        cid = cid or self._next_id("seq")
        P = PALETTE
        n = max(1, len(actors))

        # Outer zone marker for v11 audit recognition
        zst = [
            "rounded=0",
            "fillColor=none",
            "strokeColor=none",
            "role=zone",
            "semanticKind=sequence_diagram",
            f"fontSize={msg_font_size:g}",
        ]
        self._emit_vertex(cid, "", zst, x, y, w, h, parent)

        left_pad = 24.0 if time_axis else 0.0
        has_right_span = any(sp.get("side", "right") == "right" and "x_frac" not in sp for sp in (spans or []))
        right_pad = span_right_w if span_right_w > 0 else (58.0 if has_right_span else 0.0)
        usable_w = max(40.0, w - left_pad - right_pad)
        eff_aw = float(actor_w) if actor_w else min(90.0, max(46.0, (usable_w - (n - 1) * 8.0) / n))
        if n == 1:
            lifeline_xs = [x + left_pad + usable_w / 2.0]
        else:
            x_first = x + left_pad + eff_aw / 2.0
            x_last = x + left_pad + usable_w - eff_aw / 2.0
            step_x = (x_last - x_first) / (n - 1)
            lifeline_xs = [x_first + i * step_x for i in range(n)]

        y_life_top = y + actor_h
        y_life_bot = y + h
        y_msg_top = y_life_top + 14.0
        y_msg_bot = max(y_msg_top + 20.0, y_life_bot - 10.0)

        if time_axis:
            tx = x + 9.0
            self.add_free_edge(
                (tx, y_life_top + 5.0), (tx, y_life_bot - 4.0),
                stroke=P["ink_mut"], stroke_width=1.15, end_arrow="block",
                rounded=False, role="decor", cid=f"{cid}_taxis", parent=parent,
            )
            self.add_text(
                x - 2.0, y_life_top - 14.0, 24.0, 14.0, "<i>Time</i>",
                font_size=8.2, font_color=P["ink_mut"], align="center",
                cid=f"{cid}_tlbl", parent=parent, role="decor",
            )

        actor_cids: List[str] = []
        for idx, act in enumerate(actors):
            if isinstance(act, (tuple, list)):
                aname = str(act[0])
                aacc = str(act[1]) if (len(act) > 1 and act[1]) else "slate"
                aico = str(act[2]) if (len(act) > 2 and act[2]) else None
            else:
                aname, aacc, aico = str(act), "slate", None
            th = ACCENT_THEMES.get(aacc, ACCENT_THEMES["slate"])
            afill = P["stone_lt"] if aacc == "slate" else th["lt"]
            astroke = P["stroke"] if aacc == "slate" else th["dk"]
            afcol = P["ink"] if aacc == "slate" else th["dk"]
            ax = lifeline_xs[idx] - eff_aw / 2.0
            acid = f"{cid}_a{idx}"
            if aico:
                ico_sz = min(15.0, actor_h - 8.0)
                lpad = ico_sz + 8.0
                ast = [
                    "rounded=1", "arcSize=3", "semanticKind=seq_actor",
                    f"fillColor={afill}", f"strokeColor={astroke}", "strokeWidth=0.9",
                    f"textLeftPad={lpad:g}", f"spacingLeft={lpad:g}",
                    *self._text_style_tokens(afcol, font_size, True, "left", "middle", 2),
                ]
                self._emit_vertex(acid, aname, ast, ax, y, eff_aw, actor_h, parent)
                self.add_icon(
                    4.5, (actor_h - ico_sz) / 2.0, ico_sz, ico_sz, aico,
                    accent=aacc, cid=f"{acid}_ico", parent=acid, role="decor",
                )
            else:
                ast = [
                    "rounded=1", "arcSize=3", "semanticKind=seq_actor",
                    f"fillColor={afill}", f"strokeColor={astroke}", "strokeWidth=0.9",
                    *self._text_style_tokens(afcol, font_size, True, "center", "middle", 2),
                ]
                self._emit_vertex(acid, aname, ast, ax, y, eff_aw, actor_h, parent)
            actor_cids.append(acid)
            # Vertical dashed lifeline (Layer 0 divider)
            self.add_free_edge(
                (lifeline_xs[idx], y_life_top), (lifeline_xs[idx], y_life_bot),
                stroke=P["rule_dk"], stroke_width=1.1, dashed=True,
                end_arrow="none", rounded=False, role="divider",
                cid=f"{cid}_ll{idx}", parent=parent,
            )

        # Optional activation bars centered on lifelines
        act_intervals: Dict[int, List[Tuple[float, float]]] = {}
        for ai, act_spec in enumerate(activations or []):
            aidx = int(act_spec[0])
            ay0 = y_msg_top + float(act_spec[1]) * (y_msg_bot - y_msg_top)
            ay1 = y_msg_top + float(act_spec[2]) * (y_msg_bot - y_msg_top)
            afill = str(act_spec[3]) if (len(act_spec) > 3 and act_spec[3]) else P["slate_bg"]
            astroke = str(act_spec[4]) if (len(act_spec) > 4 and act_spec[4]) else P["stroke"]
            act_intervals.setdefault(aidx, []).append((ay0, ay1))
            self.add_rect(
                lifeline_xs[aidx] - 4.0, ay0, 8.0, max(8.0, ay1 - ay0), label="",
                fill=afill, stroke=astroke, stroke_width=0.95, arc_size=12,
                cid=f"{cid}_act{ai}", parent=parent, role="decor",
            )

        def _has_act(aidx: int, yy: float) -> bool:
            return any(y0 - 2.0 <= yy <= y1 + 2.0 for y0, y1 in act_intervals.get(aidx, []))

        # Protocol / RPC messages
        for mi, m in enumerate(messages):
            s_i = int(m["src"])
            d_i = int(m["dst"])
            fy0 = float(m["y"])
            fy1 = float(m.get("y_end", fy0))
            my0 = y_msg_top + fy0 * (y_msg_bot - y_msg_top)
            my1 = y_msg_top + fy1 * (y_msg_bot - y_msg_top)
            mlbl = str(m.get("label", ""))
            mstep = str(m.get("step", "")) if m.get("step") is not None else ""
            mdashed = bool(m.get("dashed", False))
            mstroke = str(m.get("stroke", P["stroke"]))
            msw = float(m.get("stroke_width", 1.35))
            mbg = m.get("label_bg", P["white"])
            moff = m.get("label_offset")

            if s_i == d_i or bool(m.get("self_loop", False)):
                lx = lifeline_xs[s_i] + (4.0 if _has_act(s_i, my0) else 0.0)
                lh = max(14.0, abs(my1 - my0) if abs(my1 - my0) > 6.0 else 16.0)
                lw = float(m.get("loop_w", 22.0))
                self.add_free_edge(
                    (lx, my0), (lx, my0 + lh),
                    waypoints=[(lx + lw, my0), (lx + lw, my0 + lh)],
                    stroke=mstroke, stroke_width=msw, dashed=mdashed,
                    end_arrow="block", rounded=True,
                    role="decor", cid=f"{cid}_m{mi}", parent=parent,
                )
                if mlbl:
                    ew, eh, _, _, _ = estimate_html_text_metrics(mlbl, msg_font_size)
                    tx_w = max(36.0, ew + 10.0)
                    tx_h = max(15.0, eh + 6.0)
                    ox, oy = (float(moff[0]), float(moff[1])) if moff else (4.0, 0.0)
                    if mbg and str(mbg).lower() != "none":
                        self.add_rect(
                            lx + lw + ox, my0 + lh / 2.0 - tx_h / 2.0 + oy, tx_w, tx_h, mlbl,
                            fill=str(mbg), stroke="none", stroke_width=0.0, arc_size=0,
                            font_size=msg_font_size, font_color=mstroke, align="left",
                            cid=f"{cid}_ml{mi}", parent=parent, role="decor",
                        )
                    else:
                        self.add_text(
                            lx + lw + ox, my0 + lh / 2.0 - tx_h / 2.0 + oy, tx_w, tx_h, mlbl,
                            font_size=msg_font_size, font_color=mstroke, align="left",
                            cid=f"{cid}_ml{mi}", parent=parent, role="decor",
                        )
                if mstep:
                    bfill = str(m.get("badge_fill", mstroke))
                    self.add_step_badge(
                        lx + lw, my0, mstep, r=7.0, fill=bfill,
                        cid=f"{cid}_mb{mi}", parent=parent,
                    )
            else:
                going_r = lifeline_xs[d_i] > lifeline_xs[s_i]
                sgn = 1.0 if going_r else -1.0
                sx = lifeline_xs[s_i] + sgn * (4.0 if _has_act(s_i, my0) else 0.0)
                dx = lifeline_xs[d_i] - sgn * (4.0 if _has_act(d_i, my1) else 0.0)
                lpos = float(m.get("label_pos", 0.56 if mstep else 0.50))
                lo = (float(moff[0]), float(moff[1])) if moff else (0.0, -9.5)
                seq_wps: Optional[List[Tuple[float, float]]] = None
                if abs(my1 - my0) <= 2.0:
                    my1 = my0
                else:
                    mx_seq = 0.5 * (sx + dx)
                    seq_wps = [(mx_seq, my0), (mx_seq, my1)]
                self.add_free_edge(
                    (sx, my0), (dx, my1), waypoints=seq_wps,
                    stroke=mstroke, stroke_width=msw, dashed=mdashed,
                    end_arrow=str(m.get("end_arrow", "block")),
                    start_arrow=str(m.get("start_arrow", "none")),
                    rounded=bool(seq_wps), edge_label=mlbl, label_pos=lpos,
                    label_offset=lo, label_bg=str(mbg) if mbg else None,
                    label_font_size=msg_font_size, label_color=mstroke,
                    role="decor", cid=f"{cid}_m{mi}", parent=parent,
                )
                if mstep:
                    bfill = str(m.get("badge_fill", mstroke))
                    bt = float(m.get("badge_pos", 0.14))
                    bx = sx + (dx - sx) * bt
                    by = my0 if not seq_wps else (my0 if bt < 0.5 else my1)
                    self.add_step_badge(
                        bx, by, mstep, r=7.0, fill=bfill,
                        cid=f"{cid}_mb{mi}", parent=parent,
                    )

        # Vertical duration / phase brackets (e.g., 2PC, Migration time)
        for si, sp in enumerate(spans or []):
            sy0 = y_msg_top + float(sp["y0"]) * (y_msg_bot - y_msg_top)
            sy1 = y_msg_top + float(sp["y1"]) * (y_msg_bot - y_msg_top)
            if "x_frac" in sp:
                spx = x + left_pad + float(sp["x_frac"]) * usable_w
                lside = str(sp.get("label_side", "right"))
            elif sp.get("side") == "left":
                spx = x + 6.0
                lside = str(sp.get("label_side", "right"))
            else:
                spx = x + left_pad + usable_w + 8.0
                lside = str(sp.get("label_side", "right"))
            self.add_span_bracket(
                (spx, sy0), (spx, sy1), label=str(sp.get("label", "")),
                stroke=str(sp.get("stroke", P["amber_dk"])),
                dashed=bool(sp.get("dashed", True)),
                label_side=lside, font_size=max(8.2, msg_font_size - 0.3),
                bold=True, cid=f"{cid}_sp{si}", parent=parent,
            )

        return {
            "cid": cid,
            "actor_cids": actor_cids,
            "lifeline_xs": lifeline_xs,
            "y_top": y_msg_top,
            "y_bot": y_msg_bot,
        }

    def add_timeline_lanes(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        lanes: Sequence[Dict[str, object]],
        t_max: float = 10.0,
        time_ticks: Optional[Sequence[Tuple[float, str]]] = None,
        events: Optional[Sequence[Dict[str, object]]] = None,
        arrows: Optional[Sequence[Dict[str, object]]] = None,
        spans: Optional[Sequence[Dict[str, object]]] = None,
        label_w: float = 72.0,
        verdict_w: float = 0.0,
        lane_gap: float = 8.0,
        show_axis: bool = True,
        axis_label: str = "Time",
        discrete_grid: bool = False,
        font_size: float = 9.0,
        block_font_size: float = 8.6,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, object]:
        """
        v11 Multi-Lane Gantt & Discrete-Time Swimlane Grid (14/30 systems papers):
        Modeled on Sarathi-Serve Figs. 7–8, Splitwise Fig. 11, SpotServe Fig. 1b & Pond Fig. 9.
        - `lanes`: list of `{"label": str, "blocks": [...], "verdict": opt ("check"|"cross", text)}`
          where each block is `(t0, t1, text, fill, stroke)` or dict
          `{"t0", "t1", "text", "fill", "stroke", "kind": "bar"|"bubble"|"chevron"|"idle", "hatch", "font_color"}`
        - `events`: vertical arrival/exit ticks `[{"t", "label", "pos": "top"|"bottom", "color", "dashed_guide"}]`
        - `arrows`: cross-lane handoff arrows `[{"src_lane", "src_t", "dst_lane", "dst_t", "stroke", "dashed", "label"}]`
        - `spans`: horizontal measurement brackets `[{"t0", "t1", "pos": "bottom"|"top", "label", "stroke", "lane"}]`
        """
        cid = cid or self._next_id("tlanes")
        P = PALETTE
        n_lanes = max(1, len(lanes))
        t_max = max(1e-3, float(t_max))

        # Outer zone marker carrying font size for v11 audit
        zst = [
            "rounded=0", "fillColor=none", "strokeColor=none",
            "role=zone", "semanticKind=timeline_lanes",
            f"fontSize={block_font_size:g}",
        ]
        self._emit_vertex(cid, "", zst, x, y, w, h, parent)

        has_top_ev = any(ev.get("pos", "top") == "top" for ev in (events or []))
        has_top_sp = any(sp.get("pos", "bottom") == "top" for sp in (spans or []))
        has_bot_ev = any(ev.get("pos", "top") == "bottom" for ev in (events or []))
        has_bot_sp = any(sp.get("pos", "bottom") == "bottom" for sp in (spans or []))
        has_verdict = any(ln.get("verdict") is not None for ln in lanes)
        eff_vw = verdict_w if verdict_w > 0 else (76.0 if has_verdict else 0.0)

        top_pad = (17.0 if has_top_ev else 0.0) + (20.0 if has_top_sp else 0.0) + (14.0 if (discrete_grid and time_ticks) else 0.0)
        bot_pad = (18.0 if show_axis else 0.0) + (22.0 if has_bot_sp else 0.0) + (15.0 if has_bot_ev else 0.0)
        track_x = x + label_w + 4.0
        track_w = max(30.0, w - label_w - eff_vw - (10.0 if eff_vw > 0 else 4.0))
        lanes_y0 = y + top_pad + 2.0
        lanes_h = max(20.0, h - top_pad - bot_pad - 4.0)
        lane_h = max(16.0, (lanes_h - (n_lanes - 1) * lane_gap) / n_lanes)

        def x_of_t(t_val: float) -> float:
            return track_x + max(0.0, min(1.0, float(t_val) / t_max)) * track_w

        lane_ys: List[Tuple[float, float]] = []
        for li, ln in enumerate(lanes):
            ly = lanes_y0 + li * (lane_h + lane_gap)
            lane_ys.append((ly, lane_h))
            # Subtle lane track rail
            self.add_rect(
                track_x, ly, track_w, lane_h, label="",
                fill=P["stone_lt"], stroke=P["rule"], stroke_width=0.75,
                arc_size=4, cid=f"{cid}_rail{li}", parent=parent, role="zone",
            )
            # Lane label on left
            lbl = str(ln.get("label", ""))
            if lbl and label_w > 0:
                self.add_text(
                    x, ly, label_w, lane_h, lbl,
                    font_size=font_size, font_color=P["ink"], bold=True,
                    align="right", valign="middle", cid=f"{cid}_ll{li}", parent=parent, role="decor",
                )
            # Lane blocks
            for bi, blk in enumerate(ln.get("blocks", [])):  # type: ignore[arg-type]
                if isinstance(blk, dict):
                    t0, t1 = float(blk["t0"]), float(blk["t1"])
                    btxt = str(blk.get("text", ""))
                    bfill = str(blk.get("fill", P["blue_mid"]))
                    bstr = str(blk.get("stroke", P["blue_dk"]))
                    bkind = str(blk.get("kind", "bar"))
                    bhatch = str(blk.get("hatch", ""))
                    bfcol = str(blk.get("font_color", P["ink"]))
                else:
                    t0, t1 = float(blk[0]), float(blk[1])
                    btxt = str(blk[2]) if len(blk) > 2 else ""
                    bfill = str(blk[3]) if len(blk) > 3 else P["blue_mid"]
                    bstr = str(blk[4]) if len(blk) > 4 else P["blue_dk"]
                    bkind = str(blk[5]) if len(blk) > 5 else "bar"
                    bhatch = "red" if bkind == "bubble" else ""
                    bfcol = P["ink"]
                bx0, bx1 = x_of_t(t0), x_of_t(t1)
                bw = max(4.0, bx1 - bx0)
                by = ly + 1.5
                bh = max(10.0, lane_h - 3.0)
                if bkind == "chevron":
                    tip = min(7.0, bw * 0.32, bh * 0.45)
                    cst = [
                        "shape=step", "perimeter=stepPerimeter", "fixedSize=1",
                        f"size={tip:g}", "chevronFirst=0",
                        f"fillColor={bfill}", f"strokeColor={bstr}", "strokeWidth=1.0",
                        "role=decor",
                        *self._text_style_tokens(bfcol, block_font_size, True, "center", "middle", 1),
                    ]
                    self._emit_vertex(f"{cid}_b{li}_{bi}", btxt, cst, bx0, by, bw, bh, parent)
                elif bkind == "bubble":
                    self.add_rect(
                        bx0, by, bw, bh, label=btxt,
                        fill=bfill, stroke=bstr, stroke_width=1.0, dashed=True,
                        hatch=bhatch or "slate", arc_size=4,
                        font_size=block_font_size, font_color=bfcol, bold=False,
                        cid=f"{cid}_b{li}_{bi}", parent=parent, role="decor",
                    )
                elif bkind == "idle":
                    self.add_rect(
                        bx0, by, bw, bh, label=btxt,
                        fill=P["white"], stroke=P["rule_dk"], stroke_width=0.95, dashed=True,
                        arc_size=4, font_size=block_font_size, font_color=P["ink_mut"],
                        cid=f"{cid}_b{li}_{bi}", parent=parent, role="decor",
                    )
                else:
                    self.add_rect(
                        bx0, by, bw, bh, label=btxt,
                        fill=bfill, stroke=bstr, stroke_width=1.05,
                        hatch=bhatch, arc_size=4,
                        font_size=block_font_size, font_color=bfcol, bold=True,
                        cid=f"{cid}_b{li}_{bi}", parent=parent, role="decor",
                    )
            # Optional right-side verdict badge
            verd = ln.get("verdict")
            if verd is not None:
                if isinstance(verd, (tuple, list)):
                    vk = str(verd[0])
                    vt = str(verd[1]) if len(verd) > 1 else ""
                    vacc = str(verd[2]) if len(verd) > 2 else None
                else:
                    vk, vt, vacc = str(verd), "", None
                self.add_status_badge(
                    track_x + track_w + 6.0, ly + lane_h / 2.0,
                    kind=vk, r=6.8, label=vt, accent=vacc, align_x="left",
                    font_size=max(8.0, block_font_size - 0.2),
                    cid=f"{cid}_v{li}", parent=parent, role="badge",
                )

        lanes_bot = lane_ys[-1][0] + lane_ys[-1][1]

        # Discrete timestep grid lines & top tick labels (Pond Fig. 9 style)
        if discrete_grid and time_ticks:
            for ti, (tv, tlbl) in enumerate(time_ticks):
                tx = x_of_t(tv)
                self.add_free_edge(
                    (tx, lanes_y0 - 2.0), (tx, lanes_bot + 2.0),
                    stroke=P["rule_dk"], stroke_width=0.85, dashed=True,
                    end_arrow="none", rounded=False, role="divider",
                    cid=f"{cid}_dg{ti}", parent=parent,
                )
                self.add_text(
                    tx - 16.0, y + 1.0, 32.0, 13.0, tlbl,
                    font_size=max(8.0, block_font_size - 0.3), font_color=P["ink_sub"],
                    bold=True, cid=f"{cid}_dgl{ti}", parent=parent, role="decor",
                )

        # Vertical arrival / exit events
        for ei, ev in enumerate(events or []):
            ex = x_of_t(float(ev["t"]))
            epos = str(ev.get("pos", "top"))
            ecol = str(ev.get("color", P["coral_dk"]))
            elbl = str(ev.get("label", ""))
            lr = ev.get("lane_range")
            gy0 = lane_ys[int(lr[0])][0] if lr else lanes_y0
            gy1 = (lane_ys[int(lr[1])][0] + lane_ys[int(lr[1])][1]) if lr else lanes_bot
            if bool(ev.get("dashed_guide", True)):
                self.add_free_edge(
                    (ex, gy0 - 3.0), (ex, gy1 + 3.0),
                    stroke=ecol, stroke_width=1.05, dashed=True,
                    end_arrow="none", rounded=False, role="divider",
                    cid=f"{cid}_eg{ei}", parent=parent,
                )
            if elbl:
                ew, _, _, _, _ = estimate_html_text_metrics(elbl, max(8.0, block_font_size - 0.3))
                lw = max(28.0, ew + 8.0)
                lx = max(x, min(x + w - lw, ex - lw / 2.0))
                if epos == "top":
                    ty = max(y, lanes_y0 - 16.0)
                    self.add_text(
                        lx, ty, lw, 13.0, elbl, font_size=max(8.0, block_font_size - 0.3),
                        font_color=ecol, bold=True, cid=f"{cid}_el{ei}", parent=parent, role="decor",
                    )
                else:
                    ty = lanes_bot + 3.0
                    self.add_text(
                        lx, ty, lw, 13.0, elbl, font_size=max(8.0, block_font_size - 0.3),
                        font_color=ecol, bold=True, cid=f"{cid}_el{ei}", parent=parent, role="decor",
                    )

        # Cross-lane dependency / handoff arrows
        for ai, ar in enumerate(arrows or []):
            sl, dl = int(ar["src_lane"]), int(ar["dst_lane"])
            sx, dx = x_of_t(float(ar["src_t"])), x_of_t(float(ar["dst_t"]))
            s_top, s_h = lane_ys[sl]
            d_top, d_h = lane_ys[dl]
            sy = (s_top + s_h) if dl > sl else s_top
            dy = d_top if dl > sl else (d_top + d_h)
            self.add_free_edge(
                (sx, sy), (dx, dy),
                stroke=str(ar.get("stroke", P["stroke"])),
                stroke_width=float(ar.get("stroke_width", 1.2)),
                dashed=bool(ar.get("dashed", False)),
                end_arrow="block", rounded=False,
                edge_label=str(ar.get("label", "")),
                label_font_size=max(7.8, block_font_size - 0.4),
                role="decor", cid=f"{cid}_ar{ai}", parent=parent,
            )

        # Horizontal measurement spans (TTFT / TBT / l_req)
        bot_cursor = lanes_bot + (17.0 if has_bot_ev else 6.0)
        for si, sp in enumerate(spans or []):
            sx0, sx1 = x_of_t(float(sp["t0"])), x_of_t(float(sp["t1"]))
            spos = str(sp.get("pos", "bottom"))
            if "lane" in sp and sp["lane"] is not None:
                ly_i, lh_i = lane_ys[int(sp["lane"])]
                sy = (ly_i - 5.0) if spos == "top" else (ly_i + lh_i + 5.0)
            else:
                sy = (lanes_y0 - 10.0) if spos == "top" else bot_cursor
            self.add_span_bracket(
                (sx0, sy), (sx1, sy), label=str(sp.get("label", "")),
                stroke=str(sp.get("stroke", P["stroke"])),
                dashed=bool(sp.get("dashed", False)),
                label_side="top" if spos == "top" else "bottom",
                font_size=max(8.0, block_font_size - 0.2), bold=True,
                cid=f"{cid}_sp{si}", parent=parent,
            )

        # Bottom horizontal time axis
        if show_axis:
            ay = y + h - 12.0
            self.add_free_edge(
                (track_x, ay), (track_x + track_w, ay),
                stroke=P["ink_sub"], stroke_width=1.1, end_arrow="block",
                rounded=False, role="decor", cid=f"{cid}_axis", parent=parent,
            )
            if time_ticks and not discrete_grid:
                for ti, (tv, tlbl) in enumerate(time_ticks):
                    tx = x_of_t(tv)
                    self.add_free_edge(
                        (tx, ay - 2.5), (tx, ay + 2.5), stroke=P["ink_sub"], stroke_width=1.0,
                        end_arrow="none", rounded=False, role="decor", cid=f"{cid}_tk{ti}", parent=parent,
                    )
                    self.add_text(
                        tx - 14.0, ay + 1.5, 28.0, 11.0, tlbl,
                        font_size=max(7.6, block_font_size - 0.6), font_color=P["ink_sub"],
                        cid=f"{cid}_tkl{ti}", parent=parent, role="decor",
                    )
            if axis_label:
                self.add_text(
                    track_x + track_w - 34.0, ay + 1.5, 36.0, 11.0, f"<i>{axis_label}</i>",
                    font_size=max(7.8, block_font_size - 0.4), font_color=P["ink_sub"],
                    align="right", cid=f"{cid}_axl", parent=parent, role="decor",
                )

        return {
            "cid": cid,
            "lane_ys": lane_ys,
            "track_x": track_x,
            "track_w": track_w,
            "x_of_t": x_of_t,
        }

    def add_slot_rail(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        slots: Sequence[str],
        orientation: str = "horizontal",
        title: str = "",
        title_pos: str = "top",
        fills: Optional[Sequence[str]] = None,
        strokes: Optional[Sequence[str]] = None,
        font_colors: Optional[Sequence[str]] = None,
        hatched_indices: Sequence[int] = (),
        dimmed_indices: Sequence[int] = (),
        stroke: Optional[str] = None,
        stroke_width: float = 1.05,
        font_size: float = 8.8,
        title_size: float = 9.4,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Tuple[str, List[str]]:
        """
        v11 Addressable Native Slot Rail (Virtual/Physical Page Tables, Hash Buckets, Mesh Tiles):
        Modeled on vAttention Figs. 1 & 5, Mooncake Fig. 3, Alpa Fig. 6 & CacheLib Figs. 10–11.
        Unlike static inline SVGs, EVERY slot is a real native `mxCell` vertex returned in
        `(rail_cid, slot_cids)` so `add_mapping_links` or `add_edge` can point directly to
        individual slots while counting as ONE logical `slot_rail` actor!
        """
        cid = cid or self._next_id("srail")
        P = PALETTE
        base_stroke = stroke or P["stroke"]
        n = max(1, len(slots))
        hatched_set = set(hatched_indices)
        dimmed_set = set(dimmed_indices)

        # Reserve title strip inside (x, y, w, h)
        rx, ry, rw, rh = x, y, w, h
        if title:
            if title_pos == "left":
                tw_t = min(w * 0.36, max(44.0, estimate_html_text_metrics(title, title_size)[0] + 10.0))
                self.add_text(
                    x, y, tw_t - 4.0, h, f"<b>{title}</b>", font_size=title_size,
                    font_color=P["ink"], align="right", valign="middle",
                    cid=f"{cid}_title", parent=parent, role="decor",
                )
                rx, rw = x + tw_t, max(16.0, w - tw_t)
            elif title_pos == "bottom":
                th_t = title_size + 5.0
                self.add_text(
                    x, y + h - th_t, w, th_t, f"<b>{title}</b>", font_size=title_size,
                    font_color=P["ink"], align="center", valign="bottom",
                    cid=f"{cid}_title", parent=parent, role="decor",
                )
                rh = max(14.0, h - th_t - 2.0)
            else:  # "top"
                th_t = title_size + 5.0
                self.add_text(
                    x, y, w, th_t, f"<b>{title}</b>", font_size=title_size,
                    font_color=P["ink"], align="center", valign="top",
                    cid=f"{cid}_title", parent=parent, role="decor",
                )
                ry, rh = y + th_t + 2.0, max(14.0, h - th_t - 2.0)

        pst = [
            "rounded=1", "arcSize=6", "semanticKind=slot_rail",
            "fillColor=none", "strokeColor=none", f"fontSize={font_size:g}", "shadow=0",
        ]
        self._emit_vertex(cid, "", pst, rx, ry, rw, rh, parent)

        slot_cids: List[str] = []
        for i, slbl in enumerate(slots):
            is_dim = i in dimmed_set
            is_hat = i in hatched_set
            fc = (
                P["stone_lt"] if is_dim
                else (fills[i % len(fills)] if fills else P["white"])
            )
            sc = (
                P["rule_dk"] if is_dim
                else (strokes[i % len(strokes)] if strokes else base_stroke)
            )
            tc = (
                P["ink_mut"] if is_dim
                else (font_colors[i % len(font_colors)] if font_colors else P["ink"])
            )
            if orientation == "vertical":
                sh_i = rh / n
                sx, sy, sw_i = 0.0, i * sh_i, rw
            else:
                sw_i = rw / n
                sx, sy, sh_i = i * sw_i, 0.0, rh
            scid = self.add_rect(
                sx, sy, sw_i, sh_i, label=slbl, cid=f"{cid}_s{i}", parent=cid,
                fill=fc, stroke=sc, stroke_width=stroke_width, dashed=is_dim,
                hatch="slate" if is_hat else "", font_color=tc,
                font_size=font_size, bold=(not is_dim), role="decor",
            )
            slot_cids.append(scid)

        return cid, slot_cids

    def add_mapping_links(
        self,
        src_cids: Sequence[str],
        tgt_cids: Sequence[str],
        mappings: Sequence[Tuple],
        direction: str = "horizontal",
        stroke: Optional[str] = None,
        stroke_width: float = 1.25,
        end_arrow: str = "block",
        curve_bulge: float = 0.0,
        font_size: float = 8.4,
        cid_prefix: Optional[str] = None,
        parent: str = "1",
    ) -> List[str]:
        """
        v11 Logical-to-Physical / Bipartite Slot Mapping Connector Helper:
        Wires `src_cids[i] -> tgt_cids[j]` cleanly with automatic exit/entry anchors.
        Each item in `mappings` is `(i, j)` or `(i, j, stroke, dashed, label, curved)`.
        """
        P = PALETTE
        base_sc = stroke or P["stroke"]
        prefix = cid_prefix or self._next_id("map")
        if direction == "vertical":
            ex_xy, en_xy = (0.5, 1.0), (0.5, 0.0)
        elif direction == "up":
            ex_xy, en_xy = (0.5, 0.0), (0.5, 1.0)
        elif direction == "left":
            ex_xy, en_xy = (0.0, 0.5), (1.0, 0.5)
        else:
            ex_xy, en_xy = (1.0, 0.5), (0.0, 0.5)
        ox_par, oy_par = (0.0, 0.0)
        if parent not in ("", "0", "1") and parent in self._cell_boxes:
            ox_par, oy_par, _, _ = self._resolve_bbox(parent)
        n_map = max(1, len(mappings))
        edge_ids: List[str] = []
        for idx, mp in enumerate(mappings):
            si, tj = int(mp[0]), int(mp[1])
            mstroke = str(mp[2]) if (len(mp) > 2 and mp[2]) else base_sc
            mdashed = bool(mp[3]) if len(mp) > 3 else False
            mlbl = str(mp[4]) if (len(mp) > 4 and mp[4]) else ""
            mcurved = bool(mp[5]) if len(mp) > 5 else (abs(curve_bulge) > 1e-3)
            mbulge = float(mp[6]) if len(mp) > 6 else (curve_bulge if mcurved else 0.0)
            mwps: Optional[List[Tuple[float, float]]] = None
            if not mcurved and src_cids[si] in self._cell_boxes and tgt_cids[tj] in self._cell_boxes:
                sbx, sby, sbw, sbh = self._resolve_bbox(src_cids[si])
                tbx, tby, tbw, tbh = self._resolve_bbox(tgt_cids[tj])
                px0, py0 = sbx + ex_xy[0] * sbw, sby + ex_xy[1] * sbh
                px1, py1 = tbx + en_xy[0] * tbw, tby + en_xy[1] * tbh
                frac_m = 0.28 + 0.44 * ((idx + 0.5) / float(n_map))
                if direction in ("vertical", "up") and abs(px0 - px1) > 0.5:
                    ym_c = py0 + (py1 - py0) * frac_m
                    mwps = [(px0 - ox_par, ym_c - oy_par), (px1 - ox_par, ym_c - oy_par)]
                elif direction not in ("vertical", "up") and abs(py0 - py1) > 0.5:
                    xm_c = px0 + (px1 - px0) * frac_m
                    mwps = [(xm_c - ox_par, py0 - oy_par), (xm_c - ox_par, py1 - oy_par)]
            eid = self.add_edge(
                src_cids[si], tgt_cids[tj], exit_xy=ex_xy, entry_xy=en_xy,
                waypoints=mwps, orthogonal=not mcurved, rounded=not mcurved,
                stroke=mstroke, stroke_width=stroke_width, dashed=mdashed,
                end_arrow=end_arrow, curved=mcurved, curve_bulge=mbulge,
                edge_label=mlbl, label_font_size=font_size, label_color=mstroke,
                label_bg=P["white"] if mlbl else None,
                cid=f"{prefix}_{idx}", parent=parent,
            )
            edge_ids.append(eid)
        return edge_ids

    def add_zoom_callout(
        self,
        src: object,
        dst: object,
        style: str = "trapezoid",
        fill: Optional[str] = None,
        fill_opacity: float = 0.48,
        stroke: Optional[str] = None,
        stroke_width: float = 1.0,
        direction: str = "auto",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Macro-to-Micro Zoom-In Projection Lens (`Pond Fig. 1`, `Midas Fig. 5`, `MegaScale Fig. 3c`):
        Draws a translucent Morandi trapezoidal projection cone + crisp dashed rays from
        `src` (cell_id or `(sx, sy, sw, sh)`) to `dst` (cell_id or `(dx, dy, dw, dh)`)
        on Layer 0 (`role=zone;semanticKind=zoom_callout`) with ZERO overlap/crossing errors.
        """
        cid = cid or self._next_id("zoom")
        P = PALETTE
        sx, sy, sw, sh = self._resolve_bbox(src)
        dx, dy, dw, dh = self._resolve_bbox(dst)
        eff_dir = direction
        if eff_dir == "auto":
            vcx = (dx + dw / 2.0) - (sx + sw / 2.0)
            vcy = (dy + dh / 2.0) - (sy + sh / 2.0)
            if abs(vcy) >= abs(vcx):
                eff_dir = "down" if vcy >= 0 else "up"
            else:
                eff_dir = "right" if vcx >= 0 else "left"
        if eff_dir == "down":
            pts = [(sx, sy + sh), (sx + sw, sy + sh), (dx + dw, dy), (dx, dy)]
        elif eff_dir == "up":
            pts = [(sx, sy), (sx + sw, sy), (dx + dw, dy + dh), (dx, dy + dh)]
        elif eff_dir == "right":
            pts = [(sx + sw, sy), (sx + sw, sy + sh), (dx, dy + dh), (dx, dy)]
        else:  # "left"
            pts = [(sx, sy), (sx, sy + sh), (dx + dw, dy + dh), (dx + dw, dy)]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        bx, by = min(xs), min(ys)
        bw, bh = max(1.0, max(xs) - bx), max(1.0, max(ys) - by)
        pts_tok = ",".join(f"{p[0]:.1f}:{p[1]:.1f}" for p in pts)
        st = [
            "shape=zoomWedge",
            "role=zone",
            "semanticKind=zoom_callout",
            f"zoomStyle={style}",
            f"zoomPts={pts_tok}",
            f"fillColor={fill or P['slate_lt']}",
            f"fillOpacity={fill_opacity:g}",
            f"strokeColor={stroke or P['rule_dk']}",
            f"strokeWidth={stroke_width:g}",
            "dashed=1",
            "dashPattern=4 3",
            "shadow=0",
        ]
        return self._emit_vertex(cid, "", st, bx, by, bw, bh, parent)

    def add_code_snippet(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        lines: Sequence[str],
        language: str = "sql",
        title: str = "",
        line_numbers: bool = False,
        highlight_lines: Sequence[int] = (),
        annotations: Optional[Sequence[Tuple]] = None,
        annotation_w: float = 0.0,
        accent: str = "blue",
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        font_size: float = 8.6,
        title_size: float = 9.0,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, object]:
        """
        v11 Pure-Vector Morandi Syntax-Styled Code / SQL / DSL Snippet Block:
        Modeled on ClickHouse Figs. 4 & 8, PolarDB-IMCI Figs. 3 & 8, SGLang Fig. 2 & Alpa Fig. 4.
        Supports `language="sql"|"python"|"json"|"c"|"cli"|"plain"`, soft accent `highlight_lines`,
        and optional right-margin leader `annotations=[(line_idx, text, accent_or_None), ...]`.
        Returns `{"cid", "code_w", "line_ys"}` so DAG edges can anchor straight to any line.
        """
        cid = cid or self._next_id("code")
        P = PALETTE
        th = ACCENT_THEMES.get(accent, ACCENT_THEMES["blue"])
        ann_list = list(annotations or [])
        has_ann = len(ann_list) > 0
        if has_ann:
            eff_ann_w = float(annotation_w) if annotation_w > 0 else min(118.0, max(78.0, w * 0.30))
            ann_gap = 18.0
            code_w = max(80.0, w - eff_ann_w - ann_gap)
        else:
            eff_ann_w, ann_gap, code_w = 0.0, 0.0, w

        n_lines = max(1, len(lines))
        hdr_h = (title_size + 7.5) if title else 0.0
        body_top = y + hdr_h + 4.0
        body_h = max(14.0, h - hdr_h - 8.0)
        lh = body_h / n_lines
        line_ys = [body_top + (i + 0.5) * lh for i in range(n_lines)]

        hl_str = ",".join(str(int(i)) for i in highlight_lines)
        raw_code = "<br/>".join(lines)
        st = [
            "shape=codeSnippet",
            "html=1",
            "rounded=1",
            "arcSize=5",
            "semanticKind=code_snippet",
            f"codeLang={language}",
            f"codeTitle={title}",
            f"codeTitleSize={title_size:g}",
            f"codeHeaderH={hdr_h:g}",
            f"codeLineNums={1 if line_numbers else 0}",
            f"codeHighlight={hl_str}",
            f"codeHighlightFill={th['lt']}",
            f"codeAccent={th['dk']}",
            f"codeAccentBg={th['mid']}",
            f"codeLineCount={n_lines}",
            f"fillColor={fill or P['stone_lt']}",
            f"strokeColor={stroke or P['rule_dk']}",
            "strokeWidth=1.1",
            f"fontSize={font_size:g}",
            f"fontColor={P['ink']}",
            "shadow=0",
        ]
        self._emit_vertex(cid, raw_code, st, x, y, code_w, h, parent)

        if has_ann:
            ax = x + code_w + ann_gap
            for ai, ann in enumerate(ann_list):
                l_idx = max(0, min(n_lines - 1, int(ann[0])))
                atxt = str(ann[1])
                aacc = str(ann[2]) if (len(ann) > 2 and ann[2]) else accent
                ath = ACCENT_THEMES.get(aacc, th)
                ay = line_ys[l_idx]
                ph = max(17.0, min(lh * 1.15, 22.0))
                self.add_free_edge(
                    (x + code_w, ay), (ax, ay),
                    stroke=ath["dk"], stroke_width=1.15, dashed=True,
                    end_arrow="block", rounded=False, role="decor",
                    cid=f"{cid}_aa{ai}", parent=parent,
                )
                self.add_rect(
                    ax, ay - ph / 2.0, eff_ann_w, ph, label=atxt,
                    fill=ath["lt"], stroke=ath["dk"], stroke_width=1.0, arc_size=14,
                    font_size=max(8.2, font_size - 0.1), font_color=ath["dk"], bold=True,
                    cid=f"{cid}_ap{ai}", parent=parent, role="decor",
                )

        return {"cid": cid, "code_w": code_w, "line_ys": line_ys}

    def add_tree_dag(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        nodes: Sequence[Dict[str, object]],
        edges: Sequence[object],
        default_node_w: float = 58.0,
        default_node_h: float = 24.0,
        font_size: float = 8.8,
        edge_font_size: float = 8.2,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, str]:
        """
        v11 Native Editable Radix Tree / Operator Plan DAG / Sharded Compute Graph Builder:
        Modeled on SGLang Fig. 3, Alpa Figs. 1–2, ClickHouse Figs. 8–9 & PolarDB-IMCI Fig. 8.
        - `nodes`: dicts with `{"id", "nx" (0..1), "ny" (0..1), "label", "w", "h",
          "shape": "rect"|"pill"|"circle"|"split", "state": "normal"|"new"|"hit"|"evicted",
          "fill", "stroke", "font_color", "fills": (left_hex, right_hex) for split sharded nodes}`
        - `edges`: `(u, v)` or `(u, v, label, stroke, dashed, curved, curve_bulge)` or dict.
        Returns `{node_id: mxCell_id}`.
        """
        cid = cid or self._next_id("tdag")
        P = PALETTE
        zst = [
            "rounded=0", "fillColor=none", "strokeColor=none",
            "role=zone", "semanticKind=tree_dag", f"fontSize={font_size:g}",
        ]
        self._emit_vertex(cid, "", zst, x, y, w, h, parent)

        state_styles = {
            # v12 2-Hue native defaults: normal=neutral, hit/new=blue tonal ramp, evicted=red accent
            "normal":  (P["white"],    P["stroke"],  P["ink"],      False),
            "new":     (P["blue_mid"], P["blue_dk"], P["blue_dk"],  False),
            "hit":     (P["blue_lt"],  P["blue_dk"], P["blue_dk"],  False),
            "evicted": (P["red_lt"],   P["red_dk"],  P["red_dk"],   True),
        }
        id_map: Dict[str, str] = {}
        centers: Dict[str, Tuple[float, float]] = {}

        for n in nodes:
            nid = str(n["id"])
            nw = float(n.get("w", default_node_w))
            nh = float(n.get("h", default_node_h))
            nx_f = max(0.0, min(1.0, float(n["nx"])))
            ny_f = max(0.0, min(1.0, float(n["ny"])))
            px = x + nx_f * max(0.0, w - nw)
            py = y + ny_f * max(0.0, h - nh)
            nshape = str(n.get("shape", "rect"))
            nstate = str(n.get("state", "normal"))
            dfill, dstr, dfcol, ddash = state_styles.get(nstate, state_styles["normal"])
            nfill = str(n.get("fill", dfill))
            nstr = str(n.get("stroke", dstr))
            nfcol = str(n.get("font_color", dfcol))
            ndash = bool(n.get("dashed", ddash))
            nfs = float(n.get("font_size", font_size))
            nlbl = str(n.get("label", nid))
            cell_id = f"{cid}_{nid}"

            if nshape == "split":
                fills_pair = n.get("fills", (P["blue_lt"], P["blue_mid"]))
                fl, fr = str(fills_pair[0]), str(fills_pair[1])  # type: ignore[index]
                st = [
                    "shape=splitRect", "rounded=1", "arcSize=16", "semanticKind=tree_node",
                    f"fillLeft={fl}", f"fillRight={fr}", f"fillColor={fl}",
                    f"strokeColor={nstr}", "strokeWidth=1.15",
                    *self._text_style_tokens(nfcol, nfs, True, "center", "middle", 2),
                ]
            elif nshape == "circle":
                st = [
                    "ellipse", "aspect=fixed", "semanticKind=tree_node",
                    f"fillColor={nfill}", f"strokeColor={nstr}", "strokeWidth=1.15",
                    *self._text_style_tokens(nfcol, nfs, True, "center", "middle", 1),
                ]
            else:
                arc = 50 if nshape == "pill" else 14
                st = [
                    "rounded=1", f"arcSize={arc}", "semanticKind=tree_node",
                    f"fillColor={nfill}", f"strokeColor={nstr}", "strokeWidth=1.15",
                    *self._text_style_tokens(nfcol, nfs, True, "center", "middle", 2),
                ]
            if ndash:
                st.extend(["dashed=1", "dashPattern=4 2.5"])
            self._emit_vertex(cell_id, nlbl, st, px, py, nw, nh, parent)
            if nstate == "evicted":
                self.add_status_badge(
                    px + nw - 1.0, py + 1.0, kind="cross", r=5.8,
                    cid=f"{cell_id}_ev", parent=parent, role="badge",
                )
            id_map[nid] = cell_id
            centers[nid] = (px + nw / 2.0, py + nh / 2.0)

        for ei, ed in enumerate(edges):
            if isinstance(ed, dict):
                u, v = str(ed["src"]), str(ed["dst"])
                elbl = str(ed.get("label", ""))
                estr = str(ed.get("stroke", P["stroke"]))
                edash = bool(ed.get("dashed", False))
                ecurv = bool(ed.get("curved", False))
                ebulge = float(ed.get("curve_bulge", 14.0))
                ex_ov = ed.get("exit_xy")
                en_ov = ed.get("entry_xy")
                loff = ed.get("label_offset")
            else:
                u, v = str(ed[0]), str(ed[1])
                elbl = str(ed[2]) if (len(ed) > 2 and ed[2]) else ""
                estr = str(ed[3]) if (len(ed) > 3 and ed[3]) else P["stroke"]
                edash = bool(ed[4]) if len(ed) > 4 else False
                ecurv = bool(ed[5]) if len(ed) > 5 else False
                ebulge = float(ed[6]) if len(ed) > 6 else 14.0
                ex_ov, en_ov, loff = None, None, None
            ux, uy = centers[u]
            vx, vy = centers[v]
            dx, dy = vx - ux, vy - uy
            if ex_ov is not None and en_ov is not None:
                ex_xy, en_xy = ex_ov, en_ov
            elif abs(dy) >= abs(dx) * 0.45:
                ex_xy, en_xy = ((0.5, 1.0), (0.5, 0.0)) if dy >= 0 else ((0.5, 0.0), (0.5, 1.0))
            else:
                ex_xy, en_xy = ((1.0, 0.5), (0.0, 0.5)) if dx >= 0 else ((0.0, 0.5), (1.0, 0.5))
            self.add_edge(
                id_map[u], id_map[v], exit_xy=ex_xy, entry_xy=en_xy,
                orthogonal=not ecurv, rounded=not ecurv,
                stroke=estr, stroke_width=1.25, dashed=edash, curved=ecurv,
                curve_bulge=ebulge, edge_label=elbl, label_font_size=edge_font_size,
                label_color=estr, label_bg=P["white"] if elbl else None,
                label_offset=loff if loff is not None else (0.0, -7.0 if abs(dx) > abs(dy) else 0.0),
                cid=f"{cid}_e{ei}", parent=parent,
            )
        return id_map

    def add_state_machine(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        states: Sequence[Dict[str, object]],
        transitions: Sequence[Dict[str, object]],
        font_size: float = 8.8,
        edge_font_size: float = 8.2,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, str]:
        """
        v11 Compact Lifecycle Finite State Machine (FSM) Builder:
        Modeled on Firecracker Fig. 4 & SGLang Fig. 4. Supports `kind="initial"|"normal"|"accept"|"terminal"`,
        concentric double-ring accept circles, curved bidirectional arcs & clean self-loops.
        Returns `{state_id: mxCell_id}`.
        """
        cid = cid or self._next_id("fsm")
        P = PALETTE
        zst = [
            "rounded=0", "fillColor=none", "strokeColor=none",
            "role=zone", "semanticKind=state_machine", f"fontSize={font_size:g}",
        ]
        self._emit_vertex(cid, "", zst, x, y, w, h, parent)

        id_map: Dict[str, str] = {}
        boxes: Dict[str, Tuple[float, float, float, float]] = {}
        for s in states:
            sid = str(s["id"])
            kind = str(s.get("kind", "normal"))
            acc = str(s.get("accent", "blue" if kind == "accept" else ("red" if kind == "terminal" else "slate")))
            th = ACCENT_THEMES.get(acc, ACCENT_THEMES["blue"])
            r_opt = s.get("r")
            sw_s = float(s.get("w", 2.0 * float(r_opt) if r_opt else 54.0))
            sh_s = float(s.get("h", 2.0 * float(r_opt) if r_opt else 26.0))
            nx_f = max(0.0, min(1.0, float(s["nx"])))
            ny_f = max(0.0, min(1.0, float(s["ny"])))
            px = x + nx_f * max(0.0, w - sw_s)
            py = y + ny_f * max(0.0, h - sh_s)
            sfill = str(s.get("fill", P["stone_lt"] if kind == "normal" and "accent" not in s else th["lt"]))
            sstr = str(s.get("stroke", P["stroke"] if kind == "normal" and "accent" not in s else th["dk"]))
            sfcol = str(s.get("font_color", P["ink"] if kind == "normal" and "accent" not in s else th["dk"]))
            slbl = str(s.get("label", sid))
            cell_id = f"{cid}_{sid}"

            if kind == "accept":
                st = [
                    "shape=doubleCircle", "semanticKind=state_node",
                    f"fillColor={sfill}", f"strokeColor={sstr}", "strokeWidth=1.2",
                    *self._text_style_tokens(sfcol, font_size, True, "center", "middle", 1),
                ]
            elif r_opt is not None:
                st = [
                    "ellipse", "aspect=fixed", "semanticKind=state_node",
                    f"fillColor={sfill}", f"strokeColor={sstr}", "strokeWidth=1.2",
                    *self._text_style_tokens(sfcol, font_size, True, "center", "middle", 1),
                ]
            else:
                st = [
                    "rounded=1", "arcSize=50", "semanticKind=state_node",
                    f"fillColor={sfill}", f"strokeColor={sstr}", "strokeWidth=1.2",
                    *self._text_style_tokens(sfcol, font_size, True, "center", "middle", 2),
                ]
            if kind == "terminal":
                st.extend(["dashed=1", "dashPattern=4 2.5"])
            self._emit_vertex(cell_id, slbl, st, px, py, sw_s, sh_s, parent)
            if kind == "initial" and px >= x + 10.0:
                self.add_free_edge(
                    (max(x, px - 14.0), py + sh_s / 2.0), (px, py + sh_s / 2.0),
                    stroke=P["stroke"], stroke_width=1.25, end_arrow="block",
                    rounded=False, role="decor", cid=f"{cell_id}_init", parent=parent,
                )
            id_map[sid] = cell_id
            boxes[sid] = (px, py, sw_s, sh_s)

        for ti, tr in enumerate(transitions):
            u, v = str(tr["src"]), str(tr["dst"])
            tlbl = str(tr.get("label", ""))
            tstr = str(tr.get("stroke", P["stroke"]))
            tdash = bool(tr.get("dashed", False))
            tbulge = float(tr.get("bulge", 14.0))
            if u == v or tr.get("self_loop"):
                side = str(tr.get("self_loop", "top"))
                bx, by, bw, bh = boxes[u]
                cx_u, cy_u = bx + bw / 2.0, by + bh / 2.0
                if side == "bottom":
                    p0, p1 = (cx_u + 7.0, by + bh), (cx_u - 7.0, by + bh)
                    wps = [(cx_u, by + bh + 22.0)]
                    arc_sag_loop = -15.0
                    lo = (0.0, 9.0)
                elif side == "right":
                    p0, p1 = (bx + bw, cy_u - 6.0), (bx + bw, cy_u + 6.0)
                    wps = [(bx + bw + 22.0, cy_u)]
                    arc_sag_loop = -15.0
                    lo = (14.0, 0.0)
                else:  # "top"
                    p0, p1 = (cx_u - 7.0, by), (cx_u + 7.0, by)
                    wps = [(cx_u, by - 22.0)]
                    arc_sag_loop = -15.0
                    lo = (0.0, -9.0)
                self.add_free_edge(
                    p0, p1, waypoints=wps, stroke=tstr, stroke_width=1.2,
                    dashed=tdash, curved=True, end_arrow="block",
                    edge_label=tlbl, label_pos=0.5, label_offset=tr.get("label_offset", lo),  # type: ignore[arg-type]
                    label_bg=P["white"] if tlbl else None,
                    label_font_size=edge_font_size, label_color=tstr,
                    role="decor", cid=f"{cid}_t{ti}", parent=parent,
                )
                self.cells[-1].attrib["style"] += f"arcSagitta={arc_sag_loop:g};"
            else:
                ux, uy, uw, uh = boxes[u]
                vx, vy, vw, vh = boxes[v]
                dx = (vx + vw / 2.0) - (ux + uw / 2.0)
                dy = (vy + vh / 2.0) - (uy + uh / 2.0)
                tcurv = bool(tr.get("curved", True))
                if "exit_xy" in tr and "entry_xy" in tr:
                    ex_xy, en_xy = tr["exit_xy"], tr["entry_xy"]  # type: ignore[assignment]
                elif abs(dx) >= abs(dy):
                    if dx >= 0:
                        ex_xy = (0.95, 0.25 if tbulge < 0 else (0.75 if tbulge > 0 and tcurv else 0.5))
                        en_xy = (0.05, 0.25 if tbulge < 0 else (0.75 if tbulge > 0 and tcurv else 0.5))
                    else:
                        ex_xy = (0.05, 0.75 if tbulge < 0 else (0.25 if tbulge > 0 and tcurv else 0.5))
                        en_xy = (0.95, 0.75 if tbulge < 0 else (0.25 if tbulge > 0 and tcurv else 0.5))
                else:
                    ex_xy, en_xy = ((0.5, 1.0), (0.5, 0.0)) if dy >= 0 else ((0.5, 0.0), (0.5, 1.0))
                default_lo = (0.0, -8.5 if tbulge < 0 else 8.5) if (tcurv and abs(dx) >= abs(dy)) else (0.0, -8.0)
                self.add_edge(
                    id_map[u], id_map[v], exit_xy=ex_xy, entry_xy=en_xy,
                    stroke=tstr, stroke_width=1.25, dashed=tdash, curved=tcurv,
                    curve_bulge=tbulge, edge_label=tlbl, label_font_size=edge_font_size,
                    label_color=tstr, label_offset=tr.get("label_offset", default_lo),  # type: ignore[arg-type]
                    cid=f"{cid}_t{ti}", parent=parent,
                )
        return id_map

    def add_ring_buffer(
        self,
        cx: float,
        cy: float,
        r_outer: float,
        r_inner: Optional[float] = None,
        segments: int = 12,
        seg_colors: Optional[Dict[int, str]] = None,
        head_idx: Optional[int] = None,
        tail_idx: Optional[int] = None,
        center_label: str = "",
        stroke: Optional[str] = None,
        font_size: float = 8.6,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Live Colorable Segmented Circular Ring Buffer (Kangaroo Figs. 3–4, 6):
        Pure-vector segmented annular ring with customizable per-wedge fills (`seg_colors`),
        optional `head_idx`/`tail_idx` outer markers, and centered label.
        """
        cid = cid or self._next_id("rbuf")
        P = PALETTE
        sc = stroke or P["stroke"]
        ri = float(r_inner) if r_inner is not None else round(r_outer * 0.54, 1)
        n = max(4, int(segments))
        pad = 9.0 if (head_idx is not None or tail_idx is not None) else 2.5
        sz = 2.0 * (r_outer + pad)
        ocx = ocy = sz / 2.0
        col_map = seg_colors or {}
        body: List[str] = []
        d_ang = 2.0 * math.pi / n
        for i in range(n):
            a0 = -math.pi / 2.0 + i * d_ang
            a1 = a0 + d_ang
            x0o, y0o = ocx + r_outer * math.cos(a0), ocy + r_outer * math.sin(a0)
            x1o, y1o = ocx + r_outer * math.cos(a1), ocy + r_outer * math.sin(a1)
            x1i, y1i = ocx + ri * math.cos(a1), ocy + ri * math.sin(a1)
            x0i, y0i = ocx + ri * math.cos(a0), ocy + ri * math.sin(a0)
            fc = col_map.get(i, P["stone_lt"])
            d = (
                f"M {x0o:.2f} {y0o:.2f} "
                f"A {r_outer:.2f} {r_outer:.2f} 0 0 1 {x1o:.2f} {y1o:.2f} "
                f"L {x1i:.2f} {y1i:.2f} "
                f"A {ri:.2f} {ri:.2f} 0 0 0 {x0i:.2f} {y0i:.2f} Z"
            )
            body.append(f'<path d="{d}" fill="{fc}" stroke="{sc}" stroke-width="1.05"/>')

        def _ptr_tri(idx: int, col: str) -> str:
            ang = -math.pi / 2.0 + (idx + 0.5) * d_ang
            tip_x = ocx + (r_outer + 1.5) * math.cos(ang)
            tip_y = ocy + (r_outer + 1.5) * math.sin(ang)
            base_r = r_outer + 7.5
            perp = ang + math.pi / 2.0
            bx1 = ocx + base_r * math.cos(ang) + 3.6 * math.cos(perp)
            by1 = ocy + base_r * math.sin(ang) + 3.6 * math.sin(perp)
            bx2 = ocx + base_r * math.cos(ang) - 3.6 * math.cos(perp)
            by2 = ocy + base_r * math.sin(ang) - 3.6 * math.sin(perp)
            return f'<polygon points="{tip_x:.1f},{tip_y:.1f} {bx1:.1f},{by1:.1f} {bx2:.1f},{by2:.1f}" fill="{col}" stroke="{sc}" stroke-width="0.7"/>'

        if head_idx is not None:
            body.append(_ptr_tri(int(head_idx) % n, P["blue_dk"]))
        if tail_idx is not None:
            body.append(_ptr_tri(int(tail_idx) % n, P["coral_dk"]))
        if center_label:
            body.append(
                f'<text x="{ocx:.1f}" y="{ocy + font_size * 0.35:.1f}" text-anchor="middle" '
                f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="700" fill="{P["ink"]}">{center_label}</text>'
            )
        return self.add_icon(cx - sz / 2.0, cy - sz / 2.0, sz, sz, svg_wrap(sz, sz, "".join(body)), cid=cid, parent=parent, role="miniature")

    def add_legend(
        self,
        x: float,
        y: float,
        items: Sequence[Tuple],
        orientation: str = "horizontal",
        gap: float = 14.0,
        item_h: float = 16.0,
        font_size: float = 8.8,
        frame: bool = False,
        fill: Optional[str] = None,
        stroke: Optional[str] = None,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Inline Semantic Wire & Swatch Legend (15/30 systems papers):
        `items`: list of `(kind, color, label)` or `(kind, color, label, stroke_color)` where
        `kind in ("solid", "dashed", "dotted", "heavy", "box", "dashed_box", "pill", "hatch", "badge_check", "badge_cross", "circle")`.
        Renders as a single crisp, auto-sized pure-vector SVG (`role="decor"`).
        """
        cid = cid or self._next_id("leg")
        P = PALETTE
        pad_x = 7.0 if frame else 2.0
        pad_y = 4.0 if frame else 1.0
        sw_w = 22.0  # swatch / wire width

        measured: List[Tuple[str, str, str, str, float]] = []
        for it in items:
            ikind = str(it[0])
            icol = str(it[1])
            ilbl = str(it[2])
            istr = str(it[3]) if (len(it) > 3 and it[3]) else (P["stroke"] if ikind in ("box", "dashed_box", "pill", "hatch", "circle") else icol)
            ew, _, _, _, _ = estimate_html_text_metrics(ilbl, font_size)
            iw = (14.0 if ikind in ("box", "dashed_box", "pill", "hatch", "circle", "badge_check", "badge_cross") else sw_w)
            measured.append((ikind, icol, ilbl, istr, iw + 5.0 + ew + 4.0))

        if orientation == "vertical":
            svg_w = max(40.0, max((m[4] for m in measured), default=40.0) + 2.0 * pad_x)
            svg_h = 2.0 * pad_y + len(measured) * item_h + max(0, len(measured) - 1) * 3.0
        else:
            svg_w = 2.0 * pad_x + sum(m[4] for m in measured) + max(0, len(measured) - 1) * gap
            svg_h = 2.0 * pad_y + item_h

        body: List[str] = []
        if frame:
            body.append(
                f'<rect x="0.8" y="0.8" width="{svg_w - 1.6:.1f}" height="{svg_h - 1.6:.1f}" '
                f'rx="4.0" fill="{fill or P["white"]}" stroke="{stroke or P["rule"]}" stroke-width="0.9"/>'
            )

        cur_x, cur_y = pad_x, pad_y
        for idx, (ikind, icol, ilbl, istr, total_iw) in enumerate(measured):
            cy = cur_y + item_h / 2.0
            is_line = ikind in ("solid", "dashed", "dotted", "heavy")
            w_sym = sw_w if is_line else 14.0
            if is_line:
                lsw = 2.3 if ikind == "heavy" else 1.35
                dash = ' stroke-dasharray="4.2,2.6"' if ikind == "dashed" else (' stroke-dasharray="1.8,2.2"' if ikind == "dotted" else "")
                body.append(f'<line x1="{cur_x:.1f}" y1="{cy:.1f}" x2="{cur_x + w_sym - 4.0:.1f}" y2="{cy:.1f}" stroke="{icol}" stroke-width="{lsw:.2f}"{dash}/>')
                body.append(f'<polygon points="{cur_x + w_sym:.1f},{cy:.1f} {cur_x + w_sym - 5.2:.1f},{cy - 2.6:.1f} {cur_x + w_sym - 5.2:.1f},{cy + 2.6:.1f}" fill="{icol}"/>')
            elif ikind == "hatch":
                cid_h = f"lh_{idx}"
                body.append(f'<clipPath id="{cid_h}"><rect x="{cur_x:.1f}" y="{cy - 5.0:.1f}" width="13.0" height="10.0" rx="1.8"/></clipPath>')
                body.append(f'<rect x="{cur_x:.1f}" y="{cy - 5.0:.1f}" width="13.0" height="10.0" rx="1.8" fill="{icol}" stroke="none"/>')
                hlines = "".join(f'<line x1="{cur_x + k:.1f}" y1="{cy + 6:.1f}" x2="{cur_x + k + 10:.1f}" y2="{cy - 6:.1f}" stroke="{istr}" stroke-width="1.1"/>' for k in (-6, -1, 4, 9))
                body.append(f'<g clip-path="url(#{cid_h})">{hlines}</g>')
                body.append(f'<rect x="{cur_x:.1f}" y="{cy - 5.0:.1f}" width="13.0" height="10.0" rx="1.8" fill="none" stroke="{istr}" stroke-width="1.0"/>')
            elif ikind == "circle":
                body.append(f'<circle cx="{cur_x + 6.5:.1f}" cy="{cy:.1f}" r="5.0" fill="{icol}" stroke="{istr}" stroke-width="1.05"/>')
            elif ikind == "badge_check":
                body.append(f'<circle cx="{cur_x + 6.5:.1f}" cy="{cy:.1f}" r="5.6" fill="{icol}" stroke="{istr}" stroke-width="0.9"/>')
                body.append(f'<path d="M{cur_x + 3.8:.1f} {cy + 0.2:.1f}l1.9 2.0 3.7-3.9" stroke="{P["white"]}" stroke-width="1.5"/>')
            elif ikind == "badge_cross":
                body.append(f'<circle cx="{cur_x + 6.5:.1f}" cy="{cy:.1f}" r="5.6" fill="{icol}" stroke="{istr}" stroke-width="0.9"/>')
                body.append(f'<path d="M{cur_x + 4.3:.1f} {cy - 2.2:.1f}l4.4 4.4M{cur_x + 8.7:.1f} {cy - 2.2:.1f}l-4.4 4.4" stroke="{P["white"]}" stroke-width="1.45"/>')
            elif ikind == "dashed_box":
                body.append(f'<rect x="{cur_x:.1f}" y="{cy - 5.0:.1f}" width="13.0" height="10.0" rx="1.8" fill="{icol}" stroke="{istr}" stroke-width="1.0" stroke-dasharray="2.8,1.8"/>')
            else:  # "box" or "pill"
                rx = 5.0 if ikind == "pill" else 1.8
                body.append(f'<rect x="{cur_x:.1f}" y="{cy - 5.0:.1f}" width="13.0" height="10.0" rx="{rx:.1f}" fill="{icol}" stroke="{istr}" stroke-width="1.0"/>')
            body.append(
                f'<text x="{cur_x + w_sym + 4.5:.1f}" y="{cy + font_size * 0.35:.1f}" text-anchor="start" '
                f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" fill="{P["ink"]}">{ilbl}</text>'
            )
            if orientation == "vertical":
                cur_y += item_h + 3.0
            else:
                cur_x += total_iw + gap

        return self.add_icon(x, y, svg_w, svg_h, svg_wrap(svg_w, svg_h, "".join(body)), cid=cid, parent=parent, role="decor")

    def add_phase_strip(
        self,
        x: float,
        y: float,
        w: float,
        phases: Sequence[Tuple[float, str, str]],
        h: float = 18.0,
        font_size: float = 8.8,
        badge_color: Optional[str] = None,
        font_color: Optional[str] = None,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 Column-Aligned Phase Footer (`(I) Find set | (II) Probe filter | (III) Read flash`):
        Modeled on CacheLib Figs. 10–11. `phases`: list of `(x_frac in 0..1, badge, label)`.
        """
        cid = cid or self._next_id("pstrip")
        P = PALETTE
        bc = badge_color or P["blue_dk"]
        fc = font_color or P["ink"]
        n = max(1, len(phases))
        col_w = w / n
        for idx, (xf, btxt, lbl) in enumerate(phases):
            cx = x + float(xf) * w
            tw = max(col_w * 0.94, estimate_html_text_metrics(f"{btxt} {lbl}", font_size)[0] + 10.0)
            tx = max(x, min(x + w - tw, cx - tw / 2.0))
            html_lbl = f"<b style='color:{bc};'>{btxt}</b> {lbl}" if btxt else lbl
            self.add_text(
                tx, y, tw, h, html_lbl, font_size=font_size, font_color=fc,
                align="center", valign="middle", cid=f"{cid}_{idx}", parent=parent, role="decor",
            )
            if idx < n - 1:
                sep_x = x + (float(xf) + float(phases[idx + 1][0])) * 0.5 * w
                self.add_free_edge(
                    (sep_x, y + 3.0), (sep_x, y + h - 3.0),
                    stroke=P["rule"], stroke_width=0.9, end_arrow="none",
                    rounded=False, role="decor", cid=f"{cid}_sep{idx}", parent=parent,
                )
        return f"{cid}_0"

    # --------------------------------------------------------------------------
    # 2. Authentic Domain Data-Structure Primitives (No Polygon Circus!)
    # --------------------------------------------------------------------------
    def add_struct_table(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        headers: Sequence[str],
        rows: Sequence[Sequence[str]],
        col_widths: Optional[Sequence[float]] = None,
        header_fill: str = PALETTE["slate_bg"],
        row_fills: Optional[Sequence[str]] = None,
        stroke: str = PALETTE["stroke"],
        cid: Optional[str] = None,
        parent: str = "1",
        font_size: float = 8.6,
        role: str = "miniature",
    ) -> str:
        """
        RetroInfer Fig 9 / Starling Fig 2 / SplitZip Fig 1 style structured record or
        key-value table rendered as crisp pure-vector inline SVG.
        """
        cid = cid or self._next_id("tbl")
        P = PALETTE
        ncols = max(1, len(headers) if headers else (len(rows[0]) if rows else 1))
        has_hdr = len(headers) > 0
        total_rows = (1 if has_hdr else 0) + len(rows)
        rh = (h - 2.0) / max(1, total_rows)
        if col_widths is not None and len(col_widths) == ncols:
            s = sum(col_widths) or 1.0
            cws = [(cw / s) * (w - 2.0) for cw in col_widths]
        else:
            cws = [(w - 2.0) / ncols] * ncols

        body: List[str] = [
            f'<rect x="1" y="1" width="{w - 2:.1f}" height="{h - 2:.1f}" rx="2.5" fill="{P["white"]}" stroke="{stroke}" stroke-width="1.1"/>'
        ]
        cur_y = 1.0
        if has_hdr:
            body.append(
                f'<rect x="1.5" y="{cur_y + 0.5:.1f}" width="{w - 3:.1f}" height="{rh - 0.5:.1f}" fill="{header_fill}" stroke="none"/>'
            )
            cx = 1.0
            for ci, txt in enumerate(headers):
                body.append(
                    f'<text x="{cx + cws[ci]/2:.1f}" y="{cur_y + rh/2 + 3.0:.1f}" text-anchor="middle" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="700" fill="{P["ink"]}">{txt}</text>'
                )
                cx += cws[ci]
            cur_y += rh
            body.append(f'<line x1="1" y1="{cur_y:.1f}" x2="{w - 1:.1f}" y2="{cur_y:.1f}" stroke="{stroke}" stroke-width="1.0"/>')

        for ri, row in enumerate(rows):
            rfill = row_fills[ri] if (row_fills and ri < len(row_fills)) else (P["stone_lt"] if ri % 2 == 1 else P["white"])
            body.append(f'<rect x="1.5" y="{cur_y:.1f}" width="{w - 3:.1f}" height="{max(1.0, rh - 0.5):.1f}" fill="{rfill}" stroke="none"/>')
            cx = 1.0
            for ci in range(ncols):
                txt = row[ci] if ci < len(row) else ""
                body.append(
                    f'<text x="{cx + cws[ci]/2:.1f}" y="{cur_y + rh/2 + 3.0:.1f}" text-anchor="middle" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="400" fill="{P["ink_sub"]}">{txt}</text>'
                )
                cx += cws[ci]
            cur_y += rh
            if ri < len(rows) - 1:
                body.append(f'<line x1="1" y1="{cur_y:.1f}" x2="{w - 1:.1f}" y2="{cur_y:.1f}" stroke="{P["rule"]}" stroke-width="0.8"/>')

        # Vertical column dividers
        cx = 1.0
        for ci in range(ncols - 1):
            cx += cws[ci]
            body.append(f'<line x1="{cx:.1f}" y1="1" x2="{cx:.1f}" y2="{h - 1:.1f}" stroke="{P["rule"]}" stroke-width="0.8"/>')
        # Re-stroke crisp outer frame
        body.append(f'<rect x="1" y="1" width="{w - 2:.1f}" height="{h - 2:.1f}" rx="2.5" fill="none" stroke="{stroke}" stroke-width="1.1"/>')

        return self.add_icon(x, y, w, h, svg_wrap(w, h, "".join(body)), cid=cid, parent=parent, role=role)

    def add_memory_strip(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        segments: Sequence[Tuple[str, float, str]],
        ticks: Optional[Sequence[Tuple[float, str]]] = None,
        stroke: str = PALETTE["stroke"],
        font_size: float = 8.8,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "miniature",
        pointers: Optional[Sequence[Tuple]] = None,
        top_pins: Optional[Sequence[Tuple]] = None,
        tag_colors: Optional[Sequence[Optional[str]]] = None,
        wavy_end: bool = False,
    ) -> str:
        """
        v11 Upgraded Contiguous Byte / Bitfield / Slab Tape (FastLanes Figs. 6–7,
        Midas Fig. 5, PolarDB-IMCI Fig. 7, ALP, LeCo):
          - `segments`: list of `(label, weight, fill_hex)`.
          - `ticks`: optional list of `(x_frac in 0..1, tick_label)` above the tape.
          - `pointers` (v11): optional intra-strip offset arcs `(from_idx, to_idx)` or
            `(from_idx, to_idx, side="top"|"bottom", label="", dashed=False, color=None)`.
          - `top_pins` (v11): optional narrow-field pin callouts `(seg_idx, label)` or
            `(seg_idx, label, color)` rendered with crisp open-circle stems above the strip.
          - `tag_colors` (v11): optional per-segment color ribbon underneath the strip.
          - `wavy_end` (v11): torn wavy right edge indicating variable-length payload.
        100% backward compatible with v7–v10 calls when v11 kwargs are omitted.
        """
        cid = cid or self._next_id("mstrip")
        P = PALETTE
        ptr_list = list(pointers or [])
        pin_list = list(top_pins or [])
        has_top_ptrs = any((p[2] if len(p) > 2 else "top") == "top" for p in ptr_list)
        has_bot_ptrs = any((p[2] if len(p) > 2 else "top") == "bottom" for p in ptr_list)
        has_pins = len(pin_list) > 0
        has_tags = bool(tag_colors)

        tick_h = 13.0 if ticks else 0.0
        top_extra = 19.0 if (has_pins or has_top_ptrs) else 0.0
        bot_tag_h = 6.5 if has_tags else 0.0
        bot_ptr_h = 19.0 if has_bot_ptrs else 0.0
        bar_y = top_extra + tick_h + 1.0
        bar_h = max(14.0, h - bar_y - bot_tag_h - bot_ptr_h - 1.5)
        tot_w = sum(wt for _, wt, _ in segments) or 1.0
        usable_w = (w - 5.0) if wavy_end else (w - 2.0)

        body: List[str] = []
        if ticks:
            ty_tick = top_extra + tick_h - 2.5
            for fx, tlbl in ticks:
                tx = 1.0 + fx * usable_w
                anchor = "start" if fx < 0.05 else ("end" if fx > 0.95 else "middle")
                body.append(
                    f'<text x="{tx:.1f}" y="{ty_tick:.1f}" text-anchor="{anchor}" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="8.0" fill="{P["ink_mut"]}">{tlbl}</text>'
                )

        seg_geom: List[Tuple[float, float]] = []
        cx = 1.0
        n_seg = len(segments)
        for si, (lbl, wt, fc) in enumerate(segments):
            sw = (wt / tot_w) * usable_w
            seg_geom.append((cx, sw))
            if wavy_end and si == n_seg - 1:
                x0, x1, y0, y1 = cx, cx + sw, bar_y, bar_y + bar_h
                ym1, ym2, ym3 = y0 + bar_h * 0.25, y0 + bar_h * 0.50, y0 + bar_h * 0.75
                d_wavy = (
                    f"M {x0:.1f} {y0:.1f} L {x1:.1f} {y0:.1f} "
                    f"Q {x1 + 3.2:.1f} {ym1:.1f} {x1:.1f} {ym2:.1f} "
                    f"Q {x1 - 3.2:.1f} {ym3:.1f} {x1:.1f} {y1:.1f} "
                    f"L {x0:.1f} {y1:.1f} Z"
                )
                body.append(f'<path d="{d_wavy}" fill="{fc}" stroke="{stroke}" stroke-width="1.05"/>')
            else:
                body.append(f'<rect x="{cx:.1f}" y="{bar_y:.1f}" width="{sw:.1f}" height="{bar_h:.1f}" fill="{fc}" stroke="{stroke}" stroke-width="1.05"/>')
            if lbl:
                body.append(
                    f'<text x="{cx + sw/2:.1f}" y="{bar_y + bar_h/2 + 3.1:.1f}" text-anchor="middle" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="{font_size:.1f}" font-weight="600" fill="{P["ink"]}">{lbl}</text>'
                )
            if has_tags and tag_colors and si < len(tag_colors) and tag_colors[si]:
                body.append(
                    f'<rect x="{cx + 0.6:.1f}" y="{bar_y + bar_h + 2.0:.1f}" width="{max(1.0, sw - 1.2):.1f}" height="4.0" '
                    f'rx="1.0" fill="{tag_colors[si]}" stroke="none"/>'
                )
            cx += sw

        # Open-circle pin callouts above narrow bitfields (Midas Fig. 5 / PolarDB-IMCI Fig. 7)
        for pin in pin_list:
            p_idx = max(0, min(n_seg - 1, int(pin[0])))
            p_lbl = str(pin[1])
            p_col = str(pin[2]) if (len(pin) > 2 and pin[2]) else P["ink_sub"]
            sx0, sw_i = seg_geom[p_idx]
            px = sx0 + sw_i / 2.0
            y_stem_top = max(9.5, bar_y - 9.0)
            body.append(f'<line x1="{px:.1f}" y1="{bar_y:.1f}" x2="{px:.1f}" y2="{y_stem_top:.1f}" stroke="{p_col}" stroke-width="0.95"/>')
            body.append(f'<circle cx="{px:.1f}" cy="{bar_y:.1f}" r="2.0" fill="{P["white"]}" stroke="{p_col}" stroke-width="1.0"/>')
            body.append(
                f'<text x="{px:.1f}" y="{y_stem_top - 2.2:.1f}" text-anchor="middle" '
                f'font-family="Helvetica,Arial,sans-serif" font-size="{max(7.6, font_size - 0.8):.1f}" font-weight="600" fill="{p_col}">{p_lbl}</text>'
            )

        # Intra-strip offset pointer arcs (FastLanes Figs. 6–7)
        for ptr in ptr_list:
            fi = max(0, min(n_seg - 1, int(ptr[0])))
            ti = max(0, min(n_seg - 1, int(ptr[1])))
            pside = str(ptr[2]) if len(ptr) > 2 else "top"
            plbl = str(ptr[3]) if len(ptr) > 3 else ""
            pdash = bool(ptr[4]) if len(ptr) > 4 else True
            pcol = str(ptr[5]) if (len(ptr) > 5 and ptr[5]) else P["blue_dk"]
            fx = seg_geom[fi][0] + seg_geom[fi][1] * 0.5
            tx = seg_geom[ti][0] + (seg_geom[ti][1] * 0.18 if ti > fi else seg_geom[ti][1] * 0.82)
            dash_attr = ' stroke-dasharray="3.2,2.0"' if pdash else ""
            if pside == "bottom":
                y_anc = bar_y + bar_h + (bot_tag_h if has_tags else 0.0)
                y_ctrl = min(h - 2.0, y_anc + 16.0)
                body.append(f'<circle cx="{fx:.1f}" cy="{y_anc:.1f}" r="2.1" fill="{pcol}" stroke="none"/>')
                body.append(f'<path d="M {fx:.1f} {y_anc:.1f} Q {(fx+tx)/2:.1f} {y_ctrl:.1f} {tx:.1f} {y_anc + 2.2:.1f}" fill="none" stroke="{pcol}" stroke-width="1.15"{dash_attr}/>')
                body.append(f'<polygon points="{tx:.1f},{y_anc:.1f} {tx - 2.5:.1f},{y_anc + 4.4:.1f} {tx + 2.5:.1f},{y_anc + 4.4:.1f}" fill="{pcol}"/>')
                if plbl:
                    body.append(
                        f'<text x="{(fx+tx)/2:.1f}" y="{min(h - 1.0, (y_anc + y_ctrl)/2 + 6.5):.1f}" text-anchor="middle" '
                        f'font-family="Helvetica,Arial,sans-serif" font-size="7.8" font-weight="600" fill="{pcol}">{plbl}</text>'
                    )
            else:
                y_anc = bar_y
                y_ctrl = max(2.0, y_anc - 17.0)
                body.append(f'<circle cx="{fx:.1f}" cy="{y_anc:.1f}" r="2.1" fill="{pcol}" stroke="none"/>')
                body.append(f'<path d="M {fx:.1f} {y_anc:.1f} Q {(fx+tx)/2:.1f} {y_ctrl:.1f} {tx:.1f} {y_anc - 2.2:.1f}" fill="none" stroke="{pcol}" stroke-width="1.15"{dash_attr}/>')
                body.append(f'<polygon points="{tx:.1f},{y_anc:.1f} {tx - 2.5:.1f},{y_anc - 4.4:.1f} {tx + 2.5:.1f},{y_anc - 4.4:.1f}" fill="{pcol}"/>')
                if plbl:
                    body.append(
                        f'<text x="{(fx+tx)/2:.1f}" y="{max(8.0, (y_anc + y_ctrl)/2 - 1.0):.1f}" text-anchor="middle" '
                        f'font-family="Helvetica,Arial,sans-serif" font-size="7.8" font-weight="600" fill="{pcol}">{plbl}</text>'
                    )

        return self.add_icon(x, y, w, h, svg_wrap(w, h, "".join(body)), cid=cid, parent=parent, role=role)

    def add_matrix_grid(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        rows: int = 4,
        cols: int = 8,
        cell_colors: Optional[Dict[Tuple[int, int], str]] = None,
        cut_after_col: Optional[int] = None,
        default_fill: str = PALETTE["white"],
        skipped_fill: str = PALETTE["slate_lt"],
        stroke: str = PALETTE["rule_dk"],
        gap: float = 2.0,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "miniature",
    ) -> str:
        """
        PDX / IBP / RaBitQ style 2D tile matrix (e.g., warp lanes x dims or bit-planes)
        with optional vertical early-exit cut line (`cut_after_col`).
        """
        cid = cid or self._next_id("mgrid")
        P = PALETTE
        cell_colors = cell_colors or {}
        extra_cut = 8.0 if cut_after_col is not None else 0.0
        cw = (w - 2.0 - gap * (cols - 1) - extra_cut) / max(1, cols)
        ch = (h - 2.0 - gap * (rows - 1)) / max(1, rows)
        body: List[str] = []
        for r in range(rows):
            for c in range(cols):
                shift = extra_cut if (cut_after_col is not None and c > cut_after_col) else 0.0
                cx = 1.0 + c * (cw + gap) + shift
                cy = 1.0 + r * (ch + gap)
                is_skip = (cut_after_col is not None and c > cut_after_col)
                fc = cell_colors.get((r, c), skipped_fill if is_skip else default_fill)
                sc = P["rule"] if is_skip else stroke
                dash = ' stroke-dasharray="2.5,2"' if is_skip else ""
                body.append(f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cw:.1f}" height="{ch:.1f}" rx="1.5" fill="{fc}" stroke="{sc}" stroke-width="0.95"{dash}/>')
        if cut_after_col is not None:
            cut_x = 1.0 + (cut_after_col + 1) * (cw + gap) - gap / 2.0 + extra_cut / 2.0
            body.append(f'<line x1="{cut_x:.1f}" y1="0" x2="{cut_x:.1f}" y2="{h:.1f}" stroke="{P["red"]}" stroke-width="1.4" stroke-dasharray="4,2.5"/>')
        return self.add_icon(x, y, w, h, svg_wrap(w, h, "".join(body)), cid=cid, parent=parent, role=role)

    def add_pill(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["slate_lt"],
        stroke: str = PALETTE["rule_dk"],
        stroke_width: float = 1.0,
        font_color: str = PALETTE["ink"],
        font_size: float = 8.8,
        bold: bool = False,
        role: str = "",
    ) -> str:
        """Subtle stadium-rounded tag or compact status node."""
        return self.add_rect(
            x, y, w, h, label=label, cid=cid or self._next_id("pill"), parent=parent,
            fill=fill, stroke=stroke, stroke_width=stroke_width, arc_size=50,
            font_color=font_color, font_size=font_size, bold=bold, role=role,
        )

    # --------------------------------------------------------------------------
    # 3. Core Clean Rectangle (Modules, Cells, Timelines)
    # --------------------------------------------------------------------------
    def add_rect(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.1,
        arc_size: int = 0,
        dashed: bool = False,
        hatch: str = "",
        font_color: str = PALETTE["ink"],
        font_size: float = 9.5,
        bold: bool = False,
        align: str = "center",
        valign: str = "middle",
        spacing: int = 2,
        role: str = "",
    ) -> str:
        cid = cid or self._next_id("rect")
        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"arcSize={arc_size}",
            *self._text_style_tokens(font_color, font_size, bold, align, valign, spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if hatch:
            st.extend(["fillStyle=hatch", f"hatchKind={hatch}"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    # --------------------------------------------------------------------------
    # 4. Physical / Semantic Shapes (Use Purposefully, Never as Polygon Clutter!)
    # --------------------------------------------------------------------------
    def add_cylinder(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["coral_lt"],
        top_fill: str = "",
        stroke: str = PALETTE["coral_dk"],
        stroke_width: float = 1.15,
        cap_height: float = 10.5,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """3D database / NVMe / cold storage cylinder (reserve strictly for persistent storage)."""
        cid = cid or self._next_id("cyl")
        tf = top_fill or PALETTE["coral_mid"] if fill == PALETTE["coral_lt"] else (top_fill or fill)
        st = [
            "shape=cylinder3",
            "boundedLbl=1",
            "backgroundOutline=1",
            f"size={cap_height:g}",
            f"fillColor={fill}",
            f"topFillColor={tf}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_cube(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        depth: float = 8.5,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["blue_mid"],
        stroke: str = PALETTE["blue_dk"],
        stroke_width: float = 1.15,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """3D isometric tensor / KV volume slab (reserve strictly for multi-dimensional tensors)."""
        cid = cid or self._next_id("cube")
        st = [
            "shape=cube",
            "boundedLbl=1",
            "backgroundOutline=1",
            "darkOpacity=0.05",
            "darkOpacity2=0.11",
            f"size={depth:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_document(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        fold: float = 10.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["stone_lt"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.1,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """Folded-corner document / raw log / catalog manifest (`shape=note`)."""
        cid = cid or self._next_id("doc")
        st = [
            "shape=note",
            "backgroundOutline=1",
            "darkOpacity=0.06",
            f"size={fold:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_stacked_cards(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        layers: int = 3,
        offset: float = 4.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["blue_lt"],
        back_fill: str = PALETTE["white"],
        stroke: str = PALETTE["blue_dk"],
        stroke_width: float = 1.1,
        arc_size: int = 6,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """Offset stacked deck (`× L` layers or `× N` shards). Fits cleanly within `(x, y, w, h)`."""
        cid = cid or self._next_id("stack")
        layers = max(2, min(4, int(layers)))
        dx = offset * (layers - 1)
        fw, fh = max(12.0, w - dx), max(12.0, h - dx)
        for k in range(layers - 1, 0, -1):
            bx = x + k * offset
            by = y + (layers - 1 - k) * offset
            self.add_rect(
                bx, by, fw, fh, label="", cid=f"{cid}_bg{k}", parent=parent,
                fill=back_fill, stroke=stroke, stroke_width=max(0.9, stroke_width - 0.15),
                arc_size=arc_size, role="decor",
            )
        front_st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            "semanticKind=stacked",
            f"stackDx={dx:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"arcSize={arc_size}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if role:
            front_st.append(f"role={role}")
        return self._emit_vertex(cid, label, front_st, x, y + dx, fw, fh, parent)

    def add_stacked_module(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        layers: int = 3,
        dx: float = 5.0,
        dy: float = -4.0,
        fill: str = PALETTE["white"],
        stroke: str = "#1F2937",
        back_fills: Optional[Sequence[str]] = None,
        stroke_width: float = 0.85,
        arc_size: int = 0,
        icon: Optional[str] = None,
        icon_accent: str = "slate",
        icon_size: float = 16.0,
        font_color: str = "#111111",
        font_size: float = 9.4,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v14 Native Stacked Geometric Module (Law 14 — Multi-Head / Multi-Page / Multi-Layer):
        Renders 2–4 offset stacked layers strictly within `(x, y, w, h)` with progressively
        faded same-hue rear layers (zero hue clutter!) and a focal foreground layer with
        optional inline duotone icon. The native layers belong to the invisible
        group `<cid>_group`; the returned ID remains the foreground layer so existing
        edges and callers retain their anchors and absolute geometry.
        """
        def _tint_white(hx: str, blend: float) -> str:
            hstr = (hx or "").strip()
            if len(hstr) == 7 and hstr.startswith("#"):
                try:
                    r = int(hstr[1:3], 16)
                    g = int(hstr[3:5], 16)
                    b = int(hstr[5:7], 16)
                    nr = int(round(r + (255 - r) * blend))
                    ng = int(round(g + (255 - g) * blend))
                    nb = int(round(b + (255 - b) * blend))
                    return f"#{nr:02X}{ng:02X}{nb:02X}"
                except ValueError:
                    pass
            return PALETTE["white"]

        cid = cid or self._next_id("stkmod")
        layers = max(2, min(4, int(layers)))
        span_x = abs(dx) * (layers - 1)
        span_y = abs(dy) * (layers - 1)
        fw = max(18.0, w - span_x)
        fh = max(16.0, h - span_y)
        fx = x if dx >= 0.0 else (x + span_x)
        fy = (y + span_y) if dy < 0.0 else y

        # A standard Draw.io group has no visible frame. Keep the foreground ID
        # and put only its coordinates (and those of the rear layers) into group space.
        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, fw + span_x, fh + span_y, parent,
        )
        self.cells[-1].set("connectable", "0")

        default_blends = (0.42, 0.68, 0.84)
        for k in range(layers - 1, 0, -1):
            bx = fx + k * dx
            by = fy + k * dy
            if back_fills and (k - 1) < len(back_fills):
                bf = back_fills[k - 1]
            else:
                bf = _tint_white(fill, default_blends[min(k - 1, len(default_blends) - 1)])
            bg_st = [
                "rounded=1" if arc_size > 0 else "rounded=0",
                f"fillColor={bf}",
                f"strokeColor={stroke}",
                f"strokeWidth={max(0.85, stroke_width - 0.25):g}",
                f"arcSize={arc_size}",
                "role=decor",
                "stackBg=1",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_bg{k}", "", bg_st, bx - x, by - y, fw, fh, group_id)

        lpad = (icon_size + 10.0) if icon else 0.0
        front_st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            "semanticKind=stacked_module",
            f"stackDx={span_x if dx > 0 else 0.0:g}",
            f"stackDy={span_y if dy < 0 else 0.0:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"arcSize={arc_size}",
            *self._text_style_tokens(
                font_color, font_size, bold, "left" if icon else "center", "middle", spacing
            ),
        ]
        if lpad > 0.0:
            front_st.append(f"textLeftPad={lpad:.1f}")
        if role:
            front_st.append(f"role={role}")
        self._emit_vertex(cid, label, front_st, fx - x, fy - y, fw, fh, group_id)
        if icon:
            iy = max(2.0, (fh - icon_size) / 2.0)
            self.add_icon(
                6.0, iy, icon_size, icon_size, icon, accent=icon_accent,
                cid=f"{cid}_ico", parent=cid, role="decor",
            )
        return cid

    def add_trapezoid(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        direction: str = "right",
        inset: float = 10.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["amber_lt"],
        stroke: str = PALETTE["amber_dk"],
        stroke_width: float = 1.15,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 4,
        role: str = "",
    ) -> str:
        """Funnel trapezoid (use SPARINGLY — only for genuine fan-in/fan-out narrowing/widening)."""
        cid = cid or self._next_id("trap")
        drawio_dir = {"right": "south", "left": "north", "down": "west", "up": "east"}.get(direction, "south")
        st = [
            "shape=trapezoid",
            "perimeter=trapezoidPerimeter",
            "fixedSize=1",
            f"size={inset:g}",
            f"direction={drawio_dir}",
            f"trapDir={direction}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_hexagon(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        inset: float = 11.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["teal_lt"],
        stroke: str = PALETTE["teal_dk"],
        stroke_width: float = 1.15,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """Hexagonal policy/router node (use SPARINGLY to avoid polygon-circus clutter)."""
        cid = cid or self._next_id("hex")
        st = [
            "shape=hexagon",
            "perimeter=hexagonPerimeter2",
            "fixedSize=1",
            f"size={inset:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_diamond(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["amber_lt"],
        stroke: str = PALETTE["amber_dk"],
        stroke_width: float = 1.15,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 8.8,
        bold: bool = True,
        spacing: int = 2,
        role: str = "",
    ) -> str:
        """Diamond decision branch (use SPARINGLY — only for genuine binary branch gates)."""
        cid = cid or self._next_id("dia")
        st = [
            "rhombus",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_parallelogram(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        skew: float = 10.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["blue_lt"],
        stroke: str = PALETTE["blue"],
        stroke_width: float = 1.15,
        dashed: bool = False,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        spacing: int = 3,
        role: str = "",
    ) -> str:
        """Slanted parallelogram (use SPARINGLY — prefer clean styled arrows + inline labels)."""
        cid = cid or self._next_id("para")
        st = [
            "shape=parallelogram",
            "perimeter=parallelogramPerimeter",
            "fixedSize=1",
            f"size={skew:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", spacing),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_operator_node(
        self,
        cx: float,
        cy: float,
        symbol: str = "⊕",
        r: float = 10.0,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.25,
        font_color: str = PALETTE["ink"],
        font_size: float = 11.5,
        role: str = "",
    ) -> str:
        """Compact inline operator circle (`⊕`, `⊗`, `∩`, `∑`) placed directly on wires."""
        cid = cid or self._next_id("op")
        st = [
            "ellipse",
            "aspect=fixed",
            "semanticKind=operator",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, True, "center", "middle", 0),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, symbol, st, cx - r, cy - r, 2 * r, 2 * r, parent)

    def add_icon_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str = "",
        icon: str = "gpu",
        icon_accent: Optional[str] = None,
        icon_size: float = 22.0,
        icon_well: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.15,
        arc_size: int = 6,
        title_color: str = PALETTE["ink"],
        subtitle_color: str = PALETTE["ink_sub"],
        title_size: float = 9.1,
        subtitle_size: float = 8.0,
        dashed: bool = False,
        role: str = "",
    ) -> str:
        """
        v6 Icon-Enhanced Module Card: crisp Morandi duotone icon neatly anchored inside the
        left edge of a clean thin-bordered module box (1 logical actor, zero perched clutter).
        Edges connect directly to the returned `cid`, and dragging the card in Draw.io moves
        both the icon well and icon together.
        """
        cid = cid or self._next_id("icard")
        well_pad = 7.0
        well_sz = icon_size + 6.0 if icon_well else icon_size
        left_pad = well_pad + well_sz + 5.0
        lbl = f"<b style='color:{title_color};'>{title}</b>"
        if subtitle:
            lbl += f"<br/><span style='font-size:{subtitle_size:g}px;color:{subtitle_color};'>{subtitle}</span>"
        st = [
            "rounded=1" if arc_size > 0 else "rounded=0",
            "semanticKind=icon_card",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"arcSize={arc_size}",
            f"textLeftPad={left_pad:g}",
            f"spacingLeft={left_pad:g}",
            *self._text_style_tokens(title_color, title_size, False, "left", "middle", 3),
        ]
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, lbl, st, x, y, w, h, parent)

        wy = max(2.0, (h - well_sz) / 2.0)
        if icon_well:
            well_fill = PALETTE["white"] if fill != PALETTE["white"] else PALETTE["stone_lt"]
            self.add_rect(
                well_pad, wy, well_sz, well_sz, label="", cid=f"{cid}_well", parent=cid,
                fill=well_fill, stroke=PALETTE["rule"], stroke_width=0.75, arc_size=18, role="decor",
            )
            ix = well_pad + (well_sz - icon_size) / 2.0
            iy = wy + (well_sz - icon_size) / 2.0
        else:
            ix, iy = well_pad, max(2.0, (h - icon_size) / 2.0)
        self.add_icon(ix, iy, icon_size, icon_size, icon, accent=icon_accent, cid=f"{cid}_ico", parent=cid, role="decor")
        return cid

    def add_actor_node(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        icon: str = "user",
        icon_accent: Optional[str] = None,
        icon_size: float = 28.0,
        cid: Optional[str] = None,
        parent: str = "1",
        font_color: str = PALETTE["ink"],
        font_size: float = 8.8,
        bold: bool = True,
        role: str = "",
    ) -> str:
        """
        Borderless External Actor Node (PolarKV / Narwhal / RetroInfer style):
        crisp 26-32px Morandi duotone icon above a compact 1-2 line label, with an invisible
        anchor box (`cid`) so edges attach cleanly to all four sides without extra borders.
        """
        cid = cid or self._next_id("actor")
        st = [
            "rounded=1",
            "semanticKind=actor_node",
            "fillColor=none",
            "strokeColor=none",
            f"textTopPad={icon_size + 4.0:g}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "top", 1),
        ]
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, label, st, x, y, w, h, parent)
        ix = max(0.0, (w - icon_size) / 2.0)
        self.add_icon(ix, 2.0, icon_size, icon_size, icon, accent=icon_accent, cid=f"{cid}_ico", parent=cid, role="decor")
        return cid

    def add_accent_callout(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        cid: Optional[str] = None,
        parent: str = "1",
        accent_color: str = PALETTE["blue"],
        fill: str = PALETTE["stone_lt"],
        bar_width: float = 3.0,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.2,
        bold: bool = False,
        align: str = "left",
        valign: str = "middle",
        spacing: int = 8,
        icon: Optional[str] = None,
        icon_accent: Optional[str] = None,
        icon_size: float = 20.0,
        role: str = "",
    ) -> str:
        """Borderless left-accent-stripe summary callout with optional inline Morandi icon."""
        cid = cid or self._next_id("callout")
        eff_spacing = min(spacing, 4) if icon else spacing
        st = [
            "shape=accentCallout",
            f"accentColor={accent_color}",
            f"barWidth={bar_width:g}",
            f"fillColor={fill}",
            "strokeColor=none",
            *self._text_style_tokens(font_color, font_size, bold, align, valign, eff_spacing),
        ]
        if icon:
            lpad = icon_size + 6.0
            st.append(f"textLeftPad={lpad:g}")
            st.append(f"spacingLeft={lpad:g}")
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, label, st, x, y, w, h, parent)
        if icon:
            self.add_icon(
                bar_width + 6.0, max(2.0, (h - icon_size) / 2.0), icon_size, icon_size,
                icon, accent=icon_accent, cid=f"{cid}_ico", parent=cid, role="decor",
            )
        return cid

    def add_hardware_rail(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        icon: str,
        title: str,
        subtitle: str = "",
        accent_color: str = PALETTE["rule_dk"],
        title_color: Optional[str] = None,
        icon_accent: Optional[str] = None,
        cid: Optional[str] = None,
        parent: str = "1",
        icon_size: float = 26.0,
    ) -> str:
        """Borderless left-rail hardware tier header (icon + calm charcoal label + thin rule)."""
        cid = cid or self._next_id("rail")
        ix = x + (w - 4.0 - icon_size) / 2.0
        txt_h = 30.0 if subtitle else 16.0
        total_h = icon_size + 3.0 + txt_h
        iy = y + max(2.0, (h - total_h) / 2.0)
        self.add_icon(ix, iy, icon_size, icon_size, icon, accent=icon_accent, cid=f"{cid}_ico", parent=parent, role="decor")
        lbl = f"<b>{title}</b>" + (f"<br/><span style='font-size:8.2px;color:{PALETTE['ink_sub']};'>{subtitle}</span>" if subtitle else "")
        tcol = title_color if title_color is not None else PALETTE["ink"]
        self.add_text(
            x, iy + icon_size + 2.0, w - 5.0, txt_h + 4.0, lbl,
            cid=f"{cid}_lbl", parent=parent, font_color=tcol, font_size=9.2, align="center", valign="top",
        )
        self.add_rect(
            x + w - 3.0, y + 4.0, 2.2, max(10.0, h - 8.0), label="",
            cid=f"{cid}_bar", parent=parent, fill=accent_color, stroke="none", arc_size=50, role="decor",
        )
        return f"{cid}_lbl"

    def add_vector_strip(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        count: int = 6,
        kind: str = "beads",
        active_indices: Sequence[int] = (0, 1, 2),
        ellipsis_at: Optional[int] = 4,
        labels: Optional[Sequence[str]] = None,
        fill_active: str = PALETTE["blue_mid"],
        stroke_active: str = PALETTE["blue_dk"],
        fill_idle: str = PALETTE["white"],
        stroke_idle: str = PALETTE["rule_dk"],
        frame_stroke: str = PALETTE["stroke"],
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """Vector bead strip (`[ ○ ○ ○ ... ○ ]`) or segmented cell strip."""
        cid = cid or self._next_id("vstrip")
        P = PALETTE
        act = set(active_indices)
        body: List[str] = []
        if kind == "beads":
            pad_x, pad_y = 5.0, 2.0
            body.append(
                f'<rect x="1" y="{pad_y:g}" width="{w - 2:g}" height="{h - 2*pad_y:g}" '
                f'rx="{(h - 2*pad_y)/2.0:.1f}" fill="{P["white"]}" stroke="{frame_stroke}" stroke-width="1.05"/>'
            )
            step = (w - 2 * pad_x) / max(1, count)
            r = min((h - 2 * pad_y) * 0.34, step * 0.38)
            cy = h / 2.0
            for i in range(count):
                cx = pad_x + (i + 0.5) * step
                if ellipsis_at is not None and i == ellipsis_at:
                    for dx in (-3.2, 0.0, 3.2):
                        body.append(f'<circle cx="{cx + dx:.1f}" cy="{cy:.1f}" r="1.0" fill="{P["ink_mut"]}"/>')
                else:
                    fa = fill_active if i in act else fill_idle
                    sa = stroke_active if i in act else stroke_idle
                    body.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fa}" stroke="{sa}" stroke-width="1.05"/>')
                    if labels and i < len(labels) and labels[i]:
                        body.append(
                            f'<text x="{cx:.1f}" y="{cy + 3.0:.1f}" text-anchor="middle" '
                            f'font-family="Helvetica,Arial,sans-serif" font-size="8.0" font-weight="700" fill="{P["ink"]}">{labels[i]}</text>'
                        )
        else:
            cw = (w - 2.0) / max(1, count)
            for i in range(count):
                cx0 = 1.0 + i * cw
                fa = fill_active if i in act else fill_idle
                sa = stroke_active if i in act else frame_stroke
                body.append(f'<rect x="{cx0:.1f}" y="1.5" width="{cw:.1f}" height="{h - 3.0:.1f}" fill="{fa}" stroke="{sa}" stroke-width="1.0"/>')
                txt = "…" if (ellipsis_at is not None and i == ellipsis_at) else (labels[i] if labels and i < len(labels) else "")
                if txt:
                    body.append(
                        f'<text x="{cx0 + cw/2:.1f}" y="{h/2 + 3.1:.1f}" text-anchor="middle" '
                        f'font-family="Helvetica,Arial,sans-serif" font-size="8.4" font-weight="600" fill="{P["ink"]}">{txt}</text>'
                    )
        return self.add_icon(x, y, w, h, svg_wrap(w, h, "".join(body)), cid=cid, parent=parent, role=role or "miniature")

    def add_graph_mini(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        nodes: Optional[Sequence[Tuple[float, float, str]]] = None,
        edges: Optional[Sequence[Tuple[int, int, bool]]] = None,
        node_r: float = 4.8,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """Miniature proximity graph / DAG / tree topology rendered as pure-vector SVG."""
        cid = cid or self._next_id("graph")
        P = PALETTE
        if nodes is None:
            # v12 strict 2-Hue default (steel-blue tonal ramp + single coral focus + neutral)
            nodes = [
                (0.14, 0.50, P["blue_ln"]),
                (0.38, 0.22, P["blue_mid"]),
                (0.42, 0.78, P["blue_lt"]),
                (0.68, 0.30, P["coral_mid"]),
                (0.66, 0.76, P["slate_bg"]),
                (0.88, 0.50, P["blue_mid"]),
            ]
        if edges is None:
            edges = [
                (0, 1, False), (0, 2, False), (1, 2, False), (1, 3, False),
                (2, 4, False), (3, 4, False), (3, 5, False), (4, 5, False),
                (0, 5, True),
            ]
        px = [max(node_r + 2, min(w - node_r - 2, nx * w)) for nx, _, _ in nodes]
        py = [max(node_r + 2, min(h - node_r - 2, ny * h)) for _, ny, _ in nodes]
        body: List[str] = []
        for u, v, is_hi in edges:
            if is_hi:
                mx, my = (px[u] + px[v]) / 2.0, min(py[u], py[v]) - min(14.0, h * 0.25)
                body.append(
                    f'<path d="M {px[u]:.1f} {py[u]:.1f} Q {mx:.1f} {max(2.0, my):.1f} {px[v]:.1f} {py[v]:.1f}" '
                    f'stroke="{P["coral"]}" stroke-width="1.25" stroke-dasharray="3.5 2"/>'
                )
            else:
                body.append(
                    f'<line x1="{px[u]:.1f}" y1="{py[u]:.1f}" x2="{px[v]:.1f}" y2="{py[v]:.1f}" '
                    f'stroke="{P["ink_mut"]}" stroke-width="1.1"/>'
                )
        for i, (_, _, col) in enumerate(nodes):
            body.append(
                f'<circle cx="{px[i]:.1f}" cy="{py[i]:.1f}" r="{node_r:.1f}" '
                f'fill="{col}" stroke="{P["stroke"]}" stroke-width="1.15"/>'
            )
        return self.add_icon(x, y, w, h, svg_wrap(w, h, "".join(body)), cid=cid, parent=parent, role=role or "miniature")

    # --------------------------------------------------------------------------
    # 5. Text, Ellipses, Step Badges, Icons, Braces, Dividers & Edges
    # --------------------------------------------------------------------------
    def add_text(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        cid: Optional[str] = None,
        parent: str = "1",
        font_color: str = PALETTE["ink"],
        font_size: float = 9.5,
        bold: bool = False,
        align: str = "center",
        valign: str = "middle",
        fill: str = "none",
        role: str = "",
    ) -> str:
        cid = cid or self._next_id("txt")
        st = [
            "text",
            f"fillColor={fill}",
            "strokeColor=none",
            *self._text_style_tokens(font_color, font_size, bold, align, valign, 1),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_ellipse(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        fill: str = PALETTE["white"],
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.15,
        font_color: str = PALETTE["ink"],
        font_size: float = 9.5,
        bold: bool = True,
        role: str = "",
    ) -> str:
        cid = cid or self._next_id("ell")
        st = [
            "ellipse",
            "aspect=fixed",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 1),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, label, st, x, y, w, h, parent)

    def add_step_badge(
        self,
        cx: float,
        cy: float,
        num: str,
        r: float = 8.5,
        fill: str = PALETTE["badge"],
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """Muted charcoal numbered step circle rendered on top layer."""
        return self.add_ellipse(
            cx - r, cy - r, 2 * r, 2 * r, label=num, cid=cid, parent=parent,
            fill=fill, stroke=PALETTE["white"], stroke_width=1.1,
            font_color=PALETTE["white"], font_size=9.0, bold=True, role="badge",
        )

    def add_icon(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        icon_name_or_svg: str,
        accent: Optional[str] = None,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        cid = cid or self._next_id("ico")
        svg_str = resolve_icon_svg(icon_name_or_svg, accent=accent)
        uri = svg_to_drawio_uri(svg_str)
        st = ["shape=image", "imageAspect=1", "aspect=fixed", "shadow=0", f"image={uri}"]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, "", st, x, y, w, h, parent)

    def add_asset_image(
        self,
        cell_id: Optional[str],
        x: float,
        y: float,
        w: float,
        h: float,
        image_uri_or_path: Union[str, Path],
        *,
        role: str = "symbolic_illustration",
        source: str = "",
        author: str = "",
        license: str = "",
        provenance: str = "curated",
        asset_format: str = "",
        target_dpi: float = 300,
        semantic_check: str = "",
        parent: str = "1",
        style_extra: str = "",
    ) -> str:
        """
        v20 Controlled Asset Embedding (`hybrid_publication` | `vector_only`):
          - Supports SVG data URIs/files AND controlled PNG/JPEG raster assets, auto-encoding
            local file paths to `data:image/png;base64,...` or `data:image/jpeg;base64,...` and
            computing effective print DPI from PNG/JPEG headers in pure Python stdlib.
          - Hard scientific boundary: rejects `role == "empirical_evidence"` with `provenance == "generated"`.
          - Rejects raster assets (PNG/JPEG or SVG containing `<image>`) when `self.asset_policy == "vector_only"`.
          - Records asset metadata in `self.asset_manifest` and serializes `asset_role`,
            `asset_provenance`, and `editable_granularity` attributes on `<mxCell>`.
        """
        cid = cell_id or self._next_id("asset")
        role_str = str(role or "").strip()
        prov_str = str(provenance or "").strip()
        role_low = role_str.lower()
        prov_low = prov_str.lower()

        if role_low == "empirical_evidence" and prov_low in GENERATED_PROVENANCE_VALUES:
            raise ValueError(
                f"Scientific integrity violation on asset '{cid}': role='empirical_evidence' "
                f"(e.g. Grad-CAM, microscopy, real samples) must NEVER use provenance={provenance!r}!"
            )

        info = _decode_and_inspect_image_asset(
            image_uri_or_path, w, h, asset_format_hint=asset_format, allow_file_path=True,
        )
        is_raster = bool(info["is_raster"])
        if is_raster and role_low in STRUCTURAL_VECTOR_ONLY_ROLES:
            raise ValueError(
                f"Asset '{cid}': role={role!r} must use native editable Draw.io vector cells, not raster images."
            )
        if self.asset_policy == "vector_only" and is_raster:
            raise ValueError(
                f"asset_policy='vector_only' forbids raster asset ({info['asset_format']}) on cell '{cid}'"
            )

        granularity = str(info["editable_granularity"])
        eff_dpi = info["effective_dpi"]
        tgt_dpi = float(target_dpi)
        low_dpi = bool(eff_dpi is not None and eff_dpi < tgt_dpi)

        st = [
            "shape=image",
            "imageAspect=1",
            "aspect=fixed",
            "shadow=0",
            f"image={info['uri']}",
            f"editableGranularity={granularity}",
        ]
        if role_str:
            st.append(f"role={role_str}")
            st.append(f"assetRole={role_str}")
        if prov_str:
            st.append(f"assetProvenance={prov_str}")
        if style_extra:
            for extra_tok in str(style_extra).split(";"):
                extra_tok = extra_tok.strip()
                if extra_tok:
                    st.append(extra_tok)

        self._emit_vertex(cid, "", st, x, y, w, h, parent)
        cell = self.cells[-1]
        if role_str:
            cell.set("asset_role", role_str)
        if prov_str:
            cell.set("asset_provenance", prov_str)
        cell.set("editable_granularity", granularity)
        cell.set("asset_format", str(info["asset_format"]))
        cell.set("target_dpi", f"{tgt_dpi:g}")
        if eff_dpi is not None:
            cell.set("effective_dpi", f"{eff_dpi:g}")
        if source:
            cell.set("asset_source", str(source))
        if author:
            cell.set("asset_author", str(author))
        if license:
            cell.set("asset_license", str(license))
        if semantic_check:
            cell.set("semantic_check", str(semantic_check))

        self.asset_manifest.append({
            "cell_id": cid,
            "role": role_str,
            "source": str(source),
            "author": str(author),
            "license": str(license),
            "provenance": prov_str,
            "asset_format": str(info["asset_format"]),
            "is_raster": is_raster,
            "editable_granularity": granularity,
            "pixel_width": info["pixel_width"],
            "pixel_height": info["pixel_height"],
            "effective_dpi": eff_dpi,
            "target_dpi": tgt_dpi,
            "low_dpi": low_dpi,
            "semantic_check": str(semantic_check),
            "bbox": (float(x), float(y), float(w), float(h)),
        })
        return cid

    def add_curly_brace(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        direction: str = "down",
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.1,
        label: str = "",
        label_w: float = 0.0,
        label_h: float = 0.0,
        label_gap: float = 3.0,
        label_font_size: float = 9.0,
        label_color: Optional[str] = None,
        label_bold: bool = False,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v11 4-Direction Pure-Vector Curly Brace (`direction="down"|"up"|"left"|"right"`)
        with optional attached `label` (Mooncake Fig. 1, Sarathi-Serve Fig. 7, Splitwise Fig. 11).
        """
        cid = cid or self._next_id("brace")
        st = [
            "shape=curlyBracket",
            "fillColor=none",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"braceDir={direction}",
            "role=decor",
        ]
        self._emit_vertex(cid, "", st, x, y, w, h, parent)
        if label:
            ew, eh, _, _, _ = estimate_html_text_metrics(label, label_font_size)
            lw = float(label_w) if label_w > 0 else max(30.0, ew + 10.0)
            lh = float(label_h) if label_h > 0 else max(15.0, eh + 4.0)
            lcol = label_color or stroke
            if direction == "right":
                lx, ly, al, va = x + w + label_gap, y + (h - lh) / 2.0, "left", "middle"
            elif direction == "left":
                lx, ly, al, va = x - label_gap - lw, y + (h - lh) / 2.0, "right", "middle"
            elif direction == "up":
                lx, ly, al, va = x + (w - lw) / 2.0, y - label_gap - lh, "center", "bottom"
            else:  # "down"
                lx, ly, al, va = x + (w - lw) / 2.0, y + h + label_gap, "center", "top"
            self.add_text(
                lx, ly, lw, lh, label, cid=f"{cid}_lbl", parent=parent,
                font_color=lcol, font_size=label_font_size, bold=label_bold,
                align=al, valign=va, role="decor",
            )
        return cid

    def add_divider(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        stroke: str = PALETTE["rule_dk"],
        stroke_width: float = 1.1,
        dashed: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        return self.add_free_edge(
            (x0, y0), (x1, y1), stroke=stroke, stroke_width=stroke_width,
            dashed=dashed, end_arrow="none", rounded=False, role="divider",
            cid=cid, parent=parent,
        )

    def add_divider_line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        dashed: bool = False,
        color: str = PALETTE["rule_dk"],
        stroke_width: float = 1.0,
        label: str = "",
        label_color: Optional[str] = None,
        label_size: float = 8.4,
        label_bg: str = "none",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v14 Minimalist Divider Line (Law 13):
        Clean thin separator dividing adjacent compact modules without wrapping both
        sides in redundant framed boxes. Supports an optional centered inline label
        (pass `label_bg='#F5F6F8'` or `'#FFFFFF'` to mask the divider cleanly behind text).
        """
        cid = cid or self._next_id("divline")
        self.add_free_edge(
            (x1, y1), (x2, y2), stroke=color, stroke_width=stroke_width,
            dashed=dashed, end_arrow="none", rounded=False, role="divider",
            cid=cid, parent=parent,
        )
        if label:
            mx, my = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
            lw = max(36.0, len(label) * label_size * 0.58 + 10.0)
            lh = label_size + 5.0
            if label_bg and label_bg != "none":
                self.add_rect(
                    mx - lw / 2.0, my - lh / 2.0, lw, lh, label,
                    cid=f"{cid}_lbl", parent=parent, fill=label_bg, stroke="none",
                    stroke_width=0.0, arc_size=0, font_color=label_color or PALETTE["ink_sub"],
                    font_size=label_size, bold=False, role="decor",
                )
            else:
                self.add_text(
                    mx - lw / 2.0, my - lh / 2.0, lw, lh, label,
                    cid=f"{cid}_lbl", parent=parent,
                    font_color=label_color or PALETTE["ink_sub"],
                    font_size=label_size, bold=False, align="center", valign="middle",
                    role="decor",
                )
        return cid

    def add_edge(
        self,
        source: str,
        target: str,
        exit_xy: Tuple[float, float] = (1.0, 0.5),
        entry_xy: Tuple[float, float] = (0.0, 0.5),
        waypoints: Optional[Sequence[Tuple[float, float]]] = None,
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.35,
        dashed: bool = False,
        end_arrow: str = "block",
        start_arrow: str = "none",
        orthogonal: bool = False,
        curved: bool = False,
        rounded: bool = True,
        edge_label: str = "",
        label_pos: float = 0.5,
        label_offset: Tuple[float, float] = (0.0, -9.0),
        label_bg: Optional[str] = None,
        label_font_size: float = 8.8,
        label_italic: bool = False,
        label_color: Optional[str] = None,
        curve_bulge: float = 18.0,
        end_size: Optional[float] = None,
        role: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        edge_semantics: str = "",
    ) -> str:
        cid = cid or self._next_id("edge")
        sem_norm = _validate_edge_semantics(edge_semantics)
        st = [
            "edgeStyle=orthogonalEdgeStyle" if (orthogonal and not curved) else "edgeStyle=none",
            "curved=1" if curved else ("rounded=1" if rounded else "rounded=0"),
            "html=1",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"endArrow={end_arrow}",
            f"endFill={1 if end_arrow != 'none' else 0}",
            f"startArrow={start_arrow}",
            f"startFill={1 if start_arrow != 'none' else 0}",
            f"exitX={exit_xy[0]:g}",
            f"exitY={exit_xy[1]:g}",
            "exitDx=0",
            "exitDy=0",
            f"entryX={entry_xy[0]:g}",
            f"entryY={entry_xy[1]:g}",
            "entryDx=0",
            "entryDy=0",
        ]
        if end_size is not None:
            st.append(f"endSize={end_size:g}")
        if curved:
            st.extend(["rounded=0", f"curveBulge={curve_bulge:g}"])
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if edge_label:
            st.extend([
                "fontFamily=Helvetica",
                f"fontSize={label_font_size:g}",
                f"fontColor={label_color or PALETTE['ink']}",
                f"fontStyle={2 if label_italic else 0}",
                f"labelBackgroundColor={label_bg or 'none'}",
                f"labelPos={label_pos:g}",
                f"labelOffX={label_offset[0]:g}",
                f"labelOffY={label_offset[1]:g}",
            ])
        if role:
            st.append(f"role={role}")
        if sem_norm:
            st.append(f"edgeSemantics={sem_norm}")
        cell_attrs: Dict[str, str] = {
            "id": cid,
            "value": edge_label,
            "style": ";".join(st) + ";",
            "edge": "1",
            "parent": parent,
            "source": source,
            "target": target,
        }
        if sem_norm:
            cell_attrs["data-edge-semantics"] = sem_norm
        cell = ET.Element("mxCell", cell_attrs)
        geom = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
        if waypoints:
            arr = ET.SubElement(geom, "Array", {"as": "points"})
            for wx, wy in waypoints:
                ET.SubElement(arr, "mxPoint", {"x": f"{wx:g}", "y": f"{wy:g}"})
        self.cells.append(cell)
        return cid

    def add_free_edge(
        self,
        p0: Tuple[float, float],
        p1: Tuple[float, float],
        waypoints: Optional[Sequence[Tuple[float, float]]] = None,
        stroke: str = PALETTE["stroke"],
        stroke_width: float = 1.35,
        dashed: bool = False,
        end_arrow: str = "block",
        start_arrow: str = "none",
        curved: bool = False,
        rounded: bool = True,
        edge_label: str = "",
        label_pos: float = 0.5,
        label_offset: Tuple[float, float] = (0.0, -9.0),
        label_bg: Optional[str] = None,
        label_font_size: float = 8.8,
        label_italic: bool = False,
        label_color: Optional[str] = None,
        curve_bulge: float = 18.0,
        role: str = "",
        cid: Optional[str] = None,
        parent: str = "1",
        edge_semantics: str = "",
    ) -> str:
        cid = cid or self._next_id("fedge")
        sem_norm = _validate_edge_semantics(edge_semantics)
        st = [
            "edgeStyle=none",
            "curved=1" if curved else ("rounded=1" if rounded else "rounded=0"),
            "html=1",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width}",
            f"endArrow={end_arrow}",
            f"endFill={1 if end_arrow != 'none' else 0}",
            f"startArrow={start_arrow}",
            f"startFill={1 if start_arrow != 'none' else 0}",
        ]
        if curved:
            st.extend(["rounded=0", f"curveBulge={curve_bulge:g}"])
        if dashed:
            st.extend(["dashed=1", "dashPattern=5 3"])
        if edge_label:
            st.extend([
                "fontFamily=Helvetica",
                f"fontSize={label_font_size:g}",
                f"fontColor={label_color or PALETTE['ink']}",
                f"fontStyle={2 if label_italic else 0}",
                f"labelBackgroundColor={label_bg or 'none'}",
                f"labelPos={label_pos:g}",
                f"labelOffX={label_offset[0]:g}",
                f"labelOffY={label_offset[1]:g}",
            ])
        if role:
            st.append(f"role={role}")
        if sem_norm:
            st.append(f"edgeSemantics={sem_norm}")
        fcell_attrs: Dict[str, str] = {
            "id": cid,
            "value": edge_label,
            "style": ";".join(st) + ";",
            "edge": "1",
            "parent": parent,
        }
        if sem_norm:
            fcell_attrs["data-edge-semantics"] = sem_norm
        cell = ET.Element("mxCell", fcell_attrs)
        geom = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
        ET.SubElement(geom, "mxPoint", {"x": f"{p0[0]:g}", "y": f"{p0[1]:g}", "as": "sourcePoint"})
        ET.SubElement(geom, "mxPoint", {"x": f"{p1[0]:g}", "y": f"{p1[1]:g}", "as": "targetPoint"})
        if waypoints:
            arr = ET.SubElement(geom, "Array", {"as": "points"})
            for wx, wy in waypoints:
                ET.SubElement(arr, "mxPoint", {"x": f"{wx:g}", "y": f"{wy:g}"})
        self.cells.append(cell)
        return cid

    # --------------------------------------------------------------------------
    # 6. v17 AI Architecture, Cognitive Schematic & Colorbar Primitives (信·达·雅)
    # --------------------------------------------------------------------------
    def add_math_op_node(
        self,
        x: float,
        y: float,
        symbol: str = "+",
        size: float = 20,
        stroke: str = "#1F2937",
        fill: str = "#FFFFFF",
        font_size: float = 11.0,
        label_below: Optional[str] = None,
        *,
        w: Optional[float] = None,
        h: Optional[float] = None,
        stroke_width: float = 0.90,
        font_color: str = "#111111",
        bold: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v17 Native Residual / Transformer Math Junction (`"+"`, `"×"`, `"⊕"`, `"⊗"`, `"Concat"`, `"Norm"`):
        Single/2-glyph algebraic symbols render as crisp native `ellipse` circles (`size × size`);
        word operators (`"Concat"`, `"Norm"`, `"Add & Norm"`) auto-size to a sharp micro-rounded
        academic print block (`arcSize=3`) so text never scrapes borders. Returns operator `cid`.
        """
        cid = cid or self._next_id("mop")
        plain = _decode_html_entities(re.sub(r"<[^>]+>", "", symbol or "")).strip()
        is_circle = len(plain) <= 2 and w is None
        if is_circle:
            box_w = float(size)
            box_h = float(h if h is not None else size)
            st = [
                "ellipse",
                "aspect=fixed",
                "semanticKind=operator_node",
                f"fillColor={fill}",
                f"strokeColor={stroke}",
                f"strokeWidth={stroke_width:g}",
                *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 0),
            ]
        else:
            rec_w, rec_h = recommended_box_size(symbol or "+", font_size=font_size, bold=bold, compact=True)
            box_w = float(w) if w is not None else max(float(size), float(rec_w))
            box_h = float(h) if h is not None else max(float(size), float(rec_h))
            st = [
                "rounded=1",
                "arcSize=3",
                "semanticKind=operator_node",
                f"fillColor={fill}",
                f"strokeColor={stroke}",
                f"strokeWidth={stroke_width:g}",
                *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 2),
            ]
        if role:
            st.append(f"role={role}")
        self._emit_vertex(cid, symbol, st, x, y, box_w, box_h, parent)

        if label_below:
            est_w, est_h, _, _, _ = estimate_html_text_metrics(label_below, max(8.4, font_size - 1.2))
            lw = max(box_w + 26.0, est_w + 10.0)
            lh = max(14.0, est_h + 3.0)
            lx = x + (box_w - lw) / 2.0
            ly = min(float(self.height) - lh, y + box_h + 1.5)
            self.add_text(
                lx, ly, lw, lh, label_below,
                cid=f"{cid}_lbl", parent=parent, font_color=font_color,
                font_size=max(8.4, font_size - 1.2), bold=False,
                align="center", valign="top", role="decor",
            )
        return cid

    def add_skip_arc(
        self,
        src_id: str,
        dst_id: str,
        side: str = "right",
        offset: float = 34,
        label: str = "",
        dashed: bool = False,
        stroke: str = "#1F2937",
        stroke_width: float = 1.0,
        curved: bool = True,
        *,
        end_arrow: str = "block",
        end_size: float = 4.5,
        label_font_size: float = 9.0,
        label_color: Optional[str] = None,
        label_bg: Optional[str] = None,
        exit_xy: Optional[Tuple[float, float]] = None,
        entry_xy: Optional[Tuple[float, float]] = None,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v17 Native Residual Identity Skip Connection (`ResNet Fig. 2` & `Transformer Fig. 1–2`):
        Bypasses intermediate stacked layers cleanly into `add_math_op_node` (or any target cell)
        along `side in ("right", "left", "top", "bottom")`. Automatically clears wider intermediate
        sibling blocks between `src_id` and `dst_id` so neither curved C1 Bezier arcs (`curved=True`)
        nor orthogonal rounded rails (`curved=False`) intersect intermediate boxes.
        """
        sx, sy, sw, sh = self._resolve_bbox(src_id)
        dx, dy, dw, dh = self._resolve_bbox(dst_id)
        side_norm = (side or "right").strip().lower()
        if side_norm not in ("right", "left", "top", "bottom"):
            raise ValueError(f"Unsupported skip side {side!r}; expected 'right', 'left', 'top', or 'bottom'")

        # Ancestor chain exclusion so enclosing panels/groups aren't treated as obstacles
        def _anc_chain(cell_id: str) -> set:
            out = {cell_id}
            cur = cell_id
            while cur in self._cell_boxes:
                par_id = self._cell_boxes[cur][4]
                if par_id in ("", "0", "1") or par_id in out:
                    break
                out.add(par_id)
                cur = par_id
            return out

        skip_set = _anc_chain(src_id) | _anc_chain(dst_id)
        cell_style_map = {el.attrib["id"]: parse_style(el.attrib.get("style", "")) for el in self.cells if "id" in el.attrib}

        inter_boxes: List[Tuple[float, float, float, float]] = []
        div_x_lines: List[Tuple[float, float, float]] = []
        for el in self.cells:
            if el.attrib.get("edge") == "1":
                est_d = parse_style(el.attrib.get("style", ""))
                if est_d.get("role") == "divider":
                    geom_d = el.find("mxGeometry")
                    if geom_d is not None:
                        sp_d = geom_d.find("mxPoint[@as='sourcePoint']")
                        tp_d = geom_d.find("mxPoint[@as='targetPoint']")
                        if sp_d is not None and tp_d is not None:
                            x_s, y_s = float(sp_d.attrib.get("x", "0")), float(sp_d.attrib.get("y", "0"))
                            x_t, y_t = float(tp_d.attrib.get("x", "0")), float(tp_d.attrib.get("y", "0"))
                            if abs(x_s - x_t) <= 2.0:
                                div_x_lines.append((0.5 * (x_s + x_t), min(y_s, y_t), max(y_s, y_t)))
        for ocid in self._cell_boxes:
            if ocid in skip_set:
                continue
            ost = cell_style_map.get(ocid, {})
            if ost.get("role") in ("decor", "badge", "zone", "subcaption", "divider") or ost.get("group") == "1" or "text" in ost:
                continue
            bx, by, bw, bh = self._resolve_bbox(ocid)
            if bw <= 0.0 or bh <= 0.0:
                continue
            # Ignore enclosing boxes that wrap src or dst
            if (bx <= sx and by <= sy and bx + bw >= sx + sw and by + bh >= sy + sh) or (
                bx <= dx and by <= dy and bx + bw >= dx + dw and by + bh >= dy + dh
            ):
                continue
            inter_boxes.append((bx, by, bw, bh))

        off = max(10.0, float(offset))
        ox_par, oy_par = (0.0, 0.0)
        if parent not in ("", "0", "1") and parent in self._cell_boxes:
            px_p, py_p, _, _ = self._resolve_bbox(parent)
            ox_par, oy_par = px_p, py_p

        if side_norm in ("right", "left"):
            ex_xy = exit_xy if exit_xy is not None else ((1.0, 0.5) if side_norm == "right" else (0.0, 0.5))
            en_xy = entry_xy if entry_xy is not None else ((1.0, 0.5) if side_norm == "right" else (0.0, 0.5))
            x0 = sx + ex_xy[0] * sw
            y0 = sy + ex_xy[1] * sh
            x1 = dx + en_xy[0] * dw
            y1 = dy + en_xy[1] * dh
            ylo, yhi = min(y0, y1), max(y0, y1)
            x_corridor_lo = min(sx, dx) - off - 10.0
            x_corridor_hi = max(sx + sw, dx + dw) + off + 10.0
            rel_obs = [
                (bx, by, bw, bh)
                for (bx, by, bw, bh) in inter_boxes
                if (by + bh) > (ylo + 1.0) and by < (yhi - 1.0)
                and (bx + bw) >= x_corridor_lo and bx <= x_corridor_hi
            ]
            if side_norm == "right":
                base_edge = max(sx + sw, dx + dw)
                obs_edge = max([bx + bw for (bx, _, bw, _) in rel_obs], default=base_edge)
                outer_ref = max(base_edge, obs_edge)
                rail_x = max(base_edge + off, obs_edge + max(18.0, off * 0.75))
                rail_x = min(float(self.width) - 5.0, rail_x)
                shoulder_x = outer_ref + 0.74 * (rail_x - outer_ref)
            else:
                base_edge = min(sx, dx)
                obs_edge = min([bx for (bx, _, _, _) in rel_obs], default=base_edge)
                outer_ref = min(base_edge, obs_edge)
                rail_x = min(base_edge - off, obs_edge - max(18.0, off * 0.75))
                rail_x = max(5.0, rail_x)
                shoulder_x = outer_ref + 0.74 * (rail_x - outer_ref)

            span_y = abs(y1 - y0)
            ym = 0.5 * (y0 + y1)
            if curved and span_y >= 12.0:
                # Single symmetric quadratic Bezier control point guaranteeing constant signed curvature (0 inflection!)
                # Verify B(t) clears all intermediate obstacles; expand rail_x if needed.
                for _ in range(10):
                    ctrl_x = 2.0 * rail_x - 0.5 * (x0 + x1)
                    hit_obs = False
                    for si_chk in range(1, 20):
                        tt = si_chk / 20.0
                        mt = 1.0 - tt
                        bx_t = mt * mt * x0 + 2.0 * mt * tt * ctrl_x + tt * tt * x1
                        by_t = mt * mt * y0 + 2.0 * mt * tt * ym + tt * tt * y1
                        for (obx, oby, obw, obh) in rel_obs:
                            if (obx - 1.8) <= bx_t <= (obx + obw + 1.8) and (oby - 1.5) <= by_t <= (oby + obh + 1.5):
                                hit_obs = True
                                break
                        if hit_obs:
                            break
                    if not hit_obs:
                        break
                    rail_x = min(float(self.width) - 4.0, rail_x + 4.0) if side_norm == "right" else max(4.0, rail_x - 4.0)
                ctrl_x = 2.0 * rail_x - 0.5 * (x0 + x1)
                abs_wps = [(ctrl_x, ym)]
            else:
                abs_wps = [(rail_x, y0), (rail_x, y1)]
            apex_target = (rail_x, ym)

            est_lw = estimate_html_text_metrics(label, label_font_size)[0] if label else 0.0
            out_dx = (est_lw * 0.5 + 5.0) if side_norm == "right" else -(est_lw * 0.5 + 5.0)
            # If outer space beside apex collides with an adjacent column/box/canvas edge and label_bg is opaque, center inline on apex!
            lx_cand = rail_x + out_dx
            tight_outer = (
                lx_cand - 0.5 * est_lw < 3.0
                or lx_cand + 0.5 * est_lw > float(self.width) - 3.0
                or any(
                    (bx - 4.0) <= (lx_cand + 0.5 * est_lw) and (bx + bw + 4.0) >= (lx_cand - 0.5 * est_lw)
                    and (by - 2.0) <= ym <= (by + bh + 2.0)
                    for (bx, by, bw, bh) in inter_boxes
                )
                or any(
                    (lx_cand - 0.5 * est_lw - 5.0) <= dx_div <= (lx_cand + 0.5 * est_lw + 5.0)
                    and dy0_div <= ym <= dy1_div
                    for (dx_div, dy0_div, dy1_div) in div_x_lines
                )
            )
            if label and label_bg and str(label_bg).lower() != "none" and tight_outer:
                loff = (0.0, 0.0)
            else:
                loff = (out_dx, 0.0)
        else:
            ex_xy = exit_xy if exit_xy is not None else ((0.5, 0.0) if side_norm == "top" else (0.5, 1.0))
            en_xy = entry_xy if entry_xy is not None else ((0.5, 0.0) if side_norm == "top" else (0.5, 1.0))
            x0 = sx + ex_xy[0] * sw
            y0 = sy + ex_xy[1] * sh
            x1 = dx + en_xy[0] * dw
            y1 = dy + en_xy[1] * dh
            xlo, xhi = min(x0, x1), max(x0, x1)
            y_corridor_lo = min(sy, dy) - off - 10.0
            y_corridor_hi = max(sy + sh, dy + dh) + off + 10.0
            rel_obs = [
                (bx, by, bw, bh)
                for (bx, by, bw, bh) in inter_boxes
                if (bx + bw) > (xlo + 1.0) and bx < (xhi - 1.0)
                and (by + bh) >= y_corridor_lo and by <= y_corridor_hi
            ]
            if side_norm == "bottom":
                base_edge = max(sy + sh, dy + dh)
                obs_edge = max([by + bh for (_, by, _, bh) in rel_obs], default=base_edge)
                outer_ref = max(base_edge, obs_edge)
                rail_y = max(base_edge + off, obs_edge + max(18.0, off * 0.75))
                rail_y = min(float(self.height) - 5.0, rail_y)
                shoulder_y = outer_ref + 0.74 * (rail_y - outer_ref)
            else:
                base_edge = min(sy, dy)
                obs_edge = min([by for (_, by, _, _) in rel_obs], default=base_edge)
                outer_ref = min(base_edge, obs_edge)
                rail_y = min(base_edge - off, obs_edge - max(18.0, off * 0.75))
                rail_y = max(5.0, rail_y)
                shoulder_y = outer_ref + 0.74 * (rail_y - outer_ref)

            span_x = abs(x1 - x0)
            xm = 0.5 * (x0 + x1)
            if curved and span_x >= 12.0:
                for _ in range(8):
                    ctrl_y = 2.0 * rail_y - 0.5 * (y0 + y1)
                    hit_obs = False
                    for si_chk in range(1, 20):
                        tt = si_chk / 20.0
                        mt = 1.0 - tt
                        bx_t = mt * mt * x0 + 2.0 * mt * tt * xm + tt * tt * x1
                        by_t = mt * mt * y0 + 2.0 * mt * tt * ctrl_y + tt * tt * y1
                        for (obx, oby, obw, obh) in rel_obs:
                            if (obx - 2.0) <= bx_t <= (obx + obw + 2.0) and (oby - 4.0) <= by_t <= (oby + obh + 4.0):
                                hit_obs = True
                                break
                        if hit_obs:
                            break
                    if not hit_obs:
                        break
                    rail_y = min(float(self.height) - 4.0, rail_y + 8.0) if side_norm == "bottom" else max(4.0, rail_y - 8.0)
                ctrl_y = 2.0 * rail_y - 0.5 * (y0 + y1)
                abs_wps = [(xm, ctrl_y)]
            else:
                abs_wps = [(x0, rail_y), (x1, rail_y)]
            apex_target = (xm, rail_y)

            loff = (0.0, -9.5 if side_norm == "top" else 9.5)

        # Compute exact arc-length fraction of apex `(rail_x, ym)` / `(xm, rail_y)` so asymmetric
        # src/dst widths (e.g. 110px conv block -> 20px `⊕` junction) center `label` on the outer apex!
        apex_lpos = 0.5
        _, arc_samples = _build_edge_path_and_samples(
            [(x0, y0)] + abs_wps + [(x1, y1)], curved=curved, rounded=not curved, samples_per_seg=12
        )
        if len(arc_samples) >= 3:
            cum_lens = [0.0]
            for si in range(1, len(arc_samples)):
                cum_lens.append(
                    cum_lens[-1] + math.hypot(
                        arc_samples[si][0] - arc_samples[si - 1][0],
                        arc_samples[si][1] - arc_samples[si - 1][1],
                    )
                )
            tot_arc_len = cum_lens[-1]
            if tot_arc_len > 1e-3:
                best_idx = min(
                    range(len(arc_samples)),
                    key=lambda idx_s: math.hypot(
                        arc_samples[idx_s][0] - apex_target[0],
                        arc_samples[idx_s][1] - apex_target[1],
                    ),
                )
                apex_lpos = round(max(0.10, min(0.90, cum_lens[best_idx] / tot_arc_len)), 3)

        rel_wps = [(wx - ox_par, wy - oy_par) for (wx, wy) in abs_wps]
        return self.add_edge(
            src_id,
            dst_id,
            exit_xy=ex_xy,
            entry_xy=en_xy,
            waypoints=rel_wps,
            stroke=stroke,
            stroke_width=stroke_width,
            dashed=dashed,
            end_arrow=end_arrow,
            orthogonal=False,
            curved=curved,
            rounded=not curved,
            edge_label=label,
            label_pos=apex_lpos,
            label_offset=loff,
            label_bg=label_bg,
            label_font_size=label_font_size,
            label_color=label_color or "#111111",
            end_size=end_size,
            cid=cid or self._next_id("skip"),
            parent=parent,
        )

    def add_tensor_volume_bar(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        depth_dx: float = 5,
        depth_dy: float = -4,
        fill: str = "#DCE6F2",
        stroke: str = "#1F2937",
        ch_label: str = "",
        res_label: str = "",
        font_size: float = 9.5,
        *,
        stroke_width: float = 0.85,
        ch_pos: str = "top",
        res_pos: str = "bottom",
        font_color: str = "#111111",
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v17 U-Net Spatialized Multi-Scale Tensor Volume Bar (`U-Net Fig. 1`):
        Native Draw.io group rendering a crisp isometric extruded 3D feature-map volume
        bar whose height `h` encodes spatial resolution and width `w` encodes channel depth,
        with clean channel/resolution typography and horizontal-aligned left/right/top/bottom
        ports for contraction, expansion, and copy-and-crop skip arrows. Returns front `cid`.
        """
        cid = cid or self._next_id("tvol")
        dx = float(depth_dx)
        dy = float(depth_dy)
        gx = x + min(0.0, dx)
        gy = y + min(0.0, dy)
        gw = w + abs(dx)
        gh = h + abs(dy)
        fx = x - gx
        fy = y - gy

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            gx, gy, gw, gh, parent,
        )
        self.cells[-1].set("connectable", "0")

        # Rear depth cell for native Draw.io Desktop visibility (skipped in toolkit_svg 3-face prism render)
        if abs(dx) > 0.2 or abs(dy) > 0.2:
            rear_fill = _blend_hex(fill, "#FFFFFF", 0.35)
            bg_st = [
                "rounded=0",
                f"fillColor={rear_fill}",
                f"strokeColor={stroke}",
                f"strokeWidth={max(0.70, stroke_width - 0.10):g}",
                "role=decor",
                "stackBg=1",
                "extrudeBg=1",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_bg", "", bg_st, fx + dx, fy + dy, w, h, group_id)

        front_st = [
            "rounded=0",
            "semanticKind=tensor_volume",
            f"volDx={dx:g}",
            f"volDy={dy:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width:g}",
            "shadow=0",
            *self._text_style_tokens(font_color, font_size, False, "center", "middle", 1),
        ]
        if role:
            front_st.append(f"role={role}")
        self._emit_vertex(cid, "", front_st, fx, fy, w, h, group_id)

        if ch_label:
            ew, eh, _, _, _ = estimate_html_text_metrics(ch_label, font_size)
            lw = max(gw + 22.0, ew + 8.0)
            lh = max(13.0, eh + 2.0)
            cx_rel = gw * 0.5 - lw * 0.5
            if ch_pos == "bottom":
                cy_rel = gh + 1.0
                va = "top"
            else:
                cy_rel = max(-gy, -lh - 1.0)
                va = "bottom"
            self.add_text(
                cx_rel, cy_rel, lw, lh, ch_label,
                cid=f"{cid}_ch", parent=group_id, font_color=font_color,
                font_size=font_size, bold=True, align="center", valign=va, role="decor",
            )

        if res_label:
            rfs = max(8.3, font_size - 0.6)
            ew, eh, _, _, _ = estimate_html_text_metrics(res_label, rfs)
            lw = max(gw + 26.0, ew + 8.0)
            lh = max(13.0, eh + 2.0)
            if res_pos == "left":
                rx_rel, ry_rel, al, va = -lw - 3.0, fy + (h - lh) * 0.5, "right", "middle"
            elif res_pos == "right":
                rx_rel, ry_rel, al, va = gw + 3.0, fy + (h - lh) * 0.5, "left", "middle"
            elif res_pos == "top":
                rx_rel, ry_rel, al, va = gw * 0.5 - lw * 0.5, max(-gy, -lh - 1.0), "center", "bottom"
            else:  # "bottom"
                rx_rel = gw * 0.5 - lw * 0.5
                ry_rel = min(float(self.height) - gy - lh, gh + 1.5)
                al, va = "center", "top"
            self.add_text(
                rx_rel, ry_rel, lw, lh, res_label,
                cid=f"{cid}_res", parent=group_id, font_color="#374151",
                font_size=rfs, bold=False, align=al, valign=va, role="decor",
            )
        return cid

    def add_contrastive_matrix_grid(
        self,
        x: float,
        y: float,
        n: int = 4,
        cell_size: float = 22,
        row_prefix: str = "T",
        col_prefix: str = "I",
        diag_fill: str = "#D6E6F4",
        off_fill: str = "#F8FAFC",
        stroke: str = "#1F2937",
        accent_stroke: str = "#2B5B84",
        font_size: float = 9.5,
        *,
        row_labels: Optional[Sequence[str]] = None,
        col_labels: Optional[Sequence[str]] = None,
        show_off_diag_labels: bool = True,
        header_fill: str = "#F3F4F6",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v17 Native Editable CLIP Contrastive Similarity Grid (`CLIP Fig. 1`):
        Builds an `(n+1) × (n+1)` native Draw.io cell group with `col_prefix` (`I_1..I_n`)
        column token slots, `row_prefix` (`T_1..T_n`) row token slots, muted off-diagonal
        inner products (`I_j · T_i`), and emphasized positive diagonal cells (`I_i · T_i`).
        Returns anchor `cid` (individual cells addressable as `<cid>_col_j`, `<cid>_row_i`, `<cid>_cell_i_j`).
        """
        cid = cid or self._next_id("cmat")
        n_dim = max(2, int(n))
        cs = float(cell_size)
        tot_w = (n_dim + 1) * cs
        tot_h = (n_dim + 1) * cs

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, tot_w, tot_h, parent,
        )
        self.cells[-1].set("connectable", "0")

        # Outer logical anchor cell (role=zone prevents false sibling overlap with child cells)
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "role=zone", "semanticKind=contrastive_matrix"],
            0.0, 0.0, tot_w, tot_h, group_id,
        )

        hdr_fs = min(font_size, max(7.8, cs * 0.43))
        cell_fs = min(font_size - 0.8, max(7.2, cs * 0.35))
        _ellipsis_set = {"...", "…", "⋯", "⋮", "⋱"}

        def _clean_tok(raw_lbl: str, prefix: str, is_row: bool) -> Tuple[str, str, bool]:
            plain_t = _decode_html_entities(re.sub(r"<[^>]+>", "", raw_lbl)).strip()
            if plain_t in _ellipsis_set:
                disp = "⋮" if (is_row and plain_t in ("...", "…", "⋮")) else ("⋯" if (not is_row and plain_t in ("...", "…", "⋯")) else plain_t)
                return disp, disp, True
            stripped = re.sub(r"</?b\b[^>]*>", "", raw_lbl, flags=re.IGNORECASE).strip()
            # If caller passed a bare index like "1" or "N", prefix it cleanly (`T<sub>N</sub>`)
            if re.fullmatch(r"[0-9A-Za-z]", plain_t) and prefix and not plain_t.startswith(prefix):
                sym = f"{prefix}<sub>{stripped}</sub>"
                return sym, sym, False
            return stripped, stripped, False

        col_resolved: List[Tuple[str, str, bool]] = []
        for j in range(n_dim):
            raw_c = col_labels[j] if (col_labels and j < len(col_labels)) else f"{col_prefix}<sub>{j + 1}</sub>"
            disp_c, sym_c, is_ell_c = _clean_tok(raw_c, col_prefix, is_row=False)
            col_resolved.append((disp_c, sym_c, is_ell_c))
            cst = [
                "rounded=0",
                "semanticKind=matrix_cell",
                f"fillColor={header_fill}",
                f"strokeColor={stroke}",
                "strokeWidth=0.75",
                *self._text_style_tokens("#111111", hdr_fs, False, "center", "middle", 1),
            ]
            self._emit_vertex(f"{cid}_col_{j}", disp_c, cst, (j + 1) * cs, 0.0, cs, cs, group_id)

        row_resolved: List[Tuple[str, str, bool]] = []
        for i in range(n_dim):
            raw_r = row_labels[i] if (row_labels and i < len(row_labels)) else f"{row_prefix}<sub>{i + 1}</sub>"
            disp_r, sym_r, is_ell_r = _clean_tok(raw_r, row_prefix, is_row=True)
            row_resolved.append((disp_r, sym_r, is_ell_r))
            rst = [
                "rounded=0",
                "semanticKind=matrix_cell",
                f"fillColor={header_fill}",
                f"strokeColor={stroke}",
                "strokeWidth=0.75",
                *self._text_style_tokens("#111111", hdr_fs, False, "center", "middle", 1),
            ]
            self._emit_vertex(f"{cid}_row_{i}", disp_r, rst, 0.0, (i + 1) * cs, cs, cs, group_id)

        custom_hdrs = (row_labels is not None) or (col_labels is not None)

        def _format_cell_product(i_idx: int, j_idx: int, is_diag: bool) -> str:
            _, r_sym, r_ell = row_resolved[i_idx]
            _, c_sym, c_ell = col_resolved[j_idx]
            if r_ell and c_ell:
                return "⋱" if is_diag else "⋯"
            if c_ell:
                return "⋯"
            if r_ell:
                return "⋮"
            if not is_diag and not show_off_diag_labels:
                return ""
            if not is_diag and cs < 19.0:
                return "·"
            # Default CLIP convention (`col_prefix="I"`, `row_prefix="T"`) writes `I_j · T_i`;
            # custom `row_labels`/`col_labels` honor `<row_i>·<col_j>` (unless col=I & row=T).
            r_pl = _decode_html_entities(re.sub(r"<[^>]+>", "", r_sym)).strip()
            c_pl = _decode_html_entities(re.sub(r"<[^>]+>", "", c_sym)).strip()
            if (not custom_hdrs and col_prefix == "I" and row_prefix == "T") or (
                c_pl.startswith("I") and r_pl.startswith("T")
            ):
                return f"{c_sym}·{r_sym}"
            return f"{r_sym}·{c_sym}"

        # Emit off-diagonal cells first so emphasized diagonal borders sit cleanly on top
        for i in range(n_dim):
            for j in range(n_dim):
                if i == j:
                    continue
                olbl = _format_cell_product(i, j, is_diag=False)
                ost = [
                    "rounded=0",
                    "semanticKind=matrix_cell",
                    f"fillColor={off_fill}",
                    f"strokeColor={stroke}",
                    "strokeWidth=0.65",
                    *self._text_style_tokens("#6B7280", max(6.8, cell_fs - 0.4), False, "center", "middle", 0),
                ]
                self._emit_vertex(f"{cid}_cell_{i}_{j}", olbl, ost, (j + 1) * cs, (i + 1) * cs, cs, cs, group_id)

        for i in range(n_dim):
            dlbl = _format_cell_product(i, i, is_diag=True)
            is_diag_ell = row_resolved[i][2] or col_resolved[i][2]
            dst = [
                "rounded=0",
                "semanticKind=matrix_cell",
                f"fillColor={diag_fill}",
                f"strokeColor={accent_stroke}",
                "strokeWidth=1.15",
                *self._text_style_tokens("#111111", cell_fs, not is_diag_ell, "center", "middle", 0),
            ]
            self._emit_vertex(f"{cid}_cell_{i}_{i}", dlbl, dst, (i + 1) * cs, (i + 1) * cs, cs, cs, group_id)

        return cid

    def add_moe_routing_fan(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        tokens: Sequence[object],
        router_label: str = "Gating Router",
        experts: Optional[Sequence[object]] = None,
        active_routes: Optional[Sequence[object]] = None,
        primary_fill: str = "#EBF1F6",
        accent_fill: str = "#F5E6DF",
        stroke: str = "#1F2937",
        *,
        font_size: float = 9.2,
        orientation: str = "horizontal",
        show_inactive_edges: bool = True,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v17 NeurIPS Oral MoE Router & Expert Specialization Fan (`arXiv:2505.22323` Fig. 1):
        Pure native Draw.io schematic showing token embeddings routed through a gating router
        via weighted top-k sparse edges to specialized expert modules (with edge thickness and
        module tint encoding routing specialization vs. routing collapse). Returns anchor `cid`.
        """
        cid = cid or self._next_id("moe")
        if isinstance(tokens, int):
            tok_items: List[Dict[str, str]] = [{"label": f"t<sub>{i + 1}</sub>"} for i in range(max(1, tokens))]
        else:
            tok_items = []
            for idx, t_it in enumerate(tokens or ["t<sub>1</sub>", "t<sub>2</sub>", "t<sub>3</sub>"]):
                if isinstance(t_it, dict):
                    tok_items.append({
                        "label": str(t_it.get("label", f"t<sub>{idx + 1}</sub>")),
                        "fill": str(t_it.get("fill", primary_fill)),
                    })
                elif isinstance(t_it, (tuple, list)) and len(t_it) >= 1:
                    tok_items.append({
                        "label": str(t_it[0]),
                        "fill": str(t_it[1]) if len(t_it) > 1 and t_it[1] else primary_fill,
                    })
                else:
                    tok_items.append({"label": str(t_it), "fill": primary_fill})

        if experts is None:
            exp_items: List[Dict[str, object]] = [{"label": f"Expert {j + 1}"} for j in range(4)]
        elif isinstance(experts, int):
            exp_items = [{"label": f"Expert {j + 1}"} for j in range(max(1, experts))]
        else:
            exp_items = []
            for idx, e_it in enumerate(experts):
                if isinstance(e_it, dict):
                    exp_items.append(dict(e_it))
                elif isinstance(e_it, (tuple, list)) and len(e_it) >= 1:
                    entry: Dict[str, object] = {"label": str(e_it[0])}
                    if len(e_it) > 1 and e_it[1]:
                        entry["fill"] = str(e_it[1])
                    exp_items.append(entry)
                else:
                    exp_items.append({"label": str(e_it)})

        n_tok = max(1, len(tok_items))
        n_exp = max(1, len(exp_items))

        # Normalize active_routes -> List[Dict(tok, exp, weight, color, label)]
        norm_routes: List[Dict[str, object]] = []
        if active_routes is None:
            for ti in range(n_tok):
                norm_routes.append({"tok": ti, "exp": ti % n_exp, "weight": 0.82, "accent": (ti == 0)})
                if n_exp >= 2:
                    norm_routes.append({"tok": ti, "exp": (ti + 1) % n_exp, "weight": 0.36, "accent": False})
        else:
            for rt in active_routes:
                if isinstance(rt, dict):
                    ti = int(rt.get("token", rt.get("tok", rt.get("src", 0))))
                    ej = int(rt.get("expert", rt.get("exp", rt.get("dst", 0))))
                    wt = float(rt.get("weight", rt.get("w", 0.75)))
                    col = rt.get("color", rt.get("stroke"))
                    acc = bool(rt.get("accent", False))
                    rlbl = str(rt.get("label", ""))
                elif isinstance(rt, (tuple, list)) and len(rt) >= 2:
                    ti, ej = int(rt[0]), int(rt[1])
                    wt = float(rt[2]) if len(rt) > 2 and isinstance(rt[2], (int, float)) else 0.75
                    c_arg = rt[3] if len(rt) > 3 else None
                    col = c_arg if (isinstance(c_arg, str) and c_arg.startswith("#")) else None
                    acc = (c_arg is True) or (c_arg == "accent")
                    rlbl = str(rt[4]) if len(rt) > 4 and rt[4] else ""
                else:
                    continue
                if 0 <= ti < n_tok and 0 <= ej < n_exp:
                    norm_routes.append({"tok": ti, "exp": ej, "weight": max(0.08, min(1.2, wt)), "color": col, "accent": acc, "label": rlbl})

        exp_load = [0.0] * n_exp
        exp_accent = [False] * n_exp
        for nr in norm_routes:
            ej_i = int(nr["exp"])  # type: ignore[arg-type]
            exp_load[ej_i] += float(nr["weight"])  # type: ignore[arg-type]
            if nr.get("accent"):
                exp_accent[ej_i] = True
        max_load = max(exp_load) if any(v > 0 for v in exp_load) else 0.0

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, w, h, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "role=zone", "semanticKind=moe_routing_fan"],
            0.0, 0.0, w, h, group_id,
        )

        is_vert = (orientation or "horizontal").strip().lower() == "vertical"
        tok_ids: List[str] = []
        exp_ids: List[str] = []
        router_id = f"{cid}_router"

        def _auto_wrap_two_line(txt: str) -> str:
            if not txt or "<br" in txt.lower() or "\n" in txt:
                return txt
            words = txt.strip().split()
            if len(words) < 2:
                return txt
            best_split = 1
            best_diff = 1e9
            for sp_i in range(1, len(words)):
                l1, l2 = " ".join(words[:sp_i]), " ".join(words[sp_i:])
                diff = abs(len(l1) - len(l2))
                if diff < best_diff:
                    best_diff = diff
                    best_split = sp_i
            return " ".join(words[:best_split]) + "<br/>" + " ".join(words[best_split:])

        if not is_vert:
            tok_gap = min(6.0, max(2.5, (h - 4.0) * 0.08 / max(1, n_tok)))
            tok_h = min(26.0, max(15.0, (h - 4.0 - (n_tok - 1) * tok_gap) / n_tok))
            tok_span = n_tok * tok_h + (n_tok - 1) * tok_gap
            ty0 = (h - tok_span) * 0.5

            exp_gap = min(6.0, max(2.5, (h - 4.0) * 0.08 / max(1, n_exp)))
            exp_h = min(26.0, max(15.0, (h - 4.0 - (n_exp - 1) * exp_gap) / n_exp))
            exp_span = n_exp * exp_h + (n_exp - 1) * exp_gap
            ey0 = (h - exp_span) * 0.5

            rtr_h = min(max(36.0, h * 0.48), max(28.0, h - 8.0))
            ry_rel = (h - rtr_h) * 0.5

            slot_fs = min(font_size, max(7.4, min(tok_h, exp_h) * 0.44))
            eff_rtr_lbl = router_label
            rtr_fs = min(font_size, max(7.6, rtr_h * 0.27))

            # Auto-wrap multi-word router label (e.g. "Gating Router" -> "Gating<br/>Router")
            # when single-line text would exceed ~22% of total width
            rtr_est_1 = float(estimate_text_box_fit(eff_rtr_lbl, w=1000.0, h=rtr_h, font_size=rtr_fs, bold=True, wrap=False)["est_w"])
            if rtr_est_1 > max(44.0, w * 0.20) * 0.78:
                eff_rtr_lbl = _auto_wrap_two_line(eff_rtr_lbl)

            # Text-driven column width allocation + dynamic font step-down so h_fill <= 0.78 (0 crowding!)
            min_corridor = min(20.0, max(13.0, w * 0.065))
            avail_box_w = max(96.0, w - 2.0 - 2.0 * min_corridor)
            for _ in range(8):
                req_tok_w = max(
                    36.0,
                    max(
                        float(estimate_text_box_fit(t["label"], w=1000.0, h=tok_h, font_size=slot_fs, bold=False, wrap=False)["est_w"]) / 0.76 + 8.0
                        for t in tok_items
                    ),
                )
                req_rtr_w = max(
                    44.0,
                    float(estimate_text_box_fit(eff_rtr_lbl, w=1000.0, h=rtr_h, font_size=rtr_fs, bold=True, wrap=False)["est_w"]) / 0.76 + 8.0,
                )
                req_exp_w = max(
                    48.0,
                    max(
                        float(estimate_text_box_fit(str(e.get("label", f"Expert {j + 1}")), w=1000.0, h=exp_h, font_size=slot_fs, bold=True, wrap=False)["est_w"]) / 0.76 + 8.0
                        for j, e in enumerate(exp_items)
                    ),
                )
                if (req_tok_w + req_rtr_w + req_exp_w) <= avail_box_w or (slot_fs <= 6.8 and rtr_fs <= 6.8):
                    break
                slot_fs = round(max(6.8, slot_fs - 0.35), 2)
                rtr_fs = round(max(6.8, rtr_fs - 0.35), 2)

            req_sum = req_tok_w + req_rtr_w + req_exp_w
            if req_sum <= avail_box_w:
                # Give modest breathing cushion up to clean proportions while reserving generous arrow fan space
                slack = min(avail_box_w - req_sum, max(0.0, w * 0.74 - req_sum))
                tok_w = req_tok_w + slack * 0.25
                rtr_w = req_rtr_w + slack * 0.28
                exp_w = req_exp_w + slack * 0.47
            else:
                scale_w = avail_box_w / max(1.0, req_sum)
                tok_w = req_tok_w * scale_w
                rtr_w = req_rtr_w * scale_w
                exp_w = req_exp_w * scale_w

            tx_rel = 1.0
            ex_rel = max(tx_rel + tok_w + rtr_w + 2.0 * min_corridor, w - exp_w - 1.0)
            rx_rel = tx_rel + tok_w + (ex_rel - (tx_rel + tok_w) - rtr_w) * 0.45

            for ti, tinfo in enumerate(tok_items):
                tid = f"{cid}_tok_{ti}"
                tst = [
                    "rounded=1", "arcSize=2", "semanticKind=moe_slot",
                    f"fillColor={tinfo.get('fill', primary_fill)}",
                    f"strokeColor={stroke}", "strokeWidth=0.85",
                    *self._text_style_tokens("#111111", slot_fs, False, "center", "middle", 1),
                ]
                self._emit_vertex(tid, tinfo["label"], tst, tx_rel, ty0 + ti * (tok_h + tok_gap), tok_w, tok_h, group_id)
                tok_ids.append(tid)

            rst = [
                "rounded=1", "arcSize=3", "semanticKind=moe_slot",
                "fillColor=#F5F6F8", f"strokeColor={stroke}", "strokeWidth=0.95",
                *self._text_style_tokens("#111111", rtr_fs, True, "center", "middle", 1),
            ]
            self._emit_vertex(router_id, eff_rtr_lbl, rst, rx_rel, ry_rel, rtr_w, rtr_h, group_id)

            for ej, einfo in enumerate(exp_items):
                eid = f"{cid}_exp_{ej}"
                ld = exp_load[ej]
                if "fill" in einfo and einfo["fill"]:
                    efill = str(einfo["fill"])
                elif ld <= 0.0:
                    efill = "#FFFFFF"
                elif exp_accent[ej] or (max_load > 0 and abs(ld - max_load) < 1e-6 and sum(1 for v in exp_load if v > 0) < n_exp):
                    efill = accent_fill
                else:
                    efill = primary_fill
                est = [
                    "rounded=1", "arcSize=2", "semanticKind=moe_slot",
                    f"fillColor={efill}",
                    f"strokeColor={'#9CA3AF' if ld <= 0.0 else stroke}",
                    f"strokeWidth={'0.75' if ld <= 0.0 else '0.90'}",
                    *self._text_style_tokens("#6B7280" if ld <= 0.0 else "#111111", slot_fs, ld > 0.0 and ld >= max_load * 0.85, "center", "middle", 1),
                ]
                if ld <= 0.0:
                    est.extend(["dashed=1", "dashPattern=3 2"])
                self._emit_vertex(eid, str(einfo.get("label", f"Expert {ej + 1}")), est, ex_rel, ey0 + ej * (exp_h + exp_gap), exp_w, exp_h, group_id)
                exp_ids.append(eid)

            for ti, tid in enumerate(tok_ids):
                eny = 0.5 if n_tok == 1 else (0.18 + 0.64 * (ti / float(n_tok - 1)))
                self.add_edge(
                    tid, router_id, exit_xy=(1.0, 0.5), entry_xy=(0.0, eny),
                    orthogonal=True, rounded=True,
                    stroke=stroke, stroke_width=0.85, end_size=4.0,
                    cid=f"{cid}_in_{ti}", parent=group_id,
                )

            if show_inactive_edges:
                for ej, eid in enumerate(exp_ids):
                    if exp_load[ej] <= 0.0:
                        exy = 0.5 if n_exp == 1 else (0.18 + 0.64 * (ej / float(n_exp - 1)))
                        self.add_edge(
                            router_id, eid, exit_xy=(1.0, exy), entry_xy=(0.0, 0.5),
                            orthogonal=True, rounded=True,
                            stroke="#9CA3AF", stroke_width=0.65, dashed=True,
                            end_size=3.6, cid=f"{cid}_idle_{ej}", parent=group_id,
                        )

            for ri, nr in enumerate(norm_routes):
                ti_r = int(nr["tok"])  # type: ignore[arg-type]
                ej_r = int(nr["exp"])  # type: ignore[arg-type]
                wt_r = float(nr["weight"])  # type: ignore[arg-type]
                exy = 0.5 if n_tok == 1 else (0.18 + 0.64 * (ti_r / float(n_tok - 1)))
                eny = 0.5 if n_tok == 1 else (0.30 + 0.40 * (ti_r / float(n_tok - 1)))
                ecol = str(nr["color"]) if nr.get("color") else stroke
                esw = round(0.75 + 1.35 * wt_r, 2)
                self.add_edge(
                    router_id, exp_ids[ej_r], exit_xy=(1.0, exy), entry_xy=(0.0, eny),
                    orthogonal=True, rounded=True,
                    stroke=ecol, stroke_width=esw, dashed=(wt_r < 0.22),
                    edge_label=str(nr.get("label", "")), label_font_size=max(7.6, slot_fs - 1.0),
                    label_bg="#FFFFFF" if nr.get("label") else None,
                    end_size=min(5.0, max(3.8, 3.6 + wt_r * 1.1)),
                    cid=f"{cid}_rt_{ri}", parent=group_id,
                )
        else:
            # Vertical top-to-bottom fan (tokens top -> router middle -> experts bottom)
            tok_h = min(22.0, max(14.0, h * 0.20))
            exp_h = min(24.0, max(14.0, h * 0.22))
            rtr_h = min(24.0, max(16.0, h * 0.20))
            tok_gap = 4.0
            tok_w = min(76.0, (w - 4.0 - (n_tok - 1) * tok_gap) / n_tok)
            tx0 = (w - (n_tok * tok_w + (n_tok - 1) * tok_gap)) * 0.5
            exp_gap = 4.0
            exp_w = min(82.0, (w - 4.0 - (n_exp - 1) * exp_gap) / n_exp)
            ex0 = (w - (n_exp * exp_w + (n_exp - 1) * exp_gap)) * 0.5
            rtr_w = min(max(84.0, w * 0.48), w - 8.0)
            ry_rel = tok_h + (h - tok_h - exp_h - rtr_h) * 0.46
            slot_fs = min(font_size, max(7.8, min(tok_h, exp_h) * 0.46))

            for ti, tinfo in enumerate(tok_items):
                tid = f"{cid}_tok_{ti}"
                self._emit_vertex(
                    tid, tinfo["label"],
                    ["rounded=1", "arcSize=2", "semanticKind=moe_slot", f"fillColor={tinfo.get('fill', primary_fill)}", f"strokeColor={stroke}", "strokeWidth=0.85", *self._text_style_tokens("#111111", slot_fs, False, "center", "middle", 1)],
                    tx0 + ti * (tok_w + tok_gap), 1.0, tok_w, tok_h, group_id,
                )
                tok_ids.append(tid)

            self._emit_vertex(
                router_id, router_label,
                ["rounded=1", "arcSize=3", "semanticKind=moe_slot", "fillColor=#F5F6F8", f"strokeColor={stroke}", "strokeWidth=0.95", *self._text_style_tokens("#111111", slot_fs, True, "center", "middle", 2)],
                (w - rtr_w) * 0.5, ry_rel, rtr_w, rtr_h, group_id,
            )

            for ej, einfo in enumerate(exp_items):
                eid = f"{cid}_exp_{ej}"
                ld = exp_load[ej]
                efill = str(einfo["fill"]) if ("fill" in einfo and einfo["fill"]) else ("#FFFFFF" if ld <= 0.0 else (accent_fill if exp_accent[ej] else primary_fill))
                self._emit_vertex(
                    eid, str(einfo.get("label", f"E{ej + 1}")),
                    ["rounded=1", "arcSize=2", "semanticKind=moe_slot", f"fillColor={efill}", f"strokeColor={stroke}", "strokeWidth=0.85", *self._text_style_tokens("#111111", slot_fs, ld > 0.0, "center", "middle", 1)],
                    ex0 + ej * (exp_w + exp_gap), h - exp_h - 1.0, exp_w, exp_h, group_id,
                )
                exp_ids.append(eid)

            for ti, tid in enumerate(tok_ids):
                enx = 0.5 if n_tok == 1 else (0.20 + 0.60 * (ti / float(n_tok - 1)))
                self.add_edge(tid, router_id, exit_xy=(0.5, 1.0), entry_xy=(enx, 0.0), orthogonal=True, rounded=True, stroke=stroke, stroke_width=0.85, end_size=4.0, cid=f"{cid}_in_{ti}", parent=group_id)
            for ri, nr in enumerate(norm_routes):
                ti_r = int(nr["tok"])  # type: ignore[arg-type]
                ej_r = int(nr["exp"])  # type: ignore[arg-type]
                wt_r = float(nr["weight"])  # type: ignore[arg-type]
                exx = 0.5 if n_tok == 1 else (0.20 + 0.60 * (ti_r / float(n_tok - 1)))
                ecol = str(nr["color"]) if nr.get("color") else stroke
                self.add_edge(router_id, exp_ids[ej_r], exit_xy=(exx, 1.0), entry_xy=(0.5, 0.0), orthogonal=True, rounded=True, stroke=ecol, stroke_width=round(0.75 + 1.35 * wt_r, 2), end_size=4.2, cid=f"{cid}_rt_{ri}", parent=group_id)

        return cid

    def add_colorbar_legend(
        self,
        x: float,
        y: float,
        w: float = 110,
        h: float = 10,
        stops: Optional[Sequence[str]] = None,
        cmap_name: str = "batlow",
        low_label: str = "Low",
        high_label: str = "High",
        mid_label: Optional[str] = None,
        title: Optional[str] = None,
        font_size: float = 9.5,
        *,
        n_steps: Optional[int] = None,
        stroke: str = "#1F2937",
        font_color: str = "#111111",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v17 Pure-Vector Stepped Scientific Colorbar Strip Legend (`Grad-CAM` / `NeuroCogMap`):
        Emits native stepped Draw.io cells (`0` rasters, `0` `<linearGradient>` quirks) sampled
        from `palette_themes.sample_scientific_cmap(cmap_name, t)` (with Crameri standalone
        fallbacks or custom `stops`), framed with crisp hairline ticks and endpoint labels.
        """
        cid = cid or self._next_id("cbar")
        bw = max(24.0, float(w))
        bh = max(5.0, float(h))
        steps = max(8, min(32, int(n_steps) if n_steps is not None else int(round(bw / 4.5))))
        lbl_fs = max(8.0, font_size - 0.5)
        title_h = (font_size + 4.0) if title else 0.0
        bot_h = (lbl_fs + 4.0) if (low_label or high_label or mid_label) else 0.0

        # Keep group strictly inside positive canvas coordinates
        gy = max(0.0, y - title_h) if title and y >= title_h else y
        bar_y_rel = title_h if title else 0.0
        tot_h = bar_y_rel + bh + (2.0 + bot_h if bot_h > 0 else 0.0)

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, gy, bw, tot_h, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "role=zone", "semanticKind=colorbar_legend"],
            0.0, 0.0, bw, tot_h, group_id,
        )

        if title:
            self.add_text(
                0.0, 0.0, bw, title_h - 1.0, f"<b>{title}</b>" if "<b" not in title.lower() else title,
                cid=f"{cid}_title", parent=group_id, font_color=font_color,
                font_size=font_size, bold=False, align="center", valign="bottom", role="decor",
            )

        step_w = bw / float(steps)
        for i in range(steps):
            t_val = 0.0 if steps <= 1 else (i / float(steps - 1))
            col_hex = _sample_scientific_hex(cmap_name, t_val, stops=stops)
            sx_i = i * step_w
            sw_i = (bw - sx_i) if i == steps - 1 else min(bw - sx_i, step_w + 0.25)
            sst = [
                "rounded=0",
                f"fillColor={col_hex}",
                "strokeColor=none",
                "strokeWidth=0",
                "role=decor",
                "colorbarStep=1",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_s{i}", "", sst, sx_i, bar_y_rel, sw_i, bh, group_id)

        # Crisp hairline outer frame around gradient bar
        self._emit_vertex(
            f"{cid}_frame",
            "",
            ["rounded=0", "fillColor=none", f"strokeColor={stroke}", "strokeWidth=0.75", "role=decor", "shadow=0"],
            0.0, bar_y_rel, bw, bh, group_id,
        )

        if bot_h > 0:
            ly_rel = bar_y_rel + bh + 1.5
            half_w = max(28.0, bw * 0.45)
            if low_label:
                self.add_text(
                    0.0, ly_rel, half_w, bot_h, low_label,
                    cid=f"{cid}_low", parent=group_id, font_color=font_color,
                    font_size=lbl_fs, bold=False, align="left", valign="top", role="decor",
                )
            if mid_label:
                self.add_free_edge(
                    (bw * 0.5, bar_y_rel + bh - 2.0), (bw * 0.5, bar_y_rel + bh + 1.5),
                    stroke=stroke, stroke_width=0.75, end_arrow="none", rounded=False,
                    role="decor", cid=f"{cid}_midtick", parent=group_id,
                )
                mw = max(30.0, bw * 0.40)
                self.add_text(
                    (bw - mw) * 0.5, ly_rel, mw, bot_h, mid_label,
                    cid=f"{cid}_mid", parent=group_id, font_color="#374151",
                    font_size=lbl_fs, bold=False, align="center", valign="top", role="decor",
                )
            if high_label:
                self.add_text(
                    bw - half_w, ly_rel, half_w, bot_h, high_label,
                    cid=f"{cid}_high", parent=group_id, font_color=font_color,
                    font_size=lbl_fs, bold=False, align="right", valign="top", role="decor",
                )
        return cid

    # --------------------------------------------------------------------------
    # 7. v18 Publication-Grade AI Architecture & Isometric Scientific Primitives
    # --------------------------------------------------------------------------
    def add_trapezoid_encoder(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str = "",
        direction: str = "right",
        taper: float = 0.22,
        fill: str = "#E1D5E7",
        stroke: str = "#6B5B7B",
        stroke_width: float = 0.95,
        font_size: float = 10.0,
        font_color: str = "#111111",
        bold: bool = False,
        cid: Optional[str] = None,
        parent: str = "1",
        role: str = "",
    ) -> str:
        """
        v18 Iconic CLIP / ViT / Autoencoder Funnel Trapezoid Encoder:
        Native Draw.io `shape=trapezoid` tapering symmetrically inward along `direction`
        (`"right"`, `"left"`, `"up"`, `"down"`) by `taper * span` on both opposing sides,
        with matching exact perimeter anchors and `<polygon>` rendering in `toolkit_svg`.
        """
        dir_norm = (direction or "right").strip().lower()
        if dir_norm not in ("right", "left", "up", "down"):
            raise ValueError(
                f"Unsupported trapezoid direction {direction!r}; expected 'right', 'left', 'up', or 'down'"
            )
        cid = cid or self._next_id("tenc")
        eff_taper = max(0.02, min(0.44, float(taper)))
        drawio_dir = {"right": "south", "left": "north", "down": "west", "up": "east"}[dir_norm]
        size_px = round(eff_taper * (float(h) if dir_norm in ("right", "left") else float(w)), 2)
        html_lbl = _normalize_html_label(label)
        st = [
            "shape=trapezoid",
            "perimeter=trapezoidPerimeter",
            "fixedSize=1",
            f"size={size_px:g}",
            f"direction={drawio_dir}",
            f"trapDir={dir_norm}",
            f"trapezoidDir={dir_norm}",
            f"trapezoidTaper={eff_taper:g}",
            "semanticKind=trapezoid_encoder",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width:g}",
            *self._text_style_tokens(font_color, font_size, bold, "center", "middle", 3),
        ]
        if role:
            st.append(f"role={role}")
        return self._emit_vertex(cid, html_lbl, st, x, y, w, h, parent)

    def add_vector_rail(
        self,
        x: float,
        y: float,
        labels: Sequence[str],
        orientation: str = "horizontal",
        cell_w: float = 26,
        cell_h: float = 24,
        fill: str = "#E1D5E7",
        stroke: str = "#6B5B7B",
        stroke_width: float = 0.85,
        font_size: float = 9.5,
        font_color: str = "#111111",
        highlight_indices: Optional[Sequence[int]] = None,
        highlight_fill: str = "#D6E6F4",
        highlight_stroke: str = "#2B5B84",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, Any]:
        """
        v18 Contiguous Symbolic Vector Slot Rail (`T_1..T_N`, `I_1..I_N`, `I_1·T_1..I_1·T_N`):
        Emits a native editable borderless Draw.io group of flush adjacent cells with optional
        highlighted cells rendered cleanly on top, tagged as symbolic micro-cells so Gate 16
        never miscounts them as prose cards.
        """
        orient = (orientation or "horizontal").strip().lower()
        if orient not in ("horizontal", "vertical"):
            raise ValueError(f"Unsupported orientation {orientation!r}; expected 'horizontal' or 'vertical'")
        cid = cid or self._next_id("vrail")
        items = list(labels) if labels else ["T<sub>1</sub>", "T<sub>2</sub>", "T<sub>3</sub>"]
        n = len(items)
        cw, ch = float(cell_w), float(cell_h)
        total_w = n * cw if orient == "horizontal" else cw
        total_h = ch if orient == "horizontal" else n * ch

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, total_w, total_h, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "role=zone", "semanticKind=vector_rail"],
            0.0, 0.0, total_w, total_h, group_id,
        )

        hi_set = {int(i) for i in (highlight_indices or ())}
        eff_fs = float(font_size) if ch >= float(font_size) * 1.7 else max(7.2, ch * 0.45)
        cell_ids = [f"{cid}_c{i}" for i in range(n)]

        def _emit_slot(idx: int, is_hi: bool) -> None:
            sx_rel = idx * cw if orient == "horizontal" else 0.0
            sy_rel = 0.0 if orient == "horizontal" else idx * ch
            s_fill = highlight_fill if is_hi else fill
            s_stroke = highlight_stroke if is_hi else stroke
            s_sw = max(1.15, float(stroke_width) + 0.30) if is_hi else float(stroke_width)
            lbl = _normalize_html_label(str(items[idx]))
            st = [
                "rounded=0",
                "semanticKind=vector_rail_cell",
                "symbolicCell=1",
                f"fillColor={s_fill}",
                f"strokeColor={s_stroke}",
                f"strokeWidth={s_sw:g}",
                *self._text_style_tokens(font_color, eff_fs, is_hi, "center", "middle", 1),
            ]
            self._emit_vertex(cell_ids[idx], lbl, st, sx_rel, sy_rel, cw, ch, group_id)

        for idx in range(n):
            if idx not in hi_set:
                _emit_slot(idx, False)
        for idx in range(n):
            if idx in hi_set:
                _emit_slot(idx, True)

        return {
            "group_id": group_id,
            "cell_ids": cell_ids,
            "bbox": (float(x), float(y), float(total_w), float(total_h)),
        }

    def add_fork_fan_edges(
        self,
        src_id: str,
        dst_ids: Sequence[str],
        orientation: str = "horizontal_bus",
        bus_offset: float = 18,
        stroke: str = "#374151",
        stroke_width: float = 0.90,
        end_arrow: str = "block",
        end_size: float = 4.2,
        dashed: bool = False,
        reverse: bool = False,
        cid_prefix: Optional[str] = None,
        parent: str = "1",
    ) -> List[str]:
        """
        v18 Orthogonal Bus-Forking Fan Edges (1->N fan-out or N->1 fan-in with `reverse=True`):
        Routes clean collision-free orthogonal bus trunks between one hub (`src_id`) and
        `N` nodes (`dst_ids`) for CLIP encoder->token strips, prompt-template fan-in, or
        Transformer 3-way `Q/K/V` forks. Returns list of created edge IDs.
        """
        if isinstance(src_id, (list, tuple)) and isinstance(dst_ids, str):
            fan_ids = [str(s) for s in src_id]
            hub_id = dst_ids
            reverse = True
        else:
            hub_id = str(src_id)
            fan_ids = [str(d) for d in dst_ids]
        if not fan_ids:
            return []

        orient = (orientation or "horizontal_bus").strip().lower()
        if orient not in ("horizontal_bus", "vertical_bus"):
            raise ValueError(
                f"Unsupported bus orientation {orientation!r}; expected 'horizontal_bus' or 'vertical_bus'"
            )

        sx, sy, sw, sh = self._resolve_bbox(hub_id)
        scx, scy = sx + sw * 0.5, sy + sh * 0.5
        dboxes = [self._resolve_bbox(d) for d in fan_ids]
        dx0 = min(b[0] for b in dboxes)
        dy0 = min(b[1] for b in dboxes)
        dx1 = max(b[0] + b[2] for b in dboxes)
        dy1 = max(b[1] + b[3] for b in dboxes)
        dcx, dcy = 0.5 * (dx0 + dx1), 0.5 * (dy0 + dy1)

        ox_par, oy_par = (0.0, 0.0)
        if parent not in ("", "0", "1") and parent in self._cell_boxes:
            px_p, py_p, _, _ = self._resolve_bbox(parent)
            ox_par, oy_par = px_p, py_p

        off = abs(float(bus_offset))
        pref = cid_prefix or self._next_id("ffan")
        edge_ids: List[str] = []
        mid_idx = len(fan_ids) // 2

        for idx, (d_id, (bx, by, bw, bh)) in enumerate(zip(fan_ids, dboxes)):
            bcx, bcy = bx + bw * 0.5, by + bh * 0.5
            abs_wps: List[Tuple[float, float]] = []

            if orient == "horizontal_bus":
                if sy + sh <= dy0 + 1.0:
                    # Hub strictly ABOVE target row
                    gap = max(2.0, dy0 - (sy + sh))
                    bus_y = (sy + sh) + (min(off, gap * 0.65) if gap >= 8.0 else gap * 0.5)
                    hub_port, fan_port = (0.5, 1.0), (0.5, 0.0)
                    if abs(scx - bcx) >= 1.0:
                        abs_wps = [(scx, bus_y), (bcx, bus_y)]
                elif sy >= dy1 - 1.0:
                    # Hub strictly BELOW target row
                    gap = max(2.0, sy - dy1)
                    bus_y = sy - (min(off, gap * 0.65) if gap >= 8.0 else gap * 0.5)
                    hub_port, fan_port = (0.5, 0.0), (0.5, 1.0)
                    if abs(scx - bcx) >= 1.0:
                        abs_wps = [(scx, bus_y), (bcx, bus_y)]
                else:
                    # Hub sits to the LEFT or RIGHT of the horizontal row
                    put_above = (float(bus_offset) >= 0.0) and (scy <= dcy + 6.0) and (dy0 - max(8.0, off) >= 4.0)
                    if put_above:
                        bus_y = max(4.0, dy0 - max(8.0, off))
                        fan_port = (0.5, 0.0)
                    else:
                        bus_y = min(float(self.height) - 4.0, dy1 + max(8.0, off))
                        fan_port = (0.5, 1.0)
                    if scx <= dx0:
                        hub_port = (1.0, 0.5)
                        gap_x = dx0 - (sx + sw)
                        turn_x = (sx + sw + dx0) * 0.5 if gap_x >= 6.0 else (sx + sw + 4.0)
                    else:
                        hub_port = (0.0, 0.5)
                        gap_x = sx - dx1
                        turn_x = (dx1 + sx) * 0.5 if gap_x >= 6.0 else (sx - 4.0)
                    abs_wps = [(turn_x, scy), (turn_x, bus_y), (bcx, bus_y)]
            else:
                # vertical_bus
                if sx + sw <= dx0 + 1.0:
                    # Hub strictly LEFT of target column
                    gap = max(2.0, dx0 - (sx + sw))
                    bus_x = (sx + sw) + (min(off, gap * 0.65) if gap >= 8.0 else gap * 0.5)
                    hub_port, fan_port = (1.0, 0.5), (0.0, 0.5)
                    if abs(scy - bcy) >= 1.0:
                        abs_wps = [(bus_x, scy), (bus_x, bcy)]
                elif sx >= dx1 - 1.0:
                    # Hub strictly RIGHT of target column
                    gap = max(2.0, sx - dx1)
                    bus_x = sx - (min(off, gap * 0.65) if gap >= 8.0 else gap * 0.5)
                    hub_port, fan_port = (0.0, 0.5), (1.0, 0.5)
                    if abs(scy - bcy) >= 1.0:
                        abs_wps = [(bus_x, scy), (bus_x, bcy)]
                else:
                    # Hub sits ABOVE or BELOW vertical column
                    put_left = (float(bus_offset) >= 0.0) and (scx <= dcx + 6.0) and (dx0 - max(8.0, off) >= 4.0)
                    if put_left:
                        bus_x = max(4.0, dx0 - max(8.0, off))
                        fan_port = (0.0, 0.5)
                    else:
                        bus_x = min(float(self.width) - 4.0, dx1 + max(8.0, off))
                        fan_port = (1.0, 0.5)
                    if scy <= dy0:
                        hub_port = (0.5, 1.0)
                        gap_y = dy0 - (sy + sh)
                        turn_y = (sy + sh + dy0) * 0.5 if gap_y >= 6.0 else (sy + sh + 4.0)
                    else:
                        hub_port = (0.5, 0.0)
                        gap_y = sy - dy1
                        turn_y = (dy1 + sy) * 0.5 if gap_y >= 6.0 else (sy - 4.0)
                    abs_wps = [(scx, turn_y), (bus_x, turn_y), (bus_x, bcy)]

            rel_wps = [(wx - ox_par, wy - oy_par) for (wx, wy) in abs_wps]
            if not reverse:
                eid = self.add_edge(
                    hub_id,
                    d_id,
                    exit_xy=hub_port,
                    entry_xy=fan_port,
                    waypoints=rel_wps or None,
                    stroke=stroke,
                    stroke_width=stroke_width,
                    dashed=dashed,
                    end_arrow=end_arrow,
                    end_size=end_size,
                    rounded=True,
                    cid=f"{pref}_{idx}",
                    parent=parent,
                )
            else:
                rev_wps = list(reversed(rel_wps))
                eid = self.add_edge(
                    d_id,
                    hub_id,
                    exit_xy=fan_port,
                    entry_xy=hub_port,
                    waypoints=rev_wps or None,
                    stroke=stroke,
                    stroke_width=stroke_width,
                    dashed=dashed,
                    end_arrow=end_arrow if idx == mid_idx else "none",
                    end_size=end_size,
                    rounded=True,
                    cid=f"{pref}_{idx}",
                    parent=parent,
                )
            self.cells[-1].attrib["style"] += "semanticKind=fork_fan_edge;"
            edge_ids.append(eid)

        return edge_ids

    def add_stacked_card_deck(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        front_label: str = "",
        n_cards: int = 3,
        dx: float = 4,
        dy: float = 4,
        fill: str = "#FFFFFF",
        back_fill: str = "#F3F4F6",
        stroke: str = "#4B5563",
        stroke_width: float = 0.85,
        font_size: float = 9.5,
        font_family: str = "Courier New",
        font_color: str = "#111111",
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v18 Stacked Prompt / Response Card Deck (`CLIP` prompt deck / `NeuroCogMap` decks):
        Renders `n_cards - 1` cleanly offset rear cards behind a crisp foreground card inside
        a native borderless group strictly within `(x, y, w, h)` and returns front card `cid`
        so outgoing/incoming edges attach cleanly.
        """
        cid = cid or self._next_id("deck")
        n = max(2, min(6, int(n_cards)))
        dx_f, dy_f = float(dx), float(dy)
        span_x = abs(dx_f) * (n - 1)
        span_y = abs(dy_f) * (n - 1)
        fw = max(18.0, float(w) - span_x)
        fh = max(16.0, float(h) - span_y)
        fx = 0.0 if dx_f >= 0.0 else span_x
        fy = 0.0 if dy_f >= 0.0 else span_y

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, fw + span_x, fh + span_y, parent,
        )
        self.cells[-1].set("connectable", "0")

        for k in range(n - 1, 0, -1):
            bx = fx + k * dx_f
            by = fy + k * dy_f
            t_blend = 0.0 if n <= 2 else (1.0 - (k - 1) / float(n - 2)) * 0.35
            bf = _blend_hex(back_fill, fill, t_blend)
            bg_st = [
                "rounded=1",
                "arcSize=3",
                f"fillColor={bf}",
                f"strokeColor={stroke}",
                f"strokeWidth={max(0.70, float(stroke_width) - 0.05):g}",
                "role=decor",
                "stackBg=1",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_bg{k}", "", bg_st, bx, by, fw, fh, group_id)

        txt_toks = [
            tok if not tok.startswith("fontFamily=") else f"fontFamily={font_family}"
            for tok in self._text_style_tokens(font_color, font_size, False, "center", "middle", 3)
        ]
        front_st = [
            "rounded=1",
            "arcSize=3",
            "semanticKind=stacked_card_deck",
            f"stackDx={span_x if dx_f > 0 else 0.0:g}",
            f"stackDy={span_y if dy_f > 0 else 0.0:g}",
            f"stackDxNeg={span_x if dx_f < 0 else 0.0:g}",
            f"stackDyNeg={span_y if dy_f < 0 else 0.0:g}",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            f"strokeWidth={stroke_width:g}",
            *txt_toks,
        ]
        self._emit_vertex(cid, _normalize_html_label(front_label), front_st, fx, fy, fw, fh, group_id)
        return cid

    def add_unet_paired_stage(
        self,
        x: float,
        y: float,
        bar_w: float,
        bar_h: float,
        channels: Sequence[Any],
        res_labels: Optional[Sequence[str]] = None,
        mode: str = "encoder",
        fill: str = "#6C9AC7",
        concat_fill: str = "#FFFFFF",
        stroke: str = "#2C4A6B",
        stroke_width: float = 0.85,
        gap: float = 14,
        conv_arrow_color: str = "#1B3A7A",
        has_crop_box: bool = False,
        font_size: float = 8.5,
        cid: Optional[str] = None,
        parent: str = "1",
        *,
        final_conv_1x1: Optional[bool] = None,
        conv_1x1_color: str = "#246B65",
    ) -> Dict[str, Any]:
        """
        v18 Authentic Ronneberger et al. U-Net Fig. 1 Feature-Map Stage:
        - `mode="encoder"`: `len(channels)` blue slabs spaced by `gap` with `conv 3×3` arrows,
          centered channel headers, rotated vertical resolution labels, and optional dashed
          inner crop box (`has_crop_box=True`) on `last_id`.
        - `mode="decoder"`: white copied skip slab (`concat_id`, `concat_fill`) glued flush
          (`0 px` gap!) to the left of the blue up-conv slab (`first_id`), followed by `conv 3×3`
          arrows to subsequent slabs (plus optional teal `conv 1×1` output arrow).
        - `mode="bottleneck"`: horizontal paired bottleneck slabs.
        """
        mode_norm = (mode or "encoder").strip().lower()
        if mode_norm not in ("encoder", "decoder", "bottleneck"):
            raise ValueError(f"Unsupported U-Net stage mode {mode!r}; expected 'encoder', 'decoder', or 'bottleneck'")

        cid = cid or self._next_id("unet")
        ch_list = list(channels) if channels else [64, 64]
        n_ch = len(ch_list)
        bw, bh, g = float(bar_w), float(bar_h), float(gap)

        if mode_norm == "decoder":
            total_w = 2.0 * bw + max(0, n_ch - 1) * (g + bw)
        else:
            total_w = n_ch * bw + max(0, n_ch - 1) * g

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, total_w, bh, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "role=zone", "semanticKind=unet_stage"],
            0.0, 0.0, total_w, bh, group_id,
        )

        slab_ids: List[str] = []
        slab_xs: List[float] = []
        concat_id: Optional[str] = None
        crop_id: Optional[str] = None
        upconv_id: Optional[str] = None

        def _make_slab(sid: str, sx_rel: float, sfill: str) -> str:
            st = [
                "rounded=0",
                "semanticKind=unet_slab",
                f"fillColor={sfill}",
                f"strokeColor={stroke}",
                f"strokeWidth={stroke_width:g}",
                "shadow=0",
            ]
            return self._emit_vertex(sid, "", st, sx_rel, 0.0, bw, bh, group_id)

        if mode_norm == "decoder":
            concat_id = _make_slab(f"{cid}_concat", 0.0, concat_fill)
            for idx in range(n_ch):
                sx_i = bw if idx == 0 else (2.0 * bw + idx * g + (idx - 1) * bw)
                sid = _make_slab(f"{cid}_s{idx}", sx_i, fill)
                slab_ids.append(sid)
                slab_xs.append(sx_i)
            upconv_id = slab_ids[0]
            first_id = upconv_id
            last_id = slab_ids[-1]
        else:
            for idx in range(n_ch):
                sx_i = idx * (bw + g)
                sid = _make_slab(f"{cid}_s{idx}", sx_i, fill)
                slab_ids.append(sid)
                slab_xs.append(sx_i)
            first_id = slab_ids[0]
            last_id = slab_ids[-1]

        # Detect optional final conv 1x1 output arrow in decoder mode (e.g. [64, 64, 64, 2])
        def _as_int_ch(v: Any) -> Optional[int]:
            try:
                return int(str(v).strip())
            except (ValueError, TypeError):
                return None

        use_1x1 = False
        if mode_norm == "decoder" and n_ch >= 2:
            if final_conv_1x1 is True:
                use_1x1 = True
            elif final_conv_1x1 is None and n_ch >= 3:
                c_last = _as_int_ch(ch_list[-1])
                c_prev = _as_int_ch(ch_list[-2])
                if c_last is not None and c_prev is not None and c_last <= 4 and c_prev >= 16:
                    use_1x1 = True

        # Conv 3x3 (and optional trailing 1x1) arrows between slabs
        for idx in range(len(slab_ids) - 1):
            is_last_1x1 = use_1x1 and (idx == len(slab_ids) - 2)
            acol = conv_1x1_color if is_last_1x1 else conv_arrow_color
            self.add_edge(
                slab_ids[idx],
                slab_ids[idx + 1],
                exit_xy=(1.0, 0.5),
                entry_xy=(0.0, 0.5),
                stroke=acol,
                stroke_width=1.15,
                end_arrow="block",
                end_size=3.8,
                rounded=False,
                cid=f"{cid}_conv_{idx}",
                parent=group_id,
            )

        # Optional dashed inner crop rectangle on rightmost encoder slab (parented to last_id so skip edges never cross!)
        if has_crop_box and mode_norm == "encoder":
            ix = max(1.5, min(3.0, bw * 0.18))
            iy = max(4.0, min(12.0, bh * 0.14))
            cw_in = max(3.0, bw - 2.0 * ix)
            ch_in = max(6.0, bh - 2.0 * iy)
            fcl = _hex_chroma_lum(fill)
            crop_stroke = stroke if (fcl is not None and fcl[1] > 0.68) else "#FFFFFF"
            crop_id = f"{cid}_crop"
            cst = [
                "rounded=0",
                "fillColor=none",
                f"strokeColor={crop_stroke}",
                "strokeWidth=0.95",
                "dashed=1",
                "dashPattern=3 2",
                "role=decor",
                "shadow=0",
            ]
            self._emit_vertex(crop_id, "", cst, ix, iy, cw_in, ch_in, last_id)

        # Channel count labels cleanly centered ABOVE each slab
        ch_fs = float(font_size)
        ch_h = max(12.0, ch_fs + 3.5)
        ch_y_rel = max(-float(y) + 1.0, -ch_h - 1.0)
        for idx, ch_val in enumerate(ch_list):
            if mode_norm == "decoder" and idx == 0:
                if isinstance(ch_val, (tuple, list)) and len(ch_val) >= 2:
                    for sub_i, sub_v in enumerate(ch_val[:2]):
                        txt_s = str(sub_v)
                        ew_s = float(estimate_text_box_fit(txt_s, 400.0, ch_h, font_size=ch_fs, wrap=False)["est_w"])
                        lw_s = max(bw + 4.0, ew_s + 4.0)
                        cx_s = (sub_i * bw) + bw * 0.5
                        self.add_text(
                            cx_s - lw_s * 0.5, ch_y_rel, lw_s, ch_h, txt_s,
                            cid=f"{cid}_ch_0_{sub_i}", parent=group_id, font_color="#111111",
                            font_size=ch_fs, bold=False, align="center", valign="bottom", role="decor",
                        )
                    continue
                txt_s = str(ch_val)
                ew_s = float(estimate_text_box_fit(txt_s, 400.0, ch_h, font_size=ch_fs, wrap=False)["est_w"])
                lw_s = max(2.0 * bw + 6.0, ew_s + 6.0)
                cx_s = bw  # center over flush [white | blue] pair
            else:
                txt_s = str(ch_val)
                ew_s = float(estimate_text_box_fit(txt_s, 400.0, ch_h, font_size=ch_fs, wrap=False)["est_w"])
                lw_s = max(bw + 8.0, ew_s + 6.0)
                cx_s = slab_xs[idx] + bw * 0.5
            lx_s = max(-float(x) + 1.0, min(float(self.width) - float(x) - lw_s - 1.0, cx_s - lw_s * 0.5))
            self.add_text(
                lx_s, ch_y_rel, lw_s, ch_h, txt_s,
                cid=f"{cid}_ch_{idx}", parent=group_id, font_color="#111111",
                font_size=ch_fs, bold=False, align="center", valign="bottom", role="decor",
            )

        # Rotated vertical spatial resolution labels aligned cleanly at bottom-left of slabs
        if res_labels:
            # Uniform crisp resolution font size across all stages (prevents multi-tier font sprawl)
            rfs = max(6.8, round(ch_fs - 1.7, 1))
            rot_w = max(9.0, rfs + 2.0)
            placed_bot_spans: List[Tuple[float, float]] = []
            for idx, raw_res in enumerate(res_labels):
                if idx >= len(slab_xs) or not raw_res:
                    continue
                res_txt = _normalize_html_label(str(raw_res))
                est_len = float(estimate_text_box_fit(res_txt, 400.0, 20.0, font_size=rfs, wrap=False)["est_w"]) + 1.0
                anchor_x = 0.0 if (mode_norm == "decoder" and idx == 0) else slab_xs[idx]

                fits_lower_half = (est_len <= bh * 0.5 - 0.5)
                can_vert_left = (idx == 0) and (float(x) - rot_w - 1.5 >= 1.0) and (
                    (mode_norm != "decoder") or fits_lower_half
                )
                can_vert_gap = (idx >= 1) and (g >= rot_w + 2.0) and fits_lower_half

                if can_vert_left:
                    rx_rel = -rot_w - 1.5
                    if bh >= est_len:
                        ry_rel = bh - est_len
                        va_rot = "bottom"
                    else:
                        ry_rel = max(-float(y) + 1.0, (bh - est_len) * 0.5)
                        va_rot = "middle"
                    st_rot = [
                        "text",
                        "horizontal=0",
                        "fillColor=none",
                        "strokeColor=none",
                        "role=decor",
                        *self._text_style_tokens("#374151", rfs, False, "center", va_rot, 0),
                    ]
                    self._emit_vertex(f"{cid}_res_{idx}", res_txt, st_rot, rx_rel, ry_rel, rot_w, est_len, group_id)
                elif can_vert_gap:
                    rx_rel = anchor_x - rot_w - 1.5
                    ry_rel = bh - est_len
                    st_rot = [
                        "text",
                        "horizontal=0",
                        "fillColor=none",
                        "strokeColor=none",
                        "role=decor",
                        *self._text_style_tokens("#374151", rfs, False, "center", "bottom", 0),
                    ]
                    self._emit_vertex(f"{cid}_res_{idx}", res_txt, st_rot, rx_rel, ry_rel, rot_w, est_len, group_id)
                else:
                    # Very short slab fallback: clean horizontal label below slab (skip if overlapping previous below label)
                    lw_b = max(bw + 10.0, est_len + 4.0)
                    lh_b = max(11.0, rfs + 3.0)
                    cx_b = bw if (mode_norm == "decoder" and idx == 0) else (slab_xs[idx] + bw * 0.5)
                    bx0 = max(-float(x) + 1.0, min(float(self.width) - float(x) - lw_b - 1.0, cx_b - lw_b * 0.5))
                    bx1 = bx0 + lw_b
                    if any(not (bx1 + 1.5 <= s0 or bx0 - 1.5 >= s1) for (s0, s1) in placed_bot_spans):
                        continue
                    by_b = min(float(self.height) - float(y) - lh_b - 1.0, bh + 1.5)
                    self.add_text(
                        bx0, by_b, lw_b, lh_b, res_txt,
                        cid=f"{cid}_res_{idx}", parent=group_id, font_color="#374151",
                        font_size=rfs, bold=False, align="center", valign="top", role="decor",
                    )
                    placed_bot_spans.append((bx0, bx1))

        return {
            "group_id": group_id,
            "anchor_id": cid,
            "first_id": first_id,
            "last_id": last_id,
            "crop_id": crop_id,
            "concat_id": concat_id,
            "upconv_id": upconv_id,
            "slab_ids": slab_ids,
            "bbox": (float(x), float(y), float(total_w), float(bh)),
        }

    def add_isometric_plane_stack(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        n_planes: int = 5,
        skew_x: float = 16,
        dy: float = 9,
        fills: Optional[Sequence[str]] = None,
        stroke: str = "#4B5563",
        stroke_width: float = 0.85,
        side_label: str = "LLM Layers",
        font_size: float = 9.0,
        cid: Optional[str] = None,
        parent: str = "1",
        *,
        label_pos: str = "bottom",
    ) -> str:
        """
        v18 Tilted Isometric Stacked Parallelogram Layers (`NeuroCogMap Fig. 1c / 3a`):
        Replaces flat boxes for Transformer / LLM layer stacks with `n_planes` native Draw.io
        parallelogram planes rendered with crisp 3D rim thickness in `toolkit_svg`. Returns anchor `cid`.
        """
        cid = cid or self._next_id("isostk")
        n = max(2, min(12, int(n_planes)))
        wf, hf = float(w), float(h)
        rim = 2.2
        max_dy = max(3.5, (hf - rim - 12.0) / float(n - 1))
        eff_dy = min(float(dy), max_dy)
        plane_h = max(12.0, hf - rim - (n - 1) * eff_dy)
        eff_skew = min(float(skew_x), wf * 0.42)

        default_fills = ("#E5E7EB", "#E9EEF4", "#E2ECF6", "#D8E6F4", "#CEE0F2")
        pal = list(fills) if fills else list(default_fills)

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, wf, hf, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "semanticKind=isometric_plane_stack"],
            0.0, 0.0, wf, hf, group_id,
        )

        # Emit bottom-to-top so upper isometric planes cleanly overlay lower planes
        for i in range(n):
            py_rel = (n - 1 - i) * eff_dy
            f_idx = int(round(i * (len(pal) - 1) / float(max(1, n - 1)))) if len(pal) > 1 else 0
            pfill = str(pal[min(f_idx, len(pal) - 1)])
            pst = [
                "shape=parallelogram",
                "perimeter=parallelogramPerimeter",
                "fixedSize=1",
                f"size={eff_skew:g}",
                "semanticKind=isometric_plane",
                f"isoRim={rim:g}",
                f"fillColor={pfill}",
                f"strokeColor={stroke}",
                f"strokeWidth={stroke_width:g}",
                "role=decor",
                "shadow=0",
            ]
            self._emit_vertex(f"{cid}_p{i}", "", pst, 0.0, py_rel, wf, plane_h, group_id)

        if side_label:
            lbl_html = _normalize_html_label(side_label)
            fit_l = estimate_text_box_fit(lbl_html, 400.0, 40.0, font_size=font_size, wrap=False)
            lw = max(wf * 0.85, float(fit_l["est_w"]) + 10.0)
            lh = max(13.0, float(fit_l["est_h"]) + 3.0)
            lpos = (label_pos or "bottom").strip().lower()
            if lpos == "top" or (lpos == "bottom" and float(y) + hf + lh + 2.5 > float(self.height) - 1.0):
                lx = max(-float(x) + 1.0, min(float(self.width) - float(x) - lw - 1.0, (wf - lw) * 0.5))
                ly = max(-float(y) + 1.0, -lh - 2.0)
                al, va = "center", "bottom"
            elif lpos == "left":
                lw_s = float(fit_l["est_w"]) + 8.0
                lx = max(-float(x) + 1.0, -lw_s - 4.0)
                ly = (hf - lh) * 0.5
                lw, al, va = lw_s, "right", "middle"
            elif lpos == "right":
                lw_s = float(fit_l["est_w"]) + 8.0
                lx = min(float(self.width) - float(x) - lw_s - 1.0, wf + 4.0)
                ly = (hf - lh) * 0.5
                lw, al, va = lw_s, "left", "middle"
            else:  # "bottom"
                lx = max(-float(x) + 1.0, min(float(self.width) - float(x) - lw - 1.0, (wf - lw) * 0.5))
                ly = hf + 2.5
                al, va = "center", "top"
            self.add_text(
                lx, ly, lw, lh, lbl_html,
                cid=f"{cid}_lbl", parent=group_id, font_color="#111111",
                font_size=font_size, bold=False, align=al, valign=va, role="decor",
            )
        return cid

    def add_isometric_hierarchy_pyramid(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        tiers: Sequence[Dict[str, Any]],
        stroke: str = "#374151",
        stroke_width: float = 0.90,
        font_size: float = 9.2,
        cid: Optional[str] = None,
        parent: str = "1",
        *,
        label_mode: str = "auto",
    ) -> Dict[str, Any]:
        """
        v18 Tilted 3D Isometric Cognitive Hierarchy Pyramid (`NeuroCogMap Fig. 1c / 3a`):
        Stacks `len(tiers)` tapered 3D diamond/rhombus strata bottom-to-top with shaded bevel
        rims and clean right-aligned leader labels (or centered on-plane labels in compact widths).
        """
        cid = cid or self._next_id("isopyr")
        t_list = list(tiers) if tiers else [
            {"label": "Perception Layer", "fill": "#B5D5B8"},
            {"label": "Representation Layer", "fill": "#EDE3B9"},
            {"label": "Abstraction Layer", "fill": "#E6BFC9"},
            {"label": "Application Layer", "fill": "#B8D6D8"},
        ]
        n = len(t_list)
        wf, hf = float(w), float(h)

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, wf, hf, parent,
        )
        self.cells[-1].set("connectable", "0")
        self._emit_vertex(
            cid,
            "",
            ["rounded=0", "fillColor=none", "strokeColor=none", "semanticKind=isometric_pyramid"],
            0.0, 0.0, wf, hf, group_id,
        )

        max_lbl_w = max(
            (
                float(estimate_text_box_fit(_normalize_html_label(str(t.get("label", ""))), 500.0, 30.0, font_size=font_size, wrap=False)["est_w"])
                for t in t_list
            ),
            default=0.0,
        )
        lmode = (label_mode or "auto").strip().lower()
        use_right_labels = (lmode == "right") or (lmode == "auto" and wf >= max_lbl_w + 86.0)

        if use_right_labels:
            leader_gap = 14.0
            lbl_col_w = min(wf * 0.54, max(62.0, max_lbl_w + 10.0))
            pyr_w = max(62.0, wf - lbl_col_w - leader_gap)
            pyr_cx = pyr_w * 0.5
            lbl_x = pyr_w + leader_gap
            lbl_w = max(40.0, wf - lbl_x)
        else:
            pyr_w = wf
            pyr_cx = wf * 0.5
            lbl_x, lbl_w = 0.0, wf

        rim = max(3.5, min(6.0, hf * 0.045))
        fracs = [1.0 - 0.42 * (i / float(max(1, n - 1))) for i in range(n)]
        dws = [pyr_w * fr for fr in fracs]
        dhs = [min(dw * 0.38, hf * 0.34) for dw in dws]

        cy_bot = hf - 2.0 - rim - dhs[0] * 0.5
        cy_top = 2.0 + dhs[-1] * 0.5
        if cy_bot < cy_top:
            cy_bot = cy_top = hf * 0.5

        tier_ids: List[str] = []
        label_ids: List[str] = []

        # Emit bottom-to-top so upper tiers naturally layer above lower tiers
        for i, t_item in enumerate(t_list):
            t_lbl = _normalize_html_label(str(t_item.get("label", f"Tier {i + 1}")))
            t_fill = str(t_item.get("fill", "#DCE6F2"))
            dw_i, dh_i = dws[i], dhs[i]
            cy_i = cy_bot if n == 1 else (cy_bot - (cy_bot - cy_top) * (i / float(n - 1)))
            tx_i = pyr_cx - dw_i * 0.5
            ty_i = cy_i - dh_i * 0.5
            tid = f"{cid}_t{i}"

            tst = [
                "rhombus",
                "semanticKind=isometric_tier",
                f"isoRim={rim:g}",
                f"fillColor={t_fill}",
                f"strokeColor={stroke}",
                f"strokeWidth={stroke_width:g}",
                "role=decor",
                "shadow=0",
            ]
            if not use_right_labels:
                on_fs = min(font_size, max(7.2, dh_i * 0.42))
                tst.extend(self._text_style_tokens("#111111", on_fs, False, "center", "middle", 1))
                self._emit_vertex(tid, t_lbl, tst, tx_i, ty_i, dw_i, dh_i, group_id)
                tier_ids.append(tid)
                label_ids.append(tid)
            else:
                self._emit_vertex(tid, "", tst, tx_i, ty_i, dw_i, dh_i, group_id)
                tier_ids.append(tid)
                # Crisp hairline leader from right diamond vertex to aligned right label
                tip_x = pyr_cx + dw_i * 0.5
                self.add_free_edge(
                    (tip_x + 1.0, cy_i),
                    (lbl_x - 3.0, cy_i),
                    stroke="#6B7280",
                    stroke_width=0.75,
                    end_arrow="none",
                    rounded=False,
                    role="decor",
                    cid=f"{cid}_ldr_{i}",
                    parent=group_id,
                )
                self._emit_vertex(
                    f"{cid}_dot_{i}",
                    "",
                    ["ellipse", "aspect=fixed", f"fillColor={stroke}", "strokeColor=none", "role=decor", "shadow=0"],
                    tip_x - 1.5, cy_i - 1.5, 3.0, 3.0, group_id,
                )
                lh_i = max(14.0, font_size + 5.0)
                lid = self.add_text(
                    lbl_x,
                    max(0.0, min(hf - lh_i, cy_i - lh_i * 0.5)),
                    lbl_w,
                    lh_i,
                    t_lbl,
                    cid=f"{cid}_lbl_{i}",
                    parent=group_id,
                    font_color="#111111",
                    font_size=font_size,
                    bold=False,
                    align="left",
                    valign="middle",
                    role="decor",
                )
                label_ids.append(lid)

        return {
            "group_id": group_id,
            "anchor_id": cid,
            "tier_ids": tier_ids,
            "label_ids": label_ids,
            "bbox": (float(x), float(y), float(wf), float(hf)),
        }

    def add_transformer_block(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        role: str = "encoder",
        nx_label: str = "N×",
        font_size: float = 9.5,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> Dict[str, Any]:
        """
        v18 Authentic Vaswani et al. Transformer Fig. 1 `N×` Encoder / Decoder Block:
        Builds a bottom-to-top Transformer block inside a soft light-gray frame (`#F3F4F6`)
        with pastel semantic fills (`#FCE5CD` Attention, `#FFF2CC` Add & Norm, `#D9EAF7` FFN),
        3-way `Q/K/V` input forks, rounded residual skip wires (left on Encoder, right on Decoder),
        and addressable anchors (`in_id`, `out_id`, `cross_k_id`, `cross_v_id`, `frame_id`).
        """
        role_norm = (role or "encoder").strip().lower()
        if role_norm not in ("encoder", "decoder"):
            raise ValueError(f"Unsupported Transformer role {role!r}; expected 'encoder' or 'decoder'")

        cid = cid or self._next_id(f"xfmr_{role_norm[:3]}")
        wf, hf = float(w), float(h)
        is_enc = (role_norm == "encoder")

        group_id = f"{cid}_group"
        self._emit_vertex(
            group_id, "", ["group", "fillColor=none", "strokeColor=none", "role=decor"],
            x, y, wf, hf, parent,
        )
        self.cells[-1].set("connectable", "0")

        nx_gutter = 20.0 if nx_label else 0.0
        fx = nx_gutter if is_enc else 0.0
        fw = max(90.0, wf - nx_gutter)
        frame_id = f"{cid}_frame"
        fst = [
            "rounded=1",
            "arcSize=4",
            "role=zone",
            "semanticKind=transformer_block",
            "fillColor=#F3F4F6",
            "strokeColor=#9CA3AF",
            "strokeWidth=0.95",
            "shadow=0",
        ]
        self._emit_vertex(frame_id, "", fst, fx, 0.0, fw, hf, group_id)

        if nx_label:
            nxl_x = 0.0 if is_enc else (fw + 2.0)
            self.add_text(
                nxl_x, hf * 0.5 - 10.0, max(16.0, nx_gutter - 2.0), 20.0,
                _normalize_html_label(nx_label),
                cid=f"{cid}_nx", parent=group_id, font_color="#374151",
                font_size=max(9.0, font_size + 0.5), bold=False,
                align="right" if is_enc else "left", valign="middle", role="decor",
            )

        skip_gutter = max(15.0, min(24.0, fw * 0.14))
        side_pad = max(7.0, min(11.0, fw * 0.065))
        bx = fx + (skip_gutter if is_enc else side_pad)
        bw = max(68.0, fw - skip_gutter - side_pad)
        bcx = bx + bw * 0.5
        skip_x = (fx + skip_gutter * 0.44) if is_enc else (bx + bw + skip_gutter * 0.56)
        an_skip_port = (0.0, 0.5) if is_enc else (1.0, 0.5)

        wire_col = "#374151"
        box_stroke = "#374151"
        fill_attn = "#FCE5CD"
        fill_norm = "#FFF2CC"
        fill_ffn = "#D9EAF7"

        # Adaptive font sizing so sublayer labels fit crisply inside `bw` with zero crowding
        sub_fs = float(font_size)
        longest_lbl = "Masked Multi-Head<br/>Attention" if not is_enc else "Multi-Head<br/>Attention"
        for _ in range(6):
            fit_t = estimate_text_box_fit(longest_lbl, bw, 36.0, font_size=sub_fs, wrap=False)
            if float(fit_t["h_fill"]) <= 0.78 or sub_fs <= 7.6:
                break
            sub_fs = round(sub_fs - 0.35, 2)

        def _emit_sublayer(sid: str, sy_top: float, sh_box: float, lbl: str, sfill: str) -> str:
            st = [
                "rounded=1",
                "arcSize=3",
                "semanticKind=transformer_sublayer",
                f"fillColor={sfill}",
                f"strokeColor={box_stroke}",
                "strokeWidth=0.85",
                "shadow=0",
                *self._text_style_tokens("#111111", sub_fs, False, "center", "middle", 2),
            ]
            return self._emit_vertex(sid, lbl, st, bx, sy_top, bw, sh_box, group_id)

        def _emit_pin(pid: str, px_c: float, py_c: float, visible: bool = False) -> str:
            r_p = 1.6 if visible else 1.5
            pst = [
                "ellipse",
                "aspect=fixed",
                f"fillColor={wire_col if visible else 'none'}",
                "strokeColor=none",
                "role=decor",
                "shadow=0",
            ]
            return self._emit_vertex(pid, "", pst, px_c - r_p, py_c - r_p, 2.0 * r_p, 2.0 * r_p, group_id)

        def _draw_qkv_fork(src_pin: str, attn_id: str, split_y: float) -> None:
            for j_i, port_x in enumerate((0.22, 0.50, 0.78)):
                tx_p = bx + bw * port_x
                is_mid = abs(tx_p - bcx) < 1.0
                wps = None if is_mid else [(tx_p, split_y)]
                ex_pt = (0.5, 0.0) if is_mid else ((0.0, 0.5) if port_x < 0.5 else (1.0, 0.5))
                self.add_edge(
                    src_pin,
                    attn_id,
                    exit_xy=ex_pt,
                    entry_xy=(port_x, 1.0),
                    waypoints=wps,
                    stroke=wire_col,
                    stroke_width=0.90,
                    end_arrow="block",
                    end_size=3.8,
                    rounded=True,
                    cid=f"{cid}_qkv_{src_pin}_{j_i}",
                    parent=group_id,
                )
                self.cells[-1].attrib["style"] += "semanticKind=fork_fan_edge;"

        def _draw_residual_skip(src_pin: str, an_id: str, split_y: float, an_cy: float, tag: str) -> None:
            self.add_edge(
                src_pin,
                an_id,
                exit_xy=(0.0, 0.5) if is_enc else (1.0, 0.5),
                entry_xy=an_skip_port,
                waypoints=[(skip_x, split_y), (skip_x, an_cy)],
                stroke=wire_col,
                stroke_width=0.90,
                end_arrow="block",
                end_size=3.8,
                rounded=True,
                cid=f"{cid}_skip_{tag}",
                parent=group_id,
            )
            self.cells[-1].attrib["style"] += "semanticKind=skip_arc;"

        sublayer_ids: List[str] = []
        cross_k_id: Optional[str] = None
        cross_v_id: Optional[str] = None

        if is_enc:
            # 2 sublayers bottom-to-top: [MHA -> AN1] -> [FFN -> AN2]
            top_pad = max(8.0, hf * 0.045)
            bot_cor = max(18.0, hf * 0.11)
            mid_cor = max(18.0, hf * 0.11)
            tight_g = max(8.0, hf * 0.055)
            avail_h = max(84.0, hf - top_pad - bot_cor - mid_cor - 2.0 * tight_g)
            h_an = max(18.0, min(25.0, avail_h * 0.21))
            h_sub = max(28.0, min(38.0, (avail_h - 2.0 * h_an) * 0.5))
            used_h = top_pad + bot_cor + mid_cor + 2.0 * tight_g + 2.0 * h_an + 2.0 * h_sub
            extra = max(0.0, hf - used_h)
            mid_cor += extra * 0.50
            bot_cor += extra * 0.30
            top_pad += extra * 0.20

            y_an2 = top_pad
            y_ffn = y_an2 + h_an + tight_g
            y_an1 = y_ffn + h_sub + mid_cor
            y_mha = y_an1 + h_an + tight_g

            id_mha = _emit_sublayer(f"{cid}_mha", y_mha, h_sub, "Multi-Head<br/>Attention", fill_attn)
            id_an1 = _emit_sublayer(f"{cid}_an1", y_an1, h_an, "Add &amp; Norm", fill_norm)
            id_ffn = _emit_sublayer(f"{cid}_ffn", y_ffn, h_sub, "Feed<br/>Forward", fill_ffn)
            id_an2 = _emit_sublayer(f"{cid}_an2", y_an2, h_an, "Add &amp; Norm", fill_norm)
            sublayer_ids = [id_mha, id_an1, id_ffn, id_an2]

            split_y1 = min(hf - 5.0, y_mha + h_sub + bot_cor * 0.58)
            split_y2 = y_ffn + h_sub + mid_cor * 0.50
            in_id = _emit_pin(f"{cid}_in", bcx, split_y1, visible=True)
            mid_pin = _emit_pin(f"{cid}_mid", bcx, split_y2, visible=True)

            _draw_qkv_fork(in_id, id_mha, split_y1)
            _draw_residual_skip(in_id, id_an1, split_y1, y_an1 + h_an * 0.5, "1")
            self.add_edge(
                id_mha, id_an1, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_mha_an1", parent=group_id,
            )
            self.add_edge(
                id_an1, mid_pin, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_arrow="none", rounded=False,
                cid=f"{cid}_e_an1_mid", parent=group_id,
            )
            self.add_edge(
                mid_pin, id_ffn, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_mid_ffn", parent=group_id,
            )
            _draw_residual_skip(mid_pin, id_an2, split_y2, y_an2 + h_an * 0.5, "2")
            self.add_edge(
                id_ffn, id_an2, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_ffn_an2", parent=group_id,
            )
            out_id = id_an2
        else:
            # 3 sublayers bottom-to-top: [Masked MHA -> AN1] -> [Cross MHA -> AN2] -> [FFN -> AN3]
            top_pad = max(7.0, hf * 0.032)
            bot_cor = max(16.0, hf * 0.08)
            mid_cor = max(16.0, hf * 0.08)
            tight_g = max(7.0, hf * 0.038)
            avail_h = max(126.0, hf - top_pad - bot_cor - 2.0 * mid_cor - 3.0 * tight_g)
            h_an = max(17.0, min(23.0, avail_h * 0.145))
            h_sub = max(26.0, min(35.0, (avail_h - 3.0 * h_an) / 3.0))
            used_h = top_pad + bot_cor + 2.0 * mid_cor + 3.0 * tight_g + 3.0 * h_an + 3.0 * h_sub
            extra = max(0.0, hf - used_h)
            mid_cor += extra * 0.34
            bot_cor += extra * 0.20
            top_pad += extra * 0.12

            y_an3 = top_pad
            y_ffn = y_an3 + h_an + tight_g
            y_an2 = y_ffn + h_sub + mid_cor
            y_xmha = y_an2 + h_an + tight_g
            y_an1 = y_xmha + h_sub + mid_cor
            y_mmha = y_an1 + h_an + tight_g

            id_mmha = _emit_sublayer(f"{cid}_mmha", y_mmha, h_sub, "Masked Multi-Head<br/>Attention", fill_attn)
            id_an1 = _emit_sublayer(f"{cid}_an1", y_an1, h_an, "Add &amp; Norm", fill_norm)
            id_xmha = _emit_sublayer(f"{cid}_xmha", y_xmha, h_sub, "Multi-Head<br/>Attention", fill_attn)
            id_an2 = _emit_sublayer(f"{cid}_an2", y_an2, h_an, "Add &amp; Norm", fill_norm)
            id_ffn = _emit_sublayer(f"{cid}_ffn", y_ffn, h_sub, "Feed<br/>Forward", fill_ffn)
            id_an3 = _emit_sublayer(f"{cid}_an3", y_an3, h_an, "Add &amp; Norm", fill_norm)
            sublayer_ids = [id_mmha, id_an1, id_xmha, id_an2, id_ffn, id_an3]

            split_y1 = min(hf - 5.0, y_mmha + h_sub + bot_cor * 0.58)
            # Route Add&Norm1 -> Query(0.78) low in the corridor so upper-left stays 100% open for Encoder K,V!
            split_y2 = y_an1 - max(5.5, min(9.0, mid_cor * 0.28))
            split_y3 = y_ffn + h_sub + mid_cor * 0.50
            in_id = _emit_pin(f"{cid}_in", bcx, split_y1, visible=True)
            mid1_pin = _emit_pin(f"{cid}_mid1", bcx, split_y2, visible=True)
            mid2_pin = _emit_pin(f"{cid}_mid2", bcx, split_y3, visible=True)

            # Addressable K and V cross-attention bottom ports kissing Cross-MHA bottom (zero crossings!)
            cross_k_id = self._emit_vertex(
                f"{cid}_cross_k", "",
                ["ellipse", "aspect=fixed", "fillColor=none", "strokeColor=none", "role=decor", "shadow=0"],
                bx + bw * 0.22 - 1.0, y_xmha + h_sub + 0.5, 2.0, 1.0, group_id,
            )
            cross_v_id = self._emit_vertex(
                f"{cid}_cross_v", "",
                ["ellipse", "aspect=fixed", "fillColor=none", "strokeColor=none", "role=decor", "shadow=0"],
                bx + bw * 0.50 - 1.0, y_xmha + h_sub + 0.5, 2.0, 1.0, group_id,
            )

            _draw_qkv_fork(in_id, id_mmha, split_y1)
            _draw_residual_skip(in_id, id_an1, split_y1, y_an1 + h_an * 0.5, "1")
            self.add_edge(
                id_mmha, id_an1, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_mmha_an1", parent=group_id,
            )
            self.add_edge(
                id_an1, mid1_pin, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_arrow="none", rounded=False,
                cid=f"{cid}_e_an1_m1", parent=group_id,
            )
            # Decoder self-attn output enters right Query (Q) port of Cross-Attention at 0.78
            self.add_edge(
                mid1_pin, id_xmha, (1.0, 0.5), (0.78, 1.0),
                waypoints=[(bx + bw * 0.78, split_y2)],
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=True,
                cid=f"{cid}_e_m1_xmha_q", parent=group_id,
            )
            _draw_residual_skip(mid1_pin, id_an2, split_y2, y_an2 + h_an * 0.5, "2")
            self.add_edge(
                id_xmha, id_an2, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_xmha_an2", parent=group_id,
            )
            self.add_edge(
                id_an2, mid2_pin, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_arrow="none", rounded=False,
                cid=f"{cid}_e_an2_m2", parent=group_id,
            )
            self.add_edge(
                mid2_pin, id_ffn, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_m2_ffn", parent=group_id,
            )
            _draw_residual_skip(mid2_pin, id_an3, split_y3, y_an3 + h_an * 0.5, "3")
            self.add_edge(
                id_ffn, id_an3, (0.5, 0.0), (0.5, 1.0),
                stroke=wire_col, stroke_width=0.90, end_size=3.8, rounded=False,
                cid=f"{cid}_e_ffn_an3", parent=group_id,
            )
            out_id = id_an3

        return {
            "group_id": group_id,
            "frame_id": frame_id,
            "in_id": in_id,
            "out_id": out_id,
            "cross_k_id": cross_k_id,
            "cross_v_id": cross_v_id,
            "sublayer_ids": sublayer_ids,
            "bbox": (float(x), float(y), float(wf), float(hf)),
        }

    def add_sine_pe_node(
        self,
        x: float,
        y: float,
        size: float = 22,
        stroke: str = "#1F2937",
        fill: str = "#FFFFFF",
        label: str = "Positional\nEncoding",
        label_side: str = "left",
        font_size: float = 9.0,
        cid: Optional[str] = None,
        parent: str = "1",
    ) -> str:
        """
        v18 Iconic Transformer Circular Sine-Wave Positional Encoding Node (`∿`):
        Native Draw.io `ellipse` cell rendered with a crisp cubic-Bezier full-period sine
        wave inside the circle in `toolkit_svg` plus cleanly aligned label on `label_side`.
        Returns the circle node `cid`.
        """
        cid = cid or self._next_id("sinepe")
        sz = float(size)
        st = [
            "ellipse",
            "aspect=fixed",
            "semanticKind=sine_pe_node",
            f"fillColor={fill}",
            f"strokeColor={stroke}",
            "strokeWidth=1.0",
            "shadow=0",
            *self._text_style_tokens(stroke, max(10.0, sz * 0.56), False, "center", "middle", 0),
        ]
        self._emit_vertex(cid, "∿", st, x, y, sz, sz, parent)

        if label:
            lbl_html = _normalize_html_label(label)
            fit_l = estimate_text_box_fit(lbl_html, 400.0, 60.0, font_size=font_size, wrap=False)
            lw = max(36.0, float(fit_l["est_w"]) + 8.0)
            lh = max(14.0, float(fit_l["est_h"]) + 4.0)
            side = (label_side or "left").strip().lower()
            ox_par, oy_par = (0.0, 0.0)
            if parent not in ("", "0", "1") and parent in self._cell_boxes:
                px_p, py_p, _, _ = self._resolve_bbox(parent)
                ox_par, oy_par = px_p, py_p
            if side == "right":
                lx, ly, al, va = float(x) + sz + 4.0, float(y) + (sz - lh) * 0.5, "left", "middle"
            elif side == "top":
                lx, ly, al, va = float(x) + (sz - lw) * 0.5, float(y) - lh - 3.0, "center", "bottom"
            elif side == "bottom":
                lx, ly, al, va = float(x) + (sz - lw) * 0.5, float(y) + sz + 3.0, "center", "top"
            else:  # "left"
                lx, ly, al, va = float(x) - lw - 4.0, float(y) + (sz - lh) * 0.5, "right", "middle"
            lx = max(1.0 - ox_par, min(float(self.width) - ox_par - lw - 1.0, lx))
            ly = max(1.0 - oy_par, min(float(self.height) - oy_par - lh - 1.0, ly))
            self.add_text(
                lx, ly, lw, lh, lbl_html,
                cid=f"{cid}_lbl", parent=parent, font_color="#111111",
                font_size=font_size, bold=False, align=al, valign=va, role="decor",
            )
        return cid

    # --------------------------------------------------------------------------
    # 7. v19 Law 23 Strict Straight / Manhattan Orthogonal / Uniform-Curvature Connectors
    # --------------------------------------------------------------------------
    def _cell_style_map(self) -> Dict[str, Dict[str, str]]:
        return {el.attrib["id"]: parse_style(el.attrib.get("style", "")) for el in self.cells if "id" in el.attrib}

    def _cell_anchor_world(
        self, cid: str, fx: float, fy: float, st_map: Optional[Dict[str, Dict[str, str]]] = None,
    ) -> Tuple[float, float]:
        bx, by, bw, bh = self._resolve_bbox(cid)
        st = (st_map.get(cid, {}) if st_map is not None else self._cell_style_map().get(cid, {}))
        return _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, fx, fy)

    def _usable_side_coord_band(
        self, cid: str, side: str, st: Mapping[str, str],
    ) -> Tuple[float, float, float]:
        """Return achievable `(lo, hi, center)` world Y (left/right) or world X (top/bottom) on `cid`."""
        bx, by, bw, bh = self._resolve_bbox(cid)
        is_horiz_side = side in ("left", "right")
        fx_fixed = 1.0 if side == "right" else 0.0
        fy_fixed = 1.0 if side == "bottom" else 0.0
        if "rhombus" in st:
            t_lo, t_hi = 0.5, 0.5
        elif "ellipse" in st:
            r_perp = 0.5 * (bh if is_horiz_side else bw)
            max_dt = min(
                0.22,
                0.5 * math.sqrt(max(0.0, 1.0 - (max(0.0, r_perp - 1.0) / max(1.0, r_perp)) ** 2)),
            )
            t_lo, t_hi = 0.5 - max_dt, 0.5 + max_dt
        else:
            span = bh if is_horiz_side else bw
            t_pad = min(0.18, 2.5 / max(8.0, span))
            t_lo, t_hi = t_pad, 1.0 - t_pad

        if is_horiz_side:
            c0 = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, fx_fixed, t_lo)[1]
            c1 = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, fx_fixed, t_hi)[1]
            cm = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, fx_fixed, 0.5)[1]
        else:
            c0 = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, t_lo, fy_fixed)[0]
            c1 = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, t_hi, fy_fixed)[0]
            cm = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, 0.5, fy_fixed)[0]
        return (min(c0, c1), max(c0, c1), cm)

    def _solve_side_port(
        self, cid: str, side: str, target_coord: float, st: Mapping[str, str],
    ) -> Tuple[Tuple[float, float], Tuple[float, float]]:
        """Invert `_shape_anchor` on `side` so the rendered port lands on exact `target_coord`."""
        bx, by, bw, bh = self._resolve_bbox(cid)
        is_horiz_side = side in ("left", "right")
        fx_fixed = 1.0 if side == "right" else 0.0
        fy_fixed = 1.0 if side == "bottom" else 0.0
        lo, hi = 0.0, 1.0
        if "rhombus" in st:
            lo = hi = 0.5
        for _ in range(32):
            mid = 0.5 * (lo + hi)
            pt = (
                _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, fx_fixed, mid)
                if is_horiz_side
                else _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, mid, fy_fixed)
            )
            val = pt[1] if is_horiz_side else pt[0]
            if val < target_coord:
                lo = mid
            else:
                hi = mid
        t_best = round(0.5 * (lo + hi), 6)
        port = (fx_fixed, t_best) if is_horiz_side else (t_best, fy_fixed)
        ach = _shape_anchor_for_rect_and_style(bx, by, bw, bh, st, port[0], port[1])
        return port, ach

    def _collect_routing_obstacles(
        self, src_id: str, dst_id: str, st_map: Dict[str, Dict[str, str]],
    ) -> Tuple[List[Tuple[float, float, float, float]], List[Tuple[float, float, float, float]]]:
        """Collect module obstacle boxes and existing text/badge boxes excluding src/dst & ancestors."""
        def _anc_chain(cell_id: str) -> set:
            out = {cell_id}
            cur = cell_id
            while cur in self._cell_boxes:
                par_id = self._cell_boxes[cur][4]
                if par_id in ("", "0", "1") or par_id in out:
                    break
                out.add(par_id)
                cur = par_id
            return out

        skip_ids = _anc_chain(src_id) | _anc_chain(dst_id)
        for ocid in list(self._cell_boxes.keys()):
            if ocid.startswith(f"{src_id}_") or ocid.startswith(f"{dst_id}_"):
                skip_ids.add(ocid)
        sx, sy, sw, sh = self._resolve_bbox(src_id)
        dx, dy, dw, dh = self._resolve_bbox(dst_id)

        obs_boxes: List[Tuple[float, float, float, float]] = []
        txt_boxes: List[Tuple[float, float, float, float]] = []
        cell_val_map = {el.attrib["id"]: el.attrib.get("value", "") for el in self.cells if "id" in el.attrib}

        for ocid in self._cell_boxes:
            if ocid in skip_ids:
                continue
            ost = st_map.get(ocid, {})
            if ost.get("group") == "1" or ost.get("extrudeBg") == "1" or ost.get("stackBg") == "1" or ost.get("deckBg") == "1":
                continue
            bx, by, bw, bh = self._resolve_bbox(ocid)
            if bw <= 0.5 or bh <= 0.5:
                continue
            if (bx <= sx + 0.5 and by <= sy + 0.5 and bx + bw >= sx + sw - 0.5 and by + bh >= sy + sh - 0.5) or (
                bx <= dx + 0.5 and by <= dy + 0.5 and bx + bw >= dx + dw - 0.5 and by + bh >= dy + dh - 0.5
            ):
                continue
            role_o = ost.get("role", "")
            if "text" in ost or role_o in ("badge", "subcaption"):
                if cell_val_map.get(ocid, "").strip() or role_o == "badge":
                    txt_boxes.append((bx, by, bw, bh))
                continue
            if role_o in ("zone", "divider", "decor"):
                if cell_val_map.get(ocid, "").strip():
                    txt_boxes.append((bx, by, bw, bh))
                continue
            obs_boxes.append((bx, by, bw, bh))
        return obs_boxes, txt_boxes

    def add_orthogonal_edge(
        self,
        src_id: str,
        dst_id: str,
        label: str = "",
        *,
        orientation: str = "auto",
        channel_pos: Optional[float] = None,
        stroke: str = "#1F2937",
        stroke_width: float = 0.95,
        dashed: bool = False,
        end_arrow: str = "block",
        start_arrow: str = "none",
        end_size: float = 4.5,
        label_font_size: float = 9.5,
        label_bg: str = "#FFFFFF",
        cid: Optional[str] = None,
        parent: str = "1",
        label_color: Optional[str] = None,
        label_italic: bool = False,
        rounded: bool = True,
        exit_xy: Optional[Tuple[float, float]] = None,
        entry_xy: Optional[Tuple[float, float]] = None,
        role: str = "",
        edge_semantics: str = "",
    ) -> str:
        """
        v19 Law 23 Strict Straight / 90-Degree Manhattan Orthogonal Connector:
          - Priority 1 (Pure Straight Axis-Aligned Line): When `src_id` and `dst_id` share a
            vertical band (`overlap_y >= 8 px`, horizontal flow) or horizontal band
            (`overlap_x >= 8 px`, vertical flow) and no sibling box blocks the straight corridor,
            automatically snaps `exit_xy` and `entry_xy` to the shared coordinate so the rendered
            connector is 100% pure horizontal (`dy == 0`) or pure vertical (`dx == 0`)!
          - Priority 2 (Strict 90° Manhattan Polyline): Otherwise routes an exact axis-aligned
            Z-, L-, or U-polyline (`|dx| == 0` or `|dy| == 0` on EVERY segment — zero oblique
            segments!) via `channel_pos` or an obstacle-clearing midpoint, placing `label` with
            opaque `label_bg` halo on the longest straight segment clear of corners and borders.
        """
        st_map = self._cell_style_map()
        s_st = st_map.get(src_id, {})
        d_st = st_map.get(dst_id, {})
        sx, sy, sw, sh = self._resolve_bbox(src_id)
        dx, dy, dw, dh = self._resolve_bbox(dst_id)
        obs_boxes, txt_boxes = self._collect_routing_obstacles(src_id, dst_id, st_map)

        orient = (orientation or "auto").strip().lower()
        valid_orients = (
            "auto", "horizontal", "h", "vertical", "v",
            "hv", "vh", "u_top", "u_bottom", "u_left", "u_right",
        )
        if orient not in valid_orients:
            raise ValueError(f"Unsupported orthogonal edge orientation {orientation!r}; expected one of {valid_orients}")

        def _poly_clear(pts_chk: Sequence[Tuple[float, float]], margin: float = 1.8) -> bool:
            for k in range(len(pts_chk) - 1):
                for (obx, oby, obw, obh) in obs_boxes:
                    if _seg_intersects_box(pts_chk[k], pts_chk[k + 1], obx, oby, obw, obh, margin=margin):
                        return False
            return True

        def _poly_txt_hits(pts_chk: Sequence[Tuple[float, float]]) -> int:
            hits = 0
            for k in range(len(pts_chk) - 1):
                for (tbx, tby, tbw, tbh) in txt_boxes:
                    if _seg_intersects_box(pts_chk[k], pts_chk[k + 1], tbx, tby, tbw, tbh, margin=1.0):
                        hits += 1
            return hits

        chosen_ex: Optional[Tuple[float, float]] = None
        chosen_en: Optional[Tuple[float, float]] = None
        chosen_wps: List[Tuple[float, float]] = []
        chosen_pts: List[Tuple[float, float]] = []

        # Visual facing edges accounting for stacked offsets
        sx_r = self._cell_anchor_world(src_id, 1.0, 0.5, st_map)[0]
        sx_l = self._cell_anchor_world(src_id, 0.0, 0.5, st_map)[0]
        sy_b = self._cell_anchor_world(src_id, 0.5, 1.0, st_map)[1]
        sy_t = self._cell_anchor_world(src_id, 0.5, 0.0, st_map)[1]
        dx_r = self._cell_anchor_world(dst_id, 1.0, 0.5, st_map)[0]
        dx_l = self._cell_anchor_world(dst_id, 0.0, 0.5, st_map)[0]
        dy_b = self._cell_anchor_world(dst_id, 0.5, 1.0, st_map)[1]
        dy_t = self._cell_anchor_world(dst_id, 0.5, 0.0, st_map)[1]

        gap_lr = dx_l - sx_r
        gap_rl = sx_l - dx_r
        gap_tb = dy_t - sy_b
        gap_bt = sy_t - dy_b
        h_sep = max(gap_lr, gap_rl)
        v_sep = max(gap_tb, gap_bt)

        # ---- PRIORITY 1: Pure Straight Axis-Aligned Line (`dy == 0` or `dx == 0`) ----
        if channel_pos is None and exit_xy is None and entry_xy is None and src_id != dst_id:
            try_h_straight = orient in ("auto", "horizontal", "h") and h_sep >= -1.0
            try_v_straight = orient in ("auto", "vertical", "v") and v_sep >= -1.0
            # When both axes have separation (unlikely unless overlapping), prefer larger separation
            order_p1 = ["h", "v"] if h_sep >= v_sep else ["v", "h"]
            for axis_p1 in order_p1:
                if chosen_pts:
                    break
                if axis_p1 == "h" and try_h_straight:
                    raw_ov_y = min(sy + sh, dy + dh) - max(sy, dy)
                    if raw_ov_y >= 8.0:
                        s_side = "right" if gap_lr >= gap_rl else "left"
                        d_side = "left" if s_side == "right" else "right"
                        s_lo, s_hi, s_mid = self._usable_side_coord_band(src_id, s_side, s_st)
                        d_lo, d_hi, d_mid = self._usable_side_coord_band(dst_id, d_side, d_st)
                        ov_lo, ov_hi = max(s_lo, d_lo), min(s_hi, d_hi)
                        if ov_lo <= ov_hi + 0.5:
                            if ov_lo > ov_hi:
                                ov_lo = ov_hi = 0.5 * (ov_lo + ov_hi)
                            cands_y: List[float] = []
                            if abs(s_mid - d_mid) <= 0.5 and ov_lo - 0.2 <= 0.5 * (s_mid + d_mid) <= ov_hi + 0.2:
                                cands_y.append(0.5 * (s_mid + d_mid))
                            first_mid, second_mid = (s_mid, d_mid) if sh <= dh else (d_mid, s_mid)
                            for mc in (first_mid, second_mid, 0.5 * (ov_lo + ov_hi)):
                                if ov_lo - 0.1 <= mc <= ov_hi + 0.1:
                                    cands_y.append(min(ov_hi, max(ov_lo, mc)))
                            for fk in (0.35, 0.65, 0.20, 0.80):
                                cands_y.append(ov_lo + fk * (ov_hi - ov_lo))
                            for yc in cands_y:
                                p_ex, pt0 = self._solve_side_port(src_id, s_side, yc, s_st)
                                p_en, pt1 = self._solve_side_port(dst_id, d_side, yc, d_st)
                                if abs(pt0[1] - pt1[1]) <= 0.05 and _poly_clear([pt0, pt1], margin=1.8):
                                    if _poly_txt_hits([pt0, pt1]) == 0:
                                        chosen_ex, chosen_en, chosen_wps, chosen_pts = p_ex, p_en, [], [pt0, pt1]
                                        break
                            if not chosen_pts:
                                for yc in cands_y:
                                    p_ex, pt0 = self._solve_side_port(src_id, s_side, yc, s_st)
                                    p_en, pt1 = self._solve_side_port(dst_id, d_side, yc, d_st)
                                    if abs(pt0[1] - pt1[1]) <= 0.05 and _poly_clear([pt0, pt1], margin=1.8):
                                        chosen_ex, chosen_en, chosen_wps, chosen_pts = p_ex, p_en, [], [pt0, pt1]
                                        break

                elif axis_p1 == "v" and try_v_straight:
                    raw_ov_x = min(sx + sw, dx + dw) - max(sx, dx)
                    if raw_ov_x >= 8.0:
                        s_side = "bottom" if gap_tb >= gap_bt else "top"
                        d_side = "top" if s_side == "bottom" else "bottom"
                        s_lo, s_hi, s_mid = self._usable_side_coord_band(src_id, s_side, s_st)
                        d_lo, d_hi, d_mid = self._usable_side_coord_band(dst_id, d_side, d_st)
                        ov_lo, ov_hi = max(s_lo, d_lo), min(s_hi, d_hi)
                        if ov_lo <= ov_hi + 0.5:
                            if ov_lo > ov_hi:
                                ov_lo = ov_hi = 0.5 * (ov_lo + ov_hi)
                            cands_x: List[float] = []
                            if abs(s_mid - d_mid) <= 0.5 and ov_lo - 0.2 <= 0.5 * (s_mid + d_mid) <= ov_hi + 0.2:
                                cands_x.append(0.5 * (s_mid + d_mid))
                            first_mid, second_mid = (s_mid, d_mid) if sw <= dw else (d_mid, s_mid)
                            for mc in (first_mid, second_mid, 0.5 * (ov_lo + ov_hi)):
                                if ov_lo - 0.1 <= mc <= ov_hi + 0.1:
                                    cands_x.append(min(ov_hi, max(ov_lo, mc)))
                            for fk in (0.35, 0.65, 0.20, 0.80):
                                cands_x.append(ov_lo + fk * (ov_hi - ov_lo))
                            for xc in cands_x:
                                p_ex, pt0 = self._solve_side_port(src_id, s_side, xc, s_st)
                                p_en, pt1 = self._solve_side_port(dst_id, d_side, xc, d_st)
                                if abs(pt0[0] - pt1[0]) <= 0.05 and _poly_clear([pt0, pt1], margin=1.8):
                                    if _poly_txt_hits([pt0, pt1]) == 0:
                                        chosen_ex, chosen_en, chosen_wps, chosen_pts = p_ex, p_en, [], [pt0, pt1]
                                        break
                            if not chosen_pts:
                                for xc in cands_x:
                                    p_ex, pt0 = self._solve_side_port(src_id, s_side, xc, s_st)
                                    p_en, pt1 = self._solve_side_port(dst_id, d_side, xc, d_st)
                                    if abs(pt0[0] - pt1[0]) <= 0.05 and _poly_clear([pt0, pt1], margin=1.8):
                                        chosen_ex, chosen_en, chosen_wps, chosen_pts = p_ex, p_en, [], [pt0, pt1]
                                        break

        # ---- PRIORITY 2: Strict 90-Degree Manhattan Polyline (Z / L / U) ----
        if not chosen_pts:
            scx, scy = sx + 0.5 * sw, sy + 0.5 * sh
            dcx, dcy = dx + 0.5 * dw, dy + 0.5 * dh

            def _build_route_for_mode(mode: str) -> Tuple[Tuple[float, float], Tuple[float, float], List[Tuple[float, float]], List[Tuple[float, float]]]:
                if mode in ("horizontal", "h"):
                    ex_p = exit_xy if exit_xy is not None else ((1.0, 0.5) if dcx >= scx else (0.0, 0.5))
                    en_p = entry_xy if entry_xy is not None else ((0.0, 0.5) if dcx >= scx else (1.0, 0.5))
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    if abs(p0_m[1] - p1_m[1]) <= 1e-4 and channel_pos is None and _poly_clear([p0_m, p1_m]):
                        return ex_p, en_p, [], [p0_m, p1_m]
                    if channel_pos is not None:
                        mxs = [float(channel_pos)]
                    else:
                        xlo_g, xhi_g = min(p0_m[0], p1_m[0]), max(p0_m[0], p1_m[0])
                        if xhi_g - xlo_g >= 10.0:
                            mxs = [0.5 * (xlo_g + xhi_g)] + [
                                xlo_g + f * (xhi_g - xlo_g) for f in (0.35, 0.65, 0.22, 0.78, 0.14, 0.86)
                            ]
                        else:
                            mxs = [max(sx_r, dx_r) + 18.0, min(sx_l, dx_l) - 18.0]
                    for mx_c in mxs:
                        wps_c = [(mx_c, p0_m[1]), (mx_c, p1_m[1])]
                        pts_c = [p0_m, *wps_c, p1_m]
                        if _poly_clear(pts_c):
                            return ex_p, en_p, wps_c, pts_c
                    wps_fb = [(mxs[0], p0_m[1]), (mxs[0], p1_m[1])]
                    return ex_p, en_p, wps_fb, [p0_m, *wps_fb, p1_m]

                if mode in ("vertical", "v"):
                    ex_p = exit_xy if exit_xy is not None else ((0.5, 1.0) if dcy >= scy else (0.5, 0.0))
                    en_p = entry_xy if entry_xy is not None else ((0.5, 0.0) if dcy >= scy else (0.5, 1.0))
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    if abs(p0_m[0] - p1_m[0]) <= 1e-4 and channel_pos is None and _poly_clear([p0_m, p1_m]):
                        return ex_p, en_p, [], [p0_m, p1_m]
                    if channel_pos is not None:
                        mys = [float(channel_pos)]
                    else:
                        ylo_g, yhi_g = min(p0_m[1], p1_m[1]), max(p0_m[1], p1_m[1])
                        if yhi_g - ylo_g >= 10.0:
                            mys = [0.5 * (ylo_g + yhi_g)] + [
                                ylo_g + f * (yhi_g - ylo_g) for f in (0.35, 0.65, 0.22, 0.78, 0.14, 0.86)
                            ]
                        else:
                            mys = [max(sy_b, dy_b) + 18.0, min(sy_t, dy_t) - 18.0]
                    for my_c in mys:
                        wps_c = [(p0_m[0], my_c), (p1_m[0], my_c)]
                        pts_c = [p0_m, *wps_c, p1_m]
                        if _poly_clear(pts_c):
                            return ex_p, en_p, wps_c, pts_c
                    wps_fb = [(p0_m[0], mys[0]), (p1_m[0], mys[0])]
                    return ex_p, en_p, wps_fb, [p0_m, *wps_fb, p1_m]

                if mode == "hv":
                    ex_p = exit_xy if exit_xy is not None else ((1.0, 0.5) if dcx >= scx else (0.0, 0.5))
                    en_p = entry_xy if entry_xy is not None else ((0.5, 0.0) if dcy >= scy else (0.5, 1.0))
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    wps_c = [(p1_m[0], p0_m[1])]
                    return ex_p, en_p, wps_c, [p0_m, *wps_c, p1_m]

                if mode == "vh":
                    ex_p = exit_xy if exit_xy is not None else ((0.5, 1.0) if dcy >= scy else (0.5, 0.0))
                    en_p = entry_xy if entry_xy is not None else ((0.0, 0.5) if dcx >= scx else (1.0, 0.5))
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    wps_c = [(p0_m[0], p1_m[1])]
                    return ex_p, en_p, wps_c, [p0_m, *wps_c, p1_m]

                if mode in ("u_top", "u_bottom"):
                    is_top = (mode == "u_top")
                    ex_p = exit_xy if exit_xy is not None else (0.5, 0.0 if is_top else 1.0)
                    en_p = entry_xy if entry_xy is not None else (0.5, 0.0 if is_top else 1.0)
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    if channel_pos is not None:
                        rys = [float(channel_pos)]
                    elif is_top:
                        base_y = min(sy_t, dy_t) - 18.0
                        rys = [max(6.0, base_y - 10.0 * k) for k in range(16)]
                    else:
                        base_y = max(sy_b, dy_b) + 18.0
                        rys = [min(float(self.height) - 6.0, base_y + 10.0 * k) for k in range(16)]
                    for ry in rys:
                        wps_c = [(p0_m[0], ry), (p1_m[0], ry)]
                        pts_c = [p0_m, *wps_c, p1_m]
                        if _poly_clear(pts_c):
                            return ex_p, en_p, wps_c, pts_c
                    wps_fb = [(p0_m[0], rys[0]), (p1_m[0], rys[0])]
                    return ex_p, en_p, wps_fb, [p0_m, *wps_fb, p1_m]

                # u_left / u_right
                is_left = (mode == "u_left")
                ex_p = exit_xy if exit_xy is not None else (0.0 if is_left else 1.0, 0.5)
                en_p = entry_xy if entry_xy is not None else (0.0 if is_left else 1.0, 0.5)
                p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                if channel_pos is not None:
                    rxs = [float(channel_pos)]
                elif is_left:
                    base_x = min(sx_l, dx_l) - 18.0
                    rxs = [max(6.0, base_x - 10.0 * k) for k in range(16)]
                else:
                    base_x = max(sx_r, dx_r) + 18.0
                    rxs = [min(float(self.width) - 6.0, base_x + 10.0 * k) for k in range(16)]
                for rx in rxs:
                    wps_c = [(rx, p0_m[1]), (rx, p1_m[1])]
                    pts_c = [p0_m, *wps_c, p1_m]
                    if _poly_clear(pts_c):
                        return ex_p, en_p, wps_c, pts_c
                wps_fb = [(rxs[0], p0_m[1]), (rxs[0], p1_m[1])]
                return ex_p, en_p, wps_fb, [p0_m, *wps_fb, p1_m]

            if orient != "auto":
                chosen_ex, chosen_en, chosen_wps, chosen_pts = _build_route_for_mode(orient)
                # Ensure explicit exit_xy/entry_xy combos are still 100% orthogonalized
                ex_dir = _port_axis_dir(chosen_ex[0], chosen_ex[1], chosen_pts[0], chosen_pts[-1])
                en_dir = _port_axis_dir(chosen_en[0], chosen_en[1], chosen_pts[-1], chosen_pts[0])
                ortho_pts = _orthogonalize_point_chain(chosen_pts, exit_dir=ex_dir, entry_dir=en_dir)
                chosen_pts = ortho_pts
                chosen_wps = list(ortho_pts[1:-1])
            else:
                if exit_xy is not None or entry_xy is not None:
                    ex_p = exit_xy if exit_xy is not None else ((1.0, 0.5) if abs(dcx - scx) >= abs(dcy - scy) else (0.5, 1.0))
                    en_p = entry_xy if entry_xy is not None else ((0.0, 0.5) if abs(dcx - scx) >= abs(dcy - scy) else (0.5, 0.0))
                    p0_m = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
                    p1_m = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
                    ex_dir = _port_axis_dir(ex_p[0], ex_p[1], p0_m, p1_m)
                    en_dir = _port_axis_dir(en_p[0], en_p[1], p1_m, p0_m)
                    if channel_pos is not None:
                        if ex_dir == "h":
                            raw_chain = [p0_m, (float(channel_pos), p0_m[1]), (float(channel_pos), p1_m[1]), p1_m]
                        else:
                            raw_chain = [p0_m, (p0_m[0], float(channel_pos)), (p1_m[0], float(channel_pos)), p1_m]
                    else:
                        raw_chain = [p0_m, p1_m]
                    ortho_pts = _orthogonalize_point_chain(raw_chain, exit_dir=ex_dir, entry_dir=en_dir)
                    chosen_ex, chosen_en, chosen_pts, chosen_wps = ex_p, en_p, ortho_pts, list(ortho_pts[1:-1])
                else:
                    if src_id == dst_id:
                        modes_try = ["u_top", "u_right", "u_bottom", "u_left"]
                    elif channel_pos is not None:
                        modes_try = ["horizontal", "vertical"] if abs(dcx - scx) >= abs(dcy - scy) else ["vertical", "horizontal"]
                    elif h_sep >= 6.0 and h_sep >= v_sep:
                        modes_try = ["horizontal", "hv", "vh", "u_top", "u_bottom"]
                    elif v_sep >= 6.0:
                        modes_try = ["vertical", "vh", "hv", "u_right", "u_left"]
                    elif abs(dcx - scx) >= abs(dcy - scy):
                        modes_try = ["hv", "vh", "u_top", "u_bottom", "horizontal"]
                    else:
                        modes_try = ["vh", "hv", "u_right", "u_left", "vertical"]

                    fallback_cand = None
                    for md in modes_try:
                        cand = _build_route_for_mode(md)
                        if fallback_cand is None:
                            fallback_cand = cand
                        if _poly_clear(cand[3]):
                            chosen_ex, chosen_en, chosen_wps, chosen_pts = cand
                            break
                    if not chosen_pts and fallback_cand is not None:
                        chosen_ex, chosen_en, chosen_wps, chosen_pts = fallback_cand

        assert chosen_ex is not None and chosen_en is not None and len(chosen_pts) >= 2

        # Compute optimal label placement on the longest straight segment with opaque halo
        lpos = 0.5
        loff = (0.0, -9.5)
        if label:
            seg_lens = [
                math.hypot(chosen_pts[k + 1][0] - chosen_pts[k][0], chosen_pts[k + 1][1] - chosen_pts[k][1])
                for k in range(len(chosen_pts) - 1)
            ]
            tot_len = sum(seg_lens)
            if tot_len > 1e-3:
                best_k = max(range(len(seg_lens)), key=lambda idx_k: seg_lens[idx_k])
                cum_before = sum(seg_lens[:best_k])
                seg_l = seg_lens[best_k]
                # Keep label center slightly clear of arrowhead on final segment when short
                frac_in_seg = 0.46 if (best_k == len(seg_lens) - 1 and len(seg_lens) == 1 and end_arrow != "none") else 0.50
                lpos = round(max(0.08, min(0.92, (cum_before + frac_in_seg * seg_l) / tot_len)), 4)
                pa, pb = chosen_pts[best_k], chosen_pts[best_k + 1]
                mx_s = pa[0] + frac_in_seg * (pb[0] - pa[0])
                my_s = pa[1] + frac_in_seg * (pb[1] - pa[1])
                est_w, est_h, _, _, _ = estimate_html_text_metrics(label, label_font_size)
                lw = max(28.0, est_w + 10.0)
                lh = max(14.0, est_h + 4.0)
                is_h_seg = abs(pb[0] - pa[0]) >= abs(pb[1] - pa[1])
                if is_h_seg:
                    off_cands = [(0.0, -10.0), (0.0, 10.0), (0.0, 0.0)]
                else:
                    side_dx = lw * 0.5 + 6.0
                    off_cands = [(0.0, 0.0), (side_dx, 0.0), (-side_dx, 0.0)]
                all_avoid = list(obs_boxes) + list(txt_boxes) + [(sx, sy, sw, sh), (dx, dy, dw, dh)]
                loff = off_cands[-1]
                for oc in off_cands:
                    bx0, by0 = mx_s + oc[0] - 0.5 * lw, my_s + oc[1] - 0.5 * lh
                    bx1, by1 = bx0 + lw, by0 + lh
                    if bx0 < 1.0 or by0 < 1.0 or bx1 > self.width - 1.0 or by1 > self.height - 1.0:
                        continue
                    collides = False
                    for (ax_b, ay_b, aw_b, ah_b) in all_avoid:
                        if min(bx1, ax_b + aw_b) - max(bx0, ax_b) > 1.0 and min(by1, ay_b + ah_b) - max(by0, ay_b) > 1.0:
                            collides = True
                            break
                    if not collides:
                        loff = oc
                        break

        ox_par, oy_par = (0.0, 0.0)
        if parent not in ("", "0", "1") and parent in self._cell_boxes:
            ox_par, oy_par, _, _ = self._resolve_bbox(parent)
        rel_wps = [(round(wx - ox_par, 3), round(wy - oy_par, 3)) for (wx, wy) in chosen_wps]

        eid = self.add_edge(
            src_id,
            dst_id,
            exit_xy=chosen_ex,
            entry_xy=chosen_en,
            waypoints=rel_wps or None,
            stroke=stroke,
            stroke_width=stroke_width,
            dashed=dashed,
            end_arrow=end_arrow,
            start_arrow=start_arrow,
            orthogonal=True,
            curved=False,
            rounded=rounded and len(rel_wps) > 0,
            edge_label=label,
            label_pos=lpos,
            label_offset=loff,
            label_bg=label_bg,
            label_font_size=label_font_size,
            label_italic=label_italic,
            label_color=label_color,
            end_size=end_size,
            role=role,
            cid=cid or self._next_id("oedge"),
            parent=parent,
            edge_semantics=edge_semantics,
        )
        self.cells[-1].attrib["style"] += "semanticKind=orthogonal_edge;"
        return eid

    def add_uniform_arc_edge(
        self,
        src_id: str,
        dst_id: str,
        label: str = "",
        *,
        curvature: float = 0.22,
        side: str = "auto",
        stroke: str = "#1F2937",
        stroke_width: float = 0.95,
        dashed: bool = False,
        end_arrow: str = "block",
        end_size: float = 4.5,
        label_font_size: float = 9.5,
        label_bg: str = "#FFFFFF",
        exit_xy: Optional[Tuple[float, float]] = None,
        entry_xy: Optional[Tuple[float, float]] = None,
        cid: Optional[str] = None,
        parent: str = "1",
        start_arrow: str = "none",
        label_color: Optional[str] = None,
        label_italic: bool = False,
        role: str = "",
        edge_semantics: str = "",
    ) -> str:
        """
        v19 Law 23 Priority 3 Fallback — Single Uniform-Curvature Arc Connector:
        Emits a single circular arc (`SVG A R R ...`) or single symmetric quadratic Bezier (`Q`)
        whose signed curvature kappa(s) has strictly constant sign and smooth unimodal profile
        across the entire span (ZERO inflection points, ZERO S-bends, ZERO B-waist pinches),
        placing `label` cleanly outside the apex with an opaque `label_bg` halo.
        """
        st_map = self._cell_style_map()
        sx, sy, sw, sh = self._resolve_bbox(src_id)
        dx, dy, dw, dh = self._resolve_bbox(dst_id)
        obs_boxes, txt_boxes = self._collect_routing_obstacles(src_id, dst_id, st_map)
        side_norm = (side or "auto").strip().lower()
        valid_sides = ("auto", "top", "bottom", "left", "right", "cw", "ccw")
        if side_norm not in valid_sides:
            raise ValueError(f"Unsupported arc side {side!r}; expected one of {valid_sides}")

        if src_id == dst_id:
            eff_side = "top" if side_norm in ("auto", "ccw", "cw") else side_norm
            if exit_xy is not None and entry_xy is not None:
                ex_p, en_p = exit_xy, entry_xy
            elif eff_side == "bottom":
                ex_p, en_p = (0.68, 1.0), (0.32, 1.0)
            elif eff_side == "right":
                ex_p, en_p = (1.0, 0.32), (1.0, 0.68)
            elif eff_side == "left":
                ex_p, en_p = (0.0, 0.68), (0.0, 0.32)
            else:  # "top"
                ex_p, en_p = (0.32, 0.0), (0.68, 0.0)
            p0 = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
            p1 = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
            chord_dx, chord_dy = p1[0] - p0[0], p1[1] - p0[1]
            chord_d = max(6.0, math.hypot(chord_dx, chord_dy))
            # Outward direction for the self-loop ports defined above corresponds to sgn = -1
            n_base = (-chord_dy / chord_d, chord_dx / chord_d)
            want_vec = {
                "top": (0.0, -1.0), "bottom": (0.0, 1.0),
                "left": (-1.0, 0.0), "right": (1.0, 0.0),
            }.get(eff_side, (0.0, -1.0))
            sgn_n = 1.0 if (n_base[0] * want_vec[0] + n_base[1] * want_vec[1]) >= 0.0 else -1.0
            sag_h = max(16.0, abs(float(curvature)) * max(chord_d * 2.6, 72.0))
            use_circular = True
        else:
            scx, scy = sx + 0.5 * sw, sy + 0.5 * sh
            dcx, dcy = dx + 0.5 * dw, dy + 0.5 * dh
            if exit_xy is not None and entry_xy is not None:
                ex_p, en_p = exit_xy, entry_xy
            elif side_norm in ("top", "bottom") and abs(dcx - scx) >= 8.0:
                ex_p = exit_xy or (0.5, 0.0 if side_norm == "top" else 1.0)
                en_p = entry_xy or (0.5, 0.0 if side_norm == "top" else 1.0)
            elif side_norm in ("left", "right") and abs(dcy - scy) >= 8.0:
                ex_p = exit_xy or (0.0 if side_norm == "left" else 1.0, 0.5)
                en_p = entry_xy or (0.0 if side_norm == "left" else 1.0, 0.5)
            elif abs(dcx - scx) >= abs(dcy - scy):
                ex_p = exit_xy or ((1.0, 0.5) if dcx >= scx else (0.0, 0.5))
                en_p = entry_xy or ((0.0, 0.5) if dcx >= scx else (1.0, 0.5))
            else:
                ex_p = exit_xy or ((0.5, 1.0) if dcy >= scy else (0.5, 0.0))
                en_p = entry_xy or ((0.5, 0.0) if dcy >= scy else (0.5, 1.0))

            p0 = self._cell_anchor_world(src_id, ex_p[0], ex_p[1], st_map)
            p1 = self._cell_anchor_world(dst_id, en_p[0], en_p[1], st_map)
            chord_dx, chord_dy = p1[0] - p0[0], p1[1] - p0[1]
            chord_d = max(1.0, math.hypot(chord_dx, chord_dy))
            n_base = (-chord_dy / chord_d, chord_dx / chord_d)

            if side_norm in ("top", "bottom", "left", "right"):
                want_vec = {
                    "top": (0.0, -1.0), "bottom": (0.0, 1.0),
                    "left": (-1.0, 0.0), "right": (1.0, 0.0),
                }[side_norm]
                sgn_n = 1.0 if (n_base[0] * want_vec[0] + n_base[1] * want_vec[1]) >= 0.0 else -1.0
            elif side_norm == "cw":
                sgn_n = 1.0
            elif side_norm == "ccw":
                sgn_n = -1.0
            else:
                # Auto: bow upward for horizontal spans, rightward for vertical spans (away from canvas edges)
                if abs(chord_dx) >= abs(chord_dy):
                    want_vec = (0.0, -1.0 if 0.5 * (p0[1] + p1[1]) >= 40.0 else 1.0)
                else:
                    want_vec = (1.0 if 0.5 * (p0[0] + p1[0]) <= self.width - 45.0 else -1.0, 0.0)
                sgn_n = 1.0 if (n_base[0] * want_vec[0] + n_base[1] * want_vec[1]) >= 0.0 else -1.0
                if float(curvature) < 0.0:
                    sgn_n = -sgn_n

            sag_h = max(8.0, abs(float(curvature)) * chord_d)
            # Expand sagitta if intermediate obstacles sit along the arc path
            for _ in range(10):
                use_circ_try = (sag_h <= 0.46 * chord_d)
                if use_circ_try:
                    _, try_samps = _circular_arc_path_and_samples(p0, p1, sgn_n * sag_h, n_samples=20)
                else:
                    nx_t, ny_t = n_base[0] * sgn_n, n_base[1] * sgn_n
                    cx_t = 0.5 * (p0[0] + p1[0]) + 2.0 * sag_h * nx_t
                    cy_t = 0.5 * (p0[1] + p1[1]) + 2.0 * sag_h * ny_t
                    try_samps = [
                        (
                            (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * cx_t + t ** 2 * p1[0],
                            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * cy_t + t ** 2 * p1[1],
                        )
                        for t in [k / 20.0 for k in range(21)]
                    ]
                hit = False
                for k in range(len(try_samps) - 1):
                    for (obx, oby, obw, obh) in obs_boxes:
                        if _seg_intersects_box(try_samps[k], try_samps[k + 1], obx, oby, obw, obh, margin=3.0):
                            hit = True
                            break
                    if hit:
                        break
                if not hit:
                    break
                sag_h += 10.0
            use_circular = (sag_h <= 0.46 * chord_d)

        nx_out, ny_out = n_base[0] * sgn_n, n_base[1] * sgn_n
        mx_c, my_c = 0.5 * (p0[0] + p1[0]), 0.5 * (p0[1] + p1[1])
        ctrl_x = mx_c + 2.0 * sag_h * nx_out
        ctrl_y = my_c + 2.0 * sag_h * ny_out

        # Place label cleanly outside the apex along outward unit normal (nx_out, ny_out)
        loff = (0.0, -9.5)
        if label:
            est_w, est_h, _, _, _ = estimate_html_text_metrics(label, label_font_size)
            lw = max(28.0, est_w + 10.0)
            lh = max(14.0, est_h + 4.0)
            out_dist = 0.5 * (abs(nx_out) * lw + abs(ny_out) * lh) + 4.5
            loff = (round(nx_out * out_dist, 2), round(ny_out * out_dist, 2))
            # Clamp inside canvas margins
            apex_x, apex_y = mx_c + sag_h * nx_out, my_c + sag_h * ny_out
            if apex_x + loff[0] - 0.5 * lw < 2.0:
                loff = (round(2.0 + 0.5 * lw - apex_x, 2), loff[1])
            elif apex_x + loff[0] + 0.5 * lw > self.width - 2.0:
                loff = (round(self.width - 2.0 - 0.5 * lw - apex_x, 2), loff[1])
            if apex_y + loff[1] - 0.5 * lh < 2.0:
                loff = (loff[0], round(2.0 + 0.5 * lh - apex_y, 2))
            elif apex_y + loff[1] + 0.5 * lh > self.height - 2.0:
                loff = (loff[0], round(self.height - 2.0 - 0.5 * lh - apex_y, 2))

        ox_par, oy_par = (0.0, 0.0)
        if parent not in ("", "0", "1") and parent in self._cell_boxes:
            ox_par, oy_par, _, _ = self._resolve_bbox(parent)
        rel_wps = [(round(ctrl_x - ox_par, 3), round(ctrl_y - oy_par, 3))]

        eid = self.add_edge(
            src_id,
            dst_id,
            exit_xy=ex_p,
            entry_xy=en_p,
            waypoints=rel_wps,
            stroke=stroke,
            stroke_width=stroke_width,
            dashed=dashed,
            end_arrow=end_arrow,
            start_arrow=start_arrow,
            orthogonal=False,
            curved=True,
            rounded=False,
            edge_label=label,
            label_pos=0.5,
            label_offset=loff,
            label_bg=label_bg,
            label_font_size=label_font_size,
            label_italic=label_italic,
            label_color=label_color,
            curve_bulge=round(2.0 * sag_h, 2),
            end_size=end_size,
            role=role,
            cid=cid or self._next_id("uarc"),
            parent=parent,
            edge_semantics=edge_semantics,
        )
        extra_st = "semanticKind=uniform_arc_edge;"
        if use_circular:
            extra_st += f"arcSagitta={round(sgn_n * sag_h, 3):g};"
        self.cells[-1].attrib["style"] += extra_st
        return eid

    def to_xml_string(self) -> str:
        mx_attrs: Dict[str, str] = {"host": "app.diagrams.net", "type": "device", "compressed": "false"}
        if self.asset_policy == "vector_only":
            mx_attrs["assetPolicy"] = "vector_only"
        mxfile = ET.Element("mxfile", mx_attrs)
        diag = ET.SubElement(mxfile, "diagram", {"id": self.diagram_id, "name": self.name})
        model = ET.SubElement(
            diag,
            "mxGraphModel",
            {
                "dx": "0", "dy": "0", "grid": "1", "gridSize": "10", "guides": "1",
                "tooltips": "1", "connect": "1", "arrows": "1", "fold": "1", "page": "1",
                "pageScale": "1", "pageWidth": str(self.width), "pageHeight": str(self.height),
                "math": "0", "shadow": "0",
            },
        )
        root = ET.SubElement(model, "root")
        ET.SubElement(root, "mxCell", {"id": "0"})
        ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})
        for cell in self.cells:
            root.append(cell)
        raw = ET.tostring(mxfile, encoding="utf-8")
        pretty = minidom.parseString(raw).toprettyxml(indent="  ", encoding="utf-8").decode("utf-8")
        return "\n".join(ln for ln in pretty.splitlines() if ln.strip()) + "\n"


# ==============================================================================
# PARSER, GEOMETRY VALIDATOR, v5 ACADEMIC QUALITY AUDITOR & PURE-VECTOR RENDERER
# ==============================================================================

@dataclass
class ParsedCell:
    cid: str
    value: str
    style: Dict[str, str]
    parent: str
    is_vertex: bool
    is_edge: bool
    source: Optional[str] = None
    target: Optional[str] = None
    x: float = 0.0
    y: float = 0.0
    w: float = 0.0
    h: float = 0.0
    abs_x: float = 0.0
    abs_y: float = 0.0
    src_pt: Optional[Tuple[float, float]] = None
    tgt_pt: Optional[Tuple[float, float]] = None
    waypoints: List[Tuple[float, float]] = field(default_factory=list)
    attrib: Dict[str, str] = field(default_factory=dict)
    dangling_reason: str = ""


_DATA_URI_SEMI_RE = re.compile(
    r"(data:[a-zA-Z0-9.+/-]+);((?:charset=[^;,]+;)?)((?:base64|utf8)),",
    flags=re.IGNORECASE,
)


def parse_style(style_str: str) -> Dict[str, str]:
    out: Dict[str, str] = {}
    if not style_str:
        return out
    safe_str = _DATA_URI_SEMI_RE.sub(r"\1__DATA_SEMI__\2\3,", style_str)
    for tok in safe_str.split(";"):
        tok = tok.strip()
        if not tok:
            continue
        tok = tok.replace("__DATA_SEMI__", ";")
        if "=" in tok:
            k, v = tok.split("=", 1)
            out[k.strip()] = v.strip()
        else:
            out[tok] = "1"
    return out


def _extract_edge_semantics(c: ParsedCell) -> str:
    """Extract normalized `edge_semantics` from `<mxCell>` attributes or Draw.io style tokens."""
    raw = (
        c.attrib.get("data-edge-semantics")
        or c.attrib.get("edge_semantics")
        or c.style.get("edge_semantics")
        or c.style.get("edgeSemantics")
        or c.style.get("data-edge-semantics")
        or ""
    )
    return str(raw).strip().lower()


def _parse_drawio_root(source: Union[Path, str]) -> Tuple[ET.Element, str]:
    if isinstance(source, str) and source.lstrip().startswith("<"):
        return ET.fromstring(source), "<xml_string>"
    p = Path(source)
    return ET.parse(p).getroot(), p.name


def parse_drawio(path: Union[Path, str]) -> Tuple[int, int, List[ParsedCell], Dict[str, ParsedCell]]:
    root, src_name = _parse_drawio_root(path)
    assert root.tag == "mxfile", f"{src_name}: root tag must be <mxfile>"
    diag = root.find("diagram")
    assert diag is not None, f"{src_name}: missing <diagram>"
    model = diag.find("mxGraphModel")
    assert model is not None, f"{src_name}: compressed diagrams not supported; set compressed='false'"
    pw = int(float(model.attrib["pageWidth"]))
    ph = int(float(model.attrib["pageHeight"]))
    groot = model.find("root")
    assert groot is not None

    cells: List[ParsedCell] = []
    by_id: Dict[str, ParsedCell] = {}
    for raw_el in list(groot):
        if raw_el.tag == "mxCell":
            el = raw_el
            merged_attrib = dict(el.attrib)
        elif raw_el.tag in ("object", "UserObject"):
            inner = raw_el.find("mxCell")
            if inner is None:
                continue
            el = inner
            merged_attrib = {**inner.attrib, **raw_el.attrib}
            if "label" in raw_el.attrib and "value" not in merged_attrib:
                merged_attrib["value"] = raw_el.attrib["label"]
        else:
            continue

        cid = merged_attrib["id"]
        assert cid not in by_id, f"Duplicate mxCell id: {cid}"
        raw_src = merged_attrib.get("source")
        raw_tgt = merged_attrib.get("target")
        dangling_notes: List[str] = []
        if raw_src == "":
            raw_src = None
            dangling_notes.append("empty_source")
        if raw_tgt == "":
            raw_tgt = None
            dangling_notes.append("empty_target")

        pc = ParsedCell(
            cid=cid,
            value=merged_attrib.get("value", ""),
            style=parse_style(merged_attrib.get("style", "")),
            parent=merged_attrib.get("parent", ""),
            is_vertex=merged_attrib.get("vertex") == "1",
            is_edge=merged_attrib.get("edge") == "1",
            source=raw_src,
            target=raw_tgt,
            attrib=merged_attrib,
            dangling_reason=",".join(dangling_notes),
        )
        geom = el.find("mxGeometry")
        if geom is not None:
            pc.x = float(geom.attrib.get("x", "0"))
            pc.y = float(geom.attrib.get("y", "0"))
            pc.w = float(geom.attrib.get("width", "0"))
            pc.h = float(geom.attrib.get("height", "0"))
            for pt in geom.findall("mxPoint"):
                role = pt.attrib.get("as", "")
                px, py = float(pt.attrib["x"]), float(pt.attrib["y"])
                if role == "sourcePoint":
                    pc.src_pt = (px, py)
                elif role == "targetPoint":
                    pc.tgt_pt = (px, py)
            arr = geom.find("Array[@as='points']")
            if arr is not None:
                for pt in arr.findall("mxPoint"):
                    pc.waypoints.append((float(pt.attrib["x"]), float(pt.attrib["y"])))
        cells.append(pc)
        by_id[cid] = pc

    assert "0" in by_id and "1" in by_id, "Missing mandatory root cells 0 and 1"

    def resolve(cid: str) -> Tuple[float, float]:
        c = by_id[cid]
        if cid in ("0", "1") or c.parent in ("", "0", "1") or c.parent not in by_id:
            return (c.x, c.y)
        px, py = resolve(c.parent)
        return (px + c.x, py + c.y)

    for c in cells:
        if c.is_vertex:
            assert c.parent in by_id, f"Cell {c.cid} has invalid parent {c.parent}"
            c.abs_x, c.abs_y = resolve(c.cid)
        if c.is_edge:
            assert c.parent in by_id, f"Edge {c.cid} has invalid parent {c.parent}"
            reasons = [r for r in c.dangling_reason.split(",") if r]
            if c.source is not None:
                if c.source not in by_id:
                    reasons.append(f"missing_source:{c.source}")
                elif not by_id[c.source].is_vertex:
                    reasons.append(f"non_vertex_source:{c.source}")
            elif c.src_pt is None:
                reasons.append("missing_source_point")
            if c.target is not None:
                if c.target not in by_id:
                    reasons.append(f"missing_target:{c.target}")
                elif not by_id[c.target].is_vertex:
                    reasons.append(f"non_vertex_target:{c.target}")
            elif c.tgt_pt is None:
                reasons.append("missing_target_point")
            c.dangling_reason = ",".join(reasons)

    return pw, ph, cells, by_id


def classify_shape(c: ParsedCell) -> str:
    if not c.is_vertex:
        return "edge"
    sem = c.style.get("semanticKind", "")
    if sem == "bridge_banner":
        return "bridge_banner"
    if sem in ("stacked_module", "stacked_card_deck"):
        return "stacked"
    if sem == "tensor_volume":
        return "tensor_volume"
    if sem == "trapezoid_encoder":
        return "trapezoid_encoder"
    if sem in ("operator_node", "operator", "sine_pe_node"):
        return "operator_node"
    if sem in ("isometric_plane_stack", "isometric_pyramid", "transformer_sublayer"):
        return sem
    if sem in ("matrix_cell", "moe_slot", "vector_rail_cell", "unet_slab"):
        return "micro_cell"
    role = c.style.get("role", "")
    if role in ("decor", "badge", "zone", "subcaption") or c.style.get("overlay") == "1" or "text" in c.style:
        return "non_actor"
    sh = c.style.get("shape", "")
    if sem:
        return sem
    if sh in ("mxgraph.arrows2.arrow", "mxgraph.arrows2.twoWayArrow"):
        return "block_arrow"
    if sh == "cloud":
        return "cloud"
    if sh == "mxgraph.flowchart.multi-document":
        return "multi_doc"
    if sh == "step":
        return "chevron_flow"
    if sh == "codeSnippet":
        return "code_snippet"
    if sh == "splitRect":
        return "tree_node"
    if sh == "doubleCircle":
        return "state_node"
    if sh == "zoomWedge":
        return "non_actor"
    if sh == "titledGroup":
        return "titled_group"
    if sh == "cylinder3":
        return "cylinder"
    if sh == "trapezoid":
        return "trapezoid"
    if sh == "hexagon":
        return "hexagon"
    if "rhombus" in c.style:
        return "diamond"
    if sh == "parallelogram":
        return "parallelogram"
    if sh == "cube":
        return "cube"
    if sh == "note":
        return "document"
    if sh == "accentCallout":
        return "accent_callout"
    if sh == "curlyBracket":
        return "non_actor"
    if sh == "image":
        return "miniature" if role == "miniature" else "icon"
    if "ellipse" in c.style:
        return "ellipse"
    if c.w <= 34.0 and c.h <= 34.0:
        return "micro_cell"
    return "clean_rect"


def get_academic_print_style(preset: str = "steel_coral") -> Dict[str, object]:
    """
    v14 Authentic Top-Venue Print Style Preset (Law 15 — OSDI / SIGMOD / VLDB Anti-Cartoon):
    Empirically calibrated on N=30 accepted OSDI '25/'26 + ICDE pure-vector figures
    (see `references/anti-cartoon-aesthetic-calibration.md`):
    achromatic dark-ink strokes (0.85px #1F2937), fine dark arrows (0.95px, end_size=4.5),
    sharp right angles by default (arc_size=0, soft_arc=3), pure #111111 Regular body text,
    pure white & neutral soft-gray grounds (#F5F6F8), and restrained low-saturation local fills.
    """
    FP = get_figure_palette(preset)
    return {
        **FP,
        "preset": preset,
        "ink": "#111111",
        "ink_sub": "#374151",
        "ink_mut": "#6B7280",
        "stroke": "#1F2937",
        "stroke_black": "#111827",
        "stroke_muted": "#6B7280",
        "rule": "#D1D5DB",
        "divider": "#9CA3AF",
        "bg": "#FFFFFF",
        "wash_neutral": "#F5F6F8",
        "wash_pri": FP["pri_lt"],
        "wash_acc": FP["acc_lt"],
        "stroke_width": 0.85,
        "thin_stroke_width": 0.70,
        "edge_width": 0.95,
        "arrow_size": 4.5,
        "arc_size": 0,
        "soft_arc": 3,
        "sharp_arc": 0,
    }


def _hex_chroma_lum(hx: str) -> Optional[Tuple[float, float]]:
    """Return perceptual RGB chroma C=max-min and luminance L in [0, 1] for a #RRGGBB hex string."""
    s = (hx or "").strip()
    if len(s) == 4 and s.startswith("#"):
        s = "#" + "".join(ch * 2 for ch in s[1:])
    if len(s) != 7 or not s.startswith("#"):
        return None
    try:
        r = int(s[1:3], 16) / 255.0
        g = int(s[3:5], 16) / 255.0
        b = int(s[5:7], 16) / 255.0
    except ValueError:
        return None
    return (max(r, g, b) - min(r, g, b), 0.299 * r + 0.587 * g + 0.114 * b)


def _largest_empty_rect_grid(grid: List[List[bool]]) -> Tuple[float, Tuple[int, int, int, int]]:
    """Find largest contiguous False (empty) rectangle in a 2D boolean occupancy grid (O(R*C))."""
    H = len(grid)
    if H == 0:
        return 0.0, (0, 0, 0, 0)
    W = len(grid[0])
    if W == 0:
        return 0.0, (0, 0, 0, 0)
    heights = [0] * W
    best_area = 0
    best_box = (0, 0, 0, 0)
    for r in range(H):
        row = grid[r]
        for c in range(W):
            heights[c] = 0 if row[c] else (heights[c] + 1)
        stack: List[Tuple[int, int]] = []
        for c in range(W + 1):
            cur_h = heights[c] if c < W else 0
            start = c
            while stack and stack[-1][1] > cur_h:
                sc, sh = stack.pop()
                area = sh * (c - sc)
                if area > best_area:
                    best_area = area
                    best_box = (r - sh + 1, sc, r + 1, c)
                start = sc
            stack.append((start, cur_h))
    return best_area / float(H * W), best_box


def _clean_plain_label(raw_html: str) -> str:
    if not raw_html:
        return ""
    txt = re.sub(r"<br\s*/?>", " ", str(raw_html), flags=re.IGNORECASE)
    txt = re.sub(r"<[^>]+>", "", txt)
    txt = _decode_html_entities(txt)
    return re.sub(r"\s+", " ", txt).strip()


def _resolve_xml_asset_policy(
    source: Union[Path, str],
    asset_policy: Optional[str] = _DEFAULT_ASSET_POLICY,
    strict_pure_vector: Optional[bool] = None,
) -> str:
    was_default = (asset_policy is None) or isinstance(asset_policy, _DefaultPolicyStr)
    if was_default and strict_pure_vector is None:
        try:
            root, _ = _parse_drawio_root(source)
            xml_pol = root.attrib.get("assetPolicy", "").strip().lower()
            if xml_pol in VALID_ASSET_POLICIES:
                return xml_pol
        except Exception:
            pass
    return _resolve_asset_policy(asset_policy, strict_pure_vector)


def _inspect_drawio_assets_and_policy(
    pw: int,
    ph: int,
    cells: Sequence[ParsedCell],
    eff_policy: str,
    *,
    strict_dpi: bool = False,
) -> Dict[str, Any]:
    issues: List[str] = []
    warnings: List[str] = []
    broken_assets: List[Dict[str, Any]] = []
    generated_empirical_assets: List[Dict[str, Any]] = []
    low_dpi_assets: List[Dict[str, Any]] = []
    asset_records: List[Dict[str, Any]] = []
    raster_count = 0
    vector_count = 0
    raster_area_sum = 0.0
    native_vector_elem_count = 0

    for c in cells:
        if c.cid in ("0", "1"):
            continue
        if c.is_edge:
            native_vector_elem_count += 1
            continue
        if not c.is_vertex:
            continue
        if c.style.get("shape") != "image":
            if "group" not in c.style and c.style.get("stackBg") != "1":
                native_vector_elem_count += 1
            continue

        asset_role = (
            c.attrib.get("asset_role")
            or c.style.get("assetRole")
            or c.style.get("role", "")
        ).strip()
        asset_prov = (
            c.attrib.get("asset_provenance")
            or c.style.get("assetProvenance", "")
        ).strip()
        role_low = asset_role.lower()
        prov_low = asset_prov.lower()

        if role_low == "empirical_evidence" and prov_low in GENERATED_PROVENANCE_VALUES:
            msg = (
                f"GENERATED_EMPIRICAL_ASSET: {c.cid} has role='empirical_evidence' "
                f"with forbidden provenance={asset_prov!r}"
            )
            issues.append(msg)
            generated_empirical_assets.append({
                "cell_id": c.cid,
                "role": asset_role,
                "provenance": asset_prov,
            })

        uri = c.style.get("image", "").strip()
        is_svg_uri = uri.startswith("data:image/svg+xml,") or uri.startswith("data:image/svg+xml;base64,") or uri.lower().startswith("data:image/svg+xml;")

        if eff_policy == "vector_only":
            if not (uri.startswith("data:image/svg+xml,") or uri.startswith("data:image/svg+xml;base64,")):
                issues.append(f"NON_SVG_IMAGE: {c.cid} uses non-SVG image URI")
                if not uri.startswith("data:image/"):
                    broken_assets.append({"cell_id": c.cid, "reason": "non_data_or_empty_uri"})
                continue
            b64_part = uri.split(",", 1)[1]
            try:
                raw_svg = base64.b64decode(b64_part, validate=True).decode("utf-8")
                ET.fromstring(raw_svg)
                if "<image" in raw_svg:
                    issues.append(f"RASTER_IN_SVG: {c.cid} embeds raster <image>")
                    raster_count += 1
                else:
                    vector_count += 1
                if "<pattern" in raw_svg:
                    issues.append(f"PATTERN_IN_SVG: {c.cid} uses <pattern> (use <clipPath>+<line> for 0-raster PDF)")
                if "<filter" in raw_svg:
                    issues.append(f"FILTER_IN_SVG: {c.cid} uses <filter> (avoid rasterization)")
                asset_records.append({
                    "cell_id": c.cid,
                    "role": asset_role,
                    "provenance": asset_prov,
                    "asset_format": "svg",
                    "is_raster": "<image" in raw_svg,
                    "editable_granularity": "object_level_hybrid" if "<image" in raw_svg else "full_vector_paths",
                    "effective_dpi": None,
                })
            except Exception as exc:
                issues.append(f"INVALID_SVG_ICON: {c.cid} failed decode/parse ({exc})")
                broken_assets.append({"cell_id": c.cid, "reason": str(exc)})
        else:
            # hybrid_publication: allow valid SVG (including <image>), PNG, and JPEG assets
            try:
                insp = _decode_and_inspect_image_asset(uri, c.w, c.h, allow_file_path=False)
            except Exception as exc:
                err_tag = "INVALID_SVG_ICON" if is_svg_uri else "BROKEN_IMAGE_URI"
                issues.append(f"{err_tag}: {c.cid} failed decode/parse ({exc})")
                broken_assets.append({"cell_id": c.cid, "reason": str(exc)})
                continue

            is_rast = bool(insp["is_raster"])
            if is_rast:
                raster_count += 1
                raster_area_sum += max(0.0, c.w * c.h)
                if role_low in STRUCTURAL_VECTOR_ONLY_ROLES:
                    issues.append(
                        f"RASTER_STRUCTURAL_FORBIDDEN: {c.cid} role={asset_role!r} must be a native editable Draw.io vector cell"
                    )
            else:
                vector_count += 1
                if insp["has_pattern"]:
                    warnings.append(f"PATTERN_IN_SVG: {c.cid} uses <pattern>")
                if insp["has_filter"]:
                    warnings.append(f"FILTER_IN_SVG: {c.cid} uses <filter>")

            try:
                tgt_dpi = float(c.attrib.get("target_dpi", "300") or 300.0)
            except ValueError:
                tgt_dpi = 300.0
            eff_dpi = insp["effective_dpi"]
            if eff_dpi is not None and eff_dpi < tgt_dpi:
                w_msg = (
                    f"LOW_ASSET_DPI: {c.cid} effective_dpi={eff_dpi:.1f} < {tgt_dpi:g} "
                    f"({insp['pixel_width']}x{insp['pixel_height']}px in {c.w:g}x{c.h:g}px box)"
                )
                warnings.append(w_msg)
                if strict_dpi:
                    issues.append(w_msg)
                low_dpi_assets.append({
                    "cell_id": c.cid,
                    "effective_dpi": eff_dpi,
                    "target_dpi": tgt_dpi,
                    "pixel_width": insp["pixel_width"],
                    "pixel_height": insp["pixel_height"],
                })

            asset_records.append({
                "cell_id": c.cid,
                "role": asset_role,
                "provenance": asset_prov,
                "asset_format": insp["asset_format"],
                "is_raster": is_rast,
                "editable_granularity": insp["editable_granularity"],
                "pixel_width": insp["pixel_width"],
                "pixel_height": insp["pixel_height"],
                "effective_dpi": eff_dpi,
                "target_dpi": tgt_dpi,
            })

    if (
        eff_policy == "hybrid_publication"
        and raster_count > 0
        and native_vector_elem_count == 0
        and pw > 0
        and ph > 0
        and raster_area_sum >= 0.75 * float(pw * ph)
    ):
        issues.append(
            "FLATTENED_RASTER_DIAGRAM_FORBIDDEN: hybrid_publication requires native editable Draw.io "
            "vector text, connectors, and structural shapes (full-canvas raster dump detected)"
        )

    editable_granularity = "object_level_hybrid" if raster_count > 0 else "full_vector_paths"
    return {
        "issues": issues,
        "warnings": warnings,
        "broken_assets": broken_assets,
        "generated_empirical_assets": generated_empirical_assets,
        "low_dpi_assets": low_dpi_assets,
        "raster_asset_count": raster_count,
        "vector_asset_count": vector_count,
        "native_vector_elem_count": native_vector_elem_count,
        "editable_granularity": editable_granularity,
        "assets": asset_records,
    }


class SemanticEdge(dict):
    """Directed semantic graph edge supporting both dict keys and `(source_id, target_id, label, semantics)` unpacking."""

    def __iter__(self):
        return iter((
            super().__getitem__("source_id"),
            super().__getitem__("target_id"),
            super().__getitem__("label"),
            super().__getitem__("semantics"),
        ))

    def __getitem__(self, key: Any) -> Any:
        if isinstance(key, int):
            tup = (
                super().__getitem__("source_id"),
                super().__getitem__("target_id"),
                super().__getitem__("label"),
                super().__getitem__("semantics"),
            )
            return tup[key]
        return super().__getitem__(key)


def audit_semantic_graph(
    xml_source: Union[str, Path, DrawioBuilder],
    expected_spec: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    v20 DiagramEval + PaperBanana-Interact Structural Semantic Graph Auditor:
      - Extracts labeled nodes and directed edges `(source_id, target_id, label, semantics)`
        from `.drawio` XML (file path, raw XML string, or `DrawioBuilder`).
      - Detects fork/branch hubs, merge hubs, directed feedback loops, active vs. inactive
        branches (e.g., MoE top-k routing), dangling/unconnected edges, and reversed arrows.
      - When `expected_spec` (`entities`, `relations`, `preserve_relations`, `revision_constraints`)
        is provided, verifies node coverage, directed edge accuracy, reversed vs. missing
        relations, and multi-turn revision preservation constraints.
    """
    if isinstance(xml_source, DrawioBuilder):
        xml_in: Union[str, Path] = xml_source.to_xml_string()
    else:
        xml_in = xml_source

    pw, ph, cells, by_id = parse_drawio(xml_in)

    # Map helper companion labels (`<cid>_lbl`, `<cid>_title`, `<cid>_pill`, or single text child)
    companion_labels: Dict[str, str] = {}
    for c in cells:
        if not c.is_vertex or not c.value:
            continue
        pl = _clean_plain_label(c.value)
        if not pl:
            continue
        for suf in ("_lbl", "_title", "_pill"):
            if c.cid.endswith(suf):
                base_id = c.cid[: -len(suf)]
                companion_labels.setdefault(base_id, pl)
        if c.parent not in ("", "0", "1") and c.parent in by_id:
            companion_labels.setdefault(c.parent, pl)

    endpoint_ids: Set[str] = set()
    for c in cells:
        if c.is_edge:
            if c.source and c.source in by_id:
                endpoint_ids.add(c.source)
            if c.target and c.target in by_id:
                endpoint_ids.add(c.target)

    nodes: List[Dict[str, Any]] = []
    node_by_id: Dict[str, Dict[str, Any]] = {}
    for c in cells:
        if not c.is_vertex or c.cid in ("0", "1"):
            continue
        if c.style.get("stackBg") == "1" or c.style.get("deckBg") == "1" or c.style.get("extrudeBg") == "1":
            continue
        if c.style.get("colorbarStep") == "1":
            continue
        if "group" in c.style and not _clean_plain_label(c.value) and c.cid not in endpoint_ids:
            continue
        role_c = c.style.get("role", "")
        sh_c = c.style.get("shape", "")
        sem_c = c.style.get("semanticKind", "")
        if role_c in ("subcaption", "divider") and c.cid not in endpoint_ids:
            continue
        if sh_c in ("curlyBracket", "zoomWedge") and c.cid not in endpoint_ids:
            continue
        if any(c.cid.endswith(suf) for suf in ("_lbl", "_title", "_pill")) and c.cid not in endpoint_ids:
            base_owner = re.sub(r"_(lbl|title|pill)$", "", c.cid)
            if base_owner in by_id:
                continue
        # Skip child decorative icons inside cards unless explicitly registered as an asset or edge endpoint
        has_asset_meta = ("asset_role" in c.attrib) or ("assetRole" in c.style)
        if sh_c == "image" and not has_asset_meta and c.cid not in endpoint_ids and c.parent not in ("", "0", "1"):
            continue

        plain_lbl = _clean_plain_label(c.value)
        if not plain_lbl:
            if sem_c == "sine_pe_node":
                plain_lbl = "~"
            elif c.cid in companion_labels:
                plain_lbl = companion_labels[c.cid]
            elif c.attrib.get("label"):
                plain_lbl = _clean_plain_label(c.attrib["label"])
            elif has_asset_meta:
                plain_lbl = (
                    c.attrib.get("semantic_check")
                    or c.attrib.get("asset_source")
                    or c.attrib.get("asset_role")
                    or c.cid
                )

        if role_c == "zone" and not plain_lbl and c.cid not in endpoint_ids:
            continue
        if not plain_lbl and not has_asset_meta and c.cid not in endpoint_ids:
            continue

        sc_up = c.style.get("strokeColor", "").strip().upper()
        fc_up = c.style.get("fontColor", "").strip().upper()
        try:
            op_val = float(c.style.get("opacity", "100"))
        except ValueError:
            op_val = 100.0
        is_inactive = (
            c.style.get("inactive") == "1"
            or c.attrib.get("inactive") == "1"
            or op_val < 65.0
            or (
                c.style.get("dashed") == "1"
                and (sc_up in ("#9CA3AF", "#CBD5E1", "#94A3B8") or fc_up in ("#6B7280", "#9CA3AF", "#94A3B8"))
            )
        )
        eff_role = c.attrib.get("asset_role") or c.style.get("assetRole") or role_c
        n_rec = {
            "id": c.cid,
            "label": plain_lbl or c.cid,
            "raw_label": c.value or "",
            "kind": classify_shape(c),
            "role": eff_role,
            "parent": c.parent,
            "active": not is_inactive,
            "bbox": (round(c.abs_x, 2), round(c.abs_y, 2), round(c.w, 2), round(c.h, 2)),
        }
        nodes.append(n_rec)
        node_by_id[c.cid] = n_rec

    def _snap_point_to_node(pt: Tuple[float, float], tol: float = 8.0) -> Optional[str]:
        best_id: Optional[str] = None
        best_d = tol + 1.0
        px, py = pt
        for n_it in nodes:
            bx, by, bw, bh = n_it["bbox"]
            dx = 0.0 if bx <= px <= bx + bw else min(abs(px - bx), abs(px - (bx + bw)))
            dy = 0.0 if by <= py <= by + bh else min(abs(py - by), abs(py - (by + bh)))
            d = math.hypot(dx, dy)
            if d <= tol and d < best_d:
                best_d = d
                best_id = str(n_it["id"])
        return best_id

    edges: List[SemanticEdge] = []
    edge_tuples: List[Tuple[str, str, str, str]] = []
    dangling_edges: List[Dict[str, Any]] = []
    visual_reversed_edges: List[Dict[str, Any]] = []

    for e in cells:
        if not e.is_edge:
            continue
        role_e = e.style.get("role", "")
        if role_e == "divider":
            continue
        end_arr = e.style.get("endArrow", "block")
        start_arr = e.style.get("startArrow", "none")
        if role_e == "decor" and end_arr == "none" and start_arr == "none":
            continue

        if e.dangling_reason:
            dangling_edges.append({
                "edge_id": e.cid,
                "source": e.source,
                "target": e.target,
                "reason": e.dangling_reason,
            })
            continue

        if (e.source is not None) != (e.target is not None):
            if role_e != "decor":
                dangling_edges.append({
                    "edge_id": e.cid,
                    "source": e.source,
                    "target": e.target,
                    "reason": "half_connected_edge",
                })
            continue

        ox, oy = (
            (by_id[e.parent].abs_x, by_id[e.parent].abs_y)
            if e.parent not in ("", "0", "1") and e.parent in by_id
            else (0.0, 0.0)
        )
        raw_u = e.source
        raw_v = e.target
        if raw_u is None and raw_v is None:
            if role_e == "decor":
                continue
            p0_abs = (ox + e.src_pt[0], oy + e.src_pt[1]) if e.src_pt is not None else None
            p1_abs = (ox + e.tgt_pt[0], oy + e.tgt_pt[1]) if e.tgt_pt is not None else None
            if p0_abs is None or p1_abs is None:
                dangling_edges.append({"edge_id": e.cid, "source": None, "target": None, "reason": "missing_free_points"})
                continue
            if len(nodes) >= 2:
                snap_u = _snap_point_to_node(p0_abs)
                snap_v = _snap_point_to_node(p1_abs)
                if snap_u is None or snap_v is None:
                    dangling_edges.append({
                        "edge_id": e.cid,
                        "source": snap_u,
                        "target": snap_v,
                        "reason": "unconnected_free_edge",
                    })
                    continue
                raw_u, raw_v = snap_u, snap_v
            else:
                continue

        assert raw_u is not None and raw_v is not None
        # Ensure endpoint vertices exist in `node_by_id` even if they were minimalist unlabeled shapes
        for ep_id in (raw_u, raw_v):
            if ep_id not in node_by_id and ep_id in by_id:
                ep_c = by_id[ep_id]
                rec_ep = {
                    "id": ep_c.cid,
                    "label": _clean_plain_label(ep_c.value) or companion_labels.get(ep_c.cid, ep_c.cid),
                    "raw_label": ep_c.value or "",
                    "kind": classify_shape(ep_c),
                    "role": ep_c.style.get("role", ""),
                    "parent": ep_c.parent,
                    "active": True,
                    "bbox": (round(ep_c.abs_x, 2), round(ep_c.abs_y, 2), round(ep_c.w, 2), round(ep_c.h, 2)),
                }
                nodes.append(rec_ep)
                node_by_id[ep_id] = rec_ep

        sem = _extract_edge_semantics(e) or ("controlflow" if role_e == "control" else "dataflow")
        lbl = _clean_plain_label(e.value)
        explicit_rev = (e.style.get("reversed") == "1" or e.attrib.get("reversed") == "1")
        arrow_rev = (start_arr != "none" and end_arr == "none")
        bidirectional = (start_arr != "none" and end_arr != "none")
        directed = not (start_arr == "none" and end_arr == "none")

        if explicit_rev or arrow_rev:
            visual_reversed_edges.append({
                "edge_id": e.cid,
                "xml_source": raw_u,
                "xml_target": raw_v,
                "reason": "explicit_reversed_flag" if explicit_rev else "startArrow_without_endArrow",
            })
            src_id, tgt_id = (raw_v, raw_u) if arrow_rev else (raw_u, raw_v)
        else:
            src_id, tgt_id = raw_u, raw_v

        sc_e = e.style.get("strokeColor", "").strip().upper()
        is_idle_e = (
            "_idle_" in e.cid
            or e.style.get("inactive") == "1"
            or (e.style.get("dashed") == "1" and sc_e in ("#9CA3AF", "#CBD5E1", "#94A3B8"))
        )
        try:
            sw_e = float(e.style.get("strokeWidth", "1.0"))
        except ValueError:
            sw_e = 1.0

        s_edge = SemanticEdge(
            id=e.cid,
            source_id=src_id,
            target_id=tgt_id,
            source=src_id,
            target=tgt_id,
            source_label=node_by_id[src_id]["label"],
            target_label=node_by_id[tgt_id]["label"],
            label=lbl,
            semantics=sem,
            directed=directed,
            bidirectional=bidirectional,
            active=not is_idle_e,
            stroke_width=sw_e,
        )
        edges.append(s_edge)
        edge_tuples.append((src_id, tgt_id, lbl, sem))

    # Build adjacency for fork/merge & feedback loop detection
    out_adj: Dict[str, List[str]] = {n["id"]: [] for n in nodes}
    in_adj: Dict[str, List[str]] = {n["id"]: [] for n in nodes}
    active_out_adj: Dict[str, List[str]] = {n["id"]: [] for n in nodes}
    for ed in edges:
        u_id, v_id = ed["source_id"], ed["target_id"]
        out_adj.setdefault(u_id, []).append(v_id)
        in_adj.setdefault(v_id, []).append(u_id)
        if ed["active"]:
            active_out_adj.setdefault(u_id, []).append(v_id)
        if ed["bidirectional"] or not ed["directed"]:
            out_adj.setdefault(v_id, []).append(u_id)
            in_adj.setdefault(u_id, []).append(v_id)

    fork_nodes = sorted(nid for nid, nbrs in out_adj.items() if len(set(nbrs)) >= 2)
    merge_nodes = sorted(nid for nid, nbrs in in_adj.items() if len(set(nbrs)) >= 2)

    # Detect directed feedback loops (cycles) via DFS
    feedback_loops: List[List[str]] = []
    seen_cycle_keys: Set[Tuple[str, ...]] = set()
    dir_adj: Dict[str, List[str]] = {}
    for ed in edges:
        if ed["directed"]:
            dir_adj.setdefault(ed["source_id"], []).append(ed["target_id"])
            if ed["bidirectional"]:
                dir_adj.setdefault(ed["target_id"], []).append(ed["source_id"])

    for start_nid in sorted(dir_adj.keys()):
        stack_dfs: List[Tuple[str, List[str]]] = [(start_nid, [start_nid])]
        while stack_dfs:
            cur_n, path_n = stack_dfs.pop()
            for nxt_n in dir_adj.get(cur_n, []):
                if nxt_n == start_nid:
                    cyc = path_n + [start_nid]
                    ring = path_n[:]
                    min_rot = min(range(len(ring)), key=lambda i: ring[i])
                    canon_key = tuple(ring[min_rot:] + ring[:min_rot])
                    if canon_key not in seen_cycle_keys:
                        seen_cycle_keys.add(canon_key)
                        feedback_loops.append(cyc)
                elif nxt_n not in path_n and len(path_n) < 12:
                    stack_dfs.append((nxt_n, path_n + [nxt_n]))

    active_nodes = [n["id"] for n in nodes if n["active"]]
    inactive_nodes = [n["id"] for n in nodes if not n["active"]]

    # Evaluate against `expected_spec` if supplied
    matched_entities: List[Any] = []
    missing_entities: List[Any] = []
    matched_relations: List[Any] = []
    missing_relations: List[Any] = []
    reversed_relations: List[Any] = []
    violated_preserved: List[Any] = []
    violated_forbidden: List[Any] = []
    issues: List[str] = []

    for de in dangling_edges:
        issues.append(f"DANGLING_EDGE: {de['edge_id']} ({de['reason']})")
    for vre in visual_reversed_edges:
        issues.append(f"REVERSED_ARROW_STYLE: {vre['edge_id']} ({vre['reason']})")

    def _norm_key(s: str) -> str:
        return re.sub(r"[\s_]+", " ", str(s or "").strip().lower())

    def _resolve_entity_candidates(ref: Any) -> Tuple[List[str], Optional[bool]]:
        req_active: Optional[bool] = None
        if isinstance(ref, dict):
            rid = str(ref.get("id", "")).strip()
            rlbl = str(ref.get("label", ref.get("name", ""))).strip()
            if "active" in ref and ref["active"] is not None:
                req_active = bool(ref["active"])
            cands: List[str] = []
            if rid and rid in node_by_id:
                cands.append(rid)
            if rlbl:
                nk = _norm_key(rlbl)
                for n_it in nodes:
                    if n_it["id"] not in cands and (
                        _norm_key(n_it["label"]) == nk
                        or _norm_key(n_it["raw_label"]) == nk
                        or (len(nk) >= 2 and nk in _norm_key(n_it["label"]))
                    ):
                        cands.append(n_it["id"])
            if not cands and rid:
                nk_id = _norm_key(rid)
                for n_it in nodes:
                    if _norm_key(n_it["label"]) == nk_id or nk_id in _norm_key(n_it["label"]):
                        cands.append(n_it["id"])
            return cands, req_active

        ref_s = str(ref).strip()
        if not ref_s:
            return [], None
        cands = []
        if ref_s in node_by_id:
            cands.append(ref_s)
        nk = _norm_key(ref_s)
        for n_it in nodes:
            if n_it["id"] in cands:
                continue
            nl = _norm_key(n_it["label"])
            nr = _norm_key(n_it["raw_label"])
            nrole = _norm_key(n_it["role"])
            if nl == nk or nr == nk or nrole == nk or (len(nk) >= 2 and nk in nl):
                cands.append(n_it["id"])
        return cands, None

    def _parse_rel_item(rel: Any) -> Tuple[Any, Any, str, str, Optional[bool]]:
        if isinstance(rel, dict):
            s_ref = rel.get("source", rel.get("src", rel.get("from", rel.get("source_id", ""))))
            t_ref = rel.get("target", rel.get("dst", rel.get("to", rel.get("target_id", ""))))
            r_lbl = str(rel.get("label", "") or "").strip()
            r_sem = str(rel.get("semantics", rel.get("edge_semantics", "")) or "").strip().lower()
            r_act = bool(rel["active"]) if ("active" in rel and rel["active"] is not None) else None
            return s_ref, t_ref, r_lbl, r_sem, r_act
        if isinstance(rel, (tuple, list)) and len(rel) >= 2:
            s_ref, t_ref = rel[0], rel[1]
            r_lbl = str(rel[2] or "").strip() if len(rel) >= 3 and rel[2] is not None else ""
            r_sem = str(rel[3] or "").strip().lower() if len(rel) >= 4 and rel[3] is not None else ""
            return s_ref, t_ref, r_lbl, r_sem, None
        raise ValueError(f"Unsupported relation spec entry: {rel!r}")

    def _edge_matches_dir(
        ed: SemanticEdge, u_set: Set[str], v_set: Set[str], req_lbl: str, req_sem: str, req_act: Optional[bool],
    ) -> bool:
        dir_ok = (ed["source_id"] in u_set and ed["target_id"] in v_set) or (
            (ed["bidirectional"] or (not ed["directed"] and (req_sem == "topology" or ed["semantics"] == "topology")))
            and ed["source_id"] in v_set
            and ed["target_id"] in u_set
        )
        if not dir_ok:
            return False
        if req_lbl and _norm_key(req_lbl) not in _norm_key(ed["label"]):
            return False
        if req_sem and ed["semantics"] != req_sem:
            return False
        if req_act is not None and bool(ed["active"]) != req_act:
            return False
        return True

    node_coverage = 1.0
    edge_accuracy = 1.0

    if expected_spec is not None:
        rev_c = expected_spec.get("revision_constraints") or {}
        spec_entities = list(expected_spec.get("entities") or [])
        for pe in (expected_spec.get("preserve_entities") or rev_c.get("preserve_entities") or []):
            if pe not in spec_entities:
                spec_entities.append(pe)

        for ent in spec_entities:
            cands, req_act = _resolve_entity_candidates(ent)
            if req_act is not None:
                cands = [cid_m for cid_m in cands if bool(node_by_id[cid_m]["active"]) == req_act]
            if cands:
                matched_entities.append(ent)
            else:
                missing_entities.append(ent)
                issues.append(f"MISSING_ENTITY: {ent!r}")
        if spec_entities:
            node_coverage = round(len(matched_entities) / float(len(spec_entities)), 4)

        spec_relations = list(expected_spec.get("relations") or [])
        for rel in spec_relations:
            s_ref, t_ref, r_lbl, r_sem, r_act = _parse_rel_item(rel)
            u_cands, _ = _resolve_entity_candidates(s_ref)
            v_cands, _ = _resolve_entity_candidates(t_ref)
            u_set, v_set = set(u_cands), set(v_cands)
            if u_set and v_set and any(_edge_matches_dir(ed, u_set, v_set, r_lbl, r_sem, r_act) for ed in edges):
                matched_relations.append(rel)
            else:
                # Check if reversed edge v -> u exists!
                has_rev = bool(
                    u_set
                    and v_set
                    and any(_edge_matches_dir(ed, v_set, u_set, "", "", None) for ed in edges)
                )
                if has_rev:
                    reversed_relations.append(rel)
                    issues.append(f"REVERSED_RELATION: expected {s_ref!r} -> {t_ref!r}, found reverse direction")
                missing_relations.append(rel)
                if not has_rev:
                    issues.append(f"MISSING_RELATION: {s_ref!r} -> {t_ref!r}")
        if spec_relations:
            edge_accuracy = round(len(matched_relations) / float(len(spec_relations)), 4)

        pres_relations = list(expected_spec.get("preserve_relations") or [])
        for pr in (rev_c.get("preserve_relations") or []):
            if pr not in pres_relations:
                pres_relations.append(pr)
        for prel in pres_relations:
            s_ref, t_ref, r_lbl, r_sem, r_act = _parse_rel_item(prel)
            u_cands, _ = _resolve_entity_candidates(s_ref)
            v_cands, _ = _resolve_entity_candidates(t_ref)
            u_set, v_set = set(u_cands), set(v_cands)
            if not (u_set and v_set and any(_edge_matches_dir(ed, u_set, v_set, r_lbl, r_sem, r_act) for ed in edges)):
                violated_preserved.append(prel)
                has_rev = bool(
                    u_set
                    and v_set
                    and any(_edge_matches_dir(ed, v_set, u_set, "", "", None) for ed in edges)
                )
                if has_rev and prel not in reversed_relations:
                    reversed_relations.append(prel)
                issues.append(
                    f"VIOLATED_PRESERVED_RELATION: {s_ref!r} -> {t_ref!r} "
                    f"({'reversed' if has_rev else 'dropped'})"
                )
        if not spec_relations and pres_relations:
            edge_accuracy = round(
                (len(pres_relations) - len(violated_preserved)) / float(len(pres_relations)), 4
            )

        for frel in (expected_spec.get("forbid_relations") or []):
            s_ref, t_ref, r_lbl, r_sem, r_act = _parse_rel_item(frel)
            u_cands, _ = _resolve_entity_candidates(s_ref)
            v_cands, _ = _resolve_entity_candidates(t_ref)
            if u_cands and v_cands and any(
                _edge_matches_dir(ed, set(u_cands), set(v_cands), r_lbl, r_sem, r_act) for ed in edges
            ):
                violated_forbidden.append(frel)
                issues.append(f"FORBIDDEN_RELATION_PRESENT: {s_ref!r} -> {t_ref!r}")

        if expected_spec.get("require_fork") and not fork_nodes:
            issues.append("MISSING_FORK_BRANCH: expected >= 1 fork/branch node (out-degree >= 2)")
        if expected_spec.get("require_merge") and not merge_nodes:
            issues.append("MISSING_MERGE_NODE: expected >= 1 merge node (in-degree >= 2)")
        if expected_spec.get("require_feedback_loop") and not feedback_loops:
            issues.append("MISSING_FEEDBACK_LOOP: expected >= 1 directed cycle / feedback loop")

    passed = len(issues) == 0
    return {
        "nodes": nodes,
        "edges": edges,
        "edge_tuples": edge_tuples,
        "node_count": len(nodes),
        "edge_count": len(edges),
        "active_nodes": active_nodes,
        "inactive_nodes": inactive_nodes,
        "active_edges": [ed["id"] for ed in edges if ed["active"]],
        "inactive_edges": [ed["id"] for ed in edges if not ed["active"]],
        "fork_nodes": fork_nodes,
        "merge_nodes": merge_nodes,
        "has_fork": len(fork_nodes) > 0,
        "has_merge": len(merge_nodes) > 0,
        "feedback_loops": feedback_loops,
        "has_feedback_loop": len(feedback_loops) > 0,
        "dangling_edges": dangling_edges,
        "visual_reversed_edges": visual_reversed_edges,
        "node_coverage": node_coverage,
        "edge_accuracy": edge_accuracy,
        "matched_entities": matched_entities,
        "missing_entities": missing_entities,
        "matched_relations": matched_relations,
        "missing_relations": missing_relations,
        "reversed_relations": reversed_relations,
        "preserved_relations_ok": len(violated_preserved) == 0,
        "violated_preserved_relations": violated_preserved,
        "violated_forbidden_relations": violated_forbidden,
        "issues": issues,
        "passed": passed,
    }


def audit_academic_quality(
    path: Union[Path, str],
    slot_pt: Optional[float] = None,
    figure_genre: str = "systems_arch",
    *,
    asset_policy: str = _DEFAULT_ASSET_POLICY,
    strict_pure_vector: Optional[bool] = None,
    complexity: str = "flagship",
    genre: Optional[str] = None,
    expected_spec: Optional[Dict[str, Any]] = None,
) -> Dict[str, object]:
    """
    v20 Genre-Aware, Asset-Policy-Aware & Three-Tier Layered Academic Quality Auditor
    (100% backward compatible with v15–v19 gates):
      - Supports unified `asset_policy` (`"hybrid_publication"` | `"vector_only"`),
        `complexity` (`"flagship"` | `"standard"` | `"auxiliary"`), and `genre` / `figure_genre`.
      - Separates findings into `layered_audit`:
          1. `scientific_correctness` (hard fail): dangling/unconnected/reversed edges,
             generated empirical assets, missing required graph relations.
          2. `readability_and_integrity` (hard fail): severe text/box overlaps, severe
             text crowding/clipping, tiny unreadable font, broken image data URIs.
          3. `style_and_composition` (advisory): hue count, border nesting, symmetry/monotony,
             ink density, spatial balance, with reasoned genre/task exceptions.
    """
    req_genre, canon_genre, is_topo_geom_genre = _resolve_genre(figure_genre=figure_genre, genre=genre)
    reported_figure_genre = figure_genre if genre is None else req_genre
    figure_genre = canon_genre
    comp_norm = str(complexity or "flagship").strip().lower()
    if comp_norm not in VALID_COMPLEXITIES:
        raise ValueError(f"Unsupported complexity {complexity!r}; expected one of {VALID_COMPLEXITIES}")
    eff_policy = _resolve_xml_asset_policy(path, asset_policy, strict_pure_vector)

    pw, ph, cells, by_id = parse_drawio(path)
    if slot_pt is not None:
        eff_slot_pt = float(slot_pt)
    elif pw >= 600:
        eff_slot_pt = 485.0
    elif pw >= 445:
        eff_slot_pt = 380.0
    else:
        eff_slot_pt = 236.0
    scale = eff_slot_pt / max(1.0, float(pw))

    counts: Dict[str, int] = {}
    vivid_fills: List[Tuple[str, str, float]] = []
    vivid_strokes: List[Tuple[str, str, float]] = []
    seen_strokes = set()
    hue_sector_map: Dict[str, set] = {}
    top_subcaps: List[Tuple[str, str, float]] = []

    def _record_hue(hx: str) -> None:
        sec = classify_hue_sector(hx)
        if sec is not None:
            hue_sector_map.setdefault(sec, set()).add(hx.strip().upper())
    nested_groups = 0
    split_stage_count = 0
    stacked_container_count = 0
    block_arrow_count = 0
    curved_edge_count = 0
    standalone_large_icons = 0
    step_badge_count = 0

    # v11 mechanism counters
    sequence_count = 0
    timeline_count = 0
    contrast_pair_count = 0
    slot_rail_count = 0
    code_snippet_count = 0
    tree_dag_count = 0
    state_machine_count = 0
    zoom_callout_count = 0
    contrastive_matrix_count = 0
    moe_routing_fan_count = 0
    colorbar_count = 0
    vector_rail_count = 0
    unet_stage_count = 0
    isometric_plane_stack_count = 0
    isometric_pyramid_count = 0
    transformer_block_count = 0
    skip_or_fork_edge_count = 0
    overloaded_code_snippets: List[Tuple[str, int]] = []

    printed_fonts: List[float] = []
    text_h_fills: List[float] = []
    bloated_containers: List[Tuple[str, float, float]] = []
    cramped_containers: List[Tuple[str, float, float]] = []
    box_word_counts: List[int] = []
    verbose_boxes: List[Tuple[str, int, int]] = []
    bullet_boxes: List[str] = []
    total_words = 0

    for c in cells:
        is_cbar_step = c.style.get("colorbarStep") == "1"
        # v12/v17 Hue-Harmony scan across categorical style colors, inline HTML colors & embedded SVGs
        # (continuous 1D quantitative colorbar step cells are excluded from categorical hue clutter)
        if not is_cbar_step:
            for ckey in ("fillColor", "headerFillColor", "topFillColor", "fillLeft", "fillRight", "accentColor", "strokeColor", "fontColor"):
                col_v = c.style.get(ckey, "")
                if col_v:
                    _record_hue(col_v)
            if c.value:
                for inline_hx in re.findall(r"color\s*:\s*(#[0-9a-fA-F]{6})\b", c.value, flags=re.I):
                    _record_hue(inline_hx)
        img_uri = c.style.get("image", "")
        if img_uri.startswith("data:image/svg+xml"):
            if "," in img_uri:
                b64_part = img_uri.split(",", 1)[1]
                try:
                    svg_txt = base64.b64decode(b64_part).decode("utf-8", errors="ignore")
                    svg_hxs = re.findall(r'(?:fill|stroke)="(#[0-9a-fA-F]{6})"', svg_txt, flags=re.I)
                    if c.style.get("role") == "miniature":
                        for svg_hx in svg_hxs:
                            _record_hue(svg_hx)
                    else:
                        # For 32x32 duotone icons, record only the icon's dominant chromatic hue
                        # (ignores 1-2px decorative gold PCIe pins / LED dots while still catching
                        # icons explicitly tinted with an extraneous accent family!)
                        ico_counts: Dict[str, List[str]] = {}
                        for svg_hx in svg_hxs:
                            sec = classify_hue_sector(svg_hx)
                            if sec is not None:
                                ico_counts.setdefault(sec, []).append(svg_hx.strip().upper())
                        if ico_counts:
                            dom_sec, dom_hxs = max(ico_counts.items(), key=lambda kv: len(kv[1]))
                            for dhx in dom_hxs:
                                hue_sector_map.setdefault(dom_sec, set()).add(dhx)
                except Exception:
                    pass

        for skey in ("strokeColor", "accentColor"):
            sc = c.style.get(skey, "")
            hsv = hex_hsv(sc)
            if hsv is not None:
                _, sat, val = hsv
                max_stroke_sat = (
                    0.82 if (figure_genre in ("ai_mechanism", "cognitive_composite") and val <= 0.52) else 0.72
                )
                if sat > max_stroke_sat and val > 0.35 and sc.upper() not in seen_strokes:
                    seen_strokes.add(sc.upper())
                    vivid_strokes.append((c.cid, sc, round(sat, 2)))

        if c.is_edge:
            if c.style.get("curved") == "1":
                curved_edge_count += 1
            e_sem = c.style.get("semanticKind", "")
            if e_sem in ("skip_arc", "fork_fan_edge") or c.cid.startswith("skip_"):
                skip_or_fork_edge_count += 1
            if c.value and c.style.get("role") not in ("badge", "decor"):
                e_plain = re.sub(r"<br\s*/?>", " ", c.value, flags=re.I)
                e_plain = re.sub(r"<[^>]+>", "", e_plain)
                e_plain = e_plain.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").strip()
                if e_plain:
                    total_words += len([w for w in re.split(r"\s+", e_plain) if w])
            continue

        if not c.is_vertex:
            continue
        sem = c.style.get("semanticKind", "")
        if sem == "isometric_plane_stack":
            isometric_plane_stack_count += 1
        elif sem == "isometric_pyramid":
            isometric_pyramid_count += 1
        if c.style.get("role") == "badge":
            step_badge_count += 1
        if c.style.get("role") == "zone" or c.style.get("shape") == "titledGroup":
            if c.style.get("stackBg") != "1" and sem not in (
                "sequence_diagram", "timeline_lanes", "tree_dag", "state_machine",
                "zoom_callout", "contrastive_matrix", "moe_routing_fan", "colorbar_legend",
                "vector_rail", "unet_stage", "transformer_block",
            ):
                nested_groups += 1
            if sem == "split_stage":
                split_stage_count += 1
            elif sem == "stacked_container":
                stacked_container_count += 1
            elif sem == "sequence_diagram":
                sequence_count += 1
            elif sem == "timeline_lanes":
                timeline_count += 1
                t_fs = float(c.style.get("fontSize", "8.6"))
                printed_fonts.append(t_fs * scale)
            elif sem == "contrast_pair":
                contrast_pair_count += 1
            elif sem == "tree_dag":
                tree_dag_count += 1
            elif sem == "state_machine":
                state_machine_count += 1
            elif sem == "zoom_callout":
                zoom_callout_count += 1
            elif sem == "contrastive_matrix":
                contrastive_matrix_count += 1
            elif sem == "moe_routing_fan":
                moe_routing_fan_count += 1
            elif sem == "colorbar_legend":
                colorbar_count += 1
            elif sem == "vector_rail":
                vector_rail_count += 1
            elif sem == "unet_stage":
                unet_stage_count += 1
            elif sem == "transformer_block":
                transformer_block_count += 1

        if sem == "slot_rail":
            slot_rail_count += 1
            sr_fs = float(c.style.get("fontSize", "8.8"))
            printed_fonts.append(sr_fs * scale)
        elif sem == "code_snippet":
            code_snippet_count += 1
            n_clines = int(float(c.style.get("codeLineCount", str(max(1, len((c.value or "").splitlines()))))))
            if n_clines > 10:
                overloaded_code_snippets.append((c.cid, n_clines))
            cs_fs = float(c.style.get("fontSize", "8.6"))
            printed_fonts.append(cs_fs * scale)

        if (
            c.style.get("shape") == "image"
            and c.style.get("role") not in ("miniature", "decor")
            and max(c.w, c.h) >= 24.0
        ):
            standalone_large_icons += 1

        max_fill_sat = 0.35 if figure_genre == "systems_arch" else 0.48
        if c.style.get("role") not in ("badge", "decor") and (c.w * c.h) >= 400.0:
            for key in ("fillColor", "headerFillColor", "topFillColor", "fillLeft", "fillRight"):
                fc = c.style.get(key, "")
                hsv = hex_hsv(fc)
                if hsv is not None:
                    _, sat, val = hsv
                    if sat > max_fill_sat and val > 0.25:
                        vivid_fills.append((c.cid, fc, round(sat, 2)))

        plain_val = re.sub(r"<br\s*/?>", " ", c.value or "", flags=re.I)
        plain_val = re.sub(r"<[^>]+>", "", plain_val)
        plain_val = plain_val.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").strip()
        if plain_val and c.style.get("role") not in ("badge", "decor"):
            total_words += len([w for w in re.split(r"\s+", plain_val) if w])
        if re.match(r"^\([a-d]\)\s+\S+", plain_val):
            if c.abs_y < ph * 0.14:
                top_subcaps.append((c.cid, plain_val[:36], round(c.abs_y, 1)))

        kind = classify_shape(c)
        # v7/v8/v10/v11 container-to-text, printed font & text-budget audit on leaf text containers
        if (
            kind in ("clean_rect", "icon_card", "accent_callout", "cylinder", "cube", "bridge_banner")
            and c.style.get("role") not in ("badge", "decor", "zone")
            and plain_val
            and c.h >= 18.0
        ):
            base_fs = float(c.style.get("fontSize", "9.5"))
            tw, th, n_lines, med_fs, min_fs = estimate_html_text_metrics(c.value, base_fs)
            n_words = len([w for w in re.split(r"\s+", plain_val) if w])
            box_word_counts.append(n_words)
            if n_words > 12 or n_lines >= 4:
                verbose_boxes.append((c.cid, n_words, n_lines))
            if "•" in plain_val:
                bullet_boxes.append(c.cid)
            if n_lines > 0:
                printed_fonts.append(med_fs * scale)
                printed_fonts.append(min_fs * scale)
                avail_h = c.h
                if kind == "cylinder":
                    avail_h = max(10.0, c.h - min(float(c.style.get("size", "10.5")), c.h * 0.28) * 1.1)
                elif kind == "cube":
                    avail_h = max(10.0, c.h - min(float(c.style.get("size", "8.5")), min(c.w, c.h) * 0.28))
                h_fill = th / max(1.0, avail_h)
                text_h_fills.append(h_fill)
                if h_fill < 0.44:
                    bloated_containers.append((c.cid, round(h_fill, 2), round(med_fs * scale, 2)))
                elif h_fill > 0.96:
                    cramped_containers.append((c.cid, round(h_fill, 2), round(med_fs * scale, 2)))
        elif (
            kind in ("icon_tile", "actor_node", "block_arrow", "cloud", "multi_doc", "seq_actor", "tree_node", "state_node")
            and c.style.get("role") not in ("badge", "decor", "zone")
            and plain_val
        ):
            # Pictorial silhouettes, sequence actors & graph/FSM nodes are exempt from bloated_container_warning,
            # while still audited for printed font size, verbosity & bullet-list hygiene
            base_fs = float(c.style.get("fontSize", "9.5"))
            _, _, n_lines, med_fs, min_fs = estimate_html_text_metrics(c.value, base_fs)
            n_words = len([w for w in re.split(r"\s+", plain_val) if w])
            box_word_counts.append(n_words)
            if n_words > 12 or n_lines >= 4:
                verbose_boxes.append((c.cid, n_words, n_lines))
            if "•" in plain_val:
                bullet_boxes.append(c.cid)
            if n_lines > 0:
                printed_fonts.append(med_fs * scale)
                printed_fonts.append(min_fs * scale)

        if kind == "block_arrow":
            block_arrow_count += 1
            continue
        if kind in ("edge", "non_actor", "micro_cell"):
            continue
        counts[kind] = counts.get(kind, 0) + 1

    icon_cells = sum(
        1 for c in cells
        if c.is_vertex and c.style.get("shape") == "image" and c.style.get("role") != "miniature"
    )
    total = sum(counts.values())
    deco_polys = sum(counts.get(k, 0) for k in ("hexagon", "diamond", "parallelogram", "trapezoid"))
    med_pt = round(sorted(printed_fonts)[len(printed_fonts) // 2], 2) if printed_fonts else 0.0
    min_pt = round(min(printed_fonts), 2) if printed_fonts else 0.0
    med_hfill = round(sorted(text_h_fills)[len(text_h_fills) // 2], 2) if text_h_fills else 0.0
    med_words = round(sorted(box_word_counts)[len(box_word_counts) // 2], 1) if box_word_counts else 0.0
    max_words = max(box_word_counts) if box_word_counts else 0
    tiny_min_med = 7.2 if figure_genre == "talk_slide" else 5.3
    tiny_min_abs = 6.0 if figure_genre == "talk_slide" else 4.5
    tiny_warn = bool(printed_fonts) and (med_pt < tiny_min_med or min_pt < tiny_min_abs)

    # v10/v11/v17 Anti-Box-itis & Mechanism Richness metrics
    clean_rects = counts.get("clean_rect", 0)
    icon_cards = counts.get("icon_card", 0)
    box_like_count = clean_rects + icon_cards
    plain_rect_ratio = round(clean_rects / total, 3) if total > 0 else 0.0
    box_like_ratio = round(box_like_count / total, 3) if total > 0 else 0.0
    icon_card_ratio = round(icon_cards / total, 3) if total > 0 else 0.0
    pictorial_icon_count = counts.get("icon_tile", 0) + counts.get("actor_node", 0) + standalone_large_icons
    rich_kinds = (
        "icon_tile", "actor_node", "slot_queue", "bridge_banner",
        "cloud", "multi_doc", "chevron_flow", "cylinder", "cube", "document",
        "stacked", "miniature", "accent_callout",
        # v11 + v17 + v18 rich explanatory & AI mechanism kinds
        "seq_actor", "slot_rail", "code_snippet", "tree_node", "state_node",
        "ring_buffer", "dimension_bar", "status_badge",
        "tensor_volume", "operator_node", "contrastive_matrix", "moe_routing_fan",
        "trapezoid_encoder", "isometric_plane_stack", "isometric_pyramid", "transformer_sublayer",
    )
    v11_mechanism_count = (
        sequence_count + timeline_count + (1 if contrast_pair_count > 0 else 0)
        + slot_rail_count + code_snippet_count + tree_dag_count
        + state_machine_count + zoom_callout_count
        + contrastive_matrix_count + moe_routing_fan_count
        + vector_rail_count + unet_stage_count + transformer_block_count
    )
    rich_shape_count = (
        sum(counts.get(k, 0) for k in rich_kinds)
        + block_arrow_count
        + split_stage_count
        + stacked_container_count
        + curved_edge_count
        + sequence_count
        + timeline_count
        + zoom_callout_count
        + contrastive_matrix_count
        + moe_routing_fan_count
        + colorbar_count
        + vector_rail_count
        + unet_stage_count
        + transformer_block_count
    )
    distinct_visual_kinds = (
        len(counts)
        + (1 if block_arrow_count > 0 else 0)
        + (1 if split_stage_count > 0 else 0)
        + (1 if stacked_container_count > 0 else 0)
        + (1 if curved_edge_count > 0 else 0)
        + (1 if sequence_count > 0 else 0)
        + (1 if timeline_count > 0 else 0)
        + (1 if contrast_pair_count > 0 else 0)
        + (1 if zoom_callout_count > 0 else 0)
        + (1 if contrastive_matrix_count > 0 else 0)
        + (1 if moe_routing_fan_count > 0 else 0)
        + (1 if colorbar_count > 0 else 0)
        + (1 if vector_rail_count > 0 else 0)
        + (1 if unet_stage_count > 0 else 0)
        + (1 if transformer_block_count > 0 else 0)
    )
    box_monotony_warn = bool(
        comp_norm != "auxiliary"
        and not is_topo_geom_genre
        and total >= 6
        and (
            box_like_ratio > 0.72
            or (icon_cards >= 5 and icon_card_ratio > 0.50)
            or (total >= 8 and distinct_visual_kinds <= 2)
        )
    )

    # Gate 14 (v13): Anti-Whitespace Bloat & Container Information-Density Auditor
    ws_step = 4.0
    gw = max(1, int(round(pw / ws_step)))
    gh = max(1, int(round(ph / ws_step)))
    occ_grid: List[List[bool]] = [[False] * gw for _ in range(gh)]
    ws_containers: List[ParsedCell] = []
    ws_fg_cells: List[ParsedCell] = []
    ws_edges: List[ParsedCell] = []
    ub_x0, ub_y0, ub_x1, ub_y1 = float(pw), float(ph), 0.0, 0.0
    for c in cells:
        if c.is_edge:
            ws_edges.append(c)
            continue
        if not c.is_vertex or c.w <= 0.0 or c.h <= 0.0:
            continue
        if c.style.get("stackBg") == "1":
            continue
        ub_x0 = min(ub_x0, c.abs_x)
        ub_y0 = min(ub_y0, c.abs_y)
        ub_x1 = max(ub_x1, c.abs_x + c.w)
        ub_y1 = max(ub_y1, c.abs_y + c.h)
        sem = c.style.get("semanticKind", "")
        if sem in (
            "sequence_diagram", "timeline_lanes", "tree_dag", "state_machine",
            "zoom_callout", "contrastive_matrix", "moe_routing_fan", "colorbar_legend",
            "vector_rail", "unet_stage", "isometric_plane_stack", "isometric_pyramid",
        ):
            ws_fg_cells.append(c)
            continue
        is_cont = (
            c.style.get("role") == "zone"
            or c.style.get("shape") == "titledGroup"
            or sem in ("split_stage", "stacked_container", "contrast_pair", "dashed_group")
            or (c.style.get("dashed") == "1" and (c.w * c.h) >= 4000.0)
        )
        if is_cont:
            if (c.w * c.h) >= 5500.0:
                ws_containers.append(c)
            continue
        if (
            c.style.get("fillColor") == "none"
            and c.style.get("strokeColor") == "none"
            and not (c.value or "").strip()
            and c.style.get("shape") != "image"
        ):
            continue
        ws_fg_cells.append(c)

    if ub_x1 > ub_x0 and ub_y1 > ub_y0 and pw > 0 and ph > 0:
        outer_margin_waste = max(0.0, 1.0 - ((ub_x1 - ub_x0) * (ub_y1 - ub_y0)) / float(pw * ph))
    else:
        outer_margin_waste = 1.0

    for c in ws_fg_cells:
        x0, y0, x1, y1 = c.abs_x, c.abs_y, c.abs_x + c.w, c.abs_y + c.h
        # Trim borderless transparent text/icon-tile wrappers to true text extent so empty padding isn't counted as fill
        if (
            c.style.get("fillColor") == "none"
            and c.style.get("strokeColor") == "none"
            and c.style.get("shape") != "image"
            and (c.value or "").strip()
        ):
            base_fs = float(c.style.get("fontSize", "9.5"))
            tw, th, _, _, _ = estimate_html_text_metrics(c.value, base_fs)
            tw = min(c.w, max(tw + 6.0, 14.0))
            th = min(c.h, max(th + 4.0, 10.0))
            al = c.style.get("align", "center")
            if al == "left":
                x1 = x0 + tw
            elif al == "right":
                x0 = x1 - tw
            else:
                cx = 0.5 * (x0 + x1)
                x0, x1 = cx - 0.5 * tw, cx + 0.5 * tw
            valign = c.style.get("verticalAlign", "middle")
            if valign == "top":
                y1 = y0 + th
            elif valign == "bottom":
                y0 = y1 - th
            else:
                cy = 0.5 * (y0 + y1)
                y0, y1 = cy - 0.5 * th, cy + 0.5 * th
        gx0 = max(0, int((x0 - 2.0) / ws_step))
        gy0 = max(0, int((y0 - 2.0) / ws_step))
        gx1 = min(gw, int(math.ceil((x1 + 2.0) / ws_step)))
        gy1 = min(gh, int(math.ceil((y1 + 2.0) / ws_step)))
        for gy in range(gy0, gy1):
            row = occ_grid[gy]
            for gx in range(gx0, gx1):
                row[gx] = True

    for e in ws_edges:
        pts = compute_edge_polyline(e, by_id)
        for i in range(len(pts) - 1):
            xA, yA = pts[i]
            xB, yB = pts[i + 1]
            n_s = max(2, int(math.hypot(xB - xA, yB - yA) / ws_step) + 1)
            for k in range(n_s + 1):
                t = k / float(n_s)
                gx = int((xA + (xB - xA) * t) / ws_step)
                gy = int((yA + (yB - yA) * t) / ws_step)
                for dy in (-1, 0, 1):
                    ry = gy + dy
                    if 0 <= ry < gh:
                        row = occ_grid[ry]
                        for dx in (-1, 0, 1):
                            rx = gx + dx
                            if 0 <= rx < gw:
                                row[rx] = True

    # Canvas foreground coverage inside union content bbox
    ugx0, ugy0 = max(0, int(ub_x0 / ws_step)), max(0, int(ub_y0 / ws_step))
    ugx1, ugy1 = min(gw, int(math.ceil(ub_x1 / ws_step))), min(gh, int(math.ceil(ub_y1 / ws_step)))
    if ugx1 > ugx0 and ugy1 > ugy0:
        u_true = sum(1 for r in range(ugy0, ugy1) for c_i in range(ugx0, ugx1) if occ_grid[r][c_i])
        canvas_fg_coverage = u_true / float((ugy1 - ugy0) * (ugx1 - ugx0))
    else:
        canvas_fg_coverage = 0.0

    ws_bloat_containers: List[Dict[str, object]] = []
    worst_c_fill = 1.0
    worst_c_dead = 0.0
    audited_cont_count = 0
    ws_min_cont_fill = 0.34 if figure_genre == "talk_slide" else (0.35 if figure_genre in ("ai_mechanism", "cognitive_composite") else 0.50)
    ws_max_cont_dead = 0.38 if figure_genre == "talk_slide" else (0.28 if figure_genre in ("ai_mechanism", "cognitive_composite") else 0.22)
    for c in ws_containers:
        if c.style.get("shape") == "titledGroup":
            hdr_h = float(c.style.get("headerH", "24"))
        elif c.style.get("semanticKind") == "boundary_frame":
            hdr_h = 22.0 if c.style.get("titlePos", "top_left_inset") == "top_left_inset" else 6.0
        else:
            hdr_h = 18.0 if (c.value or "").strip() else 6.0
        ix0, iy0 = c.abs_x + 6.0, c.abs_y + hdr_h + 4.0
        ix1, iy1 = c.abs_x + c.w - 6.0, c.abs_y + c.h - 6.0
        if (ix1 - ix0) < 48.0 or (iy1 - iy0) < 36.0:
            continue
        gx0, gy0 = max(0, int(ix0 / ws_step)), max(0, int(iy0 / ws_step))
        gx1, gy1 = min(gw, int(ix1 / ws_step)), min(gh, int(iy1 / ws_step))
        if gx1 <= gx0 or gy1 <= gy0:
            continue
        sub = [occ_grid[r][gx0:gx1] for r in range(gy0, gy1)]
        sub_cells = len(sub) * len(sub[0])
        c_fill = sum(1 for row in sub for v in row if v) / float(sub_cells)
        c_dead, (dr0, dc0, dr1, dc1) = _largest_empty_rect_grid(sub)
        audited_cont_count += 1
        worst_c_fill = min(worst_c_fill, c_fill)
        worst_c_dead = max(worst_c_dead, c_dead)
        if c_fill < ws_min_cont_fill or c_dead > ws_max_cont_dead:
            dz_bbox = (
                round((gx0 + dc0) * ws_step, 1),
                round((gy0 + dr0) * ws_step, 1),
                round((gx0 + dc1) * ws_step, 1),
                round((gy0 + dr1) * ws_step, 1),
            )
            reasons = []
            if c_fill < ws_min_cont_fill:
                reasons.append(f"fg_fill={c_fill:.2f}<{ws_min_cont_fill:.2f}")
            if c_dead > ws_max_cont_dead:
                reasons.append(f"dead_zone={c_dead:.2f}>{ws_max_cont_dead:.2f}")
            ws_bloat_containers.append({
                "cid": c.cid,
                "bbox": (round(c.abs_x, 1), round(c.abs_y, 1), round(c.w, 1), round(c.h, 1)),
                "fg_fill": round(c_fill, 3),
                "max_dead_rect": round(c_dead, 3),
                "dead_zone_bbox": dz_bbox,
                "reason": ", ".join(reasons),
                "suggestion": (
                    f"Tighten container '{c.cid}' ({c.w:.0f}x{c.h:.0f}) around dead zone {dz_bbox}, "
                    "or replace sparse floating icons with concrete bit/index/register sub-structures."
                ),
            })
    if audited_cont_count == 0:
        worst_c_fill = canvas_fg_coverage

    ws_max_margin = (
        0.65
        if comp_norm == "auxiliary"
        else (0.36 if figure_genre == "talk_slide" else (0.22 if figure_genre in ("ai_mechanism", "cognitive_composite") else 0.18))
    )
    ws_min_canvas_fg = (
        0.12
        if comp_norm == "auxiliary"
        else (0.22 if figure_genre == "talk_slide" else (0.34 if figure_genre in ("ai_mechanism", "cognitive_composite") else 0.38))
    )
    whitespace_bloat_warn = (
        False
        if comp_norm == "auxiliary"
        else bool(
            (outer_margin_waste > ws_max_margin and (pw * ph) >= 40000)
            or (len(ws_containers) > 0 and canvas_fg_coverage < ws_min_canvas_fg)
            or len(ws_bloat_containers) > 0
        )
    )

    # Gate 15 (v14): Anti-Border-Spam & Selective Framing Auditor (Law 13)
    # 1. Identify visible-bordered containers (explicit zone/group containers OR any visible-bordered
    #    box that geometrically encloses >= 1 non-decor child vertex) and count bordered vs borderless zones.
    def _has_visible_border(cell: ParsedCell) -> bool:
        st_col = (cell.style.get("strokeColor") or "").strip().lower()
        if st_col in ("", "none", "transparent"):
            return False
        try:
            sw_val = float(cell.style.get("strokeWidth", "1.0"))
        except ValueError:
            sw_val = 1.0
        return sw_val > 0.0

    def _encloses(outer: ParsedCell, inner: ParsedCell, tol: float = 1.5) -> bool:
        return (
            outer.cid != inner.cid
            and outer.abs_x <= inner.abs_x + tol
            and outer.abs_y <= inner.abs_y + tol
            and (outer.abs_x + outer.w) >= (inner.abs_x + inner.w - tol)
            and (outer.abs_y + outer.h) >= (inner.abs_y + inner.h - tol)
            and (inner.w * inner.h) < 0.90 * (outer.w * outer.h)
        )

    non_decor_verts: List[ParsedCell] = [
        c for c in cells
        if c.is_vertex
        and c.w > 0.0
        and c.h > 0.0
        and c.style.get("stackBg") != "1"
        and c.style.get("role", "") not in ("badge", "decor", "subcaption", "divider")
    ]
    all_large_zones: List[ParsedCell] = []
    bordered_zones: List[ParsedCell] = []
    bordered_boxes_all: List[ParsedCell] = []
    bordered_containers: List[ParsedCell] = []

    for c in non_decor_verts:
        sh = c.style.get("shape", "")
        sem = c.style.get("semanticKind", "")
        role = c.style.get("role", "")
        if sh in ("image", "curlyBracket", "mxgraph.arrows2.arrow", "mxgraph.arrows2.twoWayArrow", "accentCallout"):
            continue
        if sem in ("status_badge", "block_arrow", "dimension_bar", "phase_strip", "slot_rail", "code_snippet", "sequence_diagram", "timeline_lanes", "timeline_lane", "tree_dag", "state_machine", "zoom_callout", "contrastive_matrix", "moe_routing_fan", "colorbar_legend", "vector_rail", "vector_rail_cell", "unet_stage", "unet_slab", "isometric_plane_stack", "isometric_pyramid", "transformer_block") or re.search(r"_rail\d+$", c.cid):
            continue
        vis_border = _has_visible_border(c)
        is_zone_cont = (
            role == "zone"
            or sh in ("titledGroup", "borderlessZone", "splitStage")
            or sem in ("split_stage", "stacked_container", "contrast_pair", "dashed_group", "borderless_zone", "boundary_frame")
        )
        if is_zone_cont and (c.w * c.h) >= 4000.0:
            all_large_zones.append(c)
            if vis_border:
                bordered_zones.append(c)
        if vis_border and (c.w * c.h) >= 600.0 and min(c.w, c.h) >= 16.0:
            is_graph_node = (sh in ("splitRect", "doubleCircle") or "ellipse" in c.style or sem in ("tree_node", "state_node"))
            if not is_graph_node:
                bordered_boxes_all.append(c)
            has_child = any(_encloses(c, ch) for ch in non_decor_verts)
            if is_zone_cont or (has_child and not is_graph_node):
                bordered_containers.append(c)

    # Longest strict containment chain among visible-bordered containers (catches >= 3-layer box-in-box-in-box!)
    bordered_containers.sort(key=lambda c: c.w * c.h, reverse=True)
    n_bc = len(bordered_containers)
    bc_depth = [1] * n_bc
    bc_parent = [-1] * n_bc
    for i in range(n_bc):
        for j in range(i):
            if _encloses(bordered_containers[j], bordered_containers[i]):
                if bc_depth[j] + 1 > bc_depth[i]:
                    bc_depth[i] = bc_depth[j] + 1
                    bc_parent[i] = j
    max_border_nesting_depth = max(bc_depth) if bc_depth else 0
    border_nesting_chain: List[str] = []
    if bc_depth:
        deep_i = max(range(n_bc), key=lambda idx: bc_depth[idx])
        cur_i = deep_i
        while cur_i != -1:
            border_nesting_chain.append(bordered_containers[cur_i].cid)
            cur_i = bc_parent[cur_i]
        border_nesting_chain.reverse()

    total_zone_count = len(all_large_zones)
    bordered_zone_count = len(bordered_zones)
    bordered_zone_ratio = round(bordered_zone_count / float(total_zone_count), 3) if total_zone_count > 0 else 0.0
    bordered_box_count = len(bordered_boxes_all)
    bordered_box_density = round(
        bordered_box_count / float(max(1, total + total_zone_count)), 3
    )

    border_spam_offenders: List[Dict[str, object]] = []
    if max_border_nesting_depth >= 3:
        border_spam_offenders.append({
            "kind": "deep_border_nesting",
            "depth": max_border_nesting_depth,
            "chain": border_nesting_chain,
            "suggestion": (
                f"Detected {max_border_nesting_depth}-level box-in-box nesting ({' > '.join(border_nesting_chain)}). "
                "Replace logical grouping frames with `add_borderless_zone()` or `add_divider_line()` to keep <= 2 framed levels."
            ),
        })
    if bordered_zone_count >= 8 and bordered_zone_ratio >= 0.99:
        border_spam_offenders.append({
            "kind": "all_zones_bordered",
            "bordered_zones": [z.cid for z in bordered_zones],
            "bordered_zone_ratio": bordered_zone_ratio,
            "suggestion": (
                f"All {bordered_zone_count}/{total_zone_count} large grouping zones draw explicit borders. "
                "Convert secondary logical groups to `add_borderless_zone()` or `add_zone(..., borderless=True)`."
            ),
        })
    if (
        bordered_box_density > 0.90
        and bordered_box_count >= 14
        and bordered_zone_ratio >= 0.99
        and bordered_zone_count >= 4
        and max_border_nesting_depth >= 2
    ):
        border_spam_offenders.append({
            "kind": "excessive_bordered_box_density",
            "bordered_box_density": bordered_box_density,
            "bordered_box_count": bordered_box_count,
            "suggestion": (
                f"High bordered box density ({bordered_box_density:.2f}, {bordered_box_count} framed boxes with 0 borderless zones). "
                "Prefer alignment, `add_borderless_zone()`, `add_divider_line()`, and borderless `add_icon_tile()`."
            ),
        })
    border_spam_warn = len(border_spam_offenders) > 0

    # Classify empirical framing mode (F0_borderless | F1_dashed_boundary | F2_solid_boundary | F3_hybrid_framed)
    bz_ids = {z.cid for z in bordered_zones}
    effective_bordered_zones = list(bordered_zones) + [
        c for c in bordered_containers if c.cid not in bz_ids and (c.w * c.h) >= 4000.0
    ]
    solid_boundary_cnt = sum(1 for z in effective_bordered_zones if z.style.get("dashed", "0") != "1")
    dashed_boundary_cnt = sum(1 for z in effective_bordered_zones if z.style.get("dashed", "0") == "1")
    borderless_zone_cnt = max(0, total_zone_count - bordered_zone_count)
    if solid_boundary_cnt == 0 and dashed_boundary_cnt == 0:
        framing_mode = "F0_borderless"
    elif solid_boundary_cnt > 0 and (borderless_zone_cnt > 0 or dashed_boundary_cnt > 0):
        framing_mode = "F3_hybrid_framed"
    elif dashed_boundary_cnt > 0 and solid_boundary_cnt == 0:
        framing_mode = "F1_dashed_boundary"
    else:
        framing_mode = "F2_solid_boundary"

    # Gate 16 (v14): Anti-Cartoon / Authentic Academic Print Auditor (Law 15, calibrated on N=30 OSDI/ICDE figs)
    # 6 empirical indicators (C1-C6); triggers cartoon_look_warning when cartoon_score >= 2.
    CUTE_UNICODE_CHARS = set("★☆✓✔✗✘⚡🔥🎯📌💡")
    c1_saas_headers: List[str] = []
    c2_arc_sizes: List[float] = []
    c2_total_boxes = 0
    c2_rounded_boxes = 0
    c3_stroked_total = 0
    c3_chromatic_strokes = 0
    c4_text_total = 0
    c4_chromatic_text = 0
    c5_stroke_widths: List[float] = []
    c5_bold_cells = 0
    c6_cute_symbols = 0
    c6_end_sizes: List[float] = []

    large_conts_c1 = [
        c for c in cells
        if c.is_vertex and c.w >= 120.0 and c.h >= 60.0 and c.style.get("stackBg") != "1"
    ]

    for c in cells:
        if c.is_edge:
            if c.style.get("endArrow", "block") != "none":
                es_raw = c.style.get("endSize")
                if es_raw is not None:
                    try:
                        c6_end_sizes.append(float(es_raw))
                    except ValueError:
                        pass
            continue
        if not c.is_vertex or c.w <= 0.0 or c.h <= 0.0:
            continue
        if c.style.get("stackBg") == "1":
            continue

        sh = c.style.get("shape", "")
        sem = c.style.get("semanticKind", "")
        role = c.style.get("role", "")

        # C6: cute decorative Unicode symbols in any cell text
        if c.value:
            plain_c6 = re.sub(r"<[^>]+>", "", c.value)
            c6_cute_symbols += sum(1 for ch in plain_c6 if ch in CUTE_UNICODE_CHARS)

        # C1: SaaS / PPT colored rounded header strip
        if sh == "titledGroup":
            hcl = _hex_chroma_lum(c.style.get("headerFillColor", ""))
            if hcl is not None and hcl[0] > 0.04 and hcl[1] < 0.93:
                c1_saas_headers.append(c.cid)
        elif (
            c.w >= 110.0 and 14.0 <= c.h <= 34.0 and (c.w / max(1.0, c.h)) >= 4.0
            and role not in ("subcaption", "divider")
        ):
            fcl = _hex_chroma_lum(c.style.get("fillColor", ""))
            if fcl is not None and fcl[0] > 0.04 and fcl[1] < 0.93:
                flush_top = any(
                    oc.cid != c.cid
                    and oc.h >= c.h * 2.0
                    and abs(c.abs_y - oc.abs_y) <= 6.0
                    and c.abs_x >= oc.abs_x - 3.0
                    and (c.abs_x + c.w) <= (oc.abs_x + oc.w + 3.0)
                    for oc in large_conts_c1
                )
                if flush_top:
                    c1_saas_headers.append(c.cid)

        # Skip pure images / curly braces / thin accent bars / decorative badges for box metrics
        if sh in ("image", "curlyBracket", "mxgraph.arrows2.arrow", "mxgraph.arrows2.twoWayArrow"):
            continue
        is_thin_bar = (c.w <= 4.5 or c.h <= 4.5)

        # C2: Bubble rounded corners on structural boxes
        if (
            not is_thin_bar
            and "ellipse" not in c.style
            and sh not in ("doubleCircle", "zoomWedge")
            and role not in ("badge", "decor", "subcaption", "divider")
            and c.w >= 24.0 and c.h >= 16.0
            and (_has_visible_border(c) or (c.style.get("fillColor", "none").lower() not in ("", "none")))
        ):
            c2_total_boxes += 1
            if c.style.get("rounded") == "1":
                try:
                    arc_v = float(c.style.get("arcSize", "6"))
                except ValueError:
                    arc_v = 6.0
                if arc_v > 0.0:
                    c2_rounded_boxes += 1
                    c2_arc_sizes.append(arc_v)

        # C3 & C5(strokeWidth): chromatic border share + stroke thickness
        if (
            not is_thin_bar
            and role not in ("badge", "decor", "subcaption", "divider")
            and sem not in ("unet_slab", "vector_rail_cell")
            and c.style.get("symbolicCell") != "1"
            and _has_visible_border(c)
        ):
            c3_stroked_total += 1
            scl = _hex_chroma_lum(c.style.get("strokeColor", ""))
            if scl is not None and scl[0] > 0.14:
                c3_chromatic_strokes += 1
            try:
                c5_stroke_widths.append(float(c.style.get("strokeWidth", "1.0")))
            except ValueError:
                pass

        # C4 & C5(bold): chromatic body text share + bold ratio (excluding symbolic matrix/rail indices)
        if (
            c.value
            and role not in ("badge", "decor", "subcaption", "divider")
            and sem not in ("matrix_cell", "vector_rail_cell", "sine_pe_node")
            and c.style.get("symbolicCell") != "1"
        ):
            plain_t = re.sub(r"<[^>]+>", "", c.value).strip()
            if plain_t:
                c4_text_total += 1
                # Check explicit fontColor or inline style="color:#..."
                f_hex = c.style.get("fontColor", "")
                inline_cols = re.findall(r"color\s*:\s*(#[0-9a-fA-F]{6})\b", c.value, flags=re.I)
                is_chrom_txt = False
                for t_hx in ([f_hex] + inline_cols):
                    tcl = _hex_chroma_lum(t_hx)
                    if tcl is not None and tcl[0] > 0.14:
                        is_chrom_txt = True
                        break
                if is_chrom_txt:
                    c4_chromatic_text += 1
                try:
                    fst = int(c.style.get("fontStyle", "0"))
                except ValueError:
                    fst = 0
                is_bold_cell = bool(fst & 1) or bool(re.match(r"^\s*<b[\s>]", c.value, flags=re.I))
                if is_bold_cell:
                    c5_bold_cells += 1

    rounded_box_pct = round(c2_rounded_boxes / float(c2_total_boxes), 3) if c2_total_boxes > 0 else 0.0
    med_arc_size = round(sorted(c2_arc_sizes)[len(c2_arc_sizes) // 2], 1) if c2_arc_sizes else 0.0
    max_arc_size = round(max(c2_arc_sizes), 1) if c2_arc_sizes else 0.0
    chromatic_stroke_pct = round(c3_chromatic_strokes / float(c3_stroked_total), 3) if c3_stroked_total > 0 else 0.0
    chromatic_text_pct = round(c4_chromatic_text / float(c4_text_total), 3) if c4_text_total > 0 else 0.0
    sw_sorted = sorted(c5_stroke_widths)
    sw_med = round(sw_sorted[len(sw_sorted) // 2], 2) if sw_sorted else 0.0
    sw_p90 = round(sw_sorted[min(len(sw_sorted) - 1, int(0.9 * len(sw_sorted)))], 2) if sw_sorted else 0.0
    bold_text_pct = round(c5_bold_cells / float(c4_text_total), 3) if c4_text_total > 0 else 0.0
    end_size_med = round(sorted(c6_end_sizes)[len(c6_end_sizes) // 2], 2) if c6_end_sizes else 0.0

    cartoon_score = 0
    cartoon_triggers: List[str] = []
    if len(c1_saas_headers) >= 1:
        cartoon_score += 2
        cartoon_triggers.append(
            f"C1_saas_header_bar({len(c1_saas_headers)}: {c1_saas_headers[:4]}): replace colored header bars with `add_clean_section_header()`"
        )
    if max_arc_size >= 10.0 or (rounded_box_pct > 0.55 and med_arc_size >= 6.0):
        cartoon_score += 2
        cartoon_triggers.append(
            f"C2_bubble_corners(rounded={rounded_box_pct:.0%}, med_arc={med_arc_size}, max_arc={max_arc_size}): use sharp `rounded=0` or `arc_size<=4`"
        )
    if chromatic_stroke_pct > 0.60:
        cartoon_score += 2
        cartoon_triggers.append(
            f"C3_chromatic_border_spam({chromatic_stroke_pct:.0%}>60%): switch structural strokes to dark ink `#1F2937`/`#111827`"
        )
    elif chromatic_stroke_pct > 0.40:
        cartoon_score += 1
        cartoon_triggers.append(
            f"C3_chromatic_border_spam({chromatic_stroke_pct:.0%}>40%): keep structural strokes achromatic dark ink (`<=30%` chromatic)"
        )
    if chromatic_text_pct > 0.30:
        cartoon_score += 2
        cartoon_triggers.append(
            f"C4_chromatic_body_text({chromatic_text_pct:.0%}>30%): print body text in `#111111` ink (`<=12%` chromatic)"
        )
    elif chromatic_text_pct > 0.18:
        cartoon_score += 1
        cartoon_triggers.append(
            f"C4_chromatic_body_text({chromatic_text_pct:.0%}>18%): avoid coloring body labels to match container borders"
        )
    if sw_med > 1.15 or sw_p90 >= 1.60 or (c4_text_total >= 8 and bold_text_pct > 0.45):
        cartoon_score += 1
        cartoon_triggers.append(
            f"C5_heavy_stroke_or_overbold(sw_med={sw_med}px, sw_p90={sw_p90}px, bold={bold_text_pct:.0%}): use 0.85px hairlines & Regular body text"
        )
    if c6_cute_symbols >= 1:
        cartoon_score += 1
        cartoon_triggers.append(
            f"C6_cute_unicode({c6_cute_symbols} symbols): remove decorative ★/✓/✗/⚡ symbols from academic figures"
        )
    if end_size_med >= 6.5:
        cartoon_score += 1
        cartoon_triggers.append(
            f"C6_fat_arrowheads(endSize_med={end_size_med}): tighten edge `end_size=4.5`"
        )
    cartoon_look_warn = cartoon_score >= 2

    # --- Gate 14 Goldilocks breathing diagnostic (v15) ---
    if canvas_fg_coverage < 0.38:
        fg_goldilocks_status = "too_empty"
    elif canvas_fg_coverage <= 0.78:
        fg_goldilocks_status = "goldilocks"
    elif canvas_fg_coverage <= 0.86:
        fg_goldilocks_status = "dense"
    else:
        fg_goldilocks_status = "suffocating"

    # --- Gate 17 (v15): Fine-Grained Text Crowding & Typography Hierarchy Auditor (Law 17) ---
    # Scans ALL bordered/filled leaf boxes (INCLUDING role="decor" so dense grids/cards cannot hide!)
    _v15_vis_verts = [
        c for c in cells
        if c.is_vertex and c.w > 0.0 and c.h > 0.0 and c.style.get("stackBg") != "1"
    ]
    _v15_img_verts = [c for c in _v15_vis_verts if c.style.get("shape") == "image"]
    _v15_text_verts = [
        c for c in _v15_vis_verts
        if c.value and _decode_html_entities(re.sub(r"<[^>]+>", "", c.value)).strip()
    ]

    def _encloses_text_child(parent: ParsedCell) -> bool:
        px0, py0, px1, py1 = parent.abs_x, parent.abs_y, parent.abs_x + parent.w, parent.abs_y + parent.h
        pa = parent.w * parent.h
        for ch in _v15_text_verts:
            if ch.cid == parent.cid or (ch.w * ch.h) >= pa * 0.92:
                continue
            if (
                ch.abs_x >= px0 - 1.5
                and ch.abs_y >= py0 - 1.5
                and (ch.abs_x + ch.w) <= px1 + 1.5
                and (ch.abs_y + ch.h) <= py1 + 1.5
            ):
                return True
        return False

    _v15_leaf_records: List[Dict[str, object]] = []
    _v15_warn_cells: List[Dict[str, object]] = []
    _v15_severe_cells: List[Dict[str, object]] = []
    _v15_printed_bins: set = set()
    _v15_printed_pts_all: List[float] = []
    _v15_all_visible_words = 0
    _v15_all_visible_texts: List[str] = []

    for c in _v15_text_verts:
        role_c = c.style.get("role", "")
        if role_c == "subcaption":
            continue
        sem_c = c.style.get("semanticKind", "")
        if sem_c == "sine_pe_node":
            continue
        base_fs_c = float(c.style.get("fontSize", "10.0"))
        bold_c = (int(c.style.get("fontStyle", "0")) & 1) == 1
        fit_raw = estimate_text_box_fit(c.value, c.w, c.h, font_size=base_fs_c, bold=bold_c, wrap=False)
        _v15_all_visible_words += int(fit_raw["words"])
        if fit_raw["plain_text"]:
            _v15_all_visible_texts.append(str(fit_raw["plain_text"]))
        # Record typography tier (0.5 pt printed bins, excluding <sub>/<sup>)
        if role_c not in ("badge", "divider") and fit_raw["words"] >= 1:
            pt_val = round(base_fs_c * scale, 2)
            _v15_printed_pts_all.append(pt_val)
            _v15_printed_bins.add(round(pt_val * 2.0) / 2.0)

        # Determine if `c` is a bordered/filled leaf box subject to Gate 17 crowding check
        sh_c = c.style.get("shape", "")
        fc_c = c.style.get("fillColor", "none")
        sc_c = c.style.get("strokeColor", "none")
        if fc_c in ("none", "") and sc_c in ("none", ""):
            continue
        if role_c in ("zone", "subcaption", "badge", "divider"):
            continue
        if sh_c in ("borderlessZone", "titledGroup", "splitStage", "codeSnippet", "image", "curlyBracket"):
            continue
        if sem_c in (
            "status_badge", "block_arrow", "dimension_bar", "phase_strip",
            "code_snippet", "sequence_diagram", "timeline_lanes", "zoom_callout",
            "operator_node", "sine_pe_node", "tensor_volume", "contrastive_matrix",
            "moe_routing_fan", "colorbar_legend", "vector_rail", "vector_rail_cell",
            "unet_stage", "unet_slab", "isometric_plane_stack", "isometric_pyramid",
        ) or c.style.get("symbolicCell") == "1":
            continue
        if sem_c == "matrix_cell" and c.w <= 34.0 and c.h <= 34.0:
            continue
        if c.style.get("verticalAlign") == "top" and c.w >= 140.0 and c.h >= 90.0:
            continue
        if "ellipse" in c.style and c.w <= 24.0 and c.h <= 24.0 and int(fit_raw["plain_len"]) <= 2:
            continue
        if c.w < 14.0 or c.h < 12.0:
            continue
        if _encloses_text_child(c):
            continue

        # Deduct embedded icon space cleanly: side-by-side left icons reduce width;
        # top-stacked portrait icons (icon_tile / verticalAlign=bottom) reduce available height.
        icon_w_c = 0.0
        icon_top_h = 0.0
        valign_c = c.style.get("verticalAlign", "middle")
        for ic in _v15_img_verts:
            if (
                ic.abs_x >= c.abs_x - 2.0
                and ic.abs_y >= c.abs_y - 2.0
                and (ic.abs_x + ic.w) <= (c.abs_x + c.w + 2.0)
                and (ic.abs_y + ic.h) <= (c.abs_y + c.h + 2.0)
            ):
                ic_cx = ic.abs_x + ic.w * 0.5
                is_portrait_top = (
                    sem_c == "icon_tile"
                    or valign_c == "bottom"
                    or abs(ic_cx - (c.abs_x + c.w * 0.5)) < c.w * 0.18
                )
                if is_portrait_top and (ic.abs_y + ic.h) < (c.abs_y + c.h * 0.78):
                    icon_top_h = max(icon_top_h, (ic.abs_y - c.abs_y) + ic.h + 2.0)
                elif ic.h >= c.h * 0.35 and ic_cx < (c.abs_x + c.w * 0.42):
                    icon_w_c = max(icon_w_c, (ic.abs_x - c.abs_x) + ic.w + 4.0)
        sp_l = float(c.style.get("spacingLeft", c.style.get("spacing", "2")))
        sp_r = float(c.style.get("spacingRight", c.style.get("spacing", "2")))
        eff_icon_w = max(icon_w_c, sp_l if sp_l >= 16.0 else 0.0)
        eff_spacing_x = sp_r if eff_icon_w > 0.0 else (sp_l + sp_r)
        eff_box_h = max(12.0, c.h - icon_top_h) if icon_top_h > 0.0 else c.h
        is_wrap = c.style.get("whiteSpace", "wrap") == "wrap"

        fit = estimate_text_box_fit(
            c.value, c.w, eff_box_h, font_size=base_fs_c, bold=bold_c,
            icon_w=eff_icon_w, wrap=is_wrap, spacing_x=eff_spacing_x,
        )
        hf = float(fit["h_fill"])
        vfw = float(fit["v_fill_wrap"])
        hpad = float(fit["h_pad"])
        vpad = float(fit["v_pad"])
        plen = int(fit["plain_len"])
        n_ln = int(fit["n_lines"])
        w_cnt = int(fit["words"])

        rec_w, rec_h = recommended_box_size(
            c.value, font_size=base_fs_c, bold=bold_c, icon_w=eff_icon_w,
            compact=(c.h <= 24.0 and n_ln <= 1),
        )
        is_sev = (hf > 0.92) or (vfw > 0.88) or (vpad < 1.2) or (plen >= 3 and hpad < 2.0)
        is_warn = is_sev or (hf > 0.85) or (vfw > 0.82) or (vpad < 2.0) or (plen >= 3 and hpad < 4.0)

        rec_entry = {
            "cid": c.cid,
            "text": str(fit["plain_text"])[:50],
            "w": round(c.w, 1),
            "h": round(c.h, 1),
            "n_lines": n_ln,
            "words": w_cnt,
            "h_fill": hf,
            "v_fill_wrap": vfw,
            "h_pad": hpad,
            "v_pad": vpad,
            "rec_w": rec_w,
            "rec_h": rec_h,
            "severity": "severe" if is_sev else ("warn" if is_warn else "ok"),
        }
        _v15_leaf_records.append(rec_entry)
        if is_warn:
            _v15_warn_cells.append(rec_entry)
        if is_sev:
            _v15_severe_cells.append(rec_entry)

    # Also include edge label words in Gate 18 visible word count
    for c in cells:
        if c.is_edge and c.value:
            ep = _decode_html_entities(re.sub(r"<[^>]+>", " ", c.value)).strip()
            if ep:
                _v15_all_visible_words += len(ep.split())
                _v15_all_visible_texts.append(ep)

    _v15_warn_cells.sort(key=lambda r: max(float(r["h_fill"]), float(r["v_fill_wrap"])), reverse=True)
    n_v15_leaf = len(_v15_leaf_records)
    distinct_font_tiers = len(_v15_printed_bins)
    font_hierarchy_spread_pt = (
        round(max(_v15_printed_pts_all) - min(_v15_printed_pts_all), 2)
        if len(_v15_printed_pts_all) >= 2 else 0.0
    )
    text_crowding_warn = (
        len(_v15_severe_cells) >= 1
        or (n_v15_leaf > 0 and (len(_v15_warn_cells) / float(n_v15_leaf)) > 0.15)
        or (distinct_font_tiers > 5)
    )

    # --- Gate 18 (v15): Whole-Figure Cognitive Load & Eval Contamination Auditor (Law 16) ---
    # Auto-detect Bit-Grid / Memory-Table archetype (e.g. FastLanes / fig2) vs Architecture/Pipeline
    n_short_grid = sum(1 for r in _v15_leaf_records if int(r["words"]) <= 2 and int(r["n_lines"]) <= 2)
    n_3plus_line = sum(1 for r in _v15_leaf_records if int(r["n_lines"]) >= 3)
    pct_3plus_line = round(100.0 * n_3plus_line / float(n_v15_leaf), 1) if n_v15_leaf > 0 else 0.0
    is_bit_grid_figure = (
        n_v15_leaf >= 35
        and (n_short_grid / float(max(1, n_v15_leaf))) >= 0.65
        and n_3plus_line == 0
    )
    primary_box_count = sum(
        1 for r in _v15_leaf_records
        if float(r["w"]) >= 70.0 and float(r["h"]) >= 26.0
    )
    is_1col_fig = eff_slot_pt < 320.0
    # Printed area in sq inches from tight content bbox scaled to target slot width
    _cx_xs = [c.abs_x for c in _v15_vis_verts] + [c.abs_x + c.w for c in _v15_vis_verts]
    _cx_ys = [c.abs_y for c in _v15_vis_verts] + [c.abs_y + c.h for c in _v15_vis_verts]
    _content_w = max(1.0, (max(_cx_xs) - min(_cx_xs)) if _cx_xs else float(pw))
    _content_h = max(1.0, (max(_cx_ys) - min(_cx_ys)) if _cx_ys else float(ph))
    _printed_w_in = eff_slot_pt / 72.0
    _printed_h_in = _printed_w_in * (_content_h / _content_w)
    _printed_area_sqin = max(0.5, _printed_w_in * _printed_h_in)
    words_per_sqin = round(_v15_all_visible_words / _printed_area_sqin, 2)
    words_per_10k_px2 = round(_v15_all_visible_words / max(0.1, (_content_w * _content_h) / 10000.0), 2)

    _eval_strict_pat = re.compile(
        r"(\b\d+(?:\.\d+)?\s*(?:GB/s|TB/s|MB/s|QPS|GFLOP/s|TFLOP/s|ms|µs|us|ns)\b"
        r"|\b(?:NIAH|PPL|R@10|R@1|cuBLAS|FlashAttn|FlashAttention|vLLM|SGLang)\b"
        r"|\b\d+(?:\.\d+)?\s*[×x]\s*(?:speedup|faster|smaller|reduction|compress|saving|L2|HBM|bw|throughput)\b"
        r"|\b\d+(?:\.\d+)?\s*%\s*(?:acc|recall|drop|loss|gain|faster|smaller|saving|reduction)\b)",
        re.IGNORECASE,
    )
    eval_metric_hits: List[str] = []
    for txt_item in _v15_all_visible_texts:
        for m_ev in _eval_strict_pat.finditer(txt_item):
            eval_metric_hits.append(m_ev.group(0).strip())

    overload_reasons: List[str] = []
    overload_suggestions: List[str] = []
    if figure_genre == "talk_slide":
        word_cap = 95
        density_cap = 8.5
        prim_cap = 10
        text_overload_cap = 95
        complexity_cap = 18
        max_hue_sectors = 4
    elif figure_genre in ("ai_mechanism", "cognitive_composite"):
        word_cap = 360 if is_bit_grid_figure else (120 if is_1col_fig else 240)
        density_cap = 15.0 if is_bit_grid_figure else 11.5
        prim_cap = 12 if is_1col_fig else 24
        text_overload_cap = 235
        complexity_cap = 34
        max_hue_sectors = 4
    else:  # "systems_arch" — 100% strict v15/v16 thresholds unchanged!
        word_cap = 360 if is_bit_grid_figure else (95 if is_1col_fig else 180)
        density_cap = 15.0 if is_bit_grid_figure else 10.5
        prim_cap = 8 if is_1col_fig else 16
        text_overload_cap = 175
        complexity_cap = 18
        max_hue_sectors = 2
    if _v15_all_visible_words > word_cap:
        overload_reasons.append(f"word_budget({_v15_all_visible_words} > {word_cap})")
        overload_suggestions.append(
            f"Trim figure copy from {_v15_all_visible_words} words to <= {word_cap} (Law 16: one thesis per figure, or split into 2 focused figures)."
        )
    if words_per_sqin > density_cap:
        overload_reasons.append(f"word_density({words_per_sqin} > {density_cap} w/in^2)")
        overload_suggestions.append(
            f"Reduce word density ({words_per_sqin} w/in^2 -> target 4.0-7.5 w/in^2) by replacing prose descriptions with crisp visual flow."
        )
    if (not is_bit_grid_figure) and primary_box_count > prim_cap:
        overload_reasons.append(f"primary_box_overload({primary_box_count} > {prim_cap})")
        overload_suggestions.append(
            f"Too many primary boxes ({primary_box_count} > {prim_cap}); merge secondary sub-blocks or split into separate mechanism figures."
        )
    if n_v15_leaf >= 10 and pct_3plus_line > 12.0:
        overload_reasons.append(f"multiline_card_bloat({pct_3plus_line}% > 12.0%, {n_3plus_line} cards)")
        overload_suggestions.append(
            f"Enforce strict <= 2 lines per primary box (currently {n_3plus_line} boxes have >= 3 lines; Law 17 'Noun + Tag' micro-copy)."
        )
    if len(eval_metric_hits) >= 2:
        overload_reasons.append(f"eval_metric_contamination({len(eval_metric_hits)} hits: {eval_metric_hits[:6]})")
        overload_suggestions.append(
            "Remove §6 benchmark/speedup numbers from design figures (keep structural invariants only; move eval metrics to §6 plots/tables)."
        )
    information_overload_warn = len(overload_reasons) > 0

    # v20 De-gamified Primitive Inventory & Explanatory Readiness (retains backward-compatible keys)
    isometric_or_trapezoid_count = (
        counts.get("trapezoid_encoder", 0)
        + counts.get("trapezoid", 0)
        + counts.get("tensor_volume", 0)
        + counts.get("cube", 0)
        + counts.get("cylinder", 0)
        + counts.get("stacked", 0)
        + counts.get("parallelogram", 0)
        + isometric_plane_stack_count
        + isometric_pyramid_count
        + unet_stage_count
    )
    operator_or_skip_count = (
        counts.get("operator_node", 0)
        + skip_or_fork_edge_count
        + curved_edge_count
        + transformer_block_count
    )
    rich_structural_idiom_count = (
        isometric_or_trapezoid_count
        + operator_or_skip_count
        + contrastive_matrix_count
        + moe_routing_fan_count
        + vector_rail_count
        + colorbar_count
    )
    box_only_monotony_risk = bool(
        comp_norm != "auxiliary"
        and not is_topo_geom_genre
        and total >= 6
        and isometric_or_trapezoid_count == 0
        and operator_or_skip_count == 0
        and rich_structural_idiom_count == 0
        and (plain_rect_ratio >= 0.72 or box_like_ratio >= 0.75)
    )

    # v19/v20 Gates 19 & 20: Semantics-Aware Connector Geometry (Law 23) & Universal Zero-Overlap (Law 24)
    v19_gates = _audit_v19_edge_and_overlap_gates(
        pw, ph, cells, by_id, allow_genre_oblique=is_topo_geom_genre,
    )

    # Asset policy inspection + Semantic graph audit
    asset_rep = _inspect_drawio_assets_and_policy(pw, ph, cells, eff_policy)
    sem_graph = audit_semantic_graph(path, expected_spec=expected_spec)

    # Build v20 3-tier `layered_audit`
    sci_issues: List[str] = []
    for de in sem_graph["dangling_edges"]:
        sci_issues.append(f"dangling_edge:{de['edge_id']}({de['reason']})")
    for vre in sem_graph["visual_reversed_edges"]:
        sci_issues.append(f"reversed_edge:{vre['edge_id']}({vre['reason']})")
    for rrel in sem_graph["reversed_relations"]:
        sci_issues.append(f"reversed_relation:{rrel!r}")
    for mrel in sem_graph["missing_relations"]:
        if mrel not in sem_graph["reversed_relations"]:
            sci_issues.append(f"missing_relation:{mrel!r}")
    for ment in sem_graph["missing_entities"]:
        sci_issues.append(f"missing_entity:{ment!r}")
    for vpr in sem_graph["violated_preserved_relations"]:
        sci_issues.append(f"violated_preserved_relation:{vpr!r}")
    for vfr in sem_graph["violated_forbidden_relations"]:
        sci_issues.append(f"forbidden_relation:{vfr!r}")
    for gea in asset_rep["generated_empirical_assets"]:
        sci_issues.append(f"generated_empirical_asset:{gea['cell_id']}({gea['provenance']})")

    read_issues: List[str] = []
    if v19_gates["element_overlap_warning"]:
        read_issues.append(
            f"element_overlap(text={v19_gates['text_overlap_count']}, "
            f"box={v19_gates['box_overlap_count']}, "
            f"border={v19_gates['border_text_collision_count']}, "
            f"pierce={v19_gates['edge_pierce_count']})"
        )
    if len(_v15_severe_cells) > 0:
        read_issues.append(f"severe_text_clipping_or_crowding({len(_v15_severe_cells)} cells)")
    if tiny_warn:
        read_issues.append(f"unreadable_tiny_font(med={med_pt}pt, min={min_pt}pt)")
    for ba in asset_rep["broken_assets"]:
        read_issues.append(f"broken_image_uri:{ba['cell_id']}({ba['reason']})")
    for a_iss in asset_rep["issues"]:
        if a_iss.startswith(("NON_SVG_IMAGE:", "RASTER_IN_SVG:", "RASTER_STRUCTURAL_FORBIDDEN:", "FLATTENED_RASTER_DIAGRAM_FORBIDDEN:")):
            read_issues.append(a_iss)
    for c in cells:
        if c.is_vertex and (c.abs_x < -0.5 or c.abs_y < -0.5 or c.abs_x + c.w > pw + 0.5 or c.abs_y + c.h > ph + 0.5):
            read_issues.append(f"out_of_bounds:{c.cid}")

    style_advisories: List[str] = []
    style_exceptions: List[str] = []
    if comp_norm == "auxiliary":
        style_exceptions.append("complexity='auxiliary': decorative 3D primitives and multi-candidate overhead not required")
    if is_topo_geom_genre:
        style_exceptions.append(f"genre={req_genre!r}: straight oblique topology/geometry edges permitted")
    if v19_gates.get("semantic_oblique_edge_count", 0):
        style_exceptions.append(
            f"edge_semantics in {{topology, geometry, projection}}: {v19_gates['semantic_oblique_edge_count']} oblique edge(s) permitted"
        )
    if figure_genre in ("ai_mechanism", "cognitive_composite", "talk_slide"):
        style_exceptions.append(f"genre={reported_figure_genre!r}: up to {max_hue_sectors} semantic hue sectors allowed")

    if len(hue_sector_map) > max_hue_sectors:
        style_advisories.append(f"hue_clutter_warning({len(hue_sector_map)} > {max_hue_sectors} hue sectors)")
    if len(vivid_fills) > 0 or len(vivid_strokes) > 0:
        style_advisories.append("vivid_color_warning")
    if border_spam_warn:
        style_advisories.append(f"border_spam_warning(max_depth={max_border_nesting_depth})")
    if whitespace_bloat_warn:
        style_advisories.append(f"whitespace_bloat_warning(fg_coverage={canvas_fg_coverage:.2f})")
    if box_monotony_warn:
        style_advisories.append(f"box_monotony_warning(box_like_ratio={box_like_ratio:.2f})")
    if cartoon_look_warn:
        style_advisories.append(f"cartoon_look_warning(score={cartoon_score})")
    if information_overload_warn:
        style_advisories.append(f"information_overload_warning({', '.join(overload_reasons)})")
    if v19_gates["crooked_or_nonuniform_edge_warning"]:
        style_advisories.append(
            f"crooked_or_nonuniform_edge_warning(oblique={v19_gates['oblique_edge_count']}, curves={v19_gates['nonuniform_curve_count']})"
        )
    if text_crowding_warn and len(_v15_severe_cells) == 0:
        style_advisories.append("mild_text_crowding_advisory")
    for aw in asset_rep["warnings"]:
        style_advisories.append(aw)

    sci_passed = len(sci_issues) == 0
    read_passed = len(read_issues) == 0
    hard_gates_passed = sci_passed and read_passed

    if rich_structural_idiom_count >= 3 or (isometric_or_trapezoid_count >= 2 and operator_or_skip_count >= 1):
        craft_tier = "high"
    elif comp_norm == "auxiliary":
        craft_tier = "concise_clean" if hard_gates_passed else "needs_cleanup"
    elif rich_structural_idiom_count >= 1:
        craft_tier = "moderate"
    else:
        craft_tier = "clean_2d_schematic" if hard_gates_passed else "needs_cleanup"

    primitive_inventory: Dict[str, object] = {
        "purpose": "neutral_descriptive_inventory",
        "shape_counts": dict(counts),
        "actor_count": total,
        "edge_count": sum(1 for c in cells if c.is_edge and c.style.get("role") != "divider"),
        "icon_count": icon_cells,
        "raster_asset_count": asset_rep["raster_asset_count"],
        "vector_asset_count": asset_rep["vector_asset_count"],
        "isometric_or_trapezoid_count": isometric_or_trapezoid_count,
        "operator_or_skip_count": operator_or_skip_count,
        "rich_structural_idiom_count": rich_structural_idiom_count,
    }
    explanatory_readiness: Dict[str, object] = {
        "ready": bool(hard_gates_passed and not information_overload_warn),
        "status": "ready" if (hard_gates_passed and not information_overload_warn) else "needs_attention",
        "complexity": comp_norm,
        "requires_decorative_3d_primitives": False,
        "penalized_for_minimalism": False,
        "hard_gates_passed": hard_gates_passed,
    }
    visual_craft_metrics: Dict[str, object] = {
        "isometric_or_trapezoid_count": isometric_or_trapezoid_count,
        "operator_or_skip_count": operator_or_skip_count,
        "box_only_monotony_risk": box_only_monotony_risk,
        "rich_structural_idiom_count": rich_structural_idiom_count,
        "craft_tier": craft_tier,
        "penalized_for_minimalism": False,
        "primitive_inventory": primitive_inventory,
        "explanatory_readiness": explanatory_readiness,
    }

    layered_audit: Dict[str, object] = {
        "scientific_correctness": {
            "severity": "hard_fail",
            "blocking": True,
            "passed": sci_passed,
            "issues": sci_issues,
            "dangling_edges": sem_graph["dangling_edges"],
            "reversed_edges": sem_graph["visual_reversed_edges"] + [
                {"relation": r, "reason": "reversed_vs_expected_spec"} for r in sem_graph["reversed_relations"]
            ],
            "generated_empirical_assets": asset_rep["generated_empirical_assets"],
            "missing_relations": sem_graph["missing_relations"],
            "missing_entities": sem_graph["missing_entities"],
        },
        "readability_and_integrity": {
            "severity": "hard_fail",
            "blocking": True,
            "passed": read_passed,
            "issues": read_issues,
            "element_overlap_warning": v19_gates["element_overlap_warning"],
            "severe_crowded_count": len(_v15_severe_cells),
            "tiny_font_warning": tiny_warn,
            "broken_assets": asset_rep["broken_assets"],
        },
        "style_and_composition": {
            "severity": "advisory",
            "blocking": False,
            "passed": len(style_advisories) == 0,
            "clean": len(style_advisories) == 0,
            "genre": reported_figure_genre,
            "complexity": comp_norm,
            "advisories": style_advisories,
            "warnings": style_advisories,
            "issues": style_advisories,
            "exceptions_applied": style_exceptions,
        },
        "hard_gates_passed": hard_gates_passed,
        "passed": hard_gates_passed,
    }

    return {
        "actor_count": total,
        "nested_groups": nested_groups,
        "icon_count": icon_cells,
        "shape_counts": counts,
        "decorative_polygons": deco_polys,
        "vivid_fills": vivid_fills,
        "vivid_strokes": vivid_strokes,
        "top_subcaptions": top_subcaps,
        "est_slot_pt": eff_slot_pt,
        "est_printed_font_pt": med_pt,
        "min_printed_font_pt": min_pt,
        "median_text_h_fill": med_hfill,
        "bloated_containers": bloated_containers,
        "cramped_containers": cramped_containers,
        "total_words": total_words,
        "median_words_per_box": med_words,
        "max_words_per_box": max_words,
        "verbose_boxes": verbose_boxes,
        "bullet_boxes": bullet_boxes,
        "plain_rect_ratio": plain_rect_ratio,
        "box_like_count": box_like_count,
        "box_like_ratio": box_like_ratio,
        "icon_card_ratio": icon_card_ratio,
        "rich_shape_count": rich_shape_count,
        "rich_idiom_count": rich_shape_count,
        "v11_mechanism_count": v11_mechanism_count,
        "step_badge_count": step_badge_count,
        "sequence_count": sequence_count,
        "timeline_count": timeline_count,
        "contrast_pair_count": contrast_pair_count,
        "slot_rail_count": slot_rail_count,
        "code_snippet_count": code_snippet_count,
        "tree_dag_count": tree_dag_count,
        "state_machine_count": state_machine_count,
        "zoom_callout_count": zoom_callout_count,
        "contrastive_matrix_count": contrastive_matrix_count,
        "moe_routing_fan_count": moe_routing_fan_count,
        "colorbar_count": colorbar_count,
        "figure_genre": reported_figure_genre,
        "genre": req_genre,
        "complexity": comp_norm,
        "asset_policy": eff_policy,
        "editable_granularity": asset_rep["editable_granularity"],
        "raster_asset_count": asset_rep["raster_asset_count"],
        "vector_asset_count": asset_rep["vector_asset_count"],
        "asset_warnings": asset_rep["warnings"],
        "low_asset_dpi_assets": asset_rep["low_dpi_assets"],
        "low_asset_dpi_warning": len(asset_rep["low_dpi_assets"]) > 0,
        "scientific_correctness_warning": not sci_passed,
        "primitive_inventory": primitive_inventory,
        "explanatory_readiness": explanatory_readiness,
        "semantic_graph": sem_graph,
        "layered_audit": layered_audit,
        "max_allowed_hue_sectors": max_hue_sectors,
        "overloaded_code_snippets": overloaded_code_snippets,
        "pictorial_icon_count": pictorial_icon_count,
        "block_arrow_count": block_arrow_count,
        "curved_edge_count": curved_edge_count,
        "split_stage_count": split_stage_count,
        "stacked_container_count": stacked_container_count,
        "distinct_visual_kinds": distinct_visual_kinds,
        "hue_sectors": sorted(hue_sector_map.keys()),
        "distinct_hue_sectors": len(hue_sector_map),
        "hue_sector_details": {k: sorted(list(v))[:4] for k, v in sorted(hue_sector_map.items())},
        "outer_margin_waste": round(outer_margin_waste, 3),
        "canvas_fg_coverage": round(canvas_fg_coverage, 3),
        "fg_goldilocks_status": fg_goldilocks_status,
        "worst_container_fg_fill": round(worst_c_fill, 3),
        "worst_container_dead_rect": round(worst_c_dead, 3),
        "whitespace_bloat_containers": ws_bloat_containers,
        "max_border_nesting_depth": max_border_nesting_depth,
        "border_nesting_chain": border_nesting_chain,
        "framing_mode": framing_mode,
        "boundary_frame_count": len(effective_bordered_zones),
        "total_zone_count": total_zone_count,
        "bordered_zone_count": bordered_zone_count,
        "bordered_zone_ratio": bordered_zone_ratio,
        "bordered_box_count": bordered_box_count,
        "bordered_box_density": bordered_box_density,
        "border_spam_offenders": border_spam_offenders,
        "cartoon_score": cartoon_score,
        "cartoon_triggers": cartoon_triggers,
        "cartoon_metrics": {
            "saas_header_bars": len(c1_saas_headers),
            "rounded_box_pct": rounded_box_pct,
            "med_arc_size": med_arc_size,
            "max_arc_size": max_arc_size,
            "chromatic_stroke_pct": chromatic_stroke_pct,
            "chromatic_text_pct": chromatic_text_pct,
            "stroke_width_med": sw_med,
            "stroke_width_p90": sw_p90,
            "bold_text_pct": bold_text_pct,
            "cute_symbol_count": c6_cute_symbols,
            "end_size_med": end_size_med,
        },
        # v15 Gate 17 & Gate 18 metrics
        "leaf_box_count": n_v15_leaf,
        "crowded_cell_count": len(_v15_warn_cells),
        "severe_crowded_count": len(_v15_severe_cells),
        "crowded_cells": _v15_warn_cells[:15],
        "distinct_font_tiers": distinct_font_tiers,
        "font_hierarchy_spread_pt": font_hierarchy_spread_pt,
        "all_visible_words": _v15_all_visible_words,
        "words_per_sqin": words_per_sqin,
        "words_per_10k_px2": words_per_10k_px2,
        "is_bit_grid_figure": is_bit_grid_figure,
        "primary_box_count": primary_box_count,
        "pct_3plus_line_boxes": pct_3plus_line,
        "eval_metric_hits": eval_metric_hits,
        "overload_reasons": overload_reasons,
        "overload_suggestions": overload_suggestions,
        "vivid_color_warning": (len(vivid_fills) > 0 or len(vivid_strokes) > 0),
        "hue_clutter_warning": len(hue_sector_map) > max_hue_sectors,
        "subcaption_position_warning": len(top_subcaps) > 0,
        "polygon_overuse_warning": deco_polys > 3,
        "complexity_warning": total > complexity_cap,
        "tiny_font_warning": tiny_warn,
        "bloated_container_warning": len(bloated_containers) > 0,
        "cramped_container_warning": len(cramped_containers) > 0,
        "verbose_box_warning": len(verbose_boxes) > 0,
        "bullet_list_warning": len(bullet_boxes) > 0,
        "text_overload_warning": total_words > text_overload_cap,
        "box_monotony_warning": box_monotony_warn,
        "code_snippet_overload_warning": len(overloaded_code_snippets) > 0,
        "whitespace_bloat_warning": whitespace_bloat_warn,
        "border_spam_warning": border_spam_warn,
        "cartoon_look_warning": cartoon_look_warn,
        "text_crowding_warning": text_crowding_warn,
        "information_overload_warning": information_overload_warn,
        "visual_craft_metrics": visual_craft_metrics,
        # v19 Gate 19 & Gate 20 metrics & warnings
        "oblique_edge_count": v19_gates["oblique_edge_count"],
        "oblique_edges": v19_gates["oblique_edges"],
        "semantic_oblique_edge_count": v19_gates["semantic_oblique_edge_count"],
        "semantic_oblique_edges": v19_gates["semantic_oblique_edges"],
        "nonuniform_curve_count": v19_gates["nonuniform_curve_count"],
        "nonuniform_curves": v19_gates["nonuniform_curves"],
        "crooked_or_nonuniform_edge_warning": v19_gates["crooked_or_nonuniform_edge_warning"],
        "text_overlap_count": v19_gates["text_overlap_count"],
        "text_overlaps": v19_gates["text_overlaps"],
        "box_overlap_count": v19_gates["box_overlap_count"],
        "box_overlaps": v19_gates["box_overlaps"],
        "border_text_collision_count": v19_gates["border_text_collision_count"],
        "border_text_collisions": v19_gates["border_text_collisions"],
        "edge_pierce_count": v19_gates["edge_pierce_count"],
        "edge_pierces": v19_gates["edge_pierces"],
        "element_overlap_warning": v19_gates["element_overlap_warning"],
    }


def _audit_v19_edge_and_overlap_gates(
    pw: int,
    ph: int,
    cells: Sequence[ParsedCell],
    by_id: Dict[str, ParsedCell],
    *,
    allow_genre_oblique: bool = False,
) -> Dict[str, object]:
    """
    v19 Gates 19 & 20 Geometric Auditor:
      - Gate 19 (`crooked_or_nonuniform_edge_warning`):
          * Flags ANY non-curved polyline segment with BOTH `|dx| > 2.0 px` and `|dy| > 2.0 px`
            (`oblique_edge_count > 0`, reporting exact edge IDs & coordinates).
          * Flags ANY curved edge with signed-curvature reversal / S-inflection or B-waist
            double-peak pinch (`nonuniform_curve_count > 0`).
      - Gate 20 (`element_overlap_warning`):
          1. Text-vs-Text tight glyph bounding-box intersection (`text_overlap_count`),
          2. Unintended sibling/cross-parent Box-vs-Box overlap (`box_overlap_count`, excluding
             valid parent containers, `add_stacked_module` slabs, and explicit `top_border_pill`
             frame headers),
          3. Text/Badge sitting on a container border or lifeline without an opaque fill halo
             drawn after that border/lifeline (`border_text_collision_count`),
          4. Edge shaft piercing through an unrelated text box or unrelated sibling module
             (`edge_pierce_count`).
    """
    def _ancestors_set(cid: Optional[str]) -> set:
        out = set()
        cur = cid
        while cur and cur in by_id:
            out.add(cur)
            nxt = by_id[cur].parent
            if nxt in ("", "0", "1") or nxt in out:
                break
            cur = nxt
        return out

    def _stem_root(cid: str) -> str:
        return re.sub(r"_(bg\d+|pill|title|ico|lbl|group|s\d+|c\d+|act\d+|ll\d+|m\d+|mb\d+|ml\d+|sp\d+|ev|crop|upconv|concat.*|slab\d+|tier\d+|plane\d+)$", "", cid)

    # ---- Assign exact SVG painter's-algorithm Z-order matching `build_master_svg` ----
    z_of: Dict[str, float] = {}
    z_seq = 1.0
    for c in cells:
        if c.is_vertex and c.style.get("role") == "zone":
            z_of[c.cid] = z_seq
            z_seq += 1.0
    for c in cells:
        if c.is_edge and c.style.get("role") == "divider":
            z_of[c.cid] = z_seq
            z_seq += 1.0
    for c in cells:
        if c.is_vertex and c.style.get("role") not in ("badge", "zone") and c.style.get("overlay") != "1":
            z_of[c.cid] = z_seq
            z_seq += 1.0
    for c in cells:
        if c.is_vertex and c.style.get("semanticKind") == "bridge_banner":
            z_of[c.cid] = z_seq
            z_seq += 1.0
    for c in cells:
        if c.is_edge and c.style.get("role") != "divider":
            z_of[c.cid] = z_seq
            z_seq += 1.0
    for c in cells:
        if (
            c.is_vertex
            and (c.style.get("role") == "badge" or c.style.get("overlay") == "1")
            and c.style.get("semanticKind") != "bridge_banner"
        ):
            z_of[c.cid] = z_seq
            z_seq += 1.0

    # ---- Gate 19: Crooked / Oblique Polyline Segments & Non-Uniform Curved Edges ----
    oblique_edges: List[Dict[str, object]] = []
    oblique_edge_ids = set()
    semantic_oblique_edges: List[Dict[str, object]] = []
    semantic_oblique_edge_ids = set()
    nonuniform_curves: List[Dict[str, object]] = []
    edge_samples_cache: Dict[str, List[Tuple[float, float]]] = {}

    for e in cells:
        if not e.is_edge:
            continue
        raw_pts = compute_edge_polyline(e, by_id)
        if len(raw_pts) < 2:
            edge_samples_cache[e.cid] = raw_pts
            continue
        e_sem = _extract_edge_semantics(e)
        oblique_exempt = (
            e_sem in OBLIQUE_EXEMPT_EDGE_SEMANTICS
            or (allow_genre_oblique and e_sem not in ("dataflow", "controlflow"))
        )
        if e.style.get("curved") != "1":
            edge_samples_cache[e.cid] = raw_pts
            for k in range(len(raw_pts) - 1):
                dx = raw_pts[k + 1][0] - raw_pts[k][0]
                dy = raw_pts[k + 1][1] - raw_pts[k][1]
                if abs(dx) > 2.0 and abs(dy) > 2.0:
                    rec_ob = {
                        "edge_id": e.cid,
                        "source": e.source,
                        "target": e.target,
                        "segment": k,
                        "p0": (round(raw_pts[k][0], 2), round(raw_pts[k][1], 2)),
                        "p1": (round(raw_pts[k + 1][0], 2), round(raw_pts[k + 1][1], 2)),
                        "dx": round(dx, 2),
                        "dy": round(dy, 2),
                        "edge_semantics": e_sem or "dataflow",
                    }
                    if oblique_exempt:
                        semantic_oblique_edge_ids.add(e.cid)
                        semantic_oblique_edges.append(rec_ob)
                    else:
                        oblique_edge_ids.add(e.cid)
                        oblique_edges.append(rec_ob)
        else:
            arc_sag = float(e.style["arcSagitta"]) if "arcSagitta" in e.style else None
            _, samps = _build_edge_path_and_samples(
                raw_pts, curved=True, rounded=False,
                curve_bulge=float(e.style.get("curveBulge", "18.0")),
                samples_per_seg=20, arc_sagitta=arc_sag,
            )
            edge_samples_cache[e.cid] = samps
            sin_dts: List[float] = []
            kappas: List[float] = []
            for i in range(1, len(samps) - 1):
                dx1, dy1 = samps[i][0] - samps[i - 1][0], samps[i][1] - samps[i - 1][1]
                dx2, dy2 = samps[i + 1][0] - samps[i][0], samps[i + 1][1] - samps[i][1]
                l1, l2 = math.hypot(dx1, dy1), math.hypot(dx2, dy2)
                if l1 < 1e-4 or l2 < 1e-4:
                    continue
                cross = dx1 * dy2 - dy1 * dx2
                dot = dx1 * dx2 + dy1 * dy2
                sin_dt = cross / (l1 * l2)
                dtheta = math.atan2(cross, dot)
                ds = 0.5 * (l1 + l2)
                sin_dts.append(sin_dt)
                kappas.append(dtheta / max(1e-4, ds))

            has_pos = any(sd > 0.0045 and kp > 1.2e-4 for sd, kp in zip(sin_dts, kappas))
            has_neg = any(sd < -0.0045 and kp < -1.2e-4 for sd, kp in zip(sin_dts, kappas))
            reason_c: Optional[str] = None
            if has_pos and has_neg:
                reason_c = "curvature_sign_reversal"
            elif len(kappas) >= 7:
                abs_k = [abs(v) for v in kappas]
                sm_k = [
                    0.25 * abs_k[max(0, idx - 1)] + 0.50 * abs_k[idx] + 0.25 * abs_k[min(len(abs_k) - 1, idx + 1)]
                    for idx in range(len(abs_k))
                ]
                for mid_i in range(2, len(sm_k) - 2):
                    left_pk = max(sm_k[:mid_i])
                    right_pk = max(sm_k[mid_i + 1:])
                    min_pk = min(left_pk, right_pk)
                    if min_pk >= 0.004 and sm_k[mid_i] < 0.50 * min_pk:
                        reason_c = "non_unimodal_curvature_pinch"
                        break
            if reason_c is not None:
                nonuniform_curves.append({
                    "edge_id": e.cid,
                    "source": e.source,
                    "target": e.target,
                    "reason": reason_c,
                    "p0": (round(raw_pts[0][0], 2), round(raw_pts[0][1], 2)) if raw_pts else None,
                    "p1": (round(raw_pts[-1][0], 2), round(raw_pts[-1][1], 2)) if raw_pts else None,
                    "waypoints": [(round(wx, 2), round(wy, 2)) for wx, wy in e.waypoints],
                })

    oblique_edge_count = len(oblique_edge_ids)
    nonuniform_curve_count = len(nonuniform_curves)
    crooked_or_nonuniform_edge_warning = bool(oblique_edge_count > 0 or nonuniform_curve_count > 0)

    # ---- Build Opaque Fill Halos & Tight Text Glyph Bounding Boxes for Gate 20 ----
    # Each halo: (cid, x0, y0, x1, y1, z_order)
    opaque_halos: List[Tuple[str, float, float, float, float, float]] = []
    for c in cells:
        if not c.is_vertex or c.w <= 0.5 or c.h <= 0.5:
            continue
        if c.style.get("extrudeBg") == "1" or "group" in c.style:
            continue
        fc_v = c.style.get("fillColor", "none").strip().lower()
        fop_v = float(c.style.get("fillOpacity", c.style.get("opacity", "100")))
        if fop_v > 1.0:
            fop_v /= 100.0
        if fc_v not in ("", "none", "transparent") and fop_v >= 0.78:
            opaque_halos.append((c.cid, c.abs_x, c.abs_y, c.abs_x + c.w, c.abs_y + c.h, z_of.get(c.cid, 0.0)))

    # Each text item: dict with id, owner_id, plain, bbox=(x0,y0,x1,y1), z, is_edge_label, is_badge
    text_items: List[Dict[str, object]] = []
    for c in cells:
        if c.is_vertex and c.value and c.style.get("extrudeBg") != "1":
            if c.style.get("semanticKind") == "sine_pe_node":
                continue
            plain = _decode_html_entities(re.sub(r"<[^>]+>", "", c.value)).strip()
            if not plain:
                continue
            x, y, w, h = c.abs_x, c.abs_y, c.w, c.h
            sh = c.style.get("shape", "")
            tx, ty, tw, th = x, y, w, h
            if c.style.get("semanticKind") == "code_snippet":
                hdr_h = float(c.style.get("headerHeight", "18")) if c.style.get("hasHeader", "1") == "1" else 0.0
                text_items.append({
                    "id": c.cid, "owner_id": c.cid, "plain": plain[:32],
                    "bbox": (x + 5.0, y + hdr_h + 2.0, x + max(10.0, w - 5.0), y + max(hdr_h + 8.0, h - 2.0)),
                    "z": z_of.get(c.cid, 1.0), "is_edge_label": False, "is_badge": False,
                })
                continue
            if sh == "titledGroup":
                hh = min(float(c.style.get("headerHeight", "20")), h * 0.45)
                tx, ty, tw, th = x + 2.0, y, max(4.0, w - 4.0), hh
            elif sh == "cylinder3":
                cap = min(float(c.style.get("size", "10.5")), h * 0.28)
                ty, th = y + cap * 0.9, max(4.0, h - cap * 1.1)
            elif sh == "borderlessZone":
                tx, ty, tw, th = x + 3.0, y + 2.0, max(4.0, w - 6.0), min(h, 24.0)
            elif sh == "cube":
                d_c = min(float(c.style.get("size", "8.5")), min(w, h) * 0.28)
                tx, ty, tw, th = x, y + d_c, max(4.0, w - d_c), max(4.0, h - d_c)
            elif sh == "accentCallout":
                bw_a = float(c.style.get("barWidth", "3.0"))
                tx, tw = x + bw_a + 3.0, max(4.0, w - bw_a - 4.0)
            elif sh == "hexagon":
                ins = min(float(c.style.get("size", "11")), w * 0.28)
                tx, tw = x + ins * 0.7, max(4.0, w - ins * 1.4)
            elif "rhombus" in c.style:
                tx, tw = x + w * 0.14, max(4.0, w * 0.72)

            lpad_e = float(c.style.get("spacingLeft", c.style.get("textLeftPad", "0")))
            rpad_e = float(c.style.get("spacingRight", c.style.get("textRightPad", "0")))
            tpad_e = float(c.style.get("spacingTop", c.style.get("textTopPad", "0")))
            bpad_e = float(c.style.get("spacingBottom", c.style.get("textBottomPad", "0")))
            if lpad_e > 0:
                tx += lpad_e
                tw = max(2.0, tw - lpad_e)
            if rpad_e > 0:
                tw = max(2.0, tw - rpad_e)
            if tpad_e > 0:
                ty += tpad_e
                th = max(2.0, th - tpad_e)
            if bpad_e > 0:
                th = max(2.0, th - bpad_e)

            fs = float(c.style.get("fontSize", "9.5"))
            fst = int(c.style.get("fontStyle", "0"))
            align = c.style.get("align", "center")
            valign = c.style.get("verticalAlign", "middle")
            sp = float(c.style.get("spacing", "2"))

            if c.style.get("horizontal") == "0":
                fit_r = estimate_text_box_fit(c.value, 1000.0, 1000.0, font_size=fs, bold=(fst & 1) != 0, wrap=False)
                gw = min(max(4.0, tw + 2.0), max(4.0, float(fit_r["est_h"])))
                gh = min(max(4.0, th + 6.0), max(4.0, float(fit_r["est_w"])))
                rcx = tx + tw * 0.5
                if valign == "bottom":
                    gy0, gy1 = ty + th - gh, ty + th
                elif valign == "top":
                    gy0, gy1 = ty, ty + gh
                else:
                    gy0, gy1 = ty + th * 0.5 - gh * 0.5, ty + th * 0.5 + gh * 0.5
                gx0, gx1 = rcx - gw * 0.5, rcx + gw * 0.5
            else:
                do_wrap = ("whiteSpace" in c.style and c.style.get("whiteSpace") == "wrap")
                fit_t = estimate_text_box_fit(
                    c.value, tw, th, font_size=fs, bold=(fst & 1) != 0, wrap=do_wrap, spacing_x=2.0 * sp,
                )
                gw = min(max(3.0, tw), max(3.0, float(fit_t["est_w"])))
                gh = min(max(3.0, th + 2.0), max(3.0, float(fit_t["est_h_wrap"])))
                if align == "left":
                    gx0 = tx + sp
                elif align == "right":
                    gx0 = tx + tw - sp - gw
                else:
                    gx0 = tx + (tw - gw) * 0.5
                gx1 = gx0 + gw
                if valign == "top":
                    gy0 = ty + 1.0
                elif valign == "bottom":
                    gy0 = ty + th - 1.0 - gh
                else:
                    gy0 = ty + (th - gh) * 0.5
                gy1 = gy0 + gh

            text_items.append({
                "id": c.cid,
                "owner_id": c.cid,
                "plain": plain[:36],
                "bbox": (gx0, gy0, gx1, gy1),
                "z": z_of.get(c.cid, 1.0) + 0.05,
                "is_edge_label": False,
                "is_badge": (c.style.get("role") == "badge"),
            })

        elif c.is_edge and c.value:
            plain_e = _decode_html_entities(re.sub(r"<[^>]+>", "", c.value)).strip()
            if not plain_e:
                continue
            samps_e = edge_samples_cache.get(c.cid) or compute_edge_polyline(c, by_id)
            lpos = float(c.style.get("labelPos", "0.5"))
            ox_l = float(c.style.get("labelOffX", "0.0"))
            oy_l = float(c.style.get("labelOffY", "-9.0"))
            lx, ly = _point_at_arc_fraction(samps_e, lpos)
            lx += ox_l
            ly += oy_l
            fs_e = float(c.style.get("fontSize", "8.8"))
            est_w, est_h, _, _, _ = estimate_html_text_metrics(c.value, fs_e)
            lw_bg = max(28.0, est_w + 10.0)
            lh_bg = max(14.0, est_h + 4.0)
            z_e = z_of.get(c.cid, 1.0)
            lbg_e = c.style.get("labelBackgroundColor", "none").strip().lower()
            if lbg_e not in ("", "none", "transparent"):
                opaque_halos.append((
                    f"{c.cid}#lbl_bg",
                    lx - lw_bg * 0.5, ly - lh_bg * 0.5, lx + lw_bg * 0.5, ly + lh_bg * 0.5,
                    z_e + 0.4,
                ))
            fit_e = estimate_text_box_fit(c.value, 1000.0, 1000.0, font_size=fs_e, wrap=False)
            gw_e = max(3.0, float(fit_e["est_w"]))
            gh_e = max(3.0, float(fit_e["est_h"]))
            text_items.append({
                "id": f"{c.cid}#label",
                "owner_id": c.cid,
                "plain": plain_e[:36],
                "bbox": (lx - gw_e * 0.5, ly - gh_e * 0.5, lx + gw_e * 0.5, ly + gh_e * 0.5),
                "z": z_e + 0.5,
                "is_edge_label": True,
                "is_badge": False,
            })

    # ---- Gate 20.1: Text-vs-Text Bounding-Box Intersection ----
    text_overlaps: List[Dict[str, object]] = []
    for i in range(len(text_items)):
        ti = text_items[i]
        ax0, ay0, ax1, ay1 = ti["bbox"]  # type: ignore[misc]
        for j in range(i + 1, len(text_items)):
            tj = text_items[j]
            bx0, by0, bx1, by1 = tj["bbox"]  # type: ignore[misc]
            ov_x = min(ax1, bx1) - max(ax0, bx0)
            ov_y = min(ay1, by1) - max(ay0, by0)
            if ov_x > 1.4 and ov_y > 1.4:
                text_overlaps.append({
                    "id_a": ti["id"],
                    "id_b": tj["id"],
                    "text_a": ti["plain"],
                    "text_b": tj["plain"],
                    "overlap_px": (round(ov_x, 2), round(ov_y, 2)),
                })

    # ---- Gate 20.2: Unintended Sibling / Cross-Parent Box-vs-Box Overlap ----
    def _box_encloses(outer: ParsedCell, inner: ParsedCell, tol: float = 2.5) -> bool:
        return (
            outer.cid != inner.cid
            and outer.abs_x <= inner.abs_x + tol
            and outer.abs_y <= inner.abs_y + tol
            and (outer.abs_x + outer.w) >= (inner.abs_x + inner.w - tol)
            and (outer.abs_y + outer.h) >= (inner.abs_y + inner.h - tol)
            and (inner.w * inner.h) < 0.94 * (outer.w * outer.h)
        )

    box_cands: List[ParsedCell] = []
    for c in cells:
        if not c.is_vertex or c.w <= 1.0 or c.h <= 1.0:
            continue
        if "text" in c.style or "group" in c.style or c.style.get("extrudeBg") == "1":
            continue
        if c.style.get("shape") in ("image", "curlyBracket", "zoomWedge"):
            continue
        if c.style.get("role") in ("badge", "subcaption", "divider") or c.style.get("overlay") == "1":
            continue
        fc_b = c.style.get("fillColor", "none").strip().lower()
        sc_b = c.style.get("strokeColor", "none").strip().lower()
        if fc_b in ("", "none") and sc_b in ("", "none"):
            continue
        box_cands.append(c)

    box_overlaps: List[Dict[str, object]] = []
    for i in range(len(box_cands)):
        a = box_cands[i]
        anc_a = _ancestors_set(a.cid)
        sem_a = a.style.get("semanticKind", "")
        stem_a = _stem_root(a.cid)
        for j in range(i + 1, len(box_cands)):
            b = box_cands[j]
            ov_x = min(a.abs_x + a.w, b.abs_x + b.w) - max(a.abs_x, b.abs_x)
            ov_y = min(a.abs_y + a.h, b.abs_y + b.h) - max(a.abs_y, b.abs_y)
            if ov_x <= 2.0 or ov_y <= 2.0:
                continue
            anc_b = _ancestors_set(b.cid)
            if a.cid in anc_b or b.cid in anc_a:
                continue
            if _box_encloses(a, b) or _box_encloses(b, a):
                continue
            sem_b = b.style.get("semanticKind", "")
            # Exclude add_stacked_module / add_stacked_card_deck / add_stacked_cards slabs
            if (
                a.style.get("stackBg") == "1" or b.style.get("stackBg") == "1"
                or a.style.get("deckBg") == "1" or b.style.get("deckBg") == "1"
            ) and (a.parent == b.parent or stem_a == _stem_root(b.cid)):
                continue
            # Exclude explicit top_border_pill frame headers & bridge_banners
            if (
                a.cid == f"{b.cid}_pill" or b.cid == f"{a.cid}_pill"
                or sem_a == "bridge_banner" or sem_b == "bridge_banner"
            ):
                continue
            # Exclude co-generated 2.5D isometric stack/pyramid tiers & U-Net crop overlays
            if stem_a == _stem_root(b.cid) and (
                sem_a in ("isometric_plane", "isometric_tier", "unet_crop", "unet_slab")
                or sem_b in ("isometric_plane", "isometric_tier", "unet_crop", "unet_slab")
                or a.style.get("role") == "decor" or b.style.get("role") == "decor"
            ):
                continue
            box_overlaps.append({
                "id_a": a.cid,
                "id_b": b.cid,
                "overlap_px": (round(ov_x, 2), round(ov_y, 2)),
            })

    # ---- Gate 20.3: Text/Badge Sitting on Container Border or Lifeline Without Opaque Halo ----
    # Each border/lifeline segment: (p0, p1, owner_cid, z_order, kind)
    border_segs: List[Tuple[Tuple[float, float], Tuple[float, float], str, float, str]] = []
    for c in cells:
        if c.is_vertex and c.w > 2.0 and c.h > 2.0 and "text" not in c.style and "group" not in c.style:
            sc_v = c.style.get("strokeColor", "none").strip().lower()
            try:
                sw_v = float(c.style.get("strokeWidth", "1.0"))
            except ValueError:
                sw_v = 1.0
            if sc_v not in ("", "none") and sw_v > 0.05 and c.style.get("shape") not in ("image", "curlyBracket", "zoomWedge"):
                x0, y0, x1, y1 = c.abs_x, c.abs_y, c.abs_x + c.w, c.abs_y + c.h
                zc = z_of.get(c.cid, 0.0)
                bkind = "container_border" if c.style.get("role") == "zone" else "box_border"
                border_segs.extend([
                    ((x0, y0), (x1, y0), c.cid, zc, bkind),
                    ((x1, y0), (x1, y1), c.cid, zc, bkind),
                    ((x1, y1), (x0, y1), c.cid, zc, bkind),
                    ((x0, y1), (x0, y0), c.cid, zc, bkind),
                ])
                if c.style.get("shape") == "titledGroup":
                    hh = min(float(c.style.get("headerHeight", "20")), c.h * 0.45)
                    border_segs.append(((x0, y0 + hh), (x1, y0 + hh), c.cid, zc, "container_border"))
        elif c.is_edge and c.style.get("role") == "divider":
            d_pts = edge_samples_cache.get(c.cid) or compute_edge_polyline(c, by_id)
            zd = z_of.get(c.cid, 0.0)
            for k in range(len(d_pts) - 1):
                border_segs.append((d_pts[k], d_pts[k + 1], c.cid, zd, "lifeline_or_divider"))

    def _is_occluded_by_halo(
        rx0: float, ry0: float, rx1: float, ry1: float, z_line: float, z_top: float,
    ) -> bool:
        for (_hid, hx0, hy0, hx1, hy1, hz) in opaque_halos:
            if z_line < hz <= z_top:
                if hx0 <= rx0 + 1.0 and hy0 <= ry0 + 1.0 and hx1 >= rx1 - 1.0 and hy1 >= ry1 - 1.0:
                    return True
        return False

    border_text_collisions: List[Dict[str, object]] = []
    seen_bt_pairs = set()
    for ti in text_items:
        tx0, ty0, tx1, ty1 = ti["bbox"]  # type: ignore[misc]
        ix_pad = min(1.2, 0.15 * max(0.0, tx1 - tx0))
        iy_pad = min(1.5, 0.22 * max(0.0, ty1 - ty0))
        cx0, cy0, cx1, cy1 = tx0 + ix_pad, ty0 + iy_pad, tx1 - ix_pad, ty1 - iy_pad
        if cx1 <= cx0 or cy1 <= cy0:
            continue
        tz = float(ti["z"])  # type: ignore[arg-type]
        owner_t = str(ti["owner_id"])
        for (bp0, bp1, b_owner, bz, bkind) in border_segs:
            if b_owner == owner_t or (b_owner, str(ti["id"])) in seen_bt_pairs:
                continue
            if _seg_intersects_box(bp0, bp1, cx0, cy0, cx1 - cx0, cy1 - cy0, margin=0.0):
                # If border is drawn AFTER text (bz > tz), it directly slices over the text!
                # If border is drawn BEFORE text (bz < tz), check for an intervening opaque halo.
                if bz < tz and _is_occluded_by_halo(cx0, cy0, cx1, cy1, bz, tz):
                    continue
                seen_bt_pairs.add((b_owner, str(ti["id"])))
                border_text_collisions.append({
                    "text_id": ti["id"],
                    "text": ti["plain"],
                    "border_id": b_owner,
                    "kind": bkind,
                })

    # Also check badges (`role == "badge"`) without opaque fill sitting on borders/lifelines
    for c in cells:
        if c.is_vertex and c.style.get("role") == "badge" and c.style.get("shape") != "image":
            fc_bdg = c.style.get("fillColor", "none").strip().lower()
            if fc_bdg in ("", "none", "transparent"):
                bx0, by0, bx1, by1 = c.abs_x + 1.5, c.abs_y + 1.5, c.abs_x + c.w - 1.5, c.abs_y + c.h - 1.5
                if bx1 <= bx0 or by1 <= by0:
                    continue
                for (bp0, bp1, b_owner, _bz, bkind) in border_segs:
                    if b_owner != c.cid and _stem_root(b_owner) != _stem_root(c.cid) and (b_owner, c.cid) not in seen_bt_pairs:
                        if _seg_intersects_box(bp0, bp1, bx0, by0, bx1 - bx0, by1 - by0, margin=0.0):
                            seen_bt_pairs.add((b_owner, c.cid))
                            border_text_collisions.append({
                                "text_id": c.cid,
                                "text": c.value or "badge",
                                "border_id": b_owner,
                                "kind": f"unhaloed_badge_on_{bkind}",
                            })

    # ---- Gate 20.4: Edge Shaft Piercing Unrelated Text Box or Unrelated Sibling Module ----
    module_targets = [
        c for c in box_cands
        if c.style.get("role") not in ("decor", "badge", "zone", "subcaption")
        and c.style.get("stackBg") != "1"
        and c.style.get("deckBg") != "1"
    ]
    edge_pierces: List[Dict[str, object]] = []
    seen_pierces = set()

    for e in cells:
        if not e.is_edge or e.style.get("role") == "divider":
            continue
        pts_e = edge_samples_cache.get(e.cid) or compute_edge_polyline(e, by_id)
        if len(pts_e) < 2:
            continue
        ez = z_of.get(e.cid, 1.0)
        skip_mod_ids = _ancestors_set(e.source) | _ancestors_set(e.target)
        src_stem = _stem_root(e.source) if e.source else ""
        tgt_stem = _stem_root(e.target) if e.target else ""

        # 4A: Edge shaft vs unrelated sibling module
        if not (e.style.get("endArrow", "block") == "none" and e.style.get("startArrow", "none") == "none" and e.style.get("role") == "decor"):
            for k in range(len(pts_e) - 1):
                for mcell in module_targets:
                    if mcell.cid in skip_mod_ids or (e.cid, mcell.cid) in seen_pierces:
                        continue
                    m_stem = _stem_root(mcell.cid)
                    if (src_stem and m_stem == src_stem) or (tgt_stem and m_stem == tgt_stem):
                        continue
                    # Ignore enclosing containers wrapping either endpoint
                    if (
                        mcell.abs_x <= pts_e[0][0] <= mcell.abs_x + mcell.w
                        and mcell.abs_y <= pts_e[0][1] <= mcell.abs_y + mcell.h
                    ) or (
                        mcell.abs_x <= pts_e[-1][0] <= mcell.abs_x + mcell.w
                        and mcell.abs_y <= pts_e[-1][1] <= mcell.abs_y + mcell.h
                    ):
                        continue
                    if _seg_intersects_box(pts_e[k], pts_e[k + 1], mcell.abs_x, mcell.abs_y, mcell.w, mcell.h, margin=1.8):
                        seen_pierces.add((e.cid, mcell.cid))
                        edge_pierces.append({
                            "edge_id": e.cid,
                            "target_id": mcell.cid,
                            "kind": "module_pierce",
                            "segment": k,
                        })

        # 4B: Edge shaft vs unrelated text box (or own un-haloed inline edge label)
        for ti in text_items:
            t_owner = str(ti["owner_id"])
            if t_owner in (e.source, e.target):
                continue
            tid_s = str(ti["id"])
            if (e.cid, tid_s) in seen_pierces:
                continue
            tx0, ty0, tx1, ty1 = ti["bbox"]  # type: ignore[misc]
            ix_p = min(1.0, 0.14 * max(0.0, tx1 - tx0))
            iy_p = min(1.3, 0.20 * max(0.0, ty1 - ty0))
            cx0, cy0, cx1, cy1 = tx0 + ix_p, ty0 + iy_p, tx1 - ix_p, ty1 - iy_p
            if cx1 <= cx0 or cy1 <= cy0:
                continue
            tz = float(ti["z"])  # type: ignore[arg-type]
            for k in range(len(pts_e) - 1):
                if _seg_intersects_box(pts_e[k], pts_e[k + 1], cx0, cy0, cx1 - cx0, cy1 - cy0, margin=0.0):
                    if tz > ez and _is_occluded_by_halo(cx0, cy0, cx1, cy1, ez, tz):
                        continue
                    seen_pierces.add((e.cid, tid_s))
                    edge_pierces.append({
                        "edge_id": e.cid,
                        "target_id": tid_s,
                        "text": ti["plain"],
                        "kind": "text_pierce",
                        "segment": k,
                    })
                    break

    text_overlap_count = len(text_overlaps)
    box_overlap_count = len(box_overlaps)
    border_text_collision_count = len(border_text_collisions)
    edge_pierce_count = len(edge_pierces)
    element_overlap_warning = bool(
        text_overlap_count > 0
        or box_overlap_count > 0
        or border_text_collision_count > 0
        or edge_pierce_count > 0
    )

    return {
        "oblique_edge_count": oblique_edge_count,
        "oblique_edges": oblique_edges,
        "semantic_oblique_edge_count": len(semantic_oblique_edge_ids),
        "semantic_oblique_edges": semantic_oblique_edges,
        "nonuniform_curve_count": nonuniform_curve_count,
        "nonuniform_curves": nonuniform_curves,
        "crooked_or_nonuniform_edge_warning": crooked_or_nonuniform_edge_warning,
        "text_overlap_count": text_overlap_count,
        "text_overlaps": text_overlaps,
        "box_overlap_count": box_overlap_count,
        "box_overlaps": box_overlaps,
        "border_text_collision_count": border_text_collision_count,
        "border_text_collisions": border_text_collisions,
        "edge_pierce_count": edge_pierce_count,
        "edge_pierces": edge_pierces,
        "element_overlap_warning": element_overlap_warning,
    }


def audit_shape_diversity(path: Path, figure_genre: str = "systems_arch") -> Dict[str, object]:
    """Backward-compatible wrapper returning v10 academic quality & anti-box-itis summary."""
    q = (
        audit_academic_quality(path)
        if figure_genre == "systems_arch"
        else audit_academic_quality(path, figure_genre=figure_genre)
    )
    return {
        **q,
        "plain_rect_ratio": q["plain_rect_ratio"],
        "box_monotony_warning": q["box_monotony_warning"],
    }


def _shape_anchor_for_rect_and_style(
    x: float, y: float, w: float, h: float, st: Mapping[str, str], fx: float, fy: float,
) -> Tuple[float, float]:
    sh = st.get("shape", "")
    sem = st.get("semanticKind", "")
    px, py = x + fx * w, y + fy * h
    if sem in ("stacked", "stacked_module") and abs(fx - 1.0) < 1e-6:
        px += float(st.get("stackDx", "0"))
    if sem == "stacked_module" and abs(fy) < 1e-6:
        py -= float(st.get("stackDy", "0"))
    elif sem == "stacked_card_deck":
        if abs(fx - 1.0) < 1e-6:
            px += float(st.get("stackDx", "0"))
        elif abs(fx) < 1e-6:
            px -= float(st.get("stackDxNeg", "0"))
        if abs(fy - 1.0) < 1e-6:
            py += float(st.get("stackDy", "0"))
        elif abs(fy) < 1e-6:
            py -= float(st.get("stackDyNeg", "0"))
    elif sem == "tensor_volume":
        vdx = float(st.get("volDx", "0"))
        vdy = float(st.get("volDy", "0"))
        if abs(fx - 1.0) < 1e-6 and vdx > 0.0:
            px += vdx
        elif abs(fx) < 1e-6 and vdx < 0.0:
            px += vdx
        if abs(fy) < 1e-6 and vdy < 0.0:
            py += vdy
        elif abs(fy - 1.0) < 1e-6 and vdy > 0.0:
            py += vdy
    elif sh == "parallelogram":
        max_sk = w * 0.42 if sem == "isometric_plane" else w * 0.25
        sk = min(float(st.get("size", "10")), max_sk)
        if abs(fx) < 1e-6:
            px = x + sk * (1.0 - fy)
        elif abs(fx - 1.0) < 1e-6:
            px = x + w - sk * fy
    elif sh == "trapezoid":
        tdir = st.get("trapezoidDir", st.get("trapDir", ""))
        if not tdir:
            tdir = {"south": "right", "north": "left", "west": "down", "east": "up"}.get(st.get("direction", "south"), "right")
        taper_s = st.get("trapezoidTaper")
        ins = float(st.get("size", "10"))
        if tdir in ("right", "left"):
            dy = max(0.0, min(0.45, float(taper_s))) * h if taper_s is not None else min(ins, h * 0.28)
            if tdir == "right":
                if abs(fy) < 1e-6:
                    py = y + dy * fx
                elif abs(fy - 1.0) < 1e-6:
                    py = y + h - dy * fx
                elif abs(fx - 1.0) < 1e-6:
                    py = y + dy + fy * (h - 2.0 * dy)
            else:
                if abs(fy) < 1e-6:
                    py = y + dy * (1.0 - fx)
                elif abs(fy - 1.0) < 1e-6:
                    py = y + h - dy * (1.0 - fx)
                elif abs(fx) < 1e-6:
                    py = y + dy + fy * (h - 2.0 * dy)
        else:
            dx = max(0.0, min(0.45, float(taper_s))) * w if taper_s is not None else min(ins, w * 0.25)
            if tdir == "down":
                if abs(fx) < 1e-6:
                    px = x + dx * fy
                elif abs(fx - 1.0) < 1e-6:
                    px = x + w - dx * fy
                elif abs(fy - 1.0) < 1e-6:
                    px = x + dx + fx * (w - 2.0 * dx)
            else:  # "up"
                if abs(fx) < 1e-6:
                    px = x + dx * (1.0 - fy)
                elif abs(fx - 1.0) < 1e-6:
                    px = x + w - dx * (1.0 - fy)
                elif abs(fy) < 1e-6:
                    px = x + dx + fx * (w - 2.0 * dx)
    return (px, py)


def _shape_anchor(cell: ParsedCell, fx: float, fy: float) -> Tuple[float, float]:
    return _shape_anchor_for_rect_and_style(cell.abs_x, cell.abs_y, cell.w, cell.h, cell.style, fx, fy)


def _port_axis_dir(fx: float, fy: float, p_from: Tuple[float, float], p_to: Tuple[float, float]) -> str:
    """Infer cardinal port direction ('h' or 'v') even when (fx, fy) is off-axis."""
    d_lr = min(abs(fx), abs(1.0 - fx))
    d_tb = min(abs(fy), abs(1.0 - fy))
    if d_lr + 1e-6 < d_tb:
        return "h"
    if d_tb + 1e-6 < d_lr:
        return "v"
    return "h" if abs(p_to[0] - p_from[0]) >= abs(p_to[1] - p_from[1]) else "v"


def _orthogonalize_point_chain(
    pts: Sequence[Tuple[float, float]], exit_dir: str = "h", entry_dir: str = "h",
) -> List[Tuple[float, float]]:
    """Guarantee 100% strict 90-degree Manhattan segments (|dx|==0 or |dy|==0 on every segment)."""
    if len(pts) < 2:
        return list(pts)
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts[0], pts[1]
        if abs(x0 - x1) <= 1e-4 or abs(y0 - y1) <= 1e-4:
            return [(x0, y0), (x1, y1)]
        if exit_dir == "h" and entry_dir == "v":
            return [(x0, y0), (x1, y0), (x1, y1)]
        if exit_dir == "v" and entry_dir == "h":
            return [(x0, y0), (x0, y1), (x1, y1)]
        if exit_dir == "v" and entry_dir == "v":
            my = 0.5 * (y0 + y1)
            return [(x0, y0), (x0, my), (x1, my), (x1, y1)]
        mx = 0.5 * (x0 + x1)
        return [(x0, y0), (mx, y0), (mx, y1), (x1, y1)]

    out: List[Tuple[float, float]] = [pts[0]]
    cur_dir = exit_dir
    for idx in range(1, len(pts)):
        ax, ay = out[-1]
        bx, by = pts[idx]
        if abs(bx - ax) > 1e-4 and abs(by - ay) > 1e-4:
            if idx == len(pts) - 1:
                if entry_dir == "v":
                    out.append((bx, ay))
                else:
                    out.append((ax, by))
            elif cur_dir == "h":
                out.append((bx, ay))
                cur_dir = "v"
            else:
                out.append((ax, by))
                cur_dir = "h"
        else:
            cur_dir = "v" if abs(bx - ax) <= 1e-4 else "h"
        out.append((bx, by))
    # Deduplicate near-identical consecutive vertices
    dedup: List[Tuple[float, float]] = [out[0]]
    for pt in out[1:]:
        if math.hypot(pt[0] - dedup[-1][0], pt[1] - dedup[-1][1]) > 1e-4:
            dedup.append(pt)
    return dedup if len(dedup) >= 2 else [pts[0], pts[-1]]


def compute_edge_polyline(edge: ParsedCell, by_id: Dict[str, ParsedCell]) -> List[Tuple[float, float]]:
    ox, oy = (
        (by_id[edge.parent].abs_x, by_id[edge.parent].abs_y)
        if edge.parent not in ("", "0", "1") and edge.parent in by_id
        else (0.0, 0.0)
    )
    if edge.source is not None and edge.source in by_id and by_id[edge.source].is_vertex:
        s = by_id[edge.source]
        ex, ey = float(edge.style.get("exitX", "0.5")), float(edge.style.get("exitY", "0.5"))
        p0 = _shape_anchor(s, ex, ey)
    elif edge.src_pt is not None:
        ex, ey = 0.5, 0.5
        p0 = (ox + edge.src_pt[0], oy + edge.src_pt[1])
    else:
        return []

    if edge.target is not None and edge.target in by_id and by_id[edge.target].is_vertex:
        t = by_id[edge.target]
        nx, ny = float(edge.style.get("entryX", "0.5")), float(edge.style.get("entryY", "0.5"))
        p1 = _shape_anchor(t, nx, ny)
    elif edge.tgt_pt is not None:
        nx, ny = 0.5, 0.5
        p1 = (ox + edge.tgt_pt[0], oy + edge.tgt_pt[1])
    else:
        return [p0]

    pts = [p0] + [(ox + wx, oy + wy) for wx, wy in edge.waypoints] + [p1]
    if edge.style.get("edgeStyle") == "orthogonalEdgeStyle" and edge.style.get("curved") != "1":
        ex_dir = _port_axis_dir(ex, ey, p0, p1) if (edge.source is not None and edge.source in by_id) else (
            "h" if abs(p1[0] - p0[0]) >= abs(p1[1] - p0[1]) else "v"
        )
        en_dir = _port_axis_dir(nx, ny, p1, p0) if (edge.target is not None and edge.target in by_id) else ex_dir
        pts = _orthogonalize_point_chain(pts, exit_dir=ex_dir, entry_dir=en_dir)
    return pts


def _seg_intersects_box(
    p0: Tuple[float, float], p1: Tuple[float, float],
    bx: float, by: float, bw: float, bh: float, margin: float = 1.5,
) -> bool:
    x0, y0 = p0
    x1, y1 = p1
    rx0, ry0, rx1, ry1 = bx + margin, by + margin, bx + bw - margin, by + bh - margin
    if rx1 <= rx0 or ry1 <= ry0:
        return False
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in [(-dx, x0 - rx0), (dx, rx1 - x0), (-dy, y0 - ry0), (dy, ry1 - y0)]:
        if abs(p) < 1e-9:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                if t > t1:
                    return False
                t0 = max(t0, t)
            else:
                if t < t0:
                    return False
                t1 = min(t1, t)
    return t0 < t1 - 1e-6


def validate_drawio(
    path: Union[Path, str],
    *,
    asset_policy: str = _DEFAULT_ASSET_POLICY,
    strict_pure_vector: Optional[bool] = None,
    strict_dpi: bool = False,
    return_report: bool = False,
) -> Union[List[str], Dict[str, Any]]:
    """Validate XML, asset policy (`hybrid_publication` | `vector_only`), OOB, overlaps, and edge crossings."""
    eff_policy = _resolve_xml_asset_policy(path, asset_policy, strict_pure_vector)
    pw, ph, cells, by_id = parse_drawio(path)
    issues: List[str] = []

    for c in cells:
        if c.is_edge:
            if c.dangling_reason:
                issues.append(f"DANGLING_EDGE: {c.cid} ({c.dangling_reason})")
            for side in ("start", "end"):
                try:
                    _edge_marker_spec(c, side)
                except ValueError as exc:
                    issues.append(str(exc))

    verts = [c for c in cells if c.is_vertex]
    for c in verts:
        if c.abs_x < -0.5 or c.abs_y < -0.5 or c.abs_x + c.w > pw + 0.5 or c.abs_y + c.h > ph + 0.5:
            issues.append(f"OOB: {c.cid} ({c.abs_x:.1f},{c.abs_y:.1f},{c.w:.1f},{c.h:.1f}) > ({pw},{ph})")
        if c.style.get("shadow") == "1":
            issues.append(f"SHADOW_FORBIDDEN: {c.cid} has shadow=1")

    asset_rep = _inspect_drawio_assets_and_policy(pw, ph, cells, eff_policy, strict_dpi=strict_dpi)
    issues.extend(asset_rep["issues"])

    # Sibling overlap check (grouped by parent; skips decor/badge/zone/subcaption/overlay/text)
    by_parent: Dict[str, List[ParsedCell]] = {}
    for c in verts:
        if c.style.get("role") in ("decor", "badge", "zone", "subcaption") or c.style.get("overlay") == "1" or "text" in c.style:
            continue
        by_parent.setdefault(c.parent, []).append(c)

    for par, siblings in by_parent.items():
        for i in range(len(siblings)):
            a = siblings[i]
            for j in range(i + 1, len(siblings)):
                b = siblings[j]
                ox = min(a.abs_x + a.w, b.abs_x + b.w) - max(a.abs_x, b.abs_x)
                oy = min(a.abs_y + a.h, b.abs_y + b.h) - max(a.abs_y, b.abs_y)
                if ox > 1.5 and oy > 1.5:
                    issues.append(f"OVERLAP(parent={par}): {a.cid} overlaps {b.cid} by {ox:.1f}x{oy:.1f}px")

    # Edge-crossing-shape check across non-zone shapes (samples Bezier curves for curved=1!)
    def _ancestors(cid: Optional[str]) -> set:
        out = set()
        cur = cid
        while cur and cur in by_id:
            out.add(cur)
            nxt = by_id[cur].parent
            if nxt in ("", "0", "1") or nxt in out:
                break
            cur = nxt
        return out

    check_shapes = [c for grp in by_parent.values() for c in grp]
    for e in cells:
        if not e.is_edge or e.style.get("role") in ("decor", "divider"):
            continue
        if e.style.get("endArrow", "block") == "none" and e.style.get("startArrow", "none") == "none":
            continue
        raw_pts = compute_edge_polyline(e, by_id)
        if e.style.get("curved") == "1":
            arc_sag = float(e.style["arcSagitta"]) if "arcSagitta" in e.style else None
            _, pts = _build_edge_path_and_samples(
                raw_pts, curved=True, rounded=False,
                curve_bulge=float(e.style.get("curveBulge", "18.0")),
                samples_per_seg=10, arc_sagitta=arc_sag,
            )
        else:
            pts = raw_pts
        skip_ids = _ancestors(e.source) | _ancestors(e.target)
        for k in range(len(pts) - 1):
            for b in check_shapes:
                if b.cid in skip_ids:
                    continue
                if _seg_intersects_box(pts[k], pts[k + 1], b.abs_x, b.abs_y, b.w, b.h, margin=1.5):
                    issues.append(f"EDGE_CROSSES_SHAPE: edge {e.cid} seg {k} crosses {b.cid}")
                    break

    if return_report:
        return {
            "ok": len(issues) == 0,
            "issues": issues,
            "warnings": asset_rep["warnings"],
            "asset_policy": eff_policy,
            "editable_granularity": asset_rep["editable_granularity"],
            "raster_asset_count": asset_rep["raster_asset_count"],
            "vector_asset_count": asset_rep["vector_asset_count"],
            "low_dpi_assets": asset_rep["low_dpi_assets"],
            "assets": asset_rep["assets"],
        }
    return issues


def _rounded_polyline_path(pts: Sequence[Tuple[float, float]], radius: float = 5.0) -> str:
    if len(pts) < 2:
        return ""
    if len(pts) == 2 or radius <= 0.0:
        return f"M {pts[0][0]:.2f} {pts[0][1]:.2f} " + " ".join(f"L {px:.2f} {py:.2f}" for px, py in pts[1:])
    out = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
        v1 = (p0[0] - p1[0], p0[1] - p1[1])
        v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1, l2 = math.hypot(*v1), math.hypot(*v2)
        if l1 < 1e-3 or l2 < 1e-3:
            out.append(f"L {p1[0]:.2f} {p1[1]:.2f}")
            continue
        r = min(radius, l1 * 0.4, l2 * 0.4)
        a = (p1[0] + v1[0] / l1 * r, p1[1] + v1[1] / l1 * r)
        b = (p1[0] + v2[0] / l2 * r, p1[1] + v2[1] / l2 * r)
        out.append(f"L {a[0]:.2f} {a[1]:.2f} Q {p1[0]:.2f} {p1[1]:.2f} {b[0]:.2f} {b[1]:.2f}")
    out.append(f"L {pts[-1][0]:.2f} {pts[-1][1]:.2f}")
    return " ".join(out)


def _circular_arc_path_and_samples(
    p0: Tuple[float, float],
    p1: Tuple[float, float],
    signed_sagitta: float,
    n_samples: int = 24,
) -> Tuple[str, List[Tuple[float, float]]]:
    """Single circular arc (`SVG A R R ...`) with identically constant signed curvature."""
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    d = math.hypot(dx, dy)
    h = abs(float(signed_sagitta))
    if d < 1e-3 or h < 0.25:
        return f"M {x0:.2f} {y0:.2f} L {x1:.2f} {y1:.2f}", [p0, p1]
    sgn = 1.0 if signed_sagitta >= 0.0 else -1.0
    nx, ny = (-dy / d) * sgn, (dx / d) * sgn
    mx, my = 0.5 * (x0 + x1), 0.5 * (y0 + y1)
    # Circle through p0, apex = M + h*(nx, ny), p1 has radius R = d^2/(8h) + h/2
    r = (d * d) / (8.0 * h) + 0.5 * h
    # Circle center lies at M + (h - R)*(nx, ny)
    cx = mx + (h - r) * nx
    cy = my + (h - r) * ny
    large_arc = 1 if h > 0.5 * d else 0
    th0 = math.atan2(y0 - cy, x0 - cx)
    th1 = math.atan2(y1 - cy, x1 - cx)
    th_mid = math.atan2((my + h * ny) - cy, (mx + h * nx) - cx)

    def _norm_delta(a_to: float, a_from: float) -> float:
        dd = (a_to - a_from) % (2.0 * math.pi)
        return dd - 2.0 * math.pi if dd > math.pi else dd

    d1 = _norm_delta(th_mid, th0)
    d2 = _norm_delta(th1, th_mid)
    if d1 * d2 < 0:
        if abs(d1) >= abs(d2):
            d2 = d2 + (2.0 * math.pi if d1 > 0 else -2.0 * math.pi)
        else:
            d1 = d1 + (2.0 * math.pi if d2 > 0 else -2.0 * math.pi)
    tot_ang = d1 + d2
    sweep_flag = 1 if tot_ang > 0.0 else 0
    path_d = f"M {x0:.2f} {y0:.2f} A {r:.2f} {r:.2f} 0 {large_arc} {sweep_flag} {x1:.2f} {y1:.2f}"
    n_s = max(12, int(n_samples))
    samples: List[Tuple[float, float]] = []
    for k in range(n_s + 1):
        ang = th0 + tot_ang * (k / float(n_s))
        samples.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    samples[0] = (x0, y0)
    samples[-1] = (x1, y1)
    return path_d, samples


def _build_edge_path_and_samples(
    pts: Sequence[Tuple[float, float]],
    curved: bool = False,
    rounded: bool = True,
    curve_bulge: float = 18.0,
    samples_per_seg: int = 10,
    arc_sagitta: Optional[float] = None,
) -> Tuple[str, List[Tuple[float, float]]]:
    """Build pure-vector SVG path string + sampled polyline points for curved or straight edges."""
    clean: List[Tuple[float, float]] = []
    for pt in pts:
        if not clean or math.hypot(pt[0] - clean[-1][0], pt[1] - clean[-1][1]) > 1e-3:
            clean.append((float(pt[0]), float(pt[1])))
    if len(clean) < 2:
        return "", clean

    if not curved:
        d = _rounded_polyline_path(clean, radius=5.0 if rounded else 0.0)
        return d, clean

    if arc_sagitta is not None and abs(float(arc_sagitta)) > 0.25:
        return _circular_arc_path_and_samples(
            clean[0], clean[-1], float(arc_sagitta), n_samples=max(20, samples_per_seg * 2),
        )

    if len(clean) == 2:
        (x0, y0), (x1, y1) = clean[0], clean[1]
        dx, dy = x1 - x0, y1 - y0
        dist = max(1e-3, math.hypot(dx, dy))
        nx, ny = -dy / dist, dx / dist
        cx, cy = (x0 + x1) / 2.0 + nx * curve_bulge, (y0 + y1) / 2.0 + ny * curve_bulge
        d = f"M {x0:.2f} {y0:.2f} Q {cx:.2f} {cy:.2f} {x1:.2f} {y1:.2f}"
        n_s = max(12, samples_per_seg * 2)
        samples: List[Tuple[float, float]] = []
        for s in range(n_s + 1):
            t = s / n_s
            mt = 1.0 - t
            samples.append((
                mt * mt * x0 + 2 * mt * t * cx + t * t * x1,
                mt * mt * y0 + 2 * mt * t * cy + t * t * y1,
            ))
        return d, samples

    if len(clean) == 3:
        # Single control waypoint -> single uniform-curvature quadratic Bezier (0 overshoot, 0 inflection!)
        (x0, y0), (cx, cy), (x1, y1) = clean[0], clean[1], clean[2]
        d = f"M {x0:.2f} {y0:.2f} Q {cx:.2f} {cy:.2f} {x1:.2f} {y1:.2f}"
        n_s = max(16, samples_per_seg * 2)
        samples = []
        for s in range(n_s + 1):
            t = s / n_s
            mt = 1.0 - t
            samples.append((
                mt * mt * x0 + 2 * mt * t * cx + t * t * x1,
                mt * mt * y0 + 2 * mt * t * cy + t * t * y1,
            ))
        return d, samples

    # Centripetal Catmull-Rom (alpha=0.5) -> C1 cubic Bezier segments (zero cusps/overshoot)
    p_first = (2.0 * clean[0][0] - clean[1][0], 2.0 * clean[0][1] - clean[1][1])
    p_last = (2.0 * clean[-1][0] - clean[-2][0], 2.0 * clean[-1][1] - clean[-2][1])
    ext = [p_first] + clean + [p_last]
    segs = [f"M {clean[0][0]:.2f} {clean[0][1]:.2f}"]
    samples = [clean[0]]
    for i in range(len(clean) - 1):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        d01 = max(1e-3, math.hypot(p1[0] - p0[0], p1[1] - p0[1]) ** 0.5)
        d12 = max(1e-3, math.hypot(p2[0] - p1[0], p2[1] - p1[1]) ** 0.5)
        d23 = max(1e-3, math.hypot(p3[0] - p2[0], p3[1] - p2[1]) ** 0.5)
        m1x = d12 * ((p1[0] - p0[0]) / d01 - (p2[0] - p0[0]) / (d01 + d12) + (p2[0] - p1[0]) / d12)
        m1y = d12 * ((p1[1] - p0[1]) / d01 - (p2[1] - p0[1]) / (d01 + d12) + (p2[1] - p1[1]) / d12)
        m2x = d12 * ((p2[0] - p1[0]) / d12 - (p3[0] - p1[0]) / (d12 + d23) + (p3[0] - p2[0]) / d23)
        m2y = d12 * ((p2[1] - p1[1]) / d12 - (p3[1] - p1[1]) / (d12 + d23) + (p3[1] - p2[1]) / d23)
        c1 = (p1[0] + m1x / 3.0, p1[1] + m1y / 3.0)
        c2 = (p2[0] - m2x / 3.0, p2[1] - m2y / 3.0)
        segs.append(f"C {c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}")
        for s in range(1, samples_per_seg + 1):
            t = s / samples_per_seg
            mt = 1.0 - t
            bx = mt**3 * p1[0] + 3 * mt**2 * t * c1[0] + 3 * mt * t**2 * c2[0] + t**3 * p2[0]
            by = mt**3 * p1[1] + 3 * mt**2 * t * c1[1] + 3 * mt * t**2 * c2[1] + t**3 * p2[1]
            samples.append((bx, by))
    return " ".join(segs), samples


def _point_at_arc_fraction(samples: Sequence[Tuple[float, float]], frac: float) -> Tuple[float, float]:
    """Return `(x, y)` at arc-length fraction `frac in [0, 1]` along `samples`."""
    if not samples:
        return (0.0, 0.0)
    if len(samples) == 1:
        return samples[0]
    frac = max(0.0, min(1.0, float(frac)))
    lens = [0.0]
    for i in range(1, len(samples)):
        lens.append(lens[-1] + math.hypot(samples[i][0] - samples[i - 1][0], samples[i][1] - samples[i - 1][1]))
    total = lens[-1]
    if total < 1e-6:
        return samples[0]
    target = frac * total
    for i in range(1, len(samples)):
        if lens[i] >= target:
            seg_len = max(1e-6, lens[i] - lens[i - 1])
            t = (target - lens[i - 1]) / seg_len
            return (
                samples[i - 1][0] + t * (samples[i][0] - samples[i - 1][0]),
                samples[i - 1][1] + t * (samples[i][1] - samples[i - 1][1]),
            )
    return samples[-1]


def _curly_brace_path(x: float, y: float, w: float, h: float, direction: str) -> str:
    if direction == "right":
        ym = y + h * 0.5
        q = min(9.0, h * 0.14)
        xl, xm, xr = x, x + w * 0.52, x + w
        return (
            f"M {xl:.1f} {y:.1f} Q {xm:.1f} {y:.1f} {xm:.1f} {y+q:.1f} "
            f"L {xm:.1f} {ym-q:.1f} Q {xm:.1f} {ym:.1f} {xr:.1f} {ym:.1f} "
            f"Q {xm:.1f} {ym:.1f} {xm:.1f} {ym+q:.1f} "
            f"L {xm:.1f} {y+h-q:.1f} Q {xm:.1f} {y+h:.1f} {xl:.1f} {y+h:.1f}"
        )
    if direction == "left":
        ym = y + h * 0.5
        q = min(9.0, h * 0.14)
        xr, xm, xl = x + w, x + w * 0.48, x
        return (
            f"M {xr:.1f} {y:.1f} Q {xm:.1f} {y:.1f} {xm:.1f} {y+q:.1f} "
            f"L {xm:.1f} {ym-q:.1f} Q {xm:.1f} {ym:.1f} {xl:.1f} {ym:.1f} "
            f"Q {xm:.1f} {ym:.1f} {xm:.1f} {ym+q:.1f} "
            f"L {xm:.1f} {y+h-q:.1f} Q {xm:.1f} {y+h:.1f} {xr:.1f} {y+h:.1f}"
        )
    xm = x + w * 0.5
    q = min(9.0, w * 0.12)
    if direction == "down":
        yt, ym, yb = y, y + h * 0.52, y + h
        return (
            f"M {x:.1f} {yt:.1f} Q {x:.1f} {ym:.1f} {x+q:.1f} {ym:.1f} "
            f"L {xm-q:.1f} {ym:.1f} Q {xm:.1f} {ym:.1f} {xm:.1f} {yb:.1f} "
            f"Q {xm:.1f} {ym:.1f} {xm+q:.1f} {ym:.1f} "
            f"L {x+w-q:.1f} {ym:.1f} Q {x+w:.1f} {ym:.1f} {x+w:.1f} {yt:.1f}"
        )
    yb, ym, yt = y + h, y + h * 0.48, y
    return (
        f"M {x:.1f} {yb:.1f} Q {x:.1f} {ym:.1f} {x+q:.1f} {ym:.1f} "
        f"L {xm-q:.1f} {ym:.1f} Q {xm:.1f} {ym:.1f} {xm:.1f} {yt:.1f} "
        f"Q {xm:.1f} {ym:.1f} {xm+q:.1f} {ym:.1f} "
        f"L {x+w-q:.1f} {ym:.1f} Q {x+w:.1f} {ym:.1f} {x+w:.1f} {yb:.1f}"
    )


def _syntax_highlight_html(line: str, lang: str) -> str:
    """Deterministic Morandi syntax highlighting (zero neon colors, pure HTML spans)."""
    P = PALETTE
    esc = line.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    if lang == "plain":
        return esc
    # Split trailing inline comments first
    comment_html = ""
    c_pat = r"(--.*$)" if lang == "sql" else (r"(//.*$)" if lang == "c" else r"(#.*$)")
    m_c = re.search(c_pat, esc)
    if m_c and lang in ("sql", "python", "c", "cli"):
        comment_html = f'<span style="color:{P["ink_mut"]};font-style:italic;">{m_c.group(1)}</span>'
        esc = esc[: m_c.start()]

    # Protect string literals via placeholders
    strings: List[str] = []
    def _str_sub(m: re.Match) -> str:
        idx = len(strings)
        strings.append(f'<span style="color:{P["teal_dk"]};">{m.group(0)}</span>')
        return f"__STR{idx}__"
    esc = re.sub(r"'[^']*'|\"[^\"]*\"", _str_sub, esc)

    if lang == "sql":
        kws = r"\b(SELECT|FROM|WHERE|GROUP|BY|ORDER|LIMIT|JOIN|INNER|LEFT|RIGHT|ON|CREATE|TABLE|INDEX|KEY|USING|AS|AND|OR|IN|WITH|VALUES|INSERT|INTO|UPDATE|SET|DESC|ASC)\b"
        esc = re.sub(kws, lambda m: f'<b style="color:{P["blue_dk"]};">{m.group(0)}</b>', esc)
        esc = re.sub(r"\b([A-Z_][A-Z0-9_]*)\s*(?=\()", lambda m: f'<b style="color:{P["plum_dk"]};">{m.group(1)}</b>', esc)
    elif lang == "python":
        esc = re.sub(r"(@[A-Za-z_][A-Za-z0-9_.]*)", lambda m: f'<b style="color:{P["coral_dk"]};">{m.group(1)}</b>', esc)
        kws = r"\b(def|return|for|in|if|else|elif|with|as|import|from|async|await|class|True|False|None)\b"
        esc = re.sub(kws, lambda m: f'<b style="color:{P["indigo_dk"]};">{m.group(0)}</b>', esc)
        esc = re.sub(r"\b(fork|gen|select|parallelize)\b", lambda m: f'<b style="color:{P["blue_dk"]};">{m.group(0)}</b>', esc)
    elif lang == "c":
        kws = r"\b(struct|void|int|uint64_t|size_t|const|return|if|else|for|while|auto)\b"
        esc = re.sub(kws, lambda m: f'<b style="color:{P["blue_dk"]};">{m.group(0)}</b>', esc)
    elif lang == "json":
        esc = re.sub(r"(__STR\d+__)\s*:", lambda m: f'<b>{m.group(1)}</b>:', esc)
    elif lang == "cli":
        esc = re.sub(r"^(\$\s*\S+)", lambda m: f'<b style="color:{P["blue_dk"]};">{m.group(1)}</b>', esc)
        esc = re.sub(r"(--[a-zA-Z0-9_-]+)", lambda m: f'<span style="color:{P["indigo_dk"]};">{m.group(1)}</span>', esc)

    for idx, sh in enumerate(strings):
        esc = esc.replace(f"__STR{idx}__", sh)
    return esc + comment_html


def _inline_svg_data_uri(uri: str, x: float, y: float, w: float, h: float, uid_prefix: str) -> str:
    b64 = uri.split(",", 1)[1]
    raw = base64.b64decode(b64).decode("utf-8")
    raw = re.sub(r"<\?xml[^>]*\?>", "", raw).strip()
    raw = re.sub(r'id="([^"]+)"', lambda m: f'id="{uid_prefix}_{m.group(1)}"', raw)
    raw = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{uid_prefix}_{m.group(1)})', raw)
    return re.sub(
        r"<svg([^>]*)>",
        lambda m: (
            f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" '
            + re.sub(r'\b(x|y|width|height)="[^"]*"', "", m.group(1)).strip()
            + ">"
        ),
        raw,
        count=1,
    )


def _poly_str(pts: Sequence[Tuple[float, float]]) -> str:
    return " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)


_SVG_ARROW_TYPES = frozenset(("none", "block", "classic", "open", "oval", "diamond"))


def _edge_marker_spec(c: ParsedCell, side: str) -> Optional[Tuple[str, str, float, bool]]:
    """Describe a supported arrow without silently replacing native style semantics."""
    kind = c.style.get(f"{side}Arrow", "block" if side == "end" else "none")
    if kind not in _SVG_ARROW_TYPES:
        raise ValueError(
            f"UNSUPPORTED_ARROW: {c.cid} {side}Arrow={kind!r}; toolkit_svg supports "
            + ", ".join(sorted(_SVG_ARROW_TYPES))
        )
    if kind == "none":
        return None
    if kind != "open" and c.style.get(f"{side}Fill", "1") == "0":
        raise ValueError(
            f"UNSUPPORTED_HOLLOW_ARROW: {c.cid} {side}Arrow={kind!r}, {side}Fill=0; "
            "toolkit_svg does not clip the shaft behind hollow closed markers. "
            "Use native draw.io export for this style."
        )
    size = round(float(c.style.get(f"{side}Size", "5.6")), 1)
    if not math.isfinite(size) or size <= 0:
        raise ValueError(f"INVALID_ARROW_SIZE: {c.cid} {side}Size must be positive and finite")
    color = c.style.get("strokeColor", PALETTE["stroke"])
    filled = kind != "open" and c.style.get(f"{side}Fill", "1") != "0"
    return kind, color, size, filled


def _svg_arrow_marker(marker_id: str, spec: Tuple[str, str, float, bool]) -> str:
    kind, color, size, filled = spec
    fill = color if filled else "none"
    paint = f'fill="{fill}" stroke="{color}" stroke-width="1" stroke-linejoin="round"'
    if kind == "oval":
        shape = f'<ellipse cx="4.5" cy="5" rx="4" ry="4" {paint}/>'
    else:
        paths = {
            "block": "M 0 1 L 9 5 L 0 9 z",
            "classic": "M 0 1 L 9 5 L 0 9 L 2.5 5 z",
            "open": "M 0 1 L 9 5 L 0 9",
            "diamond": "M 0 5 L 4.5 1 L 9 5 L 4.5 9 z",
        }
        shape = f'<path d="{paths[kind]}" {paint}/>'
    return (
        f'<marker id="{marker_id}" viewBox="0 0 10 10" refX="8.5" refY="5" '
        f'markerWidth="{size:.1f}" markerHeight="{size:.1f}" '
        f'orient="auto-start-reverse" overflow="visible">{shape}</marker>'
    )


def build_master_svg(drawio_path: Path) -> Tuple[int, int, Tuple[int, int, int, int], str]:
    pw, ph, cells, by_id = parse_drawio(drawio_path)
    edge_markers = set()
    for c in cells:
        if c.is_edge:
            for side in ("start", "end"):
                spec = _edge_marker_spec(c, side)
                if spec is not None:
                    edge_markers.add(spec)
    marker_ids = {spec: f"arr_{i}" for i, spec in enumerate(sorted(edge_markers))}
    defs = [_svg_arrow_marker(marker_id, spec) for spec, marker_id in marker_ids.items()]

    def render_vertex(c: ParsedCell) -> str:
        if c.style.get("extrudeBg") == "1":
            return ""
        sh = c.style.get("shape", "")
        if sh == "image" and "image" in c.style:
            uri_img = c.style["image"].strip()
            if uri_img.startswith("data:image/svg+xml"):
                return _inline_svg_data_uri(uri_img, c.abs_x, c.abs_y, c.w, c.h, c.cid)
            if uri_img.startswith("data:image/") and "," in uri_img:
                hdr_i, pay_i = uri_img.split(",", 1)
                norm_uri = uri_img if ";base64" in hdr_i.lower() else f"{hdr_i};base64,{pay_i}"
            else:
                norm_uri = _xml_escape_text(uri_img)
            par = "xMidYMid meet" if c.style.get("imageAspect", "1") != "0" else "none"
            a_role = (c.attrib.get("asset_role") or c.style.get("assetRole") or c.style.get("role", "")).strip()
            a_prov = (c.attrib.get("asset_provenance") or c.style.get("assetProvenance", "")).strip()
            meta_attrs = ""
            if a_role:
                meta_attrs += f' data-role="{_xml_escape_text(a_role)}"'
            if a_prov:
                meta_attrs += f' data-provenance="{_xml_escape_text(a_prov)}"'
            return (
                f'<image id="img_{c.cid}" x="{c.abs_x:g}" y="{c.abs_y:g}" '
                f'width="{c.w:g}" height="{c.h:g}" preserveAspectRatio="{par}"{meta_attrs} href="{norm_uri}"/>'
            )
        if sh == "curlyBracket":
            bdir = c.style.get("braceDir", "down")
            stroke = c.style.get("strokeColor", PALETTE["stroke"])
            sw = float(c.style.get("strokeWidth", "1.1"))
            return f'<path d="{_curly_brace_path(c.abs_x, c.abs_y, c.w, c.h, bdir)}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'

        fill = c.style.get("fillColor", "none")
        hatch = c.style.get("hatchKind", "")
        stroke = c.style.get("strokeColor", "none")
        sw = float(c.style.get("strokeWidth", "1.1"))
        dash_pat = c.style.get("dashPattern", "5 3").replace(" ", ",")
        dash_attr = f' stroke-dasharray="{dash_pat}"' if c.style.get("dashed") == "1" else ""
        parts: List[str] = []

        x, y, w, h = c.abs_x, c.abs_y, c.w, c.h
        tx, ty, tw, th = x, y, w, h

        if sh == "titledGroup":
            hh = min(float(c.style.get("headerHeight", "20")), h * 0.45)
            hfill = c.style.get("headerFillColor", PALETTE["amber_mid"])
            arc_pct = float(c.style.get("arcSize", "5"))
            rx = min(min(w, h) * (arc_pct / 100.0), 6.0) if c.style.get("rounded") == "1" else 0.0
            clip_id = f"clip_tg_{c.cid}"
            parts.append(
                f'<clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}"/></clipPath>'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="none"/>'
                f'<g clip-path="url(#{clip_id})">'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hh:.1f}" fill="{hfill}" stroke="none"/>'
                f'<line x1="{x:.1f}" y1="{y + hh:.1f}" x2="{x + w:.1f}" y2="{y + hh:.1f}" stroke="{stroke}" stroke-width="{max(0.8, sw - 0.15):.2f}" stroke-opacity="0.75"/>'
                f'</g>'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}"/>'
            )
            tx, ty, tw, th = x + 2.0, y, w - 4.0, hh

        elif sh == "cylinder3":
            cap = min(float(c.style.get("size", "10.5")), h * 0.28)
            ry, rx = cap / 2.0, w / 2.0
            cx, top_y, bot_y = x + rx, y + ry, y + h - ry
            top_fill = c.style.get("topFillColor", fill)
            body_d = (
                f"M {x:.1f} {top_y:.1f} L {x:.1f} {bot_y:.1f} "
                f"A {rx:.1f} {ry:.1f} 0 0 0 {x+w:.1f} {bot_y:.1f} "
                f"L {x+w:.1f} {top_y:.1f} Z"
            )
            parts.append(f'<path d="{body_d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>')
            parts.append(f'<ellipse cx="{cx:.1f}" cy="{top_y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{top_fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>')
            parts.append(f'<path d="M {x+2:.1f} {top_y+ry*0.9:.1f} A {max(1,rx-2):.1f} {max(1,ry*0.85):.1f} 0 0 0 {x+w-2:.1f} {top_y+ry*0.9:.1f}" fill="none" stroke="{stroke}" stroke-opacity="0.20" stroke-width="0.85"/>')
            ty, th = y + cap * 0.9, h - cap * 1.1

        elif sh == "trapezoid":
            tdir = c.style.get("trapezoidDir", c.style.get("trapDir", ""))
            if not tdir:
                tdir = {"south": "right", "north": "left", "west": "down", "east": "up"}.get(c.style.get("direction", "south"), "right")
            taper_s = c.style.get("trapezoidTaper")
            ins = float(c.style.get("size", "10"))
            if tdir in ("right", "left"):
                dy = max(0.0, min(0.45, float(taper_s))) * h if taper_s is not None else min(ins, h * 0.28)
                if tdir == "right":
                    pts = [(x, y), (x + w, y + dy), (x + w, y + h - dy), (x, y + h)]
                else:
                    pts = [(x, y + dy), (x + w, y), (x + w, y + h), (x, y + h - dy)]
                tx, tw = x + 3.0, max(1.0, w - 6.0)
            else:
                dx = max(0.0, min(0.45, float(taper_s))) * w if taper_s is not None else min(ins, w * 0.25)
                if tdir == "down":
                    pts = [(x, y), (x + w, y), (x + w - dx, y + h), (x + dx, y + h)]
                else:
                    pts = [(x + dx, y), (x + w - dx, y), (x + w, y + h), (x, y + h)]
                tx, tw = x + dx * 0.5, max(1.0, w - dx)
            parts.append(f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>')

        elif sh == "hexagon":
            ins = min(float(c.style.get("size", "11")), w * 0.28)
            pts = [
                (x + ins, y), (x + w - ins, y), (x + w, y + h / 2.0),
                (x + w - ins, y + h), (x + ins, y + h), (x, y + h / 2.0),
            ]
            parts.append(f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>')
            tx, tw = x + ins * 0.7, w - ins * 1.4

        elif "rhombus" in c.style:
            cx_r, cy_r = x + w / 2.0, y + h / 2.0
            if c.style.get("semanticKind") == "isometric_tier":
                rim = max(0.0, float(c.style.get("isoRim", "4.5")))
                if rim > 0.2:
                    left_bevel = [(x, cy_r), (cx_r, y + h), (cx_r, y + h + rim), (x, cy_r + rim)]
                    right_bevel = [(cx_r, y + h), (x + w, cy_r), (x + w, cy_r + rim), (cx_r, y + h + rim)]
                    lf = _blend_hex(fill, "#1F2937", 0.14) if fill != "none" else "none"
                    rf = _blend_hex(fill, "#1F2937", 0.25) if fill != "none" else "none"
                    parts.append(f'<polygon points="{_poly_str(left_bevel)}" fill="{lf}" stroke="{stroke}" stroke-width="{max(0.70, sw - 0.05):.2f}" stroke-linejoin="round"/>')
                    parts.append(f'<polygon points="{_poly_str(right_bevel)}" fill="{rf}" stroke="{stroke}" stroke-width="{max(0.70, sw - 0.05):.2f}" stroke-linejoin="round"/>')
            pts = [(cx_r, y), (x + w, cy_r), (cx_r, y + h), (x, cy_r)]
            parts.append(f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>')
            tx, tw = x + w * 0.14, w * 0.72

        elif sh == "parallelogram":
            is_iso = c.style.get("semanticKind") == "isometric_plane"
            sk = min(float(c.style.get("size", "10")), w * (0.42 if is_iso else 0.25))
            if is_iso:
                rim = max(0.0, float(c.style.get("isoRim", "2.2")))
                if rim > 0.2:
                    front_rim = [(x, y + h), (x + w - sk, y + h), (x + w - sk, y + h + rim), (x, y + h + rim)]
                    right_rim = [(x + w - sk, y + h), (x + w, y), (x + w, y + rim), (x + w - sk, y + h + rim)]
                    ff = _blend_hex(fill, "#1F2937", 0.14) if fill != "none" else "none"
                    rf = _blend_hex(fill, "#1F2937", 0.24) if fill != "none" else "none"
                    parts.append(f'<polygon points="{_poly_str(front_rim)}" fill="{ff}" stroke="{stroke}" stroke-width="{max(0.65, sw - 0.10):.2f}" stroke-linejoin="round"/>')
                    parts.append(f'<polygon points="{_poly_str(right_rim)}" fill="{rf}" stroke="{stroke}" stroke-width="{max(0.65, sw - 0.10):.2f}" stroke-linejoin="round"/>')
            pts = [(x + sk, y), (x + w, y), (x + w - sk, y + h), (x, y + h)]
            parts.append(f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>')
            tx, tw = x + sk * 0.65, max(1.0, w - sk * 1.3)

        elif sh == "cube":
            d = min(float(c.style.get("size", "8.5")), min(w, h) * 0.28)
            front = [(x, y + d), (x + w - d, y + d), (x + w - d, y + h), (x, y + h)]
            top_f = [(x, y + d), (x + d, y), (x + w, y), (x + w - d, y + d)]
            right_f = [(x + w - d, y + d), (x + w, y), (x + w, y + h - d), (x + w - d, y + h)]
            parts.append(f'<polygon points="{_poly_str(front)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            parts.append(f'<polygon points="{_poly_str(top_f)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            parts.append(f'<polygon points="{_poly_str(top_f)}" fill="#000000" fill-opacity="0.04" stroke="none"/>')
            parts.append(f'<polygon points="{_poly_str(right_f)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            parts.append(f'<polygon points="{_poly_str(right_f)}" fill="#000000" fill-opacity="0.10" stroke="none"/>')
            tx, ty, tw, th = x, y + d, w - d, h - d

        elif sh == "note":
            fl = min(float(c.style.get("size", "10")), min(w, h) * 0.3)
            body = [(x, y), (x + w - fl, y), (x + w, y + fl), (x + w, y + h), (x, y + h)]
            ear = [(x + w - fl, y), (x + w - fl, y + fl), (x + w, y + fl)]
            parts.append(f'<polygon points="{_poly_str(body)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}" stroke-linejoin="round"/>')
            parts.append(f'<polygon points="{_poly_str(ear)}" fill="#000000" fill-opacity="0.07" stroke="{stroke}" stroke-width="{max(0.85, sw - 0.15):.2f}" stroke-linejoin="round"/>')
            tx, tw = x + 2, w - 4

        elif sh == "borderlessZone":
            arc_pct = float(c.style.get("arcSize", "8"))
            rx = min(min(w, h) * (arc_pct / 100.0), 10.0) if c.style.get("rounded", "1") == "1" else 0.0
            abar = c.style.get("accentBar", "top")
            acol = c.style.get("accentColor", PALETTE["blue"])
            athick = float(c.style.get("accentThickness", "2.6"))
            clip_id = f"clip_bz_{c.cid}"
            parts.append(f'<clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}"/></clipPath>')
            if fill != "none":
                parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="none"/>')
            if abar == "top" and athick > 0:
                parts.append(
                    f'<g clip-path="url(#{clip_id})">'
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{athick:.1f}" fill="{acol}" stroke="none"/>'
                    f'</g>'
                )
            elif abar == "left" and athick > 0:
                parts.append(
                    f'<g clip-path="url(#{clip_id})">'
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{athick:.1f}" height="{h:.1f}" fill="{acol}" stroke="none"/>'
                    f'</g>'
                )
            tx, ty, tw, th = x + 3.0, y + 2.0, max(1.0, w - 6.0), min(h, 24.0)

        elif sh == "accentCallout":
            ac = c.style.get("accentColor", PALETTE["blue"])
            bw = float(c.style.get("barWidth", "3.0"))
            if fill != "none":
                parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="3.0" ry="3.0" fill="{fill}" stroke="none"/>')
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{h:.1f}" rx="1.5" ry="1.5" fill="{ac}" stroke="none"/>')
            tx, tw = x + bw + 3.0, max(1.0, w - bw - 4.0)

        elif sh == "splitStage":
            arc_pct = float(c.style.get("arcSize", "12"))
            rx = min(min(w, h) * (arc_pct / 100.0), 14.0) if c.style.get("rounded", "1") == "1" else 0.0
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                f'rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw:.2f}"{dash_attr}/>'
            )
            tx, ty, tw, th = x + 3.0, y + 3.0, max(1.0, w - 6.0), max(1.0, h - 6.0)

        elif sh in ("mxgraph.arrows2.arrow", "mxgraph.arrows2.twoWayArrow"):
            adir = c.style.get("arrowDir", "")
            if not adir:
                adir = {"east": "right", "west": "left", "south": "down", "north": "up"}.get(
                    c.style.get("direction", "east"), "right"
                )
            sr = max(0.18, min(0.82, float(c.style.get("shaftRatio", "0.45"))))
            hr = max(0.15, min(0.75, float(c.style.get("headRatio", "0.42"))))
            dbl = (sh == "mxgraph.arrows2.twoWayArrow")
            if adir in ("right", "left"):
                head = min(w * hr * (0.72 if dbl else 1.0), w * (0.38 if dbl else 0.72), h * 0.75)
                sy0 = y + h * (1.0 - sr) / 2.0
                sy1 = y + h * (1.0 + sr) / 2.0
                ym = y + h / 2.0
                if dbl:
                    pts = [
                        (x, ym), (x + head, y), (x + head, sy0), (x + w - head, sy0),
                        (x + w - head, y), (x + w, ym), (x + w - head, y + h),
                        (x + w - head, sy1), (x + head, sy1), (x + head, y + h),
                    ]
                    tx, tw = x + head * 0.7, max(1.0, w - 1.4 * head)
                elif adir == "right":
                    pts = [
                        (x, sy0), (x + w - head, sy0), (x + w - head, y), (x + w, ym),
                        (x + w - head, y + h), (x + w - head, sy1), (x, sy1),
                    ]
                    tx, tw = x + 2.0, max(1.0, w - head * 0.65 - 2.0)
                else:
                    pts = [
                        (x, ym), (x + head, y), (x + head, sy0), (x + w, sy0),
                        (x + w, sy1), (x + head, sy1), (x + head, y + h),
                    ]
                    tx, tw = x + head * 0.65, max(1.0, w - head * 0.65 - 2.0)
            else:
                head = min(h * hr * (0.72 if dbl else 1.0), h * (0.38 if dbl else 0.72), w * 0.75)
                sx0 = x + w * (1.0 - sr) / 2.0
                sx1 = x + w * (1.0 + sr) / 2.0
                xm = x + w / 2.0
                if dbl:
                    pts = [
                        (xm, y), (x + w, y + head), (sx1, y + head), (sx1, y + h - head),
                        (x + w, y + h - head), (xm, y + h), (x, y + h - head),
                        (sx0, y + h - head), (sx0, y + head), (x, y + head),
                    ]
                    ty, th = y + head * 0.7, max(1.0, h - 1.4 * head)
                elif adir == "down":
                    pts = [
                        (sx0, y), (sx1, y), (sx1, y + h - head), (x + w, y + h - head),
                        (xm, y + h), (x, y + h - head), (sx0, y + h - head),
                    ]
                    ty, th = y + 2.0, max(1.0, h - head * 0.65 - 2.0)
                else:
                    pts = [
                        (xm, y), (x + w, y + head), (sx1, y + head), (sx1, y + h),
                        (sx0, y + h), (sx0, y + head), (x, y + head),
                    ]
                    ty, th = y + head * 0.65, max(1.0, h - head * 0.65 - 2.0)
            parts.append(
                f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>'
            )

        elif sh == "cloud":
            # Canonical Draw.io mxCloud cubic Bezier contour scaled to (x, y, w, h)
            def _cp(fx: float, fy: float) -> str:
                return f"{x + fx * w:.1f} {y + fy * h:.1f}"
            cloud_d = (
                f"M {_cp(0.25, 0.25)} "
                f"C {_cp(0.05, 0.25)} {_cp(0.00, 0.50)} {_cp(0.16, 0.55)} "
                f"C {_cp(0.00, 0.66)} {_cp(0.18, 0.90)} {_cp(0.31, 0.80)} "
                f"C {_cp(0.40, 1.00)} {_cp(0.70, 1.00)} {_cp(0.80, 0.80)} "
                f"C {_cp(1.00, 0.80)} {_cp(1.00, 0.60)} {_cp(0.875, 0.50)} "
                f"C {_cp(1.00, 0.30)} {_cp(0.80, 0.10)} {_cp(0.625, 0.20)} "
                f"C {_cp(0.50, 0.05)} {_cp(0.30, 0.05)} {_cp(0.25, 0.25)} Z"
            )
            parts.append(
                f'<path d="{cloud_d}" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>'
            )
            tx, ty, tw, th = x + w * 0.16, y + h * 0.20, w * 0.68, h * 0.62

        elif sh == "mxgraph.flowchart.multi-document":
            n_l = max(2, min(4, int(float(c.style.get("docLayers", "3")))))
            d_off = float(c.style.get("docOffset", "4.0"))
            dx_tot = d_off * (n_l - 1)
            fw = max(14.0, w - dx_tot)
            fh = max(14.0, h - dx_tot)
            bfill = c.style.get("backFillColor", PALETTE["white"])
            wave_h = min(7.0, fh * 0.18)

            def _doc_path(px: float, py: float, pw_i: float, ph_i: float) -> str:
                yb = py + ph_i - wave_h * 0.55
                return (
                    f"M {px:.1f} {py:.1f} L {px + pw_i:.1f} {py:.1f} L {px + pw_i:.1f} {yb:.1f} "
                    f"Q {px + pw_i * 0.75:.1f} {yb - wave_h:.1f} {px + pw_i * 0.50:.1f} {yb:.1f} "
                    f"Q {px + pw_i * 0.25:.1f} {yb + wave_h:.1f} {px:.1f} {yb:.1f} Z"
                )

            for k in range(n_l - 1, 0, -1):
                bx = x + k * d_off
                by = y + (n_l - 1 - k) * d_off
                parts.append(
                    f'<path d="{_doc_path(bx, by, fw, fh)}" fill="{bfill}" stroke="{stroke}" '
                    f'stroke-width="{max(0.9, sw - 0.15):.2f}" stroke-linejoin="round"/>'
                )
            parts.append(
                f'<path d="{_doc_path(x, y + dx_tot, fw, fh)}" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>'
            )
            tx, ty, tw, th = x + 2.0, y + dx_tot + 2.0, max(1.0, fw - 4.0), max(1.0, fh - wave_h - 3.0)

        elif sh == "step":
            tip = min(float(c.style.get("size", "10.0")), w * 0.35, h * 0.5)
            is_first = c.style.get("chevronFirst") == "1"
            if is_first:
                pts = [(x, y), (x + w - tip, y), (x + w, y + h / 2.0), (x + w - tip, y + h), (x, y + h)]
                tx, tw = x + 3.0, max(1.0, w - tip * 0.9 - 4.0)
            else:
                pts = [
                    (x, y), (x + w - tip, y), (x + w, y + h / 2.0),
                    (x + w - tip, y + h), (x, y + h), (x + tip, y + h / 2.0),
                ]
                tx, tw = x + tip * 0.85, max(1.0, w - tip * 1.65)
            parts.append(
                f'<polygon points="{_poly_str(pts)}" fill="{fill}" stroke="{stroke}" '
                f'stroke-width="{sw:.2f}" stroke-linejoin="round"{dash_attr}/>'
            )

        elif sh == "splitRect":
            arc_pct = float(c.style.get("arcSize", "14"))
            rx = min(min(w, h) * (arc_pct / 100.0), 10.0) if c.style.get("rounded", "1") == "1" else 0.0
            fl = c.style.get("fillLeft", PALETTE["blue_mid"])
            fr = c.style.get("fillRight", PALETTE["amber_mid"])
            clip_id = f"clip_sr_{c.cid}"
            div_line = (
                f'<line x1="{x + w/2.0:.1f}" y1="{y:.1f}" x2="{x + w/2.0:.1f}" y2="{y + h:.1f}" '
                f'stroke="{stroke}" stroke-opacity="0.35" stroke-width="0.85"/>'
                if c.style.get("splitDivider") == "1"
                else ""
            )
            parts.append(
                f'<clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}"/></clipPath>'
                f'<g clip-path="url(#{clip_id})">'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w/2.0:.1f}" height="{h:.1f}" fill="{fl}" stroke="none"/>'
                f'<rect x="{x + w/2.0:.1f}" y="{y:.1f}" width="{w/2.0 + 0.5:.1f}" height="{h:.1f}" fill="{fr}" stroke="none"/>'
                f'{div_line}'
                f'</g>'
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>'
            )

        elif sh == "doubleCircle":
            cx, cy = x + w / 2.0, y + h / 2.0
            rx_o, ry_o = w / 2.0, h / 2.0
            ins = min(3.4, min(rx_o, ry_o) * 0.22)
            parts.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx_o:.1f}" ry="{ry_o:.1f}" fill="{PALETTE["white"]}" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>')
            parts.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{max(1.0, rx_o - ins):.1f}" ry="{max(1.0, ry_o - ins):.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{max(0.85, sw - 0.15):.2f}"/>')

        elif sh == "zoomWedge":
            pts_raw = c.style.get("zoomPts", "")
            zpts: List[Tuple[float, float]] = []
            for tok in pts_raw.split(","):
                if ":" in tok:
                    px_s, py_s = tok.split(":", 1)
                    zpts.append((float(px_s), float(py_s)))
            if len(zpts) == 4:
                zstyle = c.style.get("zoomStyle", "trapezoid")
                fop = float(c.style.get("fillOpacity", "0.48"))
                if zstyle != "dashed_rays" and fill != "none":
                    parts.append(
                        f'<polygon points="{_poly_str(zpts)}" fill="{fill}" fill-opacity="{fop:.2f}" stroke="none"/>'
                    )
                # Two outer projection rays: (p0 -> p3) and (p1 -> p2)
                parts.append(
                    f'<line x1="{zpts[0][0]:.1f}" y1="{zpts[0][1]:.1f}" x2="{zpts[3][0]:.1f}" y2="{zpts[3][1]:.1f}" '
                    f'stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>'
                )
                parts.append(
                    f'<line x1="{zpts[1][0]:.1f}" y1="{zpts[1][1]:.1f}" x2="{zpts[2][0]:.1f}" y2="{zpts[2][1]:.1f}" '
                    f'stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>'
                )
            return "\n".join(parts)

        elif sh == "codeSnippet":
            P = PALETTE
            arc_pct = float(c.style.get("arcSize", "5"))
            rx = min(min(w, h) * (arc_pct / 100.0), 6.0)
            hdr_h = float(c.style.get("codeHeaderH", "0"))
            ctitle = c.style.get("codeTitle", "")
            ctitle_sz = float(c.style.get("codeTitleSize", "9.0"))
            clang = c.style.get("codeLang", "sql")
            cacc = c.style.get("codeAccent", P["blue_dk"])
            cacc_bg = c.style.get("codeAccentBg", P["blue_mid"])
            chl_fill = c.style.get("codeHighlightFill", P["blue_lt"])
            show_ln = c.style.get("codeLineNums") == "1"
            hl_set = {int(v) for v in c.style.get("codeHighlight", "").split(",") if v.strip().isdigit()}
            fs = float(c.style.get("fontSize", "8.6"))
            code_lines = re.split(r"<br\s*/?>|\n", c.value or "", flags=re.IGNORECASE)
            n_ln = max(1, len(code_lines))

            clip_id = f"clip_cs_{c.cid}"
            parts.append(f'<clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}"/></clipPath>')
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="{fill}" stroke="none"/>')
            parts.append(f'<g clip-path="url(#{clip_id})">')
            if hdr_h > 0 and ctitle:
                parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hdr_h:.1f}" fill="{cacc_bg}" stroke="none"/>')
                parts.append(f'<line x1="{x:.1f}" y1="{y + hdr_h:.1f}" x2="{x + w:.1f}" y2="{y + hdr_h:.1f}" stroke="{stroke}" stroke-width="0.85"/>')
                parts.append(
                    f'<text x="{x + 7.0:.1f}" y="{y + hdr_h/2.0 + ctitle_sz * 0.34:.1f}" text-anchor="start" '
                    f'font-family="Helvetica,Arial,sans-serif" font-size="{ctitle_sz:.1f}" font-weight="700" fill="{cacc}">{ctitle}</text>'
                )
            body_y0 = y + hdr_h + 4.0
            body_h = max(12.0, h - hdr_h - 8.0)
            lh = body_h / n_ln
            for li in hl_set:
                if 0 <= li < n_ln:
                    hy = body_y0 + li * lh
                    parts.append(f'<rect x="{x + 1.0:.1f}" y="{hy:.1f}" width="{w - 2.0:.1f}" height="{lh:.1f}" fill="{chl_fill}" stroke="none"/>')
                    parts.append(f'<rect x="{x + 1.0:.1f}" y="{hy:.1f}" width="2.6" height="{lh:.1f}" fill="{cacc}" stroke="none"/>')
            parts.append('</g>')
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}"/>')

            # Render crisp monospace lines via foreignObject (100% vector text in Chrome PDF)
            rows_html: List[str] = []
            for li, raw_ln in enumerate(code_lines):
                num_span = f'<span style="display:inline-block;width:14px;color:{P["ink_mut"]};user-select:none;">{li + 1}</span>' if show_ln else ""
                hi_html = _syntax_highlight_html(raw_ln, clang)
                rows_html.append(
                    f'<div style="height:{lh:.2f}px;line-height:{lh:.2f}px;white-space:pre;overflow:hidden;">'
                    f'{num_span}{hi_html}</div>'
                )
            parts.append(
                f'<foreignObject x="{x + 6.0:.1f}" y="{body_y0:.1f}" width="{max(10.0, w - 10.0):.1f}" height="{body_h + 2.0:.1f}">'
                f'<div xmlns="http://www.w3.org/1999/xhtml" '
                f'style="width:100%;height:100%;font-family:Menlo,Consolas,\'Courier New\',monospace;'
                f'font-size:{fs:.1f}px;color:{P["ink"]};">{"".join(rows_html)}</div></foreignObject>'
            )
            return "\n".join(parts)

        elif "ellipse" in c.style:
            cx, cy = x + w / 2.0, y + h / 2.0
            rx_e, ry_e = w / 2.0, h / 2.0
            parts.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx_e:.1f}" ry="{ry_e:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>')
            if c.style.get("semanticKind") == "sine_pe_node":
                r_min = min(rx_e, ry_e)
                amp = r_min * 0.58
                span = r_min * 0.64
                wave_d = (
                    f"M {cx - span:.2f} {cy:.2f} "
                    f"C {cx - span * 0.68:.2f} {cy - amp:.2f}, {cx - span * 0.32:.2f} {cy - amp:.2f}, {cx:.2f} {cy:.2f} "
                    f"C {cx + span * 0.32:.2f} {cy + amp:.2f}, {cx + span * 0.68:.2f} {cy + amp:.2f}, {cx + span:.2f} {cy:.2f}"
                )
                parts.append(
                    f'<path d="{wave_d}" fill="none" stroke="{stroke}" '
                    f'stroke-width="{max(1.05, sw * 1.15):.2f}" stroke-linecap="round"/>'
                )
                return "\n".join(parts)

        elif c.style.get("semanticKind") == "tensor_volume":
            vdx = float(c.style.get("volDx", "5"))
            vdy = float(c.style.get("volDy", "-4"))
            top_fill_v = _blend_hex(fill, "#FFFFFF", 0.36) if fill != "none" else "none"
            side_fill_v = _blend_hex(fill, "#1F2937", 0.12) if fill != "none" else "none"
            if abs(vdy) > 0.1 or abs(vdx) > 0.1:
                if vdy <= 0.0:
                    top_pts = [(x, y), (x + vdx, y + vdy), (x + w + vdx, y + vdy), (x + w, y)]
                else:
                    top_pts = [(x, y + h), (x + vdx, y + h + vdy), (x + w + vdx, y + h + vdy), (x + w, y + h)]
                parts.append(
                    f'<polygon points="{_poly_str(top_pts)}" fill="{top_fill_v}" stroke="{stroke}" '
                    f'stroke-width="{max(0.70, sw - 0.05):.2f}" stroke-linejoin="miter"/>'
                )
                if vdx >= 0.0:
                    side_pts = [(x + w, y), (x + w + vdx, y + vdy), (x + w + vdx, y + h + vdy), (x + w, y + h)]
                else:
                    side_pts = [(x, y), (x + vdx, y + vdy), (x + vdx, y + h + vdy), (x, y + h)]
                parts.append(
                    f'<polygon points="{_poly_str(side_pts)}" fill="{side_fill_v}" stroke="{stroke}" '
                    f'stroke-width="{max(0.70, sw - 0.05):.2f}" stroke-linejoin="miter"/>'
                )
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>'
            )

        elif fill != "none" or stroke != "none":
            arc_pct = float(c.style.get("arcSize", "0"))
            rx = min(min(w, h) * (arc_pct / 100.0), 14.0) if c.style.get("rounded") == "1" else 0.0
            bg_fill = PALETTE["slate_lt"] if hatch == "slate" else (PALETTE["red_lt"] if hatch == "red" else (PALETTE["coral_lt"] if hatch == "coral" else fill))
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                f'rx="{rx:.1f}" ry="{rx:.1f}" fill="{bg_fill}" stroke="{"none" if hatch else stroke}" '
                f'stroke-width="{sw:.2f}"{"" if hatch else dash_attr}/>'
            )
            if hatch in ("slate", "red", "coral"):
                clip_id = f"clip_{c.cid}"
                h_col = {"slate": "#CBD2DA", "red": "#DFC0C0", "coral": "#DEC0B6"}[hatch]
                h_sw, step = 1.35, 9.0
                lines = []
                pos = -h
                while pos <= w + h:
                    lines.append(
                        f'<line x1="{x + pos:.1f}" y1="{y + h:.1f}" '
                        f'x2="{x + pos + h:.1f}" y2="{y:.1f}" stroke="{h_col}" stroke-width="{h_sw}"/>'
                    )
                    pos += step
                parts.append(
                    f'<clipPath id="{clip_id}"><rect x="{x:.1f}" y="{y:.1f}" '
                    f'width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" ry="{rx:.1f}"/></clipPath>'
                    f'<g clip-path="url(#{clip_id})">{"".join(lines)}</g>'
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
                    f'rx="{rx:.1f}" ry="{rx:.1f}" fill="none" stroke="{stroke}" stroke-width="{sw:.2f}"{dash_attr}/>'
                )

        if c.value:
            # Native side spacing takes precedence, including explicit zero. Legacy
            # custom padding remains a fallback; mirrored values are not summed.
            lpad_extra = float(c.style.get("spacingLeft", c.style.get("textLeftPad", "0")))
            rpad_extra = float(c.style.get("spacingRight", c.style.get("textRightPad", "0")))
            tpad_extra = float(c.style.get("spacingTop", c.style.get("textTopPad", "0")))
            bpad_extra = float(c.style.get("spacingBottom", c.style.get("textBottomPad", "0")))
            if lpad_extra > 0:
                tx += lpad_extra
                tw = max(1.0, tw - lpad_extra)
            if rpad_extra > 0:
                tw = max(1.0, tw - rpad_extra)
            if tpad_extra > 0:
                ty += tpad_extra
                th = max(1.0, th - tpad_extra)
            if bpad_extra > 0:
                th = max(1.0, th - bpad_extra)
            fc = c.style.get("fontColor", PALETTE["ink"])
            fs = float(c.style.get("fontSize", "9.5"))
            fst = int(c.style.get("fontStyle", "0"))
            fw = "700" if (fst & 1) else "400"
            fi = "italic" if (fst & 2) else "normal"
            align = c.style.get("align", "center")
            valign = c.style.get("verticalAlign", "middle")
            ff_raw = c.style.get("fontFamily", "").strip()
            if not ff_raw or ff_raw.lower() in ("helvetica", "helvetica neue", "arial", "sans-serif"):
                ff_css = FONT_STACK
            elif ff_raw.lower() in ("courier new", "courier", "menlo", "consolas", "monospace"):
                ff_css = f"'{ff_raw}', Menlo, Consolas, 'Courier New', monospace"
            else:
                ff_css = f"'{ff_raw}', {FONT_STACK}"

            if c.style.get("horizontal") == "0":
                # Pure-SVG rotated -90 deg text (zero foreignObject rasterization in Chrome PDF!)
                rcx = tx + tw * 0.5
                if valign == "bottom":
                    rcy, r_anc = ty + th, "start"
                elif valign == "top":
                    rcy, r_anc = ty, "end"
                else:
                    rcy, r_anc = ty + th * 0.5, "middle"
                svg_txt = _html_to_svg_tspans(c.value)
                parts.append(
                    f'<text x="{rcx:.1f}" y="{rcy:.1f}" transform="rotate(-90 {rcx:.1f} {rcy:.1f})" '
                    f'text-anchor="{r_anc}" dominant-baseline="central" '
                    f'font-family="{ff_css}" font-size="{fs:.1f}" font-weight="{fw}" font-style="{fi}" '
                    f'fill="{fc}">{svg_txt}</text>'
                )
            else:
                just = {"left": "flex-start", "right": "flex-end"}.get(align, "center")
                aitem = {"top": "flex-start", "bottom": "flex-end"}.get(valign, "center")
                # Preserve the renderer's existing base inset (1px vertical, spacing
                # horizontal). Side insets above are additional and applied only once.
                sp = float(c.style.get("spacing", "2"))
                parts.append(
                    f'<foreignObject x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="{th:.1f}">'
                    f'<div xmlns="http://www.w3.org/1999/xhtml" '
                    f'style="width:100%;height:100%;box-sizing:border-box;display:flex;'
                    f'align-items:{aitem};justify-content:{just};text-align:{align};'
                    f'padding:1px {sp:.0f}px;font-family:{ff_css};font-size:{fs:.1f}px;'
                    f'font-weight:{fw};font-style:{fi};color:{fc};line-height:1.18;overflow:hidden;">'
                    f'<div style="width:100%;">{c.value}</div></div></foreignObject>'
                )
        return "\n".join(parts)

    edge_label_boxes: List[Tuple[float, float, float, float]] = []

    def render_edge(c: ParsedCell) -> str:
        pts = compute_edge_polyline(c, by_id)
        is_curved = c.style.get("curved") == "1"
        is_rounded = c.style.get("rounded", "1") != "0"
        bulge = float(c.style.get("curveBulge", "18.0"))
        arc_sag = float(c.style["arcSagitta"]) if "arcSagitta" in c.style else None
        path_d, samples = _build_edge_path_and_samples(
            pts, curved=is_curved, rounded=is_rounded, curve_bulge=bulge,
            samples_per_seg=12, arc_sagitta=arc_sag,
        )
        col = c.style.get("strokeColor", PALETTE["stroke"])
        sw = float(c.style.get("strokeWidth", "1.35"))
        dash_pat = c.style.get("dashPattern", "5 3").replace(" ", ",")
        dash_attr = f' stroke-dasharray="{dash_pat}"' if c.style.get("dashed") == "1" else ""
        end_spec = _edge_marker_spec(c, "end")
        start_spec = _edge_marker_spec(c, "start")
        end_m = f' marker-end="url(#{marker_ids[end_spec]})"' if end_spec is not None else ""
        start_m = f' marker-start="url(#{marker_ids[start_spec]})"' if start_spec is not None else ""
        e_sem_svg = _extract_edge_semantics(c)
        sem_attr = f' data-edge-semantics="{_xml_escape_text(e_sem_svg)}"' if e_sem_svg else ""
        svg_parts = [
            f'<path d="{path_d}" fill="none" stroke="{col}" '
            f'stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round"'
            f'{dash_attr}{start_m}{end_m}{sem_attr}/>'
        ]
        if c.value:
            lpos = float(c.style.get("labelPos", "0.5"))
            ox_l = float(c.style.get("labelOffX", "0.0"))
            oy_l = float(c.style.get("labelOffY", "-9.0"))
            lx, ly = _point_at_arc_fraction(samples, lpos)
            lx += ox_l
            ly += oy_l
            fs = float(c.style.get("fontSize", "8.8"))
            fc = c.style.get("fontColor", PALETTE["ink"])
            fst = int(c.style.get("fontStyle", "0"))
            fw = "700" if (fst & 1) else "400"
            fi = "italic" if (fst & 2) else "normal"
            lbg = c.style.get("labelBackgroundColor", "none")
            est_w, est_h, _, _, _ = estimate_html_text_metrics(c.value, fs)
            lw = max(28.0, est_w + 10.0)
            lh = max(14.0, est_h + 4.0)
            bx0, by0 = lx - lw / 2.0, ly - lh / 2.0
            edge_label_boxes.append((bx0, by0, bx0 + lw, by0 + lh))
            if lbg and lbg != "none":
                svg_parts.append(
                    f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{lw:.1f}" height="{lh:.1f}" '
                    f'rx="3.0" ry="3.0" fill="{lbg}" fill-opacity="1.0" stroke="none"/>'
                )
            svg_parts.append(
                f'<foreignObject x="{bx0:.1f}" y="{by0:.1f}" width="{lw:.1f}" height="{lh:.1f}">'
                f'<div xmlns="http://www.w3.org/1999/xhtml" '
                f'style="width:100%;height:100%;box-sizing:border-box;display:flex;'
                f'align-items:center;justify-content:center;text-align:center;'
                f'padding:0 2px;font-family:{FONT_STACK};font-size:{fs:.1f}px;'
                f'font-weight:{fw};font-style:{fi};color:{fc};line-height:1.14;overflow:hidden;">'
                f'<div style="width:100%;">{c.value}</div></div></foreignObject>'
            )
        return "\n".join(svg_parts)

    elems: List[str] = []
    # Layer 0: Zones, split stages, stacked containers, titled groups & dividers (in XML order!)
    for c in cells:
        if c.is_vertex and c.style.get("role") == "zone":
            elems.append(render_vertex(c))
    for c in cells:
        if c.is_edge and c.style.get("role") == "divider":
            elems.append(render_edge(c))
    # Layer 1: Regular vertices, pictorial tiles, nested data structures & subcaptions
    for c in cells:
        if c.is_vertex and c.style.get("role") not in ("badge", "zone") and c.style.get("overlay") != "1":
            elems.append(render_vertex(c))
    # Layer 1.5: Bridge banners (straddle Layer 0/1 borders while letting Layer 2 arrows land crisply on top!)
    for c in cells:
        if c.is_vertex and c.style.get("semanticKind") == "bridge_banner":
            elems.append(render_vertex(c))
    # Layer 2: Flow arrows, curved feedback arcs, callout leader arrows & undirected polylines (0 duplication!)
    for c in cells:
        if c.is_edge and c.style.get("role") != "divider":
            elems.append(render_edge(c))
    # Layer 3: Step badges & non-bridge overlays on top
    for c in cells:
        if (
            c.is_vertex
            and (c.style.get("role") == "badge" or c.style.get("overlay") == "1")
            and c.style.get("semanticKind") != "bridge_banner"
        ):
            elems.append(render_vertex(c))

    xs, ys, x2s, y2s = [], [], [], []
    for c in cells:
        if c.is_vertex:
            xs.append(c.abs_x); ys.append(c.abs_y)
            x2s.append(c.abs_x + c.w); y2s.append(c.abs_y + c.h)
        elif c.is_edge:
            raw_pts = compute_edge_polyline(c, by_id)
            if c.style.get("curved") == "1":
                arc_sag = float(c.style["arcSagitta"]) if "arcSagitta" in c.style else None
                _, e_pts = _build_edge_path_and_samples(
                    raw_pts, curved=True, rounded=False,
                    curve_bulge=float(c.style.get("curveBulge", "18.0")),
                    samples_per_seg=10, arc_sagitta=arc_sag,
                )
            else:
                e_pts = raw_pts
            for px, py in e_pts:
                xs.append(px); ys.append(py); x2s.append(px); y2s.append(py)
    for bx0, by0, bx1, by1 in edge_label_boxes:
        xs.append(bx0); ys.append(by0); x2s.append(bx1); y2s.append(by1)
    pad = 4
    vx = max(0, int(math.floor(min(xs))) - pad) if xs else 0
    vy = max(0, int(math.floor(min(ys))) - pad) if ys else 0
    vx2 = min(pw, int(math.ceil(max(x2s))) + pad) if x2s else pw
    vy2 = min(ph, int(math.ceil(max(y2s))) + pad) if y2s else ph

    sub_css = (
        "sub,sup{font-size:72%;line-height:0;position:relative;vertical-align:baseline;}"
        "sup{top:-0.36em;}sub{bottom:-0.20em;}"
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}" height="{ph}" '
        f'viewBox="0 0 {pw} {ph}" style="display:block;background:#FFFFFF;">\n'
        f'  <defs><style>{sub_css}</style>{"".join(defs)}</defs>\n'
        f'  <rect x="0" y="0" width="{pw}" height="{ph}" fill="#FFFFFF"/>\n'
        f'  {"".join(elems)}\n'
        f'</svg>'
    )
    return pw, ph, (vx, vy, max(1, vx2 - vx), max(1, vy2 - vy)), svg


def export_drawio(
    drawio_path: Path,
    png_path: Optional[Path] = None,
    pdf_path: Optional[Path] = None,
    tight_crop_pdf: bool = True,
    verify_pdf_pure_vector: Optional[bool] = None,
    strict_quality: bool = False,
    figure_genre: str = "systems_arch",
    *,
    asset_policy: str = _DEFAULT_ASSET_POLICY,
    strict_pure_vector: Optional[bool] = None,
    complexity: str = "flagship",
    genre: Optional[str] = None,
) -> Dict[str, object]:
    """Export through toolkit SVG; report heuristic warnings, not publication-quality approval.

    With strict_quality, any triggered *_warning blocks export before browser discovery
    or output writes. Density auditing and human visual review are separate steps.
    """
    drawio_path = Path(drawio_path)
    eff_strict_vec = True if (strict_pure_vector is True or verify_pdf_pure_vector is True) else strict_pure_vector
    eff_policy = _resolve_xml_asset_policy(drawio_path, asset_policy, eff_strict_vec)

    val_rep = validate_drawio(drawio_path, asset_policy=eff_policy, return_report=True)
    assert isinstance(val_rep, dict)
    issues = val_rep["issues"]
    if issues:
        raise AssertionError(f"{drawio_path.name} failed validation:\n  - " + "\n  - ".join(issues))

    if (
        figure_genre == "systems_arch"
        and genre is None
        and complexity == "flagship"
        and eff_policy == "hybrid_publication"
    ):
        quality = audit_academic_quality(drawio_path)
    else:
        aq_kwargs: Dict[str, Any] = {"figure_genre": figure_genre}
        if genre is not None:
            aq_kwargs["genre"] = genre
        if complexity != "flagship":
            aq_kwargs["complexity"] = complexity
        if eff_policy != "hybrid_publication":
            aq_kwargs["asset_policy"] = eff_policy
        quality = audit_academic_quality(drawio_path, **aq_kwargs)

    quality_warnings = sorted(k for k, value in quality.items() if k.endswith("_warning") and value)
    if strict_quality and quality_warnings:
        raise ValueError(
            f"{drawio_path.name}: strict_quality blocked export; heuristic warnings require review: "
            + ", ".join(quality_warnings)
        )
    pw, ph, (vx, vy, cw, ch), svg_str = build_master_svg(drawio_path)
    info: Dict[str, object] = {
        "width": pw,
        "height": ph,
        "crop": (vx, vy, cw, ch),
        "asset_policy": eff_policy,
        "editable_granularity": val_rep["editable_granularity"],
        "raster_asset_count": val_rep["raster_asset_count"],
        "asset_warnings": val_rep["warnings"],
        "academic_quality": quality,
        "quality_warnings": quality_warnings,
        "quality_status": "warnings_require_review" if quality_warnings else "no_heuristic_warnings",
        "renderer": "toolkit_svg",
        "density_audit": "not_run",
        "visual_review": "not_run",
        "shape_diversity": (
            audit_shape_diversity(drawio_path)
            if figure_genre == "systems_arch"
            else audit_shape_diversity(drawio_path, figure_genre=figure_genre)
        ),
    }
    chrome = find_chrome_binary() if png_path is not None or pdf_path is not None else None

    sub_css = "sub,sup{font-size:72%;line-height:0;position:relative;vertical-align:baseline;}sup{top:-0.36em;}sub{bottom:-0.20em;}"

    if png_path is not None:
        png_path.parent.mkdir(parents=True, exist_ok=True)
        html = (
            f"<!DOCTYPE html><html><head><meta charset='utf-8'/>"
            f"<style>html,body{{margin:0;padding:0;width:{pw}px;height:{ph}px;background:#FFFFFF;overflow:hidden;}}{sub_css}</style>"
            f"</head><body>{svg_str}</body></html>"
        )
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
            tf.write(html)
            tmp_html = Path(tf.name)
        try:
            subprocess.run(
                [
                    chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--force-device-scale-factor=2", f"--window-size={pw},{ph}",
                    f"--screenshot={png_path}", tmp_html.as_uri(),
                ],
                check=True, capture_output=True, text=True,
            )
            info["png_bytes"] = png_path.stat().st_size
        finally:
            tmp_html.unlink(missing_ok=True)

    if pdf_path is not None:
        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        tw, th = (cw, ch) if tight_crop_pdf else (pw, ph)
        vb = f"{vx} {vy} {cw} {ch}" if tight_crop_pdf else f"0 0 {pw} {ph}"
        svg_pdf = re.sub(
            r"<svg[^>]*>",
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}px" height="{th}px" '
            f'viewBox="{vb}" style="display:block;background:#FFFFFF;">',
            svg_str, count=1,
        )
        pdf_html = (
            f"<!DOCTYPE html><html><head><meta charset='utf-8'/>"
            f"<style>@page{{size:{tw}px {th}px;margin:0;}}"
            f"*,html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}"
            f"html,body{{margin:0;padding:0;width:{tw}px;height:{th}px;background:#FFFFFF;overflow:hidden;}}{sub_css}</style>"
            f"</head><body>{svg_pdf}</body></html>"
        )
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tfp:
            tfp.write(pdf_html)
            tmp_pdf_html = Path(tfp.name)
        try:
            subprocess.run(
                [
                    chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", tmp_pdf_html.as_uri(),
                ],
                check=True, capture_output=True, text=True,
            )
        finally:
            tmp_pdf_html.unlink(missing_ok=True)

        raw = pdf_path.read_bytes()
        assert raw.startswith(b"%PDF-"), f"{pdf_path.name}: invalid PDF header"
        info["pdf_bytes"] = len(raw)

        if verify_pdf_pure_vector is not False:
            import fitz
            doc = fitz.open(str(pdf_path))
            try:
                assert len(doc) == 1, f"{pdf_path.name}: expected 1 page, got {len(doc)}"
                pg = doc[0]
                n_img = len(pg.get_images())
                raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))
                n_drawings = len(pg.get_drawings())
                n_fonts = len(pg.get_fonts())
                if eff_policy == "vector_only":
                    assert n_img == 0 and raw_img == 0, (
                        f"{pdf_path.name}: raster image detected under asset_policy='vector_only' "
                        f"(fitz={n_img}, raw /Image={raw_img})!"
                    )
                else:
                    if val_rep["raster_asset_count"] > 0 or n_img > 0 or raw_img > 0:
                        info["editable_granularity"] = "object_level_hybrid"
                    else:
                        info["editable_granularity"] = "full_vector_paths"
                info["pdf_rect_pt"] = (round(pg.rect.width, 1), round(pg.rect.height, 1))
                info["pdf_drawings"] = n_drawings
                info["pdf_fonts"] = n_fonts
                info["pdf_images"] = n_img
                info["raw_image_xobjects"] = raw_img
            finally:
                doc.close()

    return info


def build_icon_gallery_diagram() -> DrawioBuilder:
    """Build a crisp, categorized visual gallery of all Morandi duotone SVG icons (v10)."""
    P = PALETTE
    cols = 6
    cell_w, cell_h = 176, 54
    gap_x, gap_y = 6, 6
    pad_x = 14
    W = pad_x * 2 + cols * cell_w + (cols - 1) * gap_x  # 1114 px

    cat_headers = {
        "Hardware & Compute":      (P["blue_mid"],   P["blue_dk"],   "gpu"),
        "Storage & Indexes":       (P["teal_mid"],   P["teal_dk"],   "database"),
        "AI & LLM Runtime":        (P["indigo_mid"], P["indigo_dk"], "transformer"),
        "Clients & Streams":       (P["slate_bg"],   P["ink"],       "users_multi"),
        "Operators & Control":     (P["amber_mid"],  P["amber_dk"],  "switch"),
        "Verify & Metrics":        (P["sage_mid"],   P["sage_dk"],   "shield"),
        "Multimodal Media":        (P["coral_mid"],  P["coral_dk"],  "image_frame"),
        "Cloud & Container Infra": (P["cyan_mid"],   P["cyan_dk"],   "container_cube"),
        "Dataflow & Queues":       (P["plum_mid"],   P["plum_dk"],   "slot_queue"),
    }

    # Pre-calculate exact canvas height
    cur_y = 10
    blocks = []
    for cat in ICON_CATEGORIES:
        names = list_icons(cat)
        if not names:
            continue
        nrows = math.ceil(len(names) / cols)
        bh = 24 + nrows * cell_h + (nrows - 1) * gap_y + 12
        blocks.append((cat, names, cur_y, bh))
        cur_y += bh + 10
    H = cur_y + 24

    b = DrawioBuilder("icon-gallery-v11", f"Academic Draw.io v11 Icon Catalog ({len(ICON_CATALOG)} Icons)", W, H)
    for cat, names, by, bh in blocks:
        if cat in ICON_CATEGORY_META:
            h_acc, hico = ICON_CATEGORY_META[cat]
            th_acc = ACCENT_THEMES.get(h_acc, ACCENT_THEMES["slate"])
            hfill = P["slate_bg"] if h_acc == "slate" else th_acc["mid"]
            hcol = P["ink"] if h_acc == "slate" else th_acc["dk"]
        else:
            hfill, hcol, hico = cat_headers.get(cat, (P["slate_bg"], P["ink"], names[0]))
        if hico not in ICON_CATALOG:
            hico = names[0]
        b.add_titled_group(
            10, by, W - 20, bh, f"{cat} ({len(names)} icons)",
            header_fill=hfill, header_color=hcol, body_fill=P["white"],
            stroke=P["rule_dk"], header_h=22, title_size=9.5, title_align="left",
            icon=hico, icon_size=14.5,
        )
        for idx, nm in enumerate(names):
            r, c = divmod(idx, cols)
            cx = pad_x + 4 + c * (cell_w + gap_x)
            cy = by + 29 + r * (cell_h + gap_y)
            _, _, desc = ICON_CATALOG[nm]
            t_sz = 8.6 if len(nm) <= 18 else (7.6 if len(nm) <= 23 else 7.0)
            b.add_icon_card(
                cx, cy, cell_w - 6, cell_h - 4,
                title=f"<code>{nm}</code>", subtitle=desc,
                icon=nm, icon_size=26.0, icon_well=False,
                fill=P["stone_lt"], stroke=P["rule"], stroke_width=0.9,
                title_size=t_sz, subtitle_size=7.5, role="decor",
            )
    b.add_subcaption(
        10, H - 22, W - 20,
        f"v11 Morandi Duotone Pure-Vector Icon Library ({len(ICON_CATALOG)} icons × {len(COLOR_FAMILIES)} accents × {len(THEME_NAMES)} whole-paper themes)",
        font_size=9.2,
    )
    return b


def _run_self_test(
    out_png: Optional[Path] = None, out_pdf: Optional[Path] = None, strict_quality: bool = False,
) -> None:
    """Showcase & self-test v14 Authentic Academic Print, Borderless Zones, Stacked Modules & 16-Gate Auditor."""
    AP = get_academic_print_style("steel_coral")
    b = DrawioBuilder("self-test-v14", "Top-Conference v14 Academic Print, Borderless & Stacked Self-Test", 860, 290)

    # --- Left Panel: Borderless Zone + Clean Section Header + Stacked Modules + Timeline Lanes ---
    b.add_borderless_zone(
        10, 10, 412, 248, title="", fill=AP["wash_neutral"], accent_bar="none", arc_size=0, cid="bz_left",
    )
    b.add_clean_section_header(
        20, 14, 392, "A. Chunked Prefill Scheduling", subtitle="(OSDI/VLDB Print Style)",
        rule="bottom", rule_color=AP["stroke"], rule_width=0.85, title_color=AP["ink"], cid="hdr_left",
    )
    b.add_timeline_lanes(
        20, 42, 344, 88,
        lanes=[{
            "label": "GPU 0",
            "blocks": [
                {"t0": 0.0, "t1": 2.0, "text": "A<sub>d</sub>", "fill": AP["wash_pri"], "stroke": AP["stroke"]},
                {"t0": 2.0, "t1": 6.2, "text": "C<sub>p</sub> (Long)", "fill": AP["bg"], "stroke": AP["stroke"]},
                {"t0": 6.2, "t1": 8.0, "text": "Stall", "fill": AP["wash_acc"], "stroke": AP["stroke"], "kind": "bubble", "hatch": "red"},
                {"t0": 8.0, "t1": 10.0, "text": "A<sub>d</sub>", "fill": AP["wash_pri"], "stroke": AP["stroke"], "kind": "chevron"},
            ],
        }],
        t_max=10.0, label_w=46.0, show_axis=True, axis_label="t",
        events=[{"t": 2.0, "label": "C arrives", "pos": "top", "color": AP["ink"]}],
        block_font_size=9.6, font_size=9.6, cid="tl_base",
    )
    b.add_curly_brace(
        368, 56, 8.0, 32.0, direction="right", stroke=AP["stroke"], stroke_width=0.85,
        label="TBT+", label_w=34.0, label_font_size=9.2, label_color=AP["ink"], label_bold=False,
    )
    b.add_divider_line(20, 138, 412, 138, dashed=True, color=AP["stroke_muted"], stroke_width=0.8, label="Chunked", label_color=AP["ink_sub"], label_bg=AP["wash_neutral"], cid="div_sched")
    b.add_timeline_lanes(
        20, 152, 344, 92,
        lanes=[{
            "label": "GPU 0",
            "blocks": [
                {"t0": 0.0, "t1": 1.8, "text": "A<sub>d</sub>", "fill": AP["wash_pri"], "stroke": AP["stroke"]},
                {"t0": 1.8, "t1": 4.2, "text": "C<sub>p1</sub>+A<sub>d</sub>", "fill": AP["pri_mid"], "stroke": AP["stroke"]},
                {"t0": 4.2, "t1": 6.6, "text": "C<sub>p2</sub>+A<sub>d</sub>", "fill": AP["pri_mid"], "stroke": AP["stroke"]},
                {"t0": 6.6, "t1": 8.8, "text": "A<sub>d</sub>,C<sub>d</sub>", "fill": AP["wash_pri"], "stroke": AP["stroke"], "kind": "chevron"},
            ],
        }],
        t_max=10.0, label_w=46.0, show_axis=True, axis_label="t",
        spans=[{"t0": 1.8, "t1": 4.2, "pos": "bottom", "label": "Smooth TBT", "stroke": AP["stroke"]}],
        block_font_size=9.6, font_size=9.6, cid="tl_ours",
    )
    b.add_stacked_module(
        366, 166, 46, 56, label="KV", layers=3, dx=3, dy=-3,
        fill=AP["wash_pri"], stroke=AP["stroke"], stroke_width=0.85, arc_size=0,
        font_color=AP["ink"], font_size=9.4, bold=False, cid="sm_kv_s",
    )
    b.add_subcaption(10, 264, 412, "(a) Borderless timeline contrast &amp; stacked KV module", font_size=10.2)

    # --- Right Panel: Borderless Zone + Clean Header + Sequence + Slot Rails + Stacked Workers ---
    b.add_borderless_zone(
        436, 10, 414, 248, title="", fill=AP["wash_neutral"], accent_bar="none", arc_size=0, cid="bz_right",
    )
    b.add_clean_section_header(
        446, 14, 394, "B. Protocol Lifelines, Slot Map &amp; Stacked Workers",
        rule="bottom", rule_color=AP["stroke"], rule_width=0.85, title_color=AP["ink"], cid="hdr_right",
    )
    b.add_sequence_diagram(
        446, 42, 204, 114,
        actors=[("Client", "slate"), ("Router", "slate"), ("Worker", "slate")],
        messages=[
            {"src": 0, "dst": 1, "y": 0.16, "label": "Req", "step": "1", "stroke": AP["stroke"]},
            {"src": 1, "dst": 2, "y": 0.48, "y_end": 0.58, "label": "KV", "step": "2", "stroke": AP["pri_dk"], "stroke_width": 1.4},
            {"src": 2, "dst": 0, "y": 0.84, "label": "Ack", "step": "3", "dashed": True, "stroke": AP["stroke"]},
        ],
        activations=[(1, 0.14, 0.52, AP["bg"], AP["stroke"]), (2, 0.52, 0.88, AP["wash_pri"], AP["stroke"])],
        actor_h=22.0, font_size=9.4, msg_font_size=9.2, cid="seq_st",
    )
    b.add_divider_line(658, 42, 658, 248, dashed=False, color=AP["rule"], stroke_width=0.9, cid="div_r")
    b.add_stacked_module(
        668, 44, 172, 54, label="Multi-Head Attention<br/><span style='font-size:8.4px'>32 Heads · GQA</span>",
        layers=3, dx=4, dy=-3, fill=AP["bg"], stroke=AP["stroke"], stroke_width=0.85, arc_size=0,
        font_color=AP["ink"], font_size=9.4, bold=False, cid="sm_mha",
    )
    b.add_stacked_module(
        668, 110, 172, 54, label="NVMe Shard Pool<br/><span style='font-size:8.4px'>4 KiB Aligned Planes</span>",
        layers=3, dx=4, dy=-3, fill=AP["wash_pri"], stroke=AP["stroke"], stroke_width=0.85, arc_size=0,
        font_color=AP["ink"], font_size=9.4, bold=False, cid="sm_nvme",
    )
    b.add_edge(
        "sm_mha", "sm_nvme", (0.5, 1.0), (0.5, 0.0),
        stroke=AP["stroke"], stroke_width=AP["edge_width"], end_size=AP["arrow_size"], cid="e_mha_nvme",
    )
    _, v_slots = b.add_slot_rail(
        446, 166, 202, 32, slots=["V0", "V1", "V2"], title="Virtual", title_pos="left",
        fills=[AP["wash_pri"], AP["bg"], AP["wash_acc"]], stroke=AP["stroke"], font_size=9.4, title_size=9.4, cid="sr_v",
    )
    _, p_slots = b.add_slot_rail(
        446, 218, 202, 32, slots=["P0", "P1", "P2"], title="Phys.", title_pos="left",
        fills=[AP["bg"], AP["wash_pri"], AP["wash_neutral"]], stroke=AP["stroke"], dimmed_indices=[2], font_size=9.4, title_size=9.4, cid="sr_p",
    )
    b.add_mapping_links(v_slots, p_slots, [(0, 1, AP["stroke"]), (1, 0, AP["stroke"])], direction="vertical", cid_prefix="ml_st")
    b.add_ring_buffer(704, 206, 25.0, segments=8, seg_colors={0: AP["pri_mid"], 1: AP["wash_pri"], 2: AP["wash_acc"]}, head_idx=0, tail_idx=3, center_label="KLog", font_size=9.0, cid="rb_st")
    b.add_dimension_bar(744, 198, [(44, "4ns", AP["stroke"]), (50, "19ns", AP["acc_dk"])], font_size=9.0, cid="db_st")
    b.add_legend(668, 236, [("solid", AP["stroke"], "Ctrl"), ("heavy", AP["pri_dk"], "Data")], font_size=9.0, cid="leg_st")
    b.add_subcaption(436, 264, 414, "(b) Crisp academic print lifelines, stacked modules &amp; slot rails", font_size=10.2)

    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        xml_p = tdp / "test_v14.drawio"
        png_p = out_png or (tdp / "preview_test_v14.png")
        pdf_p = out_pdf or (tdp / "test_v14.pdf")
        xml_p.write_text(b.to_xml_string(), encoding="utf-8")
        res = export_drawio(xml_p, png_path=png_p, pdf_path=pdf_p, strict_quality=strict_quality)
        q = res["academic_quality"]
        assert not q["vivid_color_warning"], f"Self-test vivid colors: {q['vivid_fills']} / {q['vivid_strokes']}"
        assert not q["hue_clutter_warning"], f"Self-test hue clutter ({q['distinct_hue_sectors']}): {q['hue_sector_details']}"
        assert not q["subcaption_position_warning"], f"Self-test top subcaps: {q['top_subcaptions']}"
        assert not q["polygon_overuse_warning"], f"Self-test polygon overuse: {q}"
        assert not q["tiny_font_warning"], f"Self-test tiny font: {q['est_printed_font_pt']}pt / min {q['min_printed_font_pt']}pt"
        assert not q["bloated_container_warning"], f"Self-test bloated containers: {q['bloated_containers']}"
        assert not q["cramped_container_warning"], f"Self-test cramped containers: {q['cramped_containers']}"
        assert not q["box_monotony_warning"], f"Self-test box monotony: {q}"
        assert not q["code_snippet_overload_warning"], f"Self-test code overload: {q['overloaded_code_snippets']}"
        assert not q["whitespace_bloat_warning"], (
            f"Self-test whitespace bloat: outer={q['outer_margin_waste']}, "
            f"fg={q['canvas_fg_coverage']}, conts={q['whitespace_bloat_containers']}"
        )
        assert not q["border_spam_warning"], (
            f"Self-test border spam: depth={q['max_border_nesting_depth']}, "
            f"offenders={q['border_spam_offenders']}"
        )
        assert not q["cartoon_look_warning"], (
            f"Self-test cartoon look (score={q['cartoon_score']}): {q['cartoon_triggers']} | {q['cartoon_metrics']}"
        )
        assert not q["text_crowding_warning"], (
            f"Self-test text crowding (sev={q['severe_crowded_count']}, warn={q['crowded_cell_count']}/{q['leaf_box_count']}, tiers={q['distinct_font_tiers']}): {q['crowded_cells'][:5]}"
        )
        assert not q["information_overload_warning"], (
            f"Self-test info overload: {q['overload_reasons']} | {q['overload_suggestions']}"
        )
        assert not q["crooked_or_nonuniform_edge_warning"], (
            f"Self-test crooked/nonuniform edges: oblique={q['oblique_edges']} curves={q['nonuniform_curves']}"
        )
        assert not q["element_overlap_warning"], (
            f"Self-test element overlaps: text={q['text_overlaps']} box={q['box_overlaps']} "
            f"border={q['border_text_collisions']} pierce={q['edge_pierces']}"
        )
        assert res["pdf_images"] == 0, "Self-test raster image detected!"
        _print_export_report("drawio_toolkit self-test", res, has_output=True)
        print("[SELF-TEST] Explicit assertions passed; this is not a visual or native draw.io review.")


def _print_export_report(name: str, info: Dict[str, object], has_output: bool) -> None:
    action = "EXPORTED" if has_output else "CHECKED"
    print(f"[{action}] {name}: {info}")
    print(
        f"[REVIEW] quality_status={info['quality_status']}; "
        f"quality_warnings={info['quality_warnings']}; renderer={info['renderer']}; "
        f"density_audit={info['density_audit']}; visual_review={info['visual_review']}. "
        "Heuristic results are not publication-quality approval or native draw.io rendering verification."
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate & export authentic academic-print Draw.io diagrams (v19, 20-Gate).")
    ap.add_argument("--validate-and-export", type=Path, help="Path to uncompressed .drawio XML file.")
    ap.add_argument("--png", type=Path, default=None, help="Output path for 2x Retina PNG preview.")
    ap.add_argument("--pdf", type=Path, default=None, help="Output path for 1-page pure-vector PDF.")
    ap.add_argument("--no-crop", action="store_true", help="Disable tight bounding-box PDF crop.")
    ap.add_argument(
        "--strict-quality", action="store_true",
        help="Block export on any heuristic *_warning; does not perform density or visual review.",
    )
    ap.add_argument(
        "--figure-genre", type=str, default="systems_arch", choices=VALID_FIGURE_GENRES,
        help="Genre profile for v20 auditor ('systems_arch'/'systems' <=2-hue default; 'ai_mechanism'/'cognitive_composite'/'talk_slide'/'topology'/'geometry' genre-calibrated).",
    )
    ap.add_argument(
        "--asset-policy", type=str, default="hybrid_publication", choices=VALID_ASSET_POLICIES,
        help="Asset embedding policy ('hybrid_publication' allows controlled raster empirical/symbolic assets with vector text/edges; 'vector_only' enforces 0 raster).",
    )
    ap.add_argument(
        "--complexity", type=str, default="flagship", choices=VALID_COMPLEXITIES,
        help="Diagram complexity tier ('flagship' | 'standard' | 'auxiliary' concise fast-path).",
    )
    ap.add_argument("--theme", type=str, default=None, help=f"Select whole-paper color theme ({', '.join(THEME_NAMES)}).")
    ap.add_argument("--list-themes", action="store_true", help="Print all 6 curated whole-paper color themes & 12 color families.")
    ap.add_argument("--list-presets", action="store_true", help="Print all 7 strict 1-2 Hue single-diagram palette presets.")
    ap.add_argument("--self-test", action="store_true", help="Run built-in v15 academic-print 18-Gate pure-vector self-test.")
    ap.add_argument("--list-icons", action="store_true", help=f"Print all {len(ICON_CATALOG)} Morandi duotone icons by category.")
    ap.add_argument("--icon-gallery", type=Path, default=None, help=f"Generate visual {len(ICON_CATALOG)}-icon gallery .drawio (+ --png/--pdf).")
    args = ap.parse_args()

    if args.theme:
        set_paper_theme(args.theme)
    if args.list_themes:
        print(f"Active theme: {get_active_theme()} | 12 families: {', '.join(COLOR_FAMILIES)}\n")
        for nm, title, sub, venues in list_themes():
            print(f"  {nm:18s} — {title}\n      {sub} ({venues})")
        return 0
    if args.list_presets:
        print(f"Active theme: {get_active_theme()} | Strict <= 2-Hue Draw.io Diagram Presets:\n")
        for nm, title, pair, use in list_figure_presets():
            print(f"  {nm:14s} [{pair:20s}] — {title}\n      Best for: {use}")
        return 0
    if args.list_icons:
        for cat in ICON_CATEGORIES:
            names = list_icons(cat)
            print(f"[{cat}] ({len(names)}):")
            for nm in names:
                _, acc, desc = ICON_CATALOG[nm]
                print(f"  {nm:16s} ({acc:6s}) — {desc}")
        return 0
    if args.icon_gallery:
        args.icon_gallery.parent.mkdir(parents=True, exist_ok=True)
        b = build_icon_gallery_diagram()
        args.icon_gallery.write_text(b.to_xml_string(), encoding="utf-8")
        res = export_drawio(
            args.icon_gallery, png_path=args.png, pdf_path=args.pdf,
            tight_crop_pdf=not args.no_crop, strict_quality=args.strict_quality,
        )
        _print_export_report(f"icon gallery ({len(ICON_CATALOG)} icons)", res, args.png is not None or args.pdf is not None)
        return 0
    if args.self_test:
        _run_self_test(out_png=args.png, out_pdf=args.pdf, strict_quality=args.strict_quality)
        return 0
    if args.validate_and_export:
        exp_kwargs: Dict[str, object] = {
            "png_path": args.png,
            "pdf_path": args.pdf,
            "tight_crop_pdf": not args.no_crop,
            "strict_quality": args.strict_quality,
        }
        if args.figure_genre != "systems_arch":
            exp_kwargs["figure_genre"] = args.figure_genre
        if args.asset_policy != "hybrid_publication":
            exp_kwargs["asset_policy"] = args.asset_policy
        if args.complexity != "flagship":
            exp_kwargs["complexity"] = args.complexity
        res = export_drawio(args.validate_and_export, **exp_kwargs)  # type: ignore[arg-type]
        _print_export_report(args.validate_and_export.name, res, args.png is not None or args.pdf is not None)
        return 0
    ap.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
