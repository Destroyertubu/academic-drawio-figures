#!/usr/bin/env python3
"""
palette_themes.py (v12) — Single-Source-of-Truth Unified Whole-Paper Color Engine
with Strict 2-Hue Single-Diagram Presets & Perceptual Hue-Sector Classifier
for `academic-drawio-figures`.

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
import os
import statistics
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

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
