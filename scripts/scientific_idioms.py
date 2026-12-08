#!/usr/bin/env python3
"""
scientific_idioms.py (v18) — Nature / Science / NeurIPS Oral Pure-Vector Scientific
Visualization Idiom Engine for `academic-drawio-figures`.

Every single function produces 100% pure-vector Matplotlib graphics (`0` raster
`/Image` XObjects in PDF and `0` `<image>` tags in SVG) calibrated directly against
landmark Nature / NeurIPS Oral / ICML / PLOS / Distill publications:
  - NeuroCogMap (arXiv:2607.00397, Figs. 1, 3, 5):
      * `plot_3d_inflated_cortex`           — 3D Blinn-Phong sulcal-shaded inflated human cortex
      * `plot_circular_chord_connectome`    — Circuit-level circular Bezier chord connectome
      * `plot_alluvial_sankey_flow`         — Multi-stage cubic-Bezier alluvial/Sankey ribbons
      * `plot_layer_parcel_bubble_matrix`   — Layer x Parcel proportional-area bubble matrix + arcs
      * `plot_radial_polar_grouped_bars`    — Polar grouped benchmark bars + center inset average
      * `plot_ci_forest_shift`              — Shaded half-plane 95% CI forest shift plot
      * `plot_mirrored_correspondence_bars` — Mirrored paired top-10/bottom-10 + stacked judge bars
      * `plot_split_lower_triangle_rsa_pair`— Paired Human <-> Model lower-triangle RSA matrices
      * `plot_correspondence_card_grid`     — Nature paired human-LLM correspondence case cards
      * `plot_isometric_layer_stack`        — 3D tilted isometric LLM layer planes
      * `plot_isometric_hierarchy_pyramid`  — 4-tier tilted isometric cognitive hierarchy pyramid
  - NeurIPS 2025 Oral MoE (arXiv:2505.22323, Fig. 1):
      * `plot_venn_specialization_contrast` — Conceptual Venn overlap -> repulsion contrast
      * `plot_dense_3arm_tsne`              — High-density 2,500+ pt 3-expert t-SNE arm separation
      * `plot_moe_routing_dynamics`         — 64-expert token balance + variance spectrum + training
  - Rougier (PLOS Comp Biol 2014, Fig. 3) & Grad-CAM (ICCV 2017, Fig. 1):
      * `plot_rougier_paper_vs_talk_dynamical` — 220-trajectory Paper vs 7-exemplar Talk + inset
      * `plot_gradcam_attribution_grid`        — Fixed-input Cat x Dog controlled attribution grid
"""

from __future__ import annotations

import math
import re
from typing import Any, Callable, Dict, List, Mapping, Optional, Sequence, Tuple

import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
from matplotlib.collections import LineCollection, PolyCollection
from matplotlib.path import Path as MplPath
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import Delaunay

from palette_themes import (
    EXP_PALETTE,
    SCIENTIFIC_COLORMAPS,
    get_scientific_cmap,
)

# ==============================================================================
# SHARED PURE-VECTOR HELPERS
# ==============================================================================

NATURE_PASTEL_4: Tuple[str, str, str, str] = (
    "#9DC29B",  # Perception — calm sage olive
    "#DFC98A",  # Representation — warm ochre
    "#CE8FA0",  # Abstraction — dusty rose
    "#7BAEB0",  # Application — sage teal
)

NATURE_NETWORK_7: Dict[str, str] = {
    "Vis": "#E8B7BE",
    "SomMot": "#8EB4CE",
    "DorsAttn": "#9CC095",
    "SalVentAttn": "#E0C886",
    "Limbic": "#DCD39C",
    "Cont": "#6B9FA2",
    "Default": "#B97A8D",
}


def _catmull_rom(pts: Sequence[Tuple[float, float]], closed: bool = False, n_seg: int = 16) -> np.ndarray:
    p = np.asarray(pts, dtype=float)
    n = len(p)
    if n < 3:
        return p
    if closed:
        ext = np.vstack([p[-1:], p, p[:2]])
        segs = n
    else:
        ext = np.vstack([2 * p[0:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]])
        segs = n - 1
    out: List[np.ndarray] = []
    t = np.linspace(0.0, 1.0, n_seg, endpoint=False)[:, None]
    t2 = t * t
    t3 = t2 * t
    for i in range(segs):
        p0, p1, p2, p3 = ext[i], ext[i + 1], ext[i + 2], ext[i + 3]
        seg = 0.5 * (
            (2.0 * p1)
            + (-p0 + p2) * t
            + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
            + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
        )
        out.append(seg)
    if not closed:
        out.append(p[-1:])
    return np.vstack(out)


def _resolve_cmap(cmap: Any) -> mcolors.Colormap:
    if isinstance(cmap, mcolors.Colormap):
        return cmap
    if isinstance(cmap, str):
        key = cmap.strip()
        if key == "neurocog_div":
            return mcolors.LinearSegmentedColormap.from_list(
                "neurocog_div",
                ["#33B2D4", "#8AD6E8", "#D9DFC8", "#E6D08A", "#DF929E", "#CC5577"],
                N=256,
            )
        low = key.lower().rstrip("_r")
        if low in SCIENTIFIC_COLORMAPS:
            return get_scientific_cmap(key)
        return plt.get_cmap(key)
    return get_scientific_cmap("batlow")


def add_pure_vector_colorbar(
    ax,
    cmap: Any,
    vmin: float,
    vmax: float,
    *,
    label: Optional[str] = None,
    orientation: str = "vertical",
    n_steps: int = 64,
    pad: float = 0.03,
    size: str = "5.5%",
    ticks: Optional[Sequence[float]] = None,
    fontsize: float = 5.8,
) -> Any:
    """Zero-raster pure-vector stepped `pcolormesh` colorbar (0 `/Image` XObjects!)."""
    from mpl_toolkits.axes_grid1 import make_axes_locatable

    cmap_obj = _resolve_cmap(cmap)
    divider = make_axes_locatable(ax)
    loc = "right" if orientation == "vertical" else "bottom"
    cax = divider.append_axes(loc, size=size, pad=pad)
    edges = np.linspace(vmin, vmax, n_steps + 1)
    vals = 0.5 * (edges[:-1] + edges[1:])
    if orientation == "vertical":
        cax.pcolormesh(
            np.array([0.0, 1.0]), edges, vals[:, None],
            cmap=cmap_obj, vmin=vmin, vmax=vmax, shading="flat",
            edgecolors="face", linewidth=0.0, rasterized=False,
        )
        cax.set_xlim(0.0, 1.0)
        cax.set_ylim(vmin, vmax)
        cax.set_xticks([])
        cax.yaxis.tick_right()
        cax.yaxis.set_label_position("right")
        if ticks is not None:
            cax.set_yticks(list(ticks))
        else:
            mid = 0.5 * (vmin + vmax)
            cax.set_yticks([vmin, mid, vmax])
        cax.tick_params(axis="y", labelsize=fontsize, length=2.2, width=0.6, pad=2.0)
        if label:
            cax.set_ylabel(label, fontsize=fontsize + 0.3, fontweight="bold",
                           color=EXP_PALETTE["ink"], labelpad=4.0)
    else:
        cax.pcolormesh(
            edges, np.array([0.0, 1.0]), vals[None, :],
            cmap=cmap_obj, vmin=vmin, vmax=vmax, shading="flat",
            edgecolors="face", linewidth=0.0, rasterized=False,
        )
        cax.set_xlim(vmin, vmax)
        cax.set_ylim(0.0, 1.0)
        cax.set_yticks([])
        if ticks is not None:
            cax.set_xticks(list(ticks))
        else:
            mid = 0.5 * (vmin + vmax)
            cax.set_xticks([vmin, mid, vmax])
        cax.tick_params(axis="x", labelsize=fontsize, length=2.2, width=0.6, pad=2.0)
        if label:
            cax.set_xlabel(label, fontsize=fontsize + 0.3, fontweight="bold",
                           color=EXP_PALETTE["ink"], labelpad=2.5)
    for sp in cax.spines.values():
        sp.set_visible(True)
        sp.set_linewidth(0.55)
        sp.set_edgecolor("#4B5563")
    cax.grid(False)
    return cax


def draw_standalone_vector_colorbar(
    cax,
    cmap: Any,
    vmin: float,
    vmax: float,
    *,
    label: Optional[str] = None,
    orientation: str = "vertical",
    n_steps: int = 64,
    ticks: Optional[Sequence[float]] = None,
    fontsize: float = 5.4,
) -> Any:
    """Populate an explicit Matplotlib Axes `cax` with a 0-raster `pcolormesh` colorbar."""
    cmap_obj = _resolve_cmap(cmap)
    edges = np.linspace(vmin, vmax, n_steps + 1)
    vals = 0.5 * (edges[:-1] + edges[1:])
    if orientation == "vertical":
        cax.pcolormesh(
            np.array([0.0, 1.0]), edges, vals[:, None],
            cmap=cmap_obj, vmin=vmin, vmax=vmax, shading="flat",
            edgecolors="face", linewidth=0.0, rasterized=False,
        )
        cax.set_xlim(0.0, 1.0)
        cax.set_ylim(vmin, vmax)
        cax.set_xticks([])
        cax.yaxis.tick_right()
        cax.yaxis.set_label_position("right")
        cax.set_yticks(list(ticks) if ticks is not None else [vmin, 0.5 * (vmin + vmax), vmax])
        cax.tick_params(axis="y", labelsize=fontsize, length=2.2, width=0.6, pad=2.0)
        if label:
            cax.set_ylabel(label, fontsize=fontsize + 0.3, fontweight="bold",
                           color=EXP_PALETTE["ink"], labelpad=3.5)
    else:
        cax.pcolormesh(
            edges, np.array([0.0, 1.0]), vals[None, :],
            cmap=cmap_obj, vmin=vmin, vmax=vmax, shading="flat",
            edgecolors="face", linewidth=0.0, rasterized=False,
        )
        cax.set_xlim(vmin, vmax)
        cax.set_ylim(0.0, 1.0)
        cax.set_yticks([])
        cax.set_xticks(list(ticks) if ticks is not None else [vmin, 0.5 * (vmin + vmax), vmax])
        cax.tick_params(axis="x", labelsize=fontsize, length=2.2, width=0.6, pad=2.0)
        if label:
            cax.set_xlabel(label, fontsize=fontsize + 0.3, fontweight="bold",
                           color=EXP_PALETTE["ink"], labelpad=2.5)
    for sp in cax.spines.values():
        sp.set_visible(True)
        sp.set_linewidth(0.55)
        sp.set_edgecolor("#4B5563")
    cax.grid(False)
    return cax


def _min_dist_to_polyline(px: np.ndarray, py: np.ndarray, poly: np.ndarray) -> np.ndarray:
    """Vectorized minimum Euclidean distance from points (px, py) to a polyline."""
    a = poly[:-1]  # (M, 2)
    b = poly[1:]   # (M, 2)
    ab = b - a     # (M, 2)
    ab2 = np.sum(ab * ab, axis=1) + 1e-12
    # Points (N, 2)
    pts = np.stack([px, py], axis=-1)
    # Chunked to keep memory compact and fast
    min_d2 = np.full(len(px), np.inf, dtype=float)
    for i in range(len(a)):
        ap = pts - a[i]
        t = np.clip((ap[:, 0] * ab[i, 0] + ap[:, 1] * ab[i, 1]) / ab2[i], 0.0, 1.0)
        proj_x = a[i, 0] + t * ab[i, 0]
        proj_y = a[i, 1] + t * ab[i, 1]
        d2 = (px - proj_x) ** 2 + (py - proj_y) ** 2
        np.minimum(min_d2, d2, out=min_d2)
    return np.sqrt(min_d2)


def _point_in_poly_mask(px: np.ndarray, py: np.ndarray, poly: np.ndarray) -> np.ndarray:
    path = MplPath(poly)
    return path.contains_points(np.column_stack([px, py]))


# ==============================================================================
# 1. TRUE 3D SULCAL-SHADED INFLATED HUMAN CORTICAL HEMISPHERE (PURE VECTOR!)
# ==============================================================================

