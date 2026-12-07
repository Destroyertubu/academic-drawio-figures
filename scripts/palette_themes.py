#!/usr/bin/env python3
"""
palette_themes.py (v17) — Single-Source-of-Truth Unified Whole-Paper Color Engine,
Crameri Perceptually Uniform Scientific Colormaps, CVD/Luminance Auditor &
Rougier Medium-Adaptive Profiles for `academic-drawio-figures` (信·达·雅).

Guarantees zero jarring contrast shocks between Draw.io architecture diagrams,
111 Morandi duotone SVG icons, and Matplotlib experimental result plots by deriving
ALL THREE from the EXACT SAME active theme and mathematically continuous 6-stop
tonal ramps across 12 distinct, colorblind-aware color families!

CRITICAL v12 SEPARATION OF CONCERNS (Strict 2-Hue Diagram Law):
  - **Draw.io Architecture & Mechanism Figures** MUST use **`<= 2` chromatic hue sectors**
    on a ~75–85% neutral white/stone/slate canvas! Use `get_figure_palette("steel_coral")`
    (or `"teal_amber"`, `"blue_amber"`, `"blue_teal"`, `"indigo_amber"`, `"mono_blue"`,
    `"mono_teal"`) so a single diagram NEVER mixes red + yellow + blue + green together!
  - **Matplotlib Multi-Series Evaluation Plots** may draw `3–12` series from the full
    12-family theme library (`EXP_PALETTE`, `SERIES_CYCLE`, `get_series_cycle(n)`)
    whose hues share the exact same Morandi tonal anchor as the Draw.io diagrams.

6 Curated Whole-Paper Academic Themes:
  1. `morandi_sigmod`   (Default) — Classic SIGMOD/VLDB Dusty Morandi (warm stone base)
  2. `nordic_slate`               — Cool Scandinavian Minimalist (RetroInfer / PDX / EuroSys vibe)
  3. `editorial_nature`           — Science / Nature / NeurIPS Editorial Print Harmony
  4. `botanical_earth`            — Warm Studio Terracotta & Botanical (LeCo / Systems vibe)
  5. `mineral_vermeer`            — Classical Dutch Mineral Pigments (Lapis, Malachite, Ochre, Madder)
  6. `okabe_calm`                 — Muted Colorblind-Maximized Okabe-Ito (12-hue CVD-safe)

12 Harmonious Color Families per Theme (6 tonal stops each: lt, mid, ln, bar, main, dk):
  blue, teal, sage, amber, coral, red, indigo, plum, cyan, olive, bronze, slate

Usage:
  from palette_themes import (
      set_paper_theme, get_figure_palette, PALETTE, EXP_PALETTE, SERIES_CYCLE
  )
  set_paper_theme("morandi_sigmod")
  FP = get_figure_palette("steel_coral")  # Strict 2-Hue Draw.io diagram palette!
"""

from __future__ import annotations

import colorsys
import math
import os
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union

# ==============================================================================
# COLOR MATH: PERCEPTUALLY SMOOTH 6-STOP TONAL RAMP GENERATOR (HSL -> HEX)
# ==============================================================================

def _hsl_hex(h_deg: float, s: float, l: float) -> str:
    """Convert H in [0, 360), S in [0, 1], L in [0, 1] (CSS HSL) to #RRGGBB."""
    h = (h_deg % 360.0) / 360.0
    s_c = max(0.0, min(1.0, s))
    l_c = max(0.0, min(1.0, l))
    # Python colorsys.hls_to_rgb takes (H, L, S)
    r, g, b = colorsys.hls_to_rgb(h, l_c, s_c)
    return f"#{round(r * 255):02X}{round(g * 255):02X}{round(b * 255):02X}"


def _hex_rgb(hx: str) -> Tuple[float, float, float]:
    hx = hx.strip().lstrip("#")
    return (int(hx[0:2], 16) / 255.0, int(hx[2:4], 16) / 255.0, int(hx[4:6], 16) / 255.0)


def _hex_hsv(hx: str) -> Tuple[float, float, float]:
    return colorsys.rgb_to_hsv(*_hex_rgb(hx))


def _build_ramp(
    h_deg: float,
    s_base: float,
    l_bar: float = 0.56,
    l_main: float = 0.44,
    l_dk: float = 0.30,
    s_fill_scale: float = 0.88,
) -> Dict[str, str]:
    """
    Build a continuous 6-stop harmonized tonal ramp from a single hue anchor:
      - lt   : ultra-soft wash for Draw.io zones & Matplotlib CI bands (L ~ 0.955, HSV sat <= 0.08)
      - mid  : calm Draw.io box fill & icon duotone fill (L ~ 0.898, HSV sat <= 0.17)
      - ln   : soft border / fallback bar / secondary fill (L ~ 0.755, HSV sat <= 0.30)
      - bar  : harmonious Matplotlib bar/scatter fill (L ~ 0.56, HSV sat ~ 0.34-0.48 — ZERO contrast shock!)
      - main : Draw.io arrows/accents AND Matplotlib line strokes (L ~ 0.44, HSV sat ~ 0.44-0.56)
      - dk   : high-contrast matching text & crisp borders (L ~ 0.30)
    """
    # Warm yellows/ambers naturally appear brighter in HSL, so nudge lightness down slightly
    warm_comp = -0.025 if (32.0 <= (h_deg % 360.0) <= 78.0) else 0.0
    return {
        "lt":   _hsl_hex(h_deg, min(0.50, s_base * 0.96 * s_fill_scale), 0.950),
        "mid":  _hsl_hex(h_deg, min(0.56, s_base * 1.12 * s_fill_scale), 0.885),
        "ln":   _hsl_hex(h_deg, min(0.50, s_base * 0.96), 0.748 + warm_comp * 0.4),
        "bar":  _hsl_hex(h_deg, min(0.50, s_base * 0.98), l_bar + warm_comp),
        "main": _hsl_hex(h_deg, min(0.55, s_base * 1.08), l_main + warm_comp * 0.6),
        "dk":   _hsl_hex(h_deg, min(0.52, s_base * 1.04), l_dk + warm_comp * 0.4),
    }


COLOR_FAMILIES: Tuple[str, ...] = (
    "blue", "teal", "sage", "amber", "coral", "red",
    "indigo", "plum", "cyan", "olive", "bronze", "slate",
)

COLOR_FAMILY_ROLES: Dict[str, str] = {
    # Multi-series Matplotlib evaluation catalog (3–12 baselines/series).
    # For single Draw.io diagrams, NEVER combine >= 3 hue sectors — use get_figure_palette(...)!
    "blue":   "Primary / Ours-1 / Compute / Hot Path (Diagram Primary)",
    "teal":   "Secondary / Ours-2 / Index / Streaming (Alt Diagram Primary)",
    "sage":   "Verified / Pass / Compression / 3rd Plot Series",
    "amber":  "Focal Policy / Optimizer / Attention (Alt Diagram Accent)",
    "coral":  "Cold Tier / Eviction / Write Path (Default Diagram Accent)",
    "red":    "Alert / Stall / Failure Cliff (Shares Warm Accent Sector w/ Coral)",
    "indigo": "Hybrid / Graph / Metadata (Alt Diagram Primary)",
    "plum":   "MoE / Multi-Model / Ablation / 8th Plot Series",
    "cyan":   "Async Prefetch / Pipeline / 9th Plot Series",
    "olive":  "Storage Tier / Checkpointing / 10th Plot Series",
    "bronze": "CPU Host / Legacy Codec / 11th Plot Series",
    "slate":  "Dense Oracle / Reference Baseline / Neutral Chrome (~80% of Canvas)",
}

# ==============================================================================
# v12 STRICT 2-HUE SINGLE-DIAGRAM PALETTE PRESETS & PERCEPTUAL HUE SECTORS
# ==============================================================================

# 6 unmistakable perceptual hue sectors partitioning [0°, 360°) consistently across all 6 themes:
#   - red_coral     : [335°, 360°) U [0°, 24°)   (red + coral share ONE warm rose/terracotta accent)
#   - amber_gold    : [24°, 65°)                 (bronze + amber + yellow/ochre)
#   - green_teal    : [65°, 180°)                (olive + sage + teal)
#   - blue_cyan     : [180°, 232°)               (cyan + steel-blue)
#   - indigo_violet : [232°, 280°)               (indigo / periwinkle)
#   - plum_magenta  : [280°, 335°)               (plum / mauve)
HUE_SECTORS: Tuple[str, ...] = (
    "red_coral", "amber_gold", "green_teal", "blue_cyan", "indigo_violet", "plum_magenta",
)

FIGURE_PALETTE_PRESETS: Dict[str, Dict[str, Optional[str]]] = {
    "steel_coral": {
        "title": "Steel-Blue + Dusty Coral/Rose (Default — Contrast & Systems)",
        "primary": "blue",
        "accent": "coral",
        "alert": "red",
        "use": "Architectures, Baseline-vs-Ours contrasts, timelines, eviction/pruning bottlenecks",
    },
    "teal_amber": {
        "title": "Sage-Teal + Muted Ochre (Modern Platform & Focal Optimizer)",
        "primary": "teal",
        "accent": "amber",
        "alert": "amber",
        "use": "Cloud/streaming platforms, pipelines with 1 focal policy/optimizer accent",
    },
    "blue_amber": {
        "title": "Steel-Blue + Muted Ochre (Compute + Focal Policy)",
        "primary": "blue",
        "accent": "amber",
        "alert": "amber",
        "use": "Execution planes + focal cost optimizer / attention highlight (no red alerts)",
    },
    "blue_teal": {
        "title": "Steel-Blue + Cool Teal (Calm Analogous Dual-Plane)",
        "primary": "blue",
        "accent": "teal",
        "alert": "teal",
        "use": "Calm two-tier compute/storage or dual-mode formats without failure semantics",
    },
    "indigo_amber": {
        "title": "Mineral Indigo + Muted Ochre (Graph/ML + Focal Accent)",
        "primary": "indigo",
        "accent": "amber",
        "alert": "amber",
        "use": "Graph/IR/compiler/ML architecture figures with warm focal emphasis",
    },
    "mono_blue": {
        "title": "Monochrome Steel-Blue (Ultra-Clean 1-Hue Minimalist)",
        "primary": "blue",
        "accent": None,
        "alert": None,
        "use": "Single-column byte layouts, mathematical schematics, dense tables",
    },
    "mono_teal": {
        "title": "Monochrome Sage-Teal (1-Hue Minimalist)",
        "primary": "teal",
        "accent": None,
        "alert": None,
        "use": "Single-column storage/index layouts and relational pipelines",
    },
}


