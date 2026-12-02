#!/usr/bin/env python3
"""
exp_plot_toolkit.py (v13) — Unified Top-Conference SIGMOD/VLDB Matplotlib Toolkit
with Anti-Whitespace Bloat & Information-Density Auditing.

Draws ALL colors directly from `palette_themes.py` (Single Source of Truth shared with
`drawio_toolkit.py` and `icon_library.py`) so architecture diagrams, 111 SVG icons, and
Matplotlib experimental plots share ONE continuous, harmonious tonal ramp with ZERO
contrast shock across 6 switchable themes x 12 color families!

Usage:
  from exp_plot_toolkit import (
      EXP_PALETTE as P, EA_PALETTE, SERIES_CYCLE, set_paper_theme,
      get_series_cycle, configure_sigmod_rc, style_sigmod_axis,
      clean_mask, add_better_arrow, set_bottom_subcaption,
      apply_tight_academic_layout, tighten_ylim,
      save_and_audit_exp_pdf, audit_figure_density,
      audit_paper_color_harmony,
  )
  set_paper_theme("morandi_sigmod")
"""

from __future__ import annotations

import argparse
import re
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler
from PIL import Image

try:
    from palette_themes import (
        COLOR_FAMILIES,
        EA_PALETTE,
        EXP_PALETTE,
        SERIES_CYCLE,
        SERIES_LINE_CYCLE,
        THEME_NAMES,
        THEMES,
        audit_paper_color_harmony,
        get_active_theme,
        get_series_cycle,
        list_themes,
        set_paper_theme,
    )
except ImportError:
    import importlib.util as _ilu
    _pt_spec = _ilu.spec_from_file_location("palette_themes", Path(__file__).resolve().parent / "palette_themes.py")
    assert _pt_spec and _pt_spec.loader
    _pt_mod = _ilu.module_from_spec(_pt_spec)
    _pt_spec.loader.exec_module(_pt_mod)
    COLOR_FAMILIES = _pt_mod.COLOR_FAMILIES
    EA_PALETTE = _pt_mod.EA_PALETTE
    EXP_PALETTE = _pt_mod.EXP_PALETTE
    SERIES_CYCLE = _pt_mod.SERIES_CYCLE
    SERIES_LINE_CYCLE = _pt_mod.SERIES_LINE_CYCLE
    THEME_NAMES = _pt_mod.THEME_NAMES
    THEMES = _pt_mod.THEMES
    audit_paper_color_harmony = _pt_mod.audit_paper_color_harmony
    get_active_theme = _pt_mod.get_active_theme
    get_series_cycle = _pt_mod.get_series_cycle
    list_themes = _pt_mod.list_themes
    set_paper_theme = _pt_mod.set_paper_theme


# Pre-tuned 4-channel line styles (weight + marker edge + zorder)
STYLE_OURS = dict(linewidth=2.0, markersize=4.4, markeredgecolor="#FFFFFF", markeredgewidth=0.55, zorder=6)
STYLE_BASE = dict(linewidth=1.35, markersize=3.7, markeredgecolor="#FFFFFF", markeredgewidth=0.45, zorder=4)
STYLE_ALERT = dict(linewidth=1.75, markersize=4.1, markeredgecolor="#FFFFFF", markeredgewidth=0.50, zorder=5)


