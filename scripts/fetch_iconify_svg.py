#!/usr/bin/env python3
"""
fetch_iconify_svg.py (v14) — Zero-Dependency Open-Source Pure-Vector SVG Fetcher
for Academic Draw.io Figures (Iconify API: IBM Carbon, Lucide, Tabler, MDI, etc.).

Implements the 3-tier scientific icon sourcing workflow:
  Tier 1 (Default): Local `icon_library.py` (131 zero-network pure-vector SVGs)
  Tier 2 (Online):  This script — fetches fine-line open-source SVGs from Iconify
                    (`https://api.iconify.design`), sanitizes all non-vector / unsafe
                    tags, normalizes chunky strokes down to crisp academic print
                    linework (`1.15px`), recolors to the active `palette_themes.py`
                    theme, and emits pure-vector SVG or Draw.io style strings.
  Tier 3 (Custom):  `icon_library.make_stacked_layer_svg(...)` for bespoke 2-4 layer
                    stacked domain concepts.

Design Guarantees:
  - Pure Python 3 standard library only (urllib, json, re, base64, xml.etree.ElementTree).
  - Strict pure-vector sanitization: strips <script>, <image>, <foreignObject>,
    <style>, <filter>, <iframe/object/embed>, external <use>, and all `on*` /
    `javascript:` attributes.
  - Anti-cartoon print normalization: defaults to engineering-grade collections
    (`carbon,ph,lucide,tabler`), dark ink stroke (`role="ink"` / `"neutral"`), and
    normalizes heavy `2.0px+` UI strokes to crisp `1.15px` academic linework.
  - Graceful offline degradation: on network/timeout errors, never crashes silently —
    returns actionable keyword-matched suggestions from local `icon_library.py`.

CLI Examples:
  python3 fetch_iconify_svg.py --search "neural network" --prefix carbon,ph,lucide,tabler
  python3 fetch_iconify_svg.py --fetch lucide:cpu --theme morandi_sigmod --role primary --drawio-style
  python3 fetch_iconify_svg.py --fetch carbon:machine-learning-model --theme morandi_sigmod --role ink --out ml.svg
  python3 fetch_iconify_svg.py --fetch tabler:database --theme okabe_calm --role teal --stroke-width 1.15
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

ICONIFY_API_BASE = "https://api.iconify.design"
DEFAULT_PREFIXES: Tuple[str, ...] = ("carbon", "ph", "lucide", "tabler")
USER_AGENT = "academic-drawio-figures/v14 (pure-vector SVG fetcher)"

_FORBIDDEN_TAGS = frozenset(
    {
        "script",
        "image",
        "foreignobject",
        "style",
        "filter",
        "iframe",
        "object",
        "embed",
        "audio",
        "video",
        "animate",
        "animatetransform",
        "animatemotion",
        "set",
    }
)

# Fallback palette when run standalone outside scripts/
_FALLBACK_ROLE_COLORS: Dict[str, str] = {
    "ink": "#1F2937",
    "neutral": "#1F2937",
    "slate": "#334155",
    "primary": "#264666",
    "blue": "#264666",
    "secondary": "#1F545B",
    "teal": "#1F545B",
    "accent": "#8F4231",
    "coral": "#8F4231",
    "amber": "#7D561F",
    "indigo": "#354173",
    "sage": "#2C543A",
    "red": "#882F37",
    "plum": "#593B6B",
    "cyan": "#1A566B",
    "olive": "#4A5A28",
    "bronze": "#6B4C35",
}


def _load_sibling_module(mod_name: str):
    """Best-effort loader for sibling `palette_themes` or `icon_library`."""
    try:
        return __import__(mod_name)
    except ImportError:
        sibling_path = Path(__file__).resolve().parent / f"{mod_name}.py"
        if not sibling_path.exists():
            return None
        import importlib.util

        spec = importlib.util.spec_from_file_location(mod_name, sibling_path)
        if spec is None or spec.loader is None:
            return None
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


def resolve_theme_color(theme: str = "morandi_sigmod", role: str = "ink") -> str:
    """
    Resolve a semantic role (`ink`, `neutral`, `primary`, `secondary`, `accent`, or any
    of the 12 `palette_themes` color families) to a dark, print-safe hex color under
    the requested whole-paper theme.
    """
    role_key = (role or "ink").strip().lower()
    if re.fullmatch(r"#[0-9a-fA-F]{6}", role_key):
        return role_key.upper()

    pt = _load_sibling_module("palette_themes")
    if pt is not None:
        try:
            prev_theme = pt.get_active_theme()
            if theme in pt.THEME_NAMES:
                pt.set_paper_theme(theme)
            pal = pt.PALETTE
            acc = pt.ACCENT_THEMES
            if role_key in ("ink", "neutral", "black", "dark"):
                color = pal["stroke"]
            elif role_key == "primary":
                color = acc["blue"]["dk"]
            elif role_key == "secondary":
                color = acc["teal"]["dk"]
            elif role_key == "accent":
                color = acc["coral"]["dk"]
            elif role_key in acc:
                color = acc[role_key]["dk"]
            else:
                color = pal["stroke"]
            if prev_theme in pt.THEME_NAMES and prev_theme != theme:
                pt.set_paper_theme(prev_theme)
            return color.upper()
        except Exception:
            pass

    return _FALLBACK_ROLE_COLORS.get(role_key, "#1F2937").upper()


def suggest_local_icons(query: str, limit: int = 6) -> List[Tuple[str, str]]:
    """Return keyword-matched `(icon_name, short_label)` suggestions from local `icon_library.py`."""
    il = _load_sibling_module("icon_library")
    if il is None or not hasattr(il, "ICON_CATALOG"):
        return []
    tokens = [t for t in re.split(r"[\s:/_-]+", (query or "").lower()) if t]
    scored: List[Tuple[int, str, str]] = []
    for name, (cat, _acc, label) in il.ICON_CATALOG.items():
        hay = f"{name} {cat} {label}".lower()
        score = sum(3 if t in name else (2 if t in label.lower() else 1) for t in tokens if t in hay)
        if score > 0:
            scored.append((score, name, label))
    scored.sort(key=lambda x: (-x[0], x[1]))
    if not scored:
        # Provide high-utility v14 stacked scientific defaults
        defaults = getattr(il, "V14_NEW_ICONS", ())[:limit]
        return [(n, il.ICON_CATALOG[n][2]) for n in defaults if n in il.ICON_CATALOG]
    return [(n, lbl) for _, n, lbl in scored[:limit]]


def _local_tag(tag: str) -> str:
    """Strip XML namespace prefix `{http://...}tag` -> `tag`."""
    if "}" in tag:
        return tag.rsplit("}", 1)[1]
    return tag


def _is_paint_none(val: Optional[str]) -> bool:
    if val is None:
        return True
    v = val.strip().lower()
    return v in ("", "none", "transparent")


def _clean_style_attr(
    style_val: str,
    color: str,
    target_sw: Optional[float],
) -> str:
    """Sanitize inline CSS `style="..."` on SVG primitives (recolor & normalize stroke)."""
    kept: List[str] = []
    for decl in style_val.split(";"):
        if ":" not in decl:
            continue
        k, v = decl.split(":", 1)
        key = k.strip().lower()
        val = v.strip()
        if not key or not val:
            continue
        if "url(" in val.lower() or "expression(" in val.lower() or "javascript:" in val.lower():
            continue
        if key in ("fill", "stroke"):
            if _is_paint_none(val):
                kept.append(f"{key}:none")
            else:
                kept.append(f"{key}:{color}")
        elif key == "stroke-width" and target_sw is not None:
            kept.append(f"stroke-width:{target_sw:.2f}")
        elif key in (
            "stroke-linecap",
            "stroke-linejoin",
            "stroke-miterlimit",
            "stroke-dasharray",
            "stroke-opacity",
            "fill-opacity",
            "fill-rule",
            "clip-rule",
            "opacity",
        ):
            kept.append(f"{key}:{val}")
    return ";".join(kept)


def sanitize_and_recolor_svg(
    svg_text: str,
    *,
    color: str = "#1F2937",
    size: int = 32,
    stroke_width: Optional[float] = 1.15,
    preserve_stroke_width: bool = False,
) -> str:
    """
    Parse an untrusted SVG string, strip all non-vector / unsafe elements & attributes,
    recolor `currentColor` and monochrome strokes/fills to `color`, optionally normalize
    heavy UI stroke widths to crisp academic print weight, and return clean pure-vector SVG.
    """
    if not svg_text or "<svg" not in svg_text.lower():
        raise ValueError("Input does not contain a valid <svg> root element.")

    # Strip XML declaration / DOCTYPE / comments before parsing
    cleaned_raw = re.sub(r"<\?xml[^>]*\?>", "", svg_text, flags=re.I)
    cleaned_raw = re.sub(r"<!DOCTYPE[^>]*>", "", cleaned_raw, flags=re.I)
    root = ET.fromstring(cleaned_raw.strip())
    if _local_tag(root.tag).lower() != "svg":
        raise ValueError(f"Expected <svg> root, got <{root.tag}>.")

    target_sw = None if preserve_stroke_width else stroke_width

    # Detect viewBox to preserve crisp proportions and detect stroke-vs-fill icon style
    view_box = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    if not view_box:
        w_raw = re.sub(r"[^0-9.]", "", root.attrib.get("width", "24")) or "24"
        h_raw = re.sub(r"[^0-9.]", "", root.attrib.get("height", "24")) or "24"
        view_box = f"0 0 {w_raw} {h_raw}"

    # Determine if this icon uses explicit strokes (Lucide/Tabler) vs filled outlines (Carbon/MDI)
    has_stroke_primitives = False
    for elem in root.iter():
        if not _is_paint_none(elem.attrib.get("stroke")):
            has_stroke_primitives = True
            break
        if "stroke:" in elem.attrib.get("style", "").lower() and "stroke:none" not in elem.attrib.get("style", "").lower().replace(" ", ""):
            has_stroke_primitives = True
            break

    # Recursive element builder that strips namespaces and unsafe nodes/attrs
    def _clean_elem(src: ET.Element, is_root: bool = False) -> Optional[ET.Element]:
        tag = _local_tag(src.tag)
        tag_l = tag.lower()
        if tag_l in _FORBIDDEN_TAGS:
            return None
        if tag_l == "use":
            href = src.attrib.get("href") or src.attrib.get("{http://www.w3.org/1999/xlink}href", "")
            if not href.startswith("#"):
                return None

        dst = ET.Element(tag)
        for raw_k, raw_v in src.attrib.items():
            attr_name = _local_tag(raw_k)
            attr_l = attr_name.lower()
            # Drop event handlers, xlink/js injections, class/id noise on root
            if attr_l.startswith("on") or "javascript:" in raw_v.lower():
                continue
            if attr_l in ("xmlns", "xmlns:xlink", "aria-hidden", "role", "focusable", "class", "data-icon"):
                continue
            if is_root and attr_l in ("width", "height", "viewbox"):
                continue

            val = raw_v.strip()
            if attr_l in ("fill", "stroke"):
                if _is_paint_none(val):
                    dst.set(attr_name, "none")
                else:
                    dst.set(attr_name, color)
            elif attr_l == "stroke-width":
                if target_sw is not None:
                    dst.set("stroke-width", f"{target_sw:.2f}")
                else:
                    dst.set("stroke-width", val)
            elif attr_l == "style":
                cleaned_css = _clean_style_attr(val, color, target_sw)
                if cleaned_css:
                    dst.set("style", cleaned_css)
            else:
                dst.set(attr_name, val)

        # Normalize stroke-width on explicitly stroked children if missing explicit width
        if not is_root and target_sw is not None:
            st_val = dst.attrib.get("stroke")
            if st_val and not _is_paint_none(st_val) and "stroke-width" not in dst.attrib:
                dst.set("stroke-width", f"{target_sw:.2f}")

        # Recolor filled-silhouette icons (Carbon/MDI) whose <path> relies on inherited fill
        if not is_root and not has_stroke_primitives and tag_l in ("path", "rect", "circle", "ellipse", "polygon", "polyline"):
            if "fill" not in dst.attrib and "stroke" not in dst.attrib and "style" not in dst.attrib:
                dst.set("fill", color)

        for child in src:
            cleaned_child = _clean_elem(child, is_root=False)
            if cleaned_child is not None:
                dst.append(cleaned_child)
        return dst

    clean_root = _clean_elem(root, is_root=True)
    assert clean_root is not None
    clean_root.set("xmlns", "http://www.w3.org/2000/svg")
    clean_root.set("width", str(int(size)))
    clean_root.set("height", str(int(size)))
    clean_root.set("viewBox", view_box)

    if has_stroke_primitives:
        if "fill" not in clean_root.attrib:
            clean_root.set("fill", "none")
        if target_sw is not None and "stroke-width" in clean_root.attrib:
            clean_root.set("stroke-width", f"{target_sw:.2f}")
    else:
        clean_root.set("fill", color)

    svg_out = ET.tostring(clean_root, encoding="unicode", method="xml")
    # Final defense-in-depth assertion: zero forbidden tags
    if re.search(r"<(script|image|foreignObject|filter|style)\b", svg_out, re.I):
        raise ValueError("Sanitization failed: forbidden tag survived.")
    return svg_out


def svg_to_drawio_uri(svg_text: str) -> str:
    """Draw.io-canonical SVG data URI (matches `drawio_toolkit.svg_to_drawio_uri`)."""
    b64 = base64.b64encode(svg_text.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml,{b64}"


def svg_to_drawio_style(svg_text: str) -> str:
    """Build a ready-to-paste Draw.io pure-vector image cell style string."""
    uri = svg_to_drawio_uri(svg_text)
    return (
        "shape=image;verticalLabelPosition=bottom;verticalAlign=top;"
        f"imageAspect=1;aspect=fixed;image={uri};"
    )


def _http_get_text(url: str, timeout: float = 10.0, retries: int = 2) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    last_err: Optional[Exception] = None
    for attempt in range(max(1, retries)):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                data = resp.read()
                return data.decode("utf-8", errors="replace")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            if isinstance(exc, urllib.error.HTTPError) and exc.code in (400, 404, 503):
                raise
            if attempt + 1 < retries:
                import time
                time.sleep(0.25)
    assert last_err is not None
    raise last_err


def search_iconify(
    query: str,
    *,
    prefixes: Sequence[str] = DEFAULT_PREFIXES,
    limit: int = 12,
    timeout: float = 10.0,
    api_base: str = ICONIFY_API_BASE,
) -> List[str]:
    """
    Search Iconify API for pure-vector icons matching `query` across `prefixes`.
    Returns a ranked list of `prefix:icon-name` identifiers (e.g. `carbon:cpu`).
    """
    q = (query or "").strip()
    if not q:
        raise ValueError("Search query must be non-empty.")
    params = {
        "query": q,
        "limit": str(max(1, min(64, int(limit)))),
    }
    clean_prefixes = [p.strip().lower() for p in prefixes if p.strip()]
    if clean_prefixes:
        params["prefixes"] = ",".join(clean_prefixes)
    url = f"{api_base.rstrip('/')}/search?{urllib.parse.urlencode(params)}"
    payload = json.loads(_http_get_text(url, timeout=timeout))
    icons = payload.get("icons", [])
    if not isinstance(icons, list):
        return []
    # Re-rank so preferred engineering prefixes appear first while preserving API order within prefix
    pref_rank = {p: idx for idx, p in enumerate(clean_prefixes)}
    return sorted(
        [str(ic) for ic in icons],
        key=lambda ic: pref_rank.get(ic.split(":", 1)[0].lower(), len(pref_rank)),
    )


def fetch_iconify_svg(
    icon_id: str,
    *,
    theme: str = "morandi_sigmod",
    role: str = "ink",
    size: int = 32,
    stroke_width: Optional[float] = 1.15,
    preserve_stroke_width: bool = False,
    timeout: float = 10.0,
    api_base: str = ICONIFY_API_BASE,
) -> str:
    """
    Fetch `<prefix>:<name>` from Iconify API, sanitize strictly to pure vector,
    recolor to `theme`/`role`, and normalize strokes to academic print weight.
    """
    if ":" not in icon_id:
        raise ValueError(f"Expected '<prefix>:<name>' (e.g., 'lucide:cpu'), got '{icon_id}'.")
    prefix, name = [part.strip() for part in icon_id.split(":", 1)]
    if not re.fullmatch(r"[a-z0-9-]+", prefix) or not re.fullmatch(r"[a-z0-9-]+", name):
        raise ValueError(f"Invalid Iconify identifier '{icon_id}'.")

    url = f"{api_base.rstrip('/')}/{prefix}/{name}.svg"
    raw_svg = _http_get_text(url, timeout=timeout)
    color = resolve_theme_color(theme=theme, role=role)
    return sanitize_and_recolor_svg(
        raw_svg,
        color=color,
        size=size,
        stroke_width=stroke_width,
        preserve_stroke_width=preserve_stroke_width,
    )


def _format_offline_fallback(context_query: str, err: Exception) -> str:
    suggestions = suggest_local_icons(context_query, limit=6)
    lines = [
        f"[fetch_iconify_svg] Offline / network fallback triggered ({type(err).__name__}: {err}).",
        "Use local zero-network pure-vector icons from `scripts/icon_library.py` (131 built-in icons):",
    ]
    for name, label in suggestions:
        lines.append(f"  - icon=\"{name}\"  ({label})")
    lines.append(
        "Or synthesize custom stacked plates offline via `icon_library.make_stacked_layer_svg(layers=3, shape='rect'|'iso')`."
    )
    return "\n".join(lines)


def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Search & fetch pure-vector open-source SVG icons from Iconify, "
        "sanitized and recolored to your active academic-drawio-figures theme."
    )
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--search",
        metavar="QUERY",
        help="Search Iconify catalog (e.g. 'cpu', 'neural network', 'database').",
    )
    mode.add_argument(
        "--fetch",
        metavar="PREFIX:NAME",
        help="Fetch and sanitize a specific Iconify icon (e.g. 'lucide:cpu', 'carbon:machine-learning-model').",
    )
    p.add_argument(
        "--prefix",
        default=",".join(DEFAULT_PREFIXES),
        help="Comma-separated Iconify collection prefixes for --search (default: carbon,ph,lucide,tabler; supports eos-icons, mdi, etc.).",
    )
    p.add_argument("--limit", type=int, default=12, help="Max results for --search (default: 12).")
    p.add_argument(
        "--theme",
        default="morandi_sigmod",
        help="Whole-paper palette_themes name (default: morandi_sigmod).",
    )
    p.add_argument(
        "--role",
        default="ink",
        help="Color role: ink|neutral|primary|secondary|accent|<color_family>|#RRGGBB (default: ink).",
    )
    p.add_argument("--size", type=int, default=32, help="Output SVG width/height in px (default: 32).")
    p.add_argument(
        "--stroke-width",
        type=float,
        default=1.15,
        help="Target academic print stroke width for stroked icons (default: 1.15).",
    )
    p.add_argument(
        "--preserve-stroke-width",
        action="store_true",
        help="Keep the source icon's original stroke-width instead of normalizing to --stroke-width.",
    )
    p.add_argument("--out", metavar="PATH", help="Write sanitized pure-vector SVG to PATH.")
    p.add_argument(
        "--drawio-style",
        action="store_true",
        help="Print ready-to-paste Draw.io `shape=image;...;image=data:image/svg+xml,...` style string.",
    )
    p.add_argument("--json", action="store_true", help="Emit JSON output (for scripting).")
    p.add_argument("--timeout", type=float, default=10.0, help="HTTP timeout in seconds (default: 10).")
    p.add_argument(
        "--api-base",
        default=ICONIFY_API_BASE,
        help=argparse.SUPPRESS,
    )
    return p


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    if args.search:
        prefixes = [s.strip() for s in args.prefix.split(",") if s.strip()]
        try:
            icons = search_iconify(
                args.search,
                prefixes=prefixes,
                limit=args.limit,
                timeout=args.timeout,
                api_base=args.api_base,
            )
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            print(_format_offline_fallback(args.search, exc), file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps({"query": args.search, "prefixes": prefixes, "icons": icons}, indent=2))
        else:
            if not icons:
                print(f"No Iconify matches for '{args.search}' in [{','.join(prefixes)}].")
                sugg = suggest_local_icons(args.search, limit=5)
                if sugg:
                    print("Local icon_library.py alternatives:")
                    for n, lbl in sugg:
                        print(f"  - {n}: {lbl}")
            else:
                for ic in icons:
                    print(ic)
        return 0

    # --fetch mode
    try:
        svg = fetch_iconify_svg(
            args.fetch,
            theme=args.theme,
            role=args.role,
            size=args.size,
            stroke_width=args.stroke_width,
            preserve_stroke_width=args.preserve_stroke_width,
            timeout=args.timeout,
            api_base=args.api_base,
        )
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(_format_offline_fallback(args.fetch.split(":")[-1], exc), file=sys.stderr)
        return 2
    except ValueError as exc:
        print(f"[fetch_iconify_svg] Error: {exc}", file=sys.stderr)
        return 1

    style_str = svg_to_drawio_style(svg)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(svg, encoding="utf-8")

    if args.json:
        print(
            json.dumps(
                {
                    "icon": args.fetch,
                    "theme": args.theme,
                    "role": args.role,
                    "color": resolve_theme_color(args.theme, args.role),
                    "out": args.out,
                    "svg": svg,
                    "drawio_style": style_str,
                },
                indent=2,
            )
        )
    elif args.drawio_style:
        print(style_str)
    elif args.out:
        print(f"Saved sanitized pure-vector SVG ({len(svg)} bytes) -> {args.out}")
    else:
        print(svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
