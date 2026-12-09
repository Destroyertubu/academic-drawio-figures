#!/usr/bin/env python3
"""
demo_scientific_idioms.py (v20) — Isolated Synthetic Showcase Data Builders for
`academic-drawio-figures` Visual Layout Demonstrations.

SCIENTIFIC INTEGRITY BOUNDARY (P0 Data Isolation):
  - All synthetic curves, point clouds, dynamical trajectories, and analytic
    Gaussian attribution maps live EXCLUSIVELY in this `examples/` demo module.
  - Production plotters in `scripts/scientific_idioms.py` and
    `scripts/exp_plot_toolkit.py` NEVER synthesize fake points, trajectories,
    `"Our Train"` / `"W/O Train"` logs, or Gaussian Grad-CAM blobs when real
    data is omitted.
  - Every payload returned by `demo_*` carries explicit provenance metadata:
      `{"is_demo": True, "provenance": "synthetic_demo",
        "demo_notice": "Illustrative synthetic data for visual layout demonstration only"}`
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Dict, List, Sequence, Tuple

import matplotlib.patches as mpatches
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from scientific_idioms import _catmull_rom  # noqa: E402


DEMO_METADATA: Dict[str, Any] = {
    "is_demo": True,
    "provenance": "synthetic_demo",
    "demo_notice": "Illustrative synthetic data for visual layout demonstration only",
}


def make_demo_metadata() -> Dict[str, Any]:
    """Return a fresh copy of the canonical v20 synthetic demo metadata tag."""
    return dict(DEMO_METADATA)


# ==============================================================================
# 1. DEMO: HIGH-DENSITY 3-ARM MoE t-SNE EMBEDDING SEPARATION
# ==============================================================================

def demo_dense_3arm_tsne(
    *,
    n_per_expert: int = 800,
    seed: int = 2025,
) -> Dict[str, Any]:
    """
    Generate illustrative 3-expert specialized token embeddings + collapsed baseline
    overlap cloud for visual layout demonstration of `plot_dense_3arm_tsne`.
    """
    rng = np.random.default_rng(seed)
    c_e29, c_e44, c_e61 = "#B85D68", "#DFB35B", "#5A7D8C"
    expert_names = ("Expert 29", "Expert 44", "Expert 61")
    palette = {
        "Expert 29": c_e29,
        "Expert 44": c_e44,
        "Expert 61": c_e61,
    }

    # Bottom collapsed overlap cloud centered at (0.08, -0.56)
    b_cx, b_cy = 0.08, -0.56
    base_chunks: List[np.ndarray] = []
    base_labels: List[str] = []
    n_base_per = max(1, n_per_expert // 2)
    for ename, ang, spread_r in (
        ("Expert 29", np.deg2rad(165), 0.28),
        ("Expert 44", np.deg2rad(35), 0.26),
        ("Expert 61", np.deg2rad(-72), 0.30),
    ):
        t = rng.beta(1.5, 2.8, size=n_base_per)
        bx = b_cx + spread_r * t * np.cos(ang) + rng.normal(0.0, 0.13, size=n_base_per)
        by = b_cy + spread_r * t * np.sin(ang) + rng.normal(0.0, 0.12, size=n_base_per)
        base_chunks.append(np.column_stack([bx, by]))
        base_labels.extend([ename] * n_base_per)

    # Top 3 sweeping separated specialization arms emerging from (0.05, 0.16)
    t_cx, t_cy = 0.05, 0.16
    arm_chunks: List[np.ndarray] = []
    arm_labels: List[str] = []
    for ename, base_ang, length, curve_k in (
        ("Expert 29", np.deg2rad(145), 0.86, 0.14),
        ("Expert 44", np.deg2rad(42), 0.78, -0.10),
        ("Expert 61", np.deg2rad(-48), 0.52, 0.06),
    ):
        r = rng.beta(1.8, 1.4, size=n_per_expert) * length
        ang = base_ang + curve_k * (r / length) + rng.normal(
            0.0, 0.065 + 0.05 * (r / length), size=n_per_expert
        )
        tx = t_cx + r * np.cos(ang) + rng.normal(0.0, 0.024, size=n_per_expert)
        ty = t_cy + r * np.sin(ang) + rng.normal(0.0, 0.024, size=n_per_expert)
        arm_chunks.append(np.column_stack([tx, ty]))
        arm_labels.extend([ename] * n_per_expert)

    meta = make_demo_metadata()
    return {
        "coords": np.vstack(arm_chunks),
        "labels": arm_labels,
        "baseline_coords": np.vstack(base_chunks),
        "baseline_labels": base_labels,
        "palette": palette,
        "overlap_ellipse": {
            "center": (b_cx, b_cy + 0.02),
            "width": 0.74,
            "height": 0.38,
            "angle": -8.0,
            "text_xy": (-0.56, -0.84),
            "arrow_xy": (b_cx - 0.34, b_cy - 0.04),
            "arrow_text_xy": (-0.44, -0.76),
        },
        "overlap_annotation": "OVERLAP",
        "transition_arrow": ((-0.03, 0.06), (0.02, -0.34)),
        "transition_annotation": "Specialize Token\nAssignment (ℒo)",
        "transition_text_xy": (-0.55, -0.15),
        "xlim": (-1.02, 0.96),
        "ylim": (-1.02, 0.96),
        "expert_names": list(expert_names),
        "data_meta": meta,
        **meta,
    }


# ==============================================================================
# 2. DEMO: MoE ROUTING DYNAMICS TRIO (64-EXPERT LOAD + SPECTRUM + 500 STEPS)
# ==============================================================================

def demo_moe_routing_dynamics(*, seed: int = 2025) -> Dict[str, Any]:
    """
    Generate illustrative 64-expert token balance, sorted routing variance spectrum,
    and 500-step training variance trajectories for layout demonstration only.
    """
    rng = np.random.default_rng(seed)
    c_ours = "#8C2D40"
    c_ours_lt = "#C87A88"
    c_base = "#5A7D95"
    c_base_lt = "#93AEBF"

    # 1. 64-Expert Token Load Balance
    expert_indices = np.arange(64, dtype=float)
    tok_base = np.clip(rng.lognormal(mean=5.85, sigma=0.52, size=64), 80.0, 1380.0)
    tok_ours = np.clip(410.0 + rng.normal(0.0, 72.0, size=64), 220.0, 630.0)

    # 2. Sorted Feature-Dimension Routing Variance Spectrum
    dims = np.linspace(4200.0, 4740.0, 82)
    t_norm = (dims - 4200.0) / 540.0
    var_base = 0.0112 * np.exp(-1.55 * t_norm) + 0.0004 * rng.normal(0.0, 0.35, size=len(dims))
    var_ours = 0.0124 * np.exp(-0.98 * t_norm) + 0.0012 + 0.0005 * rng.normal(0.0, 0.55, size=len(dims))
    var_base = np.clip(var_base, 0.0005, 0.0125)
    var_ours = np.clip(np.maximum(var_ours, var_base + 0.0012), 0.0015, 0.0132)

    # 3. 500-Step Training Weight Variance Divergence
    steps = np.linspace(1.0, 500.0, 34)
    u = steps / 500.0
    o_ds = 0.0020 + 0.00145 * (1.0 - np.exp(-3.2 * u)) + rng.normal(0.0, 0.00014, size=len(steps))
    o_v2 = 0.0021 + 0.00105 * (1.0 - np.exp(-2.8 * u)) + rng.normal(0.0, 0.00016, size=len(steps))
    b_ds = 0.0022 - 0.00145 * (1.0 - np.exp(-3.4 * u)) + rng.normal(0.0, 0.00014, size=len(steps))
    b_v2 = 0.0020 - 0.00142 * (1.0 - np.exp(-4.0 * u)) + rng.normal(0.0, 0.00012, size=len(steps))

    meta = make_demo_metadata()
    return {
        "expert_indices": expert_indices,
        "expert_loads": {
            "W/O Train": tok_base,
            "Our Train": tok_ours,
        },
        "load_variance_lines": {
            "W/O Var.": 920.0,
            "Ours Var.": 200.0,
        },
        "feature_dims": dims,
        "spectrum_series": {
            "Our Train": var_ours,
            "W/O Train": var_base,
        },
        "steps": steps,
        "series_dict": {
            "Ours (DS)": o_ds,
            "Ours (V2-Lite)": o_v2,
            "Base (DS)": b_ds,
            "Base (V2-Lite)": b_v2,
        },
        "series_bands": {
            "Ours (DS)": (o_ds - 0.00018, o_ds + 0.00018),
            "Base (V2-Lite)": (b_v2 - 0.00016, b_v2 + 0.00016),
        },
        "reference_hline": 0.0020,
        "colors": {
            "W/O Train": c_base,
            "Our Train": c_ours,
            "W/O Var.": c_base,
            "Ours Var.": c_ours,
            "Ours (DS)": c_ours,
            "Ours (V2-Lite)": c_ours_lt,
            "Base (DS)": c_base,
            "Base (V2-Lite)": c_base_lt,
        },
        "annotations": {
            "load_drop_arrow": ((38.0, 225.0), (38.0, 900.0)),
            "load_drop_text": (19.0, 760.0, "Experts Load\nVariance Drop"),
            "load_ylim": (0.0, 1480.0),
            "spectrum_gain_indices": (16, 44, 66),
            "spectrum_text": (4365.0, 0.0024, "Discriminative\nRouting Variance"),
            "spectrum_xlim": (4195.0, 4745.0),
            "spectrum_ylim": (0.0, 0.0138),
            "spectrum_bars": True,
            "train_arrows": [
                ((310.0, 0.00332), (155.0, 0.00205), "#7C1D2E"),
                ((275.0, 0.00108), (155.0, 0.00195), "#2B4C6F"),
            ],
            "train_text": (378.0, 0.00188, "Routing Variance\nGrowth vs. Collapse"),
            "train_xlim": (0.0, 505.0),
            "train_ylim": (0.00005, 0.00385),
            "train_yticks": [0.0005, 0.0015, 0.0025, 0.0035],
        },
        "data_meta": meta,
        **meta,
    }


# ==============================================================================
# 3. DEMO: GRAD-CAM CONTROLLED `CATEGORY x METHOD` ATTRIBUTION GRID
# ==============================================================================

def _draw_demo_cat_dog_scene_contours(
    ax,
    *,
    role: str = "attribution",
    row_idx: int = 0,
    font_size: float = 5.6,
) -> None:
    """Illustrative pure-vector Cat/Dog outline overlay for layout demonstration only."""
    is_input = (role == "input")
    color = "#1F2937" if is_input else "#FFFFFF"
    alpha = 0.92 if is_input else 0.84

    if is_input:
        ax.set_facecolor("#F4F6F9")
        ax.axhspan(0.0, 0.24, facecolor="#E6EAEF", edgecolor="none", zorder=0)

    cat_outline = _catmull_rom([
        (0.20, 0.26), (0.17, 0.40), (0.18, 0.58), (0.24, 0.51),
        (0.30, 0.52), (0.37, 0.59), (0.40, 0.44), (0.39, 0.26), (0.29, 0.21),
    ], closed=True, n_seg=8)
    ax.plot(cat_outline[:, 0], cat_outline[:, 1], color=color, lw=0.85, alpha=alpha, zorder=5)
    ax.scatter([0.245, 0.335], [0.41, 0.41], s=5.5, color=color, alpha=alpha, zorder=5)
    ax.plot([0.28, 0.29, 0.30], [0.35, 0.33, 0.35], color=color, lw=0.65, alpha=alpha, zorder=5)

    dog_outline = _catmull_rom([
        (0.58, 0.25), (0.54, 0.45), (0.56, 0.68), (0.64, 0.78),
        (0.75, 0.77), (0.84, 0.66), (0.87, 0.44), (0.81, 0.26), (0.69, 0.22),
    ], closed=True, n_seg=8)
    ax.plot(dog_outline[:, 0], dog_outline[:, 1], color=color, lw=0.85, alpha=alpha, zorder=5)
    ax.plot([0.58, 0.55, 0.58], [0.68, 0.52, 0.42], color=color, lw=0.70, alpha=alpha, zorder=5)
    ax.plot([0.81, 0.84, 0.81], [0.66, 0.50, 0.41], color=color, lw=0.70, alpha=alpha, zorder=5)
    ax.scatter([0.655, 0.745], [0.58, 0.58], s=6.5, color=color, alpha=alpha, zorder=5)
    ax.add_patch(mpatches.Ellipse(
        (0.70, 0.44), 0.08, 0.055, facecolor=color, edgecolor="none",
        alpha=alpha * 0.75, zorder=5,
    ))
    txt_col = "#1F2937" if is_input else "#FFFFFF"
    ax.text(0.29, 0.06, "Cat", ha="center", va="bottom", fontsize=font_size - 0.5,
            fontweight="bold", color=txt_col, zorder=6)
    ax.text(0.70, 0.06, "Dog", ha="center", va="bottom", fontsize=font_size - 0.5,
            fontweight="bold", color=txt_col, zorder=6)


def demo_gradcam_attribution_grid(
    *,
    n_grid: int = 34,
    include_input_col: bool = True,
) -> Dict[str, Any]:
    """
    Generate illustrative 2x3 synthetic class-attribution fields + pure-vector scene
    contour callback for visual layout demonstration of `plot_gradcam_attribution_grid`.
    """
    xe = np.linspace(0.0, 1.0, n_grid + 1)
    ye = np.linspace(0.0, 1.0, n_grid + 1)
    xc = 0.5 * (xe[:-1] + xe[1:])
    yc = 0.5 * (ye[:-1] + ye[1:])
    X, Y = np.meshgrid(xc, yc)

    cat_blob = np.exp(-(((X - 0.29) / 0.13) ** 2 + ((Y - 0.41) / 0.15) ** 2))
    dog_blob = np.exp(-(((X - 0.70) / 0.15) ** 2 + ((Y - 0.54) / 0.20) ** 2))
    cat_edges = np.exp(-((np.hypot(X - 0.29, Y - 0.40) - 0.12) / 0.032) ** 2)
    dog_edges = np.exp(-((np.hypot(X - 0.70, Y - 0.52) - 0.15) / 0.034) ** 2)

    attributions = [
        [
            np.clip(0.55 * cat_edges + 0.52 * dog_edges, 0.0, 1.0),
            np.clip(0.96 * cat_blob + 0.06 * dog_blob, 0.0, 1.0),
            np.clip(0.98 * cat_edges * (0.25 + 0.85 * cat_blob), 0.0, 1.0),
        ],
        [
            np.clip(0.52 * cat_edges + 0.58 * dog_edges, 0.0, 1.0),
            np.clip(0.05 * cat_blob + 0.96 * dog_blob, 0.0, 1.0),
            np.clip(0.98 * dog_edges * (0.25 + 0.85 * dog_blob), 0.0, 1.0),
        ],
    ]
    col_labels = (
        [
            "Input Scene\n(Fixed Cat & Dog)",
            "Guided Backprop\n(non-discriminative)",
            "Grad-CAM\n(class-localized)",
            "Guided Grad-CAM\n(sharp + localized)",
        ]
        if include_input_col else
        [
            "Guided Backprop\n(non-discriminative)",
            "Grad-CAM\n(class-localized)",
            "Guided Grad-CAM\n(sharp + localized)",
        ]
    )
    meta = make_demo_metadata()
    return {
        "attributions": attributions,
        "row_labels": ["Target: Cat", "Target: Dog"],
        "col_labels": col_labels,
        "target_boxes": [
            (0.14, 0.19, 0.30, 0.43),
            (0.52, 0.20, 0.37, 0.60),
        ],
        "overlay_contours_fn": _draw_demo_cat_dog_scene_contours,
        "include_input_col": include_input_col,
        "data_meta": meta,
        **meta,
    }


# ==============================================================================
# 4. DEMO: ROUGIER FIG. 3 DYNAMICAL TRAJECTORIES (PAPER vs. TALK)
# ==============================================================================

def _simulate_demo_saddle_trajectory(
    x0: float,
    y0: float,
    n_steps: int = 80,
) -> Tuple[np.ndarray, np.ndarray]:
    t = np.linspace(0.0, 1.0, n_steps)
    s = x0 - y0
    if abs(s) < 1e-4:
        prog = t ** 0.78
        return x0 + (1.0 - x0) * prog, y0 + (1.0 - y0) * prog
    peel = np.clip((abs(s) / 0.042) ** 0.58, 0.06, 1.15)
    u = 0.5 * (x0 + y0) + (0.98 - 0.5 * (x0 + y0)) * (t ** 0.76)
    div = np.sign(s) * peel * (0.35 * (t ** 1.8) + 0.68 * (t ** 3.6))
    xs = u + div * 0.92
    ys = u - div * 0.92
    xs[0], ys[0] = x0, y0
    inside = (xs >= 0.0) & (xs <= 1.0) & (ys >= 0.0) & (ys <= 1.0)
    if not np.all(inside):
        first_out = int(np.argmax(~inside))
        if first_out > 1:
            xs = xs[: first_out + 1]
            ys = ys[: first_out + 1]
    return np.clip(xs, 0.0, 1.0), np.clip(ys, 0.0, 1.0)


def demo_rougier_paper_vs_talk_dynamical(
    *,
    n_trajectories: int = 210,
    seed: int = 14,
) -> Dict[str, Any]:
    """
    Generate illustrative dense dynamical trajectories (Paper) vs. 7 exemplar
    trajectories + separatrix (Talk) for layout demonstration only.
    """
    rng = np.random.default_rng(seed)
    c_blue = "#2B5B84"
    c_red = "#B84A55"

    paper_trajectories: List[Dict[str, Any]] = []
    for _ in range(n_trajectories):
        u0 = float(rng.uniform(0.08, 0.22))
        d0 = float(rng.uniform(-0.045, 0.045))
        x0, y0 = u0 + d0, u0 - d0
        xs, ys = _simulate_demo_saddle_trajectory(x0, y0)
        col = c_red if abs(d0) < 0.011 else c_blue
        paper_trajectories.append({"x": xs, "y": ys, "color": col, "ls": "-"})

    talk_exemplars: List[Dict[str, Any]] = []
    for x0, y0, col, ls in (
        (0.11, 0.17, c_blue, "-"),
        (0.13, 0.16, c_blue, "-"),
        (0.145, 0.155, c_red, "-"),
        (0.15, 0.15, c_red, "--"),
        (0.16, 0.148, c_red, "-"),
        (0.175, 0.14, c_blue, "-"),
        (0.19, 0.13, c_blue, "-"),
    ):
        xs, ys = _simulate_demo_saddle_trajectory(x0, y0)
        talk_exemplars.append({
            "x": xs,
            "y": ys,
            "color": col,
            "ls": ls,
            "highlight_origin": (col == c_red),
        })

    meta = make_demo_metadata()
    return {
        "paper_trajectories": paper_trajectories,
        "talk_exemplars": talk_exemplars,
        "paper_inset_bounds": (0.06, 0.24, 0.06, 0.24),
        "talk_inset_bounds": (0.09, 0.22, 0.09, 0.22),
        "data_meta": meta,
        **meta,
    }


# ==============================================================================
# 5. DEMO: MIRRORED CORRESPONDENCE BARS + PAIRED PARCELS & WEISSGERBER REGIMES
# ==============================================================================

def demo_mirrored_correspondence_bars(
    *,
    groups: Sequence[str] = ("Vis", "SomMot", "DorsAt", "SalVen", "Limbic", "Cont", "Default"),
    top10_vals: Sequence[float] = (0.42, 0.41, 0.43, 0.42, 0.37, 0.41, 0.43),
    bot10_vals: Sequence[float] = (0.40, 0.41, 0.38, 0.39, 0.38, 0.37, 0.39),
    judge_scores: Sequence[float] = (0.16, 0.20, 0.34, 0.40, 0.34, 0.43, 0.46),
    partial_frac: Sequence[float] = (0.29, 0.05, 0.60, 0.83, 0.60, 0.85, 0.88),
    sig_stars: Sequence[str] = ("*", "", "***", "**", "", "**", "***"),
    n_pairs_per_group: int = 7,
    seed: int = 7,
) -> Dict[str, Any]:
    """Generate illustrative mirrored correspondence bars + explicit paired parcel demo data."""
    rng = np.random.default_rng(seed)
    paired_parcels: List[List[Tuple[float, float]]] = []
    for t_v, b_v in zip(top10_vals, bot10_vals):
        grp_pairs = [
            (float(t_v + rng.normal(0.0, 0.032)), float(b_v + rng.normal(0.0, 0.032)))
            for _ in range(n_pairs_per_group)
        ]
        paired_parcels.append(grp_pairs)

    meta = make_demo_metadata()
    return {
        "groups": list(groups),
        "top10_vals": list(top10_vals),
        "bot10_vals": list(bot10_vals),
        "judge_scores": list(judge_scores),
        "partial_frac": list(partial_frac),
        "sig_stars": list(sig_stars),
        "paired_parcels": paired_parcels,
        "data_meta": meta,
        **meta,
    }


def demo_correspondence_cards() -> Dict[str, Any]:
    """Generate illustrative visual-evidence human-LLM correspondence triad specs."""
    layers = np.arange(1, 33, dtype=float)

    def _profile(peak: float, width: float) -> np.ndarray:
        act = (
            0.14
            + 0.82 * np.exp(-0.5 * ((layers - peak) / width) ** 2)
            + 0.16 * np.exp(-0.5 * ((layers - max(4.0, peak - 9.0)) / 3.5) ** 2)
        )
        return np.clip(act, 0.05, 1.0)

    meta = make_demo_metadata()
    cards = [
        {
            "badge": "A",
            "title": "Dorsal Attention System",
            "subtitle": "Spatial cognition & layout",
            "left_hdr": "RH_DorsAttn_Post_3",
            "left_name": "Visuospatial WM",
            "right_hdr": "LLM_Parcel_147",
            "right_name": "Spatial Reason.",
            "hemisphere": "RH",
            "roi_centers": [(0.66, 0.67, 0.115)],
            "roi_accent": "#C8734B",
            "rank": "1",
            "sim": "0.734",
            "null_mean": 0.29,
            "null_std": 0.085,
            "layer_peak": 20.5,
            "layer_width": 4.0,
            "layer_profile": _profile(20.5, 4.0),
            "tier_idx": 2,
            "tier_color": "#CE8FA0",
            "concepts": "grid · spatial · shape",
            **meta,
        },
        {
            "badge": "B",
            "title": "Frontoparietal Control",
            "subtitle": "Executive & conflict monitor",
            "left_hdr": "RH_Cont_Par_1",
            "left_name": "Executive Monitor",
            "right_hdr": "LLM_Parcel_158",
            "right_name": "Conflict Detect.",
            "hemisphere": "RH",
            "roi_centers": [(0.26, 0.64, 0.105), (0.60, 0.66, 0.092)],
            "roi_accent": "#B86E84",
            "rank": "2",
            "sim": "0.741",
            "null_mean": 0.30,
            "null_std": 0.088,
            "layer_peak": 26.5,
            "layer_width": 3.6,
            "layer_profile": _profile(26.5, 3.6),
            "tier_idx": 3,
            "tier_color": "#7BAEB0",
            "concepts": "premise · conflict · risk",
            **meta,
        },
    ]
    return {"cards": cards, "data_meta": meta, **meta}
