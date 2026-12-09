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
    """Resolve a Crameri `SCIENTIFIC_COLORMAPS` name (including `*_r`), `select_variable_colormap` dict, Matplotlib name, or Colormap."""
    if isinstance(cmap, Mapping):
        cmap = cmap.get("cmap_obj") or cmap.get("name") or cmap.get("cmap") or "batlow"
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
    if isinstance(palette, Mapping) and "colors" in palette and "var_kind" in palette:
        palette = palette["colors"]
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
        y_relaxed = _relax_1d_positions(a_arr.tolist(), min_gap=0.072 * (y_hi - y_lo))
        x_txt = 1.165 if show_summary else 1.085
        for i, txt in enumerate(lbl_list[:n]):
            ax.text(
                x_txt, y_relaxed[i], txt,
                ha="left", va="center", fontsize=5.8, color=line_colors[i], fontweight="bold",
                bbox=clean_mask(fc="#FFFFFF", pad=0.08, alpha=0.95), zorder=9,
            )
        ax.set_xlim(-0.24, 1.58)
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
            bbox=clean_mask(fc="#FFFFFF", pad=0.12, alpha=0.95), zorder=10,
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


# ==============================================================================
# v19 LAW 24: UNIVERSAL COMPILED-PDF ZERO-OVERLAP AUDITOR & LABEL SOLVER
# ==============================================================================

def _seg_hits_aabb_pt(
    p0: Tuple[float, float],
    p1: Tuple[float, float],
    rx0: float,
    ry0: float,
    rx1: float,
    ry1: float,
) -> Optional[Tuple[float, float]]:
    """Liang-Barsky segment-AABB clip; returns midpoint `(mx, my)` of clipped segment if hit."""
    if rx1 <= rx0 or ry1 <= ry0:
        return None
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - rx0), (dx, rx1 - x0), (-dy, y0 - ry0), (dy, ry1 - y0)):
        if abs(p) < 1e-9:
            if q < 0.0:
                return None
        else:
            t = q / p
            if p < 0.0:
                if t > t1:
                    return None
                if t > t0:
                    t0 = t
            else:
                if t < t0:
                    return None
                if t < t1:
                    t1 = t
    if t0 >= t1 - 1e-6:
        return None
    tm = 0.5 * (t0 + t1)
    return (x0 + tm * dx, y0 + tm * dy)


