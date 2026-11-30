#!/usr/bin/env python3
"""
exp_plot_toolkit.py (v9) — Unified Top-Conference SIGMOD/VLDB Matplotlib Toolkit.

Draws ALL colors directly from `palette_themes.py` (Single Source of Truth shared with
`drawio_toolkit.py` and `icon_library.py`) so architecture diagrams, 57 SVG icons, and
Matplotlib experimental plots share ONE continuous, harmonious tonal ramp with ZERO
contrast shock across 6 switchable themes x 12 color families!

Usage:
  from exp_plot_toolkit import (
      EXP_PALETTE as P, EA_PALETTE, SERIES_CYCLE, set_paper_theme,
      get_series_cycle, configure_sigmod_rc, style_sigmod_axis,
      clean_mask, add_better_arrow, save_and_audit_exp_pdf,
      audit_paper_color_harmony,
  )
  set_paper_theme("morandi_sigmod")  # or nordic_slate, editorial_nature, botanical_earth, mineral_vermeer, okabe_calm
"""

from __future__ import annotations

import re
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import fitz
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cycler import cycler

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


def save_and_audit_exp_pdf(
    fig: plt.Figure,
    out_pdf: Path,
    preview_png: Optional[Path] = None,
    dpi: int = 240,
    tight: bool = False,
    pad_inches: float = 0.04,
) -> Dict[str, Any]:
    """Save 1-page pure-vector PDF, assert 0 raster images, and audit printed font sizes via PyMuPDF."""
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
    print(f"[PASS] {info['file']:28s} | {info['theme']:14s} | {info['width_in']:.2f}x{info['height_in']:.2f}in | med={info['med_font_pt']:.2f}pt min={info['min_font_pt']:.2f}pt | img=0")
    return info
