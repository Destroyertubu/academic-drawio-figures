#!/usr/bin/env python3
"""
composite_figure_toolkit.py (v20) — Hybrid-Publication & Pure-Vector Multi-Panel
Figure Composer & Mobile / Oral-Talk Legibility Auditor for `academic-drawio-figures`.

Unites Draw.io / Pure-SVG conceptual schematics (`drawio_toolkit.py`) with Matplotlib
statistical, embedding, cortical, attribution, and similarity-matrix plots (`exp_plot_toolkit.py`)
into ONE cohesive multi-panel publication figure under unified `asset_policy`:
  - `asset_policy="hybrid_publication"` (default): editable vector text, axes, borders,
    dividers, and schematics paired with controlled empirical/symbolic raster `<image>`
    layers (`editable_granularity="object_level_hybrid"` when raster XObjects > 0,
    or `"full_vector_paths"` when 0).
  - `asset_policy="vector_only"`: strict 0-raster enforcement across Matplotlib artists,
    SVG `<image>` tags, and PDF `/Image` XObjects.
  - 2x Retina `.png` preview via headless Chrome.
  - Simulated Mobile (`390 px` logical / `780 px` 2x Retina WeChat & X feed) and Projector
    (`medium="talk"`) legibility auditing (`audit_mobile_and_talk_readability`).
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import html
import io
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import tempfile
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union
import xml.etree.ElementTree as ET

import fitz
import numpy as np
from PIL import Image

try:
    from drawio_toolkit import DrawioBuilder, build_master_svg, find_chrome_binary
except ImportError:
    import importlib.util as _ilu

    _dt_spec = _ilu.spec_from_file_location(
        "drawio_toolkit", Path(__file__).resolve().parent / "drawio_toolkit.py"
    )
    assert _dt_spec and _dt_spec.loader
    _dt_mod = _ilu.module_from_spec(_dt_spec)
    _dt_spec.loader.exec_module(_dt_mod)
    DrawioBuilder = _dt_mod.DrawioBuilder
    build_master_svg = _dt_mod.build_master_svg
    find_chrome_binary = _dt_mod.find_chrome_binary


PX_PER_INCH: float = 96.0
PT_PER_INCH: float = 72.0
PX_PER_PT: float = PX_PER_INCH / PT_PER_INCH

VALID_ASSET_POLICIES: Tuple[str, ...] = ("hybrid_publication", "vector_only")


def _resolve_asset_policy(
    asset_policy: Optional[str] = "hybrid_publication",
    *,
    strict_pure_vector: Optional[bool] = None,
    sanitize_rasters: Optional[bool] = None,
) -> str:
    """
    Validate and resolve `asset_policy` (`"hybrid_publication"` | `"vector_only"`).

    Backward compatibility: if `strict_pure_vector=True` or `sanitize_rasters=True`
    is explicitly passed (without `asset_policy="vector_only"` already set), resolve
    to `"vector_only"`.
    """
    norm = "hybrid_publication" if asset_policy is None else str(asset_policy).strip().lower()
    if norm not in VALID_ASSET_POLICIES:
        raise ValueError(
            f"Invalid asset_policy={asset_policy!r}; expected one of {VALID_ASSET_POLICIES}."
        )
    if strict_pure_vector is True or sanitize_rasters is True:
        return "vector_only"
    return norm

_FALLBACK_MEDIUM_PROFILES: Dict[str, Dict[str, Any]] = {
    "paper": {
        "medium": "paper",
        "font_scale": 1.00,
        "stroke_scale": 1.00,
        "badge_pt": 9.0,
        "title_pt": 8.2,
        "subcaption_pt": 7.6,
        "min_pt": 6.0,
        "max_words_per_panel": 65,
        "viewport_logical_px": 680,
    },
    "talk": {
        "medium": "talk",
        "font_scale": 1.42,
        "stroke_scale": 1.35,
        "badge_pt": 12.0,
        "title_pt": 11.2,
        "subcaption_pt": 10.2,
        "min_pt": 9.0,
        "max_words_per_panel": 28,
        "viewport_logical_px": 960,
    },
    "poster": {
        "medium": "poster",
        "font_scale": 1.28,
        "stroke_scale": 1.25,
        "badge_pt": 11.0,
        "title_pt": 10.2,
        "subcaption_pt": 9.4,
        "min_pt": 8.0,
        "max_words_per_panel": 40,
        "viewport_logical_px": 1100,
    },
    "social_mobile": {
        "medium": "social_mobile",
        "font_scale": 1.22,
        "stroke_scale": 1.20,
        "badge_pt": 10.2,
        "title_pt": 9.5,
        "subcaption_pt": 8.8,
        "min_pt": 6.8,
        "max_words_per_panel": 45,
        "viewport_logical_px": 390,
    },
}


def _resolve_medium_profile(medium: str = "paper") -> Dict[str, Any]:
    """Load medium profile from `palette_themes.get_medium_profile` when available, with safe fallback."""
    key = (medium or "paper").strip().lower()
    base = dict(_FALLBACK_MEDIUM_PROFILES.get(key, _FALLBACK_MEDIUM_PROFILES["paper"]))
    try:
        from palette_themes import get_medium_profile  # type: ignore

        ext = get_medium_profile(key)
        if isinstance(ext, dict):
            base.update(ext)
    except Exception:
        pass
    return base


# ==============================================================================
# PANEL SPECIFICATION & VECTOR CONVERTERS (MATPLOTLIB / DRAW.IO -> PURE SVG)
# ==============================================================================


@dataclass
class PanelSpec:
    """
    Specification of a single vector panel inside a multi-panel hybrid scientific figure.

    Parameters
    ----------
    panel_id : str
        Panel identifier such as `"a"`, `"b"`, `"c"`, `"d"`, `"(a)"`, `"A"`, or `""`.
    svg_path_or_str : Path | str | Any
        Path to `.svg` or `.drawio`, raw `<svg ...>...</svg>` string, a `DrawioBuilder`,
        or a Matplotlib `Figure` object.
    x_in, y_in, w_in, h_in : float
        Physical placement and bounding slot in inches on the composite canvas.
    title : str
        Optional top panel heading rendered beside the panel label (Nature / NeurIPS Oral style).
    subcaption : str
        Optional bottom subcaption rendered centered below the panel (INFORMS / SIGMOD style).
    label_style : str
        `"nature_lower"` (`a`, `b`), `"nature_upper"` (`A`, `B`), `"informs_paren"` (`(a)`, `(b)`),
        `"badge_pill"` (subtle slate pill), or `"none"`.
    """

    panel_id: str
    svg_path_or_str: Any
    x_in: float
    y_in: float
    w_in: float
    h_in: float
    title: str = ""
    subcaption: str = ""
    label_style: str = "nature_lower"
    pad_in: float = 0.03
    header_h_in: Optional[float] = None
    footer_h_in: Optional[float] = None
    preserve_aspect: bool = True
    align: str = "xMidYMid"
    bg: Optional[str] = None
    border_stroke: Optional[str] = None
    border_width_pt: float = 0.65
    border_radius_px: float = 0.0
    label_dx_in: float = 0.0
    label_dy_in: float = 0.0
    strip_child_white_bg: bool = True


def mpl_figure_to_vector_svg(
    fig: Any,
    *,
    tight: bool = True,
    pad_inches: float = 0.02,
    transparent: bool = True,
    asset_policy: str = "hybrid_publication",
    sanitize_rasters: Optional[bool] = None,
    strict_pure_vector: Optional[bool] = None,
    close: bool = True,
) -> str:
    """
    Export a Matplotlib `Figure` to an SVG string with selectable `<text>`
    (`svg.fonttype = 'none'`) and zero composite image merging (`image.composite_image = False`).

    Under `asset_policy="hybrid_publication"` (default), `AxesImage` (`ax.imshow`) and
    per-artist `rasterized=True` heavy scatter layers are permitted while vector text
    and axes remain editable. Under `asset_policy="vector_only"` (or legacy
    `sanitize_rasters=True` / `strict_pure_vector=True`), any raster artist raises `ValueError`.
    """
    import matplotlib as mpl
    import matplotlib.pyplot as plt

    policy = _resolve_asset_policy(
        asset_policy,
        strict_pure_vector=strict_pure_vector,
        sanitize_rasters=sanitize_rasters,
    )

    if getattr(fig, "get_rasterized", lambda: False)():
        raise ValueError(
            "Whole-figure rasterization (`fig.set_rasterized(True)`) destroys editable vector "
            "text and axes. Rasterize only specific heavy data artists (`rasterized=True`) or `ax.imshow`."
        )

    if policy == "vector_only":
        for ax in list(fig.axes):
            for coll in list(getattr(ax, "collections", [])):
                shading = getattr(coll, "_shading", None)
                if shading == "gouraud":
                    raise ValueError(
                        "Matplotlib Gouraud-shaded QuadMesh/colorbar detected (rasterizes to <image> in SVG/PDF). "
                        "Use `pcolormesh(..., shading='flat')` or stepped vector colorbar patches."
                    )
                if getattr(coll, "get_rasterized", lambda: False)():
                    raise ValueError(
                        "Rasterized Matplotlib collection (`rasterized=True`) is forbidden under "
                        "`asset_policy='vector_only'`."
                    )
            if getattr(ax, "images", None):
                raise ValueError(
                    "Matplotlib `AxesImage` (`ax.imshow`) detected (rasterizes to <image> in SVG/PDF). "
                    "Use `ax.pcolormesh(..., shading='flat')` for `vector_only` or `asset_policy='hybrid_publication'`."
                )

    buf = io.StringIO()
    rc_overrides = {
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "image.composite_image": False,
    }
    save_kw: Dict[str, Any] = {"format": "svg", "transparent": transparent}
    if tight:
        save_kw["bbox_inches"] = "tight"
        save_kw["pad_inches"] = pad_inches

    with mpl.rc_context(rc_overrides):
        fig.savefig(buf, **save_kw)
    if close:
        plt.close(fig)

    svg_text = buf.getvalue()
    if policy == "vector_only" and re.search(r"<image\b", svg_text, flags=re.IGNORECASE):
        raise ValueError(
            "Matplotlib emitted a raster `<image>` inside SVG output under `asset_policy='vector_only'`. "
            "Replace `imshow`/Gouraud colorbar with `pcolormesh(..., shading='flat')` or vector patches."
        )
    return svg_text


def drawio_to_vector_svg(
    drawio_source: Union[Path, str, DrawioBuilder],
    *,
    tight_crop: bool = True,
    pad_px: float = 3.0,
) -> str:
    """
    Convert a `.drawio` file path, Draw.io XML string, or `DrawioBuilder` instance
    directly into a tightly cropped pure-vector SVG string via `drawio_toolkit.build_master_svg`.
    """
    tmp_file: Optional[Path] = None
    try:
        if isinstance(drawio_source, DrawioBuilder):
            with tempfile.NamedTemporaryFile("w", suffix=".drawio", delete=False, encoding="utf-8") as tf:
                tf.write(drawio_source.to_xml_string())
                tmp_file = Path(tf.name)
            src_path = tmp_file
        elif isinstance(drawio_source, str) and drawio_source.lstrip().startswith("<mxfile"):
            with tempfile.NamedTemporaryFile("w", suffix=".drawio", delete=False, encoding="utf-8") as tf:
                tf.write(drawio_source)
                tmp_file = Path(tf.name)
            src_path = tmp_file
        else:
            src_path = Path(drawio_source)

        pw, ph, (vx, vy, cw, ch), svg_str = build_master_svg(src_path)
    finally:
        if tmp_file is not None:
            tmp_file.unlink(missing_ok=True)

    if tight_crop and cw > 0 and ch > 0:
        x0 = vx - pad_px
        y0 = vy - pad_px
        w0 = cw + 2.0 * pad_px
        h0 = ch + 2.0 * pad_px
    else:
        x0, y0, w0, h0 = 0.0, 0.0, float(pw), float(ph)

    svg_reframed = re.sub(
        r"<svg\b[^>]*>",
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w0:.2f}px" height="{h0:.2f}px" viewBox="{x0:.2f} {y0:.2f} {w0:.2f} {h0:.2f}">'
        ),
        svg_str,
        count=1,
    )
    return svg_reframed


# ==============================================================================
# SVG DIMENSION PARSER & COLLISION-FREE ID / STYLE NAMESPACER
# ==============================================================================


def _parse_svg_length_px(val: Optional[str]) -> Optional[float]:
    if not val:
        return None
    m = re.match(r"^\s*([+-]?[0-9]+(?:\.[0-9]+)?)\s*(px|pt|in|cm|mm)?\s*$", val.strip(), re.IGNORECASE)
    if not m:
        return None
    num = float(m.group(1))
    unit = (m.group(2) or "px").lower()
    factors = {
        "px": 1.0,
        "pt": PX_PER_INCH / PT_PER_INCH,
        "in": PX_PER_INCH,
        "cm": PX_PER_INCH / 2.54,
        "mm": PX_PER_INCH / 25.4,
    }
    return num * factors[unit]


def parse_svg_box(svg_text: str) -> Tuple[float, float, Tuple[float, float, float, float]]:
    """Return `(width_px, height_px, (vx, vy, vw, vh))` for an `<svg>` document."""
    m_tag = re.search(r"<svg\b([^>]*)>", svg_text, flags=re.IGNORECASE | re.DOTALL)
    if not m_tag:
        raise ValueError("Input does not contain an `<svg>` root tag.")
    attrs_raw = m_tag.group(1)

    def _attr(name: str) -> Optional[str]:
        hit = re.search(rf'\b{name}\s*=\s*(["\'])(.*?)\1', attrs_raw, flags=re.IGNORECASE | re.DOTALL)
        return hit.group(2) if hit else None

    vb_raw = _attr("viewBox")
    w_px = _parse_svg_length_px(_attr("width"))
    h_px = _parse_svg_length_px(_attr("height"))

    if vb_raw:
        parts = [float(p) for p in re.split(r"[\s,]+", vb_raw.strip()) if p]
        if len(parts) == 4 and parts[2] > 0 and parts[3] > 0:
            vx, vy, vw, vh = parts
            return (
                w_px if (w_px and w_px > 0) else vw,
                h_px if (h_px and h_px > 0) else vh,
                (vx, vy, vw, vh),
            )

    if w_px and h_px and w_px > 0 and h_px > 0:
        return w_px, h_px, (0.0, 0.0, w_px, h_px)

    return 400.0, 260.0, (0.0, 0.0, 400.0, 260.0)


def _coerce_panel_svg_string(
    source: Any,
    *,
    asset_policy: str = "hybrid_publication",
) -> str:
    """Resolve `.svg` path, `.drawio` path, `DrawioBuilder`, Matplotlib `Figure`, or SVG string."""
    if hasattr(source, "savefig") and callable(getattr(source, "savefig")):
        return mpl_figure_to_vector_svg(source, asset_policy=asset_policy)
    if isinstance(source, DrawioBuilder):
        return drawio_to_vector_svg(source)
    if isinstance(source, Path):
        if source.suffix.lower() in (".drawio", ".xml"):
            return drawio_to_vector_svg(source)
        return source.read_text(encoding="utf-8")
    if isinstance(source, str):
        stripped = source.lstrip()
        if stripped.startswith("<mxfile"):
            return drawio_to_vector_svg(source)
        if stripped.startswith("<"):
            return source
        p = Path(source)
        if p.exists():
            if p.suffix.lower() in (".drawio", ".xml"):
                return drawio_to_vector_svg(p)
            return p.read_text(encoding="utf-8")
    raise ValueError(f"Unsupported panel SVG source: {source!r}")


def namespace_svg_fragment(
    svg_text: str,
    prefix: str,
    *,
    asset_policy: str = "hybrid_publication",
    strict_pure_vector: Optional[bool] = None,
    strip_outer_white_bg: bool = True,
) -> Dict[str, Any]:
    """
    Sanitize a standalone SVG and namespace every internal `id` + reference (`url(#...)`,
    `xlink:href="#..."`, `href="#..."`, `<style>`) so multiple Matplotlib and Draw.io
    panels never collide inside one unified `<svg>`.
    """
    policy = _resolve_asset_policy(asset_policy, strict_pure_vector=strict_pure_vector)
    cleaned = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg_text)
    cleaned = re.sub(r"^\s*<!DOCTYPE[^>]*>\s*", "", cleaned, flags=re.IGNORECASE | re.DOTALL)
    cleaned = re.sub(r"<!--.*?-->", "", cleaned, flags=re.DOTALL)
    cleaned = re.sub(r"<metadata\b[^>]*>.*?</metadata>", "", cleaned, flags=re.IGNORECASE | re.DOTALL)

    image_hits = len(re.findall(r"<image\b", cleaned, flags=re.IGNORECASE))
    if policy == "vector_only" and image_hits > 0:
        raise ValueError(
            f"Panel `{prefix}` contains an embedded raster `<image>` element, which is forbidden "
            "under `asset_policy='vector_only'` (`strict_pure_vector=True`)."
        )

    w_px, h_px, (vx, vy, vw, vh) = parse_svg_box(cleaned)

    # Extract inner body inside outer <svg ...>...</svg>
    inner = re.sub(r"^\s*<svg\b[^>]*>", "", cleaned, count=1, flags=re.IGNORECASE | re.DOTALL)
    inner = re.sub(r"</svg\s*>\s*$", "", inner, count=1, flags=re.IGNORECASE)

    # Normalize any bare `&` inside HTML `<foreignObject>` labels so strict XML parsers (`ET.fromstring`) succeed
    inner = re.sub(r"&(?!(?:[A-Za-z][A-Za-z0-9]*|#[0-9]+|#x[0-9A-Fa-f]+);)", "&amp;", inner)

    # Optionally strip Matplotlib's full-canvas figure background patch (`figure_1 -> patch_1`)
    if strip_outer_white_bg:
        inner = re.sub(
            r'(<g\s+id=["\']figure_\d+["\']\s*>)\s*<g\s+id=["\']patch_1["\']\s*>\s*'
            r'<path\b[^>]*style=["\'][^"\']*fill:\s*#(?:ffffff|fff)\b[^"\']*["\'][^>]*/>\s*</g>',
            r"\1",
            inner,
            count=1,
            flags=re.IGNORECASE | re.DOTALL,
        )

    # Scope global `*{...}` rules inside `<style>` blocks so Matplotlib's stroke-linecap doesn't leak
    def _scope_style(match: re.Match[str]) -> str:
        open_tag, css_body, close_tag = match.group(1), match.group(2), match.group(3)
        scoped_css = re.sub(r"(^|\})\s*\*\s*\{", rf"\1 .{prefix}__scope * {{", css_body)
        return f"{open_tag}{scoped_css}{close_tag}"

    inner = re.sub(
        r"(<style\b[^>]*>)(.*?)(</style>)",
        _scope_style,
        inner,
        flags=re.IGNORECASE | re.DOTALL,
    )

    # Collect all defined IDs in this fragment and rewrite declarations + references atomically
    ids = set(re.findall(r'\bid\s*=\s*["\']([^"\']+)["\']', inner))
    if ids:
        id_map = {old_id: f"{prefix}__{old_id}" for old_id in ids}

        inner = re.sub(
            r'\bid\s*=\s*(["\'])([^"\']+)\1',
            lambda m: f'id={m.group(1)}{id_map.get(m.group(2), m.group(2))}{m.group(1)}',
            inner,
        )
        inner = re.sub(
            r"url\(\s*(['\"]?)#([^)'\"\s]+)\1\s*\)",
            lambda m: f"url(#{id_map.get(m.group(2), m.group(2))})",
            inner,
        )
        inner = re.sub(
            r'\b((?:xlink:)?href)\s*=\s*(["\'])#([^"\']+)\2',
            lambda m: f'{m.group(1)}={m.group(2)}#{id_map.get(m.group(3), m.group(3))}{m.group(2)}',
            inner,
        )

    return {
        "prefix": prefix,
        "width_px": w_px,
        "height_px": h_px,
        "viewBox": (vx, vy, vw, vh),
        "inner_svg": inner,
        "namespaced_id_count": len(ids),
        "image_count": image_hits,
        "asset_policy": policy,
    }


# ==============================================================================
# HYBRID MULTI-PANEL VECTOR COMPOSER
# ==============================================================================


def _format_panel_badge(panel_id: str, label_style: str) -> str:
    raw = (panel_id or "").strip()
    if not raw or label_style == "none":
        return ""
    core = raw.strip("()[] ")
    if label_style == "nature_lower":
        return core.lower()
    if label_style == "nature_upper":
        return core.upper()
    if label_style == "informs_paren":
        return f"({core.lower()})"
    if label_style == "badge_pill":
        return core.lower()
    return raw


def compose_hybrid_vector_figure(
    panels: Sequence[PanelSpec],
    out_svg: Union[Path, str],
    out_pdf: Optional[Union[Path, str]] = None,
    out_png: Optional[Union[Path, str]] = None,
    width_in: float = 7.1,
    height_in: Optional[float] = None,
    bg: str = "#FFFFFF",
    medium: str = "paper",
    divider_rules: Optional[Sequence[Union[Dict[str, Any], Tuple[float, float, float, float]]]] = None,
    *,
    outer_pad_in: float = 0.04,
    png_scale: int = 2,
    asset_policy: str = "hybrid_publication",
    strict_pure_vector: Optional[bool] = None,
    min_dpi: int = 300,
    figure_header: str = "",
) -> Dict[str, Any]:
    """
    Compose multiple Draw.io / SVG / Matplotlib panels into ONE unified multi-panel
    `.svg`, export a `.pdf` audited against `asset_policy` (`"hybrid_publication"` by default,
    or `"vector_only"` when `asset_policy="vector_only"` / `strict_pure_vector=True`),
    and render a `2x` PNG preview.
    """
    if not panels:
        raise ValueError("`panels` must contain at least one PanelSpec.")

    policy = _resolve_asset_policy(asset_policy, strict_pure_vector=strict_pure_vector)

    prof = _resolve_medium_profile(medium)
    badge_pt = float(prof.get("badge_pt", 9.0))
    title_pt = float(prof.get("title_pt", 8.2))
    subcap_pt = float(prof.get("subcaption_pt", 7.6))
    stroke_scale = float(prof.get("stroke_scale", 1.0))

    header_offset_in = 0.28 if figure_header.strip() else 0.0
    if height_in is None:
        max_y = max(float(p.y_in) + float(p.h_in) for p in panels)
        height_in = round(max_y + header_offset_in + outer_pad_in, 3)

    W_px = round(float(width_in) * PX_PER_INCH, 2)
    H_px = round(float(height_in) * PX_PER_INCH, 2)

    svg_chunks: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{W_px:.2f}px" height="{H_px:.2f}px" viewBox="0 0 {W_px:.2f} {H_px:.2f}" '
        f'style="display:block;background:{bg};">',
        "  <defs>",
        "    <style>",
        "      sub,sup{font-size:72%;line-height:0;position:relative;vertical-align:baseline;}",
        "      sup{top:-0.36em;} sub{bottom:-0.20em;}",
        "      .cft-badge{font-family:'Helvetica Neue',Arial,Helvetica,'DejaVu Sans',sans-serif;font-weight:700;fill:#111827;}",
        "      .cft-title{font-family:'Helvetica Neue',Arial,Helvetica,'DejaVu Sans',sans-serif;font-weight:700;fill:#1F2937;}",
        "      .cft-subcap{font-family:'Helvetica Neue',Arial,Helvetica,'DejaVu Sans',sans-serif;font-weight:600;fill:#1F2937;}",
        "      .cft-fig-hdr{font-family:'Helvetica Neue',Arial,Helvetica,'DejaVu Sans',sans-serif;font-weight:700;fill:#0F172A;}",
        "    </style>",
        "  </defs>",
        f'  <rect id="cft_canvas_bg" x="0" y="0" width="{W_px:.2f}" height="{H_px:.2f}" fill="{bg}"/>',
    ]

    if figure_header.strip():
        hdr_px = round((title_pt + 1.4) * PX_PER_PT, 2)
        svg_chunks.append(
            f'  <text x="{outer_pad_in * PX_PER_INCH + 4:.2f}" y="{0.20 * PX_PER_INCH:.2f}" '
            f'class="cft-fig-hdr" font-size="{hdr_px:.2f}px">{html.escape(figure_header.strip())}</text>'
        )

    # Optional editorial hairline divider rules between panels
    if divider_rules:
        for r_idx, rule in enumerate(divider_rules):
            if isinstance(rule, (tuple, list)):
                x1_in, y1_in, x2_in, y2_in = [float(v) for v in rule[:4]]
                r_color = "#CBD5E1"
                r_w_pt = 0.65 * stroke_scale
                r_dash = ""
            else:
                x1_in = float(rule["x1_in"])
                y1_in = float(rule["y1_in"])
                x2_in = float(rule["x2_in"])
                y2_in = float(rule["y2_in"])
                r_color = str(rule.get("color", "#CBD5E1"))
                r_w_pt = float(rule.get("width_pt", 0.65)) * stroke_scale
                r_dash = ' stroke-dasharray="4,3"' if rule.get("dashed", False) else ""

            svg_chunks.append(
                f'  <line id="cft_div_{r_idx}" '
                f'x1="{x1_in * PX_PER_INCH:.2f}" y1="{(y1_in + header_offset_in) * PX_PER_INCH:.2f}" '
                f'x2="{x2_in * PX_PER_INCH:.2f}" y2="{(y2_in + header_offset_in) * PX_PER_INCH:.2f}" '
                f'stroke="{r_color}" stroke-width="{r_w_pt * PX_PER_PT:.2f}"{r_dash}/>'
            )

    panel_meta: List[Dict[str, Any]] = []
    badge_px = round(badge_pt * PX_PER_PT, 2)
    title_px = round(title_pt * PX_PER_PT, 2)
    subcap_px = round(subcap_pt * PX_PER_PT, 2)

    for idx, p in enumerate(panels):
        safe_id = re.sub(r"[^A-Za-z0-9_]+", "", p.panel_id) or f"idx{idx}"
        prefix = f"p{idx}_{safe_id}"
        raw_svg = _coerce_panel_svg_string(p.svg_path_or_str, asset_policy=policy)
        frag = namespace_svg_fragment(
            raw_svg,
            prefix,
            asset_policy=policy,
            strip_outer_white_bg=p.strip_child_white_bg and (p.bg is None),
        )

        px = float(p.x_in) * PX_PER_INCH
        py = (float(p.y_in) + header_offset_in) * PX_PER_INCH
        pw = float(p.w_in) * PX_PER_INCH
        ph = float(p.h_in) * PX_PER_INCH
        pad_px = max(0.0, float(p.pad_in) * PX_PER_INCH)

        svg_chunks.append(f'  <g id="panel_group_{prefix}" class="{prefix}__scope">')

        if p.bg or p.border_stroke:
            fill_attr = p.bg if p.bg else "none"
            stroke_attr = f' stroke="{p.border_stroke}" stroke-width="{p.border_width_pt * PX_PER_PT * stroke_scale:.2f}"' if p.border_stroke else ""
            rx_attr = f' rx="{p.border_radius_px:.1f}" ry="{p.border_radius_px:.1f}"' if p.border_radius_px > 0 else ""
            svg_chunks.append(
                f'    <rect x="{px:.2f}" y="{py:.2f}" width="{pw:.2f}" height="{ph:.2f}" '
                f'fill="{fill_attr}"{stroke_attr}{rx_attr}/>'
            )

        badge_txt = _format_panel_badge(p.panel_id, p.label_style)
        title_txt = (p.title or "").strip()
        subcap_txt = (p.subcaption or "").strip()

        # Determine top header & bottom footer reservations so panel content NEVER overlaps labels
        put_badge_in_subcap = (p.label_style == "informs_paren" and bool(subcap_txt) and not bool(title_txt))
        has_top_header = bool(title_txt) or (bool(badge_txt) and not put_badge_in_subcap)

        if p.header_h_in is not None:
            hdr_px_res = float(p.header_h_in) * PX_PER_INCH
        elif title_txt:
            hdr_px_res = max(badge_px, title_px) + 7.0
        elif has_top_header:
            # Pure corner badge (`a`, `b`) without title needs only subtle top breathing room
            hdr_px_res = badge_px + 3.0
        else:
            hdr_px_res = 0.0

        if p.footer_h_in is not None:
            ftr_px_res = float(p.footer_h_in) * PX_PER_INCH
        elif subcap_txt:
            ftr_px_res = subcap_px + 7.0
        else:
            ftr_px_res = 0.0

        content_x = px + pad_px
        content_y = py + pad_px + hdr_px_res
        content_w = max(8.0, pw - 2.0 * pad_px)
        content_h = max(8.0, ph - 2.0 * pad_px - hdr_px_res - ftr_px_res)

        vx, vy, vw, vh = frag["viewBox"]
        par = f"{p.align} meet" if p.preserve_aspect else "none"
        svg_chunks.append(
            f'    <svg x="{content_x:.2f}" y="{content_y:.2f}" width="{content_w:.2f}" height="{content_h:.2f}" '
            f'viewBox="{vx:.3f} {vy:.3f} {vw:.3f} {vh:.3f}" preserveAspectRatio="{par}">'
        )
        svg_chunks.append(frag["inner_svg"])
        svg_chunks.append("    </svg>")

        # Render top badge + optional panel title
        if has_top_header:
            bx = px + pad_px + float(p.label_dx_in) * PX_PER_INCH + 1.0
            by = py + pad_px + float(p.label_dy_in) * PX_PER_INCH + max(badge_px, title_px) * 0.88
            if p.label_style == "badge_pill" and badge_txt:
                pill_w = max(15.0, len(badge_txt) * badge_px * 0.68 + 8.0)
                pill_h = badge_px + 3.5
                svg_chunks.append(
                    f'    <rect x="{bx:.2f}" y="{by - badge_px * 0.84:.2f}" width="{pill_w:.2f}" height="{pill_h:.2f}" '
                    f'rx="2.5" ry="2.5" fill="#EEF2F6" stroke="#CBD5E1" stroke-width="0.75"/>'
                )
                svg_chunks.append(
                    f'    <text x="{bx + pill_w / 2.0:.2f}" y="{by:.2f}" text-anchor="middle" '
                    f'class="cft-badge" font-size="{badge_px:.2f}px">{html.escape(badge_txt)}</text>'
                )
                if title_txt:
                    svg_chunks.append(
                        f'    <text x="{bx + pill_w + 5.5:.2f}" y="{by:.2f}" '
                        f'class="cft-title" font-size="{title_px:.2f}px">{html.escape(title_txt)}</text>'
                    )
            else:
                tx_cursor = bx
                if badge_txt:
                    svg_chunks.append(
                        f'    <text x="{bx:.2f}" y="{by:.2f}" class="cft-badge" '
                        f'font-size="{badge_px:.2f}px">{html.escape(badge_txt)}</text>'
                    )
                    tx_cursor += len(badge_txt) * badge_px * 0.66 + 5.5
                if title_txt:
                    svg_chunks.append(
                        f'    <text x="{tx_cursor:.2f}" y="{by:.2f}" class="cft-title" '
                        f'font-size="{title_px:.2f}px">{html.escape(title_txt)}</text>'
                    )

        # Render bottom subcaption (INFORMS / SIGMOD style)
        if subcap_txt:
            full_sub = f"{badge_txt} {subcap_txt}".strip() if put_badge_in_subcap else subcap_txt
            sx = px + pw / 2.0
            sy = py + ph - pad_px - 2.0
            svg_chunks.append(
                f'    <text x="{sx:.2f}" y="{sy:.2f}" text-anchor="middle" '
                f'class="cft-subcap" font-size="{subcap_px:.2f}px">{html.escape(full_sub)}</text>'
            )

        svg_chunks.append("  </g>")
        panel_meta.append(
            {
                "panel_id": p.panel_id,
                "prefix": prefix,
                "slot_in": (p.x_in, p.y_in, p.w_in, p.h_in),
                "child_viewBox": frag["viewBox"],
                "namespaced_ids": frag["namespaced_id_count"],
            }
        )

    svg_chunks.append("</svg>\n")
    master_svg = "\n".join(svg_chunks)

    # Validate XML well-formedness immediately
    root_el = ET.fromstring(master_svg)
    img_tags = sum(1 for el in root_el.iter() if el.tag.split("}")[-1].lower() == "image")
    vec_tags = sum(
        1
        for el in root_el.iter()
        if el.tag.split("}")[-1].lower() in ("text", "path", "line", "polyline", "polygon", "circle", "ellipse", "foreignobject")
    )
    if policy == "vector_only" and img_tags > 0:
        raise AssertionError(
            f"Composed SVG contains {img_tags} raster <image> tags under asset_policy='vector_only'!"
        )
    if policy == "hybrid_publication" and img_tags > 0 and vec_tags == 0:
        raise AssertionError(
            "Composed hybrid SVG contains raster <image> tags but zero editable vector text/axes elements!"
        )

    out_svg_p = Path(out_svg)
    out_svg_p.parent.mkdir(parents=True, exist_ok=True)
    out_svg_p.write_text(master_svg, encoding="utf-8")

    result: Dict[str, Any] = {
        "svg_path": str(out_svg_p),
        "width_in": round(float(width_in), 3),
        "height_in": round(float(height_in), 3),
        "width_px": W_px,
        "height_px": H_px,
        "medium": medium,
        "panel_count": len(panels),
        "panels": panel_meta,
        "svg_images": img_tags,
        "asset_policy": policy,
        "raster_xobject_count": img_tags,
        "editable_granularity": "object_level_hybrid" if img_tags > 0 else "full_vector_paths",
        "passed": True,
    }

    if out_png is not None or out_pdf is not None:
        chrome = find_chrome_binary()
        pw_int = max(1, int(math.ceil(W_px)))
        ph_int = max(1, int(math.ceil(H_px)))

        if out_png is not None:
            png_p = Path(out_png)
            png_p.parent.mkdir(parents=True, exist_ok=True)
            png_html = (
                "<!DOCTYPE html><html><head><meta charset='utf-8'/>"
                f"<style>html,body{{margin:0;padding:0;width:{pw_int}px;height:{ph_int}px;"
                f"background:{bg};overflow:hidden;}}</style>"
                f"</head><body>{master_svg}</body></html>"
            )
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
                tf.write(png_html)
                tmp_png_html = Path(tf.name)
            try:
                subprocess.run(
                    [
                        chrome,
                        "--headless=new",
                        "--disable-gpu",
                        "--hide-scrollbars",
                        f"--force-device-scale-factor={int(png_scale)}",
                        f"--window-size={pw_int},{ph_int}",
                        f"--screenshot={png_p}",
                        tmp_png_html.as_uri(),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )
            finally:
                tmp_png_html.unlink(missing_ok=True)
            result["png_path"] = str(png_p)
            result["png_bytes"] = png_p.stat().st_size

        if out_pdf is not None:
            pdf_p = Path(out_pdf)
            pdf_p.parent.mkdir(parents=True, exist_ok=True)
            pdf_html = (
                "<!DOCTYPE html><html><head><meta charset='utf-8'/>"
                f"<style>@page{{size:{W_px:.2f}px {H_px:.2f}px;margin:0;}}"
                "*,html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact;}"
                f"html,body{{margin:0;padding:0;width:{W_px:.2f}px;height:{H_px:.2f}px;"
                f"background:{bg};overflow:hidden;}}</style>"
                f"</head><body>{master_svg}</body></html>"
            )
            with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tfp:
                tfp.write(pdf_html)
                tmp_pdf_html = Path(tfp.name)
            try:
                subprocess.run(
                    [
                        chrome,
                        "--headless=new",
                        "--disable-gpu",
                        "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf_p}",
                        tmp_pdf_html.as_uri(),
                    ],
                    check=True,
                    capture_output=True,
                    text=True,
                )
            finally:
                tmp_pdf_html.unlink(missing_ok=True)

            result["pdf_path"] = str(pdf_p)
            result.update(verify_pdf_asset_policy(pdf_p, asset_policy=policy, min_dpi=min_dpi, strict=True))

    return result


def verify_zero_raster_pdf(pdf_path: Union[Path, str], *, strict: bool = True) -> Dict[str, Any]:
    """Verify via PyMuPDF + raw byte stream scan that a PDF has 1 page and `0` raster `/Image` XObjects."""
    p = Path(pdf_path)
    raw = p.read_bytes()
    if not raw.startswith(b"%PDF-"):
        raise AssertionError(f"{p.name}: invalid PDF header")
    raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))

    doc = fitz.open(str(p))
    try:
        pages = len(doc)
        pg = doc[0]
        fitz_img = len(pg.get_images())
        drawings = len(pg.get_drawings())
        fonts = len(pg.get_fonts())
        rect_pt = (round(float(pg.rect.width), 2), round(float(pg.rect.height), 2))
    finally:
        doc.close()

    pure_ok = (pages == 1) and (fitz_img == 0) and (raw_img == 0)
    if strict and not pure_ok:
        raise AssertionError(
            f"{p.name}: pure-vector PDF check failed "
            f"(pages={pages}, fitz_images={fitz_img}, raw_Subtype_Image={raw_img})"
        )
    return {
        "pdf_bytes": len(raw),
        "pdf_pages": pages,
        "pdf_rect_pt": rect_pt,
        "pdf_drawings": drawings,
        "pdf_fonts": fonts,
        "pdf_images": fitz_img,
        "raw_image_xobjects": raw_img,
        "pure_vector_ok": pure_ok,
    }


def verify_pdf_asset_policy(
    pdf_path: Union[Path, str],
    asset_policy: str = "hybrid_publication",
    min_dpi: int = 300,
    *,
    strict: bool = False,
    strict_dpi: bool = False,
) -> Dict[str, Any]:
    """
    Verify a PDF against `asset_policy` (`"hybrid_publication"` | `"vector_only"`).

    - `"vector_only"`: enforces 1 page and `0` raster `/Image` XObjects.
    - `"hybrid_publication"`: permits controlled raster `/Image` XObjects (e.g. real photos,
      empirical overlays, high-density rasterized scatter layers, symbolic PNG icons) while
      verifying that vector text/axes remain intact (`fonts > 0`, `text_spans > 0`, or
      multi-element vector `drawings`) and inspecting effective image DPI against `min_dpi`.
    """
    policy = _resolve_asset_policy(asset_policy)
    p = Path(pdf_path)
    raw = p.read_bytes()
    if not raw.startswith(b"%PDF-"):
        raise AssertionError(f"{p.name}: invalid PDF header")
    raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))

    dpi_details: List[Dict[str, Any]] = []
    low_dpi_warnings: List[str] = []
    text_spans = 0

    doc = fitz.open(str(p))
    try:
        pages = len(doc)
        if pages >= 1:
            pg = doc[0]
            fitz_img = len(pg.get_images(full=True))
            drawings = len(pg.get_drawings())
            fonts = len(pg.get_fonts())
            rect_pt = (round(float(pg.rect.width), 2), round(float(pg.rect.height), 2))
            for blk in pg.get_text("dict").get("blocks", []):
                if blk.get("type") != 0:
                    continue
                for ln in blk.get("lines", []):
                    for sp in ln.get("spans", []):
                        if str(sp.get("text", "")).strip():
                            text_spans += 1
            if hasattr(pg, "get_image_info"):
                for idx_im, info in enumerate(pg.get_image_info(xrefs=True)):
                    bbox = info.get("bbox", (0.0, 0.0, 0.0, 0.0))
                    bw_pt = max(0.0, float(bbox[2]) - float(bbox[0]))
                    bh_pt = max(0.0, float(bbox[3]) - float(bbox[1]))
                    px_w = int(info.get("width", 0) or 0)
                    px_h = int(info.get("height", 0) or 0)
                    if bw_pt > 0.5 and bh_pt > 0.5 and px_w > 0 and px_h > 0:
                        eff_dpi = round(min(px_w / (bw_pt / PT_PER_INCH), px_h / (bh_pt / PT_PER_INCH)), 1)
                    else:
                        eff_dpi = float(min(info.get("xres", 0) or 0, info.get("yres", 0) or 0))
                    dpi_details.append(
                        {
                            "index": idx_im,
                            "xref": info.get("xref"),
                            "pixel_size": (px_w, px_h),
                            "bbox_pt": tuple(round(float(v), 2) for v in bbox),
                            "effective_dpi": eff_dpi,
                        }
                    )
                    if min_dpi and eff_dpi > 0 and eff_dpi < float(min_dpi):
                        low_dpi_warnings.append(f"LOW_ASSET_DPI(image_{idx_im}:{eff_dpi:.1f}<{int(min_dpi)})")
        else:
            fitz_img = 0
            drawings = 0
            fonts = 0
            rect_pt = (0.0, 0.0)
    finally:
        doc.close()

    raster_count = max(fitz_img, raw_img)
    pure_ok = (pages == 1) and (fitz_img == 0) and (raw_img == 0)
    if raster_count == 0:
        vector_intact = (pages == 1) and (drawings > 0 or fonts > 0 or text_spans > 0)
    else:
        vector_intact = (pages == 1) and (fonts > 0 or text_spans > 0 or drawings > 1)

    issues: List[str] = []
    if pages != 1:
        issues.append(f"EXPECTED_SINGLE_PAGE(got={pages})")
    if policy == "vector_only" and raster_count > 0:
        issues.append(f"RASTER_XOBJECT_FORBIDDEN_IN_VECTOR_ONLY(count={raster_count})")
    if policy == "hybrid_publication" and not vector_intact:
        issues.append("NO_VECTOR_TEXT_OR_AXES_INTACT")
    if strict_dpi and low_dpi_warnings:
        issues.extend(low_dpi_warnings)

    passed = len(issues) == 0
    if strict and not passed:
        raise AssertionError(
            f"{p.name}: PDF asset_policy={policy!r} verification failed "
            f"(pages={pages}, raster_xobject_count={raster_count}, issues={issues})"
        )

    eff_dpis = [d["effective_dpi"] for d in dpi_details if d["effective_dpi"] > 0]
    editable_granularity = "object_level_hybrid" if raster_count > 0 else "full_vector_paths"
    return {
        "asset_policy": policy,
        "raster_xobject_count": raster_count,
        "editable_granularity": editable_granularity,
        "passed": passed,
        "vector_text_or_axes_intact": vector_intact,
        "pure_vector_ok": pure_ok,
        "pdf_bytes": len(raw),
        "pdf_pages": pages,
        "pdf_rect_pt": rect_pt,
        "pdf_drawings": drawings,
        "pdf_fonts": fonts,
        "pdf_text_spans": text_spans,
        "pdf_images": fitz_img,
        "raw_image_xobjects": raw_img,
        "min_dpi": int(min_dpi),
        "min_effective_dpi": min(eff_dpis) if eff_dpis else None,
        "image_dpi_details": dpi_details,
        "warnings": low_dpi_warnings,
        "issues": issues,
    }


# ==============================================================================
# MOBILE FEED (`390 px`) & ORAL PROJECTOR (`medium="talk"`) LEGIBILITY AUDITOR
# ==============================================================================


def _relative_luminance_srgb(rgb_u8: np.ndarray) -> np.ndarray:
    """Compute WCAG 2.1 relative luminance Y in [0, 1] for an HxWx3 uint8 sRGB array."""
    srgb = rgb_u8.astype(np.float32) / 255.0
    lin = np.where(srgb <= 0.04045, srgb / 12.92, ((srgb + 0.055) / 1.055) ** 2.4)
    return 0.2126 * lin[:, :, 0] + 0.7152 * lin[:, :, 1] + 0.0722 * lin[:, :, 2]


def audit_mobile_and_talk_readability(
    image_or_pdf_path: Union[Path, str],
    medium: str = "social_mobile",
    *,
    viewport_px: Optional[int] = None,
    asset_policy: str = "hybrid_publication",
) -> Dict[str, Any]:
    """
    Audit simulated mobile-feed (`390 px` logical CSS width / `780 px` 2x Retina WeChat & X preview)
    or conference projector (`960 px` logical slide width) legibility.

    Evaluates:
      1. Effective glyph pixel height at target viewport (`effective_median_css_px`,
         `effective_retina_2x_px`, `effective_p10_css_px`) from PDF vector text spans when
         available (or sibling `.pdf`), plus connected-stroke survival under Lanczos downsampling.
      2. Foreground-to-background WCAG luminance contrast ratio after downsampling to `viewport_px`.
      3. Fine stroke survival ratio (`stroke_survival_ratio`) after downsampling.
      4. Foreground density balance (`fg_ink_ratio`) & mobile card aspect ratio (`aspect_ratio`).
    """
    p = Path(image_or_pdf_path)
    if not p.exists():
        raise FileNotFoundError(f"Figure not found: {p}")

    med_key = (medium or "social_mobile").strip().lower()
    prof = _resolve_medium_profile(med_key)
    target_vp = int(viewport_px or prof.get("viewport_logical_px", 390 if med_key == "social_mobile" else 960))

    #Thresholds calibrated per medium
    thresholds = {
        "social_mobile": {
            "min_median_css_px": 5.0,     # >= 10.0 px on 2x Retina / >= 15.0 px on 3x OLED mobile screens
            "min_p10_css_px": 4.2,        # >= 8.4 px on 2x Retina
            "min_contrast": 4.5,
            "min_stroke_survival": 0.52,
            "fg_range": (0.015, 0.58),
            "aspect_range": (0.24, 2.40),
            "max_words": 320,
        },
        "talk": {
            "min_median_css_px": 11.5,    # Projector back-of-room legibility (Rougier Rule 3 / Fig. 3)
            "min_p10_css_px": 9.2,
            "min_contrast": 4.8,
            "min_stroke_survival": 0.60,
            "fg_range": (0.015, 0.50),
            "aspect_range": (0.30, 1.65),
            "max_words": 125,
        },
        "poster": {
            "min_median_css_px": 10.0,
            "min_p10_css_px": 8.0,
            "min_contrast": 4.5,
            "min_stroke_survival": 0.58,
            "fg_range": (0.015, 0.55),
            "aspect_range": (0.25, 2.20),
            "max_words": 220,
        },
        "paper": {
            "min_median_css_px": 7.0,
            "min_p10_css_px": 5.6,
            "min_contrast": 4.2,
            "min_stroke_survival": 0.55,
            "fg_range": (0.015, 0.58),
            "aspect_range": (0.18, 2.60),
            "max_words": 400,
        },
    }.get(med_key, {
        "min_median_css_px": 5.0,
        "min_p10_css_px": 4.2,
        "min_contrast": 4.5,
        "min_stroke_survival": 0.52,
        "fg_range": (0.015, 0.58),
        "aspect_range": (0.24, 2.40),
        "max_words": 320,
    })

    # Load high-res RGB raster + optional vector PDF text spans
    pdf_candidate: Optional[Path] = p if p.suffix.lower() == ".pdf" else (
        p.with_suffix(".pdf") if p.with_suffix(".pdf").exists() else None
    )

    span_pts: List[float] = []
    all_span_pts: List[float] = []
    word_count: int = 0
    width_pt: Optional[float] = None
    height_pt: Optional[float] = None

    if pdf_candidate is not None:
        doc = fitz.open(str(pdf_candidate))
        try:
            pg = doc[0]
            width_pt = float(pg.rect.width)
            height_pt = float(pg.rect.height)
            for blk in pg.get_text("dict").get("blocks", []):
                if blk.get("type") != 0:
                    continue
                for ln in blk.get("lines", []):
                    for sp in ln.get("spans", []):
                        txt = str(sp.get("text", "")).strip()
                        if not txt:
                            continue
                        word_count += len([w for w in re.split(r"\s+", txt) if w])
                        sz = float(sp.get("size", 0.0))
                        if sz > 0:
                            all_span_pts.append(sz)
                            # Exclude isolated 1-char math subscripts/operators from body-text percentiles
                            alnum = re.sub(r"[^A-Za-z0-9\u4e00-\u9fff]", "", txt)
                            if len(alnum) >= 2:
                                span_pts.append(sz)
            if not span_pts:
                span_pts = list(all_span_pts)
            if p.suffix.lower() == ".pdf":
                pix = pg.get_pixmap(dpi=216, alpha=False)
                hi_im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            else:
                hi_im = Image.open(p).convert("RGB")
        finally:
            doc.close()
    else:
        hi_im = Image.open(p).convert("RGB")

    hi_w, hi_h = hi_im.size
    aspect_ratio = float(hi_h) / float(max(1, hi_w))

    # Downsample to physical screen pixels for the target medium:
    # smartphones (`social_mobile`, 390 CSS px) render at >=2x Retina (780 device px),
    # whereas conference projectors (`talk`, 960 px) render at 1x beam pixels.
    device_dpr = 2 if med_key == "social_mobile" else 1
    sim_w = target_vp * device_dpr
    vp_h = max(12, int(round(sim_w * aspect_ratio)))
    sim_im = hi_im.resize((sim_w, vp_h), Image.Resampling.LANCZOS)

    hi_arr = np.asarray(hi_im, dtype=np.uint8)
    sim_arr = np.asarray(sim_im, dtype=np.uint8)

    hi_Y = _relative_luminance_srgb(hi_arr)
    sim_Y = _relative_luminance_srgb(sim_arr)

    bg_Y = float(np.percentile(sim_Y, 92))
    hi_chroma = (hi_arr.max(axis=2).astype(np.int16) - hi_arr.min(axis=2).astype(np.int16))
    sim_chroma = (sim_arr.max(axis=2).astype(np.int16) - sim_arr.min(axis=2).astype(np.int16))

    # True foreground ink/strokes (excluding pale pastel container washes Y > 0.72 with low chroma)
    hi_fg = (hi_Y < min(0.72, bg_Y - 0.16)) | (hi_chroma >= 36)
    sim_fg = (sim_Y < min(0.74, bg_Y - 0.14)) | (sim_chroma >= 32)

    hi_fg_ratio = float(hi_fg.mean())
    fg_ink_ratio = float(sim_fg.mean())
    stroke_survival = (fg_ink_ratio / hi_fg_ratio) if hi_fg_ratio > 1e-4 else 0.0

    # WCAG contrast between background (92nd luminance percentile) and primary text/line strokes
    if np.any(sim_fg):
        fg_vals = sim_Y[sim_fg]
        stroke_Y = float(np.percentile(fg_vals, 12))
    else:
        stroke_Y = bg_Y
    L_hi, L_lo = max(bg_Y, stroke_Y), min(bg_Y, stroke_Y)
    contrast_ratio = (L_hi + 0.05) / (L_lo + 0.05)

    warnings: List[str] = []
    suggestions: List[str] = []

    eff_med_px: Optional[float] = None
    eff_p10_px: Optional[float] = None
    eff_min_px: Optional[float] = None
    eff_retina_2x_px: Optional[float] = None

    if span_pts and width_pt and width_pt > 0:
        span_sorted = sorted(span_pts)
        med_pt = float(statistics.median(span_sorted))
        p10_pt = float(span_sorted[max(0, int(0.10 * (len(span_sorted) - 1)))])
        min_pt = float(span_sorted[0])
        px_per_pdf_pt = float(target_vp) / float(width_pt)
        eff_med_px = round(med_pt * px_per_pdf_pt, 2)
        eff_p10_px = round(p10_pt * px_per_pdf_pt, 2)
        eff_min_px = round(min_pt * px_per_pdf_pt, 2)
        eff_retina_2x_px = round(eff_med_px * 2.0, 2)

        if eff_med_px < thresholds["min_median_css_px"]:
            warnings.append(
                f"small_median_text_for_{med_key}({eff_med_px:.2f}px<{thresholds['min_median_css_px']:.1f}px)"
            )
            suggestions.append(
                f"Boost typography via `get_medium_profile({med_key!r})` or split dense multi-panel figure "
                "into single/2-panel mobile/slide cards (Rougier Rule 3)."
            )
        if eff_p10_px < thresholds["min_p10_css_px"]:
            warnings.append(
                f"tiny_annotation_text_for_{med_key}({eff_p10_px:.2f}px<{thresholds['min_p10_css_px']:.1f}px)"
            )
            suggestions.append("Enlarge secondary tick/legend labels or remove micro-footnotes for mobile/talk display.")
        if word_count > thresholds["max_words"]:
            warnings.append(f"excess_word_budget({word_count}>{thresholds['max_words']})")
            suggestions.append("Trim verbose in-figure prose into concise 2-4 word visual callouts.")

    if contrast_ratio < thresholds["min_contrast"]:
        warnings.append(f"low_downsampled_contrast({contrast_ratio:.2f}<{thresholds['min_contrast']:.1f})")
        suggestions.append("Darken primary text/strokes (#111827-#1F2937) so strokes remain crisp at 390px width.")

    if stroke_survival < thresholds["min_stroke_survival"]:
        warnings.append(f"hairline_vanishing_risk({stroke_survival:.2f}<{thresholds['min_stroke_survival']:.2f})")
        suggestions.append("Increase line/border stroke widths (>= 0.85-1.2 pt) so hairlines survive mobile downsampling.")

    fg_lo, fg_hi = thresholds["fg_range"]
    if not (fg_lo <= fg_ink_ratio <= fg_hi):
        warnings.append(f"foreground_density_out_of_range({fg_ink_ratio:.3f} not in [{fg_lo},{fg_hi}])")
        suggestions.append("Rebalance whitespace vs ink coverage for instant glanceability.")

    ar_lo, ar_hi = thresholds["aspect_range"]
    if not (ar_lo <= aspect_ratio <= ar_hi):
        warnings.append(f"extreme_aspect_ratio({aspect_ratio:.2f} not in [{ar_lo},{ar_hi}])")
        suggestions.append("Reflow ultra-wide banner or ultra-tall strip into a balanced 16:10 to 4:5 grid.")

    policy = _resolve_asset_policy(asset_policy)
    policy_report: Optional[Dict[str, Any]] = None
    if pdf_candidate is not None:
        policy_report = verify_pdf_asset_policy(pdf_candidate, asset_policy=policy)
        if not policy_report["passed"]:
            warnings.extend(policy_report["issues"])
            suggestions.append(f"Satisfy PDF asset_policy={policy!r} check ({policy_report['issues']}).")

    passed = len(warnings) == 0
    if passed and (eff_med_px is None or eff_med_px >= thresholds["min_median_css_px"] * 1.35):
        grade = "A_native_glanceable"
    elif passed:
        grade = "B_legible_standard"
    elif contrast_ratio >= 4.5 and (eff_med_px is None or eff_med_px >= 4.0):
        grade = "C_dense_print_pinch_zoom"
    else:
        grade = "F_illegible"

    out_rep: Dict[str, Any] = {
        "file": p.name,
        "medium": med_key,
        "asset_policy": policy,
        "viewport_logical_px": target_vp,
        "passed": passed,
        "grade": grade,
        "warnings": warnings,
        "suggestions": suggestions,
        "aspect_ratio": round(aspect_ratio, 3),
        "fg_ink_ratio": round(fg_ink_ratio, 4),
        "stroke_survival_ratio": round(stroke_survival, 3),
        "contrast_ratio": round(contrast_ratio, 2),
        "word_count": word_count,
        "effective_median_css_px": eff_med_px,
        "effective_retina_2x_px": eff_retina_2x_px,
        "effective_p10_css_px": eff_p10_px,
        "effective_min_css_px": eff_min_px,
    }
    if policy_report is not None:
        out_rep["editable_granularity"] = policy_report["editable_granularity"]
        out_rep["raster_xobject_count"] = policy_report["raster_xobject_count"]
    return out_rep


# ==============================================================================
# CLI ENTRYPOINT
# ==============================================================================


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="composite_figure_toolkit.py (v17) — Pure-Vector Multi-Panel Hybrid Composer & Legibility Auditor"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_aud = sub.add_parser("audit-readability", help="Audit mobile (390px) or oral-talk projector readability")
    p_aud.add_argument("paths", nargs="+", type=Path, help="PDF or PNG figure paths")
    p_aud.add_argument(
        "--medium",
        default="social_mobile",
        choices=("social_mobile", "talk", "poster", "paper"),
        help="Target viewing medium",
    )

    p_aud.add_argument(
        "--asset-policy",
        default="hybrid_publication",
        choices=VALID_ASSET_POLICIES,
        help="Asset granularity policy (`hybrid_publication` or `vector_only`)",
    )

    p_ver = sub.add_parser("verify-pdf", help="Verify 1-page PDF against pure-vector or hybrid asset policy")
    p_ver.add_argument("paths", nargs="+", type=Path, help="PDF paths to inspect")
    p_ver.add_argument(
        "--asset-policy",
        default="vector_only",
        choices=VALID_ASSET_POLICIES,
        help="Asset policy (`vector_only` default for verify-pdf; pass `hybrid_publication` for hybrid plates)",
    )
    p_ver.add_argument("--min-dpi", type=int, default=300, help="Advisory print DPI target for raster XObjects")

    p_pol = sub.add_parser("verify-asset-policy", help="Verify PDF under v20 asset_policy (default: hybrid_publication)")
    p_pol.add_argument("paths", nargs="+", type=Path, help="PDF paths to inspect")
    p_pol.add_argument(
        "--asset-policy",
        default="hybrid_publication",
        choices=VALID_ASSET_POLICIES,
        help="Asset policy (`hybrid_publication` or `vector_only`)",
    )
    p_pol.add_argument("--min-dpi", type=int, default=300, help="Advisory print DPI target for raster XObjects")

    p_bal = sub.add_parser("audit-balance", help="Two-sided Goldilocks spatial-balance audit (anti-sparse & anti-cramped)")
    p_bal.add_argument("paths", nargs="+", type=Path, help="PDF or PNG figure paths")
    p_bal.add_argument(
        "--genre",
        default="composite",
        choices=("composite", "architecture", "plot_grid"),
        help="Figure genre equilibrium band",
    )

    args = parser.parse_args(argv)
    if args.cmd == "audit-readability":
        any_fail = False
        for fp in args.paths:
            rep = audit_mobile_and_talk_readability(fp, medium=args.medium, asset_policy=args.asset_policy)
            if not rep["passed"]:
                any_fail = True
            print(json.dumps(rep, ensure_ascii=False))
        return 1 if any_fail else 0

    if args.cmd == "verify-pdf":
        for fp in args.paths:
            if args.asset_policy == "vector_only":
                rep = verify_zero_raster_pdf(fp, strict=True)
            else:
                rep = verify_pdf_asset_policy(fp, asset_policy=args.asset_policy, min_dpi=args.min_dpi, strict=True)
            print(json.dumps({"file": fp.name, **rep}, ensure_ascii=False))
        return 0

    if args.cmd == "verify-asset-policy":
        any_fail = False
        for fp in args.paths:
            rep = verify_pdf_asset_policy(fp, asset_policy=args.asset_policy, min_dpi=args.min_dpi)
            if not rep["passed"]:
                any_fail = True
            print(json.dumps({"file": fp.name, **rep}, ensure_ascii=False))
        return 1 if any_fail else 0

    if args.cmd == "audit-balance":
        from exp_plot_toolkit import audit_spatial_balance
        any_fail = False
        for fp in args.paths:
            rep = audit_spatial_balance(fp, genre=args.genre)
            if not rep["balanced"]:
                any_fail = True
            print(json.dumps(rep, ensure_ascii=False))
        return 1 if any_fail else 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