# ==============================================================================
# 6 CURATED WHOLE-PAPER ACADEMIC THEMES (EACH WITH 12 HARMONIOUS FAMILIES)
# ==============================================================================

_THEME_SPECS: Dict[str, Dict[str, object]] = {
    "morandi_sigmod": {
        "title": "Morandi SIGMOD (Default)",
        "subtitle": "Classic SIGMOD/VLDB dusty Morandi — warm stone neutral + 12 serene mineral hues",
        "venues": "SIGMOD, VLDB, OSDI, SOSP, EuroSys",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F7F7F5", "slate_lt": "#F3F4F6",
            "slate_bg": "#E8EAED", "rule": "#D0D5DC", "rule_dk": "#9AA3AE",
            "stroke": "#2D3139", "ink": "#1F242B", "ink_sub": "#4A525E",
            "ink_mut": "#767F8C", "badge": "#374151", "grid": "#E1E5EA",
        },
        # (hue_deg, base_sat, l_bar, l_main, l_dk) — exact calibrated harmony!
        "ramps": {
            "blue":   (210, 0.36, 0.54, 0.43, 0.29),
            "teal":   (156, 0.30, 0.51, 0.40, 0.27),
            "sage":   (102, 0.27, 0.55, 0.42, 0.29),
            "amber":  (38,  0.42, 0.59, 0.45, 0.30),
            "coral":  (14,  0.38, 0.59, 0.47, 0.33),
            "red":    (356, 0.36, 0.57, 0.46, 0.33),
            "indigo": (246, 0.26, 0.57, 0.46, 0.32),
            "plum":   (310, 0.24, 0.56, 0.45, 0.31),
            "cyan":   (189, 0.32, 0.54, 0.42, 0.29),
            "olive":  (74,  0.26, 0.55, 0.42, 0.29),
            "bronze": (27,  0.28, 0.55, 0.43, 0.30),
            "slate":  (215, 0.13, 0.53, 0.41, 0.28),
        },
        "series_order": ["blue", "teal", "amber", "red", "indigo", "sage", "coral", "plum", "cyan", "olive", "bronze", "slate"],
    },

    "nordic_slate": {
        "title": "Nordic Slate",
        "subtitle": "Cool Scandinavian minimalist — crisp glacial canvas + serene fjord/pine/berry hues",
        "venues": "VLDB, RetroInfer/PDX Style, EuroSys, ASPLOS, ISCA",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F5F7FA", "slate_lt": "#F0F3F7",
            "slate_bg": "#E4E8EE", "rule": "#CCD3DD", "rule_dk": "#939FAD",
            "stroke": "#29303B", "ink": "#1C222B", "ink_sub": "#475261",
            "ink_mut": "#727E8E", "badge": "#343E4D", "grid": "#DCE2EA",
        },
        "ramps": {
            "blue":   (216, 0.40, 0.54, 0.43, 0.29),
            "teal":   (174, 0.34, 0.50, 0.39, 0.26),
            "sage":   (132, 0.25, 0.54, 0.42, 0.28),
            "amber":  (36,  0.40, 0.60, 0.46, 0.31),
            "coral":  (12,  0.38, 0.60, 0.48, 0.33),
            "red":    (348, 0.36, 0.56, 0.45, 0.32),
            "indigo": (236, 0.32, 0.57, 0.46, 0.32),
            "plum":   (292, 0.25, 0.56, 0.44, 0.31),
            "cyan":   (196, 0.38, 0.54, 0.42, 0.28),
            "olive":  (86,  0.24, 0.55, 0.42, 0.29),
            "bronze": (28,  0.24, 0.56, 0.44, 0.30),
            "slate":  (212, 0.16, 0.52, 0.40, 0.27),
        },
        "series_order": ["blue", "cyan", "teal", "amber", "red", "indigo", "plum", "sage", "coral", "olive", "bronze", "slate"],
    },

    "editorial_nature": {
        "title": "Editorial Print (Nature / SIGMOD)",
        "subtitle": "Balanced gallery-print palette — slightly crisper scholarly presence, zero neon",
        "venues": "SIGMOD, NeurIPS, ICML, MLSys, Nature/Science Figures",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F8F7F4", "slate_lt": "#F2F3F5",
            "slate_bg": "#E7E8EB", "rule": "#CFD3D9", "rule_dk": "#969CA6",
            "stroke": "#282C34", "ink": "#1B1E24", "ink_sub": "#484F5B",
            "ink_mut": "#737B87", "badge": "#333942", "grid": "#DFE3E8",
        },
        "ramps": {
            "blue":   (212, 0.45, 0.51, 0.40, 0.27),
            "teal":   (168, 0.40, 0.47, 0.37, 0.25),
            "sage":   (112, 0.32, 0.52, 0.40, 0.27),
            "amber":  (37,  0.47, 0.57, 0.44, 0.29),
            "coral":  (16,  0.44, 0.57, 0.45, 0.31),
            "red":    (354, 0.43, 0.54, 0.43, 0.30),
            "indigo": (250, 0.34, 0.54, 0.43, 0.30),
            "plum":   (318, 0.30, 0.53, 0.42, 0.29),
            "cyan":   (194, 0.40, 0.51, 0.40, 0.27),
            "olive":  (72,  0.32, 0.52, 0.40, 0.27),
            "bronze": (26,  0.33, 0.52, 0.40, 0.28),
            "slate":  (216, 0.14, 0.50, 0.39, 0.26),
        },
        "series_order": ["blue", "teal", "amber", "red", "indigo", "sage", "coral", "plum", "cyan", "olive", "bronze", "slate"],
    },

    "botanical_earth": {
        "title": "Botanical Earth (Studio Warm)",
        "subtitle": "Warm parchment paper + eucalyptus, moss, ochre, sienna & fig — ultra-gentle contrast",
        "venues": "SIGMOD, VLDB (LeCo/BtrBlocks Vibe), CHI, Systems Design",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F8F6F1", "slate_lt": "#F4F2EC",
            "slate_bg": "#EAE6DD", "rule": "#D5CFC4", "rule_dk": "#A39C90",
            "stroke": "#33302B", "ink": "#24211D", "ink_sub": "#544F47",
            "ink_mut": "#807A70", "badge": "#403C36", "grid": "#E4DFD6",
        },
        "ramps": {
            "blue":   (206, 0.32, 0.54, 0.43, 0.29),
            "teal":   (160, 0.32, 0.50, 0.39, 0.26),
            "sage":   (108, 0.28, 0.54, 0.42, 0.28),
            "amber":  (40,  0.44, 0.59, 0.45, 0.30),
            "coral":  (17,  0.42, 0.58, 0.46, 0.32),
            "red":    (3,   0.38, 0.55, 0.44, 0.31),
            "indigo": (238, 0.24, 0.56, 0.45, 0.31),
            "plum":   (326, 0.25, 0.55, 0.44, 0.30),
            "cyan":   (186, 0.28, 0.54, 0.42, 0.29),
            "olive":  (76,  0.30, 0.53, 0.41, 0.28),
            "bronze": (28,  0.34, 0.53, 0.41, 0.28),
            "slate":  (34,  0.10, 0.53, 0.41, 0.28),
        },
        "series_order": ["teal", "amber", "blue", "coral", "sage", "red", "olive", "indigo", "plum", "bronze", "cyan", "slate"],
    },

    "mineral_vermeer": {
        "title": "Mineral Vermeer (Pigment Classic)",
        "subtitle": "Painterly Dutch mineral pigments — Lapis, Malachite, Yellow Ochre, Madder & Umber",
        "venues": "SIGMOD, VLDB, NeurIPS, ICLR, Visual Storytelling Papers",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F7F6F3", "slate_lt": "#F2F2F0",
            "slate_bg": "#E7E6E2", "rule": "#CFCFC9", "rule_dk": "#9B9A93",
            "stroke": "#2C2E33", "ink": "#1E2024", "ink_sub": "#4D4F54",
            "ink_mut": "#7A7B80", "badge": "#393B40", "grid": "#E1E0DB",
        },
        "ramps": {
            "blue":   (218, 0.42, 0.52, 0.41, 0.28),   # Lapis Lazuli
            "teal":   (165, 0.36, 0.49, 0.38, 0.26),   # Malachite
            "sage":   (118, 0.26, 0.54, 0.42, 0.28),   # Terre Verte
            "amber":  (43,  0.46, 0.59, 0.45, 0.30),   # Yellow Ochre
            "coral":  (18,  0.42, 0.57, 0.45, 0.31),   # Burnt Sienna
            "red":    (350, 0.40, 0.55, 0.43, 0.30),   # Madder Lake
            "indigo": (254, 0.30, 0.55, 0.44, 0.30),   # Smalt Violet
            "plum":   (306, 0.26, 0.54, 0.43, 0.30),   # Amethyst Earth
            "cyan":   (198, 0.38, 0.53, 0.41, 0.28),   # Azurite Mist
            "olive":  (68,  0.28, 0.54, 0.41, 0.28),   # Lead-Tin Olive
            "bronze": (30,  0.32, 0.52, 0.40, 0.28),   # Raw Umber
            "slate":  (210, 0.12, 0.52, 0.40, 0.27),   # Pewter
        },
        "series_order": ["blue", "amber", "teal", "red", "indigo", "sage", "coral", "cyan", "plum", "olive", "bronze", "slate"],
    },

    "okabe_calm": {
        "title": "Okabe-Ito Calm (12-Hue CVD-Safe)",
        "subtitle": "Colorblind-maximized hue angles softly muted into zero-shock editorial harmony",
        "venues": "All Venues (ACM / IEEE Accessibility & Print-Safe Gold Standard)",
        "neutrals": {
            "white": "#FFFFFF", "stone_lt": "#F7F8F9", "slate_lt": "#F1F3F5",
            "slate_bg": "#E6E9ED", "rule": "#CDD3DA", "rule_dk": "#959FA9",
            "stroke": "#2B3038", "ink": "#1D2128", "ink_sub": "#4A525D",
            "ink_mut": "#757E8A", "badge": "#363D47", "grid": "#DFE3E8",
        },
        "ramps": {
            "blue":   (204, 0.46, 0.51, 0.40, 0.27),   # Okabe Blue (muted)
            "teal":   (164, 0.42, 0.48, 0.37, 0.25),   # Okabe Bluish-Green (muted)
            "amber":  (38,  0.48, 0.58, 0.45, 0.30),   # Okabe Orange (muted)
            "red":    (16,  0.46, 0.54, 0.43, 0.30),   # Okabe Vermillion (muted)
            "plum":   (326, 0.36, 0.56, 0.45, 0.31),   # Okabe Reddish-Purple (muted)
            "cyan":   (200, 0.42, 0.62, 0.49, 0.33),   # Okabe Sky (muted)
            "olive":  (54,  0.42, 0.58, 0.44, 0.29),   # Okabe Warm Yellow-Olive
            "indigo": (244, 0.34, 0.54, 0.43, 0.30),   # Complementary Indigo
            "sage":   (114, 0.28, 0.54, 0.42, 0.28),   # Complementary Sage
            "coral":  (352, 0.36, 0.57, 0.45, 0.31),   # Complementary Rose
            "bronze": (28,  0.30, 0.51, 0.39, 0.27),   # Complementary Umber
            "slate":  (214, 0.14, 0.51, 0.40, 0.27),   # Neutral Slate
        },
        "series_order": ["blue", "amber", "teal", "red", "plum", "cyan", "olive", "indigo", "sage", "coral", "bronze", "slate"],
    },
}