def _cortex_anatomical_blueprint(view: str) -> Dict[str, Any]:
    """Smooth inflated FreeSurfer-style cortical silhouette, sulci, and functional anchors."""
    v = str(view).strip().lower()
    if v != "medial":
        # Authentic inflated human LH lateral profile (anterior left, posterior right)
        outer_ctrl = [
            (0.245, 0.365), (0.165, 0.375), (0.088, 0.428), (0.052, 0.525),
            (0.068, 0.642), (0.142, 0.755), (0.268, 0.838), (0.430, 0.878),
            (0.595, 0.868), (0.752, 0.802), (0.875, 0.678), (0.945, 0.515),
            (0.938, 0.365), (0.848, 0.295), (0.728, 0.278), (0.580, 0.222),
            (0.425, 0.205), (0.312, 0.252), (0.292, 0.335),
        ]
        outer = _catmull_rom(outer_ctrl, closed=True, n_seg=10)
        # Anatomical sulci: (polyline, depth_amp, sigma_width)
        sulci = [
            # Deep Sylvian fissure (lateral sulcus)
            (_catmull_rom([(0.262, 0.388), (0.375, 0.428), (0.505, 0.468), (0.638, 0.518), (0.722, 0.558)], n_seg=10), 0.105, 0.026),
            # Central (Rolandic) sulcus
            (_catmull_rom([(0.522, 0.875), (0.498, 0.742), (0.478, 0.608), (0.455, 0.488)], n_seg=10), 0.068, 0.020),
            # Precentral sulcus
            (_catmull_rom([(0.422, 0.865), (0.402, 0.725), (0.388, 0.585), (0.372, 0.465)], n_seg=10), 0.052, 0.019),
            # Postcentral sulcus
            (_catmull_rom([(0.612, 0.858), (0.588, 0.728), (0.562, 0.598), (0.548, 0.508)], n_seg=10), 0.050, 0.019),
            # Superior frontal sulcus
            (_catmull_rom([(0.135, 0.675), (0.238, 0.728), (0.335, 0.742), (0.405, 0.732)], n_seg=10), 0.048, 0.018),
            # Inferior frontal sulcus
            (_catmull_rom([(0.125, 0.522), (0.228, 0.568), (0.322, 0.578), (0.385, 0.555)], n_seg=10), 0.046, 0.018),
            # Superior temporal sulcus (STS — major language/social sulcus!)
            (_catmull_rom([(0.322, 0.312), (0.452, 0.362), (0.592, 0.415), (0.715, 0.472), (0.778, 0.525)], n_seg=10), 0.066, 0.021),
            # Inferior temporal sulcus
            (_catmull_rom([(0.395, 0.242), (0.538, 0.285), (0.678, 0.335), (0.785, 0.378)], n_seg=10), 0.045, 0.018),
            # Intraparietal sulcus (IPS)
            (_catmull_rom([(0.595, 0.688), (0.682, 0.668), (0.768, 0.615), (0.838, 0.552)], n_seg=10), 0.058, 0.020),
            # Parieto-occipital & lateral occipital sulci
            (_catmull_rom([(0.778, 0.778), (0.818, 0.662), (0.848, 0.552)], n_seg=10), 0.046, 0.019),
            (_catmull_rom([(0.812, 0.452), (0.878, 0.435), (0.918, 0.395)], n_seg=10), 0.040, 0.017),
        ]
        # Functional anatomical anchor centers (x, y, radius, aliases)
        anchors = [
            ("Prefrontal", (0.185, 0.655), 0.165, ("prefrontal", "pfc", "dlpfc", "cont", "control", "default", "dmn")),
            ("Frontal",    (0.265, 0.495), 0.145, ("frontal", "ifg", "broca", "salventattn", "salience", "language")),
            ("Motor",      (0.448, 0.725), 0.125, ("motor", "sommot", "precentral", "sensorimotor")),
            ("Sensory",    (0.535, 0.645), 0.120, ("sensory", "sommot", "postcentral")),
            ("Parietal",   (0.692, 0.688), 0.155, ("parietal", "dorsattn", "angular", "tpj", "cont", "default")),
            ("Temporal",   (0.545, 0.355), 0.175, ("temporal", "stg", "mtg", "language", "auditory", "default", "limbic")),
            ("Occipital",  (0.855, 0.448), 0.140, ("occipital", "visual", "vis", "v1")),
        ]
        return {"outer": outer, "sulci": sulci, "anchors": anchors, "medial_wall": None}

    # MEDIAL HEMISPHERE VIEW (inflated mid-sagittal surface + medial wall cutout)
    outer_ctrl = [
        (0.320, 0.342), (0.200, 0.352), (0.102, 0.405), (0.056, 0.508),
        (0.072, 0.638), (0.152, 0.755), (0.285, 0.842), (0.450, 0.885),
        (0.618, 0.872), (0.768, 0.800), (0.888, 0.672), (0.946, 0.500),
        (0.930, 0.345), (0.835, 0.275), (0.695, 0.245), (0.555, 0.228),
        (0.445, 0.248), (0.422, 0.315), (0.372, 0.340),
    ]
    outer = _catmull_rom(outer_ctrl, closed=True, n_seg=10)
    medial_wall_ctrl = [
        (0.315, 0.412), (0.268, 0.468), (0.292, 0.548), (0.395, 0.592),
        (0.528, 0.594), (0.635, 0.548), (0.652, 0.462), (0.598, 0.388),
        (0.492, 0.352), (0.388, 0.362),
    ]
    medial_wall = _catmull_rom(medial_wall_ctrl, closed=True, n_seg=10)
    sulci = [
        # Cingulate sulcus arching cleanly around medial wall
        (_catmull_rom([(0.245, 0.382), (0.195, 0.478), (0.225, 0.605), (0.345, 0.682), (0.502, 0.702), (0.612, 0.688), (0.642, 0.795)], n_seg=10), 0.074, 0.021),
        # Paracingulate / superior rostral
        (_catmull_rom([(0.125, 0.545), (0.168, 0.645), (0.265, 0.735), (0.385, 0.768)], n_seg=10), 0.044, 0.018),
        # Parieto-occipital sulcus (deep medial landmark)
        (_catmull_rom([(0.685, 0.545), (0.768, 0.678), (0.842, 0.785)], n_seg=10), 0.078, 0.021),
        # Calcarine fissure (primary visual cortex!)
        (_catmull_rom([(0.692, 0.468), (0.808, 0.482), (0.922, 0.442)], n_seg=10), 0.072, 0.020),
        # Collateral / parahippocampal sulcus
        (_catmull_rom([(0.512, 0.278), (0.655, 0.312), (0.795, 0.335), (0.878, 0.325)], n_seg=10), 0.052, 0.019),
        # Subparietal sulcus
        (_catmull_rom([(0.635, 0.645), (0.695, 0.632), (0.738, 0.592)], n_seg=10), 0.042, 0.017),
    ]
    anchors = [
        ("Prefrontal", (0.165, 0.585), 0.185, ("mpfc", "prefrontal", "pfc", "default", "dmn", "cont")),
        ("Motor",      (0.475, 0.795), 0.145, ("sma", "motor", "sommot", "paracentral")),
        ("Parietal",   (0.682, 0.712), 0.155, ("precuneus", "pcun", "parietal", "default", "dmn", "dorsattn")),
        ("Occipital",  (0.845, 0.485), 0.145, ("visual", "vis", "occipital", "calcarine", "cuneus")),
        ("Temporal",   (0.615, 0.295), 0.165, ("temporal", "mtl", "parahippocampal", "limbic")),
        ("Limbic",     (0.445, 0.638), 0.145, ("cingulate", "limbic", "salventattn", "acc", "pcc")),
    ]
    return {"outer": outer, "sulci": sulci, "anchors": anchors, "medial_wall": medial_wall}


def plot_3d_inflated_cortex(
    ax,
    region_scores: Optional[Mapping[str, float]] = None,
    view: str = "lateral",
    hemisphere: str = "LH",
    cmap: Any = "neurocog_div",
    vmin: Optional[float] = None,
    vmax: Optional[float] = None,
    title: Optional[str] = None,
    *,
    show_colorbar: bool = False,
    cbar_label: Optional[str] = None,
    n_grid: int = 76,
    sulcal_strength: float = 0.21,
    field_fn: Optional[Callable[[np.ndarray, np.ndarray], np.ndarray]] = None,
    callout_labels: Optional[Sequence[Tuple[str, Tuple[float, float], Tuple[float, float]]]] = None,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Nature-Neuroscience-grade 3D analytic-Phong sulcal-shaded inflated human cortical
    hemisphere rendered as a 100% pure-vector triangulated `PolyCollection` (`0` rasters!).

    Matches the luminous sculpted FreeSurfer `fsaverage` aesthetic of NeuroCogMap Fig. 5a
    with zero triangular faceting while remaining infinitely sharp vector geometry in PDF/SVG.
    """
    bp = _cortex_anatomical_blueprint(view)
    mirror = str(hemisphere or "LH").strip().upper().startswith("R")
    outer = bp["outer"].copy()
    sulci = bp["sulci"]
    anchors = bp["anchors"]
    medial_wall = bp["medial_wall"]

    # 1. Generate dense quasi-uniform hex-packed vertices inside outer pial boundary
    xs = np.linspace(0.03, 0.97, n_grid)
    ys = np.linspace(0.18, 0.91, int(n_grid * 0.78))
    gx, gy = np.meshgrid(xs, ys)
    gx[1::2, :] += 0.5 * (xs[1] - xs[0])
    pts_x = gx.ravel()
    pts_y = gy.ravel()
    inside = _point_in_poly_mask(pts_x, pts_y, outer)
    pts_x = pts_x[inside]
    pts_y = pts_y[inside]
    bnd_step = max(1, len(outer) // 110)
    bx, by = outer[::bnd_step, 0], outer[::bnd_step, 1]
    all_x = np.concatenate([pts_x, bx])
    all_y = np.concatenate([pts_y, by])

    tri = Delaunay(np.column_stack([all_x, all_y]))
    simplices = tri.simplices
    cx = all_x[simplices].mean(axis=1)
    cy = all_y[simplices].mean(axis=1)
    keep = _point_in_poly_mask(cx, cy, outer)
    simplices = simplices[keep]
    cx = cx[keep]
    cy = cy[keep]

    outer_closed = np.vstack([outer, outer[0:1]])

    # 2. Analytic smooth 3D inflated cortical dome + anatomical sulcal depth function
    def _eval_height_and_ao(qx: np.ndarray, qy: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        d_rim = _min_dist_to_polyline(qx, qy, outer_closed)
        d_n = np.clip(d_rim / 0.26, 0.0, 1.0)
        z_val = 0.40 * np.sqrt(np.clip(1.0 - (1.0 - d_n) ** 2.25, 0.0, 1.0))
        ao = np.zeros_like(z_val)
        for spoly, amp, sig in sulci:
            sd = _min_dist_to_polyline(qx, qy, spoly)
            trough = np.exp(-0.5 * (sd / (sig * 1.15)) ** 2)
            z_val -= (amp * 0.82) * trough
            ao += (amp / 0.095) * trough
        ripple = (
            0.009 * np.sin(22.0 * qx + 10.0 * qy) * np.cos(13.0 * qy - 5.0 * qx)
            + 0.006 * np.cos(28.0 * qx - 17.0 * qy)
        ) * np.clip(d_n * 1.6, 0.0, 1.0)
        z_val += ripple
        ao = np.clip(ao - 9.0 * ripple, 0.0, 1.25)
        return z_val, ao, d_n

    # Smooth analytic normals at triangle centroids (ZERO triangular faceting!)
    eps = 0.0065
    z0, tri_ao, tri_rim = _eval_height_and_ao(cx, cy)
    zpx, _, _ = _eval_height_and_ao(cx + eps, cy)
    zmx, _, _ = _eval_height_and_ao(cx - eps, cy)
    zpy, _, _ = _eval_height_and_ao(cx, cy + eps)
    zmy, _, _ = _eval_height_and_ao(cx, cy - eps)
    dzdx = (zpx - zmx) / (2.0 * eps)
    dzdy = (zpy - zmy) / (2.0 * eps)
    normals = np.column_stack([-dzdx, -dzdy, np.ones_like(dzdx)])
    normals /= (np.linalg.norm(normals, axis=1, keepdims=True) + 1e-12)

    # Luminous Nature studio softbox lighting (no harsh dark shadow crush!)
    L1 = np.array([-0.34 if not mirror else 0.34, 0.45, 0.82], dtype=float)
    L1 /= np.linalg.norm(L1)
    L2 = np.array([0.42 if not mirror else -0.42, -0.22, 0.88], dtype=float)
    L2 /= np.linalg.norm(L2)
    V = np.array([0.0, 0.0, 1.0], dtype=float)
    H1 = (L1 + V) / np.linalg.norm(L1 + V)

    diff1 = np.clip(np.einsum("ij,j->i", normals, L1), 0.0, 1.0)
    diff2 = np.clip(np.einsum("ij,j->i", normals, L2), 0.0, 1.0)
    spec = np.clip(np.einsum("ij,j->i", normals, H1), 0.0, 1.0) ** 16.0

    rim_shade = 0.86 + 0.14 * np.clip(tri_rim * 2.4, 0.0, 1.0)
    shade = (0.68 + 0.26 * diff1 + 0.12 * diff2) * rim_shade * (1.0 - sulcal_strength * np.clip(tri_ao, 0.0, 1.0))

    # 4. Compute smooth continuous cortical scalar field on triangle centroids
    norm_scores: Dict[str, float] = {}
    if region_scores:
        for k, val in region_scores.items():
            if val is not None and np.isfinite(float(val)):
                norm_scores[re.sub(r"[\s\-/]+", "_", str(k).strip().lower())] = float(val)

    if field_fn is not None:
        scalar = np.asarray(field_fn(cx, cy), dtype=float)
    else:
        anchor_vals: List[Tuple[float, float, float, float]] = []
        default_vals = [0.42, 0.31, 0.18, 0.14, 0.36, 0.46, 0.08]
        for idx, (aid, (ax0, ay0), rad, aliases) in enumerate(anchors):
            matched = None
            aid_l = aid.lower()
            if aid_l in norm_scores:
                matched = norm_scores[aid_l]
            else:
                for al in aliases:
                    if al in norm_scores:
                        matched = norm_scores[al]
                        break
                if matched is None:
                    for nk, nv in norm_scores.items():
                        if aid_l in nk or any(len(al) >= 4 and al in nk for al in aliases):
                            matched = nv
                            break
            val = matched if matched is not None else default_vals[idx % len(default_vals)]
            anchor_vals.append((ax0, ay0, rad, float(val)))

        num = np.zeros_like(cx)
        den = np.full_like(cx, 1e-6)
        for ax0, ay0, rad, val in anchor_vals:
            w = np.exp(-0.5 * (((cx - ax0) ** 2 + (cy - ay0) ** 2) / (rad * 0.78) ** 2))
            num += w * val
            den += w
        scalar = num / den
        rng_mod = (
            0.060 * np.sin(14.5 * cx + 8.0 * cy) * np.cos(10.5 * cy - 4.0 * cx)
            + 0.038 * np.cos(21.0 * cx - 15.0 * cy + 0.7)
        )
        span = max(0.25, float(np.ptp([v[3] for v in anchor_vals])) if len(anchor_vals) > 1 else 0.5)
        scalar = scalar + rng_mod * span

    cmap_obj = _resolve_cmap(cmap)
    lo_v = float(vmin) if vmin is not None else float(np.percentile(scalar, 2))
    hi_v = float(vmax) if vmax is not None else float(np.percentile(scalar, 98))
    if abs(hi_v - lo_v) < 1e-6:
        hi_v = lo_v + 1.0
    norm = mcolors.Normalize(vmin=lo_v, vmax=hi_v)

    base_rgba = cmap_obj(norm(scalar))
    # Subtle FreeSurfer luminous cortical blending
    lit_rgb = np.clip(base_rgba[:, :3] * shade[:, None] + 0.095 * spec[:, None], 0.0, 1.0)
    lit_rgba = np.column_stack([lit_rgb, np.ones(len(lit_rgb))])

    # Mirror X if right hemisphere
    draw_x = (1.0 - all_x) if mirror else all_x
    verts = np.stack([
        np.column_stack([draw_x[simplices[:, 0]], all_y[simplices[:, 0]]]),
        np.column_stack([draw_x[simplices[:, 1]], all_y[simplices[:, 1]]]),
        np.column_stack([draw_x[simplices[:, 2]], all_y[simplices[:, 2]]]),
    ], axis=1)

    outer_draw = outer.copy()
    if mirror:
        outer_draw[:, 0] = 1.0 - outer_draw[:, 0]
    sh_pts = outer_draw.copy()
    sh_pts[:, 0] += 0.008
    sh_pts[:, 1] -= 0.014
    ax.add_patch(mpatches.Polygon(sh_pts, closed=True, facecolor="#E8ECF2", edgecolor="none", zorder=1))

    poly_coll = PolyCollection(
        verts, facecolors=lit_rgba, edgecolors=lit_rgba,
        linewidths=0.26, antialiased=True, rasterized=False, zorder=2,
    )
    ax.add_collection(poly_coll)

    ax.add_patch(mpatches.Polygon(
        outer_draw, closed=True, facecolor="none", edgecolor="#7B8494",
        linewidth=0.50, alpha=0.55, zorder=4,
    ))
    # Smooth sculptural Corpus Callosum / Medial Wall overlay (zero jagged triangle border!)
    if medial_wall is not None:
        mw_draw = medial_wall.copy()
        if mirror:
            mw_draw[:, 0] = 1.0 - mw_draw[:, 0]
        ax.add_patch(mpatches.Polygon(
            mw_draw, closed=True, facecolor="#D9DEE5", edgecolor="#8E98A8",
            linewidth=0.65, zorder=5,
        ))
        # Inner subtle highlight inside medial wall (corpus callosum arch)
        cc_arch = _catmull_rom([
            (0.32, 0.44), (0.31, 0.51), (0.41, 0.56), (0.53, 0.56),
            (0.61, 0.51), (0.59, 0.46), (0.51, 0.49), (0.40, 0.49), (0.35, 0.45),
        ], closed=True, n_seg=8)
        if mirror:
            cc_arch[:, 0] = 1.0 - cc_arch[:, 0]
        ax.add_patch(mpatches.Polygon(
            cc_arch, closed=True, facecolor="#E9EDF2", edgecolor="#9CA5B4",
            linewidth=0.45, zorder=6,
        ))

    if callout_labels:
        for lbl, (tx, ty), (lx, ly) in callout_labels:
            tx_d = (1.0 - tx) if mirror else tx
            lx_d = (1.0 - lx) if mirror else lx
            ax.annotate(
                lbl, xy=(tx_d, ty), xytext=(lx_d, ly),
                ha="center", va="center", fontsize=5.2, fontweight="bold",
                color=EXP_PALETTE["ink"],
                arrowprops=dict(arrowstyle="-", color="#4B5563", lw=0.65, shrinkA=1, shrinkB=1),
                zorder=6,
            )

    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(0.15, 0.96 if title else 0.92)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)

    if title:
        ax.text(
            0.50, 0.95, str(title),
            ha="center", va="top", fontsize=6.4, fontweight="bold",
            color=EXP_PALETTE["ink"], zorder=7,
        )

    if show_colorbar or cbar_label is not None:
        add_pure_vector_colorbar(ax, cmap_obj, lo_v, hi_v, label=cbar_label, pad=0.02, size="5.2%")

    return {
        "view": view,
        "hemisphere": "RH" if mirror else "LH",
        "n_triangles": int(len(simplices)),
        "vmin": lo_v,
        "vmax": hi_v,
    }


# ==============================================================================
# 2. CIRCULAR BEZIER CHORD CONNECTOME (NeuroCogMap Fig. 3b)
# ==============================================================================

def plot_circular_chord_connectome(
    ax,
    nodes: Sequence[str],
    edges: Sequence[Tuple[int, int, float, str]],
    *,
    center_title: str = "",
    pos_color: str = "#5C9192",
    neg_color: str = "#C7A659",
    ring_radius: float = 0.76,
    node_radius: float = 0.052,
    font_size: float = 5.5,
    title_fontsize: float = 7.2,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 3b Circuit-Level Hallucination / Functional Connectome.
    Goldilocks visual weight: substantial ring radius (`0.76`), confident Bezier
    chord strokes (`0.95..2.75 pt`), and crisp compact radial framing.
    """
    n = len(nodes)
    angles = np.linspace(np.pi / 2.0, np.pi / 2.0 - 2.0 * np.pi, n, endpoint=False)
    nx = ring_radius * np.cos(angles)
    ny = ring_radius * np.sin(angles)

    # Subtle tinted ring track so circular topology reads immediately without feeling wispy
    ring_theta = np.linspace(0.0, 2.0 * np.pi, 180)
    ax.fill(ring_radius * np.cos(ring_theta), ring_radius * np.sin(ring_theta),
            color="#FAFBFD", zorder=0)
    ax.plot(
        ring_radius * np.cos(ring_theta), ring_radius * np.sin(ring_theta),
        color="#CBD5E1", lw=1.05, zorder=1,
    )

    # Smooth inward Bezier chords pulled toward origin
    for i, j, w, kind in edges:
        x0, y0 = nx[i], ny[i]
        x1, y1 = nx[j], ny[j]
        pull = 0.14 if abs(i - j) > 2 else 0.45
        cx, cy = pull * 0.5 * (x0 + x1), pull * 0.5 * (y0 + y1)
        is_pos = str(kind).startswith("pos")
        is_inh = str(kind).endswith("inh")
        col = pos_color if is_pos else neg_color
        ls = (0, (2.8, 2.0)) if is_inh else "solid"
        lw = 0.90 + 2.35 * float(np.clip(abs(w), 0.1, 1.0))
        path = MplPath([(x0, y0), (cx, cy), (x1, y1)], [MplPath.MOVETO, MplPath.CURVE3, MplPath.CURVE3])
        ax.add_patch(mpatches.PathPatch(
            path, facecolor="none", edgecolor=col, linewidth=lw,
            linestyle=ls, alpha=0.88, capstyle="round", zorder=2,
        ))

    # Crisp circular parcel nodes + clean radial labels
    for idx, (lbl, ang, px, py) in enumerate(zip(nodes, angles, nx, ny)):
        ax.add_patch(mpatches.Circle(
            (px, py), radius=node_radius, facecolor="#FFFFFF",
            edgecolor="#374151", linewidth=0.95, zorder=4,
        ))
        lx = (ring_radius + node_radius + 0.048) * np.cos(ang)
        ly = (ring_radius + node_radius + 0.048) * np.sin(ang)
        cos_a = float(np.cos(ang))
        sin_a = float(np.sin(ang))
        if abs(cos_a) < 0.18:
            ha = "center"
            va = "bottom" if sin_a > 0 else "top"
        else:
            ha = "left" if cos_a > 0 else "right"
            va = "center"
        ax.text(
            lx, ly, lbl, ha=ha, va=va, fontsize=font_size,
            fontweight="medium", color=EXP_PALETTE["ink"], linespacing=1.06, zorder=5,
        )

    if center_title:
        ax.text(
            0.0, 0.0, center_title, ha="center", va="center",
            fontsize=title_fontsize, fontweight="bold", fontstyle="italic",
            color=EXP_PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.24", fc="#FFFFFF", ec="#E2E8F0", lw=0.55, alpha=0.92),
            zorder=6,
        )

    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.08, 1.08)
    ax.set_aspect("equal")
    ax.axis("off")
    return {"n_nodes": n, "n_edges": len(edges)}