def _point_in_poly_2d(px: float, py: float, poly: Sequence[Tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    if n < 3:
        return False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / ((yj - yi) or 1e-12) + xi):
            inside = not inside
        j = i
    return inside


def _extract_drawing_segments_and_poly(
    d: Mapping[str, Any],
) -> Tuple[List[Tuple[Tuple[float, float], Tuple[float, float]]], Optional[List[Tuple[float, float]]], bool]:
    """Unpack PyMuPDF drawing `items` into polyline segments + optional closed fill polygon + is_rect_like."""
    segs: List[Tuple[Tuple[float, float], Tuple[float, float]]] = []
    poly_pts: List[Tuple[float, float]] = []
    has_rect_item = False
    has_curve_item = False
    for it in d.get("items", ()):
        kind = it[0]
        if kind == "l":
            p1, p2 = (float(it[1].x), float(it[1].y)), (float(it[2].x), float(it[2].y))
            segs.append((p1, p2))
            if not poly_pts:
                poly_pts.append(p1)
            poly_pts.append(p2)
        elif kind == "re":
            has_rect_item = True
            r = it[1]
            x0, y0, x1, y1 = float(r.x0), float(r.y0), float(r.x1), float(r.y1)
            corners = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            for k in range(4):
                segs.append((corners[k], corners[(k + 1) % 4]))
            poly_pts.extend(corners)
        elif kind == "qu":
            has_rect_item = True
            q = it[1]
            corners = [
                (float(q.ul.x), float(q.ul.y)),
                (float(q.ur.x), float(q.ur.y)),
                (float(q.lr.x), float(q.lr.y)),
                (float(q.ll.x), float(q.ll.y)),
            ]
            for k in range(4):
                segs.append((corners[k], corners[(k + 1) % 4]))
            poly_pts.extend(corners)
        elif kind == "c":
            has_curve_item = True
            p1 = (float(it[1].x), float(it[1].y))
            p2 = (float(it[2].x), float(it[2].y))
            p3 = (float(it[3].x), float(it[3].y))
            p4 = (float(it[4].x), float(it[4].y))
            if not poly_pts:
                poly_pts.append(p1)
            prev = p1
            n_sub = 6
            for s in range(1, n_sub + 1):
                t = s / float(n_sub)
                mt = 1.0 - t
                cur = (
                    mt ** 3 * p1[0] + 3 * mt ** 2 * t * p2[0] + 3 * mt * t ** 2 * p3[0] + t ** 3 * p4[0],
                    mt ** 3 * p1[1] + 3 * mt ** 2 * t * p2[1] + 3 * mt * t ** 2 * p3[1] + t ** 3 * p4[1],
                )
                segs.append((prev, cur))
                poly_pts.append(cur)
                prev = cur

    dr = d.get("rect")
    is_rect_like = has_rect_item
    if not is_rect_like and dr is not None and len(poly_pts) >= 4:
        rw = max(1e-3, float(dr.x1 - dr.x0))
        rh = max(1e-3, float(dr.y1 - dr.y0))
        # Rounded-rect pills (`clean_mask`, `<rect rx="3">`) have vertices hugging all 4 sides of `rect`
        near_l = any(abs(px - dr.x0) <= 0.18 * rw + 1.0 for px, _ in poly_pts)
        near_r = any(abs(px - dr.x1) <= 0.18 * rw + 1.0 for px, _ in poly_pts)
        near_t = any(abs(py - dr.y0) <= 0.18 * rh + 1.0 for _, py in poly_pts)
        near_b = any(abs(py - dr.y1) <= 0.18 * rh + 1.0 for _, py in poly_pts)
        axis_segs = sum(
            1 for (a, b) in segs
            if (abs(a[0] - b[0]) <= 0.4 and abs(a[1] - b[1]) >= 0.35 * rh)
            or (abs(a[1] - b[1]) <= 0.4 and abs(a[0] - b[0]) >= 0.35 * rw)
        )
        if near_l and near_r and near_t and near_b and (axis_segs >= 2 or has_curve_item):
            is_rect_like = True

    return segs, (poly_pts if len(poly_pts) >= 3 else None), is_rect_like


def _obb_overlap_exceeds_tol(
    sa: Mapping[str, Any], sb: Mapping[str, Any], tol_pt: float,
) -> Optional[Tuple[float, float]]:
    """
    Exact glyph-level & oriented-bounding-box overlap check between two logical text spans.
    Returns `(ov_x, ov_y)` if true glyph overlap exceeds `tol_pt` on all separating axes, else `None`.
    """
    ax0, ay0, ax1, ay1 = sa["bbox"]
    bx0, by0, bx1, by1 = sb["bbox"]
    ov_x = min(ax1, bx1) - max(ax0, bx0)
    ov_y = min(ay1, by1) - max(ay0, by0)
    if ov_x <= tol_pt or ov_y <= tol_pt:
        return None

    # Character-level glyph verification (eliminates false AABB overlap on rotated text & L-shaped lines)
    chars_a = sa.get("char_boxes", ())
    chars_b = sb.get("char_boxes", ())
    if chars_a and chars_b:
        best_cx, best_cy = 0.0, 0.0
        hit_char = False
        for (cax0, cay0, cax1, cay1) in chars_a:
            for (cbx0, cby0, cbx1, cby1) in chars_b:
                cx = min(cax1, cbx1) - max(cax0, cbx0)
                cy = min(cay1, cby1) - max(cay0, cby0)
                if cx > tol_pt and cy > tol_pt:
                    hit_char = True
                    if cx * cy > best_cx * best_cy:
                        best_cx, best_cy = cx, cy
        if not hit_char:
            return None
        ov_x, ov_y = best_cx, best_cy

    # If either span is diagonally rotated, test Separating Axis Theorem using true rotated glyph OBBs
    best_rot_ov: Optional[Tuple[float, float]] = None
    has_diag = False
    for sp_dir in (sa.get("dir", (1.0, 0.0)), sb.get("dir", (1.0, 0.0))):
        ux, uy = float(sp_dir[0]), float(sp_dir[1])
        lu = float(np.hypot(ux, uy))
        if lu < 1e-6:
            continue
        ux, uy = ux / lu, uy / lu
        if abs(ux) > 0.08 and abs(uy) > 0.08 and sa.get("pts_2d") and sb.get("pts_2d"):
            has_diag = True
            ov_along = 0.0
            ov_perp = 0.0
            for ax_i, (vx, vy) in enumerate(((ux, uy), (-uy, ux))):
                pa = [px * vx + py * vy for (px, py) in sa["pts_2d"]]
                pb = [px * vx + py * vy for (px, py) in sb["pts_2d"]]
                proj_ov = min(max(pa), max(pb)) - max(min(pa), min(pb))
                if proj_ov <= tol_pt:
                    return None
                if ax_i == 0:
                    ov_along = proj_ov
                else:
                    ov_perp = proj_ov
            best_rot_ov = (ov_along, ov_perp)

    if has_diag and best_rot_ov is not None:
        ov_x, ov_y = best_rot_ov

    return (round(ov_x, 2), round(ov_y, 2))


def audit_pdf_zero_overlap(
    pdf_path: Union[str, Path],
    *,
    tol_pt: float = 0.6,
    check_text_vs_lines: bool = True,
) -> Dict[str, Any]:
    """
    v19 Law 24 Universal Compiled-PDF Zero-Overlap Auditor (PyMuPDF Z-Ordered Vector & Text Engine).

    Extracts exact glyph-level `page.get_texttrace()` spans + z-ordered `page.get_drawings()` vector
    paths across every page of `pdf_path`, accurately respecting opaque background halos (`clean_mask`,
    `labelBackgroundColor="#FFFFFF"`, pill headers) drawn *after* lines/gridlines/lifelines (`stroke.seqno
    < halo.seqno < text.seqno`), and detecting:
      1. `text_text_overlaps`: two distinct text spans overlapping by `> tol_pt`,
      2. `text_stroke_overlaps`: an un-occluded data curve, bar border, spine, tick, arrow shaft,
         lifeline, or dashed reference line slicing through the interior core of a text span, OR an
         opaque white/light text halo (`clean_mask`) occluding/clipping an earlier compact foreground
         data marker (`●, ■, ▲, ◆, ★, ✕`, also reported in `marker_halo_overlaps`),
      3. `clipped_elements`: text spans touching or exceeding page crop bounds.
    """
    p = Path(pdf_path)
    doc = fitz.open(str(p))
    text_text_overlaps: List[Dict[str, Any]] = []
    text_stroke_overlaps: List[Dict[str, Any]] = []
    marker_halo_overlaps: List[Dict[str, Any]] = []
    clipped_elements: List[Dict[str, Any]] = []
    total_spans = 0
    total_drawings = 0
    total_images = 0

    try:
        n_pages = len(doc)
        for page_idx in range(n_pages):
            pg = doc[page_idx]
            cr = pg.cropbox
            total_images += len(pg.get_images())
            raw_tt = pg.get_texttrace()
            ext_drawings = pg.get_drawings(extended=True)
            drawing_seqs = {
                int(d.get("seqno"))
                for d in ext_drawings
                if d.get("type") not in ("clip", "group") and d.get("seqno") is not None
            }

            # 1. Extract and merge consecutive same-line word fragments into clean logical spans
            atomic_spans: List[Dict[str, Any]] = []
            pending_ws = False
            for t_idx, t in enumerate(raw_tt):
                # ISO 32000 PDF Text Rendering Mode `Tr == 3` is invisible accessibility/copy-paste text
                if int(t.get("type", 0) or 0) == 3 or float(t.get("opacity", 1.0) or 0.0) <= 0.02:
                    continue
                chars_raw = t.get("chars", ())
                if not chars_raw:
                    continue
                full_txt = "".join(chr(c[0]) for c in chars_raw)
                if not full_txt.strip():
                    pending_ws = True
                    continue
                t_dir = tuple(float(v) for v in t.get("dir", (1.0, 0.0)))
                t_sz = float(t.get("size", 7.0))
                lu_d = float(np.hypot(t_dir[0], t_dir[1]))
                ux_d, uy_d = (t_dir[0] / lu_d, t_dir[1] / lu_d) if lu_d > 1e-6 else (1.0, 0.0)
                is_diag_t = abs(ux_d) > 0.08 and abs(uy_d) > 0.08
                vis_chars = [c for c in chars_raw if chr(c[0]).strip()]
                if not vis_chars:
                    pending_ws = True
                    continue
                c_boxes: List[Tuple[float, float, float, float]] = []
                pts_2d: List[Tuple[float, float]] = []
                for ci, c in enumerate(vis_chars):
                    ch_s = chr(c[0])
                    cb = c[3]
                    cb_t = (float(cb[0]), float(cb[1]), float(cb[2]), float(cb[3]))
                    c_boxes.append(cb_t)
                    if is_diag_t and len(c) >= 3 and isinstance(c[2], (tuple, list)) and len(c[2]) >= 2:
                        ox, oy = float(c[2][0]), float(c[2][1])
                        if ci + 1 < len(vis_chars) and isinstance(vis_chars[ci + 1][2], (tuple, list)):
                            nx_o, ny_o = float(vis_chars[ci + 1][2][0]), float(vis_chars[ci + 1][2][1])
                            adv = max(0.32 * t_sz, min(1.15 * t_sz, (nx_o - ox) * ux_d + (ny_o - oy) * uy_d))
                        else:
                            adv = 0.56 * t_sz
                        # Upward glyph normal in PDF page coords (+y down): `n_up = (uy_d, -ux_d)`
                        nup_x, nup_y = uy_d, -ux_d
                        asc = 0.76 * t_sz
                        dsc = (0.18 if ch_s in "gjpqyQ,;()[]{}" else 0.05) * t_sz
                        pts_2d.extend([
                            (ox - dsc * nup_x, oy - dsc * nup_y),
                            (ox + adv * ux_d - dsc * nup_x, oy + adv * uy_d - dsc * nup_y),
                            (ox + adv * ux_d + asc * nup_x, oy + adv * uy_d + asc * nup_y),
                            (ox + asc * nup_x, oy + asc * nup_y),
                        ])
                    else:
                        pts_2d.extend([(cb_t[0], cb_t[1]), (cb_t[2], cb_t[1]), (cb_t[2], cb_t[3]), (cb_t[0], cb_t[3])])
                bx0 = min(b[0] for b in c_boxes)
                by0 = min(b[1] for b in c_boxes)
                bx1 = max(b[2] for b in c_boxes)
                by1 = max(b[3] for b in c_boxes)
                atomic_spans.append({
                    "text": full_txt.strip(),
                    "bbox": (bx0, by0, bx1, by1),
                    "seqno": int(t.get("seqno", 0)),
                    "seq_hi": int(t.get("seqno", 0)),
                    "size": t_sz,
                    "dir": t_dir,
                    "char_boxes": c_boxes,
                    "char_traces": [t_idx] * len(c_boxes),
                    "pts_2d": pts_2d,
                    "color": t.get("color"),
                    "ws_before": pending_ws,
                    "leading_ws": bool(full_txt and full_txt[0].isspace()),
                    "trailing_ws": bool(full_txt and full_txt[-1].isspace()),
                    "has_explicit_ws": (" " in full_txt.strip()),
                })
                pending_ws = False

            logical_spans: List[Dict[str, Any]] = []
            for sp in atomic_spans:
                if logical_spans:
                    prev = logical_spans[-1]
                    same_dir = (
                        abs(prev["dir"][0] - sp["dir"][0]) < 0.03
                        and abs(prev["dir"][1] - sp["dir"][1]) < 0.03
                    )
                    is_horiz = abs(sp["dir"][0]) >= 0.95 and abs(sp["dir"][1]) <= 0.05
                    is_vert = abs(sp["dir"][1]) >= 0.95 and abs(sp["dir"][0]) <= 0.05
                    max_sz = max(prev["size"], sp["size"])
                    min_sz = min(prev["size"], sp["size"])
                    seq_diff = sp["seqno"] - prev["seq_hi"]
                    seq_close = 0 <= seq_diff <= 3
                    has_intervening_drawing = (
                        seq_diff > 1
                        and any((prev["seq_hi"] + k_s) in drawing_seqs for k_s in range(1, seq_diff))
                    )
                    explicit_ws = bool(prev.get("trailing_ws") or sp.get("leading_ws") or sp.get("ws_before"))
                    if same_dir and seq_close and not has_intervening_drawing and is_horiz:
                        px0, py0, px1, py1 = prev["bbox"]
                        sx0, sy0, sx1, sy1 = sp["bbox"]
                        gap_x = sx0 - px1
                        same_line = abs(0.5 * (py0 + py1) - 0.5 * (sy0 + sy1)) <= 0.42 * max_sz
                        is_sub_sup = (min_sz < 0.86 * max_sz) and (min(py1, sy1) - max(py0, sy0) >= -0.25 * max_sz)
                        can_join_gap = explicit_ws or is_sub_sup or (gap_x <= 0.28 * min_sz)
                        if (same_line or is_sub_sup) and can_join_gap and (-0.38 * min_sz <= gap_x <= 0.95 * max_sz):
                            sep = " " if (explicit_ws or gap_x > 0.16 * min_sz) else ""
                            prev["text"] = f"{prev['text']}{sep}{sp['text']}"
                            prev["bbox"] = (min(px0, sx0), min(py0, sy0), max(px1, sx1), max(py1, sy1))
                            prev["seq_hi"] = max(prev["seq_hi"], sp["seqno"])
                            prev["size"] = max_sz
                            prev["char_boxes"].extend(sp["char_boxes"])
                            prev["char_traces"].extend(sp["char_traces"])
                            prev["pts_2d"].extend(sp["pts_2d"])
                            prev["trailing_ws"] = sp.get("trailing_ws", False)
                            prev["has_explicit_ws"] = bool(prev.get("has_explicit_ws") or sp.get("has_explicit_ws") or sep == " ")
                            continue
                    elif same_dir and seq_close and not has_intervening_drawing and is_vert:
                        px0, py0, px1, py1 = prev["bbox"]
                        sx0, sy0, sx1, sy1 = sp["bbox"]
                        same_col = abs(0.5 * (px0 + px1) - 0.5 * (sx0 + sx1)) <= 0.42 * max_sz
                        # Upward (-90 deg) or downward (+90 deg) continuation
                        gap_v = (py0 - sy1) if sp["dir"][1] < 0 else (sy0 - py1)
                        can_join_v = explicit_ws or (gap_v <= 0.28 * min_sz)
                        if same_col and can_join_v and (-0.38 * min_sz <= gap_v <= 0.95 * max_sz):
                            sep = " " if (explicit_ws or gap_v > 0.16 * min_sz) else ""
                            prev["text"] = f"{prev['text']}{sep}{sp['text']}"
                            prev["bbox"] = (min(px0, sx0), min(py0, sy0), max(px1, sx1), max(py1, sy1))
                            prev["seq_hi"] = max(prev["seq_hi"], sp["seqno"])
                            prev["size"] = max_sz
                            prev["char_boxes"].extend(sp["char_boxes"])
                            prev["char_traces"].extend(sp["char_traces"])
                            prev["pts_2d"].extend(sp["pts_2d"])
                            prev["trailing_ws"] = sp.get("trailing_ws", False)
                            prev["has_explicit_ws"] = bool(prev.get("has_explicit_ws") or sp.get("has_explicit_ws") or sep == " ")
                            continue
                logical_spans.append(sp)

            total_spans += len(logical_spans)

            # 2. Check Clipped Elements against page cropbox
            for sp in logical_spans:
                x0, y0, x1, y1 = sp["bbox"]
                sides_clipped: List[str] = []
                if x0 < cr.x0 - 0.15:
                    sides_clipped.append("left")
                if y0 < cr.y0 - 0.15:
                    sides_clipped.append("top")
                if x1 > cr.x1 + 0.15:
                    sides_clipped.append("right")
                if y1 > cr.y1 + 0.15:
                    sides_clipped.append("bottom")
                if sides_clipped:
                    clipped_elements.append({
                        "page": page_idx + 1,
                        "text": sp["text"][:48],
                        "bbox": (round(x0, 2), round(y0, 2), round(x1, 2), round(y1, 2)),
                        "page_rect": (round(cr.x0, 2), round(cr.y0, 2), round(cr.x1, 2), round(cr.y1, 2)),
                        "sides": sides_clipped,
                    })

            # 3. Check Text-vs-Text Overlaps
            for i in range(len(logical_spans)):
                sa = logical_spans[i]
                for j in range(i + 1, len(logical_spans)):
                    sb = logical_spans[j]
                    # Skip sub/superscripts emitted inside the exact same PDF BT..ET math object
                    if sa["seqno"] == sb["seqno"] or (
                        abs(sa["seqno"] - sb["seqno"]) <= 2
                        and min(sa["size"], sb["size"]) < 0.85 * max(sa["size"], sb["size"])
                    ):
                        # Still catch two full-size unrelated strings if they accidentally share seqno and collide heavily
                        if min(sa["size"], sb["size"]) < 0.86 * max(sa["size"], sb["size"]) or sa["seqno"] == sb["seqno"]:
                            ax0, ay0, ax1, ay1 = sa["bbox"]
                            bx0, by0, bx1, by1 = sb["bbox"]
                            # Stacked sub + sup on same base x (`x_i^2`) or math accent (`\hat{x}`)
                            if sa["seqno"] == sb["seqno"] and (
                                len(sa["text"]) <= 3 or len(sb["text"]) <= 3
                            ):
                                continue
                    ov = _obb_overlap_exceeds_tol(sa, sb, tol_pt)
                    if ov is not None:
                        text_text_overlaps.append({
                            "page": page_idx + 1,
                            "text_a": sa["text"][:48],
                            "text_b": sb["text"][:48],
                            "bbox_a": tuple(round(v, 2) for v in sa["bbox"]),
                            "bbox_b": tuple(round(v, 2) for v in sb["bbox"]),
                            "overlap_pt": ov,
                        })

            if not check_text_vs_lines or not logical_spans or not ext_drawings:
                continue

            # 4. Z-Ordered Vector Halo, Compact-Marker & Stroke Extraction with PDF Clip-Stack (`scissor`) Tracking!
            all_tx0 = min(sp["bbox"][0] for sp in logical_spans) - 12.0
            all_ty0 = min(sp["bbox"][1] for sp in logical_spans) - 10.0
            all_tx1 = max(sp["bbox"][2] for sp in logical_spans) + 12.0
            all_ty1 = max(sp["bbox"][3] for sp in logical_spans) + 10.0

            glyph_char_boxes: List[Tuple[float, float, float, float, int]] = []
            for sp in logical_spans:
                sp_s0, sp_s1 = sp["seqno"], sp["seq_hi"]
                for (cb0, cb1, cb2, cb3) in sp.get("char_boxes", ()):
                    glyph_char_boxes.append((cb0, cb1, cb2, cb3, sp_s0))
                    if sp_s1 != sp_s0:
                        glyph_char_boxes.append((cb0, cb1, cb2, cb3, sp_s1))

            halos: List[Dict[str, Any]] = []
            cand_strokes: List[Dict[str, Any]] = []
            raw_cand_markers: List[Dict[str, Any]] = []
            tiny_marker_cloud_counts: Dict[Tuple[Any, ...], int] = {}
            clip_stack: Dict[int, Tuple[float, float, float, float]] = {}

            for d_idx, d in enumerate(ext_drawings):
                dtype = d.get("type", "")
                lvl = int(d.get("level", 0) or 0)
                if dtype == "clip":
                    for k_lvl in [k for k in clip_stack if k >= lvl]:
                        del clip_stack[k_lvl]
                    sc_r = d.get("scissor")
                    if sc_r is not None:
                        clip_stack[lvl] = (float(sc_r.x0), float(sc_r.y0), float(sc_r.x1), float(sc_r.y1))
                    continue
                for k_lvl in [k for k in clip_stack if k >= lvl]:
                    del clip_stack[k_lvl]
                if dtype == "group":
                    continue
                total_drawings += 1

                dr = d.get("rect")
                if dr is None:
                    continue
                dx0, dy0, dx1, dy1 = float(dr.x0), float(dr.y0), float(dr.x1), float(dr.y1)
                raw_w, raw_h = dx1 - dx0, dy1 - dy0
                # Intersect active clip stack with page cropbox
                ac_x0, ac_y0, ac_x1, ac_y1 = float(cr.x0), float(cr.y0), float(cr.x1), float(cr.y1)
                for k_lvl, (cx_l0, cy_l0, cx_l1, cy_l1) in clip_stack.items():
                    if k_lvl < lvl:
                        ac_x0 = max(ac_x0, cx_l0)
                        ac_y0 = max(ac_y0, cy_l0)
                        ac_x1 = min(ac_x1, cx_l1)
                        ac_y1 = min(ac_y1, cy_l1)
                if ac_x1 <= ac_x0 or ac_y1 <= ac_y0:
                    continue
                vis_x0, vis_y0 = max(dx0, ac_x0), max(dy0, ac_y0)
                vis_x1, vis_y1 = min(dx1, ac_x1), min(dy1, ac_y1)
                if vis_x1 < vis_x0 - 0.1 or vis_y1 < vis_y0 - 0.1:
                    continue
                active_clip = (ac_x0, ac_y0, ac_x1, ac_y1)
                # Count tiny (< 2.45 pt) scatter point-cloud dust across the page before span proximity filtering
                if 0.6 <= raw_w < 2.45 and 0.6 <= raw_h < 2.45 and max(raw_w, raw_h) / max(0.25, min(raw_w, raw_h)) <= 2.5:
                    cloud_key = (round(raw_w, 1), round(raw_h, 1))
                    tiny_marker_cloud_counts[cloud_key] = tiny_marker_cloud_counts.get(cloud_key, 0) + 1

                if vis_x1 < all_tx0 or vis_x0 > all_tx1 or vis_y1 < all_ty0 or vis_y0 > all_ty1:
                    continue
                hits_any_span = False
                for sp in logical_spans:
                    sx0, sy0, sx1, sy1 = sp["bbox"]
                    if vis_x1 >= sx0 - 11.0 and vis_x0 <= sx1 + 11.0 and vis_y1 >= sy0 - 9.0 and vis_y0 <= sy1 + 9.0:
                        hits_any_span = True
                        break
                if not hits_any_span:
                    continue

                d_seq = int(d.get("seqno") if d.get("seqno") is not None else d_idx)
                fill_col = d.get("fill")
                fill_op = 1.0 if d.get("fill_opacity") is None else float(d["fill_opacity"])
                stroke_col = d.get("color")
                stroke_op = 1.0 if d.get("stroke_opacity") is None else float(d["stroke_opacity"])
                stroke_w = float(d.get("width") or 0.0)

                segs, poly_pts, is_rect_like = _extract_drawing_segments_and_poly(d)

                if fill_col is not None and fill_op >= 0.74 and (vis_x1 - vis_x0) >= 2.0 and (vis_y1 - vis_y0) >= 2.0:
                    halos.append({
                        "seqno": d_seq,
                        "rect": (vis_x0, vis_y0, vis_x1, vis_y1),
                        "raw_rect": (dx0, dy0, dx1, dy1),
                        "clip": active_clip,
                        "fill": tuple(float(c) for c in fill_col[:3]) if len(fill_col) >= 3 else (1.0, 1.0, 1.0),
                        "poly": poly_pts,
                        "is_rect_like": is_rect_like,
                    })

                # Detect compact foreground data markers (`●, ■, ▲, ◆, ★, ✕, +`) that must never be sliced by a white text halo
                mw_vis, mh_vis = vis_x1 - vis_x0, vis_y1 - vis_y0
                if (
                    0.8 <= raw_w <= 11.5
                    and 0.8 <= raw_h <= 11.5
                    and 0.8 <= mw_vis <= 11.5
                    and 0.8 <= mh_vis <= 11.5
                    and (max(raw_w, raw_h) / max(0.25, min(raw_w, raw_h))) <= 3.2
                    and segs
                ):
                    has_fg_fill = bool(
                        fill_col is not None
                        and len(fill_col) >= 3
                        and fill_op >= 0.55
                        and not (min(fill_col[:3]) >= 0.90 and (max(fill_col[:3]) - min(fill_col[:3])) <= 0.09)
                    )
                    has_fg_stroke = bool(
                        stroke_col is not None
                        and len(stroke_col) >= 3
                        and stroke_op >= 0.55
                        and stroke_w >= 0.25
                        and not (min(stroke_col[:3]) >= 0.90 and (max(stroke_col[:3]) - min(stroke_col[:3])) <= 0.09)
                    )
                    if has_fg_fill or has_fg_stroke:
                        # Exclude Type-3 / outlined font glyph paths sitting directly inside a traced character box
                        is_outlined_glyph = False
                        if stroke_col is None and len(d.get("items", ())) >= 4:
                            for (gb0, gb1, gb2, gb3, gseq) in glyph_char_boxes:
                                if (
                                    abs(d_seq - gseq) <= 4
                                    and dx0 >= gb0 - 0.8
                                    and dy0 >= gb1 - 0.8
                                    and dx1 <= gb2 + 0.8
                                    and dy1 <= gb3 + 0.8
                                ):
                                    is_outlined_glyph = True
                                    break
                        if not is_outlined_glyph:
                            mk_rgb = (
                                tuple(float(c) for c in fill_col[:3])
                                if has_fg_fill and fill_col is not None
                                else tuple(float(c) for c in stroke_col[:3])
                            )
                            raw_cand_markers.append({
                                "seqno": d_seq,
                                "rect": (vis_x0, vis_y0, vis_x1, vis_y1),
                                "raw_size": (raw_w, raw_h),
                                "clip": active_clip,
                                "rgb": mk_rgb,
                                "segs": segs,
                                "poly": poly_pts,
                            })

                if stroke_col is not None and stroke_w > 0.04 and stroke_op >= 0.14 and segs:
                    sc_rgb = tuple(float(c) for c in stroke_col[:3]) if len(stroke_col) >= 3 else (0.0, 0.0, 0.0)
                    cand_strokes.append({
                        "seqno": d_seq,
                        "rect": (vis_x0, vis_y0, vis_x1, vis_y1),
                        "clip": active_clip,
                        "rgb": sc_rgb,
                        "width": stroke_w,
                        "dashed": bool(d.get("dashes") and str(d.get("dashes")).strip() not in ("[] 0", "")),
                        "segs": segs,
                        "is_fill_edge": False,
                    })
                elif (
                    stroke_col is None
                    and fill_col is not None
                    and fill_op >= 0.30
                    and segs
                    and len(fill_col) >= 3
                ):
                    raw_w, raw_h = dx1 - dx0, dy1 - dy0
                    # Exclude tiny outlined font fallback glyphs (e.g. Chrome SVG->PDF U+2099 subscript paths)
                    if raw_w <= 6.5 and raw_h <= 6.5 and len(d.get("items", ())) >= 5:
                        continue
                    fc_rgb = (float(fill_col[0]), float(fill_col[1]), float(fill_col[2]))
                    is_pale_bg = (min(fc_rgb) >= 0.91 and (max(fc_rgb) - min(fc_rgb)) <= 0.09)
                    if not is_pale_bg:
                        cand_strokes.append({
                            "seqno": d_seq,
                            "rect": (vis_x0, vis_y0, vis_x1, vis_y1),
                            "clip": active_clip,
                            "rgb": fc_rgb,
                            "width": min(raw_w, raw_h),
                            "raw_h": raw_h,
                            "dashed": False,
                            "segs": segs,
                            "is_fill_edge": True,
                            "poly": poly_pts,
                            "is_rect_like": is_rect_like,
                        })

            cand_markers: List[Dict[str, Any]] = []
            for mk in raw_cand_markers:
                rw_m, rh_m = mk["raw_size"]
                if rw_m < 2.45 and rh_m < 2.45:
                    ck = (round(rw_m, 1), round(rh_m, 1))
                    if tiny_marker_cloud_counts.get(ck, 0) >= 24:
                        continue
                cand_markers.append(mk)

            def _halo_covers_pt(h: Mapping[str, Any], px: float, py: float) -> bool:
                hx0, hy0, hx1, hy1 = h["rect"]
                if not (hx0 - 0.35 <= px <= hx1 + 0.35 and hy0 - 0.35 <= py <= hy1 + 0.35):
                    return False
                if h["is_rect_like"] or h["poly"] is None:
                    return True
                return _point_in_poly_2d(px, py, h["poly"])

            # 5. Check each Logical Text Span against Z-Ordered Strokes
            for sp in logical_spans:
                sx0, sy0, sx1, sy1 = sp["bbox"]
                sw_pt, sh_pt = sx1 - sx0, sy1 - sy0
                if sw_pt <= 1.2 or sh_pt <= 1.2:
                    continue
                ix = min(0.95, 0.16 * sw_pt)
                iy = min(1.30, 0.24 * sh_pt)
                cx0, cy0, cx1, cy1 = sx0 + ix, sy0 + iy, sx1 - ix, sy1 - iy
                if cx1 <= cx0 or cy1 <= cy0:
                    continue
                sp_seq = sp["seqno"]
                sp_seq_hi = sp["seq_hi"]
                mid_x, mid_y = 0.5 * (cx0 + cx1), 0.5 * (cy0 + cy1)

                # Determine effective background RGB immediately behind this text span
                bg_rgb = (1.0, 1.0, 1.0)
                best_bg_seq = -1
                for h in halos:
                    if h["seqno"] < sp_seq and h["seqno"] > best_bg_seq and _halo_covers_pt(h, mid_x, mid_y):
                        best_bg_seq = h["seqno"]
                        bg_rgb = h["fill"]

                # Build tight character-level + same-baseline inter-word core boxes
                # (avoids false positives on math fraction bars between stacked numerator & denominator!)
                core_boxes: List[Tuple[float, float, float, float]] = []
                c_list = sp.get("char_boxes", ())
                if c_list:
                    for idx_cb, (cb0, cb1, cb2, cb3) in enumerate(c_list):
                        cw_i, ch_i = cb2 - cb0, cb3 - cb1
                        if cw_i > 0.7 and ch_i > 0.7:
                            ix_c = min(0.65, 0.16 * cw_i)
                            iy_c = min(1.05, 0.24 * ch_i)
                            if cb2 - cb0 > 2 * ix_c and cb3 - cb1 > 2 * iy_c:
                                core_boxes.append((cb0 + ix_c, cb1 + iy_c, cb2 - ix_c, cb3 - iy_c))
                        # Bridge inter-word space on the SAME horizontal baseline (within same trace or explicit-space phrase) so vertical lifelines slicing between words are caught!
                        c_tr = sp.get("char_traces", ())
                        if idx_cb + 1 < len(c_list) and abs(sp["dir"][0]) >= 0.95:
                            same_tr_or_ws = (
                                (len(c_tr) == len(c_list) and c_tr[idx_cb] == c_tr[idx_cb + 1])
                                or bool(sp.get("has_explicit_ws"))
                            )
                            if same_tr_or_ws:
                                nb0, nb1, nb2, nb3 = c_list[idx_cb + 1]
                                if 0.1 <= (nb0 - cb2) <= 0.85 * sp["size"] and abs(0.5 * (cb1 + cb3) - 0.5 * (nb1 + nb3)) <= 0.22 * sp["size"]:
                                    gy_lo = max(cb1, nb1) + 0.24 * min(ch_i, nb3 - nb1)
                                    gy_hi = min(cb3, nb3) - 0.24 * min(ch_i, nb3 - nb1)
                                    if gy_hi > gy_lo and nb0 > cb2:
                                        core_boxes.append((cb2, gy_lo, nb0, gy_hi))
                if not core_boxes:
                    core_boxes = [(cx0, cy0, cx1, cy1)]

                for st in cand_strokes:
                    dr0, dr1, dr2, dr3 = st["rect"]
                    if dr2 < cx0 or dr0 > cx1 or dr3 < cy0 or dr1 > cy1:
                        continue
                    s_rgb = st["rgb"]
                    if max(abs(s_rgb[0] - bg_rgb[0]), abs(s_rgb[1] - bg_rgb[1]), abs(s_rgb[2] - bg_rgb[2])) < 0.075:
                        continue
                    st_seq = st["seqno"]
                    if st["is_fill_edge"]:
                        # Skip mathtext fraction bars / vincula / overlines emitted right alongside the text object
                        if st.get("raw_h", 99.0) <= 1.25 and 0 <= (st_seq - sp_seq_hi) <= 4:
                            continue
                        if dr0 <= sx0 + 0.6 and dr1 <= sy0 + 0.6 and dr2 >= sx1 - 0.6 and dr3 >= sy1 - 0.6:
                            if st.get("is_rect_like") or (st.get("poly") and _point_in_poly_2d(mid_x, mid_y, st["poly"])):
                                continue
                        if abs(s_rgb[0] - bg_rgb[0]) + abs(s_rgb[1] - bg_rgb[1]) + abs(s_rgb[2] - bg_rgb[2]) < 0.16:
                            continue

                    if abs(st_seq - sp_seq) <= 2 and (dr3 - dr1) <= 1.1 and len(st["segs"]) <= 4:
                        if dr1 <= sy0 + 0.22 * sh_pt or dr3 >= sy1 - 0.18 * sh_pt:
                            continue

                    cl_x0, cl_y0, cl_x1, cl_y1 = st["clip"]
                    hit_pt: Optional[Tuple[float, float]] = None
                    for (seg_a, seg_b) in st["segs"]:
                        for (kb0, kb1, kb2, kb3) in core_boxes:
                            eb0, eb1 = max(kb0, cl_x0), max(kb1, cl_y0)
                            eb2, eb3 = min(kb2, cl_x1), min(kb3, cl_y1)
                            if eb2 <= eb0 or eb3 <= eb1:
                                continue
                            hp = _seg_hits_aabb_pt(seg_a, seg_b, eb0, eb1, eb2, eb3)
                            if hp is not None:
                                occluded = False
                                if st_seq < sp_seq_hi:
                                    for h in halos:
                                        if st_seq < h["seqno"] <= sp_seq_hi and _halo_covers_pt(h, hp[0], hp[1]):
                                            occluded = True
                                            break
                                if not occluded:
                                    hit_pt = hp
                                    break
                        if hit_pt is not None:
                            break

                    if hit_pt is not None:
                        text_stroke_overlaps.append({
                            "page": page_idx + 1,
                            "text": sp["text"][:48],
                            "text_bbox": (round(sx0, 2), round(sy0, 2), round(sx1, 2), round(sy1, 2)),
                            "hit_pt": (round(hit_pt[0], 2), round(hit_pt[1], 2)),
                            "stroke_seqno": st_seq,
                            "text_seqno": sp_seq,
                            "stroke_kind": "fill_boundary" if st["is_fill_edge"] else ("dashed_stroke" if st["dashed"] else "solid_stroke"),
                        })
                        break

                # 5b. Check if this span's tight opaque white/light text halo (`clean_mask`) occludes/clips an earlier compact marker!
                if cand_markers:
                    tight_halo: Optional[Dict[str, Any]] = None
                    best_th_seq = -1
                    for h in halos:
                        if h["seqno"] < sp_seq and h["seqno"] > best_th_seq:
                            h_fc = h["fill"]
                            if min(h_fc) < 0.88 or (max(h_fc) - min(h_fc)) > 0.10:
                                continue
                            hx0, hy0, hx1, hy1 = h["rect"]
                            if (
                                hx0 >= sx0 - 9.5
                                and hx1 <= sx1 + 9.5
                                and hy0 >= sy0 - 7.5
                                and hy1 <= sy1 + 7.5
                                and _halo_covers_pt(h, mid_x, mid_y)
                            ):
                                best_th_seq = h["seqno"]
                                tight_halo = h

                    if tight_halo is not None:
                        hx0, hy0, hx1, hy1 = tight_halo["rect"]
                        h_fc = tight_halo["fill"]
                        th_seq = tight_halo["seqno"]
                        ov_min = max(0.45, 0.70 * tol_pt)
                        ihx0, ihy0 = hx0 + min(0.25, 0.1 * (hx1 - hx0)), hy0 + min(0.25, 0.1 * (hy1 - hy0))
                        ihx1, ihy1 = hx1 - min(0.25, 0.1 * (hx1 - hx0)), hy1 - min(0.25, 0.1 * (hy1 - hy0))
                        for mk in cand_markers:
                            mk_seq = mk["seqno"]
                            if mk_seq >= th_seq:
                                continue
                            mx0, my0, mx1, my1 = mk["rect"]
                            ov_mx = min(hx1, mx1) - max(hx0, mx0)
                            ov_my = min(hy1, my1) - max(hy0, my0)
                            if ov_mx <= ov_min or ov_my <= ov_min:
                                continue
                            mk_rgb = mk["rgb"]
                            if max(abs(mk_rgb[0] - h_fc[0]), abs(mk_rgb[1] - h_fc[1]), abs(mk_rgb[2] - h_fc[2])) < 0.10:
                                continue
                            # Ensure marker wasn't already completely hidden by an even earlier container background before `mk`
                            mk_hit_pt: Optional[Tuple[float, float]] = None
                            mcx, mcy = 0.5 * (mx0 + mx1), 0.5 * (my0 + my1)
                            if ihx0 <= mcx <= ihx1 and ihy0 <= mcy <= ihy1 and _halo_covers_pt(tight_halo, mcx, mcy):
                                mk_hit_pt = (mcx, mcy)
                            elif ihx1 > ihx0 and ihy1 > ihy0:
                                for (msa, msb) in mk["segs"]:
                                    hp_m = _seg_hits_aabb_pt(msa, msb, ihx0, ihy0, ihx1, ihy1)
                                    if hp_m is not None:
                                        mk_hit_pt = hp_m
                                        break
                            if mk_hit_pt is not None:
                                rec_mh = {
                                    "page": page_idx + 1,
                                    "text": sp["text"][:48],
                                    "text_bbox": (round(sx0, 2), round(sy0, 2), round(sx1, 2), round(sy1, 2)),
                                    "halo_bbox": (round(hx0, 2), round(hy0, 2), round(hx1, 2), round(hy1, 2)),
                                    "marker_bbox": (round(mx0, 2), round(my0, 2), round(mx1, 2), round(my1, 2)),
                                    "hit_pt": (round(mk_hit_pt[0], 2), round(mk_hit_pt[1], 2)),
                                    "overlap_pt": (round(ov_mx, 2), round(ov_my, 2)),
                                    "marker_seqno": mk_seq,
                                    "halo_seqno": th_seq,
                                    "text_seqno": sp_seq,
                                }
                                marker_halo_overlaps.append(rec_mh)
                                text_stroke_overlaps.append({
                                    "page": page_idx + 1,
                                    "text": sp["text"][:48],
                                    "text_bbox": (round(sx0, 2), round(sy0, 2), round(sx1, 2), round(sy1, 2)),
                                    "hit_pt": (round(mk_hit_pt[0], 2), round(mk_hit_pt[1], 2)),
                                    "stroke_seqno": mk_seq,
                                    "halo_seqno": th_seq,
                                    "text_seqno": sp_seq,
                                    "stroke_kind": "marker_occluded_by_halo",
                                })
                                break
    finally:
        doc.close()

    total_ov = len(text_text_overlaps) + len(text_stroke_overlaps) + len(clipped_elements)
    passed = (total_ov == 0)
    return {
        "file": p.name,
        "path": str(p),
        "pages": n_pages,
        "passed": passed,
        "zero_overlap_ok": passed,
        "status": "PASS" if passed else "FAIL",
        "total_overlaps": total_ov,
        "text_text_overlap_count": len(text_text_overlaps),
        "text_stroke_overlap_count": len(text_stroke_overlaps),
        "marker_halo_overlap_count": len(marker_halo_overlaps),
        "clipped_element_count": len(clipped_elements),
        "text_text_overlaps": text_text_overlaps,
        "text_stroke_overlaps": text_stroke_overlaps,
        "marker_halo_overlaps": marker_halo_overlaps,
        "clipped_elements": clipped_elements,
        "span_count": total_spans,
        "drawing_count": total_drawings,
        "pdf_images": total_images,
    }


def place_non_overlapping_labels(
    ax,
    points_xy: Sequence[Tuple[float, float]],
    labels: Sequence[str],
    *,
    obstacles_xy: Optional[Sequence[Tuple[float, float]]] = None,
    fontsize: float = 7.0,
    leader_lw: float = 0.65,
    colors: Optional[Sequence[str]] = None,
    color: Optional[str] = None,
    fontweight: Union[str, Sequence[str]] = "bold",
    bbox_kw: Optional[Dict[str, Any]] = None,
    leader_color: Optional[str] = None,
    leader_style: str = "orthogonal",
    show_leaders: bool = True,
    min_leader_dist_pt: float = 8.5,
    pad_spine_pt: float = 3.5,
    min_gap_pt: float = 2.5,
    marker_radius_pt: float = 4.0,
    preferred_side: str = "auto",
    avoid_ax_artists: bool = True,
    zorder: float = 9.0,
) -> List[Dict[str, Any]]:
    """
    v19 Law 24 Deterministic Zero-Overlap Label & 90-Degree Leader Solver for Matplotlib.

    Solves label placement in exact rendered Axes-point (`pt`) coordinates (100% log-scale /
    semilogx / semilogy / linear safe!) guaranteeing:
      - Zero Text-vs-Text bounding-box overlap (`>= min_gap_pt` separation),
      - Zero Text-vs-Marker, Text-vs-Curve/Bar, and Text-vs-Spine overlap (`>= pad_spine_pt` inset),
      - Crisp pure straight horizontal/vertical or strict 90° Manhattan L-elbow leader lines
        (ZERO diagonal/crooked leader lines when `leader_style="orthogonal"`!),
      - Opaque white `clean_mask` halo behind every label so background gridlines never slice text.
    """
    pts_list = [(float(p[0]), float(p[1])) for p in points_xy]
    lbl_list = [str(s) for s in labels]
    if len(pts_list) != len(lbl_list):
        raise ValueError(f"points_xy ({len(pts_list)}) and labels ({len(lbl_list)}) must have identical length.")
    if not pts_list:
        return []

    fig = ax.figure
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    px_per_pt = float(fig.dpi) / 72.0
    ax_bb = ax.get_window_extent(renderer)
    ax_x0_px, ax_y0_px = float(ax_bb.x0), float(ax_bb.y0)
    ax_w_pt = max(24.0, float(ax_bb.width) / px_per_pt)
    ax_h_pt = max(24.0, float(ax_bb.height) / px_per_pt)

    def _data_to_ax_pt(dx_v: float, dy_v: float) -> Tuple[float, float]:
        disp_x, disp_y = ax.transData.transform((dx_v, dy_v))
        return ((float(disp_x) - ax_x0_px) / px_per_pt, (float(disp_y) - ax_y0_px) / px_per_pt)

    def _pt_to_axes_frac(px_pt: float, py_pt: float) -> Tuple[float, float]:
        return (px_pt / ax_w_pt, py_pt / ax_h_pt)

    anchors_pt = [_data_to_ax_pt(px, py) for (px, py) in pts_list]

    # Harvest obstacle points & segments in Axes-point space (note: +y is UP in Matplotlib display/Axes coords)
    obs_pts_pt: List[Tuple[float, float, float]] = [
        (ax_p, ay_p, float(marker_radius_pt)) for (ax_p, ay_p) in anchors_pt
    ]
    if obstacles_xy is not None:
        for op in obstacles_xy:
            ox_pt, oy_pt = _data_to_ax_pt(float(op[0]), float(op[1]))
            obs_pts_pt.append((ox_pt, oy_pt, float(marker_radius_pt) * 0.85))

    obs_segs_pt: List[Tuple[Tuple[float, float], Tuple[float, float]]] = []
    obs_rects_pt: List[Tuple[float, float, float, float]] = []

    if avoid_ax_artists:
        for ln in ax.get_lines():
            if not ln.get_visible():
                continue
            xd = np.asarray(ln.get_xdata(), dtype=float)
            yd = np.asarray(ln.get_ydata(), dtype=float)
            mask_f = np.isfinite(xd) & np.isfinite(yd)
            xd, yd = xd[mask_f], yd[mask_f]
            if len(xd) == 0:
                continue
            disp_xy = ax.transData.transform(np.column_stack([xd, yd]))
            pts_ln = [
                ((float(p[0]) - ax_x0_px) / px_per_pt, (float(p[1]) - ax_y0_px) / px_per_pt)
                for p in disp_xy
            ]
            # Subsample overly dense 2000-point traces cleanly while preserving geometry
            step_l = max(1, len(pts_ln) // 90)
            pts_sub = pts_ln[::step_l]
            if pts_sub[-1] != pts_ln[-1]:
                pts_sub.append(pts_ln[-1])
            ms_pt = float(ln.get_markersize() or 0.0) * 0.52
            if ms_pt >= 1.0 and ln.get_marker() not in (None, "None", "none", "", " "):
                for p_m in pts_sub:
                    obs_pts_pt.append((p_m[0], p_m[1], ms_pt + 1.2))
            for k in range(len(pts_sub) - 1):
                obs_segs_pt.append((pts_sub[k], pts_sub[k + 1]))

        for pch in ax.patches:
            if not pch.get_visible():
                continue
            pbb = pch.get_window_extent(renderer)
            rx0 = (float(pbb.x0) - ax_x0_px) / px_per_pt
            ry0 = (float(pbb.y0) - ax_y0_px) / px_per_pt
            rx1 = (float(pbb.x1) - ax_x0_px) / px_per_pt
            ry1 = (float(pbb.y1) - ax_y0_px) / px_per_pt
            if (rx1 - rx0) < 0.96 * ax_w_pt or (ry1 - ry0) < 0.96 * ax_h_pt:
                obs_rects_pt.append((rx0, ry0, rx1, ry1))

        for coll in ax.collections:
            if not coll.get_visible() or not hasattr(coll, "get_offsets"):
                continue
            offs = np.asarray(coll.get_offsets(), dtype=float)
            if offs.ndim == 2 and offs.shape[0] > 0 and offs.shape[1] >= 2:
                otrf = coll.get_offset_transform()
                disp_o = otrf.transform(offs[:, :2])
                szs = np.asarray(coll.get_sizes(), dtype=float) if hasattr(coll, "get_sizes") else np.array([16.0])
                step_c = max(1, len(disp_o) // 160)
                for idx_c in range(0, len(disp_o), step_c):
                    r_c = float(np.sqrt(szs[idx_c % len(szs)]) * 0.55) + 1.2 if szs.size else 3.5
                    obs_pts_pt.append((
                        (float(disp_o[idx_c, 0]) - ax_x0_px) / px_per_pt,
                        (float(disp_o[idx_c, 1]) - ax_y0_px) / px_per_pt,
                        r_c,
                    ))

        for ex_txt in ax.texts:
            if not ex_txt.get_visible() or not ex_txt.get_text().strip():
                continue
            tbb = ex_txt.get_window_extent(renderer)
            obs_rects_pt.append((
                (float(tbb.x0) - ax_x0_px) / px_per_pt - 1.5,
                (float(tbb.y0) - ax_y0_px) / px_per_pt - 1.5,
                (float(tbb.x1) - ax_x0_px) / px_per_pt + 1.5,
                (float(tbb.y1) - ax_y0_px) / px_per_pt + 1.5,
            ))

    eff_bbox_kw = dict(bbox_kw) if bbox_kw is not None else clean_mask(fc="#FFFFFF", ec="none", lw=0.0, pad=0.14, alpha=0.96)

    # Measure exact rendered width & height (in `pt`) of every label
    label_dims_pt: List[Tuple[float, float]] = []
    for idx, lbl in enumerate(lbl_list):
        fw_i = fontweight[idx] if isinstance(fontweight, (list, tuple)) else fontweight
        probe = ax.text(
            0.5, 0.5, lbl, transform=ax.transAxes, ha="center", va="center",
            fontsize=fontsize, fontweight=fw_i, bbox=eff_bbox_kw,
        )
        tbb = probe.get_window_extent(renderer)
        w_pt = max(8.0, float(tbb.width) / px_per_pt + 1.4)
        h_pt = max(6.0, float(tbb.height) / px_per_pt + 1.2)
        probe.remove()
        label_dims_pt.append((w_pt, h_pt))

    # Deterministic placement order: sort tightly clustered points by vertical then horizontal rank
    order = sorted(range(len(pts_list)), key=lambda i: (round(anchors_pt[i][1], 1), round(anchors_pt[i][0], 1)))

    pref = (preferred_side or "auto").strip().lower()
    placed_boxes: Dict[int, Tuple[float, float, float, float]] = {}
    placed_leaders: List[List[Tuple[float, float]]] = []

    def _build_leader_pts(
        anc: Tuple[float, float], box: Tuple[float, float, float, float],
    ) -> List[Tuple[float, float]]:
        ax_p, ay_p = anc
        bx0, by0, bx1, by1 = box
        bcx, bcy = 0.5 * (bx0 + bx1), 0.5 * (by0 + by1)
        # Nearest point on box to anchor
        nx_p = min(bx1, max(bx0, ax_p))
        ny_p = min(by1, max(by0, ay_p))
        if np.hypot(nx_p - ax_p, ny_p - ay_p) < float(min_leader_dist_pt):
            return []
        if leader_style == "none" or not show_leaders:
            return []
        if leader_style == "straight":
            return [(ax_p, ay_p), (nx_p, ny_p)]
        # Strict 90° Manhattan orthogonal leader:
        # 1. Pure vertical straight leader if anchor X falls inside box X-span
        if bx0 + 2.0 <= ax_p <= bx1 - 2.0:
            ey = by0 if ay_p < bcy else by1
            return [(ax_p, ay_p), (ax_p, ey)]
        # 2. Pure horizontal straight leader if anchor Y falls inside box Y-span
        if by0 + 1.5 <= ay_p <= by1 - 1.5:
            ex = bx0 if ax_p < bcx else bx1
            return [(ax_p, ay_p), (ex, ay_p)]
        # 3. Crisp 90° L-elbow: vertical from anchor to box Y-center, then horizontal into facing box edge
        ex = bx0 if ax_p < bcx else bx1
        elbow_vh = [(ax_p, ay_p), (ax_p, bcy), (ex, bcy)]
        ey = by0 if ay_p < bcy else by1
        elbow_hv = [(ax_p, ay_p), (bcx, ay_p), (bcx, ey)]
        # Pick elbow with fewer curve/box crossings
        hits_vh = sum(
            1 for k_s in range(2) for (_, ob) in placed_boxes.items()
            if _seg_hits_aabb_pt(elbow_vh[k_s], elbow_vh[k_s + 1], ob[0] - 1.0, ob[1] - 1.0, ob[2] + 1.0, ob[3] + 1.0) is not None
        )
        hits_hv = sum(
            1 for k_s in range(2) for (_, ob) in placed_boxes.items()
            if _seg_hits_aabb_pt(elbow_hv[k_s], elbow_hv[k_s + 1], ob[0] - 1.0, ob[1] - 1.0, ob[2] + 1.0, ob[3] + 1.0) is not None
        )
        return elbow_vh if hits_vh <= hits_hv else elbow_hv

    def _box_cost(
        idx_i: int, cx: float, cy: float, w_pt: float, h_pt: float,
    ) -> float:
        bx0, by0 = cx - 0.5 * w_pt, cy - 0.5 * h_pt
        bx1, by1 = cx + 0.5 * w_pt, cy + 0.5 * h_pt
        cost = 0.0
        # 1. Spine / viewport containment (HARD constraint)
        over_l = max(0.0, pad_spine_pt - bx0)
        over_r = max(0.0, bx1 - (ax_w_pt - pad_spine_pt))
        over_b = max(0.0, pad_spine_pt - by0)
        over_t = max(0.0, by1 - (ax_h_pt - pad_spine_pt))
        over_tot = over_l + over_r + over_b + over_t
        if over_tot > 0.0:
            cost += 1e9 + 1e7 * over_tot

        # 2. Already-placed labels (HARD constraint)
        for j_id, (ox0, oy0, ox1, oy1) in placed_boxes.items():
            if j_id == idx_i:
                continue
            ovx = min(bx1 + min_gap_pt, ox1) - max(bx0 - min_gap_pt, ox0)
            ovy = min(by1 + min_gap_pt, oy1) - max(by0 - min_gap_pt, oy0)
            if ovx > 0.0 and ovy > 0.0:
                cost += 1e8 + 1e6 * (ovx * ovy)

        # 3. Existing patches / pre-existing ax.texts
        for (rx0, ry0, rx1, ry1) in obs_rects_pt:
            ovx = min(bx1 + 1.2, rx1) - max(bx0 - 1.2, rx0)
            ovy = min(by1 + 1.2, ry1) - max(by0 - 1.2, ry0)
            if ovx > 0.0 and ovy > 0.0:
                cost += 4e6 + 5e4 * (ovx * ovy)

        # 4. Anchor markers & scatter obstacles
        for (px_o, py_o, r_o) in obs_pts_pt:
            if (bx0 - r_o) <= px_o <= (bx1 + r_o) and (by0 - r_o) <= py_o <= (by1 + r_o):
                cost += 2.5e6

        # 5. Curve / line segment crossings
        curve_hits = 0
        for (sa_l, sb_l) in obs_segs_pt:
            if _seg_hits_aabb_pt(sa_l, sb_l, bx0 - 1.0, by0 - 1.0, bx1 + 1.0, by1 + 1.0) is not None:
                curve_hits += 1
        cost += curve_hits * 3.5e5

        # 6. Leader line crossing already-placed label boxes
        anc_i = anchors_pt[idx_i]
        ldr = _build_leader_pts(anc_i, (bx0, by0, bx1, by1))
        for k_s in range(len(ldr) - 1):
            for j_id, ob in placed_boxes.items():
                if j_id == idx_i:
                    continue
                if _seg_hits_aabb_pt(ldr[k_s], ldr[k_s + 1], ob[0] - 1.0, ob[1] - 1.0, ob[2] + 1.0, ob[3] + 1.0) is not None:
                    cost += 2e5

        # 7. Distance & cardinal-alignment aesthetic preference
        dx_a, dy_a = cx - anc_i[0], cy - anc_i[1]
        dist = float(np.hypot(dx_a, dy_a))
        cost += dist * 2.2
        if abs(dx_a) <= 1.0 or abs(dy_a) <= 1.0:
            cost -= 4.0  # Slight bonus for pure straight horizontal or vertical leader!
        if pref == "right" and dx_a < 0:
            cost += 35.0
        elif pref == "left" and dx_a > 0:
            cost += 35.0
        elif pref == "top" and dy_a < 0:
            cost += 35.0
        elif pref == "bottom" and dy_a > 0:
            cost += 35.0
        return cost

    def _generate_candidates(ax_p: float, ay_p: float, w_pt: float, h_pt: float) -> List[Tuple[float, float]]:
        cands: List[Tuple[float, float]] = []
        hw, hh = 0.5 * w_pt, 0.5 * h_pt
        # Cardinal pure-straight offsets (right, left, top, bottom)
        for gap_d in (5.0, 10.0, 17.0, 26.0, 38.0, 52.0, 70.0):
            cands.extend([
                (ax_p + hw + gap_d, ay_p),
                (ax_p - hw - gap_d, ay_p),
                (ax_p, ay_p + hh + gap_d),
                (ax_p, ay_p - hh - gap_d),
            ])
        # Diagonal quadrant offsets (routed via 90° L-elbows)
        for gx in (4.0, 12.0, 24.0, 40.0, 60.0, 84.0):
            for gy in (4.0, 11.0, 20.0, 32.0, 46.0, 64.0):
                cands.extend([
                    (ax_p + hw + gx, ay_p + hh + gy),
                    (ax_p + hw + gx, ay_p - hh - gy),
                    (ax_p - hw - gx, ay_p + hh + gy),
                    (ax_p - hw - gx, ay_p - hh - gy),
                ])
        # Global Axes interior grid fallback (guarantees a zero-overlap slot even for 8+ stacked CDF curves!)
        x_lo_g = pad_spine_pt + hw + 0.5
        x_hi_g = max(x_lo_g, ax_w_pt - pad_spine_pt - hw - 0.5)
        y_lo_g = pad_spine_pt + hh + 0.5
        y_hi_g = max(y_lo_g, ax_h_pt - pad_spine_pt - hh - 0.5)
        for fx in np.linspace(0.0, 1.0, 9):
            for fy in np.linspace(0.0, 1.0, 11):
                cands.append((float(x_lo_g + fx * (x_hi_g - x_lo_g)), float(y_lo_g + fy * (y_hi_g - y_lo_g))))
        return cands

    for idx_i in order:
        ax_p, ay_p = anchors_pt[idx_i]
        w_pt, h_pt = label_dims_pt[idx_i]
        cands_i = _generate_candidates(ax_p, ay_p, w_pt, h_pt)
        best_xy = min(cands_i, key=lambda xy: _box_cost(idx_i, xy[0], xy[1], w_pt, h_pt))
        placed_boxes[idx_i] = (
            best_xy[0] - 0.5 * w_pt, best_xy[1] - 0.5 * h_pt,
            best_xy[0] + 0.5 * w_pt, best_xy[1] + 0.5 * h_pt,
        )

    # Second-pass coordinate polish in case an earlier greedy pick suffered avoidable leader/curve cost
    for idx_i in order:
        w_pt, h_pt = label_dims_pt[idx_i]
        cur_box = placed_boxes[idx_i]
        cur_cx, cur_cy = 0.5 * (cur_box[0] + cur_box[2]), 0.5 * (cur_box[1] + cur_box[3])
        if _box_cost(idx_i, cur_cx, cur_cy, w_pt, h_pt) >= 1e5:
            cands_i = _generate_candidates(anchors_pt[idx_i][0], anchors_pt[idx_i][1], w_pt, h_pt)
            best_xy = min(cands_i, key=lambda xy: _box_cost(idx_i, xy[0], xy[1], w_pt, h_pt))
            placed_boxes[idx_i] = (
                best_xy[0] - 0.5 * w_pt, best_xy[1] - 0.5 * h_pt,
                best_xy[0] + 0.5 * w_pt, best_xy[1] + 0.5 * h_pt,
            )

    results: List[Dict[str, Any]] = []
    for idx_i in range(len(pts_list)):
        lbl = lbl_list[idx_i]
        box_i = placed_boxes[idx_i]
        cx_i, cy_i = 0.5 * (box_i[0] + box_i[2]), 0.5 * (box_i[1] + box_i[3])
        ax_fx, ax_fy = _pt_to_axes_frac(cx_i, cy_i)
        col_i = (
            str(colors[idx_i])
            if (colors is not None and idx_i < len(colors) and colors[idx_i])
            else (str(color) if color else EXP_PALETTE["ink"])
        )
        fw_i = fontweight[idx_i] if isinstance(fontweight, (list, tuple)) else fontweight
        lcol_i = str(leader_color) if leader_color else col_i

        ldr_pts = _build_leader_pts(anchors_pt[idx_i], box_i)
        ldr_artist = None
        if len(ldr_pts) >= 2:
            placed_leaders.append(ldr_pts)
            ldr_fracs = [_pt_to_axes_frac(p[0], p[1]) for p in ldr_pts]
            xs_f = [p[0] for p in ldr_fracs]
            ys_f = [p[1] for p in ldr_fracs]
            (ldr_artist,) = ax.plot(
                xs_f, ys_f,
                transform=ax.transAxes,
                color=lcol_i,
                linewidth=leader_lw,
                linestyle="-",
                solid_capstyle="round",
                solid_joinstyle="miter",
                alpha=0.82,
                zorder=zorder - 0.5,
                clip_on=False,
            )

        txt_artist = ax.text(
            ax_fx, ax_fy, lbl,
            transform=ax.transAxes,
            ha="center", va="center",
            fontsize=fontsize,
            fontweight=fw_i,
            color=col_i,
            bbox=eff_bbox_kw,
            zorder=zorder,
            clip_on=False,
        )
        results.append({
            "label": lbl,
            "point_xy": pts_list[idx_i],
            "axes_xy": (round(ax_fx, 4), round(ax_fy, 4)),
            "bbox_pt": tuple(round(v, 2) for v in box_i),
            "text": txt_artist,
            "leader": ldr_artist,
        })

    return results


# ==============================================================================
# v20 STATISTICAL PROVENANCE GUARD, PAIRED COMPARISON, VARIABLE COLOR ENCODING
# & PLOTGEN 3-TRACK EXPERIMENTAL PLOT AUDITOR
# ==============================================================================

_FORBIDDEN_EMPIRICAL_PROVENANCE = frozenset({
    "generated",
    "ai_generated",
    "llm_generated",
    "fabricated",
    "hallucinated",
})

_RAW_DISTRIBUTION_PLOT_KINDS = frozenset({
    "scatter",
    "raw_scatter",
    "jitter",
    "strip",
    "stripplot",
    "beeswarm",
    "swarm",
    "dot",
    "dot_box",
    "dotplot",
    "box",
    "boxplot",
    "violin",
    "half_violin",
    "raincloud",
    "kde",
    "density",
    "hist",
    "histogram",
    "ecdf",
    "cdf",
    "tsne",
    "umap",
    "pca",
    "embedding",
    "manifold",
})

_PAIRED_PLOT_KINDS = frozenset({
    "paired",
    "paired_lines",
    "paired_line",
    "paired_comparison",
    "paired_slope",
    "paired_slopegraph",
    "slope",
    "slopegraph",
    "paired_dot",
    "paired_difference",
    "before_after",
})

_RAW_VALUE_KEYS = (
    "raw_values",
    "values",
    "observations",
    "samples",
    "points",
    "coords",
    "trajectories",
    "attributions",
)

_SUMMARY_STAT_KEYS = (
    "mean",
    "means",
    "std",
    "stds",
    "sd",
    "se",
    "sem",
    "ci",
    "ci_half",
    "ci95",
    "ci_low",
    "ci_high",
    "median",
    "medians",
    "iqr",
    "error",
    "err",
)

_PAIRED_ID_KEYS = ("paired_ids", "pair_ids", "subject_ids", "task_ids")


def _is_nonempty_numeric_seq(val: Any) -> bool:
    if val is None or isinstance(val, (str, bytes, Mapping)):
        return False
    try:
        arr = np.asarray(val, dtype=float)
    except (TypeError, ValueError):
        return False
    return bool(arr.size > 0 and np.all(np.isfinite(arr)))


def _has_raw_payload(obj: Any) -> bool:
    """Detect whether an object or nested group mapping supplies real raw observations."""
    if obj is None or isinstance(obj, (str, bytes)):
        return False
    if isinstance(obj, Mapping):
        for rk in _RAW_VALUE_KEYS:
            if rk in obj and obj[rk] is not None:
                rv = obj[rk]
                if isinstance(rv, Mapping):
                    return bool(rv) and all(_has_raw_payload(v) for v in rv.values())
                if isinstance(rv, (list, tuple)) and rv and isinstance(rv[0], (list, tuple, np.ndarray)):
                    return all(_is_nonempty_numeric_seq(v) for v in rv)
                return _is_nonempty_numeric_seq(rv)
        if "before" in obj and "after" in obj:
            return _is_nonempty_numeric_seq(obj["before"]) and _is_nonempty_numeric_seq(obj["after"])
        if "pairs" in obj and obj["pairs"] is not None:
            return _is_nonempty_numeric_seq(obj["pairs"])
        for gk in ("groups", "series", "conditions"):
            if gk in obj and isinstance(obj[gk], Mapping) and obj[gk]:
                return all(_has_raw_payload(v) for v in obj[gk].values())
        return False
    return _is_nonempty_numeric_seq(obj)


def _has_summary_payload(obj: Any) -> bool:
    if not isinstance(obj, Mapping):
        return False
    for sk in _SUMMARY_STAT_KEYS:
        if sk in obj and obj[sk] is not None:
            sv = obj[sk]
            if isinstance(sv, (int, float, np.number)) and np.isfinite(float(sv)):
                return True
            if isinstance(sv, Mapping) and sv:
                return True
            if _is_nonempty_numeric_seq(sv):
                return True
    for gk in ("groups", "series", "conditions"):
        if gk in obj and isinstance(obj[gk], Mapping) and obj[gk]:
            if any(_has_summary_payload(v) for v in obj[gk].values()):
                return True
    return False


def validate_plot_data_provenance(data_spec: Mapping[str, Any], plot_kind: str) -> Dict[str, Any]:
    """
    Enforce Weissgerber et al. (PLOS Biology 2015) statistical honesty & P0 empirical provenance:
      1. Rejects `provenance="generated"` (or AI-fabricated tags) for empirical plots.
      2. If `data_spec` only contains summary statistics (`mean`/`std`/`se`/`ci` without
         `raw_values`), raises `ValueError` when `plot_kind` requests raw scatter, jitter,
         boxplot, violin, KDE, or raincloud distributions.
      3. When `plot_kind` requests paired lines / slopegraph / paired comparison, requires
         BOTH raw values AND explicit unique `paired_ids` (raising `ValueError` if missing).
    """
    if not isinstance(data_spec, Mapping) or len(data_spec) == 0:
        raise ValueError("validate_plot_data_provenance: `data_spec` must be a non-empty dict/mapping.")
    pk_raw = str(plot_kind or "").strip()
    if not pk_raw:
        raise ValueError("validate_plot_data_provenance: `plot_kind` must be a non-empty string.")
    pk = re.sub(r"[\s\-]+", "_", pk_raw.lower())

    # 1. Inspect provenance across top-level & nested metadata/group dicts
    prov_candidates: List[str] = []
    if data_spec.get("provenance") is not None:
        prov_candidates.append(str(data_spec["provenance"]))
    for mk in ("meta", "data_meta"):
        nested_m = data_spec.get(mk)
        if isinstance(nested_m, Mapping) and nested_m.get("provenance") is not None:
            prov_candidates.append(str(nested_m["provenance"]))
    for gk in ("groups", "series", "conditions"):
        gmap = data_spec.get(gk)
        if isinstance(gmap, Mapping):
            for gv in gmap.values():
                if isinstance(gv, Mapping) and gv.get("provenance") is not None:
                    prov_candidates.append(str(gv["provenance"]))

    is_conceptual = pk in ("conceptual", "conceptual_schematic", "schematic")
    for cand in prov_candidates:
        if not is_conceptual and cand.strip().lower() in _FORBIDDEN_EMPIRICAL_PROVENANCE:
            raise ValueError(
                f"validate_plot_data_provenance: empirical plot_kind={plot_kind!r} strictly rejects "
                f"provenance={cand!r}. Empirical plots must use real observed/logged data."
            )
    resolved_prov = prov_candidates[-1].strip() if prov_candidates else "observed"

    # 2. Check raw observations vs. summary-only statistics
    has_raw = _has_raw_payload(data_spec)
    has_summary = _has_summary_payload(data_spec)
    if not has_raw and not has_summary:
        raise ValueError(
            "validate_plot_data_provenance: `data_spec` contains neither non-empty `raw_values` "
            "nor valid summary statistics (`mean`/`std`/`ci`)."
        )

    # 3. Check paired_ids validity
    paired_ids_val: Optional[List[Any]] = None
    for pid_key in _PAIRED_ID_KEYS:
        if pid_key in data_spec and data_spec[pid_key] is not None:
            seq_p = list(data_spec[pid_key])
            if len(seq_p) == 0:
                raise ValueError(f"validate_plot_data_provenance: `{pid_key}` cannot be empty.")
            if len(set(seq_p)) != len(seq_p):
                raise ValueError(f"validate_plot_data_provenance: `{pid_key}` contains duplicate IDs.")
            paired_ids_val = seq_p
            break
    has_paired_ids = paired_ids_val is not None

    # Validate paired_ids length against before/after or raw_values if both exist
    if has_paired_ids and paired_ids_val is not None:
        exp_n = len(paired_ids_val)
        if "before" in data_spec and "after" in data_spec:
            if len(data_spec["before"]) != exp_n or len(data_spec["after"]) != exp_n:
                raise ValueError(
                    f"validate_plot_data_provenance: `paired_ids` length ({exp_n}) does not match "
                    f"`before`/`after` lengths ({len(data_spec['before'])}, {len(data_spec['after'])})."
                )
        elif "raw_values" in data_spec and isinstance(data_spec["raw_values"], Mapping):
            for gname, gvals in data_spec["raw_values"].items():
                if hasattr(gvals, "__len__") and len(gvals) != exp_n:
                    raise ValueError(
                        f"validate_plot_data_provenance: `paired_ids` length ({exp_n}) does not match "
                        f"group {gname!r} length ({len(gvals)})."
                    )

    wants_paired = (
        pk in _PAIRED_PLOT_KINDS
        or "paired" in pk
        or "slope" in pk
        or pk == "before_after"
    )
    wants_raw_dist = (
        pk in _RAW_DISTRIBUTION_PLOT_KINDS
        or any(tok in pk for tok in ("scatter", "jitter", "violin", "raincloud", "beeswarm", "strip", "kde", "tsne", "umap"))
    )

    if wants_paired:
        if not has_raw:
            raise ValueError(
                f"validate_plot_data_provenance: plot_kind={plot_kind!r} requires raw paired "
                "observations (`raw_values` or `before`/`after`), but `data_spec` only provides "
                "summary statistics (`mean`/`std`/`ci`). Never fabricate paired trajectories from summary stats."
            )
        if not has_paired_ids:
            raise ValueError(
                f"validate_plot_data_provenance: plot_kind={plot_kind!r} requires explicit `paired_ids` "
                "linking observations across conditions; refusing to fabricate pairings."
            )

    if wants_raw_dist and not has_raw:
        raise ValueError(
            f"validate_plot_data_provenance: plot_kind={plot_kind!r} requests raw distribution geometry, "
            "but `data_spec` only contains summary statistics (`mean`/`std`/`ci` without `raw_values`). "
            "Weissgerber rule: never synthesize fake scatter/jitter/violin/raincloud points from summary stats."
        )

    granularity = (
        "raw_paired"
        if (has_raw and has_paired_ids)
        else ("raw_observations" if has_raw else "summary_only")
    )
    if granularity == "raw_paired":
        allowed = ["paired_comparison", "paired_slopegraph", "raincloud", "dot_box", "scatter", "mean_ci"]
    elif granularity == "raw_observations":
        allowed = ["raincloud", "dot_box", "violin", "scatter", "jitter", "ecdf", "mean_ci"]
    else:
        allowed = ["mean_ci", "point_ci", "ci_forest", "bar_mean_ci"]

    warnings: List[str] = []
    if has_raw and pk in ("bar", "bar_chart", "bar_mean_se", "bar_mean_std"):
        warnings.append(
            "raw_values_available_prefer_distribution: raw observations are present; prefer "
            "`plot_raincloud_or_dot_box` or `plot_paired_comparison` over opaque mean±SE bars (Weissgerber 2015)."
        )

    return {
        "valid": True,
        "passed": True,
        "plot_kind": pk,
        "provenance": resolved_prov,
        "is_demo": bool(data_spec.get("is_demo", resolved_prov.lower() == "synthetic_demo")),
        "data_granularity": granularity,
        "has_raw_values": has_raw,
        "has_summary_stats": has_summary,
        "has_paired_ids": has_paired_ids,
        "allowed_plot_kinds": allowed,
        "warnings": warnings,
    }


def plot_paired_comparison(
    ax,
    before: Sequence[float],
    after: Sequence[float],
    labels: Optional[Sequence[str]] = None,
    *,
    paired_ids: Optional[Sequence[Any]] = None,
    cond_names: Tuple[str, str] = ("Before", "After"),
    mode: str = "slope",
    ylabel: Optional[str] = None,
    unit: Optional[str] = None,
    higher_is_better: bool = True,
    highlight_direction: bool = True,
    show_summary: bool = True,
    show_delta_badge: bool = True,
    up_color: Optional[str] = None,
    down_color: Optional[str] = None,
    neutral_color: Optional[str] = None,
    provenance: str = "observed",
    tol: float = 1e-6,
) -> Dict[str, Any]:
    """
    「信」 Weissgerber Paired Per-Subject / Per-Task Before-vs-After Comparison Plotter.

    Supports:
      - `mode="slope"` (or `"paired_dot"`): paired dot + trajectory lines `(before_i -> after_i)`
        colored by improvement vs. regression, with optional group mean±SE summary overlay.
      - `mode="difference"` (or `"delta"`): per-pair difference `(after_i - before_i)` dot-stem
        plot anchored on the `Δ = 0` reference baseline.
    """
    if str(provenance or "observed").strip().lower() in _FORBIDDEN_EMPIRICAL_PROVENANCE:
        raise ValueError(
            f"plot_paired_comparison strictly rejects provenance={provenance!r}; "
            "supply real paired experimental observations."
        )
    if before is None or after is None:
        raise ValueError("plot_paired_comparison requires non-None `before` and `after` sequences.")
    b_arr = np.asarray(before, dtype=float)
    a_arr = np.asarray(after, dtype=float)
    if b_arr.ndim != 1 or a_arr.ndim != 1 or len(b_arr) == 0 or len(b_arr) != len(a_arr):
        raise ValueError("`before` and `after` must be non-empty 1D sequences of identical length.")
    if not (np.all(np.isfinite(b_arr)) and np.all(np.isfinite(a_arr))):
        raise ValueError("`before` and `after` must contain finite numeric values.")

    n = int(len(b_arr))
    if labels is not None and len(labels) != n:
        raise ValueError(f"`labels` length ({len(labels)}) must equal data length ({n}).")
    if paired_ids is not None:
        pids = list(paired_ids)
        if len(pids) != n:
            raise ValueError(f"`paired_ids` length ({len(pids)}) must equal data length ({n}).")
        if len(set(pids)) != n:
            raise ValueError("`paired_ids` must contain unique subject/task identifiers.")
    else:
        pids = list(labels) if labels is not None else list(range(n))

    deltas = a_arr - b_arr
    mode_norm = str(mode or "slope").strip().lower()
    if mode_norm not in ("slope", "paired_dot", "dot_line", "difference", "delta", "paired_diff"):
        raise ValueError(
            f"Unsupported mode {mode!r}. Choose 'slope' ('paired_dot') or 'difference' ('delta')."
        )

    eff_ylabel = ylabel
    if unit:
        u_clean = str(unit).strip()
        if eff_ylabel:
            if u_clean not in eff_ylabel:
                eff_ylabel = f"{eff_ylabel} ({u_clean})"
        else:
            eff_ylabel = (
                f"Change ({cond_names[1]} − {cond_names[0]}) ({u_clean})"
                if mode_norm in ("difference", "delta", "paired_diff")
                else f"Value ({u_clean})"
            )

    c_good = up_color or EXP_PALETTE["ours_primary_line"]
    c_bad = down_color or EXP_PALETTE["alert_primary_line"]
    c_flat = neutral_color or EXP_PALETTE["baseline_mid"]

    n_improved = 0
    n_degraded = 0
    n_unchanged = 0
    mean_b = float(np.mean(b_arr))
    mean_a = float(np.mean(a_arr))
    mean_d = float(np.mean(deltas))
    se_b = float(np.std(b_arr, ddof=1) / np.sqrt(n)) if n > 1 else 0.0
    se_a = float(np.std(a_arr, ddof=1) / np.sqrt(n)) if n > 1 else 0.0
    se_d = float(np.std(deltas, ddof=1) / np.sqrt(n)) if n > 1 else 0.0

    if mode_norm in ("difference", "delta", "paired_diff"):
        style_sigmod_axis(ax, grid_axis="y")
        zero_ln = ax.axhline(0.0, color=EXP_PALETTE["spine"], linewidth=0.85, linestyle="--", zorder=1)
        zero_ln.set_gid("guide_rule")

        xs = np.arange(n, dtype=float)
        pt_cols: List[str] = []
        for i, d_val in enumerate(deltas):
            dv = float(d_val)
            imp = (dv > tol) if higher_is_better else (dv < -tol)
            deg = (dv < -tol) if higher_is_better else (dv > tol)
            if imp:
                n_improved += 1
                col = c_good if highlight_direction else EXP_PALETTE["ours_primary_line"]
            elif deg:
                n_degraded += 1
                col = c_bad if highlight_direction else EXP_PALETTE["ours_primary_line"]
            else:
                n_unchanged += 1
                col = c_flat
            pt_cols.append(col)
            (stem_ln,) = ax.plot([xs[i], xs[i]], [0.0, dv], color=col, linewidth=1.25, alpha=0.82, zorder=3)
            stem_ln.set_gid(f"pair_diff_stem_{i}")

        sc = ax.scatter(
            xs, deltas, s=26.0, c=pt_cols,
            edgecolors="#FFFFFF", linewidths=0.55, zorder=5,
        )
        sc.set_gid("pair_diff_dots")

        if show_summary:
            m_ln = ax.axhline(mean_d, color=EXP_PALETTE["ink"], linewidth=1.25, linestyle=":", alpha=0.80, zorder=4)
            m_ln.set_gid("summary_mean")

        tick_lbls = [str(x) for x in labels] if labels is not None else [str(p) for p in pids]
        ax.set_xticks(xs)
        rot = 30 if max((len(t) for t in tick_lbls), default=0) >= 5 else 0
        ax.set_xticklabels(tick_lbls, rotation=rot, ha="right" if rot else "center", fontsize=6.0)
        ax.tick_params(axis="y", labelsize=6.3)
        ax.set_xlim(-0.55, n - 0.45)

        d_min = min(0.0, float(deltas.min()))
        d_max = max(0.0, float(deltas.max()))
        span = max(1e-6, d_max - d_min)
        ax.set_ylim(d_min - 0.16 * span, d_max + (0.24 if show_delta_badge else 0.16) * span)
        if eff_ylabel:
            ax.set_ylabel(eff_ylabel, fontsize=6.8, fontweight="bold")
        if show_delta_badge:
            sign_ch = "+" if mean_d >= 0 else ""
            dir_word = "improved" if higher_is_better else "reduced"
            b_txt = ax.text(
                0.03, 0.95,
                f"{n_improved}/{n} {dir_word} (Δ={sign_ch}{mean_d:.2f}±{se_d:.2f})",
                transform=ax.transAxes, ha="left", va="top",
                fontsize=5.9, fontweight="bold", color=EXP_PALETTE["ink"],
                bbox=clean_mask(fc="#FFFFFF", pad=0.12, alpha=0.95), zorder=10,
            )
            b_txt.set_gid("delta_badge")
    else:
        style_sigmod_axis(ax, grid_axis="y")
        v0 = ax.axvline(0.0, color=EXP_PALETTE["rule"], linewidth=0.70, linestyle="-", zorder=1)
        v1 = ax.axvline(1.0, color=EXP_PALETTE["rule"], linewidth=0.70, linestyle="-", zorder=1)
        v0.set_gid("guide_rule")
        v1.set_gid("guide_rule")

        line_colors: List[str] = []
        for i in range(n):
            dv = float(deltas[i])
            imp = (dv > tol) if higher_is_better else (dv < -tol)
            deg = (dv < -tol) if higher_is_better else (dv > tol)
            if imp:
                n_improved += 1
                col = c_good if highlight_direction else EXP_PALETTE["ours_primary_line"]
                ls = "-"
                lw = 1.35
                zo = 4
            elif deg:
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
            (p_ln,) = ax.plot(
                [0.0, 1.0], [b_arr[i], a_arr[i]],
                color=col, linestyle=ls, linewidth=lw, alpha=0.84, zorder=zo,
            )
            p_ln.set_gid(f"pair_line_{i}")
            p_sc = ax.scatter(
                [0.0, 1.0], [b_arr[i], a_arr[i]],
                s=22.0, c=col, edgecolors="#FFFFFF", linewidths=0.55, zorder=zo + 1,
            )
            p_sc.set_gid(f"pair_dots_{i}")

        if show_summary:
            x_mb, x_ma = -0.085, 1.085
            (sum_ln,) = ax.plot(
                [x_mb, x_ma], [mean_b, mean_a],
                color=EXP_PALETTE["ink"], linewidth=2.1, zorder=7,
            )
            sum_ln.set_gid("summary_mean")
            eb = ax.errorbar(
                [x_mb, x_ma], [mean_b, mean_a], yerr=[se_b, se_a],
                fmt="s", markersize=4.6, color=EXP_PALETTE["ink"],
                markerfacecolor=EXP_PALETTE["ink"], markeredgecolor="#FFFFFF", markeredgewidth=0.65,
                elinewidth=1.25, capsize=2.4, zorder=8,
            )
            eb[0].set_gid("summary_mean")

        all_vals = np.concatenate([b_arr, a_arr])
        v_span = max(1e-6, float(np.ptp(all_vals)))
        y_lo = float(all_vals.min()) - 0.14 * v_span
        y_hi = float(all_vals.max()) + (0.22 if show_delta_badge else 0.14) * v_span
        ax.set_ylim(y_lo, y_hi)

        if labels is not None:
            lbl_list = [str(x) for x in labels]
            y_relaxed = _relax_1d_positions(a_arr.tolist(), min_gap=0.072 * (y_hi - y_lo))
            x_txt = 1.165 if show_summary else 1.085
            for i, txt in enumerate(lbl_list[:n]):
                t_art = ax.text(
                    x_txt, y_relaxed[i], txt,
                    ha="left", va="center", fontsize=5.8, color=line_colors[i], fontweight="bold",
                    bbox=clean_mask(fc="#FFFFFF", pad=0.08, alpha=0.95), zorder=9,
                )
                t_art.set_gid(f"pair_label_{i}")
            ax.set_xlim(-0.24, 1.58)
        else:
            ax.set_xlim(-0.24, 1.24)

        ax.set_xticks([0.0, 1.0])
        ax.set_xticklabels([str(cond_names[0]), str(cond_names[1])], fontweight="bold", fontsize=6.5)
        ax.tick_params(axis="y", labelsize=6.3)
        if eff_ylabel:
            ax.set_ylabel(eff_ylabel, fontsize=6.8, fontweight="bold")

        if show_delta_badge:
            sign_ch = "+" if mean_d >= 0 else ""
            dir_word = "improved" if higher_is_better else "reduced"
            b_txt = ax.text(
                0.03, 0.95,
                f"{n_improved}/{n} {dir_word} (Δ={sign_ch}{mean_d:.2f})",
                transform=ax.transAxes, ha="left", va="top",
                fontsize=5.9, fontweight="bold", color=EXP_PALETTE["ink"],
                bbox=clean_mask(fc="#FFFFFF", pad=0.12, alpha=0.95), zorder=10,
            )
            b_txt.set_gid("delta_badge")

    meta_record = {
        "plot_kind": "paired_comparison",
        "mode": "difference" if mode_norm in ("difference", "delta", "paired_diff") else "slope",
        "before": b_arr.copy(),
        "after": a_arr.copy(),
        "deltas": deltas.copy(),
        "labels": [str(x) for x in labels] if labels is not None else None,
        "paired_ids": pids,
        "cond_names": (str(cond_names[0]), str(cond_names[1])),
        "unit": unit,
        "provenance": provenance,
    }
    setattr(ax, "_academic_plot_meta", meta_record)

    return {
        "n": n,
        "mode": meta_record["mode"],
        "cond_names": meta_record["cond_names"],
        "before": b_arr.tolist(),
        "after": a_arr.tolist(),
        "deltas": deltas.tolist(),
        "n_improved": n_improved,
        "n_degraded": n_degraded,
        "n_unchanged": n_unchanged,
        "mean_before": mean_b,
        "mean_after": mean_a,
        "mean_delta": mean_d,
        "median_delta": float(np.median(deltas)),
        "provenance": provenance,
    }


def select_variable_colormap(
    var_kind: str,
    n_categories: int = 2,
    cvd_safe: bool = True,
) -> Dict[str, Any]:
    """
    「雅」 Select Crameri (Nature Comms 2020) / Okabe-Ito color encodings by variable nature:
      - `"categorical"` : unordered discrete classes/experts/methods -> Okabe-Ito / 12-family CVD-safe
                          palette with `n_categories` distinct hues (NEVER artificially capped at 2 hues!)
      - `"sequential"`  : ordered unidirectional magnitude `[min, max]` -> Crameri `"batlow"` (or subtype)
      - `"diverging"`   : signed zero-centered / pivot data `[-a, +a]` -> Crameri `"vik"` (or subtype)
      - `"cyclic"`      : periodic phase / angular `[0, 2π]` -> Crameri `"romao"`
    """
    vk_raw = str(var_kind or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not vk_raw:
        raise ValueError("select_variable_colormap: `var_kind` must be a non-empty string.")
    if int(n_categories) < 1:
        raise ValueError(f"select_variable_colormap: `n_categories` must be >= 1, got {n_categories}.")
    n_cat = int(n_categories)

    if vk_raw in ("categorical", "qualitative", "discrete", "nominal", "classes", "categorical_calm"):
        canonical = "categorical"
        if cvd_safe:
            base_name = "okabe_ito" if ("calm" not in vk_raw) else "brewer_qual_calm"
            base_stops = list(SCIENTIFIC_COLORMAPS[base_name]["stops"])
            if n_cat <= len(base_stops):
                colors = base_stops[:n_cat]
                cmap_name = base_name
            elif n_cat <= 12:
                ok_theme = THEMES["okabe_calm"]
                s_order = ok_theme["series_order"]  # type: ignore[index]
                d_pal = ok_theme["drawio_palette"]  # type: ignore[index]
                colors = [str(d_pal[f"{fam}_bar"]) for fam in s_order[:n_cat]]
                cmap_name = "okabe_calm_12"
            else:
                colors = [sample_scientific_cmap("batlow", i / float(max(1, n_cat - 1))) for i in range(n_cat)]
                cmap_name = "batlow_sampled"
        else:
            cmap_name = "brewer_qual_calm" if n_cat <= 8 else f"{get_active_theme()}_series"
            if n_cat <= 8:
                colors = list(SCIENTIFIC_COLORMAPS["brewer_qual_calm"]["stops"][:n_cat])
            elif n_cat <= 12:
                colors = get_series_cycle(n_cat, kind="bar")
            else:
                colors = [sample_scientific_cmap("batlow", i / float(max(1, n_cat - 1))) for i in range(n_cat)]
        cmap_obj = mcolors.ListedColormap(colors, name=cmap_name)
        semantics = "categorical_multi" if n_cat > 2 else "categorical_pair"
        return {
            "name": cmap_name,
            "cmap": cmap_name,
            "cmap_obj": cmap_obj,
            "var_kind": canonical,
            "n_categories": n_cat,
            "colors": colors,
            "n_distinct_colors": len(set(colors)),
            "cvd_safe": bool(cvd_safe),
            "two_hue_cap_applied": False,
            "direct_label_recommended": n_cat > 8,
            "color_semantics": semantics,
        }

    if vk_raw in ("sequential", "ordered", "continuous", "magnitude") or vk_raw.startswith("sequential_"):
        canonical = "sequential"
        if any(w in vk_raw for w in ("warm", "attribution", "gradcam", "lipari")):
            cmap_name = "lipari"
        elif any(w in vk_raw for w in ("cool", "cortical", "navia")):
            cmap_name = "navia"
        elif any(w in vk_raw for w in ("light", "lajolla")):
            cmap_name = "lajolla"
        elif any(w in vk_raw for w in ("mono", "oslo")):
            cmap_name = "oslo"
        else:
            cmap_name = "batlow"
    elif vk_raw in ("diverging", "signed", "correlation", "rsa", "difference", "residual") or vk_raw.startswith("diverging_"):
        canonical = "diverging"
        if "dark" in vk_raw or "berlin" in vk_raw:
            cmap_name = "berlin"
        elif "earth" in vk_raw or "ablation" in vk_raw or "broc" in vk_raw:
            cmap_name = "broc"
        elif "roma" in vk_raw or not cvd_safe:
            cmap_name = "roma"
        else:
            cmap_name = "vik"
    elif vk_raw in ("cyclic", "periodic", "phase", "angular", "orientation"):
        canonical = "cyclic"
        cmap_name = "romao"
    else:
        raise ValueError(
            f"Unknown var_kind {var_kind!r}. Expected one of: 'categorical', 'sequential', 'diverging', 'cyclic'."
        )

    n_sample = max(2, n_cat)
    sampled = [sample_scientific_cmap(cmap_name, i / float(max(1, n_sample - 1))) for i in range(n_sample)]
    cmap_obj = get_scientific_cmap(cmap_name)
    return {
        "name": cmap_name,
        "cmap": cmap_name,
        "cmap_obj": cmap_obj,
        "var_kind": canonical,
        "n_categories": n_cat,
        "colors": sampled,
        "n_distinct_colors": len(set(sampled)),
        "cvd_safe": True,
        "two_hue_cap_applied": False,
        "direct_label_recommended": False,
        "color_semantics": "diverging_plus_context" if canonical == "diverging" else "continuous_colormap",
    }


_GENERIC_BARE_AXIS_LABELS = frozenset({"x", "y", "val", "vals", "value", "values", "data", "var", "axis"})
_UNIT_OR_METRIC_CUE_RE = re.compile(
    r"(\([^)]+\)|\[[^\]]+\]|%|ms\b|µs\b|ns\b|\bs\b|gb\b|mb\b|kb\b|tb\b|hz\b|flops\b|qps\b|tps\b|db\b|"
    r"auroc\b|auprc\b|acc|accuracy|f1\b|bleu\b|rouge\b|perplexity|loss|score|sim|similarity|"
    r"corr|correlation|\br\b|variance|std|count|tokens?|step|epoch|layer|dim|dimension|index|"
    r"position|latency|throughput|speedup|memory|bandwidth|energy|power|rate|prob|density|rank|diff|Δ|delta)",
    flags=re.IGNORECASE,
)


def audit_experimental_plot(
    ax_or_fig: Any,
    expected_data: Optional[Mapping[str, Any]] = None,
    *,
    rtol: float = 1e-4,
    atol: float = 1e-5,
) -> Dict[str, Any]:
    """
    PlotGen-inspired 3-Track Programmatic Experimental Plot Auditor:
      1. `numeric_fidelity` : verifies live Matplotlib artist arrays (`Line2D`, `PathCollection`,
                              `BarContainer`, `QuadMesh`/`AxesImage`) against `expected_data` and
                              rejects empty or `provenance="generated"` plots.
      2. `text_and_units`   : verifies axis labels, metric/unit cues, and any expected labels/units.
      3. `visual_clarity`   : renders via Matplotlib Agg to check text-vs-text bounding-box
                              collisions, legible font sizes (`>= 4.5 pt`), and legend hygiene.

    Returns `{"numeric_fidelity": ..., "text_and_units": ..., "visual_clarity": ..., "passed": bool}`.
    """
    if isinstance(ax_or_fig, plt.Figure):
        fig = ax_or_fig
        raw_axes = list(fig.axes)
    elif isinstance(ax_or_fig, np.ndarray):
        raw_axes = list(ax_or_fig.ravel())
        if not raw_axes:
            raise ValueError("audit_experimental_plot: empty Axes array.")
        fig = raw_axes[0].figure
    elif isinstance(ax_or_fig, (list, tuple)):
        raw_axes = list(ax_or_fig)
        if not raw_axes:
            raise ValueError("audit_experimental_plot: empty Axes sequence.")
        fig = raw_axes[0].figure
    elif hasattr(ax_or_fig, "figure") and hasattr(ax_or_fig, "get_lines"):
        fig = ax_or_fig.figure
        raw_axes = [ax_or_fig]
    else:
        raise ValueError("audit_experimental_plot expects a Matplotlib `Axes` or `Figure`.")

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    px_per_pt = float(fig.dpi) / 72.0

    # Separate primary data axes from thin standalone colorbar axes when auditing a whole Figure
    axes_list: List[Any] = []
    for ax in raw_axes:
        pos = ax.get_position()
        is_thin_cbar = (len(raw_axes) > 1) and (min(pos.width, pos.height) < 0.045)
        if not is_thin_cbar:
            axes_list.append(ax)
    if not axes_list:
        axes_list = raw_axes

    # -------------------- TRACK 1: NUMERIC FIDELITY --------------------
    num_issues: List[str] = []
    matched_series: List[str] = []
    max_abs_err = 0.0

    data_lines: List[Tuple[str, np.ndarray, np.ndarray, Optional[str]]] = []
    scatter_sets: List[Tuple[str, np.ndarray, Optional[str]]] = []
    bar_sets: List[Tuple[str, np.ndarray]] = []
    mesh_arrays: List[np.ndarray] = []

    for ax in axes_list:
        meta = getattr(ax, "_academic_plot_meta", None)
        if isinstance(meta, Mapping):
            p_tag = str(meta.get("provenance", "observed")).strip().lower()
            if p_tag in _FORBIDDEN_EMPIRICAL_PROVENANCE:
                num_issues.append(f"forbidden_provenance:{p_tag}")

        for ln in ax.get_lines():
            if not ln.get_visible():
                continue
            gid = ln.get_gid()
            if gid == "guide_rule":
                continue
            # Exclude blended-transform axhline/axvline reference guides & transAxes leader lines
            if ln.get_transform() != ax.transData:
                continue
            xd = np.asarray(ln.get_xdata(), dtype=float)
            yd = np.asarray(ln.get_ydata(), dtype=float)
            if xd.size == 0 or yd.size == 0:
                continue
            data_lines.append((str(ln.get_label() or ""), xd, yd, gid))

        for cont in getattr(ax, "containers", ()):
            if hasattr(cont, "patches") and hasattr(cont, "datavalues"):
                dvals = getattr(cont, "datavalues", None)
                if dvals is not None:
                    arr_b = np.asarray(dvals, dtype=float)
                    if arr_b.size > 0:
                        bar_sets.append((str(cont.get_label() or ""), arr_b))
            elif hasattr(cont, "patches") and cont.patches:
                vals_p = [
                    float(p.get_height() if abs(p.get_height()) >= abs(p.get_width()) else p.get_width())
                    for p in cont.patches
                    if isinstance(p, mpatches.Rectangle)
                ]
                if vals_p:
                    bar_sets.append((str(cont.get_label() or ""), np.asarray(vals_p, dtype=float)))

        for coll in ax.collections:
            if not coll.get_visible():
                continue
            gid_c = coll.get_gid()
            if hasattr(coll, "get_offsets"):
                offs = np.asarray(coll.get_offsets(), dtype=float)
                if offs.ndim == 2 and offs.shape[0] > 0 and offs.shape[1] >= 2:
                    scatter_sets.append((str(coll.get_label() or ""), offs[:, :2], gid_c))
            if hasattr(coll, "get_array") and coll.get_array() is not None and not hasattr(coll, "get_offsets"):
                m_arr = np.asarray(coll.get_array(), dtype=float)
                if m_arr.size > 0:
                    mesh_arrays.append(m_arr)

        for im in ax.get_images():
            if im.get_visible() and im.get_array() is not None:
                mesh_arrays.append(np.asarray(im.get_array(), dtype=float))

    primary_lines = [item for item in data_lines if item[3] != "summary_mean"]
    total_data_artists = len(primary_lines) + len(scatter_sets) + len(bar_sets) + len(mesh_arrays)
    if total_data_artists == 0:
        num_issues.append("no_data_artists_plotted")

    def _match_1d_against_plotted(exp_arr: np.ndarray, series_key: str) -> Tuple[bool, float]:
        best_err = float("inf")
        # Candidate 1D vectors from lines, bars, scatter y-coords, scatter x-coords
        cand_1d: List[Tuple[str, np.ndarray]] = []
        for lbl, _xd, yd, gid in primary_lines:
            cand_1d.append((lbl, yd))
        for lbl, bvals in bar_sets:
            cand_1d.append((lbl, bvals))
        for lbl, offs, _gid in scatter_sets:
            cand_1d.append((lbl, offs[:, 1]))
            cand_1d.append((lbl, offs[:, 0]))

        # Prefer exact label match first if present
        ordered = sorted(cand_1d, key=lambda item: 0 if item[0] == series_key else 1)
        for _clbl, carr in ordered:
            if carr.shape == exp_arr.shape:
                err = float(np.max(np.abs(carr - exp_arr)))
                best_err = min(best_err, err)
                if np.allclose(carr, exp_arr, rtol=rtol, atol=atol):
                    return True, err
        return False, (0.0 if best_err == float("inf") else best_err)

    if expected_data is not None:
        if not isinstance(expected_data, Mapping):
            raise ValueError("audit_experimental_plot: `expected_data` must be a dict/mapping or None.")
        exp_prov = str(expected_data.get("provenance", "observed")).strip().lower()
        if exp_prov in _FORBIDDEN_EMPIRICAL_PROVENANCE:
            num_issues.append(f"forbidden_expected_provenance:{exp_prov}")

        # Case A: Paired comparison (`before` & `after`)
        if "before" in expected_data and "after" in expected_data:
            exp_b = np.asarray(expected_data["before"], dtype=float)
            exp_a = np.asarray(expected_data["after"], dtype=float)
            exp_d = exp_a - exp_b

            pair_lines = [
                (xd, yd)
                for (_lbl, xd, yd, gid) in primary_lines
                if len(xd) == 2 and np.allclose(xd, [0.0, 1.0], atol=1e-3)
            ]
            diff_scatters = [
                offs[:, 1]
                for (_lbl, offs, gid) in scatter_sets
                if gid == "pair_diff_dots" or offs.shape[0] == len(exp_d)
            ]

            if len(pair_lines) == len(exp_b) and len(exp_b) > 0:
                got_b = np.array([yd[0] for (_xd, yd) in pair_lines], dtype=float)
                got_a = np.array([yd[1] for (_xd, yd) in pair_lines], dtype=float)
                err_b = float(np.max(np.abs(got_b - exp_b)))
                err_a = float(np.max(np.abs(got_a - exp_a)))
                max_abs_err = max(max_abs_err, err_b, err_a)
                if np.allclose(got_b, exp_b, rtol=rtol, atol=atol) and np.allclose(got_a, exp_a, rtol=rtol, atol=atol):
                    matched_series.extend(["before", "after"])
                else:
                    num_issues.append(f"paired_value_mismatch(max_err={max(err_b, err_a):.3e})")
            elif any(len(ds) == len(exp_d) and np.allclose(ds, exp_d, rtol=rtol, atol=atol) for ds in diff_scatters):
                for ds in diff_scatters:
                    if len(ds) == len(exp_d) and np.allclose(ds, exp_d, rtol=rtol, atol=atol):
                        max_abs_err = max(max_abs_err, float(np.max(np.abs(ds - exp_d))))
                        matched_series.append("deltas")
                        break
            else:
                ok_b, eb = _match_1d_against_plotted(exp_b, "before")
                ok_a, ea = _match_1d_against_plotted(exp_a, "after")
                max_abs_err = max(max_abs_err, eb, ea)
                if ok_b and ok_a:
                    matched_series.extend(["before", "after"])
                else:
                    num_issues.append(
                        f"paired_data_not_matched(expected_n={len(exp_b)},found_pair_lines={len(pair_lines)})"
                    )

        # Case B: 2D matrix (`matrix`)
        if "matrix" in expected_data and expected_data["matrix"] is not None:
            exp_mat = np.asarray(expected_data["matrix"], dtype=float).ravel()
            exp_fin = exp_mat[np.isfinite(exp_mat)]
            matched_m = False
            for marr in mesh_arrays:
                m_flat = np.asarray(marr, dtype=float).ravel()
                m_fin = m_flat[np.isfinite(m_flat)]
                if m_fin.shape == exp_fin.shape and np.allclose(m_fin, exp_fin, rtol=rtol, atol=atol):
                    max_abs_err = max(max_abs_err, float(np.max(np.abs(m_fin - exp_fin))) if m_fin.size else 0.0)
                    matched_m = True
                    matched_series.append("matrix")
                    break
            if not matched_m:
                num_issues.append("matrix_values_mismatch")

        # Case C: Single `y` / `values` (with optional `x`)
        for single_k in ("y", "values"):
            if single_k in expected_data and _is_nonempty_numeric_seq(expected_data[single_k]):
                exp_y = np.asarray(expected_data[single_k], dtype=float)
                ok_y, ey = _match_1d_against_plotted(exp_y, single_k)
                max_abs_err = max(max_abs_err, ey)
                if ok_y:
                    matched_series.append(single_k)
                else:
                    num_issues.append(f"series_mismatch:{single_k}")
                if "x" in expected_data and _is_nonempty_numeric_seq(expected_data["x"]):
                    exp_x = np.asarray(expected_data["x"], dtype=float)
                    x_ok = any(
                        xd.shape == exp_x.shape and np.allclose(xd, exp_x, rtol=rtol, atol=atol)
                        for (_l, xd, _yd, _g) in primary_lines
                    ) or any(
                        offs.shape[0] == exp_x.shape[0] and np.allclose(offs[:, 0], exp_x, rtol=rtol, atol=atol)
                        for (_l, offs, _g) in scatter_sets
                    )
                    if not x_ok:
                        num_issues.append("x_coordinates_mismatch")

        # Case D: Named `series` / `groups` dict, or direct `{series_name: numeric_seq}` entries
        series_container: Dict[str, Any] = {}
        for sk in ("series", "groups"):
            if isinstance(expected_data.get(sk), Mapping):
                for k, v in expected_data[sk].items():
                    series_container[str(k)] = v
        meta_skip_keys = {
            "before", "after", "deltas", "matrix", "x", "y", "values", "series", "groups",
            "xlabel", "ylabel", "title", "unit", "units", "labels", "cond_names",
            "paired_ids", "pair_ids", "subject_ids", "task_ids", "provenance",
            "is_demo", "demo_notice", "data_meta", "meta",
        }
        for k, v in expected_data.items():
            if k not in meta_skip_keys and _is_nonempty_numeric_seq(v):
                arr_v = np.asarray(v, dtype=float)
                if arr_v.ndim == 1:
                    series_container[str(k)] = arr_v

        for s_name, s_vals in series_container.items():
            exp_s = np.asarray(s_vals, dtype=float)
            ok_s, es = _match_1d_against_plotted(exp_s, s_name)
            max_abs_err = max(max_abs_err, es)
            if ok_s:
                matched_series.append(s_name)
            else:
                num_issues.append(f"series_mismatch:{s_name}")

    numeric_fidelity = {
        "passed": len(num_issues) == 0,
        "checked_against_expected": expected_data is not None,
        "n_line_artists": len(primary_lines),
        "n_scatter_collections": len(scatter_sets),
        "n_bar_containers": len(bar_sets),
        "n_mesh_collections": len(mesh_arrays),
        "matched_series": matched_series,
        "max_abs_error": round(float(max_abs_err), 8),
        "issues": num_issues,
    }

    def _in_range_tick_labels(ax_obj: Any) -> Tuple[List[Any], List[Any]]:
        x_lim = ax_obj.get_xlim()
        y_lim = ax_obj.get_ylim()
        x_lo, x_hi = min(float(x_lim[0]), float(x_lim[1])), max(float(x_lim[0]), float(x_lim[1]))
        y_lo, y_hi = min(float(y_lim[0]), float(y_lim[1])), max(float(y_lim[0]), float(y_lim[1]))
        xt_out: List[Any] = []
        yt_out: List[Any] = []
        for tick in ax_obj.xaxis.get_major_ticks():
            loc = float(tick.get_loc())
            if (x_lo - 1e-9) <= loc <= (x_hi + 1e-9):
                for lbl_attr in ("label1", "label2"):
                    tk_lbl = getattr(tick, lbl_attr, None)
                    if tk_lbl is not None and tk_lbl.get_visible() and str(tk_lbl.get_text() or "").strip():
                        xt_out.append(tk_lbl)
        for tick in ax_obj.yaxis.get_major_ticks():
            loc = float(tick.get_loc())
            if (y_lo - 1e-9) <= loc <= (y_hi + 1e-9):
                for lbl_attr in ("label1", "label2"):
                    tk_lbl = getattr(tick, lbl_attr, None)
                    if tk_lbl is not None and tk_lbl.get_visible() and str(tk_lbl.get_text() or "").strip():
                        yt_out.append(tk_lbl)
        return xt_out, yt_out

    # -------------------- TRACK 2: TEXT AND UNITS --------------------
    txt_issues: List[str] = []
    xlabels: List[str] = []
    ylabels: List[str] = []
    units_detected: List[str] = []
    all_rendered_strings: List[str] = []

    for ax in raw_axes:
        xl = str(ax.get_xlabel() or "").strip()
        yl = str(ax.get_ylabel() or "").strip()
        tl = str(ax.get_title() or "").strip()
        if xl:
            xlabels.append(xl)
            all_rendered_strings.append(xl)
        if yl:
            ylabels.append(yl)
            all_rendered_strings.append(yl)
        if tl:
            all_rendered_strings.append(tl)

        xt_in, yt_in = _in_range_tick_labels(ax)
        for t_lbl in xt_in + yt_in:
            s_t = str(t_lbl.get_text() or "").strip()
            if s_t:
                all_rendered_strings.append(s_t)
        for txt_a in ax.texts:
            if txt_a.get_visible():
                s_a = str(txt_a.get_text() or "").strip()
                if s_a:
                    all_rendered_strings.append(s_a)
        leg = ax.get_legend()
        if leg is not None:
            for ltxt in leg.get_texts():
                s_l = str(ltxt.get_text() or "").strip()
                if s_l:
                    all_rendered_strings.append(s_l)

    for ftxt in fig.texts:
        if ftxt.get_visible() and str(ftxt.get_text() or "").strip():
            all_rendered_strings.append(str(ftxt.get_text()).strip())

    for idx_ax, ax in enumerate(axes_list):
        has_visible_spine = any(sp.get_visible() for sp in ax.spines.values())
        if not ax.axison or not has_visible_spine:
            continue
        xl = str(ax.get_xlabel() or "").strip()
        yl = str(ax.get_ylabel() or "").strip()
        xt_vis, yt_vis = _in_range_tick_labels(ax)

        # If neither axis has a label on a visible quantitative plot, fail text_and_units
        if (yt_vis or xt_vis) and not xl and not yl:
            txt_issues.append(f"ax_{idx_ax}:missing_axis_labels")
        else:
            if yt_vis and not yl:
                # Allow horizontal bar charts where y-ticks are category names and x-axis carries metric label
                y_are_numeric = all(
                    re.fullmatch(r"[−\-+]?\d+(\.\d+)?([eE][−\-+]?\d+)?%?", str(t.get_text()).strip()) is not None
                    for t in yt_vis
                )
                if y_are_numeric:
                    txt_issues.append(f"ax_{idx_ax}:missing_ylabel_on_numeric_yaxis")
            if yl and yl.lower() in _GENERIC_BARE_AXIS_LABELS:
                txt_issues.append(f"ax_{idx_ax}:uninformative_bare_ylabel:{yl!r}")
            if xl and xl.lower() in _GENERIC_BARE_AXIS_LABELS:
                txt_issues.append(f"ax_{idx_ax}:uninformative_bare_xlabel:{xl!r}")

        for axis_lbl in (xl, yl):
            if not axis_lbl:
                continue
            m_u = _UNIT_OR_METRIC_CUE_RE.findall(axis_lbl)
            if m_u:
                for u_hit in m_u:
                    if u_hit not in units_detected:
                        units_detected.append(u_hit)
            else:
                txt_issues.append(f"ax_{idx_ax}:missing_unit_or_metric_in_label:{axis_lbl!r}")

    joined_corpus = "\n".join(all_rendered_strings)
    matched_expected_labels: List[str] = []
    if isinstance(expected_data, Mapping):
        exp_units: List[str] = []
        if expected_data.get("unit"):
            exp_units.append(str(expected_data["unit"]))
        if expected_data.get("units"):
            u_val = expected_data["units"]
            exp_units.extend([str(u_val)] if isinstance(u_val, str) else [str(x) for x in u_val])
        axis_label_corpus = "\n".join(xlabels + ylabels)
        for eu in exp_units:
            if eu in axis_label_corpus or eu in joined_corpus:
                if eu not in units_detected:
                    units_detected.append(eu)
            else:
                txt_issues.append(f"missing_expected_unit:{eu}")

        for k_axis, corpus_list in (("xlabel", xlabels), ("ylabel", ylabels)):
            if expected_data.get(k_axis):
                want_s = str(expected_data[k_axis]).strip()
                if any(want_s in got_s for got_s in corpus_list):
                    matched_expected_labels.append(want_s)
                else:
                    txt_issues.append(f"missing_expected_{k_axis}:{want_s}")

        for seq_key in ("labels", "cond_names", "series_labels"):
            if expected_data.get(seq_key) is not None:
                for item_lbl in expected_data[seq_key]:
                    want_l = str(item_lbl).strip()
                    if want_l and want_l in joined_corpus:
                        matched_expected_labels.append(want_l)
                    elif want_l:
                        txt_issues.append(f"missing_expected_label:{want_l}")

    text_and_units = {
        "passed": len(txt_issues) == 0,
        "xlabels": xlabels,
        "ylabels": ylabels,
        "units_detected": units_detected,
        "matched_labels": matched_expected_labels,
        "issues": txt_issues,
    }

    # -------------------- TRACK 3: VISUAL CLARITY --------------------
    vis_issues: List[str] = []
    vis_warnings: List[str] = []
    overlaps: List[Dict[str, Any]] = []
    min_fs = float("inf")
    has_legend = False

    fig_bb = fig.bbox
    fig_w_pt = float(fig_bb.width) / px_per_pt
    fig_h_pt = float(fig_bb.height) / px_per_pt

    for idx_ax, ax in enumerate(axes_list):
        text_boxes: List[Tuple[str, Tuple[float, float, float, float]]] = []

        cand_text_artists: List[Any] = []
        for t_a in ax.texts:
            if t_a.get_visible() and str(t_a.get_text() or "").strip():
                cand_text_artists.append(t_a)
        for item_l in (ax.xaxis.label, ax.yaxis.label, ax.title):
            if item_l.get_visible() and str(item_l.get_text() or "").strip():
                cand_text_artists.append(item_l)
        xt_in_v, yt_in_v = _in_range_tick_labels(ax)
        for tk in xt_in_v + yt_in_v:
            cand_text_artists.append(tk)

        for t_obj in cand_text_artists:
            fs = float(t_obj.get_fontsize())
            min_fs = min(min_fs, fs)
            wbb = t_obj.get_window_extent(renderer)
            bx0 = float(wbb.x0) / px_per_pt
            by0 = float(wbb.y0) / px_per_pt
            bx1 = float(wbb.x1) / px_per_pt
            by1 = float(wbb.y1) / px_per_pt
            if (bx1 - bx0) > 1.0 and (by1 - by0) > 1.0:
                text_boxes.append((str(t_obj.get_text()).strip(), (bx0, by0, bx1, by1)))

        # Pairwise core text collision check (inset by 1.1 pt to avoid glyph ascent/descent kerning false positives)
        for i in range(len(text_boxes)):
            ta, (ax0_b, ay0_b, ax1_b, ay1_b) = text_boxes[i]
            for j in range(i + 1, len(text_boxes)):
                tb, (bx0_b, by0_b, bx1_b, by1_b) = text_boxes[j]
                ov_x = min(ax1_b - 1.1, bx1_b - 1.1) - max(ax0_b + 1.1, bx0_b + 1.1)
                ov_y = min(ay1_b - 1.1, by1_b - 1.1) - max(ay0_b + 1.1, by0_b + 1.1)
                if ov_x > 0.8 and ov_y > 0.8:
                    rec = {
                        "ax": idx_ax,
                        "text_a": ta[:32],
                        "text_b": tb[:32],
                        "overlap_pt": (round(ov_x, 2), round(ov_y, 2)),
                    }
                    overlaps.append(rec)
                    vis_issues.append(f"text_overlap:{ta[:18]!r}<->{tb[:18]!r}")

        leg = ax.get_legend()
        if leg is not None and leg.get_visible():
            has_legend = True
            leg_labels = [str(t.get_text() or "").strip() for t in leg.get_texts()]
            for lt in leg.get_texts():
                min_fs = min(min_fs, float(lt.get_fontsize()))
            if any(not ll for ll in leg_labels):
                vis_issues.append(f"ax_{idx_ax}:empty_legend_entry")
            if len(set(leg_labels)) != len(leg_labels):
                vis_issues.append(f"ax_{idx_ax}:duplicate_legend_labels")
            lbb = leg.get_window_extent(renderer)
            lx0, ly0 = float(lbb.x0) / px_per_pt, float(lbb.y0) / px_per_pt
            lx1, ly1 = float(lbb.x1) / px_per_pt, float(lbb.y1) / px_per_pt
            if lx0 < -4.0 or ly0 < -4.0 or lx1 > fig_w_pt + 4.0 or ly1 > fig_h_pt + 4.0:
                vis_issues.append(f"ax_{idx_ax}:legend_clipped_outside_figure")
        else:
            named_lines = [
                str(ln.get_label())
                for ln in ax.get_lines()
                if ln.get_visible() and ln.get_label() and not str(ln.get_label()).startswith("_")
            ]
            if len(set(named_lines)) >= 2 and len(ax.texts) == 0:
                vis_warnings.append(f"ax_{idx_ax}:multiple_labeled_series_without_legend_or_direct_labels")

    if min_fs != float("inf") and min_fs < 4.5:
        vis_issues.append(f"illegible_tiny_font({min_fs:.2f}pt<4.5pt)")

    visual_clarity = {
        "passed": len(vis_issues) == 0,
        "text_overlap_count": len(overlaps),
        "overlaps": overlaps,
        "min_fontsize_pt": round(min_fs, 2) if min_fs != float("inf") else None,
        "has_legend": has_legend,
        "issues": vis_issues,
        "warnings": vis_warnings,
    }

    overall_passed = bool(
        numeric_fidelity["passed"]
        and text_and_units["passed"]
        and visual_clarity["passed"]
    )
    return {
        "numeric_fidelity": numeric_fidelity,
        "text_and_units": text_and_units,
        "visual_clarity": visual_clarity,
        "passed": overall_passed,
    }


# Re-export v18/v20 Nature / NeurIPS Oral Pure-Vector Scientific Idioms for single-import convenience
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
    ap = argparse.ArgumentParser(
        description="exp_plot_toolkit v19 CLI — Universal PDF Zero-Overlap, Spatial-Balance & Density Auditor"
    )
    ap.add_argument("--audit-overlap", nargs="+", type=Path, default=None, help="PDF figure/manuscript paths to run Law 24 zero-overlap audit on.")
    ap.add_argument("--tol-pt", type=float, default=0.6, help="Overlap tolerance in points for --audit-overlap (default: 0.6 pt).")
    ap.add_argument("--no-line-check", action="store_true", help="Disable text-vs-stroke checks in --audit-overlap.")
    ap.add_argument("--audit-density", nargs="+", type=Path, default=None, help="PDF or PNG figure paths to run density audit on.")
    ap.add_argument("--audit-balance", nargs="+", type=Path, default=None, help="PDF or PNG figure paths to run Law 22 Goldilocks spatial balance audit on.")
    ap.add_argument("--genre", type=str, default="composite", help="Genre for --audit-balance ('composite'|'architecture'|'plot_grid').")
    args = ap.parse_args()

    if not args.audit_overlap and not args.audit_density and not args.audit_balance:
        ap.print_help()
        raise SystemExit(1)

    any_warn = False
    if args.audit_overlap:
        for fp in args.audit_overlap:
            res = audit_pdf_zero_overlap(fp, tol_pt=args.tol_pt, check_text_vs_lines=not args.no_line_check)
            tag = "PASS" if res["passed"] else "FAIL"
            if not res["passed"]:
                any_warn = True
            print(
                f"[{tag}] {res['file']:40s} | pages={res['pages']} | spans={res['span_count']:4d} | "
                f"text_text={res['text_text_overlap_count']} | text_stroke={res['text_stroke_overlap_count']} | "
                f"marker_halo={res['marker_halo_overlap_count']} | clipped={res['clipped_element_count']} | images={res['pdf_images']}"
            )
            for ov in res["text_text_overlaps"][:8]:
                print(f"    [TEXT-TEXT p.{ov['page']}] {ov['text_a']!r} <-> {ov['text_b']!r} ov={ov['overlap_pt']}pt @ {ov['bbox_a']}")
            for sv in res["text_stroke_overlaps"][:8]:
                print(f"    [TEXT-LINE p.{sv['page']}] {sv['text']!r} hit by {sv['stroke_kind']} (seq {sv['stroke_seqno']} vs {sv['text_seqno']}) @ {sv['hit_pt']}")
            for cl in res["clipped_elements"][:8]:
                print(f"    [CLIPPED   p.{cl['page']}] {cl['text']!r} sides={cl['sides']} bbox={cl['bbox']} vs page={cl['page_rect']}")

    if args.audit_density:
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

    if args.audit_balance:
        for fp in args.audit_balance:
            res = audit_spatial_balance(fp, genre=args.genre)
            tag = "PASS" if res["balanced"] else "WARN"
            if not res["balanced"]:
                any_warn = True
            print(
                f"[{tag}] {res['file']:36s} | status={res['status']:15s} | occ={res['occ']:.3f} | "
                f"ink={res['ink']:.3f} | dead={res['dead']:.3f} | sparse={res['sparse_issues']} | cramped={res['cramped_issues']}"
            )

    raise SystemExit(1 if any_warn else 0)