THEME_NAMES: Tuple[str, ...] = tuple(_THEME_SPECS.keys())


def _compile_theme(theme_name: str) -> Dict[str, object]:
    if theme_name not in _THEME_SPECS:
        raise ValueError(f"Unknown theme '{theme_name}'. Choose from: {', '.join(THEME_NAMES)}")
    spec = _THEME_SPECS[theme_name]
    neutrals: Dict[str, str] = dict(spec["neutrals"])  # type: ignore[arg-type]
    raw_ramps: Dict[str, Tuple[float, float, float, float, float]] = spec["ramps"]  # type: ignore[assignment]

    ramps: Dict[str, Dict[str, str]] = {}
    drawio_palette: Dict[str, str] = dict(neutrals)
    accent_themes: Dict[str, Dict[str, str]] = {}

    for fam in COLOR_FAMILIES:
        h, s, lb, lm, ld = raw_ramps[fam]
        rmp = _build_ramp(h, s, l_bar=lb, l_main=lm, l_dk=ld)
        ramps[fam] = rmp
        drawio_palette[f"{fam}_lt"] = rmp["lt"]
        drawio_palette[f"{fam}_mid"] = rmp["mid"]
        drawio_palette[f"{fam}_ln"] = rmp["ln"]
        drawio_palette[f"{fam}_bar"] = rmp["bar"]
        drawio_palette[fam] = rmp["main"]
        drawio_palette[f"{fam}_dk"] = rmp["dk"]
        accent_themes[fam] = {
            "lt": rmp["lt"],
            "mid": rmp["mid"],
            "ln": rmp["ln"],
            "bar": rmp["bar"],
            "main": rmp["main"],
            "dk": rmp["dk"],
        }

    # Override slate accent's light/mid with crisp neutral stone/slate_bg for Draw.io icons
    accent_themes["slate"]["lt"] = neutrals["stone_lt"]
    accent_themes["slate"]["mid"] = neutrals["slate_bg"]
    accent_themes["slate"]["ln"] = neutrals["rule_dk"]

    # Build unified Matplotlib EXP_PALETTE directly from the EXACT SAME ramps!
    # Notice: bar fills use `bar` (gentle harmonious saturation 0.34-0.48),
    # lines use `main` (exact match to Draw.io arrows!), labels use `dk`!
    exp_palette: Dict[str, str] = {
        # Ours / Proposed / Symbolic Exact (High Visual Authority, Zero Contrast Shock)
        "ours_primary":      ramps["blue"]["bar"],
        "ours_primary_line": ramps["blue"]["main"],
        "ours_secondary":    ramps["teal"]["bar"],
        "ours_secondary_line": ramps["teal"]["main"],
        "ours_tertiary":     ramps["amber"]["bar"],
        "ours_tertiary_line": ramps["amber"]["main"],
        "ours_dark_blue":    ramps["blue"]["dk"],
        "ours_dark_teal":    ramps["teal"]["dk"],
        "ours_dark_amber":   ramps["amber"]["dk"],
        "ours_lt_blue":      ramps["blue"]["ln"],
        "ours_lt_teal":      ramps["teal"]["ln"],
        "ours_lt_amber":     ramps["amber"]["ln"],
        "ours_bg_blue":      ramps["blue"]["lt"],
        "ours_bg_teal":      ramps["teal"]["lt"],
        "ours_bg_amber":     ramps["amber"]["lt"],

        # Baselines / Reference / Dense Oracle
        "baseline_dark":     ramps["slate"]["main"],
        "baseline_mid":      ramps["slate"]["ln"],
        "baseline_lt":       neutrals["slate_bg"],
        "baseline_bg":       neutrals["stone_lt"],

        # Alert / Failure Cliff / Uncertified Baseline
        "alert_primary":     ramps["red"]["bar"],
        "alert_primary_line": ramps["red"]["main"],
        "alert_secondary":   ramps["coral"]["bar"],
        "alert_secondary_line": ramps["coral"]["main"],
        "alert_dark":        ramps["red"]["dk"],
        "alert_lt":          ramps["red"]["ln"],
        "alert_bg":          ramps["red"]["lt"],

        # Rich Auxiliary Palette (Families 7-12 — plenty of harmonious colors for 8-12 baselines!)
        "aux_indigo":        ramps["indigo"]["bar"],
        "aux_indigo_line":   ramps["indigo"]["main"],
        "aux_dark_indigo":   ramps["indigo"]["dk"],
        "aux_lt_indigo":     ramps["indigo"]["ln"],
        "aux_bg_indigo":     ramps["indigo"]["lt"],
        "aux_sage":          ramps["sage"]["bar"],
        "aux_dark_sage":     ramps["sage"]["dk"],
        "aux_lt_sage":       ramps["sage"]["ln"],
        "aux_plum":          ramps["plum"]["bar"],
        "aux_dark_plum":     ramps["plum"]["dk"],
        "aux_lt_plum":       ramps["plum"]["ln"],
        "aux_cyan":          ramps["cyan"]["bar"],
        "aux_dark_cyan":     ramps["cyan"]["dk"],
        "aux_lt_cyan":       ramps["cyan"]["ln"],
        "aux_olive":         ramps["olive"]["bar"],
        "aux_dark_olive":    ramps["olive"]["dk"],
        "aux_lt_olive":      ramps["olive"]["ln"],
        "aux_bronze":        ramps["bronze"]["bar"],
        "aux_dark_bronze":   ramps["bronze"]["dk"],
        "aux_lt_bronze":     ramps["bronze"]["ln"],

        # Canvas Chrome (Exact Match to Draw.io!)
        "ink":               neutrals["ink"],
        "ink_sub":           neutrals["ink_sub"],
        "spine":             neutrals["stroke"],
        "grid":              neutrals["grid"],
        "rule":              neutrals["rule"],
        "white":             neutrals["white"],
    }
    # Also expose all 12 families directly by `<family>`, `<family>_lt`, `<family>_mid`, `<family>_ln`, `<family>_line`, `<family>_dk`
    for fam in COLOR_FAMILIES:
        exp_palette[fam] = ramps[fam]["bar"]
        exp_palette[f"{fam}_lt"] = ramps[fam]["lt"]
        exp_palette[f"{fam}_mid"] = ramps[fam]["mid"]
        exp_palette[f"{fam}_ln"] = ramps[fam]["ln"]
        exp_palette[f"{fam}_line"] = ramps[fam]["main"]
        exp_palette[f"{fam}_dk"] = ramps[fam]["dk"]

    # Semantic E&A aliases (O4 / O2 / O3 / O1 / Hybrid) using the exact same unified ramp
    ea_palette: Dict[str, str] = {
        "o4":       ramps["blue"]["bar"],
        "o4_line":  ramps["blue"]["main"],
        "o4_dark":  ramps["blue"]["dk"],
        "o4_mid":   ramps["blue"]["ln"],
        "o4_tint":  ramps["blue"]["mid"],
        "o4_bg":    ramps["blue"]["lt"],
        "o2":       ramps["teal"]["bar"],
        "o2_line":  ramps["teal"]["main"],
        "o2_dark":  ramps["teal"]["dk"],
        "o2_mid":   ramps["teal"]["ln"],
        "o2_tint":  ramps["teal"]["mid"],
        "o2_bg":    ramps["teal"]["lt"],
        "o3":       ramps["amber"]["main"],
        "o3_line":  ramps["amber"]["main"],
        "o3_dark":  ramps["amber"]["dk"],
        "o3_mid":   ramps["amber"]["bar"],
        "o3_tint":  ramps["amber"]["ln"],
        "o3_bg":    ramps["amber"]["lt"],
        "o1":       ramps["red"]["bar"],
        "o1_line":  ramps["red"]["main"],
        "o1_dark":  ramps["red"]["dk"],
        "o1_mid":   ramps["coral"]["bar"],
        "o1_tint":  ramps["red"]["ln"],
        "o1_bg":    ramps["red"]["lt"],
        "hyb":      ramps["indigo"]["bar"],
        "hyb_line": ramps["indigo"]["main"],
        "hyb_dark": ramps["indigo"]["dk"],
        "hyb_mid":  ramps["indigo"]["ln"],
        "hyb_tint": ramps["indigo"]["mid"],
        "hyb_bg":   ramps["indigo"]["lt"],
        "sage":     ramps["sage"]["bar"],
        "plum":     ramps["plum"]["bar"],
        "cyan":     ramps["cyan"]["bar"],
        "olive":    ramps["olive"]["bar"],
        "bronze":   ramps["bronze"]["bar"],
        "ink":      neutrals["ink"],
        "sec":      ramps["slate"]["main"],
        "muted":    ramps["slate"]["ln"],
        "spine":    neutrals["stroke"],
        "grid":     neutrals["grid"],
        "border":   neutrals["rule"],
        "panel_bg": neutrals["stone_lt"],
    }

    order: List[str] = list(spec["series_order"])  # type: ignore[arg-type]
    series_bars = [ramps[f]["bar"] for f in order]
    series_lines = [ramps[f]["main"] for f in order]

    return {
        "name": theme_name,
        "title": spec["title"],
        "subtitle": spec["subtitle"],
        "venues": spec["venues"],
        "neutrals": neutrals,
        "ramps": ramps,
        "drawio_palette": drawio_palette,
        "accent_themes": accent_themes,
        "exp_palette": exp_palette,
        "ea_palette": ea_palette,
        "series_order": order,
        "series_bars": series_bars,
        "series_lines": series_lines,
    }