def configure_sigmod_rc(scale: float = 1.0, theme: Optional[str] = None) -> None:
    """Configure 1:1 physical-inch SIGMOD/VLDB typography & active theme prop_cycle."""
    if theme is not None:
        set_paper_theme(theme)
    plt.rcParams.update({
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "mathtext.fontset": "dejavusans",
        "text.color": EXP_PALETTE["ink"],
        "axes.labelcolor": EXP_PALETTE["ink"],
        "axes.prop_cycle": cycler(color=list(SERIES_CYCLE)),
        "xtick.color": EXP_PALETTE["spine"],
        "ytick.color": EXP_PALETTE["spine"],
        "axes.edgecolor": EXP_PALETTE["spine"],
        "axes.linewidth": 0.78,
        "xtick.major.width": 0.72,
        "ytick.major.width": 0.72,
        "xtick.major.size": 2.6,
        "ytick.major.size": 2.6,
        "xtick.direction": "out",
        "ytick.direction": "out",
        "font.size": 7.0 * scale,
        "axes.titlesize": 7.6 * scale,
        "axes.titleweight": "bold",
        "axes.labelsize": 7.1 * scale,
        "axes.labelweight": "bold",
        "xtick.labelsize": 6.5 * scale,
        "ytick.labelsize": 6.5 * scale,
        "legend.fontsize": 6.2 * scale,
        "legend.frameon": False,
        "grid.color": EXP_PALETTE["grid"],
        "grid.linestyle": "--",
        "grid.linewidth": 0.55,
        "grid.alpha": 0.80,
        "axes.axisbelow": True,
        "figure.facecolor": "#FFFFFF",
        "axes.facecolor": "#FFFFFF",
        "lines.linewidth": 1.6,
        "lines.markersize": 4.0,
        "hatch.linewidth": 0.55,
    })