# ==============================================================================
# 3. MULTI-STAGE CUBIC-BEZIER ALLUVIAL / SANKEY RIBBON FLOW (NeuroCogMap Fig. 1d)
# ==============================================================================

def plot_alluvial_sankey_flow(
    ax,
    stage_nodes: Sequence[Sequence[Tuple[str, float, str]]],
    stage_flows: Sequence[Sequence[Tuple[int, int, float, Optional[str]]]],
    *,
    stage_titles: Optional[Sequence[str]] = None,
    stage_x: Optional[Sequence[float]] = None,
    bar_width: float = 0.028,
    node_gap: float = 0.012,
    ribbon_alpha: float = 0.50,
    font_size: float = 5.6,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 1d Internal Structure Multi-Stage Alluvial Ribbon Flow.

    - `stage_nodes[s]` is a list of `(label, weight, hex_color)` ordered bottom-to-top.
    - `stage_flows[s]` connects `stage_nodes[s][i] -> stage_nodes[s+1][j]` with `(i, j, flow_val, optional_hex)`.
    """
    n_stages = len(stage_nodes)
    xs = list(stage_x) if stage_x is not None else list(np.linspace(0.06, 0.84, n_stages))

    # Compute normalized y-intervals [y0, y1] for every node in each stage
    node_boxes: List[List[Tuple[float, float, str, str]]] = []
    y_max_span = 0.82 if stage_titles else 0.88
    for s_idx, nodes in enumerate(stage_nodes):
        tot_w = sum(max(1e-6, float(w)) for _, w, _ in nodes)
        tot_gap = node_gap * max(0, len(nodes) - 1)
        scale = max(1e-4, (y_max_span - tot_gap) / tot_w)
        y_cur = 0.04
        boxes: List[Tuple[float, float, str, str]] = []
        for lbl, w, col in nodes:
            h = max(1e-6, float(w)) * scale
            boxes.append((y_cur, y_cur + h, str(lbl), str(col)))
            y_cur += h + node_gap
        node_boxes.append(boxes)

    # Track outgoing & incoming stacking offsets per node
    out_cursor = [[b[0] for b in boxes] for boxes in node_boxes]
    in_cursor = [[b[0] for b in boxes] for boxes in node_boxes]

    # Draw smooth horizontal-tangent cubic Bezier alluvial ribbons
    for s_idx, flows in enumerate(stage_flows):
        xL = xs[s_idx] + bar_width
        xR = xs[s_idx + 1]
        dx = xR - xL
        # Normalize flow heights against outgoing & incoming node heights
        out_totals: Dict[int, float] = {}
        in_totals: Dict[int, float] = {}
        for i, j, fv, _ in flows:
            out_totals[i] = out_totals.get(i, 0.0) + float(fv)
            in_totals[j] = in_totals.get(j, 0.0) + float(fv)

        for i, j, fv, fcol in flows:
            bL = node_boxes[s_idx][i]
            bR = node_boxes[s_idx + 1][j]
            hL = (bL[1] - bL[0]) * (float(fv) / max(1e-6, out_totals[i]))
            hR = (bR[1] - bR[0]) * (float(fv) / max(1e-6, in_totals[j]))
            yL0 = out_cursor[s_idx][i]
            yL1 = yL0 + hL
            out_cursor[s_idx][i] = yL1

            yR0 = in_cursor[s_idx + 1][j]
            yR1 = yR0 + hR
            in_cursor[s_idx + 1][j] = yR1

            col = fcol or bL[3]
            verts = [
                (xL, yL0),
                (xL + 0.46 * dx, yL0), (xR - 0.46 * dx, yR0), (xR, yR0),
                (xR, yR1),
                (xR - 0.46 * dx, yR1), (xL + 0.46 * dx, yL1), (xL, yL1),
                (xL, yL0),
            ]
            codes = [
                MplPath.MOVETO,
                MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
                MplPath.LINETO,
                MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4,
                MplPath.CLOSEPOLY,
            ]
            ax.add_patch(mpatches.PathPatch(
                MplPath(verts, codes), facecolor=col, edgecolor="none",
                alpha=ribbon_alpha, zorder=2,
            ))

    # Draw crisp vertical stage bars and labels
    for s_idx, boxes in enumerate(node_boxes):
        x0 = xs[s_idx]
        for y0, y1, lbl, col in boxes:
            ax.add_patch(mpatches.Rectangle(
                (x0, y0), bar_width, y1 - y0,
                facecolor=col, edgecolor="#374151", linewidth=0.45, zorder=4,
            ))
            if lbl:
                ym = 0.5 * (y0 + y1)
                if s_idx == 0:
                    ax.text(x0 - 0.010, ym, lbl, ha="right", va="center",
                            fontsize=font_size, color=EXP_PALETTE["ink"], zorder=5)
                elif s_idx == n_stages - 1:
                    ax.text(x0 + bar_width + 0.010, ym, lbl, ha="left", va="center",
                            fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"], zorder=5)
                else:
                    ax.text(x0 + 0.5 * bar_width, ym, lbl, ha="center", va="center",
                            fontsize=font_size - 0.4, color=EXP_PALETTE["ink"],
                            bbox=dict(boxstyle="round,pad=0.08", fc="#FFFFFF", ec="none", alpha=0.78),
                            zorder=5)

    if stage_titles:
        for s_idx, st in enumerate(stage_titles):
            if s_idx < len(xs) - 1:
                xm = 0.5 * (xs[s_idx] + bar_width + xs[s_idx + 1])
            else:
                xm = xs[s_idx] + 0.5 * bar_width
            ax.text(xm, 0.965, st, ha="center", va="top",
                    fontsize=font_size + 0.4, fontweight="bold", color=EXP_PALETTE["ink"], zorder=6)

    ax.set_xlim(-0.04, 1.04)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")
    return {"n_stages": n_stages}


# ==============================================================================
# 4. LAYER x PARCEL BUBBLE-DOT MATRIX + LEFT ARC CONNECTOME (NeuroCogMap Fig. 1d)
# ==============================================================================

def plot_layer_parcel_bubble_matrix(
    ax,
    counts: np.ndarray,
    row_colors: Sequence[str],
    arcs: Sequence[Tuple[int, int, str]],
    *,
    title_left: str = "Structural Connectome",
    title_right: str = "Extract Parcels from LLM Layers",
    font_size: float = 5.4,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 1d Left Half: Left semicircular activation/inhibition arc connectome
    paired flush against a sparse Layer x Parcel proportional-area bubble matrix!
    """
    n_parcels, n_layers = counts.shape
    ys = np.linspace(0.86, 0.12, n_parcels)

    # Left connectome zone: x in [0.02, 0.34]
    x_spine = 0.34
    ax.plot([x_spine, x_spine], [0.09, 0.90], color="#CBD5E1", lw=0.7, ls="--", zorder=1)
    for i, j, kind in arcs:
        y0, y1 = ys[i], ys[j]
        span = abs(y1 - y0)
        # Deeper bulge for longer-range parcel links
        bulge = 0.05 + 0.34 * (span / 0.74)
        xc = x_spine - bulge
        col = "#4E79A7" if kind == "act" else "#9E3B4A"
        path = MplPath(
            [(x_spine, y0), (xc, y0), (xc, y1), (x_spine, y1)],
            [MplPath.MOVETO, MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4],
        )
        ax.add_patch(mpatches.PathPatch(
            path, facecolor="none", edgecolor=col, linewidth=0.72, alpha=0.58, zorder=2,
        ))

    # Right bubble matrix zone: x in [0.38, 0.97]
    xs = np.linspace(0.40, 0.96, n_layers)
    for r in range(n_parcels):
        y = ys[r]
        ax.plot([0.38, 0.97], [y, y], color="#F1F5F9", lw=0.45, zorder=1)
        rc = row_colors[r % len(row_colors)]
        for c in range(n_layers):
            val = float(counts[r, c])
            if val <= 0.0:
                continue
            # Proportional circle radius: area proportional to feature count!
            rad_pt = math.sqrt(val) * 3.8 + 2.2
            ax.scatter(
                [xs[c]], [y], s=rad_pt ** 2, color=rc,
                edgecolors="#2D3139", linewidths=0.25, alpha=0.88, zorder=3,
            )

    # Crisp bottom axis & legend strip
    ax.annotate("", xy=(0.96, 0.065), xytext=(0.39, 0.065),
                arrowprops=dict(arrowstyle="-|>", color="#4B5563", lw=0.75))
    ax.text(0.675, 0.032, "LLM Layers (L1 → L32)", ha="center", va="center",
            fontsize=font_size - 0.2, fontweight="bold", color=EXP_PALETTE["ink_sub"])
    ax.text(0.18, 0.965, title_left, ha="center", va="top",
            fontsize=font_size + 0.4, fontweight="bold", color=EXP_PALETTE["ink"])
    ax.text(0.675, 0.965, title_right, ha="center", va="top",
            fontsize=font_size + 0.4, fontweight="bold", color=EXP_PALETTE["ink"])

    # Mini connectome legend bottom-left
    ax.plot([0.04, 0.09], [0.058, 0.058], color="#4E79A7", lw=1.1)
    ax.text(0.10, 0.058, "Activation", ha="left", va="center", fontsize=font_size - 0.5, color=EXP_PALETTE["ink"])
    ax.plot([0.04, 0.09], [0.024, 0.024], color="#9E3B4A", lw=1.1)
    ax.text(0.10, 0.024, "Inhibition", ha="left", va="center", fontsize=font_size - 0.5, color=EXP_PALETTE["ink"])

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")
    return {"n_parcels": n_parcels, "n_layers": n_layers}


# ==============================================================================
# 5. RADIAL POLAR GROUPED BARS + CENTER INSET AVERAGE (NeuroCogMap Fig. 3f)
# ==============================================================================

def plot_radial_polar_grouped_bars(
    fig: plt.Figure,
    rect: Tuple[float, float, float, float],
    benchmarks: Sequence[str],
    scores_by_method: Mapping[str, Sequence[float]],
    method_colors: Sequence[str],
    *,
    errs_by_method: Optional[Mapping[str, Sequence[float]]] = None,
    title: str = "",
    r_inner: float = 0.62,
    font_size: float = 5.4,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 3f Polar Grouped AUROC Chart with Nested Center `Overall Average`
    Bar Inset cleanly separated inside a generous white center donut!
    """
    ax_p = fig.add_axes(list(rect), projection="polar")
    ax_p.set_theta_zero_location("N")
    ax_p.set_theta_direction(-1)

    n_bench = len(benchmarks)
    methods = list(scores_by_method.keys())
    n_m = len(methods)
    sector_w = 2.0 * np.pi / n_bench
    bar_span = sector_w * 0.68
    bar_w = bar_span / n_m

    # Soft alternating pastel sector wedges
    wedge_tints = ["#F4F7FA", "#FAF6EE", "#F3F8F5", "#FAF2F5", "#F5F3FA", "#F2F8F8"]
    for b_idx in range(n_bench):
        th0 = b_idx * sector_w - 0.5 * sector_w
        ax_p.bar(
            th0 + 0.5 * sector_w, 1.06, width=sector_w, bottom=r_inner,
            color=wedge_tints[b_idx % len(wedge_tints)], edgecolor="#D5DCE4",
            linewidth=0.45, alpha=0.55, zorder=0,
        )

    # Clean white circular center halo guaranteeing zero bar collision with inset!
    th_full = np.linspace(0.0, 2.0 * np.pi, 180)
    ax_p.fill(th_full, np.full_like(th_full, r_inner), color="#FFFFFF", zorder=1)
    ax_p.plot(th_full, np.full_like(th_full, r_inner), color="#94A3B8", lw=0.60, zorder=2)

    # Concentric guide rings at 0.25, 0.50, 0.75, 1.00
    for rv in (0.25, 0.50, 0.75, 1.00):
        ax_p.plot(th_full, np.full_like(th_full, r_inner + rv), color="#CBD5E1", lw=0.45, ls="--", zorder=1)
        ax_p.text(
            np.deg2rad(90), r_inner + rv, f"{rv:.2f}",
            ha="center", va="center", fontsize=font_size - 1.0, color="#475569",
            bbox=dict(boxstyle="round,pad=0.05", fc="#FFFFFF", ec="none", alpha=0.82),
            zorder=6,
        )

    # Grouped polar bars with crisp charcoal edges
    for b_idx, bname in enumerate(benchmarks):
        center_th = b_idx * sector_w
        offsets = np.linspace(-0.5 * bar_span + 0.5 * bar_w, 0.5 * bar_span - 0.5 * bar_w, n_m)
        for m_idx, mname in enumerate(methods):
            val = float(scores_by_method[mname][b_idx])
            col = method_colors[m_idx % len(method_colors)]
            th = center_th + offsets[m_idx]
            ax_p.bar(
                th, val, width=bar_w * 0.86, bottom=r_inner,
                color=col, edgecolor="#1F2937", linewidth=0.48, zorder=3,
            )
            if errs_by_method and mname in errs_by_method:
                ev = float(errs_by_method[mname][b_idx])
                ax_p.plot(
                    [th, th], [r_inner + max(0.0, val - ev), r_inner + val + ev],
                    color="#1F2937", lw=0.55, zorder=4,
                )
        ax_p.text(
            center_th, r_inner + 1.16, bname,
            ha="center", va="center", fontsize=font_size - 0.2, fontweight="bold",
            color=EXP_PALETTE["ink"],
            bbox=dict(boxstyle="round,pad=0.08", fc="#FFFFFF", ec="none", alpha=0.95),
            zorder=6,
        )

    ax_p.set_ylim(0.0, r_inner + 1.36)
    ax_p.set_xticks([])
    ax_p.set_yticks([])
    ax_p.spines["polar"].set_linewidth(0.75)
    ax_p.spines["polar"].set_edgecolor("#4B5563")
    ax_p.grid(False)
    if title:
        ax_p.text(
            0.5, 1.04, title, transform=ax_p.transAxes,
            ha="center", va="bottom", fontsize=font_size + 0.8, fontweight="bold",
            color=EXP_PALETTE["ink"],
        )

    # Nested rectangular `Overall Average` bar chart strictly inside the `r_inner` circle!
    x0, y0, w, h = rect
    iw, ih = w * 0.152, h * 0.132
    ax_in = fig.add_axes([x0 + 0.5 * (w - iw) + 0.018 * w, y0 + 0.5 * (h - ih) - 0.004 * h, iw, ih])
    ax_in.set_facecolor("#FFFFFF")
    means = [float(np.mean(scores_by_method[m])) for m in methods]
    xs_m = np.arange(n_m)
    for m_idx, (mv, col) in enumerate(zip(means, method_colors)):
        ax_in.bar(
            xs_m[m_idx], mv, width=0.70, color=col,
            edgecolor="#1F2937", linewidth=0.48, zorder=3,
        )
    ax_in.set_ylim(0.0, 1.05)
    ax_in.set_xticks([])
    ax_in.set_yticks([0.0, 0.5, 1.0])
    ax_in.tick_params(axis="y", labelsize=font_size - 1.3, length=1.6, width=0.45, pad=1.0)
    ax_in.spines["top"].set_visible(False)
    ax_in.spines["right"].set_visible(False)
    ax_in.spines["left"].set_linewidth(0.55)
    ax_in.spines["bottom"].set_linewidth(0.55)
    ax_in.grid(False)
    ax_in.text(
        0.5, 1.06, "Overall Avg.", transform=ax_in.transAxes,
        ha="center", va="bottom", fontsize=font_size - 0.7, fontweight="bold",
        color=EXP_PALETTE["ink"],
    )
    return {"ax_polar": ax_p, "ax_inset": ax_in, "overall_means": means}


# ==============================================================================
# 6. SHADED HALF-PLANE 95% CI FOREST SHIFT PLOT (NeuroCogMap Fig. 3c-d)
# ==============================================================================

def plot_ci_forest_shift(
    ax,
    labels: Sequence[str],
    means: Sequence[float],
    ci_half: Sequence[float],
    *,
    sig_stars: Optional[Sequence[str]] = None,
    pos_color: str = "#5C9192",
    neg_color: str = "#C7A659",
    pos_bg: str = "#F0F8F1",
    neg_bg: str = "#FDF1F3",
    ylabel: str = "Activation diff.\n(Truthful − Halluc.)",
    legend_labels: Tuple[str, str] = ("Truthful > Halluc.", "Halluc. > Truthful"),
    font_size: float = 5.4,
) -> Dict[str, Any]:
    """NeuroCogMap Fig. 3c–d shaded positive/negative half-plane 95% CI forest plot."""
    x = np.arange(len(labels))
    m = np.asarray(means, dtype=float)
    e = np.asarray(ci_half, dtype=float)
    ymin = min(-10.0, float(np.min(m - e)) * 1.28)
    ymax = max(10.0, float(np.max(m + e)) * 1.32)

    ax.axhspan(0.0, ymax, facecolor=pos_bg, edgecolor="none", zorder=0)
    ax.axhspan(ymin, 0.0, facecolor=neg_bg, edgecolor="none", zorder=0)
    ax.axhline(0.0, color="#4B5563", lw=0.75, zorder=1)

    for i in range(len(labels)):
        col = pos_color if m[i] >= 0 else neg_color
        ax.errorbar(
            x[i], m[i], yerr=e[i], fmt="o", markersize=3.8,
            color=col, markeredgecolor="#1F2937", markeredgewidth=0.45,
            ecolor="#2D3139", elinewidth=0.80, capsize=2.2, capthick=0.70, zorder=3,
        )
        if sig_stars and sig_stars[i]:
            y_txt = (m[i] + e[i] + 0.035 * (ymax - ymin)) if m[i] >= 0 else (m[i] - e[i] - 0.055 * (ymax - ymin))
            ax.text(
                x[i], y_txt, sig_stars[i], ha="center", va="center",
                fontsize=font_size - 0.5, fontweight="bold", color="#1F2937", zorder=4,
            )

    # Compact legend in top-right open area
    h_pos = ax.scatter([], [], s=18, color=pos_color, edgecolors="#1F2937", linewidths=0.4, label=legend_labels[0])
    h_neg = ax.scatter([], [], s=18, color=neg_color, edgecolors="#1F2937", linewidths=0.4, label=legend_labels[1])
    ax.legend(
        handles=[h_pos, h_neg], loc="upper right", frameon=True,
        facecolor="#FFFFFF", edgecolor="#D1D5DB", framealpha=0.90,
        fontsize=font_size - 0.6, handletextpad=0.35, borderpad=0.28, labelspacing=0.22,
    )

    ax.set_xlim(-0.6, len(labels) - 0.4)
    ax.set_ylim(ymin, ymax)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=38, ha="right", fontsize=font_size - 0.3)
    ax.set_ylabel(ylabel, fontsize=font_size + 0.2, fontweight="bold", color=EXP_PALETTE["ink"])
    ax.tick_params(axis="y", labelsize=font_size - 0.2, length=2.2, width=0.6)
    ax.tick_params(axis="x", length=2.0, width=0.6, pad=1.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_linewidth(0.70)
    ax.spines["bottom"].set_linewidth(0.70)
    ax.grid(False)
    return {"ymin": ymin, "ymax": ymax}


# ==============================================================================
# 7. MIRRORED BI-DIRECTIONAL CORRESPONDENCE BAR CHART (NeuroCogMap Fig. 5c)
# ==============================================================================

def plot_mirrored_correspondence_bars(
    ax,
    groups: Sequence[str],
    top10_vals: Sequence[float],
    bot10_vals: Sequence[float],
    judge_scores: Sequence[float],
    partial_frac: Sequence[float],
    *,
    sig_stars: Optional[Sequence[str]] = None,
    font_size: float = 5.2,
    seed: int = 7,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 5c Mirrored Up-Down Chart:
      - Upper half (+y): Top-10 (teal) vs Bottom-10 (ochre) Semantic Similarity + paired parcel lines + stars
      - Lower half (-y): Inverted Mean LLM Judge Score stacked into Partial-match % vs None-match %
    """
    rng = np.random.default_rng(seed)
    n = len(groups)
    x = np.arange(n, dtype=float)
    bw = 0.33
    c_top = "#6A9E9F"
    c_bot = "#DFC785"

    # Zero divider
    ax.axhline(0.0, color="#1F2937", lw=0.95, zorder=4)

    for i in range(n):
        t_v = float(top10_vals[i])
        b_v = float(bot10_vals[i])
        # Upper paired bars
        ax.bar(x[i] - 0.5 * bw, t_v, width=bw, color=c_top, edgecolor="#1F2937", lw=0.55, zorder=3,
               label="Top-10" if i == 0 else None)
        ax.bar(x[i] + 0.5 * bw, b_v, width=bw, color=c_bot, edgecolor="#1F2937", lw=0.55, zorder=3,
               label="Bottom-10" if i == 0 else None)
        # Subtle paired parcel trajectories behind/above bar tops
        for _ in range(7):
            p1 = t_v + rng.normal(0.0, 0.032)
            p2 = b_v + rng.normal(0.0, 0.032)
            ax.plot([x[i] - 0.5 * bw, x[i] + 0.5 * bw], [p1, p2],
                    color="#94A3B8", lw=0.40, alpha=0.45, zorder=2)
        if sig_stars and sig_stars[i]:
            y_br = max(t_v, b_v) + 0.048
            ax.plot([x[i] - 0.5 * bw, x[i] - 0.5 * bw, x[i] + 0.5 * bw, x[i] + 0.5 * bw],
                    [y_br - 0.012, y_br, y_br, y_br - 0.012], color="#374151", lw=0.55, zorder=4)
            ax.text(
                x[i], y_br + 0.006, sig_stars[i], ha="center", va="bottom",
                fontsize=font_size - 0.6, fontweight="bold", color="#1F2937",
                bbox=dict(boxstyle="round,pad=0.04", fc="#FFFFFF", ec="none", alpha=0.94),
                zorder=5,
            )

        # Lower inverted stacked bar (None-match near 0, Partial-match below it)
        j_tot = float(judge_scores[i])
        pf = float(np.clip(partial_frac[i], 0.0, 1.0))
        h_none = j_tot * (1.0 - pf)
        h_part = j_tot * pf
        ax.bar(x[i], -h_none, width=0.56, bottom=0.0, color=c_bot, edgecolor="#1F2937", lw=0.55, zorder=3)
        ax.bar(x[i], -h_part, width=0.56, bottom=-h_none, color=c_top, edgecolor="#1F2937", lw=0.55, zorder=3)
        if h_part >= 0.08:
            ax.text(x[i], -h_none - 0.5 * h_part, f"{int(round(pf * 100))}%",
                    ha="center", va="center", fontsize=font_size - 0.7, color="#111111", zorder=5)
        ax.text(x[i], -j_tot - 0.025, f"{j_tot:.2f}", ha="center", va="top",
                fontsize=font_size - 0.6, color="#374151", zorder=5)

        # Crisp white pill label on center axis
        ax.text(
            x[i], 0.018, groups[i], ha="center", va="bottom",
            fontsize=font_size - 0.6, fontweight="bold", color="#111111",
            bbox=dict(boxstyle="round,pad=0.10", fc="#FFFFFF", ec="#94A3B8", lw=0.4, alpha=0.92),
            zorder=6,
        )

    ax.set_xlim(-0.62, n - 0.38)
    ax.set_ylim(-0.58, 0.65)
    ax.set_xticks([])
    yticks = [-0.45, -0.30, -0.15, 0.0, 0.15, 0.30, 0.45]
    ax.set_yticks(yticks)
    ax.set_yticklabels([f"{abs(t):.2f}" for t in yticks], fontsize=font_size - 0.3)
    ax.set_ylabel("Judge Score (↓)  |  Sem. Sim. (↑)", fontsize=font_size + 0.1, fontweight="bold", color=EXP_PALETTE["ink"])
    ax.legend(
        loc="upper right", ncol=2, frameon=True, facecolor="#FFFFFF",
        edgecolor="#D1D5DB", fontsize=font_size - 0.6, handlelength=1.1,
        columnspacing=0.8, borderpad=0.25,
    )
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_linewidth(0.70)
    ax.grid(False)
    return {"n_groups": n}


# ==============================================================================
# 8. PAIRED HUMAN <-> MODEL SPLIT LOWER-TRIANGLE RSA STRIP (NeuroCogMap Fig. 5e)
# ==============================================================================

def plot_split_lower_triangle_rsa_pair(
    axes_top: Sequence[Any],
    axes_bot: Sequence[Any],
    network_titles: Sequence[str],
    human_mats: Sequence[np.ndarray],
    model_mats: Sequence[np.ndarray],
    r_vals: Sequence[float],
    p_vals: Sequence[str],
    *,
    bracket_specs: Optional[Sequence[Sequence[Tuple[str, int, int]]]] = None,
    cmap: Any = "vik",
    vmin: float = -0.15,
    vmax: float = 1.0,
    font_size: float = 5.1,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 5e Paired Human (top) <-> NeuroCogMap (bottom) lower-triangle
    RSA matrices with hierarchical anatomical left brackets and vertical `↕ r, P` arrows!
    """
    cmap_obj = _resolve_cmap(cmap)
    for idx, (ax_t, ax_b, net_name, hm, mm, rv, pv) in enumerate(
        zip(axes_top, axes_bot, network_titles, human_mats, model_mats, r_vals, p_vals)
    ):
        for row_idx, (ax, mat) in enumerate(((ax_t, hm), (ax_b, mm))):
            n = mat.shape[0]
            masked = np.ma.array(mat, mask=np.triu(np.ones((n, n), dtype=bool), k=1))
            edges = np.arange(n + 1, dtype=float)
            ax.pcolormesh(
                edges, edges, masked, cmap=cmap_obj, vmin=vmin, vmax=vmax,
                shading="flat", edgecolors="#FFFFFF", linewidth=0.35, rasterized=False,
            )
            ax.set_xlim(0, n)
            ax.set_ylim(n, 0)
            ax.set_aspect("equal")
            ax.set_xticks([])
            ax.set_yticks([])
            ax.grid(False)
            for sp in ax.spines.values():
                sp.set_visible(False)

            # Anatomical left bracket labels (e.g. ParOper, PFCl, pCunPCC)
            if bracket_specs and idx < len(bracket_specs):
                for blbl, i0, i1 in bracket_specs[idx]:
                    bx = -0.35
                    ax.plot([bx, bx], [i0 + 0.15, i1 + 0.85], color="#374151", lw=0.65, clip_on=False)
                    ax.plot([bx, bx + 0.18], [i0 + 0.15, i0 + 0.15], color="#374151", lw=0.65, clip_on=False)
                    ax.plot([bx, bx + 0.18], [i1 + 0.85, i1 + 0.85], color="#374151", lw=0.65, clip_on=False)
                    ax.text(
                        bx - 0.22, 0.5 * (i0 + i1 + 1.0), blbl,
                        ha="right", va="center", fontsize=font_size - 0.5,
                        color=EXP_PALETTE["ink"], clip_on=False,
                        bbox=dict(boxstyle="round,pad=0.05", fc="#FFFFFF", ec="none", alpha=0.95),
                        zorder=6,
                    )

            if row_idx == 0:
                ax.text(
                    0.5, 1.05, net_name, transform=ax.transAxes,
                    ha="center", va="bottom", fontsize=font_size + 0.3, fontweight="bold",
                    color=EXP_PALETTE["ink"],
                )
            else:
                ax.text(
                    0.5, -0.06, "Parcels", transform=ax.transAxes,
                    ha="center", va="top", fontsize=font_size - 0.4, color=EXP_PALETTE["ink_sub"],
                )

        # Vertical double-headed correlation arrow centered in the gap below ax_t
        ax_t.annotate(
            "", xy=(0.50, -0.04), xytext=(0.50, -0.36),
            xycoords="axes fraction", textcoords="axes fraction",
            arrowprops=dict(arrowstyle="<->", color="#4B5563", lw=1.05),
            annotation_clip=False,
        )
        ax_t.text(
            0.57, -0.20, f"r = {rv:.3f}\nP = {pv}",
            transform=ax_t.transAxes, ha="left", va="center",
            fontsize=font_size - 0.4, fontweight="bold", color=EXP_PALETTE["ink"],
            clip_on=False,
        )

    # Row group labels on the far-left axes
    axes_top[0].text(-0.46, 0.5, "Human", transform=axes_top[0].transAxes, rotation=90,
                     ha="center", va="center", fontsize=font_size + 0.6, fontweight="bold",
                     color=EXP_PALETTE["ink"], clip_on=False)
    axes_bot[0].text(-0.46, 0.5, "NeuroCogMap", transform=axes_bot[0].transAxes, rotation=90,
                     ha="center", va="center", fontsize=font_size + 0.6, fontweight="bold",
                     color=EXP_PALETTE["ink"], clip_on=False)
    return {"n_networks": len(network_titles)}


# ==============================================================================
# 9. ISOMETRIC 3D LAYER STACK & 4-TIER COGNITIVE PYRAMID (NeuroCogMap Fig. 1c/3a)
# ==============================================================================

def plot_isometric_layer_stack(
    ax,
    n_planes: int = 6,
    *,
    title: str = "LLM Layers",
    fills: Optional[Sequence[str]] = None,
    font_size: float = 5.6,
) -> Dict[str, Any]:
    """Pure-vector tilted isometric stacked Transformer layer sheets (NeuroCogMap Fig. 1c)."""
    pal = list(fills) if fills else ["#F4F6F9", "#EDF1F6", "#E6ECF3", "#DFE7F0", "#D7E1EC", "#CFDBE8"]
    y_vals = np.linspace(0.14, 0.72, n_planes)
    for idx, y0 in enumerate(y_vals):
        # Tilted isometric parallelogram
        poly = np.array([
            [0.14, y0],
            [0.72, y0],
            [0.86, y0 + 0.13],
            [0.28, y0 + 0.13],
        ])
        ax.add_patch(mpatches.Polygon(
            poly, closed=True, facecolor=pal[idx % len(pal)],
            edgecolor="#4B5563", linewidth=0.72, alpha=0.94, zorder=2 + idx,
        ))
    # Vertical flow arrow & side label
    ax.annotate("", xy=(0.50, 0.04), xytext=(0.50, 0.14),
                arrowprops=dict(arrowstyle="-|>", color="#374151", lw=0.9))
    ax.annotate("", xy=(0.50, 0.85), xytext=(0.50, 0.94),
                arrowprops=dict(arrowstyle="<|-", color="#374151", lw=0.9))
    ax.text(0.50, 0.96, "Input Corpus", ha="center", va="bottom",
            fontsize=font_size - 0.3, color=EXP_PALETTE["ink_sub"])
    ax.text(0.92, 0.48, title, ha="center", va="center", rotation=-90,
            fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.04)
    ax.axis("off")
    return {"n_planes": n_planes}


def plot_isometric_hierarchy_pyramid(
    ax,
    tiers: Optional[Sequence[Tuple[str, str]]] = None,
    *,
    font_size: float = 5.6,
) -> Dict[str, Any]:
    """
    NeuroCogMap Fig. 1c & Fig. 3a 4-tier tilted isometric cognitive hierarchy diamond
    strata (`Perception` -> `Representation` -> `Abstraction` -> `Application`)!
    """
    spec = list(tiers) if tiers else [
        ("Perception\nLayer", "#B9D7B7"),
        ("Representation\nLayer", "#EAE0B2"),
        ("Abstraction\nLayer", "#E6BAC6"),
        ("Application\nLayer", "#B6D4D6"),
    ]
    n = len(spec)
    y_centers = np.linspace(0.20, 0.78, n)
    half_ws = np.linspace(0.38, 0.25, n)
    half_hs = np.linspace(0.14, 0.10, n)

    for idx, ((lbl, col), yc, hw, hh) in enumerate(zip(spec, y_centers, half_ws, half_hs)):
        xc = 0.42
        # Soft side-thickness extrusion rim
        rim = np.array([
            [xc - hw, yc], [xc, yc - hh], [xc + hw, yc],
            [xc + hw, yc - 0.025], [xc, yc - hh - 0.025], [xc - hw, yc - 0.025],
        ])
        ax.add_patch(mpatches.Polygon(
            rim, closed=True, facecolor="#94A3B8", edgecolor="#374151",
            linewidth=0.50, alpha=0.55, zorder=2 * idx + 1,
        ))
        # Top tilted diamond face
        top = np.array([
            [xc, yc + hh], [xc + hw, yc], [xc, yc - hh], [xc - hw, yc],
        ])
        ax.add_patch(mpatches.Polygon(
            top, closed=True, facecolor=col, edgecolor="#2D3139",
            linewidth=0.80, alpha=0.95, zorder=2 * idx + 2,
        ))
        # Clean right-hand label with short leader line
        ax.plot([xc + hw * 0.78, 0.80], [yc, yc], color="#64748B", lw=0.60, ls="--", zorder=2 * idx + 3)
        ax.text(
            0.82, yc, lbl, ha="left", va="center",
            fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"],
            linespacing=1.08, zorder=2 * idx + 4,
        )

    # Vertical dashed axis arrow through the pyramid center
    ax.annotate("", xy=(0.42, 0.94), xytext=(0.42, 0.05),
                arrowprops=dict(arrowstyle="-|>", color="#475569", lw=0.85, ls="--"), zorder=1)
    ax.set_xlim(0.0, 1.24)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")
    return {"n_tiers": n}


# ==============================================================================
# 10. NEURIPS ORAL MoE FIG. 1 SUITE: VENN REPULSION + 2,500-PT 3-ARM t-SNE
# ==============================================================================

def plot_venn_specialization_contrast(ax, *, font_size: float = 5.6) -> Dict[str, Any]:
    """NeurIPS'25 Oral MoE Fig. 1 conceptual Venn overlap -> repulsion contrast (true circles!)."""
    c_e1, c_e2, c_e3 = "#B87A82", "#E3C288", "#88A89A"

    # Aspect-true coordinate box [0, 1] x [0, 2.2] so circles stay perfectly circular!
    # Bottom panel box: Experts Before Train (overlapping circles)
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.05, 0.06), 0.90, 0.86, boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#FBFBFD", edgecolor="#CBD5E1", lw=0.75, zorder=1,
    ))
    ax.text(0.50, 0.96, "Experts Before Train", ha="center", va="bottom",
            fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    for (cx, cy, col) in ((0.39, 0.56, c_e3), (0.61, 0.54, c_e2), (0.50, 0.35, c_e1)):
        ax.add_patch(mpatches.Circle(
            (cx, cy), 0.21, facecolor=col, edgecolor="#374151",
            lw=0.80, ls="--", alpha=0.46, zorder=2,
        ))

    # Upward transition block arrow
    ax.annotate(
        "", xy=(0.50, 1.24), xytext=(0.50, 1.07),
        arrowprops=dict(arrowstyle="-|>", color="#7C2D3A", lw=2.2, mutation_scale=11), zorder=4,
    )

    # Top panel box: Experts After Train (repelled separated circles + curved repulsion arrows)
    ax.add_patch(mpatches.FancyBboxPatch(
        (0.05, 1.26), 0.90, 0.86, boxstyle="round,pad=0.02,rounding_size=0.06",
        facecolor="#FBFBFD", edgecolor="#CBD5E1", lw=0.75, zorder=1,
    ))
    ax.text(0.50, 2.16, "Experts After Train", ha="center", va="bottom",
            fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    centers_after = ((0.28, 1.84, c_e3), (0.72, 1.84, c_e2), (0.50, 1.49, c_e1))
    for (cx, cy, col) in centers_after:
        ax.add_patch(mpatches.Circle(
            (cx, cy), 0.185, facecolor=col, edgecolor="#374151",
            lw=0.80, ls="--", alpha=0.58, zorder=2,
        ))
    # Outward repulsion arrows from center (0.50, 1.72)
    for dx, dy in ((-0.14, 0.08), (0.14, 0.08), (0.0, -0.15)):
        ax.annotate(
            "", xy=(0.50 + dx, 1.72 + dy), xytext=(0.50, 1.72),
            arrowprops=dict(arrowstyle="-|>", color="#8B2635", lw=1.35, mutation_scale=8), zorder=5,
        )

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 2.28)
    ax.set_aspect("equal")
    ax.axis("off")
    return {"mode": "venn_repulsion"}


def plot_dense_3arm_tsne(
    ax,
    *,
    n_per_expert: int = 800,
    seed: int = 2025,
    font_size: float = 5.6,
) -> Dict[str, Any]:
    """
    NeurIPS'25 Oral MoE Fig. 1 High-Density 2,400-Point 3-Expert t-SNE Token Embedding:
    Bottom overlapping collapsed cloud (`OVERLAP`) morphing into top 3 sweeping
    radially separated specialization arms (`Expert 29`, `Expert 44`, `Expert 61`).
    """
    rng = np.random.default_rng(seed)
    c_e29, c_e44, c_e61 = "#B85D68", "#DFB35B", "#5A7D8C"

    # Bottom collapsed overlap cloud centered at (0.08, -0.58)
    b_cx, b_cy = 0.08, -0.56
    for idx, (col, ang, spread_r) in enumerate((
        (c_e29, np.deg2rad(165), 0.28),
        (c_e44, np.deg2rad(35), 0.26),
        (c_e61, np.deg2rad(-72), 0.30),
    )):
        t = rng.beta(1.5, 2.8, size=n_per_expert // 2)
        bx = b_cx + spread_r * t * np.cos(ang) + rng.normal(0.0, 0.13, size=n_per_expert // 2)
        by = b_cy + spread_r * t * np.sin(ang) + rng.normal(0.0, 0.12, size=n_per_expert // 2)
        ax.scatter(bx, by, s=1.8, color=col, alpha=0.52, edgecolors="none", zorder=2, rasterized=False)

    # Dashed burgundy OVERLAP ellipse
    ax.add_patch(mpatches.Ellipse(
        (b_cx, b_cy + 0.02), width=0.74, height=0.38, angle=-8,
        facecolor="none", edgecolor="#7C1D2E", lw=1.25, ls="--", zorder=4,
    ))
    ax.text(
        -0.56, -0.84, "OVERLAP", ha="center", va="center",
        fontsize=font_size + 0.8, fontweight="bold", color="#7C1D2E",
        bbox=dict(boxstyle="round,pad=0.08", fc="#FFFFFF", ec="none", alpha=0.95),
        zorder=6,
    )
    ax.annotate(
        "", xy=(b_cx - 0.34, b_cy - 0.04), xytext=(-0.44, -0.76),
        arrowprops=dict(arrowstyle="-|>", color="#7C1D2E", lw=0.95, connectionstyle="arc3,rad=-0.22"),
        zorder=5,
    )

    # Top 3 sweeping separated specialization arms emerging from (0.04, 0.18)
    t_cx, t_cy = 0.05, 0.16
    arm_specs = [
        ("Expert 29", c_e29, np.deg2rad(145), 0.86, 0.14),
        ("Expert 44", c_e44, np.deg2rad(42),  0.78, -0.10),
        ("Expert 61", c_e61, np.deg2rad(-48), 0.52, 0.06),
    ]
    for ename, col, base_ang, length, curve_k in arm_specs:
        r = rng.beta(1.8, 1.4, size=n_per_expert) * length
        # Curved fan wing + slight angular widening at tip
        ang = base_ang + curve_k * (r / length) + rng.normal(0.0, 0.065 + 0.05 * (r / length), size=n_per_expert)
        tx = t_cx + r * np.cos(ang) + rng.normal(0.0, 0.024, size=n_per_expert)
        ty = t_cy + r * np.sin(ang) + rng.normal(0.0, 0.024, size=n_per_expert)
        ax.scatter(tx, ty, s=1.9, color=col, alpha=0.62, edgecolors="none", label=ename, zorder=3, rasterized=False)

    # Bold curved transition arrow from OVERLAP cloud up to 3 specialized arms
    ax.annotate(
        "", xy=(-0.03, 0.06), xytext=(0.02, -0.34),
        arrowprops=dict(arrowstyle="-|>", color="#7C1D2E", lw=2.3, mutation_scale=13,
                        connectionstyle="arc3,rad=-0.12"),
        zorder=6,
    )
    ax.text(
        -0.55, -0.15, "Specialize Token\nAssignment (ℒo)",
        ha="center", va="center", fontsize=font_size - 0.1, fontweight="bold", fontstyle="italic",
        color="#7C1D2E",
        bbox=dict(boxstyle="round,pad=0.22", fc="#FAF4F5", ec="#D4B5BA", lw=0.65, alpha=0.96),
        zorder=7,
    )

    ax.set_xlim(-1.02, 0.96)
    ax.set_ylim(-1.02, 0.96)
    ax.set_xticks([-1.0, -0.5, 0.0, 0.5])
    ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax.tick_params(labelsize=font_size - 0.5, length=2.0, width=0.55)
    ax.set_xlabel("t-SNE Dimension 1", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"], labelpad=2.0)
    ax.set_ylabel("t-SNE Dimension 2", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"], labelpad=2.0)
    ax.grid(True, color="#E8ECF2", lw=0.45, ls="--", zorder=0)
    ax.legend(
        loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#D1D5DB",
        fontsize=font_size - 0.5, markerscale=3.2, handletextpad=0.25, borderpad=0.28,
    )
    for sp in ("top", "right"):
        ax.spines[sp].set_linewidth(0.55)
        ax.spines[sp].set_edgecolor("#CBD5E1")
    for sp in ("left", "bottom"):
        ax.spines[sp].set_linewidth(0.75)
        ax.spines[sp].set_edgecolor("#4B5563")
    return {"n_points": int(n_per_expert * 3 + (n_per_expert // 2) * 3)}


# ==============================================================================
# 11. AUTHENTIC ROUGIER FIG. 3 DYNAMICAL SYSTEM: PAPER vs. TALK REDESIGN
# ==============================================================================

def plot_rougier_paper_vs_talk_dynamical(
    ax_paper,
    ax_talk,
    *,
    n_trajectories: int = 210,
    seed: int = 14,
    font_size: float = 5.6,
) -> Dict[str, Any]:
    """
    Faithful Rougier et al. (PLOS Comp Biol 2014, Rule 3 / Fig. 3) Paper vs. Talk:
      - Left (`Paper`): 210 fine trajectories separating between two attractors + dense ticks + small origin zoom inset
      - Right (`Talk` / `Mobile`): 7 bold exemplar trajectories + dashed separatrix + enlarged cream zoom inset + minimal 0/1 ticks!
    """
    rng = np.random.default_rng(seed)

    def _sim_traj(x0: float, y0: float, n_steps: int = 80) -> Tuple[np.ndarray, np.ndarray]:
        # Faithful Rougier Fig. 3 dual-attractor saddle sweeping toward (0,1), (1,1), (1,0)
        t = np.linspace(0.0, 1.0, n_steps)
        s = x0 - y0
        if abs(s) < 1e-4:
            prog = t ** 0.78
            return x0 + (1.0 - x0) * prog, y0 + (1.0 - y0) * prog
        # Progress along diagonal before sharply peeling out toward (0, 1) or (1, 0)
        peel = np.clip((abs(s) / 0.042) ** 0.58, 0.06, 1.15)
        u = 0.5 * (x0 + y0) + (0.98 - 0.5 * (x0 + y0)) * (t ** 0.76)
        div = np.sign(s) * peel * (0.35 * (t ** 1.8) + 0.68 * (t ** 3.6))
        xs = u + div * 0.92
        ys = u - div * 0.92
        xs[0], ys[0] = x0, y0
        # Stop trajectory smoothly where it leaves [0, 1]^2 instead of sliding along border
        inside = (xs >= 0.0) & (xs <= 1.0) & (ys >= 0.0) & (ys <= 1.0)
        if not np.all(inside):
            first_out = int(np.argmax(~inside))
            if first_out > 1:
                xs = xs[:first_out + 1]
                ys = ys[:first_out + 1]
        return np.clip(xs, 0.0, 1.0), np.clip(ys, 0.0, 1.0)

    c_blue = "#2B5B84"
    c_red = "#B84A55"

    # ---- LEFT: JOURNAL PAPER MODE (210 fine trajectories + detailed axes + small inset) ----
    in_pts_x, in_pts_y, in_cols = [], [], []
    for k in range(n_trajectories):
        u0 = rng.uniform(0.08, 0.22)
        d0 = rng.uniform(-0.045, 0.045)
        x0, y0 = u0 + d0, u0 - d0
        xs, ys = _sim_traj(x0, y0)
        col = c_red if abs(d0) < 0.011 else c_blue
        ax_paper.plot(xs, ys, color=col, lw=0.45, alpha=0.38, zorder=2)
        in_pts_x.append(x0)
        in_pts_y.append(y0)
        in_cols.append(col)

    ax_paper.set_xlim(0.0, 1.0)
    ax_paper.set_ylim(0.0, 1.0)
    ax_paper.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_paper.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax_paper.tick_params(labelsize=font_size - 0.3, length=2.2, width=0.6)
    ax_paper.set_xlabel("x position", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_paper.set_ylabel("y position", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_paper.text(0.50, 1.03, f"{n_trajectories} trajectories (dense paper view)",
                  transform=ax_paper.transAxes, ha="center", va="bottom",
                  fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_paper.grid(True, color="#E8ECF2", lw=0.45, ls="--", zorder=0)

    # Small bottom-left zoom inset on Paper plot
    ins_p = ax_paper.inset_axes([0.05, 0.05, 0.28, 0.28])
    ins_p.set_facecolor("#FFFFFF")
    for k in range(0, n_trajectories, 2):
        xs, ys = _sim_traj(in_pts_x[k], in_pts_y[k])
        ins_p.plot(xs, ys, color=in_cols[k], lw=0.45, alpha=0.45)
    ins_p.scatter(in_pts_x[::3], in_pts_y[::3], s=5.0, c=in_cols[::3], edgecolors="#FFFFFF", linewidths=0.25, zorder=4)
    ins_p.set_xlim(0.06, 0.24)
    ins_p.set_ylim(0.06, 0.24)
    ins_p.set_xticks([])
    ins_p.set_yticks([])
    for sp in ins_p.spines.values():
        sp.set_linewidth(0.65)
        sp.set_edgecolor("#374151")

    # ---- RIGHT: ORAL TALK / MOBILE MODE (7 bold exemplars + separatrix + large warm inset) ----
    exemplars = [
        (0.11, 0.17, c_blue, "-"),
        (0.13, 0.16, c_blue, "-"),
        (0.145, 0.155, c_red, "-"),
        (0.15, 0.15, c_red, "--"),  # Critical separatrix!
        (0.16, 0.148, c_red, "-"),
        (0.175, 0.14, c_blue, "-"),
        (0.19, 0.13, c_blue, "-"),
    ]
    for x0, y0, col, ls in exemplars:
        xs, ys = _sim_traj(x0, y0)
        ax_talk.plot(xs, ys, color=col, lw=1.65 if ls == "-" else 1.45, ls=ls, zorder=3)

    ax_talk.set_xlim(0.0, 1.0)
    ax_talk.set_ylim(0.0, 1.0)
    ax_talk.set_xticks([0.0, 1.0])
    ax_talk.set_yticks([0.0, 1.0])
    ax_talk.set_xticklabels(["0", "1"], fontsize=font_size + 1.4, fontweight="bold")
    ax_talk.set_yticklabels(["0", "1"], fontsize=font_size + 1.4, fontweight="bold")
    ax_talk.set_xlabel("x position", fontsize=font_size + 1.6, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_talk.set_ylabel("y position", fontsize=font_size + 1.6, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_talk.text(0.50, 1.03, "7 exemplars + separatrix (talk / mobile)",
                 transform=ax_talk.transAxes, ha="center", va="bottom",
                 fontsize=font_size + 0.6, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_talk.spines["top"].set_visible(False)
    ax_talk.spines["right"].set_visible(False)
    ax_talk.spines["left"].set_linewidth(1.1)
    ax_talk.spines["bottom"].set_linewidth(1.1)
    ax_talk.grid(False)

    # Large warm-cream zoom inset highlighting the initial-condition separation!
    ins_t = ax_talk.inset_axes([0.04, 0.04, 0.48, 0.48])
    ins_t.set_facecolor("#FAF6E6")
    for x0, y0, col, ls in exemplars:
        xs, ys = _sim_traj(x0, y0)
        ins_t.plot(xs, ys, color=col, lw=1.45, ls=ls, zorder=3)
        if col == c_red:
            ins_t.scatter([x0], [y0], s=26, color=c_red, edgecolors="#FFFFFF", linewidths=0.6, zorder=5)
    ins_t.set_xlim(0.09, 0.22)
    ins_t.set_ylim(0.09, 0.22)
    ins_t.set_xticks([])
    ins_t.set_yticks([])
    for sp in ins_t.spines.values():
        sp.set_linewidth(0.85)
        sp.set_edgecolor("#374151")

    return {"n_paper_traj": n_trajectories, "n_talk_exemplars": len(exemplars)}


# ==============================================================================
# 12. GRAD-CAM CONTROLLED `CATEGORY x METHOD` ATTRIBUTION GRID (Grad-CAM Fig. 1)
# ==============================================================================

def _draw_cat_dog_scene_contours(ax, *, alpha: float = 0.78, color: str = "#1F2937") -> None:
    """Clean pure-vector dual-subject scene (Cat left, Dog right) for controlled attribution."""
    # Cat head + pointed ears (left: x in [0.16, 0.44], y in [0.22, 0.66])
    cat_outline = _catmull_rom([
        (0.20, 0.26), (0.17, 0.40), (0.18, 0.58), (0.24, 0.51),
        (0.30, 0.52), (0.37, 0.59), (0.40, 0.44), (0.39, 0.26), (0.29, 0.21),
    ], closed=True, n_seg=8)
    ax.plot(cat_outline[:, 0], cat_outline[:, 1], color=color, lw=0.85, alpha=alpha, zorder=5)
    # Cat eyes & nose
    ax.scatter([0.245, 0.335], [0.41, 0.41], s=5.5, color=color, alpha=alpha, zorder=5)
    ax.plot([0.28, 0.29, 0.30], [0.35, 0.33, 0.35], color=color, lw=0.65, alpha=alpha, zorder=5)

    # Dog head + floppy ears + snout (right: x in [0.54, 0.88], y in [0.22, 0.80])
    dog_outline = _catmull_rom([
        (0.58, 0.25), (0.54, 0.45), (0.56, 0.68), (0.64, 0.78),
        (0.75, 0.77), (0.84, 0.66), (0.87, 0.44), (0.81, 0.26), (0.69, 0.22),
    ], closed=True, n_seg=8)
    ax.plot(dog_outline[:, 0], dog_outline[:, 1], color=color, lw=0.85, alpha=alpha, zorder=5)
    # Dog floppy ear folds + eyes + muzzle
    ax.plot([0.58, 0.55, 0.58], [0.68, 0.52, 0.42], color=color, lw=0.70, alpha=alpha, zorder=5)
    ax.plot([0.81, 0.84, 0.81], [0.66, 0.50, 0.41], color=color, lw=0.70, alpha=alpha, zorder=5)
    ax.scatter([0.655, 0.745], [0.58, 0.58], s=6.5, color=color, alpha=alpha, zorder=5)
    ax.add_patch(mpatches.Ellipse((0.70, 0.44), 0.08, 0.055, facecolor=color, edgecolor="none", alpha=alpha * 0.75, zorder=5))


def plot_gradcam_attribution_grid(
    axes_grid: np.ndarray,
    *,
    cmap: Any = "batlow",
    font_size: float = 5.6,
    include_input_col: bool = False,
) -> Dict[str, Any]:
    """
    Grad-CAM Fig. 1 Controlled Category ('Cat' vs 'Dog') x Method attribution matrix
    using 0-raster `pcolormesh` + Crameri colormap!
    When `include_input_col=True`, expects a `2x4` axes array whose column 0 shows
    the fixed dual-object input scene (`Cat & Dog`) with target highlight box,
    followed by `Guided Backprop`, `Grad-CAM`, and `Guided Grad-CAM` (eliminating
    horizontal dead strips and matching authentic Grad-CAM Fig. 1!).
    """
    cmap_obj = _resolve_cmap(cmap)
    n = 34
    xe = np.linspace(0.0, 1.0, n + 1)
    ye = np.linspace(0.0, 1.0, n + 1)
    xc = 0.5 * (xe[:-1] + xe[1:])
    yc = 0.5 * (ye[:-1] + ye[1:])
    X, Y = np.meshgrid(xc, yc)

    cat_blob = np.exp(-(((X - 0.29) / 0.13) ** 2 + ((Y - 0.41) / 0.15) ** 2))
    dog_blob = np.exp(-(((X - 0.70) / 0.15) ** 2 + ((Y - 0.54) / 0.20) ** 2))
    cat_edges = np.exp(-((np.hypot(X - 0.29, Y - 0.40) - 0.12) / 0.032) ** 2)
    dog_edges = np.exp(-((np.hypot(X - 0.70, Y - 0.52) - 0.15) / 0.034) ** 2)

    rows = [
        ("Target: Cat", (0.14, 0.19, 0.30, 0.43), [
            0.55 * cat_edges + 0.52 * dog_edges,
            0.96 * cat_blob + 0.06 * dog_blob,
            0.98 * cat_edges * (0.25 + 0.85 * cat_blob),
        ]),
        ("Target: Dog", (0.52, 0.20, 0.37, 0.60), [
            0.52 * cat_edges + 0.58 * dog_edges,
            0.05 * cat_blob + 0.96 * dog_blob,
            0.98 * dog_edges * (0.25 + 0.85 * dog_blob),
        ]),
    ]
    col_titles = (
        ["Input Scene\n(Fixed Cat & Dog)", "Guided Backprop\n(non-discriminative)", "Grad-CAM\n(class-localized)", "Guided Grad-CAM\n(sharp + localized)"]
        if include_input_col else
        ["Guided Backprop\n(non-discriminative)", "Grad-CAM\n(class-localized)", "Guided Grad-CAM\n(sharp + localized)"]
    )

    for r_idx, (r_lbl, tgt_box, mats) in enumerate(rows):
        col_offset = 1 if include_input_col else 0
        if include_input_col:
            ax0 = axes_grid[r_idx, 0]
            # Crisp warm-neutral daylight studio backdrop showing the fixed input scene!
            ax0.set_facecolor("#F4F6F9")
            # Subtle ground horizon band
            ax0.axhspan(0.0, 0.24, facecolor="#E6EAEF", edgecolor="none", zorder=0)
            _draw_cat_dog_scene_contours(ax0, alpha=0.92, color="#1F2937")
            # Dashed target query bounding box
            bx, by, bw, bh = tgt_box
            ax0.add_patch(mpatches.Rectangle(
                (bx, by), bw, bh, facecolor="none", edgecolor="#9E2A2B",
                linewidth=1.15, linestyle="--", zorder=6,
            ))
            ax0.text(0.29, 0.06, "Cat", ha="center", va="bottom", fontsize=font_size - 0.5,
                     fontweight="bold", color="#1F2937", zorder=7)
            ax0.text(0.70, 0.06, "Dog", ha="center", va="bottom", fontsize=font_size - 0.5,
                     fontweight="bold", color="#1F2937", zorder=7)
            ax0.set_xlim(0.0, 1.0); ax0.set_ylim(0.0, 1.0); ax0.set_aspect("equal")
            ax0.set_xticks([]); ax0.set_yticks([])
            for sp in ax0.spines.values():
                sp.set_linewidth(0.70); sp.set_edgecolor("#374151")
            if r_idx == 0:
                ax0.text(0.50, 1.05, col_titles[0], transform=ax0.transAxes,
                         ha="center", va="bottom", fontsize=font_size - 0.1, fontweight="bold",
                         color=EXP_PALETTE["ink"])
            ax0.text(-0.11, 0.50, r_lbl, transform=ax0.transAxes, rotation=90,
                     ha="center", va="center", fontsize=font_size, fontweight="bold",
                     color=EXP_PALETTE["ink"])

        for m_idx, mat in enumerate(mats):
            c_idx = m_idx + col_offset
            ax = axes_grid[r_idx, c_idx]
            ax.pcolormesh(
                xe, ye, np.clip(mat, 0.0, 1.0), cmap=cmap_obj, vmin=0.0, vmax=1.0,
                shading="flat", edgecolors="face", linewidth=0.45, rasterized=False, zorder=1,
            )
            _draw_cat_dog_scene_contours(ax, alpha=0.84, color="#FFFFFF")
            ax.text(0.29, 0.06, "Cat", ha="center", va="bottom", fontsize=font_size - 0.5,
                    fontweight="bold", color="#FFFFFF", zorder=6)
            ax.text(0.70, 0.06, "Dog", ha="center", va="bottom", fontsize=font_size - 0.5,
                    fontweight="bold", color="#FFFFFF", zorder=6)
            ax.set_xlim(0.0, 1.0); ax.set_ylim(0.0, 1.0); ax.set_aspect("equal")
            ax.set_xticks([]); ax.set_yticks([])
            for sp in ax.spines.values():
                sp.set_linewidth(0.70); sp.set_edgecolor("#374151")
            if r_idx == 0:
                ax.text(0.50, 1.05, col_titles[c_idx], transform=ax.transAxes,
                        ha="center", va="bottom", fontsize=font_size - 0.1, fontweight="bold",
                        color=EXP_PALETTE["ink"])
            if not include_input_col and c_idx == 0:
                ax.text(-0.10, 0.50, r_lbl, transform=ax.transAxes, rotation=90,
                        ha="center", va="center", fontsize=font_size, fontweight="bold",
                        color=EXP_PALETTE["ink"])

    return {"rows": 2, "cols": 4 if include_input_col else 3, "cmap": str(cmap)}


# ==============================================================================
# 13. VISUAL-EVIDENCE HUMAN <-> LLM CORRESPONDENCE TRIADS (NeuroCogMap Fig. 5d+)
# ==============================================================================

def _build_roi_highlight_cmap(accent_hex: str) -> mcolors.LinearSegmentedColormap:
    """Pearl-gray sculpted cortex base transitioning smoothly to a localized ROI accent."""
    return mcolors.LinearSegmentedColormap.from_list(
        f"roi_{accent_hex.lstrip('#')}",
        [
            (0.00, "#E4E8EE"),
            (0.28, "#DFE4EC"),
            (0.52, "#E8D5C8"),
            (0.76, accent_hex),
            (1.00, "#6E1E2E" if accent_hex.lower() in ("#b86e84", "#ce8fa0", "#c87a88") else "#8C3B28"),
        ],
    )


def plot_correspondence_card_grid(
    ax,
    cards: Sequence[Dict[str, Any]],
    *,
    ncols: int = 1,
    font_size: float = 5.2,
) -> Dict[str, Any]:
    """
    Nature-grade **Visual-Evidence** Human <-> LLM Correspondence Triads (Anti-Prose-Box Standard!).

    Replaces thin prose-only text cards with three synchronized, 100% pure-vector visual
    evidence panels per correspondence case (`0` rasters):
      1. Left:   3D analytic-Phong inflated cortical hemisphere with localized ROI highlight
      2. Center: Observed alignment similarity vs. shuffled null distribution + Rank badge
      3. Right:  LLM parcel layer-depth activation profile (`L1..L32`) + 4-tier cognitive
                 hierarchy indicator strip & concise concept chips

    Backward-compatible with legacy card dicts (`badge`, `title`, `subtitle`, `left_hdr`,
    `left_name`, `right_hdr`, `right_name`, `rank`, `sim`) while accepting optional visual
    fields (`hemisphere`, `roi_centers`, `roi_accent`, `null_mean`, `null_std`,
    `layer_peak`, `layer_width`, `tier_idx`, `tier_color`, `concepts`).
    """
    n = len(cards)
    nrows = int(math.ceil(n / max(1, ncols)))
    cw = 0.99 / ncols
    ch = 0.99 / nrows
    pad_x = 0.025 if ncols > 1 else 0.008
    pad_y = 0.028

    tier_names = ["Perc", "Repr", "Abstr", "App"]
    tier_fills = ["#9DC29B", "#DFC98A", "#CE8FA0", "#7BAEB0"]
    default_roi_presets = [
        ([(0.66, 0.67, 0.115)], "#C8734B", 20.0, 4.2, 2, "layout · grid"),
        ([(0.27, 0.64, 0.110), (0.60, 0.66, 0.095)], "#B86E84", 26.5, 3.8, 3, "conflict · risk"),
        ([(0.70, 0.56, 0.110)], "#5C9192", 14.0, 4.5, 1, "entity · recall"),
        ([(0.22, 0.50, 0.115)], "#C7A659", 23.0, 4.0, 3, "social · intent"),
    ]

    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    visual_elements = 0

    for idx, c in enumerate(cards):
        r = idx // ncols
        col = idx % ncols
        x0 = 0.005 + col * cw
        y1 = 0.995 - r * ch
        w_slot = cw - pad_x
        h_slot = ch - pad_y
        y0 = y1 - h_slot

        preset = default_roi_presets[idx % len(default_roi_presets)]
        roi_centers = c.get("roi_centers", preset[0])
        roi_accent = str(c.get("roi_accent", preset[1]))
        layer_peak = float(c.get("layer_peak", preset[2]))
        layer_width = float(c.get("layer_width", preset[3]))
        tier_idx = int(c.get("tier_idx", preset[4]))
        tier_col = str(c.get("tier_color", tier_fills[tier_idx % 4]))
        concepts = str(c.get("concepts", preset[5]))
        hemi = str(c.get("hemisphere", "RH"))
        sim_val = float(c.get("sim", 0.73))
        rank_val = str(c.get("rank", idx + 1))
        null_mu = float(c.get("null_mean", 0.29))
        null_sd = float(c.get("null_std", 0.085))

        # Subtle open studio strip backdrop (NOT a heavy prose text-box card!)
        ax.add_patch(mpatches.FancyBboxPatch(
            (x0, y0), w_slot, h_slot,
            boxstyle="round,pad=0.002,rounding_size=0.012",
            facecolor="#FAFBFD", edgecolor="#DCE3EC", linewidth=0.65, zorder=0,
        ))

        # Crisp compact header bar: dark badge [A] + system title + subtle italic role
        hdr_y = y1 - 0.048
        ax.add_patch(mpatches.FancyBboxPatch(
            (x0 + 0.012, hdr_y - 0.025), 0.032, 0.048,
            boxstyle="round,pad=0.003,rounding_size=0.008",
            facecolor="#4B5563", edgecolor="none", zorder=3,
        ))
        ax.text(x0 + 0.028, hdr_y - 0.001, str(c.get("badge", chr(65 + idx))),
                ha="center", va="center", fontsize=font_size - 0.1, fontweight="bold", color="#FFFFFF", zorder=4)
        ax.text(x0 + 0.056, hdr_y, str(c["title"]), ha="left", va="center",
                fontsize=font_size + 0.45, fontweight="bold", color=EXP_PALETTE["ink"], zorder=4)
        if c.get("subtitle"):
            ax.text(x0 + w_slot - 0.016, hdr_y, str(c["subtitle"]), ha="right", va="center",
                    fontsize=font_size - 0.55, fontstyle="italic", color=EXP_PALETTE["ink_sub"], zorder=4)

        # ---- VISUAL 1 (Left): 3D Inflated Cortical ROI Highlight ----
        roi_cmap = _build_roi_highlight_cmap(roi_accent)

        def _make_roi_field(centers):
            def _fn(qx: np.ndarray, qy: np.ndarray) -> np.ndarray:
                val = np.zeros_like(qx, dtype=float)
                for rx, ry, rsig in centers:
                    val = np.maximum(val, np.exp(-0.5 * (((qx - rx) / rsig) ** 2 + ((qy - ry) / (rsig * 0.92)) ** 2)))
                return np.clip(val, 0.0, 1.0)
            return _fn

        ax_roi = ax.inset_axes([x0 + 0.006, y0 + 0.095, w_slot * 0.285, h_slot * 0.64])
        plot_3d_inflated_cortex(
            ax_roi, view="lateral", hemisphere=hemi,
            cmap=roi_cmap, vmin=0.0, vmax=1.0,
            n_grid=38, sulcal_strength=0.22,
            field_fn=_make_roi_field(roi_centers),
        )
        # Concise anatomical parcel ID + functional name below 3D ROI brain
        ax.text(x0 + 0.006 + w_slot * 0.142, y0 + 0.068, str(c["left_hdr"]),
                ha="center", va="center", fontsize=font_size - 0.45, fontweight="bold",
                color=EXP_PALETTE["ink"], zorder=5)
        ax.text(x0 + 0.006 + w_slot * 0.142, y0 + 0.028, f"{c['left_name']} ({hemi})",
                ha="center", va="center", fontsize=font_size - 0.65, color=EXP_PALETTE["ink_sub"], zorder=5)
        visual_elements += 1

        # Subtle bidirectional bridge arrow (Left ROI <-> Center Alignment Gauge)
        ax.annotate(
            "", xy=(x0 + w_slot * 0.340, y0 + h_slot * 0.48),
            xytext=(x0 + w_slot * 0.296, y0 + h_slot * 0.48),
            arrowprops=dict(arrowstyle="<->", color="#64748B", lw=0.85, mutation_scale=7.5), zorder=5,
        )

        # ---- VISUAL 2 (Center): Observed vs. Shuffled Null Alignment Gauge ----
        ax_sim = ax.inset_axes([x0 + w_slot * 0.352, y0 + 0.118, w_slot * 0.258, h_slot * 0.47])
        xs_s = np.linspace(0.0, 0.95, 80)
        pdf_null = np.exp(-0.5 * ((xs_s - null_mu) / null_sd) ** 2)
        ax_sim.fill_between(xs_s, 0.0, pdf_null, color="#CBD5E1", alpha=0.58, zorder=1)
        ax_sim.plot(xs_s, pdf_null, color="#64748B", lw=0.80, zorder=2)
        p99 = null_mu + 2.33 * null_sd
        ax_sim.axvline(p99, color="#64748B", lw=0.70, ls="--", zorder=2)
        ax_sim.plot([sim_val, sim_val], [0.0, 1.02], color=roi_accent, lw=1.45, zorder=4)
        ax_sim.scatter([sim_val], [1.02], s=18, color=roi_accent, edgecolor="#1F2937", linewidth=0.50, zorder=5)
        ax_sim.text(null_mu, 0.42, "Null", ha="center", va="center",
                    fontsize=font_size - 0.9, color="#475569", fontweight="bold", zorder=3)
        ax_sim.text(0.50, 1.12, f"Rank #{rank_val}  ·  Sim = {sim_val:.3f}",
                    transform=ax_sim.transAxes, ha="center", va="bottom",
                    fontsize=font_size - 0.35, fontweight="bold", color=roi_accent,
                    bbox=dict(boxstyle="round,pad=0.14", fc="#FFFFFF", ec=roi_accent, lw=0.55), zorder=6)
        ax_sim.set_xlim(0.0, 0.95)
        ax_sim.set_ylim(0.0, 1.24)
        ax_sim.set_xticks([0.0, 0.4, 0.8])
        ax_sim.set_yticks([])
        ax_sim.tick_params(axis="x", labelsize=font_size - 0.9, length=1.8, width=0.5, pad=1.2)
        ax_sim.set_xlabel("Cosine Sim. (vs. Null)", fontsize=font_size - 0.75, color=EXP_PALETTE["ink_sub"], labelpad=1.2)
        ax_sim.set_facecolor("#FFFFFF")
        ax_sim.spines["top"].set_visible(False)
        ax_sim.spines["right"].set_visible(False)
        ax_sim.spines["left"].set_visible(False)
        ax_sim.spines["bottom"].set_linewidth(0.60)
        ax_sim.spines["bottom"].set_color("#4B5563")
        visual_elements += 1

        # Subtle bidirectional bridge arrow (Center Gauge <-> Right LLM Fingerprint)
        ax.annotate(
            "", xy=(x0 + w_slot * 0.664, y0 + h_slot * 0.48),
            xytext=(x0 + w_slot * 0.620, y0 + h_slot * 0.48),
            arrowprops=dict(arrowstyle="<->", color="#64748B", lw=0.85, mutation_scale=7.5), zorder=5,
        )

        # ---- VISUAL 3 (Right): LLM Layer-Depth Activation Profile (L1..L32) + 4-Tier Strip ----
        ax_lay = ax.inset_axes([x0 + w_slot * 0.680, y0 + 0.152, w_slot * 0.304, h_slot * 0.39])
        layers = np.arange(1, 33, dtype=float)
        if "layer_profile" in c and c["layer_profile"] is not None:
            act = np.asarray(c["layer_profile"], dtype=float)
            layers = np.arange(1, len(act) + 1, dtype=float)
        else:
            act = (
                0.14
                + 0.82 * np.exp(-0.5 * ((layers - layer_peak) / layer_width) ** 2)
                + 0.16 * np.exp(-0.5 * ((layers - max(4.0, layer_peak - 9.0)) / 3.5) ** 2)
            )
            act = np.clip(act, 0.05, 1.0)
        pk_lo = max(1.0, layer_peak - layer_width * 0.85)
        pk_hi = min(32.0, layer_peak + layer_width * 0.85)
        ax_lay.axvspan(pk_lo, pk_hi, color=tier_col, alpha=0.22, zorder=1)
        ax_lay.fill_between(layers, 0.0, act, color=tier_col, alpha=0.35, zorder=2)
        ax_lay.plot(layers, act, color="#1F2937", lw=1.05, zorder=3)
        pk_i = int(np.argmax(act))
        ax_lay.scatter([layers[pk_i]], [act[pk_i]], s=14, color=tier_col, edgecolor="#1F2937", linewidth=0.50, zorder=4)
        ax_lay.text(0.50, 1.12, f"{c['right_hdr']} · {c['right_name']}",
                    transform=ax_lay.transAxes, ha="center", va="bottom",
                    fontsize=font_size - 0.35, fontweight="bold", color=EXP_PALETTE["ink"], zorder=5)
        ax_lay.set_xlim(1, 32)
        ax_lay.set_ylim(0.0, 1.15)
        ax_lay.set_xticks([1, 16, 32])
        ax_lay.set_xticklabels(["L1", "L16", "L32"])
        ax_lay.set_yticks([])
        ax_lay.tick_params(axis="x", labelsize=font_size - 0.9, length=1.8, width=0.5, pad=1.0)
        ax_lay.set_facecolor("#FFFFFF")
        ax_lay.spines["top"].set_visible(False)
        ax_lay.spines["right"].set_visible(False)
        ax_lay.spines["left"].set_linewidth(0.55)
        ax_lay.spines["left"].set_color("#94A3B8")
        ax_lay.spines["bottom"].set_linewidth(0.60)
        ax_lay.spines["bottom"].set_color("#4B5563")
        ax_lay.set_ylabel("Act.", fontsize=font_size - 0.95, color=EXP_PALETTE["ink_sub"], labelpad=1.0)

        # Compact 4-tier cognitive hierarchy location bar + concept tag beneath LLM profile
        bar_x0 = x0 + w_slot * 0.678
        bar_w = w_slot * 0.308
        seg_w = bar_w / 4.0
        bar_y = y0 + 0.022
        bar_h = 0.044
        for t_i, (t_lbl, t_fc) in enumerate(zip(tier_names, tier_fills)):
            is_act = (t_i == tier_idx)
            ax.add_patch(mpatches.Rectangle(
                (bar_x0 + t_i * seg_w, bar_y), seg_w - 0.004, bar_h,
                facecolor=t_fc if is_act else "#EEF1F5",
                edgecolor="#1F2937" if is_act else "#CBD5E1",
                linewidth=0.65 if is_act else 0.40, zorder=4,
            ))
            ax.text(
                bar_x0 + (t_i + 0.5) * seg_w - 0.002, bar_y + 0.5 * bar_h, t_lbl,
                ha="center", va="center", fontsize=font_size - 1.0,
                fontweight="bold" if is_act else "normal",
                color="#111111" if is_act else "#64748B", zorder=5,
            )
        ax.text(bar_x0 + 0.5 * bar_w, bar_y + bar_h + 0.012, f"Tokens: {concepts}",
                ha="center", va="bottom", fontsize=font_size - 0.85, fontstyle="italic",
                color="#475569", zorder=5)
        visual_elements += 1

    return {
        "n_cards": n,
        "visual_elements": visual_elements,
        "has_prose_only_cards": False,
    }


# ==============================================================================
# 14. NEURIPS ORAL MoE ROUTING DYNAMICS TRIO (Load Balance + Spectrum + Training)
# ==============================================================================

def plot_moe_routing_dynamics(
    ax_load,
    ax_spec,
    ax_train,
    *,
    seed: int = 2025,
    font_size: float = 5.4,
) -> Dict[str, Any]:
    """
    NeurIPS'25 Oral MoE Fig. 1 quantitative dynamics panels:
      1. `ax_load`: 64-Expert Token Balance dual-axis plot with horizontal dashed
         `W/O Train Variance` vs `Our Train Variance` + bold variance-drop arrow.
      2. `ax_spec`: Sorted Feature-Dimension Routing Variance spectrum (`Our Train`
         vs `W/O Train`) with shaded delta bars and upward gain arrows.
      3. `ax_train`: 500-Step Training Weight Variance divergence (`Ours` climbing
         vs `Baseline` collapsing with shaded error bars).
    """
    rng = np.random.default_rng(seed)
    c_ours = "#8C2D40"
    c_ours_lt = "#C87A88"
    c_base = "#5A7D95"
    c_base_lt = "#93AEBF"

    # 1. 64-Expert Token Load Balance
    ex = np.arange(64)
    tok_base = rng.lognormal(mean=5.85, sigma=0.52, size=64)
    tok_base = np.clip(tok_base, 80, 1380)
    tok_ours = np.clip(410 + rng.normal(0, 72, size=64), 220, 630)
    ax_load.plot(ex, tok_base, color=c_base, lw=0.95, marker="o", markersize=1.6, alpha=0.88, label="W/O Train")
    ax_load.plot(ex, tok_ours, color=c_ours, lw=1.05, marker="^", markersize=1.8, alpha=0.94, label="Our Train")
    ax_load.axhline(920, color=c_base, lw=0.95, ls="-.", alpha=0.85, label="W/O Var.")
    ax_load.axhline(200, color=c_ours, lw=1.05, ls="--", alpha=0.90, label="Ours Var.")
    ax_load.annotate(
        "", xy=(38, 225), xytext=(38, 900),
        arrowprops=dict(arrowstyle="-|>", color="#7C1D2E", lw=2.3, mutation_scale=12), zorder=6,
    )
    ax_load.text(
        19, 760, "Experts Load\nVariance Drop", ha="center", va="center",
        fontsize=font_size - 0.1, fontweight="bold", fontstyle="italic", color="#7C1D2E",
        bbox=dict(boxstyle="round,pad=0.20", fc="#FAF4F5", ec="#D4B5BA", lw=0.55, alpha=0.94), zorder=7,
    )
    ax_load.set_xlim(-1, 64)
    ax_load.set_ylim(0, 1480)
    ax_load.set_xlabel("Expert Index (0..63)", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_load.set_ylabel("Token Count", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_load.text(0.50, 1.03, "Experts Token Balance", transform=ax_load.transAxes,
                 ha="center", va="bottom", fontsize=font_size + 0.5, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_load.legend(loc="upper right", ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor="#D1D5DB",
                   fontsize=font_size - 0.9, handlelength=1.4, columnspacing=0.6, borderpad=0.22)
    ax_load.tick_params(labelsize=font_size - 0.5, length=2.0, width=0.55)
    ax_load.spines["top"].set_visible(False)
    ax_load.spines["right"].set_visible(False)
    ax_load.grid(True, color="#E8ECF2", lw=0.45, ls="--", zorder=0)

    # 2. Sorted Feature-Dimension Routing Variance Spectrum
    dims = np.linspace(4200, 4740, 82)
    t_norm = (dims - 4200) / 540.0
    var_base = 0.0112 * np.exp(-1.55 * t_norm) + 0.0004 * rng.normal(0, 0.35, size=len(dims))
    var_ours = 0.0124 * np.exp(-0.98 * t_norm) + 0.0012 + 0.0005 * rng.normal(0, 0.55, size=len(dims))
    var_base = np.clip(var_base, 0.0005, 0.0125)
    var_ours = np.clip(np.maximum(var_ours, var_base + 0.0012), 0.0015, 0.0132)
    ax_spec.bar(dims, var_ours, width=4.8, color="#EBD6DA", edgecolor="none", alpha=0.80, zorder=1)
    ax_spec.bar(dims, var_base, width=4.8, color="#DDE5EC", edgecolor="none", alpha=0.88, zorder=2)
    ax_spec.plot(dims, var_ours, color=c_ours, lw=1.10, label="Our Train", zorder=4)
    ax_spec.plot(dims, var_base, color=c_base, lw=0.95, ls="-.", label="W/O Train", zorder=4)
    for idx_a in (16, 44, 66):
        ax_spec.annotate(
            "", xy=(dims[idx_a], var_ours[idx_a] - 0.0003), xytext=(dims[idx_a], var_base[idx_a] + 0.0002),
            arrowprops=dict(arrowstyle="-|>", color="#7C1D2E", lw=1.55, mutation_scale=9), zorder=5,
        )
    ax_spec.text(
        4365, 0.0024, "Discriminative\nRouting Variance", ha="center", va="center",
        fontsize=font_size - 0.2, fontweight="bold", fontstyle="italic", color="#7C1D2E",
        bbox=dict(boxstyle="round,pad=0.18", fc="#FAF4F5", ec="#D4B5BA", lw=0.55, alpha=0.94), zorder=6,
    )
    ax_spec.set_xlim(4195, 4745)
    ax_spec.set_ylim(0.0, 0.0138)
    ax_spec.set_xlabel("Feature Dimension (Sorted)", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_spec.set_ylabel("Variance", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_spec.text(0.50, 1.03, "Routing Output Diverse", transform=ax_spec.transAxes,
                 ha="center", va="bottom", fontsize=font_size + 0.5, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_spec.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor="#D1D5DB",
                   fontsize=font_size - 0.8, borderpad=0.22)
    ax_spec.tick_params(labelsize=font_size - 0.5, length=2.0, width=0.55)
    ax_spec.spines["top"].set_visible(False)
    ax_spec.spines["right"].set_visible(False)
    ax_spec.grid(True, color="#E8ECF2", lw=0.45, ls="--", zorder=0)

    # 3. 500-Step Training Weight Variance Divergence
    steps = np.linspace(1, 500, 34)
    u = steps / 500.0
    o_ds = 0.0020 + 0.00145 * (1.0 - np.exp(-3.2 * u)) + rng.normal(0, 0.00014, size=len(steps))
    o_v2 = 0.0021 + 0.00105 * (1.0 - np.exp(-2.8 * u)) + rng.normal(0, 0.00016, size=len(steps))
    b_ds = 0.0022 - 0.00145 * (1.0 - np.exp(-3.4 * u)) + rng.normal(0, 0.00014, size=len(steps))
    b_v2 = 0.0020 - 0.00142 * (1.0 - np.exp(-4.0 * u)) + rng.normal(0, 0.00012, size=len(steps))
    ax_train.axhline(0.0020, color="#4B5563", lw=0.70, ls="--", zorder=1)
    ax_train.fill_between(steps, o_ds - 0.00018, o_ds + 0.00018, color=c_ours_lt, alpha=0.20, zorder=2)
    ax_train.fill_between(steps, b_v2 - 0.00016, b_v2 + 0.00016, color=c_base_lt, alpha=0.22, zorder=2)
    ax_train.plot(steps, o_ds, color=c_ours, lw=1.15, marker="^", markersize=2.2, label="Ours (DS)", zorder=4)
    ax_train.plot(steps, o_v2, color=c_ours_lt, lw=0.95, ls="--", marker="o", markersize=2.0, label="Ours (V2-Lite)", zorder=4)
    ax_train.plot(steps, b_ds, color=c_base, lw=0.95, ls="--", marker="^", markersize=2.0, label="Base (DS)", zorder=4)
    ax_train.plot(steps, b_v2, color=c_base_lt, lw=1.05, marker="o", markersize=2.0, label="Base (V2-Lite)", zorder=4)
    ax_train.annotate("", xy=(310, 0.00332), xytext=(155, 0.00205),
                      arrowprops=dict(arrowstyle="-|>", color="#7C1D2E", lw=1.85, mutation_scale=10), zorder=6)
    ax_train.annotate("", xy=(275, 0.00108), xytext=(155, 0.00195),
                      arrowprops=dict(arrowstyle="-|>", color="#2B4C6F", lw=1.85, mutation_scale=10), zorder=6)
    ax_train.text(
        378, 0.00188, "Routing Variance\nGrowth vs. Collapse", ha="center", va="center",
        fontsize=font_size - 0.3, fontweight="bold", fontstyle="italic", color=EXP_PALETTE["ink"],
        bbox=dict(boxstyle="round,pad=0.16", fc="#FAF6EE", ec="#D8C9A8", lw=0.55, alpha=0.94), zorder=7,
    )
    ax_train.set_xlim(0, 505)
    ax_train.set_ylim(0.00005, 0.00385)
    ax_train.set_yticks([0.0005, 0.0015, 0.0025, 0.0035])
    ax_train.set_xlabel("Training Step", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_train.set_ylabel("Weight Variance", fontsize=font_size, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_train.text(0.50, 1.03, "Routing Diversity (Training)", transform=ax_train.transAxes,
                  ha="center", va="bottom", fontsize=font_size + 0.5, fontweight="bold", color=EXP_PALETTE["ink"])
    ax_train.legend(loc="lower right", ncol=2, frameon=True, facecolor="#FFFFFF", edgecolor="#D1D5DB",
                    fontsize=font_size - 1.05, handlelength=1.3, columnspacing=0.5, borderpad=0.18)
    ax_train.tick_params(labelsize=font_size - 0.5, length=2.0, width=0.55)
    ax_train.spines["top"].set_visible(False)
    ax_train.spines["right"].set_visible(False)
    ax_train.grid(True, color="#E8ECF2", lw=0.45, ls="--", zorder=0)

    return {"experts": 64, "steps": 500}