THEMES: Dict[str, Dict[str, object]] = {nm: _compile_theme(nm) for nm in THEME_NAMES}

# ==============================================================================
# LIVE SHARED SINGLE-SOURCE DICTS (MUTATED IN-PLACE BY set_paper_theme!)
# ==============================================================================

_DEFAULT_THEME = os.environ.get("ACADEMIC_FIG_THEME", "morandi_sigmod")
if _DEFAULT_THEME not in THEMES:
    _DEFAULT_THEME = "morandi_sigmod"

_ACTIVE_THEME: str = _DEFAULT_THEME

PALETTE: Dict[str, str] = {}
ACCENT_THEMES: Dict[str, Dict[str, str]] = {}
EXP_PALETTE: Dict[str, str] = {}
EA_PALETTE: Dict[str, str] = {}
SERIES_CYCLE: List[str] = []
SERIES_LINE_CYCLE: List[str] = []


def set_paper_theme(theme_name: str = "morandi_sigmod") -> str:
    """
    Atomically switch the active whole-paper theme across Draw.io (`PALETTE`),
    all 57 SVG icons (`ACCENT_THEMES`), and Matplotlib plots (`EXP_PALETTE`,
    `EA_PALETTE`, `SERIES_CYCLE`, `SERIES_LINE_CYCLE`).
    """
    global _ACTIVE_THEME
    if theme_name not in THEMES:
        raise ValueError(f"Unknown theme '{theme_name}'. Available: {', '.join(THEME_NAMES)}")
    t = THEMES[theme_name]
    _ACTIVE_THEME = theme_name

    PALETTE.clear()
    PALETTE.update(t["drawio_palette"])  # type: ignore[arg-type]

    ACCENT_THEMES.clear()
    for k, v in t["accent_themes"].items():  # type: ignore[union-attr]
        ACCENT_THEMES[k] = dict(v)

    EXP_PALETTE.clear()
    EXP_PALETTE.update(t["exp_palette"])  # type: ignore[arg-type]

    EA_PALETTE.clear()
    EA_PALETTE.update(t["ea_palette"])  # type: ignore[arg-type]

    SERIES_CYCLE[:] = list(t["series_bars"])  # type: ignore[arg-type]
    SERIES_LINE_CYCLE[:] = list(t["series_lines"])  # type: ignore[arg-type]
    return theme_name


def get_active_theme() -> str:
    return _ACTIVE_THEME


def list_themes() -> List[Tuple[str, str, str, str]]:
    """Return [(name, title, subtitle, venues), ...] for all 6 curated whole-paper themes."""
    return [
        (nm, str(THEMES[nm]["title"]), str(THEMES[nm]["subtitle"]), str(THEMES[nm]["venues"]))
        for nm in THEME_NAMES
    ]


def get_series_cycle(n: int = 12, kind: str = "bar", theme_name: Optional[str] = None) -> List[str]:
    """Return `n` harmonious colors in order (`kind='bar'` or `'line'`) from the active/named theme."""
    t = THEMES[theme_name or _ACTIVE_THEME]
    pool: List[str] = list(t["series_bars"] if kind == "bar" else t["series_lines"])  # type: ignore[arg-type]
    return [pool[i % len(pool)] for i in range(n)]


# Precompute exact neutral hex set across all 6 curated themes + standard grays
_NEUTRAL_PALETTE_KEYS: Tuple[str, ...] = (
    "white", "stone_lt", "slate_lt", "slate_bg", "slate_mid", "slate_ln",
    "slate_bar", "slate", "slate_dk", "rule", "rule_dk", "stroke",
    "ink", "ink_sub", "ink_mut", "badge",
)

ALL_THEME_NEUTRAL_HEXES: frozenset = frozenset(
    {
        "#000000", "#FFFFFF", "#F8FAFC", "#F1F5F9", "#E2E8F0", "#CBD5E1",
        "#94A3B8", "#64748B", "#475569", "#334155", "#1E293B", "#2D3139",
        "#374151", "#4B5563", "#6B7280", "#9CA3AF", "#D1D5DB", "#E5E7EB",
        "#F3F4F6", "#F9FAFB", "#1F242B", "#4A525E", "#767F8C", "#9AA3AE",
        "#C6CCD4", "#DCE1E7", "#EEF1F5", "#F4F6F8", "#F7F7F5", "#D8DDE3",
        "#5F6875", "#3F4752",
    }
    | {
        str(THEMES[tn]["drawio_palette"][k]).upper()  # type: ignore[index]
        for tn in THEME_NAMES
        for k in _NEUTRAL_PALETTE_KEYS
        if k in THEMES[tn]["drawio_palette"]  # type: ignore[operator]
    }
)


def is_neutral_hex(hx: str) -> bool:
    """Return True if `#RRGGBB` is a pure/slate/stone neutral (not a chromatic hue family)."""
    if not hx or not isinstance(hx, str):
        return True
    s = hx.strip().upper()
    if s in ("NONE", "TRANSPARENT", "DEFAULT"):
        return True
    if not s.startswith("#") or len(s) != 7:
        return True
    if s in ALL_THEME_NEUTRAL_HEXES:
        return True
    try:
        r, g, b = _hex_rgb(s)
    except ValueError:
        return True
    chroma = max(r, g, b) - min(r, g, b)
    if chroma < 0.018:
        return True
    # Very dark/desaturated near-charcoal slate inks (e.g. #252B33)
    v = max(r, g, b)
    if v < 0.36 and chroma < 0.075:
        return True
    return False


def classify_hue_sector(hx: str) -> Optional[str]:
    """
    Map a chromatic `#RRGGBB` hex color to one of 6 unmistakable perceptual hue sectors:
      `red_coral`, `amber_gold`, `green_teal`, `blue_cyan`, `indigo_violet`, `plum_magenta`.
    Returns `None` for neutral white/gray/slate/stone/charcoal colors.
    """
    if is_neutral_hex(hx):
        return None
    h, _, _ = _hex_hsv(hx)
    deg = (h * 360.0) % 360.0
    if deg >= 335.0 or deg < 24.0:
        return "red_coral"
    if deg < 65.0:
        return "amber_gold"
    if deg < 180.0:
        return "green_teal"
    if deg < 232.0:
        return "blue_cyan"
    if deg < 280.0:
        return "indigo_violet"
    return "plum_magenta"


def get_figure_palette(
    preset: str = "steel_coral",
    theme_name: Optional[str] = None,
) -> Dict[str, str]:
    """
    Return a strict 1-Hue or 2-Hue Draw.io diagram palette locked to the active (or named)
    whole-paper theme, guaranteeing `hue_clutter_warning == False` (`<= 2` hue sectors):
      - Neutrals (~75–85% of canvas): white, stone_lt, slate_lt, slate_bg, slate_mid,
        slate_ln, slate_bar, slate, slate_dk, rule, rule_dk, stroke, ink, ink_sub, ink_mut, badge
      - Primary Hue tonal ladder: pri_lt, pri_mid, pri_ln, pri_bar, pri, pri_dk (+ pri_name)
      - Accent Hue tonal ladder : acc_lt, acc_mid, acc_ln, acc_bar, acc, acc_dk (+ acc_name)
        (For 1-Hue presets `mono_blue`/`mono_teal`, `acc_*` aliases neutral `slate_*`!)
      - Alert / Bottleneck ladder: alt_lt, alt_mid, alt_ln, alt_bar, alt, alt_dk (+ alt_name)
        (Shares the SAME hue sector as `acc` — e.g. `red` + `coral` both sit in `red_coral`!)
    """
    if preset not in FIGURE_PALETTE_PRESETS:
        raise ValueError(
            f"Unknown figure preset '{preset}'. Available: {', '.join(FIGURE_PALETTE_PRESETS.keys())}"
        )
    spec = FIGURE_PALETTE_PRESETS[preset]
    t = THEMES[theme_name or _ACTIVE_THEME]
    dp: Dict[str, str] = t["drawio_palette"]  # type: ignore[assignment]
    pri = str(spec["primary"])
    acc = str(spec["accent"]) if spec["accent"] else "slate"
    alt = str(spec["alert"]) if spec["alert"] else acc

    out: Dict[str, str] = {k: dp[k] for k in _NEUTRAL_PALETTE_KEYS if k in dp}
    out["theme"] = theme_name or _ACTIVE_THEME
    out["preset"] = preset
    out["pri_name"] = pri
    out["acc_name"] = acc
    out["alt_name"] = alt
    for role_pfx, fam in (("pri", pri), ("acc", acc), ("alt", alt)):
        for suf in ("_lt", "_mid", "_ln", "_bar", "", "_dk"):
            out[f"{role_pfx}{suf}"] = dp[f"{fam}{suf}"]
    return out