def style_sigmod_axis(ax, grid_axis: str = "y") -> None:
    """Despine top/right and apply calm active-theme SIGMOD/VLDB grid & spine cadence."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(EXP_PALETTE["spine"])
    ax.spines["bottom"].set_color(EXP_PALETTE["spine"])
    ax.spines["left"].set_linewidth(0.78)
    ax.spines["bottom"].set_linewidth(0.78)
    if grid_axis != "none":
        ax.grid(True, axis=grid_axis, linestyle="--", alpha=0.80, color=EXP_PALETTE["grid"], linewidth=0.55, zorder=0)
    else:
        ax.grid(False)
    ax.set_axisbelow(True)


def clean_mask(fc: str = "#FFFFFF", ec: str = "none", lw: float = 0.0, pad: float = 0.12, alpha: float = 0.90) -> Dict[str, Any]:
    """Subtle borderless (or whisper-thin) text mask — replaces heavy colored callout boxes."""
    return dict(boxstyle=f"round,pad={pad}", facecolor=fc, edgecolor=ec, linewidth=lw, alpha=alpha)


def add_better_arrow(ax, direction: str = "up", corner: str = "top_right", fontsize: float = 6.0) -> None:
    """Add a BtrBlocks-style unobtrusive '↑ higher better' / '↓ lower better' directional cue."""
    sym = {"up": "↑ higher better", "down": "↓ lower better", "up_right": "↗ better", "down_left": "↙ better"}.get(direction, direction)
    pos = {
        "top_right": (0.98, 0.96, "right", "top"),
        "top_left": (0.02, 0.96, "left", "top"),
        "bottom_right": (0.98, 0.04, "right", "bottom"),
        "bottom_left": (0.02, 0.04, "left", "bottom"),
    }[corner]
    ax.text(
        pos[0], pos[1], sym, transform=ax.transAxes, ha=pos[2], va=pos[3],
        fontsize=fontsize, fontweight="bold", color=EXP_PALETTE["ink_sub"],
        bbox=clean_mask(pad=0.08, alpha=0.82), zorder=7,
    )


def set_bottom_subcaption(
    ax,
    subcaption: str,
    xlabel: Optional[str] = None,
    fontsize: float = 6.7,
    labelpad: float = 4.5,
) -> None:
    """Place a multi-panel subfigure title strictly BELOW the subplot (never via ax.set_title on top)."""
    text = f"{xlabel}\n{subcaption}" if xlabel else subcaption
    ax.set_title("")
    ax.set_xlabel(text, fontsize=fontsize, fontweight="bold", color=EXP_PALETTE["ink"], labelpad=labelpad)


def apply_tight_academic_layout(
    fig: plt.Figure,
    *,
    wspace: float = 0.24,
    hspace: float = 0.22,
    top_legend_rows: int = 0,
    left: float = 0.068,
    right: float = 0.992,
    bottom: float = 0.19,
    top: Optional[float] = None,
) -> Dict[str, float]:
    """
    Apply v13 Anti-Whitespace-Bloat spacing to compact 2-column academic figures (2.0-2.45 in tall).

    Eliminates bloated outer white borders, oversized wspace gaps, and tall asymmetric top bands.
    Pair with `save_and_audit_exp_pdf(..., tight=True, pad_inches=0.02)`.
    """
    if top is None:
        if top_legend_rows <= 0:
            top = 0.965
        elif top_legend_rows == 1:
            top = 0.875
        else:
            top = max(0.78, 0.875 - 0.065 * (top_legend_rows - 1))
    params = dict(left=left, right=right, bottom=bottom, top=top, wspace=wspace, hspace=hspace)
    fig.subplots_adjust(**params)
    return params


def tighten_ylim(
    ax,
    y_max: Optional[float] = None,
    y_min: Optional[float] = None,
    *,
    headroom: float = 1.16,
    include_zero: bool = True,
) -> Tuple[float, float]:
    """
    Enforce v13 y-axis headroom discipline (1.12-1.20x data peak) to prevent >25% empty sky above bars/curves.
    """
    cur_lo, cur_hi = ax.get_ylim()
    hi = float(y_max) * float(headroom) if y_max is not None else cur_hi
    if y_min is not None:
        lo = float(y_min)
    elif include_zero:
        lo = 0.0
    else:
        lo = cur_lo
    ax.set_ylim(lo, hi)
    return (lo, hi)


def _largest_zero_rect_2d(grid: np.ndarray) -> Tuple[float, Tuple[int, int, int, int]]:
    """Find largest contiguous False (empty) rectangle in a 2D boolean array (O(R*C))."""
    H, W = grid.shape
    if H == 0 or W == 0:
        return 0.0, (0, 0, 0, 0)
    heights = np.zeros(W, dtype=np.int32)
    best_area = 0
    best_box = (0, 0, 0, 0)
    for r in range(H):
        heights = np.where(grid[r], 0, heights + 1)
        stack: List[Tuple[int, int]] = []
        for c in range(W + 1):
            cur_h = int(heights[c]) if c < W else 0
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


def audit_figure_density(
    path: Union[str, Path],
    *,
    dpi: int = 150,
    max_outer_margin_frac: float = 0.11,
    max_top_asymmetry_frac: float = 0.075,
    max_dead_rect_frac: float = 0.095,
    max_empty_tile_frac: float = 0.25,
    max_low_ink_tile_frac: float = 0.30,
) -> Dict[str, Any]:
    """
    v13 Pixel-Accurate Anti-Whitespace-Bloat & Information-Density Auditor for PDF & PNG figures.

    Measures four resolution-invariant density signals on rendered RGB pixels:
      1. outer_margin_frac: blank outer border waste outside tight content bbox (export with pad_inches=0.02!).
      2. top_asymmetry_frac: max vertical void gap across horizontal halves/thirds at the top edge
         (catches asymmetric multi-row per-subplot legends leaving an empty void band over sibling panels!).
      3. max_dead_rect_frac: largest contiguous ink-free rectangle inside tight content bbox on a
         resolution-invariant coarse grid of true foreground ink (catches >25% empty sky / hollow boxes).
      4. empty_tile_frac & low_ink_tile_frac: fraction of 6x12 interior macro-tiles with <1% / <2%
         strong foreground pixel ink (line-plot safe while catching genuinely dead empty quadrants).

    Returns a JSON-serializable dict with `status` ("PASS" | "WARN"), `whitespace_bloat_warning`,
    `warnings`, and actionable `suggestions`.
    """
    p = Path(path)
    width_in: Optional[float] = None
    height_in: Optional[float] = None
    if p.suffix.lower() == ".pdf":
        doc = fitz.open(str(p))
        try:
            pg = doc[0]
            width_in = round(float(pg.rect.width) / 72.0, 2)
            height_in = round(float(pg.rect.height) / 72.0, 2)
            pix = pg.get_pixmap(dpi=dpi, alpha=False)
            arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, 3).astype(np.int16)
        finally:
            doc.close()
    else:
        im = Image.open(p).convert("RGB")
        arr = np.asarray(im, dtype=np.int16)

    H, W, _ = arr.shape
    any_nw = np.any(arr < 250, axis=2)
    rows = np.where(any_nw.any(axis=1))[0]
    cols = np.where(any_nw.any(axis=0))[0]
    if len(rows) == 0 or len(cols) == 0:
        return {
            "file": p.name,
            "status": "WARN",
            "whitespace_bloat_warning": True,
            "warnings": ["blank_figure"],
            "suggestions": ["Figure contains no visible ink."],
            "width_in": width_in,
            "height_in": height_in,
            "outer_margin_frac": 1.0,
            "top_asymmetry_frac": 1.0,
            "coarse_fg_coverage": 0.0,
            "max_dead_rect_frac": 1.0,
            "empty_tile_frac": 1.0,
            "low_ink_tile_frac": 1.0,
            "raw_ink_ratio": 0.0,
        }

    r0, r1 = int(rows[0]), int(rows[-1])
    c0, c1 = int(cols[0]), int(cols[-1])
    top_m = float(r0) / float(H)
    bot_m = float(H - 1 - r1) / float(H)
    left_m = float(c0) / float(W)
    right_m = float(W - 1 - c1) / float(W)
    outer_margin_frac = 1.0 - float((r1 - r0 + 1) * (c1 - c0 + 1)) / float(H * W)

    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    chroma = arr.max(axis=2) - arr.min(axis=2)
    # Exclude pure white (#FFFFFF) and pale neutral container washes (#F7F7F5 / #F9F8F6)
    fg_ink = (lum < 215) | (chroma >= 16)

    tight_nw = any_nw[r0:r1 + 1, c0:c1 + 1]
    tight_fg = fg_ink[r0:r1 + 1, c0:c1 + 1]
    tH, tW = tight_nw.shape

    def _band_top_asymmetry(mask: np.ndarray, n_bands: int) -> Tuple[float, List[float]]:
        tops: List[float] = []
        for i in range(n_bands):
            x0 = int(tW * i / n_bands)
            x1 = int(tW * (i + 1) / n_bands)
            br = np.where(mask[:, x0:x1].any(axis=1))[0]
            tops.append(round(float(br[0]) / float(tH), 3) if len(br) else 1.0)
        return float(max(tops) - min(tops)), tops

    ag2, bands2 = _band_top_asymmetry(tight_nw, 2)
    ag3, bands3 = _band_top_asymmetry(tight_nw, 3)
    top_asymmetry_frac = float(max(ag2, ag3))

    # Resolution-invariant coarse occupancy grid (~36 cells along shorter dimension)
    cell = max(3, int(round(min(tH, tW) / 36.0)))
    gh, gw = max(1, tH // cell), max(1, tW // cell)
    coarse_grid = tight_fg[:gh * cell, :gw * cell].reshape(gh, cell, gw, cell).any(axis=(1, 3))
    coarse_fg_cov = float(coarse_grid.mean())
    dead_rect_frac, (dr0, dc0, dr1, dc1) = _largest_zero_rect_2d(coarse_grid)
    dead_norm_bbox = (
        round(float(dc0) / float(gw), 3),
        round(float(dr0) / float(gh), 3),
        round(float(dc1) / float(gw), 3),
        round(float(dr1) / float(gh), 3),
    )

    # 6x12 interior macro-tile pixel ink density (line-plot safe, catches truly empty quadrants)
    mR, mC = 6, 12
    tile_means: List[float] = []
    for rr in range(mR):
        yA, yB = int(tH * rr / mR), int(tH * (rr + 1) / mR)
        for cc in range(mC):
            xA, xB = int(tW * cc / mC), int(tW * (cc + 1) / mC)
            blk = tight_fg[yA:yB, xA:xB]
            tile_means.append(float(blk.mean()) if blk.size else 0.0)
    empty_tile_frac = float(sum(1 for m in tile_means if m < 0.01)) / float(len(tile_means))
    low_ink_tile_frac = float(sum(1 for m in tile_means if m < 0.02)) / float(len(tile_means))
    raw_ink_ratio = float(tight_fg.mean())

    warnings: List[str] = []
    suggestions: List[str] = []
    if outer_margin_frac > max_outer_margin_frac:
        warnings.append(f"outer_margin_bloat({outer_margin_frac:.3f}>{max_outer_margin_frac:.2f})")
        suggestions.append(
            "Export with tight bounding box (`tight=True, pad_inches=0.02`) and call "
            "`apply_tight_academic_layout(fig)` to strip excess outer borders."
        )
    if top_asymmetry_frac > max_top_asymmetry_frac:
        warnings.append(f"asymmetric_top_band({top_asymmetry_frac:.3f}>{max_top_asymmetry_frac:.3f})")
        suggestions.append(
            f"Eliminate asymmetric top whitespace band (3-band tops={bands3}): replace multi-row "
            "per-panel top legend with a single-row flush-top shared legend or embed inside an empty axis corner."
        )
    if dead_rect_frac > max_dead_rect_frac:
        warnings.append(f"interior_dead_zone({dead_rect_frac:.3f}>{max_dead_rect_frac:.3f})")
        suggestions.append(
            f"Shrink contiguous empty dead zone at norm bbox {dead_norm_bbox}: tighten ylim headroom to "
            "1.12-1.20x peak, remove tall vertical reference arrows, or compact panel height to 2.0-2.45 in."
        )
    if empty_tile_frac > max_empty_tile_frac or low_ink_tile_frac > max_low_ink_tile_frac:
        warnings.append(
            f"low_interior_density(empty={empty_tile_frac:.3f},low={low_ink_tile_frac:.3f})"
        )
        suggestions.append(
            "Increase information density: reduce figure height (2.0-2.45 in), tighten wspace (0.18-0.28), "
            "embed legends in natural empty quadrants, or add concise inline bar/curve value annotations."
        )

    return {
        "file": p.name,
        "status": "WARN" if warnings else "PASS",
        "whitespace_bloat_warning": bool(warnings),
        "warnings": warnings,
        "suggestions": suggestions,
        "width_in": width_in,
        "height_in": height_in,
        "outer_margin_frac": round(outer_margin_frac, 3),
        "margins": {
            "top": round(top_m, 3),
            "bottom": round(bot_m, 3),
            "left": round(left_m, 3),
            "right": round(right_m, 3),
        },
        "top_asymmetry_frac": round(top_asymmetry_frac, 3),
        "top_bands_2": bands2,
        "top_bands_3": bands3,
        "coarse_fg_coverage": round(coarse_fg_cov, 3),
        "max_dead_rect_frac": round(float(dead_rect_frac), 3),
        "dead_rect_norm_bbox": dead_norm_bbox,
        "empty_tile_frac": round(empty_tile_frac, 3),
        "low_ink_tile_frac": round(low_ink_tile_frac, 3),
        "raw_ink_ratio": round(raw_ink_ratio, 3),
    }


def save_and_audit_exp_pdf(
    fig: plt.Figure,
    out_pdf: Path,
    preview_png: Optional[Path] = None,
    dpi: int = 240,
    tight: bool = False,
    pad_inches: float = 0.02,
    allow_top_panel_title: bool = False,
    run_density_audit: bool = False,
) -> Dict[str, Any]:
    """Save 1-page pure-vector PDF, enforce bottom-only subcaptions, assert 0 raster images, and audit printed font sizes via PyMuPDF."""
    if not allow_top_panel_title and len(fig.axes) >= 2:
        top_titles = [ax.get_title().strip() for ax in fig.axes if ax.get_title().strip()]
        assert not top_titles, (
            f"{out_pdf.name}: top_subcaption_warning — multi-panel subfigure titles MUST sit BELOW each subplot "
            f"via ax.set_xlabel(...) or set_bottom_subcaption(...), never via ax.set_title(...) on top! "
            f"Offending top titles: {top_titles}"
        )
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    save_kw = dict(format="pdf")
    if tight:
        save_kw.update(bbox_inches="tight", pad_inches=pad_inches)
    fig.savefig(out_pdf, **save_kw)
    if preview_png is not None:
        preview_png.parent.mkdir(parents=True, exist_ok=True)
        png_kw = dict(format="png", dpi=dpi)
        if tight:
            png_kw.update(bbox_inches="tight", pad_inches=pad_inches)
        fig.savefig(preview_png, **png_kw)
    plt.close(fig)

    raw = out_pdf.read_bytes()
    doc = fitz.open(str(out_pdf))
    try:
        assert len(doc) == 1, f"{out_pdf.name}: expected 1 page, got {len(doc)}"
        pg = doc[0]
        n_img = len(pg.get_images())
        raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))
        assert n_img == 0 and raw_img == 0, f"{out_pdf.name}: raster image detected (fitz={n_img}, raw={raw_img})"
        w_in = pg.rect.width / 72.0
        scale = min(1.0, 7.0 / w_in) if w_in > 4.2 else min(1.0, 3.33 / w_in)
        f_sizes = []
        for blk in pg.get_text("dict")["blocks"]:
            if blk["type"] != 0:
                continue
            for ln in blk["lines"]:
                for sp in ln["spans"]:
                    if sp["text"].strip():
                        f_sizes.append(sp["size"] * scale)
        med_pt = round(statistics.median(f_sizes), 2) if f_sizes else 0.0
        min_pt = round(min(f_sizes), 2) if f_sizes else 0.0
        info = {
            "file": out_pdf.name,
            "theme": get_active_theme(),
            "width_in": round(w_in, 2),
            "height_in": round(pg.rect.height / 72.0, 2),
            "pdf_images": 0,
            "med_font_pt": med_pt,
            "min_font_pt": min_pt,
            "drawings": len(pg.get_drawings()),
        }
    finally:
        doc.close()
    if run_density_audit:
        info["density_audit"] = audit_figure_density(out_pdf)
    print(f"[PASS] {info['file']:28s} | {info['theme']:14s} | {info['width_in']:.2f}x{info['height_in']:.2f}in | med={info['med_font_pt']:.2f}pt min={info['min_font_pt']:.2f}pt | img=0")
    return info


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="exp_plot_toolkit v13 CLI — Figure Density & Whitespace Auditor")
    ap.add_argument("--audit-density", nargs="+", type=Path, required=True, help="PDF or PNG figure paths to audit.")
    args = ap.parse_args()
    any_warn = False
    for fp in args.audit_density:
        res = audit_figure_density(fp)
        tag = "PASS" if not res["whitespace_bloat_warning"] else "WARN"
        if res["whitespace_bloat_warning"]:
            any_warn = True
        print(
            f"[{tag}] {res['file']:36s} | outer={res['outer_margin_frac']:.3f} | "
            f"asym_top={res['top_asymmetry_frac']:.3f} | max_dead={res['max_dead_rect_frac']:.3f} | "
            f"empty={res['empty_tile_frac']:.3f} | low={res['low_ink_tile_frac']:.3f} | "
            f"warnings={res['warnings']}"
        )
    raise SystemExit(1 if any_warn else 0)
