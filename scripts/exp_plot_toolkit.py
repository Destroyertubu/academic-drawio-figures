#!/usr/bin/env python3
"""
exp_plot_toolkit.py (v17) — Unified Top-Conference SIGMOD/VLDB/Nature/NeurIPS
Matplotlib Toolkit (信·达·雅): Weissgerber Statistical Honesty, Wattenberg/Distill
Embedding Manifolds, Crameri Block-Partitioned Similarity Matrices, Pure-Vector
Anatomical Cortical Maps, Rougier Area-Honest Bubbles & Medium Adaptation.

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
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple, Union

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.path as mpath
import matplotlib.pyplot as plt
import numpy as np
from cycler import cycler
from PIL import Image

try:
    from palette_themes import (
        COLOR_FAMILIES,
        EA_PALETTE,
        EXP_PALETTE,
        SCIENTIFIC_COLORMAPS,
        SERIES_CYCLE,
        SERIES_LINE_CYCLE,
        THEME_NAMES,
        THEMES,
        audit_colormap_cvd_and_luminance,
        audit_paper_color_harmony,
        get_active_theme,
        get_medium_profile,
        get_scientific_cmap,
        get_series_cycle,
        list_themes,
        recommend_colormap,
        sample_scientific_cmap,
        set_paper_theme,
        simulate_cvd_hex,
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
    SCIENTIFIC_COLORMAPS = _pt_mod.SCIENTIFIC_COLORMAPS
    SERIES_CYCLE = _pt_mod.SERIES_CYCLE
    SERIES_LINE_CYCLE = _pt_mod.SERIES_LINE_CYCLE
    THEME_NAMES = _pt_mod.THEME_NAMES
    THEMES = _pt_mod.THEMES
    audit_colormap_cvd_and_luminance = _pt_mod.audit_colormap_cvd_and_luminance
    audit_paper_color_harmony = _pt_mod.audit_paper_color_harmony
    get_active_theme = _pt_mod.get_active_theme
    get_medium_profile = _pt_mod.get_medium_profile
    get_scientific_cmap = _pt_mod.get_scientific_cmap
    get_series_cycle = _pt_mod.get_series_cycle
    list_themes = _pt_mod.list_themes
    recommend_colormap = _pt_mod.recommend_colormap
    sample_scientific_cmap = _pt_mod.sample_scientific_cmap
    set_paper_theme = _pt_mod.set_paper_theme
    simulate_cvd_hex = _pt_mod.simulate_cvd_hex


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


# ==============================================================================
# v17 「信·达·雅」 STATISTICAL HONESTY, EMBEDDING MANIFOLDS, SIMILARITY MATRICES,
# PURE-VECTOR CORTICAL MAPS & ROUGIER PERCEPTUAL/MEDIUM ADAPTATION
# ==============================================================================

def _resolve_cmap_obj(cmap: Any):
    """Resolve a Crameri `SCIENTIFIC_COLORMAPS` name (including `*_r`), Matplotlib name, or Colormap."""
    if isinstance(cmap, mcolors.Colormap):
        return cmap
    if isinstance(cmap, str):
        nm = cmap.strip()
        base = nm[:-2] if (nm.endswith("_r") and nm[:-2] in SCIENTIFIC_COLORMAPS) else nm
        if base in SCIENTIFIC_COLORMAPS:
            return get_scientific_cmap(nm)
        return plt.get_cmap(nm)
    if isinstance(cmap, (list, tuple)):
        return mcolors.LinearSegmentedColormap.from_list("custom_scientific", list(cmap), N=256)
    return get_scientific_cmap("batlow")


def _darken_hex(hx: str, factor: float = 0.72) -> str:
    rgb = mcolors.to_rgb(hx)
    return mcolors.to_hex((rgb[0] * factor, rgb[1] * factor, rgb[2] * factor)).upper()


def _relative_luminance(rgba: Sequence[float]) -> float:
    def _lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * _lin(float(rgba[0])) + 0.7152 * _lin(float(rgba[1])) + 0.0722 * _lin(float(rgba[2]))


def _resolve_group_colors(keys: Sequence[Any], palette: Any = None, default_kind: str = "bar") -> List[str]:
    n = max(1, len(keys))
    if palette is None:
        return get_series_cycle(n, kind=default_kind)
    if isinstance(palette, str):
        base = palette[:-2] if (palette.endswith("_r") and palette[:-2] in SCIENTIFIC_COLORMAPS) else palette
        if base in SCIENTIFIC_COLORMAPS:
            spec = SCIENTIFIC_COLORMAPS[base]
            if spec["kind"] == "categorical":
                st = spec["stops"]
                return [st[i % len(st)] for i in range(n)]
            return [sample_scientific_cmap(palette, i / float(max(1, n - 1))) for i in range(n)]
        cm = plt.get_cmap(palette)
        return [mcolors.to_hex(cm(i / float(max(1, n - 1)))).upper() for i in range(n)]
    if isinstance(palette, Mapping):
        fallback = get_series_cycle(n, kind=default_kind)
        return [str(palette.get(k, fallback[i])) for i, k in enumerate(keys)]
    seq = list(palette)
    if not seq:
        return get_series_cycle(n, kind=default_kind)
    return [str(seq[i % len(seq)]) for i in range(n)]


def _kde_1d_gaussian(vals: np.ndarray, grid: np.ndarray) -> np.ndarray:
    """Pure-NumPy Silverman 1D Gaussian KDE (zero hard SciPy dependency, smooth & exact)."""
    n = len(vals)
    if n < 2:
        return np.ones_like(grid)
    std = float(np.std(vals, ddof=1))
    iqr = float(np.percentile(vals, 75) - np.percentile(vals, 25))
    sigma = min(std, iqr / 1.34) if (iqr > 1e-9 and std > 1e-9) else max(std, 1e-6)
    bw = max(1e-5, 0.9 * sigma * (n ** (-0.2)))
    diff = (grid[:, None] - vals[None, :]) / bw
    dens = np.exp(-0.5 * diff * diff).mean(axis=1) / (bw * np.sqrt(2.0 * np.pi))
    return dens


def _kde_2d_gaussian(xy: np.ndarray, gx: np.ndarray, gy: np.ndarray) -> np.ndarray:
    """Fast 2D Scott-bandwidth Gaussian KDE evaluated on meshgrid `(gx, gy)` in pure NumPy."""
    n = xy.shape[0]
    if n < 5:
        return np.zeros_like(gx)
    sx = max(float(np.std(xy[:, 0], ddof=1)), 1e-4) * (n ** (-1.0 / 6.0)) * 1.15
    sy = max(float(np.std(xy[:, 1], ddof=1)), 1e-4) * (n ** (-1.0 / 6.0)) * 1.15
    dx = (gx.ravel()[:, None] - xy[None, :, 0]) / sx
    dy = (gy.ravel()[:, None] - xy[None, :, 1]) / sy
    z = np.exp(-0.5 * (dx * dx + dy * dy)).mean(axis=1)
    return z.reshape(gx.shape)


def _add_pure_vector_colorbar(
    ax,
    cmap_obj: mcolors.Colormap,
    vmin: float,
    vmax: float,
    *,
    label: Optional[str] = None,
    orientation: str = "vertical",
    n_steps: int = 96,
    fraction: float = 0.046,
    pad: float = 0.035,
    fontsize: float = 6.0,
):
    """
    Create a 100% pure-vector stepped colorbar (`pcolormesh` with `shading='flat', rasterized=False`)
    guaranteeing `0` `/Subtype /Image` streams in PDF and `0` `<image>` elements in SVG!
    """
    from mpl_toolkits.axes_grid1 import make_axes_locatable

    divider = make_axes_locatable(ax)
    if orientation == "horizontal":
        cax = divider.append_axes("bottom", size=f"{max(3.5, fraction * 100.0):.1f}%", pad=pad)
        edges = np.linspace(vmin, vmax, n_steps + 1)
        vals = 0.5 * (edges[:-1] + edges[1:])[None, :]
        cax.pcolormesh(
            edges, [0.0, 1.0], vals,
            cmap=cmap_obj, vmin=vmin, vmax=vmax,
            shading="flat", rasterized=False, edgecolors="face", linewidth=0.2,
        )
        cax.set_xlim(vmin, vmax)
        cax.set_ylim(0.0, 1.0)
        cax.set_yticks([])
        cax.tick_params(axis="x", labelsize=fontsize, length=2.2, width=0.65, pad=1.5)
        if label:
            cax.set_xlabel(label, fontsize=fontsize + 0.2, fontweight="bold", color=EXP_PALETTE["ink"], labelpad=2.0)
    else:
        cax = divider.append_axes("right", size=f"{max(3.8, fraction * 100.0):.1f}%", pad=pad)
        edges = np.linspace(vmin, vmax, n_steps + 1)
        vals = 0.5 * (edges[:-1] + edges[1:])[:, None]
        cax.pcolormesh(
            [0.0, 1.0], edges, vals,
            cmap=cmap_obj, vmin=vmin, vmax=vmax,
            shading="flat", rasterized=False, edgecolors="face", linewidth=0.2,
        )
        cax.set_xlim(0.0, 1.0)
        cax.set_ylim(vmin, vmax)
        cax.set_xticks([])
        cax.yaxis.tick_right()
        cax.yaxis.set_label_position("right")
        cax.tick_params(axis="y", labelsize=fontsize, length=2.2, width=0.65, pad=1.8)
        if label:
            cax.set_ylabel(label, fontsize=fontsize + 0.2, fontweight="bold", color=EXP_PALETTE["ink"], labelpad=4.0)

    for sp in cax.spines.values():
        sp.set_visible(True)
        sp.set_color(EXP_PALETTE["spine"])
        sp.set_linewidth(0.60)
    return cax


def plot_raincloud_or_dot_box(
    ax,
    data_dict: Union[Mapping[str, Sequence[float]], Sequence[Tuple[str, Sequence[float]]]],
    palette: Any = None,
    show_half_violin: bool = True,
    show_box: bool = True,
    show_dots: bool = True,
    jitter: float = 0.11,
    orientation: str = "vertical",
    seed: int = 42,
    *,
    violin_width: float = 0.32,
    box_width: float = 0.12,
    dot_size: float = 19.0,
    dot_alpha: float = 0.86,
    show_mean: bool = True,
    annotate_n: bool = False,
) -> Dict[str, Any]:
    """
    「信」 Weissgerber et al. (PLOS Biology 2015) Distribution-Unmasking Raincloud / Dot-Box Plot.

    Replaces opaque Mean±SE bars with raw individual observations, slim median/IQR boxes,
    and optional smooth pure-vector KDE half-violins to unmask bimodal, skewed, outlier,
    and small/unequal-n distributions. 100% pure vector in PDF & SVG.
    """
    items = list(data_dict.items()) if isinstance(data_dict, Mapping) else list(data_dict)
    if not items:
        raise ValueError("data_dict must contain at least one group.")

    labels = [str(k) for k, _ in items]
    arrays = [np.asarray(v, dtype=float) for _, v in items]
    arrays = [a[np.isfinite(a)] for a in arrays]
    colors = _resolve_group_colors(labels, palette=palette, default_kind="bar")
    strokes = [_darken_hex(c, 0.72) for c in colors]

    is_vert = (orientation or "vertical").strip().lower().startswith("v")
    style_sigmod_axis(ax, grid_axis="y" if is_vert else "x")
    rng = np.random.default_rng(seed)

    positions = np.arange(len(items), dtype=float)
    medians: List[float] = []
    means: List[float] = []
    iqrs: List[Tuple[float, float]] = []
    ns: List[int] = []

    for idx, (lbl, vals, fill_c, line_c) in enumerate(zip(labels, arrays, colors, strokes)):
        pos = float(positions[idx])
        n = int(len(vals))
        ns.append(n)
        if n == 0:
            medians.append(float("nan"))
            means.append(float("nan"))
            iqrs.append((float("nan"), float("nan")))
            continue

        q25, med, q75 = (float(np.percentile(vals, p)) for p in (25, 50, 75))
        mu = float(np.mean(vals))
        medians.append(med)
        means.append(mu)
        iqrs.append((q25, q75))
        iqr_val = q75 - q25
        lo_cand = vals[vals >= q25 - 1.5 * iqr_val]
        hi_cand = vals[vals <= q75 + 1.5 * iqr_val]
        w_lo = float(lo_cand.min()) if len(lo_cand) else float(vals.min())
        w_hi = float(hi_cand.max()) if len(hi_cand) else float(vals.max())

        # Honest KDE half-violin only when n >= 4 (never fabricate smooth density for tiny n <= 3!)
        drew_violin = False
        if show_half_violin and n >= 4 and float(np.ptp(vals)) > 1e-9:
            drew_violin = True
            pad_v = 0.14 * float(np.ptp(vals))
            grid = np.linspace(float(vals.min()) - pad_v, float(vals.max()) + pad_v, 96)
            dens = _kde_1d_gaussian(vals, grid)
            d_max = float(dens.max())
            scaled = (dens / d_max) * violin_width if d_max > 0 else np.zeros_like(dens)
            base_off = 0.055 if (show_dots or show_box) else 0.0
            if is_vert:
                ax.fill_betweenx(
                    grid, pos + base_off, pos + base_off + scaled,
                    facecolor=fill_c, alpha=0.34, edgecolor="none", zorder=2,
                )
                ax.plot(pos + base_off + scaled, grid, color=line_c, linewidth=1.05, zorder=3)
                ax.plot([pos + base_off, pos + base_off], [grid[0], grid[-1]], color=line_c, linewidth=0.65, alpha=0.55, zorder=2)
            else:
                ax.fill_between(
                    grid, pos + base_off, pos + base_off + scaled,
                    facecolor=fill_c, alpha=0.34, edgecolor="none", zorder=2,
                )
                ax.plot(grid, pos + base_off + scaled, color=line_c, linewidth=1.05, zorder=3)
                ax.plot([grid[0], grid[-1]], [pos + base_off, pos + base_off], color=line_c, linewidth=0.65, alpha=0.55, zorder=2)

        if show_box:
            bw = box_width if drew_violin else max(0.26, box_width * 2.2)
            b_center = (pos - 0.015) if (drew_violin and show_dots) else pos
            box_alpha = 0.55 if drew_violin else 0.22
            if is_vert:
                rect = mpatches.FancyBboxPatch(
                    (b_center - bw / 2.0, q25), bw, max(1e-6, q75 - q25),
                    boxstyle="round,pad=0.0,rounding_size=0.015",
                    facecolor=mcolors.to_rgba(fill_c, box_alpha),
                    edgecolor=line_c, linewidth=0.95, zorder=4,
                )
                ax.add_patch(rect)
                ax.plot([b_center - bw / 2.0, b_center + bw / 2.0], [med, med], color=EXP_PALETTE["ink"], linewidth=1.55, zorder=5)
                ax.plot([b_center, b_center], [w_lo, q25], color=line_c, linewidth=0.90, zorder=3)
                ax.plot([b_center, b_center], [q75, w_hi], color=line_c, linewidth=0.90, zorder=3)
                cap = bw * 0.34
                ax.plot([b_center - cap, b_center + cap], [w_lo, w_lo], color=line_c, linewidth=0.85, zorder=3)
                ax.plot([b_center - cap, b_center + cap], [w_hi, w_hi], color=line_c, linewidth=0.85, zorder=3)
                if show_mean:
                    ax.scatter([b_center], [mu], marker="D", s=dot_size * 0.72, facecolor="#FFFFFF", edgecolor=EXP_PALETTE["ink"], linewidths=0.85, zorder=6)
            else:
                rect = mpatches.FancyBboxPatch(
                    (q25, b_center - bw / 2.0), max(1e-6, q75 - q25), bw,
                    boxstyle="round,pad=0.0,rounding_size=0.015",
                    facecolor=mcolors.to_rgba(fill_c, box_alpha),
                    edgecolor=line_c, linewidth=0.95, zorder=4,
                )
                ax.add_patch(rect)
                ax.plot([med, med], [b_center - bw / 2.0, b_center + bw / 2.0], color=EXP_PALETTE["ink"], linewidth=1.55, zorder=5)
                ax.plot([w_lo, q25], [b_center, b_center], color=line_c, linewidth=0.90, zorder=3)
                ax.plot([q75, w_hi], [b_center, b_center], color=line_c, linewidth=0.90, zorder=3)
                cap = bw * 0.34
                ax.plot([w_lo, w_lo], [b_center - cap, b_center + cap], color=line_c, linewidth=0.85, zorder=3)
                ax.plot([w_hi, w_hi], [b_center - cap, b_center + cap], color=line_c, linewidth=0.85, zorder=3)
                if show_mean:
                    ax.scatter([mu], [b_center], marker="D", s=dot_size * 0.72, facecolor="#FFFFFF", edgecolor=EXP_PALETTE["ink"], linewidths=0.85, zorder=6)

        if show_dots:
            dot_center = (pos - 0.19) if drew_violin else pos
            j_span = (jitter * 0.78) if drew_violin else jitter
            jit = rng.uniform(-j_span, j_span, size=n) if n > 1 else np.zeros(1)
            if is_vert:
                ax.scatter(
                    dot_center + jit, vals,
                    s=dot_size, c=fill_c, alpha=dot_alpha,
                    edgecolors="#FFFFFF", linewidths=0.50, zorder=5,
                )
            else:
                ax.scatter(
                    vals, dot_center + jit,
                    s=dot_size, c=fill_c, alpha=dot_alpha,
                    edgecolors="#FFFFFF", linewidths=0.50, zorder=5,
                )

    tick_labels = [
        (f"{lb}\n(n={n_i})" if (annotate_n and "n=" not in lb.lower()) else lb)
        for lb, n_i in zip(labels, ns)
    ]
    pad_lim = 0.52
    if is_vert:
        ax.set_xticks(positions)
        ax.set_xticklabels(tick_labels)
        ax.set_xlim(-pad_lim, len(items) - 1 + pad_lim)
    else:
        ax.set_yticks(positions)
        ax.set_yticklabels(tick_labels)
        ax.set_ylim(-pad_lim, len(items) - 1 + pad_lim)

    return {
        "labels": labels,
        "positions": positions.tolist(),
        "ns": ns,
        "medians": medians,
        "means": means,
        "iqrs": iqrs,
    }


def _relax_1d_positions(targets: Sequence[float], min_gap: float) -> List[float]:
    """Collision-free 1D vertical label relaxation preserving order."""
    n = len(targets)
    if n <= 1:
        return list(targets)
    order = sorted(range(n), key=lambda i: targets[i])
    pos = [float(targets[i]) for i in order]
    for _ in range(24):
        changed = False
        for k in range(n - 1):
            overlap = min_gap - (pos[k + 1] - pos[k])
            if overlap > 1e-6:
                pos[k] -= 0.5 * overlap
                pos[k + 1] += 0.5 * overlap
                changed = True
        if not changed:
            break
    out = [0.0] * n
    for rank, orig_idx in enumerate(order):
        out[orig_idx] = pos[rank]
    return out


def plot_paired_slopegraph(
    ax,
    before: Sequence[float],
    after: Sequence[float],
    labels: Optional[Sequence[str]] = None,
    cond_names: Tuple[str, str] = ("Baseline", "Ours"),
    highlight_direction: bool = True,
    show_summary: bool = True,
    *,
    higher_is_better: bool = True,
    up_color: Optional[str] = None,
    down_color: Optional[str] = None,
    neutral_color: Optional[str] = None,
    tol: float = 1e-6,
    show_delta_badge: bool = True,
) -> Dict[str, Any]:
    """
    「信」 Weissgerber Fig. 2 & Multi-Task AI / Causal-Intervention Paired Trajectory Slopegraph.

    Plots paired individual trajectories `(before_i -> after_i)` colored and styled by
    direction consistency so discordant regressions are never masked by an average bar.
    """
    b_arr = np.asarray(before, dtype=float)
    a_arr = np.asarray(after, dtype=float)
    if b_arr.shape != a_arr.shape or b_arr.ndim != 1 or len(b_arr) == 0:
        raise ValueError("before and after must be non-empty 1D sequences of equal length.")

    style_sigmod_axis(ax, grid_axis="y")
    c_good = up_color or EXP_PALETTE["ours_primary_line"]
    c_bad = down_color or EXP_PALETTE["alert_primary_line"]
    c_flat = neutral_color or EXP_PALETTE["baseline_mid"]

    # Subtle vertical condition anchor rules
    ax.axvline(0.0, color=EXP_PALETTE["rule"], linewidth=0.70, linestyle="-", zorder=1)
    ax.axvline(1.0, color=EXP_PALETTE["rule"], linewidth=0.70, linestyle="-", zorder=1)

    n = len(b_arr)
    n_improved = 0
    n_degraded = 0
    n_unchanged = 0
    line_colors: List[str] = []

    for i in range(n):
        delta = float(a_arr[i] - b_arr[i])
        improved = (delta > tol) if higher_is_better else (delta < -tol)
        degraded = (delta < -tol) if higher_is_better else (delta > tol)
        if improved:
            n_improved += 1
            col = c_good if highlight_direction else EXP_PALETTE["ours_primary_line"]
            ls = "-"
            lw = 1.35
            zo = 4
        elif degraded:
            n_degraded += 1
            col = c_bad if highlight_direction else EXP_PALETTE["ours_primary_line"]
            ls = "--" if highlight_direction else "-"
            lw = 1.45
            zo = 5
        else:
            n_unchanged += 1
            col = c_flat
            ls = ":"
            lw = 1.10
            zo = 3
        line_colors.append(col)
        ax.plot([0.0, 1.0], [b_arr[i], a_arr[i]], color=col, linestyle=ls, linewidth=lw, alpha=0.82, zorder=zo)
        ax.scatter(
            [0.0, 1.0], [b_arr[i], a_arr[i]],
            s=22.0, c=col, edgecolors="#FFFFFF", linewidths=0.55, zorder=zo + 1,
        )

    mean_b = float(np.mean(b_arr))
    mean_a = float(np.mean(a_arr))
    se_b = float(np.std(b_arr, ddof=1) / np.sqrt(n)) if n > 1 else 0.0
    se_a = float(np.std(a_arr, ddof=1) / np.sqrt(n)) if n > 1 else 0.0

    if show_summary:
        # Offset bold group mean ± SE markers slightly outward so individual endpoints stay legible
        x_mb, x_ma = -0.085, 1.085
        ax.plot([x_mb, x_ma], [mean_b, mean_a], color=EXP_PALETTE["ink"], linewidth=2.1, zorder=7)
        ax.errorbar(
            [x_mb, x_ma], [mean_b, mean_a], yerr=[se_b, se_a],
            fmt="s", markersize=4.6, color=EXP_PALETTE["ink"],
            markerfacecolor=EXP_PALETTE["ink"], markeredgecolor="#FFFFFF", markeredgewidth=0.65,
            elinewidth=1.25, capsize=2.4, zorder=8,
        )

    all_vals = np.concatenate([b_arr, a_arr])
    v_span = max(1e-6, float(np.ptp(all_vals)))
    y_lo = float(all_vals.min()) - 0.14 * v_span
    y_hi = float(all_vals.max()) + (0.22 if show_delta_badge else 0.14) * v_span
    ax.set_ylim(y_lo, y_hi)

    if labels is not None:
        lbl_list = [str(x) for x in labels]
        y_relaxed = _relax_1d_positions(a_arr.tolist(), min_gap=0.068 * (y_hi - y_lo))
        x_txt = 1.15 if show_summary else 1.06
        for i, txt in enumerate(lbl_list[:n]):
            ax.text(
                x_txt, y_relaxed[i], txt,
                ha="left", va="center", fontsize=5.8, color=line_colors[i], fontweight="bold",
            )
        ax.set_xlim(-0.24, 1.56)
    else:
        ax.set_xlim(-0.24, 1.24)

    ax.set_xticks([0.0, 1.0])
    ax.set_xticklabels([str(cond_names[0]), str(cond_names[1])], fontweight="bold")

    if show_delta_badge:
        mean_delta = mean_a - mean_b
        sign_ch = "+" if mean_delta >= 0 else ""
        dir_word = "improved" if higher_is_better else "reduced"
        ax.text(
            0.03, 0.95,
            f"{n_improved}/{n} {dir_word} (Δ={sign_ch}{mean_delta:.2f})",
            transform=ax.transAxes, ha="left", va="top",
            fontsize=5.9, fontweight="bold", color=EXP_PALETTE["ink"],
            bbox=clean_mask(pad=0.12, alpha=0.88), zorder=9,
        )

    return {
        "n": n,
        "n_improved": n_improved,
        "n_degraded": n_degraded,
        "n_unchanged": n_unchanged,
        "mean_before": mean_b,
        "mean_after": mean_a,
        "mean_delta": mean_a - mean_b,
    }


def plot_embedding_manifold_grid(
    axes,
    embeddings_dict: Union[Mapping[str, np.ndarray], Sequence[Tuple[str, np.ndarray]]],
    cluster_labels: Union[Sequence[Any], Mapping[str, Sequence[Any]]],
    palette: Any = None,
    add_kde_contours: bool = True,
    show_axes_frame: bool = True,
    metric_badges: Optional[Union[Mapping[str, str], Sequence[str]]] = None,
    *,
    point_size: float = 13.5,
    point_alpha: float = 0.82,
    show_legend: bool = True,
    legend_panel: int = 0,
    panel_label_inside: bool = True,
) -> Dict[str, Any]:
    """
    「信」 Wattenberg/Distill (2016) & NeurIPS Oral MoE Honest Multi-Panel Embedding Manifold Grid.

    Renders multi-perplexity or before-vs-after training representation panels with:
      - De-ticked clean manifold frames (never implying global linear Euclidean axis ticks on t-SNE/UMAP!)
      - Smooth 2D KDE iso-density vector contours (`ax.contour`, 0 raster!) revealing true density support
      - Collision-aware diagnostic metric badges placed automatically in the emptiest corner of each panel.
    """
    if isinstance(axes, np.ndarray):
        ax_list = list(axes.ravel())
    elif isinstance(axes, (list, tuple)):
        ax_list = list(axes)
    else:
        ax_list = [axes]

    panel_items = list(embeddings_dict.items()) if isinstance(embeddings_dict, Mapping) else list(embeddings_dict)
    if len(panel_items) > len(ax_list):
        raise ValueError(f"Provided {len(panel_items)} embedding panels but only {len(ax_list)} Axes.")

    # Collect global unique cluster categories in deterministic first-seen order
    per_panel_labels: List[np.ndarray] = []
    unique_cats: List[Any] = []
    for p_key, coords in panel_items:
        arr = np.asarray(coords, dtype=float)
        if arr.ndim != 2 or arr.shape[1] < 2:
            raise ValueError(f"Embedding panel '{p_key}' must have shape (N, >=2), got {arr.shape}.")
        if isinstance(cluster_labels, Mapping):
            lbls = np.asarray(cluster_labels[p_key])
        else:
            lbls = np.asarray(cluster_labels)
        if len(lbls) != arr.shape[0]:
            raise ValueError(f"cluster_labels length {len(lbls)} != embedding N {arr.shape[0]} for panel '{p_key}'.")
        per_panel_labels.append(lbls)
        for c in lbls.tolist():
            if c not in unique_cats:
                unique_cats.append(c)

    cat_colors = _resolve_group_colors(
        unique_cats,
        palette=palette if palette is not None else "okabe_ito",
        default_kind="bar",
    )
    color_map = {cat: col for cat, col in zip(unique_cats, cat_colors)}

    panel_summaries: List[Dict[str, Any]] = []
    for p_idx, ((p_title, coords), lbls) in enumerate(zip(panel_items, per_panel_labels)):
        ax = ax_list[p_idx]
        xy = np.asarray(coords, dtype=float)[:, :2]
        x_min, x_max = float(xy[:, 0].min()), float(xy[:, 0].max())
        y_min, y_max = float(xy[:, 1].min()), float(xy[:, 1].max())
        dx = max(1e-5, x_max - x_min)
        dy = max(1e-5, y_max - y_min)
        pad_x = 0.16 * dx
        pad_y = 0.20 * dy
        ax.set_xlim(x_min - pad_x, x_max + pad_x)
        ax.set_ylim(y_min - pad_y, y_max + pad_y)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)

        if show_axes_frame:
            for sp in ax.spines.values():
                sp.set_visible(True)
                sp.set_color(EXP_PALETTE["rule"])
                sp.set_linewidth(0.80)
            ax.set_facecolor("#FAFBFD")
        else:
            for sp in ax.spines.values():
                sp.set_visible(False)

        if add_kde_contours:
            gx, gy = np.meshgrid(
                np.linspace(x_min - 0.10 * dx, x_max + 0.10 * dx, 52),
                np.linspace(y_min - 0.10 * dy, y_max + 0.10 * dy, 52),
            )
            for cat in unique_cats:
                sub = xy[lbls == cat]
                if sub.shape[0] < 6:
                    continue
                if float(np.std(sub[:, 0])) < 1e-5 or float(np.std(sub[:, 1])) < 1e-5:
                    continue
                z = _kde_2d_gaussian(sub, gx, gy)
                z_peak = float(z.max())
                if z_peak <= 1e-9:
                    continue
                col = color_map[cat]
                levels = [0.24 * z_peak, 0.56 * z_peak]
                ax.contourf(
                    gx, gy, z, levels=[levels[0], z_peak * 1.05],
                    colors=[col], alpha=0.10, zorder=2,
                )
                ax.contour(
                    gx, gy, z, levels=levels,
                    colors=[_darken_hex(col, 0.78)], linewidths=[0.65, 0.85], alpha=0.62, zorder=3,
                )

        for cat in unique_cats:
            mask = (lbls == cat)
            if not np.any(mask):
                continue
            sub = xy[mask]
            ax.scatter(
                sub[:, 0], sub[:, 1],
                s=point_size, c=color_map[cat], alpha=point_alpha,
                edgecolors="#FFFFFF", linewidths=0.35, label=str(cat), zorder=4,
            )

        # Place panel header pill cleanly inside top-left (keeps ax.get_title() == "" for multi-panel law!)
        if panel_label_inside and str(p_title).strip():
            ax.text(
                0.035, 0.955, str(p_title),
                transform=ax.transAxes, ha="left", va="top",
                fontsize=6.2, fontweight="bold", color=EXP_PALETTE["ink"],
                bbox=clean_mask(fc="#FFFFFF", pad=0.12, alpha=0.88), zorder=8,
            )

        # Resolve optional diagnostic metric badge & place in least-occupied corner
        badge_txt: Optional[str] = None
        if isinstance(metric_badges, Mapping):
            badge_txt = metric_badges.get(p_title)
        elif isinstance(metric_badges, (list, tuple)) and p_idx < len(metric_badges):
            badge_txt = metric_badges[p_idx]

        if badge_txt:
            nx = (xy[:, 0] - (x_min - pad_x)) / (dx + 2 * pad_x)
            ny = (xy[:, 1] - (y_min - pad_y)) / (dy + 2 * pad_y)
            candidates = [
                ("bottom_right", 0.965, 0.045, "right", "bottom", int(np.sum((nx > 0.58) & (ny < 0.24)))),
                ("bottom_left",  0.035, 0.045, "left",  "bottom", int(np.sum((nx < 0.42) & (ny < 0.24)))),
                ("top_right",    0.965, 0.955, "right", "top",    int(np.sum((nx > 0.58) & (ny > 0.76)))),
            ]
            best = min(candidates, key=lambda c: c[5])
            ax.text(
                best[1], best[2], str(badge_txt),
                transform=ax.transAxes, ha=best[3], va=best[4],
                fontsize=5.65, fontweight="bold", color=EXP_PALETTE["ink_sub"],
                bbox=clean_mask(fc="#FFFFFF", pad=0.11, alpha=0.88), zorder=8,
            )

        if show_legend and p_idx == legend_panel and len(unique_cats) <= 8:
            ax.legend(
                loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="none",
                framealpha=0.86, fontsize=5.6, handletextpad=0.25, borderpad=0.22,
                markerscale=1.05, labelspacing=0.22,
            )

        panel_summaries.append({"panel": str(p_title), "n_points": int(xy.shape[0])})

    # Hide unused trailing axes if caller passed a larger grid
    for extra_ax in ax_list[len(panel_items):]:
        extra_ax.axis("off")

    return {"categories": [str(c) for c in unique_cats], "colors": color_map, "panels": panel_summaries}


def _normalize_group_spans(group_spans: Any) -> List[Tuple[int, int, str]]:
    if not group_spans:
        return []
    if isinstance(group_spans, Mapping):
        return [(int(v[0]), int(v[1]), str(k)) for k, v in group_spans.items()]
    out: List[Tuple[int, int, str]] = []
    for item in group_spans:
        if len(item) == 2:
            out.append((int(item[0]), int(item[1]), ""))
        elif isinstance(item[0], str):
            out.append((int(item[1]), int(item[2]), str(item[0])))
        else:
            out.append((int(item[0]), int(item[1]), str(item[2])))
    return out


def plot_similarity_matrix(
    ax,
    matrix: Sequence[Sequence[float]],
    row_labels: Optional[Sequence[str]] = None,
    col_labels: Optional[Sequence[str]] = None,
    cmap: Any = "vik",
    vmin: Optional[float] = None,
    vmax: Optional[float] = None,
    group_spans: Any = None,
    highlight_diagonal: bool = False,
    annotate_cells: bool = False,
    cbar_label: Optional[str] = None,
    *,
    show_colorbar: Optional[bool] = None,
    cell_fmt: str = ".2f",
    lower_triangle_only: bool = False,
    cell_edge_color: str = "#FFFFFF",
    cell_lw: float = 0.35,
) -> Dict[str, Any]:
    """
    Publication-grade 100% pure-vector similarity / RSA / CLIP contrastive heatmap
    (NeuroCogMap Fig. 5 block-partitioned RSA & CLIP Fig. 1 N x N diagonal inner-product grid).

    Uses `ax.pcolormesh(..., shading='flat', rasterized=False)` + pure-vector stepped colorbar
    so saved PDFs and SVGs contain `0` raster images!
    """
    mat = np.asarray(matrix, dtype=float).copy()
    if mat.ndim != 2 or mat.size == 0:
        raise ValueError(f"matrix must be a non-empty 2D array, got shape {mat.shape}.")
    n_rows, n_cols = mat.shape
    if lower_triangle_only and n_rows == n_cols:
        tri_mask = np.triu(np.ones_like(mat, dtype=bool), k=1)
        mat = np.ma.masked_where(tri_mask, mat)

    cmap_obj = _resolve_cmap_obj(cmap)
    cmap_name_low = getattr(cmap_obj, "name", str(cmap)).lower().rstrip("_r")
    is_diverging = (
        SCIENTIFIC_COLORMAPS.get(cmap_name_low, {}).get("kind") == "diverging"
        or cmap_name_low in ("rdbu", "coolwarm", "bwr", "seismic", "piyg", "prgn")
    )

    finite_vals = np.asarray(mat.compressed() if np.ma.isMaskedArray(mat) else mat.ravel(), dtype=float)
    finite_vals = finite_vals[np.isfinite(finite_vals)]
    if len(finite_vals) == 0:
        lo_v, hi_v = -1.0, 1.0
    elif vmin is None and vmax is None and is_diverging and (finite_vals.min() < 0.0 < finite_vals.max()):
        abs_max = float(max(abs(finite_vals.min()), abs(finite_vals.max())))
        lo_v, hi_v = -abs_max, abs_max
    else:
        lo_v = float(vmin) if vmin is not None else float(finite_vals.min())
        hi_v = float(vmax) if vmax is not None else float(finite_vals.max())
        if abs(hi_v - lo_v) < 1e-9:
            hi_v = lo_v + 1.0

    x_edges = np.arange(n_cols + 1, dtype=float)
    y_edges = np.arange(n_rows + 1, dtype=float)
    ax.pcolormesh(
        x_edges, y_edges, mat,
        cmap=cmap_obj, vmin=lo_v, vmax=hi_v,
        shading="flat", rasterized=False,
        edgecolors=cell_edge_color, linewidth=cell_lw, zorder=2,
    )
    ax.set_xlim(0.0, float(n_cols))
    ax.set_ylim(float(n_rows), 0.0)
    ax.set_aspect("equal")
    ax.grid(False)

    for side in ("top", "right"):
        ax.spines[side].set_visible(not lower_triangle_only)
        ax.spines[side].set_color(EXP_PALETTE["spine"])
        ax.spines[side].set_linewidth(0.65)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(True)
        ax.spines[side].set_color(EXP_PALETTE["spine"])
        ax.spines[side].set_linewidth(0.65)

    if row_labels is not None:
        ax.set_yticks(np.arange(n_rows) + 0.5)
        ax.set_yticklabels([str(r) for r in row_labels], fontsize=5.9)
        ax.tick_params(axis="y", length=2.0, pad=2.0)
    else:
        ax.set_yticks([])

    if col_labels is not None:
        ax.set_xticks(np.arange(n_cols) + 0.5)
        rot = 35 if max((len(str(c)) for c in col_labels), default=0) >= 4 else 0
        ha = "right" if rot > 0 else "center"
        ax.set_xticklabels([str(c) for c in col_labels], fontsize=5.9, rotation=rot, ha=ha)
        ax.tick_params(axis="x", length=2.0, pad=1.8)
    else:
        ax.set_xticks([])

    spans = _normalize_group_spans(group_spans)
    for s_idx, e_idx, g_lbl in spans:
        s_c = max(0, min(n_rows, s_idx))
        e_c = max(s_c, min(n_rows, e_idx))
        if e_c <= s_c:
            continue
        # Crisp NeuroCogMap Fig. 5 diagonal functional module block border + partition guides
        if n_rows == n_cols:
            if lower_triangle_only:
                tri_pts = np.array(
                    [[float(s_c), float(s_c)], [float(s_c), float(e_c)], [float(e_c), float(e_c)]],
                    dtype=float,
                )
                ax.add_patch(mpatches.Polygon(
                    tri_pts, closed=True, fill=False,
                    edgecolor=EXP_PALETTE["ink"], linewidth=1.20, joinstyle="round", zorder=5,
                ))
            else:
                ax.add_patch(mpatches.Rectangle(
                    (float(s_c), float(s_c)), float(e_c - s_c), float(e_c - s_c),
                    fill=False, edgecolor=EXP_PALETTE["ink"], linewidth=1.20, zorder=5,
                ))
        if s_c > 0 and not lower_triangle_only:
            ax.axhline(float(s_c), color=EXP_PALETTE["ink"], linewidth=0.55, linestyle="--", alpha=0.45, zorder=4)
            if n_rows == n_cols:
                ax.axvline(float(s_c), color=EXP_PALETTE["ink"], linewidth=0.55, linestyle="--", alpha=0.45, zorder=4)
        # External group bracket on left when row_labels are absent (NeuroCogMap Fig. 5e style!)
        if g_lbl and row_labels is None:
            bx = -0.025 * n_cols
            tick_dx = 0.015 * n_cols
            y0_b, y1_b = float(s_c) + 0.14, float(e_c) - 0.14
            ax.plot(
                [bx + tick_dx, bx, bx, bx + tick_dx], [y0_b, y0_b, y1_b, y1_b],
                color=EXP_PALETTE["ink"], linewidth=0.85, clip_on=False, zorder=6,
            )
            ax.text(
                bx - 0.015 * n_cols, 0.5 * (s_c + e_c), g_lbl,
                ha="right", va="center", fontsize=5.8, fontweight="bold",
                color=EXP_PALETTE["ink"], clip_on=False,
            )

    if highlight_diagonal:
        m_diag = min(n_rows, n_cols)
        for d_i in range(m_diag):
            ax.add_patch(mpatches.Rectangle(
                (float(d_i) + 0.03, float(d_i) + 0.03), 0.94, 0.94,
                fill=False, edgecolor=EXP_PALETTE["ink"], linewidth=1.35, zorder=6,
            ))

    if annotate_cells:
        norm = mcolors.Normalize(vmin=lo_v, vmax=hi_v)
        font_c = max(4.6, min(6.3, 28.0 / max(n_rows, n_cols)))
        for r_i in range(n_rows):
            for c_i in range(n_cols):
                if np.ma.isMaskedArray(mat) and bool(np.ma.getmaskarray(mat)[r_i, c_i]):
                    continue
                val = float(mat[r_i, c_i])
                if not np.isfinite(val):
                    continue
                rgba = cmap_obj(norm(val))
                txt_col = "#FFFFFF" if _relative_luminance(rgba) < 0.36 else EXP_PALETTE["ink"]
                fw = "bold" if (highlight_diagonal and r_i == c_i) else "normal"
                ax.text(
                    c_i + 0.5, r_i + 0.5, format(val, cell_fmt),
                    ha="center", va="center", fontsize=font_c, fontweight=fw, color=txt_col, zorder=7,
                )

    want_cbar = (cbar_label is not None) if show_colorbar is None else bool(show_colorbar)
    cax = None
    if want_cbar:
        cax = _add_pure_vector_colorbar(ax, cmap_obj, lo_v, hi_v, label=cbar_label)

    return {"vmin": lo_v, "vmax": hi_v, "shape": (n_rows, n_cols), "has_colorbar": cax is not None}


def _catmull_rom_spline(
    pts: Sequence[Tuple[float, float]],
    *,
    closed: bool = False,
    samples_per_seg: int = 16,
) -> np.ndarray:
    """Evaluate a smooth C1 Catmull-Rom spline through 2D control points."""
    p = np.asarray(pts, dtype=float)
    n = len(p)
    if n < 3:
        return p
    if closed:
        ext = np.vstack([p[-1], p, p[0], p[1]])
        n_segs = n
    else:
        p_start = 2.0 * p[0] - p[1]
        p_end = 2.0 * p[-1] - p[-2]
        ext = np.vstack([p_start, p, p_end])
        n_segs = n - 1

    out: List[np.ndarray] = []
    t = np.linspace(0.0, 1.0, samples_per_seg, endpoint=False)[:, None]
    t2 = t * t
    t3 = t2 * t
    for i in range(n_segs):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        seg = 0.5 * (
            (2.0 * p1)
            + (-p0 + p2) * t
            + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
            + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
        )
        out.append(seg)
    if closed:
        out.append(out[0][:1])
    else:
        out.append(p[-1:])
    return np.vstack(out)


def _poly_to_path(vertices: np.ndarray, closed: bool = True) -> mpath.Path:
    verts = np.asarray(vertices, dtype=float)
    if closed:
        if not np.allclose(verts[0], verts[-1]):
            verts = np.vstack([verts, verts[0]])
        codes = [mpath.Path.MOVETO] + [mpath.Path.LINETO] * (len(verts) - 2) + [mpath.Path.CLOSEPOLY]
    else:
        codes = [mpath.Path.MOVETO] + [mpath.Path.LINETO] * (len(verts) - 1)
    return mpath.Path(verts, codes)


def _build_cortical_geometry(view: str) -> Dict[str, Any]:
    """
    Construct 100% pure-vector smooth anatomical human cortical hemisphere geometry
    (`lateral` and `medial` views, left hemisphere facing left in [0, 1] x [0, 1]).
    Adjacent parcels share exact stitched sulcal spline vertices and are clipped strictly
    to the smooth outer pial silhouette (`0.00 px` gaps or protrusions!).
    """
    v = (view or "lateral").strip().lower()
    if v not in ("lateral", "medial"):
        raise ValueError(f"Unsupported cortical view '{view}'. Choose 'lateral' or 'medial'.")

    if v == "lateral":
        # Smooth anatomical lateral pial contour including deep Sylvian notch & pre-occipital curve
        outer_ctrl = [
            (0.310, 0.415), (0.215, 0.418), (0.115, 0.440), (0.058, 0.515),
            (0.072, 0.628), (0.145, 0.742), (0.275, 0.838), (0.435, 0.885),
            (0.600, 0.875), (0.755, 0.808), (0.875, 0.680), (0.942, 0.505),
            (0.935, 0.355), (0.848, 0.292), (0.730, 0.278), (0.585, 0.215),
            (0.430, 0.195), (0.312, 0.245), (0.302, 0.335),
        ]
        outer_pts = _catmull_rom_spline(outer_ctrl, closed=True, samples_per_seg=18)

        # Shared curved anatomical sulci (extended slightly beyond pial rim where clipped by outer_pts!)
        s_syl = _catmull_rom_spline(
            [(0.285, 0.412), (0.395, 0.432), (0.525, 0.462), (0.648, 0.508), (0.768, 0.525)],
            closed=False, samples_per_seg=14,
        )
        # Split s_syl at major junctions so polygons stitch with exact shared vertices!
        # Indices along s_syl (57 pts: 0..56):
        # 0: anterior stem (0.285, 0.412)
        # 14: precentral base ~(0.395, 0.432)
        # 24: central base ~(0.478, 0.450)
        # 33: postcentral base ~(0.555, 0.473)
        # 56: posterior Sylvian / parieto-occipital junction (0.768, 0.525)
        p_pre_base = tuple(s_syl[14])
        p_cen_base = tuple(s_syl[24])
        p_post_base = tuple(s_syl[33])
        p_occ_mid = tuple(s_syl[-1])

        s_pre = _catmull_rom_spline(
            [(0.425, 0.93), (0.408, 0.74), (0.395, 0.575), p_pre_base],
            closed=False, samples_per_seg=14,
        )
        p_pfc_junc = tuple(s_pre[22])  # ~(0.398, 0.61)
        s_pfc = _catmull_rom_spline(
            [(0.235, 0.89), (0.265, 0.71), (0.325, 0.63), p_pfc_junc],
            closed=False, samples_per_seg=14,
        )
        s_cen = _catmull_rom_spline(
            [(0.518, 0.93), (0.495, 0.74), (0.480, 0.58), p_cen_base],
            closed=False, samples_per_seg=14,
        )
        s_post = _catmull_rom_spline(
            [(0.605, 0.92), (0.580, 0.74), (0.562, 0.59), p_post_base],
            closed=False, samples_per_seg=14,
        )
        s_occ_up = _catmull_rom_spline(
            [(0.815, 0.85), (0.785, 0.68), p_occ_mid],
            closed=False, samples_per_seg=14,
        )
        s_occ_dn = _catmull_rom_spline(
            [p_occ_mid, (0.765, 0.39), (0.795, 0.22)],
            closed=False, samples_per_seg=14,
        )

        parcels = [
            {
                "id": "Prefrontal",
                "label": "Prefrontal",
                "label_xy": (0.195, 0.695),
                "aliases": ("prefrontal", "pfc", "dlpfc", "executive", "cont", "control", "frontoparietal"),
                "fallback": "Frontal",
                "poly": np.vstack([
                    [[-0.02, 0.95], [0.235, 0.95]],
                    s_pfc,
                    s_pre[22::-1],
                    [[0.425, 0.96], [-0.02, 0.96]],
                ]),
                # Wait: cover entire anterior frontal pole cleanly below s_pfc too!
            },
        ]
        # Let's define Prefrontal vs Ventrolateral Frontal cleanly from anterior boundary (-0.02, 0.53):
        s_pfc_ant = _catmull_rom_spline(
            [(0.02, 0.555), (0.14, 0.575), (0.27, 0.595), p_pfc_junc],
            closed=False, samples_per_seg=14,
        )
        parcels = [
            {
                "id": "Prefrontal",
                "label": "PFC",
                "label_xy": (0.225, 0.725),
                "aliases": ("prefrontal", "pfc", "dlpfc", "mpfc", "executive", "cont", "control"),
                "fallback": "Frontal",
                "poly": np.vstack([
                    [[-0.02, 0.555], [-0.02, 0.96], [0.43, 0.96]],
                    s_pre[:23],
                    s_pfc_ant[::-1],
                ]),
            },
            {
                "id": "Frontal",
                "label": "Frontal",
                "label_xy": (0.255, 0.495),
                "aliases": ("frontal", "ifg", "broca", "vlpfc", "language_frontal", "salventattn", "salience"),
                "fallback": "Prefrontal",
                "poly": np.vstack([
                    s_pfc_ant,
                    s_pre[22:],
                    s_syl[14::-1],
                    [[0.02, 0.36], [-0.02, 0.555]],
                ]),
            },
            {
                "id": "Motor",
                "label": "Motor",
                "label_xy": (0.448, 0.715),
                "aliases": ("motor", "premotor", "m1", "precentral", "sommot", "sensorimotor"),
                "fallback": "Frontal",
                "poly": np.vstack([
                    [[0.425, 0.96], [0.525, 0.96]],
                    s_cen,
                    s_syl[24:13:-1],
                    s_pre[::-1],
                ]),
            },
            {
                "id": "Sensory",
                "label": "Sensory",
                "label_xy": (0.534, 0.575),
                "aliases": ("sensory", "somatosensory", "s1", "postcentral", "sommot", "sensorimotor"),
                "fallback": "Motor",
                "poly": np.vstack([
                    [[0.518, 0.96], [0.615, 0.96]],
                    s_post,
                    s_syl[33:23:-1],
                    s_cen[::-1],
                ]),
            },
            {
                "id": "Parietal",
                "label": "Parietal",
                "label_xy": (0.672, 0.680),
                "aliases": ("parietal", "ipl", "spl", "tpj", "angular", "dorsattn", "default", "dmn"),
                "fallback": None,
                "poly": np.vstack([
                    [[0.605, 0.96], [0.85, 0.96]],
                    s_occ_up,
                    s_syl[56:32:-1],
                    s_post[::-1],
                ]),
            },
            {
                "id": "Temporal",
                "label": "Temporal",
                "label_xy": (0.545, 0.340),
                "aliases": ("temporal", "stg", "mtg", "itg", "language", "auditory", "default", "limbic"),
                "fallback": None,
                "poly": np.vstack([
                    s_syl,
                    s_occ_dn,
                    [[0.80, 0.12], [0.22, 0.12], [0.25, 0.412]],
                ]),
            },
            {
                "id": "Occipital",
                "label": "Occipital",
                "label_xy": (0.808, 0.455),
                "aliases": ("occipital", "visual", "vis", "v1", "v2", "extrastriate"),
                "fallback": None,
                "poly": np.vstack([
                    s_occ_up[::-1],
                    [[0.85, 0.92], [1.02, 0.92], [1.02, 0.15], [0.79, 0.15]],
                    s_occ_dn[::-1],
                ]),
            },
        ]

        # Authentic secondary gyral/sulcal folding lines (Sylvian cleft + STS + IFS + IPS + Central)
        primary_sulci = [
            _catmull_rom_spline([(0.298, 0.414), (0.395, 0.432), (0.525, 0.462), (0.658, 0.512)], samples_per_seg=14),
            s_cen,
        ]
        secondary_sulci = [
            _catmull_rom_spline([(0.13, 0.67), (0.24, 0.72), (0.36, 0.73)], samples_per_seg=12),  # Superior frontal sulcus
            _catmull_rom_spline([(0.61, 0.70), (0.69, 0.67), (0.76, 0.60)], samples_per_seg=12),  # Intraparietal sulcus
            _catmull_rom_spline([(0.34, 0.33), (0.48, 0.36), (0.63, 0.40), (0.72, 0.43)], samples_per_seg=12),  # Superior temporal sulcus
            _catmull_rom_spline([(0.40, 0.25), (0.55, 0.28), (0.69, 0.32)], samples_per_seg=12),  # Middle/inferior temporal sulcus
            _catmull_rom_spline([(0.83, 0.56), (0.88, 0.47), (0.86, 0.38)], samples_per_seg=12),  # Lateral occipital / lunate crease
        ]
        inner_structures: List[Dict[str, Any]] = []
        return {
            "outer_pts": outer_pts,
            "parcels": parcels,
            "primary_sulci": primary_sulci,
            "secondary_sulci": secondary_sulci,
            "inner_structures": inner_structures,
        }

    # ---- MEDIAL HEMISPHERE VIEW (Mid-Sagittal Cortex + Corpus Callosum + Cingulate/Limbic) ----
    outer_ctrl = [
        (0.325, 0.345), (0.205, 0.355), (0.105, 0.405), (0.058, 0.505),
        (0.072, 0.635), (0.152, 0.752), (0.285, 0.842), (0.450, 0.885),
        (0.615, 0.872), (0.765, 0.800), (0.885, 0.672), (0.944, 0.500),
        (0.930, 0.345), (0.835, 0.275), (0.695, 0.245), (0.555, 0.228),
        (0.445, 0.245), (0.425, 0.315), (0.375, 0.342),
    ]
    outer_pts = _catmull_rom_spline(outer_ctrl, closed=True, samples_per_seg=18)

    # Cingulate sulcus ringarching gracefully outside the Corpus Callosum
    s_cing = _catmull_rom_spline(
        [(0.275, 0.330), (0.195, 0.435), (0.215, 0.575), (0.335, 0.665),
         (0.495, 0.688), (0.635, 0.655), (0.705, 0.555), (0.675, 0.415), (0.585, 0.355)],
        closed=False, samples_per_seg=12,
    )
    # Key vertex indices along s_cing (97 pts: 0..96):
    # 36: anterior paracentral junction ~(0.335, 0.665)
    # 60: marginal ramus / precuneus junction ~(0.565, 0.675)
    # 76: subparietal / parieto-occipital junction ~(0.695, 0.575)
    # 88: isthmus / temporal-occipital junction ~(0.66, 0.40)
    p_para_ant = tuple(s_cing[36])
    p_marg = tuple(s_cing[60])
    p_po_base = tuple(s_cing[76])
    p_ist = tuple(s_cing[88])

    s_para = _catmull_rom_spline([p_para_ant, (0.345, 0.78), (0.355, 0.94)], samples_per_seg=12)
    s_marg = _catmull_rom_spline([p_marg, (0.585, 0.78), (0.605, 0.94)], samples_per_seg=12)
    s_po = _catmull_rom_spline([p_po_base, (0.775, 0.69), (0.855, 0.84)], samples_per_seg=12)
    s_collat = _catmull_rom_spline([p_ist, (0.745, 0.33), (0.835, 0.21)], samples_per_seg=12)

    parcels = [
        {
            "id": "Prefrontal",
            "label": "mPFC",
            "label_xy": (0.172, 0.575),
            "aliases": ("mpfc", "prefrontal", "pfc", "frontal", "vmpfc", "dmpfc", "default", "dmn", "cont"),
            "fallback": None,
            "poly": np.vstack([
                [[0.275, 0.25], [-0.02, 0.25], [-0.02, 0.96], [0.355, 0.96]],
                s_para[::-1],
                s_cing[36::-1],
            ]),
        },
        {
            "id": "Motor",
            "label": "SMA/Motor",
            "label_xy": (0.472, 0.785),
            "aliases": ("sma", "paracentral", "motor", "sensory", "somatosensory", "sommot", "sensorimotor"),
            "fallback": "Frontal",
            "poly": np.vstack([
                s_para,
                [[0.355, 0.96], [0.605, 0.96]],
                s_marg[::-1],
                s_cing[60:35:-1],
            ]),
        },
        {
            "id": "Parietal",
            "label": "Precuneus",
            "label_xy": (0.655, 0.690),
            "aliases": ("precuneus", "pcun", "parietal", "default", "dmn", "dorsattn", "cont"),
            "fallback": None,
            "poly": np.vstack([
                s_marg,
                [[0.605, 0.96], [0.87, 0.96]],
                s_po[::-1],
                s_cing[76:59:-1],
            ]),
        },
        {
            "id": "Occipital",
            "label": "Visual",
            "label_xy": (0.832, 0.485),
            "aliases": ("cuneus", "lingual", "calcarine", "occipital", "visual", "vis", "v1"),
            "fallback": None,
            "poly": np.vstack([
                s_po,
                [[0.87, 0.90], [1.02, 0.90], [1.02, 0.16], [0.835, 0.16]],
                s_collat[::-1],
                s_cing[88:75:-1],
            ]),
        },
        {
            "id": "Temporal",
            "label": "Med. Temp",
            "label_xy": (0.585, 0.312),
            "aliases": ("parahippocampal", "hippocampal", "medial_temporal", "temporal", "mtl", "language"),
            "fallback": "Limbic",
            "poly": np.vstack([
                s_cing[88:],
                [[0.40, 0.34], [0.40, 0.14], [0.85, 0.14]],
                s_collat[::-1],
            ]),
        },
        {
            "id": "Limbic",
            "label": "Cingulate",
            "label_xy": (0.455, 0.625),
            "aliases": ("limbic", "cingulate", "acc", "pcc", "pcunpcc", "salventattn", "salience"),
            "fallback": "Prefrontal",
            "poly": np.vstack([
                s_cing,
                [[0.36, 0.33]],
            ]),
        },
    ]

    # Iconic C-shaped Corpus Callosum + inner Diencephalon/Thalamus chamber overlaid cleanly in center!
    cc_ctrl = [
        (0.325, 0.415), (0.272, 0.458), (0.285, 0.535), (0.385, 0.582),
        (0.515, 0.588), (0.625, 0.548), (0.652, 0.475), (0.608, 0.442),
        (0.545, 0.495), (0.445, 0.512), (0.358, 0.482), (0.352, 0.428),
    ]
    thal_ctrl = [
        (0.365, 0.415), (0.375, 0.478), (0.465, 0.502), (0.555, 0.482),
        (0.582, 0.412), (0.515, 0.362), (0.415, 0.365),
    ]
    inner_structures = [
        {
            "pts": _catmull_rom_spline(thal_ctrl, closed=True, samples_per_seg=14),
            "facecolor": "#E6E9EE",
            "edgecolor": "#6E7785",
            "lw": 0.70,
        },
        {
            "pts": _catmull_rom_spline(cc_ctrl, closed=True, samples_per_seg=16),
            "facecolor": "#F4F5F7",
            "edgecolor": "#3A414C",
            "lw": 0.95,
        },
    ]
    primary_sulci = [
        s_po,
        _catmull_rom_spline([(0.705, 0.455), (0.815, 0.468), (0.935, 0.445)], samples_per_seg=12),  # Calcarine sulcus!
    ]
    secondary_sulci = [
        _catmull_rom_spline([(0.11, 0.55), (0.17, 0.64), (0.27, 0.72)], samples_per_seg=12),  # Superior rostral / paracingulate
        _catmull_rom_spline([(0.64, 0.75), (0.71, 0.73), (0.75, 0.67)], samples_per_seg=12),  # Subparietal crease
    ]
    return {
        "outer_pts": outer_pts,
        "parcels": parcels,
        "primary_sulci": primary_sulci,
        "secondary_sulci": secondary_sulci,
        "inner_structures": inner_structures,
    }


def _match_parcel_score(
    parcel_spec: Dict[str, Any],
    norm_scores: Dict[str, float],
    all_specs_by_id: Dict[str, Dict[str, Any]],
) -> Optional[float]:
    pid_low = str(parcel_spec["id"]).lower()
    if pid_low in norm_scores:
        return norm_scores[pid_low]
    for al in parcel_spec.get("aliases", ()):
        if al in norm_scores:
            return norm_scores[al]
    # Substring match (e.g., "dlPFC_left" or "7Networks_Default_PFC")
    for k, val in norm_scores.items():
        if pid_low in k or any(len(al) >= 4 and al in k for al in parcel_spec.get("aliases", ())):
            return val
    fb = parcel_spec.get("fallback")
    if fb and fb in all_specs_by_id:
        fb_spec = all_specs_by_id[fb]
        fb_low = fb.lower()
        if fb_low in norm_scores:
            return norm_scores[fb_low]
        for al in fb_spec.get("aliases", ()):
            if al in norm_scores:
                return norm_scores[al]
    return None


def plot_cortical_or_functional_map(
    ax,
    region_scores: Mapping[str, float],
    view: str = "lateral",
    cmap: Any = "batlow",
    vmin: Optional[float] = None,
    vmax: Optional[float] = None,
    parcel_labels: bool = True,
    title: Optional[str] = None,
    *,
    hemisphere: str = "LH",
    show_colorbar: bool = False,
    cbar_label: Optional[str] = None,
    annotate_scores: bool = False,
    style: str = "inflated_3d",
) -> Dict[str, Any]:
    """
    100% Pure-Vector Human Cortical Hemisphere Functional Map (`0` raster!).

    `style="inflated_3d"` (v18 Default — Nature Neuroscience / NeuroCogMap caliber):
      Renders a 3D analytic-Phong sulcal-shaded inflated cortical hemisphere via
      `scientific_idioms.plot_3d_inflated_cortex(...)` (`~5,000` vector triangles, `0` rasters).
    `style="schematic_parcels"` (v17 Classic):
      Renders flat Catmull-Rom anatomical lobe parcels with bold inset lobe badges.
    """
    if str(style).strip().lower() == "inflated_3d":
        from scientific_idioms import plot_3d_inflated_cortex

        res3d = plot_3d_inflated_cortex(
            ax,
            region_scores=region_scores,
            view=view,
            hemisphere=hemisphere,
            cmap=cmap,
            vmin=vmin,
            vmax=vmax,
            title=title,
            show_colorbar=show_colorbar,
            cbar_label=cbar_label,
        )
        # Populate backward-compatible `parcel_scores` dict alongside 3D mesh telemetry
        geom_tmp = _build_cortical_geometry(view)
        norm_scores = {
            re.sub(r"[\s\-/]+", "_", str(k).strip().lower()): float(v)
            for k, v in region_scores.items()
            if v is not None and np.isfinite(float(v))
        }
        specs_by_id = {p["id"]: p for p in geom_tmp["parcels"]}
        res3d["parcel_scores"] = {
            p["id"]: _match_parcel_score(p, norm_scores, specs_by_id)
            for p in geom_tmp["parcels"]
        }
        return res3d
    geom = _build_cortical_geometry(view)
    mirror = str(hemisphere or "LH").strip().upper().startswith("R")

    def _xf(pts: np.ndarray) -> np.ndarray:
        arr = np.asarray(pts, dtype=float).copy()
        if mirror:
            arr[:, 0] = 1.0 - arr[:, 0]
        return arr

    norm_scores = {
        re.sub(r"[\s\-/]+", "_", str(k).strip().lower()): float(v)
        for k, v in region_scores.items()
        if v is not None and np.isfinite(float(v))
    }
    specs_by_id = {p["id"]: p for p in geom["parcels"]}
    resolved: Dict[str, Optional[float]] = {
        p["id"]: _match_parcel_score(p, norm_scores, specs_by_id)
        for p in geom["parcels"]
    }
    matched_vals = [v for v in resolved.values() if v is not None]
    all_input_vals = list(norm_scores.values())
    ref_vals = matched_vals if matched_vals else (all_input_vals if all_input_vals else [0.0, 1.0])

    cmap_obj = _resolve_cmap_obj(cmap)
    cmap_low = getattr(cmap_obj, "name", str(cmap)).lower().rstrip("_r")
    is_div = SCIENTIFIC_COLORMAPS.get(cmap_low, {}).get("kind") == "diverging"
    if vmin is None and vmax is None and is_div and min(ref_vals) < 0.0 < max(ref_vals):
        amax = max(abs(min(ref_vals)), abs(max(ref_vals)))
        lo_v, hi_v = -amax, amax
    else:
        lo_v = float(vmin) if vmin is not None else float(min(ref_vals))
        hi_v = float(vmax) if vmax is not None else float(max(ref_vals))
        if abs(hi_v - lo_v) < 1e-9:
            hi_v = lo_v + 1.0
    norm = mcolors.Normalize(vmin=lo_v, vmax=hi_v)

    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(0.13, 0.96 if title else 0.92)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)

    outer_pts = _xf(geom["outer_pts"])
    outer_path = _poly_to_path(outer_pts, closed=True)

    # Invisible master clip patch in ax.transData guaranteeing 0.00 px spillover outside pial surface!
    clip_patch = mpatches.PathPatch(outer_path, facecolor="none", edgecolor="none", transform=ax.transData)
    ax.add_patch(clip_patch)

    # Soft cortical shadow halo beneath pial rim (pure vector offset polygon, 0 raster!)
    shadow_pts = outer_pts.copy()
    shadow_pts[:, 0] += 0.008
    shadow_pts[:, 1] -= 0.011
    ax.add_patch(mpatches.PathPatch(
        _poly_to_path(shadow_pts, closed=True),
        facecolor="#E5E9EF", edgecolor="none", zorder=1,
    ))

    parcel_out: Dict[str, Optional[float]] = {}
    for p_spec in geom["parcels"]:
        pid = p_spec["id"]
        sc = resolved[pid]
        parcel_out[pid] = sc
        rgba = cmap_obj(norm(sc)) if sc is not None else mcolors.to_rgba("#E4E8EE")
        p_path = _poly_to_path(_xf(p_spec["poly"]), closed=True)
        patch = mpatches.PathPatch(
            p_path, facecolor=rgba, edgecolor="#FFFFFF", linewidth=0.65, zorder=2,
        )
        patch.set_clip_path(clip_patch)
        ax.add_patch(patch)

    # Secondary intra-lobe gyral/sulcal creases (subtle sculptural cortical folding)
    for sec_s in geom["secondary_sulci"]:
        sp_patch = mpatches.PathPatch(
            _poly_to_path(_xf(sec_s), closed=False),
            facecolor="none", edgecolor="#222730", linewidth=0.80, alpha=0.26,
            capstyle="round", joinstyle="round", zorder=4,
        )
        sp_patch.set_clip_path(clip_patch)
        ax.add_patch(sp_patch)

    # Primary anatomical sulci (Sylvian cleft, Central sulcus, Parieto-Occipital & Calcarine)
    for pri_s in geom["primary_sulci"]:
        pr_patch = mpatches.PathPatch(
            _poly_to_path(_xf(pri_s), closed=False),
            facecolor="none", edgecolor="#222730", linewidth=1.15, alpha=0.68,
            capstyle="round", joinstyle="round", zorder=5,
        )
        pr_patch.set_clip_path(clip_patch)
        ax.add_patch(pr_patch)

    # Medial Corpus Callosum & Thalamus inner anatomical landmarks
    for inner in geom["inner_structures"]:
        in_patch = mpatches.PathPatch(
            _poly_to_path(_xf(inner["pts"]), closed=True),
            facecolor=inner["facecolor"], edgecolor=inner["edgecolor"],
            linewidth=inner["lw"], zorder=6,
        )
        in_patch.set_clip_path(clip_patch)
        ax.add_patch(in_patch)

    # Crisp outer pial cortical contour
    ax.add_patch(mpatches.PathPatch(
        outer_path, facecolor="none", edgecolor=EXP_PALETTE["spine"], linewidth=1.25, zorder=7,
    ))

    if parcel_labels:
        for p_spec in geom["parcels"]:
            pid = p_spec["id"]
            sc = resolved[pid]
            lx, ly = p_spec["label_xy"]
            if mirror:
                lx = 1.0 - lx
            txt = f"{p_spec['label']}\n{sc:.2f}" if (annotate_scores and sc is not None) else str(p_spec["label"])
            ax.text(
                lx, ly, txt,
                ha="center", va="center", fontsize=5.35, fontweight="bold",
                color=EXP_PALETTE["ink"],
                bbox=clean_mask(fc="#FFFFFF", pad=0.09, alpha=0.82),
                zorder=8,
            )

    # In-frame title via ax.text (never ax.set_title) so multi-panel save_and_audit_exp_pdf stays 100% happy!
    if title:
        ax.text(
            0.50, 0.945, str(title),
            ha="center", va="top", fontsize=6.5, fontweight="bold",
            color=EXP_PALETTE["ink"], zorder=9,
        )

    if show_colorbar or cbar_label is not None:
        _add_pure_vector_colorbar(ax, cmap_obj, lo_v, hi_v, label=cbar_label, pad=0.02)

    return {
        "view": view,
        "hemisphere": "RH" if mirror else "LH",
        "vmin": lo_v,
        "vmax": hi_v,
        "parcel_scores": parcel_out,
    }


def encode_bubble_area(
    values: Sequence[float],
    min_area: float = 24.0,
    max_area: float = 300.0,
) -> np.ndarray:
    """
    「达」 Rougier et al. (PLOS Comp Biol 2014, Rule 6 / Fig. 6) Perceptually Honest Area Scaling.

    Scales Matplotlib `ax.scatter(..., s=areas)` (`pt^2` area!) strictly linearly with data `values`
    — NEVER quadratically via radius! Prevents the classic `(v_max / v_min)^2` area distortion.
    """
    arr = np.asarray(values, dtype=float)
    if min_area < 0.0 or max_area < min_area:
        raise ValueError(f"Expected 0 <= min_area <= max_area, got ({min_area}, {max_area}).")
    if arr.size == 0:
        return arr.copy()
    finite = arr[np.isfinite(arr)]
    if len(finite) == 0:
        return np.full_like(arr, 0.5 * (min_area + max_area))
    v_lo = float(finite.min())
    v_hi = float(finite.max())
    if abs(v_hi - v_lo) < 1e-12:
        return np.full_like(arr, 0.5 * (min_area + max_area))
    norm = np.clip((arr - v_lo) / (v_hi - v_lo), 0.0, 1.0)
    return min_area + norm * (max_area - min_area)


def apply_medium_style(
    fig: plt.Figure,
    axes: Any = None,
    medium: str = "paper",
) -> Dict[str, Any]:
    """
    「达」 Rougier (Ten Simple Rules Fig. 3) & Mobile-Feed Adaptation Engine.

    Applies `get_medium_profile(medium)` (`'paper'`, `'talk'`, `'poster'`, `'social_mobile'`)
    idempotently across an existing Matplotlib `Figure` and its `Axes`, scaling typography,
    line weights, marker areas, spine thicknesses, and grid restraint for instant legibility.
    """
    prof = get_medium_profile(medium)
    prev = getattr(fig, "_academic_medium_profile", None) or get_medium_profile("paper")
    rel_font = float(prof["font_scale"]) / float(prev["font_scale"])
    rel_stroke = float(prof["stroke_scale"]) / float(prev["stroke_scale"])
    rel_marker = float(prof["marker_scale"]) / float(prev["marker_scale"])
    min_pt = float(prof["min_pt"])

    configure_sigmod_rc(scale=float(prof["font_scale"]))

    if axes is None:
        ax_list = list(fig.axes)
    elif isinstance(axes, np.ndarray):
        ax_list = list(axes.ravel())
    elif isinstance(axes, (list, tuple)):
        ax_list = list(axes)
    else:
        ax_list = [axes]

    for ax in ax_list:
        for side, sp in ax.spines.items():
            if sp.get_visible():
                sp.set_linewidth(float(prof["spine_lw"]))
        ax.tick_params(
            axis="both",
            width=max(0.65, float(prof["spine_lw"]) * 0.88),
            length=2.6 * float(prof["stroke_scale"]) ** 0.5,
            labelsize=max(min_pt, 6.5 * float(prof["font_scale"])),
        )
        for item in (ax.title, ax.xaxis.label, ax.yaxis.label):
            cur_sz = float(item.get_fontsize())
            item.set_fontsize(max(min_pt, cur_sz * rel_font))
        for txt in ax.texts:
            cur_sz = float(txt.get_fontsize())
            txt.set_fontsize(max(min_pt * 0.92, cur_sz * rel_font))
        for line in ax.get_lines():
            line.set_linewidth(float(line.get_linewidth()) * rel_stroke)
            ms = float(line.get_markersize())
            if ms > 0:
                line.set_markersize(ms * rel_marker)
        max_bubble_sz = 0.0
        max_bubble_xy: Optional[Tuple[float, float]] = None
        for coll in ax.collections:
            if hasattr(coll, "get_sizes") and hasattr(coll, "set_sizes"):
                szs = np.asarray(coll.get_sizes(), dtype=float)
                if szs.size > 0:
                    new_szs = szs * (rel_marker ** 2)
                    coll.set_sizes(new_szs)
                    if float(new_szs.max()) > max_bubble_sz and hasattr(coll, "get_offsets"):
                        offs = np.asarray(coll.get_offsets(), dtype=float)
                        if offs.ndim == 2 and offs.shape[0] > 0:
                            max_bubble_sz = float(new_szs.max())
                            max_bubble_xy = (float(offs[:, 0].max()), float(offs[:, 1].max()))
        if max_bubble_sz >= 140.0 and max_bubble_xy is not None and rel_marker > 1.01:
            x0, x1 = ax.get_xlim()
            y0, y1 = ax.get_ylim()
            if x1 > x0 and (x1 - max_bubble_xy[0]) < 0.06 * (x1 - x0):
                ax.set_xlim(x0, x1 + 0.055 * (x1 - x0))
            if y1 > y0 and (y1 - max_bubble_xy[1]) < 0.08 * (y1 - y0):
                ax.set_ylim(y0, y1 + 0.075 * (y1 - y0))
        for gl in ax.get_xgridlines() + ax.get_ygridlines():
            gl.set_alpha(float(prof["grid_alpha"]))
        leg = ax.get_legend()
        if leg is not None:
            for ltxt in leg.get_texts():
                ltxt.set_fontsize(max(min_pt * 0.92, float(ltxt.get_fontsize()) * rel_font))

    for fleg in fig.legends:
        for ltxt in fleg.get_texts():
            ltxt.set_fontsize(max(min_pt * 0.92, float(ltxt.get_fontsize()) * rel_font))

    setattr(fig, "_academic_medium_profile", prof)
    return prof


# ==============================================================================
# v19 TWO-SIDED GOLDILOCKS SPATIAL-EQUILIBRIUM AUDITOR (ANTI-PENDULUM!)
# ==============================================================================

_SPATIAL_BALANCE_BANDS: Dict[str, Dict[str, Any]] = {
    "composite": {
        "occ": (0.83, 0.96),
        "ink": (0.18, 0.38),
        "low_t": (0.05, 0.24),
        "dead_max": 0.025,
        "outer": (0.012, 0.058),
        "dense_max": 0.32,
        "quad_std_max": 0.14,
    },
    "architecture": {
        "occ": (0.64, 0.88),
        "ink": (0.14, 0.34),
        "low_t": (0.14, 0.40),
        "dead_max": 0.042,
        "outer": (0.012, 0.060),
        "dense_max": 0.32,
        "quad_std_max": 0.18,
    },
    "plot_grid": {
        "occ": (0.72, 0.94),
        "ink": (0.14, 0.36),
        "low_t": (0.08, 0.32),
        "dead_max": 0.035,
        "outer": (0.012, 0.060),
        "dense_max": 0.32,
        "quad_std_max": 0.16,
    },
}


def audit_spatial_balance(
    path: Union[Path, str],
    genre: str = "composite",
    *,
    grid: int = 24,
    dpi: int = 160,
) -> Dict[str, Any]:
    """
    Two-Sided Goldilocks Spatial-Equilibrium Auditor (v19 — Anti-Pendulum Balance Law).

    Calibrated empirically against real Nature/NeuroCogMap, NeurIPS Oral MoE, CLIP,
    Transformer, U-Net & Rougier plates to catch BOTH extremes simultaneously:
      - `too_sparse`  ("整体布局太空，显得单薄"): floating outer margins, sparse low-ink
                      deserts, oversized dead rectangles, or empty quadrant imbalance.
      - `too_cramped` ("过度塞满"): suffocating ink density, zero breathing corridors,
                      or edge-clipping margins.
      - `balanced`    ("恰到好处"): sits cleanly inside the two-sided Goldilocks band!
    """
    from PIL import Image

    fp = Path(path)
    gkey = str(genre).strip().lower()
    if gkey not in _SPATIAL_BALANCE_BANDS:
        gkey = "composite"
    band = _SPATIAL_BALANCE_BANDS[gkey]

    if fp.suffix.lower() == ".pdf":
        import fitz
        doc = fitz.open(str(fp))
        pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
        arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3]
        doc.close()
    else:
        im = Image.open(fp).convert("RGB")
        arr = np.asarray(im, dtype=np.uint8)

    H, W, _ = arr.shape
    fg = arr.min(axis=2) < 245
    ys, xs = np.where(fg)
    if len(xs) == 0:
        return {
            "file": fp.name, "genre": gkey, "status": "too_sparse", "balanced": False,
            "sparse_issues": ["blank_canvas"], "cramped_issues": [],
            "guidance": ["Render visible content before auditing spatial balance."],
        }

    y0, y1, x0, x1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())
    outer = 1.0 - ((y1 - y0 + 1) * (x1 - x0 + 1)) / float(H * W)
    ink = float(fg.mean())
    fg_crop = fg[y0:y1 + 1, x0:x1 + 1]
    ch, cw = fg_crop.shape

    occ = np.zeros((grid, grid), dtype=bool)
    tile_ink = np.zeros((grid, grid), dtype=float)
    for r in range(grid):
        r0, r1 = int(r * ch / grid), int((r + 1) * ch / grid)
        for c in range(grid):
            c0, c1 = int(c * cw / grid), int((c + 1) * cw / grid)
            t = float(fg_crop[r0:max(r0 + 1, r1), c0:max(c0 + 1, c1)].mean())
            tile_ink[r, c] = t
            occ[r, c] = (t >= 0.015)

    coarse_occ = float(occ.mean())
    low_t = float((tile_ink < 0.04).mean())
    dense_t = float((tile_ink > 0.65).mean())

    # Largest empty rectangle inside content bbox
    heights = np.zeros(grid, dtype=int)
    max_empty = 0
    best_rect = (0, 0, 0, 0)
    for r in range(grid):
        for c in range(grid):
            heights[c] = 0 if occ[r, c] else heights[c] + 1
        for c in range(grid):
            if heights[c] == 0:
                continue
            min_h = int(heights[c])
            for c2 in range(c, grid):
                if heights[c2] == 0:
                    break
                min_h = min(min_h, int(heights[c2]))
                area = min_h * (c2 - c + 1)
                if area > max_empty:
                    max_empty = area
                    best_rect = (r - min_h + 1, c, r, c2)
    dead = max_empty / float(grid * grid)

    # Quadrant balance std dev (4 quadrants of content bbox)
    half = grid // 2
    q_occs = [
        float(occ[:half, :half].mean()),
        float(occ[:half, half:].mean()),
        float(occ[half:, :half].mean()),
        float(occ[half:, half:].mean()),
    ]
    quad_std = float(np.std(q_occs))

    # Human-readable location of worst dead zone
    dr0, dc0, dr1, dc1 = best_rect
    v_loc = "top" if (dr0 + dr1) < grid * 0.8 else ("bottom" if (dr0 + dr1) > grid * 1.2 else "middle")
    h_loc = "left" if (dc0 + dc1) < grid * 0.8 else ("right" if (dc0 + dc1) > grid * 1.2 else "center")
    dead_zone_loc = f"{v_loc}-{h_loc}"

    sparse_issues: List[str] = []
    cramped_issues: List[str] = []
    guidance: List[str] = []

    if coarse_occ < band["occ"][0]:
        sparse_issues.append(f"low_occupancy({coarse_occ:.3f}<{band['occ'][0]:.2f})")
    elif coarse_occ > band["occ"][1]:
        cramped_issues.append(f"over_occupied({coarse_occ:.3f}>{band['occ'][1]:.2f})")

    if ink < band["ink"][0]:
        sparse_issues.append(f"thin_visual_weight({ink:.3f}<{band['ink'][0]:.2f})")
    elif ink > band["ink"][1]:
        cramped_issues.append(f"heavy_ink_density({ink:.3f}>{band['ink'][1]:.2f})")

    if low_t > band["low_t"][1]:
        sparse_issues.append(f"sparse_tile_deserts({low_t:.3f}>{band['low_t'][1]:.2f})")
    elif low_t < band["low_t"][0]:
        cramped_issues.append(f"insufficient_breathing_corridors({low_t:.3f}<{band['low_t'][0]:.2f})")

    if dead > band["dead_max"]:
        sparse_issues.append(f"empty_dead_zone({dead:.3f}>{band['dead_max']:.3f} @ {dead_zone_loc})")

    if outer > band["outer"][1]:
        sparse_issues.append(f"excess_outer_margin({outer:.3f}>{band['outer'][1]:.3f})")
    elif outer < band["outer"][0]:
        cramped_issues.append(f"edge_clip_risk_margin({outer:.3f}<{band['outer'][0]:.3f})")

    if dense_t > band["dense_max"]:
        cramped_issues.append(f"over_dense_blocks({dense_t:.3f}>{band['dense_max']:.2f})")

    if quad_std > band["quad_std_max"]:
        sparse_issues.append(f"quadrant_imbalance(std={quad_std:.3f}>{band['quad_std_max']:.2f})")

    if sparse_issues and cramped_issues:
        status = "mixed_imbalance"
        guidance.append(
            f"Redistribute weight from crowded blocks into the {dead_zone_loc} dead zone; "
            "match panel aspect ratios rather than adding or deleting content blindly."
        )
    elif sparse_issues:
        status = "too_sparse"
        guidance.append(
            f"Tighten wasted outer margins / row aspect ratio and scale primary elements & typography up "
            f"+12-18% around {dead_zone_loc} — DO NOT cram decorative filler boxes or prose!"
        )
    elif cramped_issues:
        status = "too_cramped"
        guidance.append(
            "Restore 14-22 px inter-panel breathing corridors or split overloaded subpanels — "
            "keep occupancy inside the two-sided Goldilocks band without swinging back to sparse."
        )
    else:
        status = "balanced"

    return {
        "file": fp.name,
        "genre": gkey,
        "status": status,
        "balanced": status == "balanced",
        "aspect_ratio": round(W / float(H), 2),
        "occ": round(coarse_occ, 3),
        "ink": round(ink, 3),
        "low_t": round(low_t, 3),
        "dead": round(dead, 3),
        "dead_zone_loc": dead_zone_loc,
        "outer": round(outer, 3),
        "dense_t": round(dense_t, 3),
        "quad_std": round(quad_std, 3),
        "quadrant_occs": [round(q, 3) for q in q_occs],
        "target_band": band,
        "sparse_issues": sparse_issues,
        "cramped_issues": cramped_issues,
        "guidance": guidance,
    }


# Re-export v18 Nature / NeurIPS Oral Pure-Vector Scientific Idioms for single-import convenience
from scientific_idioms import (  # noqa: E402,F401
    NATURE_NETWORK_7,
    NATURE_PASTEL_4,
    add_pure_vector_colorbar,
    draw_standalone_vector_colorbar,
    plot_3d_inflated_cortex,
    plot_alluvial_sankey_flow,
    plot_ci_forest_shift,
    plot_circular_chord_connectome,
    plot_correspondence_card_grid,
    plot_dense_3arm_tsne,
    plot_gradcam_attribution_grid,
    plot_isometric_hierarchy_pyramid,
    plot_isometric_layer_stack,
    plot_layer_parcel_bubble_matrix,
    plot_mirrored_correspondence_bars,
    plot_moe_routing_dynamics,
    plot_radial_polar_grouped_bars,
    plot_rougier_paper_vs_talk_dynamical,
    plot_split_lower_triangle_rsa_pair,
    plot_venn_specialization_contrast,
)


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