def list_figure_presets() -> List[Tuple[str, str, str, str]]:
    """Return [(preset_name, title, hue_pair, use), ...] for all v12 strict 1–2 Hue diagram presets."""
    rows: List[Tuple[str, str, str, str]] = []
    for nm, sp in FIGURE_PALETTE_PRESETS.items():
        pair = f"{sp['primary']} + {sp['accent']}" if sp["accent"] else f"{sp['primary']} only (1-Hue)"
        rows.append((nm, str(sp["title"]), pair, str(sp["use"])))
    return rows


# Initialize live dicts immediately on import
set_paper_theme(_DEFAULT_THEME)


# ==============================================================================
# WHOLE-PAPER CROSS-FIGURE HARMONY AUDITOR (DRAW.IO + MATPLOTLIB PDFs)
# ==============================================================================

def audit_paper_color_harmony(
    pdf_paths: Sequence[Path],
    theme_name: Optional[str] = None,
) -> Dict[str, object]:
    """
    Inspect all compiled figure PDFs (both Draw.io architecture diagrams and Matplotlib
    evaluation plots) in a paper to verify whole-paper color harmony:
      - Zero harsh neon fills (HSV sat > 0.65 on non-tiny filled shapes)
      - Gentle saturation ceiling across plots (median plot sat <= 0.54)
      - Small perceptual distance to the active theme's 12-family palette
    """
    import fitz  # lazy import so pure palette users don't require PyMuPDF

    t = THEMES[theme_name or _ACTIVE_THEME]
    theme_rgbs = [_hex_rgb(hx) for hx in t["drawio_palette"].values() if isinstance(hx, str) and hx.startswith("#")]  # type: ignore[union-attr]

    def min_rgb_dist(rgb: Tuple[float, float, float]) -> float:
        return min(
            ((rgb[0] - tr[0]) ** 2 + (rgb[1] - tr[1]) ** 2 + (rgb[2] - tr[2]) ** 2) ** 0.5
            for tr in theme_rgbs
        )

    per_fig = []
    all_sats = []
    neon_outliers = []
    for p in pdf_paths:
        p = Path(p)
        doc = fitz.open(str(p))
        sats = []
        sectors = set()
        matched = 0
        total_chrom = 0
        for page in doc:
            for d in page.get_drawings():
                r = d["rect"]
                area = r.width * r.height
                if area < 16.0:
                    continue
                fc = d.get("fill")
                if not fc or len(fc) != 3:
                    continue
                h, s, v = colorsys.rgb_to_hsv(fc[0], fc[1], fc[2])
                if s < 0.06 or v < 0.12 or (v > 0.96 and s < 0.08):
                    continue
                hx_fill = f"#{round(fc[0]*255):02X}{round(fc[1]*255):02X}{round(fc[2]*255):02X}"
                sec = classify_hue_sector(hx_fill)
                if sec:
                    sectors.add(sec)
                total_chrom += 1
                sats.append(s)
                if min_rgb_dist(fc) <= 0.14:
                    matched += 1
                if s > 0.65 and area >= 36.0:
                    neon_outliers.append((p.name, hx_fill, round(s, 2)))
        doc.close()
        med_s = round(statistics.median(sats), 3) if sats else 0.0
        max_s = round(max(sats), 3) if sats else 0.0
        adh = round(matched / total_chrom * 100.0, 1) if total_chrom else 100.0
        if sats:
            all_sats.append(med_s)
        per_fig.append({
            "file": p.name, "chromatic_fills": total_chrom,
            "med_sat": med_s, "max_sat": max_s, "theme_match_pct": adh,
            "hue_sectors": sorted(sectors),
            "distinct_hue_sectors": len(sectors),
        })

    sat_span = round(max(all_sats) - min(all_sats), 3) if len(all_sats) >= 2 else 0.0
    return {
        "theme": theme_name or _ACTIVE_THEME,
        "figures_checked": len(per_fig),
        "cross_figure_sat_span": sat_span,
        "neon_outliers": neon_outliers[:12],
        "contrast_shock_warning": sat_span > 0.44 or len(neon_outliers) > 0,
        "per_figure": per_fig,
    }


# ==============================================================================
# v17 「雅」 CRAMERI SCIENTIFIC COLORMAPS, CVD SIMULATOR & LUMINANCE AUDITOR
# + 「达」 ROUGIER MEDIUM-ADAPTIVE PROFILES (Paper vs. Talk vs. Poster vs. Mobile)
# ==============================================================================

SCIENTIFIC_COLORMAPS: Dict[str, Dict[str, Any]] = {
    # ---- Sequential (CIE L* strictly monotonic, 100% print-grayscale & CVD safe) ----
    "batlow": {
        "name": "batlow",
        "kind": "sequential",
        "cvd_safe": True,
        "grayscale_monotonic": True,
        "pivot": None,
        "description": "Crameri flagship universal scientific sequential map (deep navy -> teal -> olive-gold -> soft rose-cream).",
        "stops": [
            "#011959", "#0B275C", "#11345F", "#124262", "#1C4F62", "#255C61",
            "#2B6A5F", "#3D7559", "#527E50", "#648846", "#7C9040", "#9C9643",
            "#BB9B46", "#D8A151", "#EBB27B", "#FAC7A9", "#FDE9E4",
        ],
    },
    "lipari": {
        "name": "lipari",
        "kind": "sequential",
        "cvd_safe": True,
        "grayscale_monotonic": True,
        "pivot": None,
        "description": "Crameri warm sequential map for feature attribution, Grad-CAM & SAE activation intensity.",
        "stops": [
            "#031326", "#0A1E36", "#122846", "#1B3357", "#2A3D63", "#3F466A",
            "#525071", "#635979", "#7B6077", "#926773", "#A96D6F", "#BE756C",
            "#CF8970", "#E19D74", "#F0B381", "#F9D2AD", "#FDF1DA",
        ],
    },
    "navia": {
        "name": "navia",
        "kind": "sequential",
        "cvd_safe": True,
        "grayscale_monotonic": True,
        "pivot": None,
        "description": "Crameri oceanic-jade sequential map for cortical functional alignment & spatial probability density.",
        "stops": [
            "#031326", "#061F37", "#0A2B48", "#0E375B", "#12446E", "#185079",
            "#1D5D84", "#216A8F", "#26779A", "#37859B", "#44939B", "#4FA19C",
            "#59B09C", "#83C4A4", "#A8D8AD", "#CEEAC7", "#F5FBEF",
        ],
    },
    "lajolla": {
        "name": "lajolla",
        "kind": "sequential",
        "cvd_safe": True,
        "grayscale_monotonic": True,
        "pivot": None,
        "description": "Crameri light-to-dark ochre-terracotta sequential map anchored on pale cream for white paper backgrounds.",
        "stops": [
            "#FCF8E8", "#FBEFCC", "#F9E6B0", "#F6DE94", "#F2CD7F", "#EEBA6B",
            "#E9A759", "#E29549", "#D68143", "#CB6E3D", "#BF5A37", "#AB4932",
            "#923B2E", "#7A2D29", "#5D2122", "#3A1819", "#1A0C0F",
        ],
    },
    "oslo": {
        "name": "oslo",
        "kind": "sequential",
        "cvd_safe": True,
        "grayscale_monotonic": True,
        "pivot": None,
        "description": "Crameri crisp fjord-blue monochromatic sequential map with ultra-wide CIE L* dynamic range.",
        "stops": [
            "#03060C", "#0E131F", "#111C30", "#122442", "#112D55", "#173965",
            "#1E4576", "#245187", "#2B5E98", "#406DA4", "#527DB1", "#638DBD",
            "#749ECA", "#96B5D7", "#B6CCE5", "#D7E3F1", "#F7FAFD",
        ],
    },

    # ---- Diverging (strict neutral pivot at t = 0.5, symmetric CIE L* arms, CVD-safe) ----
    "vik": {
        "name": "vik",
        "kind": "diverging",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": 0.5,
        "description": "Crameri flagship light-centered blue <-> ivory <-> rust-ochre diverging map for zero-centered correlations & RSA matrices.",
        "stops": [
            "#121E6A", "#25377E", "#335193", "#416CA8", "#4D87BE", "#78A0CA",
            "#A2B9D3", "#C9D2DD", "#EFECE6", "#E9CBB9", "#DFAB8D", "#D28C62",
            "#C16E3D", "#A5542C", "#8A3B1C", "#70230D", "#540A00",
        ],
    },
    "roma": {
        "name": "roma",
        "kind": "diverging",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": 0.5,
        "description": "Crameri CVD-safe earth-ochre <-> cream <-> cerulean diverging replacement for spectral/RdYlBu maps.",
        "stops": [
            "#6A1200", "#822D08", "#984817", "#AE6226", "#C37C36", "#D3985C",
            "#E0B586", "#EBD2B1", "#F3F1DE", "#CAD9D2", "#A0C3C7", "#74ADBC",
            "#4696B1", "#3E7AA7", "#335F9C", "#234592", "#022B87",
        ],
    },
    "broc": {
        "name": "broc",
        "kind": "diverging",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": 0.5,
        "description": "Crameri editorial Prussian-blue <-> stone <-> olive-moss diverging map for difference/ablation matrices.",
        "stops": [
            "#202A5C", "#344072", "#47588A", "#5B70A2", "#6F89BA", "#8FA2C8",
            "#B0BCD5", "#D1D6E1", "#F2F2EE", "#D7D7C2", "#BDBE97", "#A2A66F",
            "#888E4A", "#6F7538", "#575E26", "#404716", "#2B3103",
        ],
    },
    "berlin": {
        "name": "berlin",
        "kind": "diverging",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": 0.5,
        "description": "Crameri dark-centered sky-blue <-> charcoal <-> coral-peach symmetric V-profile diverging map.",
        "stops": [
            "#9EB7FD", "#83A0E9", "#6B8AD2", "#5275BB", "#3860A4", "#314C80",
            "#2B385A", "#222637", "#141215", "#37211F", "#592D26", "#7C382E",
            "#9E4638", "#B45C4E", "#CB7366", "#E28A7F", "#F9A298",
        ],
    },

    # ---- Cyclic (exact seamless endpoint wrap stops[0] == stops[-1], periodic L*) ----
    "romao": {
        "name": "romao",
        "kind": "cyclic",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": None,
        "description": "Crameri seamless cyclic phase/orientation colormap wrapping smoothly across [0, 2pi].",
        "stops": [
            "#3C2967", "#424279", "#455B8C", "#45759E", "#418FB1", "#71A4B5",
            "#96BAB9", "#B9D1BC", "#DDEAC1", "#D8CA9D", "#D3AD7C", "#CB905D",
            "#C0733E", "#A25F4B", "#844B56", "#63395F", "#3C2967",
        ],
    },

    # ---- Categorical (staggered-luminance CVD-universal qualitative palettes) ----
    "okabe_ito": {
        "name": "okabe_ito",
        "kind": "categorical",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": None,
        "description": "Okabe & Ito (2008) 8-class CVD-universal qualitative palette for discrete clusters, experts & methods.",
        "stops": [
            "#0072B2", "#D55E00", "#009E73", "#CC79A7",
            "#E69F00", "#56B4E9", "#F0E442", "#2B3038",
        ],
    },
    "brewer_qual_calm": {
        "name": "brewer_qual_calm",
        "kind": "categorical",
        "cvd_safe": True,
        "grayscale_monotonic": False,
        "pivot": None,
        "description": "Muted 8-class editorial qualitative palette with staggered CIE L* and full CVD distinguishability.",
        "stops": [
            "#235789", "#D97941", "#1B7F6B", "#E8C56B",
            "#B56595", "#7BB6D9", "#8E3524", "#232830",
        ],
    },
}

# Expose `"colors"` alias alongside `"stops"` on every entry for ergonomic access
for _cm_spec in SCIENTIFIC_COLORMAPS.values():
    _cm_spec["colors"] = list(_cm_spec["stops"])

# Built-in reference stops for notorious non-uniform colormaps so pure-Python CVD/luminance audits
# can evaluate `"jet"`, `"rainbow"`, and `"RdYlGn"` even without importing Matplotlib!
_LEGACY_REFERENCE_STOPS: Dict[str, List[str]] = {
    "jet": [
        "#000080", "#0000C8", "#0019FF", "#0069FF", "#00B9FF", "#16FFE1",
        "#5AFF9D", "#9DFF5A", "#E1FF16", "#FFC400", "#FF7800", "#FF2C00",
        "#DF0000", "#980000", "#800000",
    ],
    "rainbow": [
        "#8000FF", "#4062FA", "#00B5EB", "#20E9CF", "#60FCA9", "#A0FA7A",
        "#E0DE44", "#FFAC28", "#FF6214", "#FF0000",
    ],
    "rdylgn": [
        "#A50026", "#D73027", "#F46D43", "#FDAE61", "#FEE08B", "#FFFFBF",
        "#D9EF8B", "#A6D96A", "#66BD63", "#1A9850", "#006837",
    ],
}


def _resolve_scientific_stops(name: str, reverse: bool = False) -> Tuple[str, Dict[str, Any], List[str]]:
    raw_key = name.strip()
    is_rev = bool(reverse)
    base_key = raw_key
    if base_key not in SCIENTIFIC_COLORMAPS and base_key.endswith("_r") and base_key[:-2] in SCIENTIFIC_COLORMAPS:
        base_key = base_key[:-2]
        is_rev = not is_rev
    if base_key not in SCIENTIFIC_COLORMAPS:
        raise ValueError(
            f"Unknown scientific colormap '{name}'. Available: {', '.join(SCIENTIFIC_COLORMAPS.keys())} (plus '*_r' reversed variants)."
        )
    spec = SCIENTIFIC_COLORMAPS[base_key]
    stops = list(reversed(spec["stops"])) if is_rev else list(spec["stops"])
    out_name = f"{base_key}_r" if is_rev else base_key
    return out_name, spec, stops


def sample_scientific_cmap(name: str, t: float) -> str:
    """
    Interpolate `#RRGGBB` at `t in [0.0, 1.0]` from a `SCIENTIFIC_COLORMAPS` entry
    (supports `*_r` reversed names) with ZERO Matplotlib dependency so `drawio_toolkit.py`
    and SVG builders can sample stepped colorbar cells directly.
    """
    _, spec, stops = _resolve_scientific_stops(name)
    tc = max(0.0, min(1.0, float(t)))
    n = len(stops)
    if n == 1:
        return stops[0]
    if spec["kind"] == "categorical":
        idx = min(n - 1, int(tc * n))
        return stops[idx]
    pos = tc * (n - 1)
    i = min(n - 2, int(pos))
    frac = pos - i
    r0, g0, b0 = _hex_rgb(stops[i])
    r1, g1, b1 = _hex_rgb(stops[i + 1])
    r = r0 + frac * (r1 - r0)
    g = g0 + frac * (g1 - g0)
    b = b0 + frac * (b1 - b0)
    return f"#{round(r * 255):02X}{round(g * 255):02X}{round(b * 255):02X}"


def get_scientific_cmap(name: str, n_bins: int = 256, reverse: bool = False):
    """
    Return a Matplotlib `Colormap` (`LinearSegmentedColormap` for sequential/diverging/cyclic,
    `ListedColormap` for categorical) for any colormap in `SCIENTIFIC_COLORMAPS` (or `*_r`).
    """
    import matplotlib.colors as mcolors

    cmap_name, spec, stops = _resolve_scientific_stops(name, reverse=reverse)
    if spec["kind"] == "categorical":
        return mcolors.ListedColormap(stops, name=cmap_name)
    return mcolors.LinearSegmentedColormap.from_list(cmap_name, stops, N=int(n_bins))


def recommend_colormap(
    data_kind: str = "sequential",
    has_zero_pivot: bool = False,
    cyclic: bool = False,
    n_categories: int = 0,
    print_grayscale_safe: bool = True,
) -> str:
    """
    Implement the Crameri / `s-ink.org` scientific colormap decision flowchart:
      1. Cyclic / phase / angular data (`cyclic=True` or `data_kind='cyclic'`) -> `'romao'`
      2. Unordered discrete categories (`n_categories > 0` or `data_kind='categorical'`)
         -> `'okabe_ito'` (or `'brewer_qual_calm'` when > 8 or calm editorial requested)
      3. Zero-centered / signed diverging data (`has_zero_pivot=True` or `data_kind='diverging'`)
         -> `'vik'` (default), `'berlin'` (dark background), `'broc'` (earth/ablation), `'roma'`
      4. Ordered sequential magnitude (`data_kind='sequential'`)
         -> `'batlow'` (universal scientific default), `'lipari'` (attribution/activation),
            `'navia'` (cortical/spatial density), `'lajolla'` (light-bg warm), `'oslo'` (monochrome)
    """
    dk = (data_kind or "sequential").strip().lower()
    if cyclic or dk in ("cyclic", "periodic", "phase", "angular", "orientation"):
        return "romao"
    if n_categories > 0 or dk in ("categorical", "qualitative", "discrete", "nominal", "classes", "categorical_calm"):
        if "calm" in dk or n_categories > 8:
            return "brewer_qual_calm"
        return "okabe_ito"
    if has_zero_pivot or dk in ("diverging", "signed", "correlation", "rsa", "difference", "residual", "anomaly"):
        if "dark" in dk:
            return "berlin"
        if "earth" in dk or "ablation" in dk or "broc" in dk:
            return "broc"
        if "spectral" in dk or not print_grayscale_safe:
            return "roma"
        return "vik"
    if any(k in dk for k in ("attribution", "gradcam", "heatmap", "activation", "warm")):
        return "lipari"
    if any(k in dk for k in ("cortical", "brain", "spatial", "cool", "ocean")):
        return "navia"
    if any(k in dk for k in ("light_bg", "paper_warm", "sand")):
        return "lajolla"
    if any(k in dk for k in ("mono", "dark", "grayscale")):
        return "oslo"
    return "batlow"


# Exact IEC 61966-2-1 sRGB <-> Linear RGB & Machado et al. (2009, IEEE TVCG) severity=1.0 dichromacy matrices
_MACHADO_CVD_MATRICES: Dict[str, Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]] = {
    "protanopia": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281,  0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "deuteranopia": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501,  0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "tritanopia": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809,  0.147602),
        (0.004733,  0.691367,  0.303900),
    ),
}


def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(c: float) -> float:
    cc = max(0.0, min(1.0, c))
    return 12.92 * cc if cc <= 0.0031308 else 1.055 * (cc ** (1.0 / 2.4)) - 0.055


def _rgb_to_cie_lab(r: float, g: float, b: float) -> Tuple[float, float, float]:
    """Convert sRGB in [0, 1]^3 to CIE 1976 L*a*b* (D65 reference white)."""
    rl, gl, bl = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    x = (0.4124564 * rl + 0.3575761 * gl + 0.1804375 * bl) / 0.95047
    y = (0.2126729 * rl + 0.7151522 * gl + 0.0721750 * bl) / 1.00000
    z = (0.0193339 * rl + 0.1191920 * gl + 0.9503041 * bl) / 1.08883

    def _f(val: float) -> float:
        return val ** (1.0 / 3.0) if val > 0.008856 else (7.787 * val + 16.0 / 116.0)

    fx, fy, fz = _f(x), _f(y), _f(z)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def simulate_cvd_hex(hex_color: str, deficiency: str = "deuteranopia") -> str:
    """
    Simulate Color-Vision Deficiency or luminance grayscale on `#RRGGBB` via exact
    sRGB -> linear RGB -> Machado et al. (2009) LMS projection -> sRGB.

    Supported `deficiency`: `'deuteranopia'`, `'protanopia'`, `'tritanopia'`, `'grayscale'`
    (plus `'normal'` / `'none'`).
    """
    r, g, b = _hex_rgb(hex_color)
    mode = (deficiency or "deuteranopia").strip().lower()
    alias_map = {
        "deutan": "deuteranopia",
        "protan": "protanopia",
        "tritan": "tritanopia",
        "gray": "grayscale",
        "grey": "grayscale",
        "greyscale": "grayscale",
        "luminance": "grayscale",
    }
    mode = alias_map.get(mode, mode)
    if mode in ("normal", "none"):
        return f"#{round(r * 255):02X}{round(g * 255):02X}{round(b * 255):02X}"

    rl, gl, bl = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    if mode == "grayscale":
        y = 0.2126729 * rl + 0.7151522 * gl + 0.0721750 * bl
        gs = _linear_to_srgb(y)
        b8 = round(gs * 255)
        return f"#{b8:02X}{b8:02X}{b8:02X}"

    if mode not in _MACHADO_CVD_MATRICES:
        raise ValueError(
            f"Unsupported CVD deficiency '{deficiency}'. Choose from: deuteranopia, protanopia, tritanopia, grayscale."
        )
    mat = _MACHADO_CVD_MATRICES[mode]
    nr = _linear_to_srgb(mat[0][0] * rl + mat[0][1] * gl + mat[0][2] * bl)
    ng = _linear_to_srgb(mat[1][0] * rl + mat[1][1] * gl + mat[1][2] * bl)
    nb = _linear_to_srgb(mat[2][0] * rl + mat[2][1] * gl + mat[2][2] * bl)
    return f"#{round(nr * 255):02X}{round(ng * 255):02X}{round(nb * 255):02X}"


def _extract_hex_samples(colors_or_cmap: Any, kind: str, n_continuous: int = 65) -> List[str]:
    """Normalize colormap name, Matplotlib Colormap, or color sequence into `#RRGGBB` samples."""
    if isinstance(colors_or_cmap, str):
        nm = colors_or_cmap.strip()
        base = nm[:-2] if (nm.endswith("_r") and nm[:-2] in SCIENTIFIC_COLORMAPS) else nm
        if base in SCIENTIFIC_COLORMAPS:
            spec = SCIENTIFIC_COLORMAPS[base]
            if kind == "categorical" or spec["kind"] == "categorical":
                _, _, st = _resolve_scientific_stops(nm)
                return st
            return [sample_scientific_cmap(nm, i / float(n_continuous - 1)) for i in range(n_continuous)]
        low = nm.lower()
        rev = low.endswith("_r")
        low_base = low[:-2] if rev else low
        if low_base in _LEGACY_REFERENCE_STOPS:
            st = list(reversed(_LEGACY_REFERENCE_STOPS[low_base])) if rev else list(_LEGACY_REFERENCE_STOPS[low_base])
            return _extract_hex_samples(st, kind=kind, n_continuous=n_continuous)
        import matplotlib.pyplot as plt
        cmap_obj = plt.get_cmap(nm)
        return _extract_hex_samples(cmap_obj, kind=kind, n_continuous=n_continuous)

    if callable(colors_or_cmap):
        if kind == "categorical" and hasattr(colors_or_cmap, "colors") and len(getattr(colors_or_cmap, "colors")) <= 24:
            raw_cols = getattr(colors_or_cmap, "colors")
            return [
                c if isinstance(c, str) else f"#{round(c[0]*255):02X}{round(c[1]*255):02X}{round(c[2]*255):02X}"
                for c in raw_cols
            ]
        pts = [colors_or_cmap(i / float(n_continuous - 1)) for i in range(n_continuous)]
        return [f"#{round(c[0]*255):02X}{round(c[1]*255):02X}{round(c[2]*255):02X}" for c in pts]

    seq = list(colors_or_cmap)
    if not seq:
        raise ValueError("colors_or_cmap cannot be empty.")
    hex_seq: List[str] = []
    for item in seq:
        if isinstance(item, str):
            hex_seq.append(item.strip().upper())
        else:
            hex_seq.append(f"#{round(item[0]*255):02X}{round(item[1]*255):02X}{round(item[2]*255):02X}")
    if kind == "categorical":
        return hex_seq
    if len(hex_seq) == n_continuous:
        return hex_seq
    # Piecewise-linear resample to `n_continuous` points
    out: List[str] = []
    m = len(hex_seq)
    if m == 1:
        return hex_seq * n_continuous
    for i in range(n_continuous):
        pos = (i / float(n_continuous - 1)) * (m - 1)
        idx = min(m - 2, int(pos))
        frac = pos - idx
        r0, g0, b0 = _hex_rgb(hex_seq[idx])
        r1, g1, b1 = _hex_rgb(hex_seq[idx + 1])
        out.append(
            f"#{round((r0 + frac*(r1-r0))*255):02X}{round((g0 + frac*(g1-g0))*255):02X}{round((b0 + frac*(b1-b0))*255):02X}"
        )
    return out


def audit_colormap_cvd_and_luminance(
    colors_or_cmap: Any,
    kind: str = "sequential",
) -> Dict[str, Any]:
    """
    Audit a colormap or discrete palette for Crameri (Nature Comms 2020) perceptual uniformity,
    CIE L* grayscale monotonicity / diverging V-symmetry, gradient cliffs (vs. jet/rainbow),
    and Machado CVD pairwise distinguishability across Deuteranopia, Protanopia & Tritanopia.
    """
    k = (kind or "sequential").strip().lower()
    if k == "auto" and isinstance(colors_or_cmap, str):
        base = colors_or_cmap[:-2] if colors_or_cmap.endswith("_r") else colors_or_cmap
        k = str(SCIENTIFIC_COLORMAPS.get(base, {}).get("kind", "sequential"))

    n_samples = 65
    samples = _extract_hex_samples(colors_or_cmap, kind=k, n_continuous=n_samples)
    labs = [_rgb_to_cie_lab(*_hex_rgb(hx)) for hx in samples]
    l_stars = [lab[0] for lab in labs]

    l_min = min(l_stars)
    l_max = max(l_stars)
    l_span = l_max - l_min
    mid_idx = len(l_stars) // 2
    l_mid = l_stars[mid_idx]

    # Step-to-step CIE76 perceptual gradient speed
    step_des = [math.dist(labs[i], labs[i + 1]) for i in range(len(labs) - 1)] if len(labs) > 1 else [0.0]
    mean_de = statistics.mean(step_des) if step_des else 0.0
    med_de = statistics.median(step_des) if step_des else 0.0
    std_de = statistics.pstdev(step_des) if len(step_des) > 1 else 0.0
    gradient_cv = (std_de / mean_de) if mean_de > 1e-6 else 0.0
    gradient_max_over_median = (max(step_des) / med_de) if med_de > 1e-6 else 0.0

    # Luminance monotonicity check
    dls = [l_stars[i + 1] - l_stars[i] for i in range(len(l_stars) - 1)]
    non_dec = all(dl >= -0.75 for dl in dls)
    non_inc = all(dl <= 0.75 for dl in dls)
    # Cumulative reversal against dominant direction
    inc_rev = max([0.0] + [-dl for dl in dls])
    dec_rev = max([0.0] + [dl for dl in dls])
    max_reversal = min(inc_rev, dec_rev)
    luminance_monotonic = (non_dec or non_inc) and (l_span >= 42.0 if k == "sequential" else True)

    # Diverging symmetric V / Lambda profile check around pivot t = 0.5
    left_dls = [l_stars[i + 1] - l_stars[i] for i in range(mid_idx)]
    right_dls = [l_stars[i + 1] - l_stars[i] for i in range(mid_idx, len(l_stars) - 1)]
    lambda_arms = all(dl >= -0.85 for dl in left_dls) and all(dl <= 0.85 for dl in right_dls)
    v_arms = all(dl <= 0.85 for dl in left_dls) and all(dl >= -0.85 for dl in right_dls)
    arm_sym_diffs = [abs(l_stars[i] - l_stars[len(l_stars) - 1 - i]) for i in range(mid_idx)]
    arm_symmetry_mae = statistics.mean(arm_sym_diffs) if arm_sym_diffs else 0.0
    pivot_chroma = math.hypot(labs[mid_idx][1], labs[mid_idx][2])
    arm_span = abs(l_mid - 0.5 * (l_stars[0] + l_stars[-1]))
    symmetric_v_profile = (
        (lambda_arms or v_arms)
        and arm_symmetry_mae <= 6.0
        and arm_span >= 35.0
        and pivot_chroma <= 18.0
    )

    gradient_cliff_warning = False
    if k in ("sequential", "diverging", "cyclic"):
        gradient_cliff_warning = (gradient_max_over_median > 2.45) or (gradient_cv > 0.52)

    # CVD & Grayscale pairwise distinguishability
    deficiencies = ("deuteranopia", "protanopia", "tritanopia", "grayscale")
    per_def_min: Dict[str, float] = {}
    for defn in deficiencies:
        if k == "categorical":
            sim_labs = [_rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(c, defn))) for c in samples]
            if defn == "grayscale":
                per_def_min[defn] = round(
                    min(abs(sim_labs[i][0] - sim_labs[j][0]) for i in range(len(sim_labs)) for j in range(i + 1, len(sim_labs))),
                    2,
                )
            else:
                per_def_min[defn] = round(
                    min(math.dist(sim_labs[i], sim_labs[j]) for i in range(len(sim_labs)) for j in range(i + 1, len(sim_labs))),
                    2,
                )
        elif k == "diverging":
            # Opposite-sign symmetric positions (t vs 1-t) share identical luminance, so red-green maps fail CVD!
            probe_idx = [0, 8, 16, 22]  # t in {0.0, 0.125, 0.25, 0.344}
            if defn == "grayscale":
                # In grayscale, each half-arm must be distinct along its monotonic ramp
                arm_pts = [_rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[idx], defn))) for idx in (0, 11, 22, 32)]
                per_def_min[defn] = round(
                    min(math.dist(arm_pts[i], arm_pts[i + 1]) for i in range(len(arm_pts) - 1)),
                    2,
                )
            else:
                per_def_min[defn] = round(
                    min(
                        math.dist(
                            _rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[idx], defn))),
                            _rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[len(samples) - 1 - idx], defn))),
                        )
                        for idx in probe_idx
                    ),
                    2,
                )
        elif k == "cyclic":
            # Opposite phases (t vs t + 0.5) must remain distinguishable under CVD
            half = (len(samples) - 1) // 2
            probe_idx = [0, 8, 16, 24]
            if defn == "grayscale":
                per_def_min[defn] = round(l_span, 2)
            else:
                per_def_min[defn] = round(
                    min(
                        math.dist(
                            _rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[idx], defn))),
                            _rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[(idx + half) % (len(samples) - 1)], defn))),
                        )
                        for idx in probe_idx
                    ),
                    2,
                )
        else:
            # Sequential: all sample pairs separated by >= 18.75% of data range (12 of 64 steps) must never collapse!
            stride = 4
            grid_idx = list(range(0, len(samples), stride))
            sim_labs = [_rgb_to_cie_lab(*_hex_rgb(simulate_cvd_hex(samples[idx], defn))) for idx in grid_idx]
            per_def_min[defn] = round(
                min(
                    math.dist(sim_labs[i], sim_labs[j])
                    for i in range(len(sim_labs))
                    for j in range(i + 3, len(sim_labs))
                ),
                2,
            )

    min_cvd_delta = min(per_def_min["deuteranopia"], per_def_min["protanopia"], per_def_min["tritanopia"])

    warnings: List[str] = []
    if k == "sequential":
        if not luminance_monotonic:
            warnings.append(f"non_monotonic_luminance(max_step_reversal={max_reversal:.2f},span={l_span:.1f})")
        if per_def_min["grayscale"] < 8.0:
            warnings.append(f"grayscale_ambiguity(min_gray_delta={per_def_min['grayscale']:.2f}<8.0)")
        if gradient_cliff_warning:
            warnings.append(f"gradient_cliff_distortion(max_over_med={gradient_max_over_median:.2f},cv={gradient_cv:.2f})")
        if min_cvd_delta < 10.0:
            warnings.append(f"cvd_indistinguishable(min_cvd_delta={min_cvd_delta:.2f}<10.0)")
    elif k == "diverging":
        if not symmetric_v_profile:
            warnings.append(
                f"asymmetric_or_non_neutral_diverging(sym_mae={arm_symmetry_mae:.2f},pivot_chroma={pivot_chroma:.2f},arm_span={arm_span:.1f})"
            )
        if gradient_cliff_warning:
            warnings.append(f"gradient_cliff_distortion(max_over_med={gradient_max_over_median:.2f},cv={gradient_cv:.2f})")
        if min_cvd_delta < 14.0:
            warnings.append(f"cvd_opposite_arm_collapse(min_cvd_delta={min_cvd_delta:.2f}<14.0)")
    elif k == "cyclic":
        wrap_delta = math.dist(labs[0], labs[-1])
        if wrap_delta > 3.5:
            warnings.append(f"cyclic_endpoint_seam(wrap_delta={wrap_delta:.2f}>3.5)")
        if gradient_cliff_warning:
            warnings.append(f"gradient_cliff_distortion(max_over_med={gradient_max_over_median:.2f},cv={gradient_cv:.2f})")
        if min_cvd_delta < 14.0:
            warnings.append(f"cvd_phase_collapse(min_cvd_delta={min_cvd_delta:.2f}<14.0)")
    elif k == "categorical":
        if min_cvd_delta < 12.0:
            warnings.append(f"cvd_category_collision(min_cvd_delta={min_cvd_delta:.2f}<12.0)")
    else:
        raise ValueError(f"Unknown colormap kind '{kind}'. Expected sequential, diverging, cyclic, or categorical.")

    return {
        "passed": len(warnings) == 0,
        "kind": k,
        "n_samples": len(samples),
        "luminance_monotonic": luminance_monotonic,
        "symmetric_v_profile": symmetric_v_profile,
        "diverging_center": ("light" if l_mid > 0.5 * (l_stars[0] + l_stars[-1]) else "dark") if k == "diverging" else None,
        "arm_symmetry_mae": round(arm_symmetry_mae, 2),
        "pivot_chroma": round(pivot_chroma, 2),
        "gradient_cliff_warning": gradient_cliff_warning,
        "gradient_cv": round(gradient_cv, 3),
        "gradient_max_over_median": round(gradient_max_over_median, 3),
        "min_cvd_delta": round(min_cvd_delta, 2),
        "per_deficiency_min_delta": per_def_min,
        "l_star_min": round(l_min, 2),
        "l_star_max": round(l_max, 2),
        "l_star_span": round(l_span, 2),
        "l_star_midpoint": round(l_mid, 2),
        "l_star_profile": [round(v, 2) for v in l_stars],
        "warnings": warnings,
    }


_MEDIUM_PROFILES: Dict[str, Dict[str, Any]] = {
    "paper": {
        "medium": "paper",
        "font_scale": 1.00,
        "stroke_scale": 1.00,
        "marker_scale": 1.00,
        "spine_lw": 0.78,
        "grid_alpha": 0.80,
        "min_pt": 5.8,
        "target_body_pt": 7.0,
        "max_words_per_panel": 45,
        "max_series_highlighted": 6,
        "progressive_focus": False,
        "direct_line_labels": False,
        "aspect_hint": "two_col_7.0in_or_one_col_3.33in",
        "description": "Journal & conference print/PDF reading (high self-paced information density, 6.0-8.5 pt).",
    },
    "talk": {
        "medium": "talk",
        "font_scale": 1.45,
        "stroke_scale": 1.45,
        "marker_scale": 1.35,
        "spine_lw": 1.15,
        "grid_alpha": 0.35,
        "min_pt": 10.0,
        "target_body_pt": 11.5,
        "max_words_per_panel": 16,
        "max_series_highlighted": 2,
        "progressive_focus": True,
        "direct_line_labels": True,
        "aspect_hint": "widescreen_16_9_progressive_reveal",
        "description": "Oral talk projection (Rougier Rule 2 Fig. 3: bold strokes, direct curve labels, 1 takeaway per slide).",
    },
    "poster": {
        "medium": "poster",
        "font_scale": 1.72,
        "stroke_scale": 1.60,
        "marker_scale": 1.50,
        "spine_lw": 1.30,
        "grid_alpha": 0.48,
        "min_pt": 12.0,
        "target_body_pt": 14.5,
        "max_words_per_panel": 24,
        "max_series_highlighted": 4,
        "progressive_focus": False,
        "direct_line_labels": True,
        "aspect_hint": "poster_card_4_3_2m_viewing",
        "description": "Conference poster walk-by legibility at 1.5-2.0 m viewing distance.",
    },
    "social_mobile": {
        "medium": "social_mobile",
        "font_scale": 1.38,
        "stroke_scale": 1.36,
        "marker_scale": 1.30,
        "spine_lw": 1.05,
        "grid_alpha": 0.40,
        "min_pt": 9.5,
        "target_body_pt": 10.8,
        "max_words_per_panel": 18,
        "max_series_highlighted": 3,
        "progressive_focus": True,
        "direct_line_labels": True,
        "aspect_hint": "mobile_feed_390px_4_3_or_1_1",
        "description": "WeChat / X / LinkedIn mobile feed card (legible without pinch-zoom on a 390 px screen).",
    },
}


def get_medium_profile(medium: str = "paper") -> Dict[str, Any]:
    """
    Return the Rougier (*Ten Simple Rules* Fig. 3) + mobile-feed adaptation profile
    for `medium` in `('paper', 'talk', 'poster', 'social_mobile')`.
    """
    key = (medium or "paper").strip().lower()
    aliases = {
        "journal": "paper",
        "print": "paper",
        "slide": "talk",
        "oral": "talk",
        "presentation": "talk",
        "mobile": "social_mobile",
        "wechat": "social_mobile",
        "tweet": "social_mobile",
    }
    key = aliases.get(key, key)
    if key not in _MEDIUM_PROFILES:
        raise ValueError(f"Unknown medium '{medium}'. Choose from: {', '.join(_MEDIUM_PROFILES.keys())}.")
    return dict(_MEDIUM_PROFILES[key])


if __name__ == "__main__":
    print(f"Active theme: {get_active_theme()} ({len(THEME_NAMES)} themes x {len(COLOR_FAMILIES)} color families)\n")
    for nm, title, sub, venues in list_themes():
        set_paper_theme(nm)
        bar_sats = [round(_hex_hsv(PALETTE[f"{f}_bar"])[1], 2) for f in COLOR_FAMILIES[:11]]
        mid_sats = [round(_hex_hsv(PALETTE[f"{f}_mid"])[1], 2) for f in COLOR_FAMILIES[:11]]
        print(f"  [{nm:16s}] {title}")
        print(f"      {sub} | Venues: {venues}")
        print(f"      Draw.io mid sat={min(mid_sats):.2f}..{max(mid_sats):.2f} | Plot bar sat={min(bar_sats):.2f}..{max(bar_sats):.2f}")
        print(f"      12 bar hexes: {' '.join(PALETTE[f'{f}_bar'] for f in COLOR_FAMILIES)}")
    set_paper_theme("morandi_sigmod")
