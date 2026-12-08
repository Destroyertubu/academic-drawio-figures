#!/usr/bin/env python3
"""
build_theme_gallery.py (v12) — Render the Visual 6-Theme Whole-Paper Harmony Gallery
(`examples/theme_gallery.png` + `examples/theme_gallery.pdf`).

For each of the 6 curated themes in `palette_themes.py`, shows:
  1. All 12 harmonious color families (for multi-series Matplotlib plots) with paired swatches:
       - Top half : Draw.io Architecture Box Fill (`mid`, HSV sat <= 0.17)
       - Bottom   : Matplotlib Plot Bar Fill (`bar`, HSV sat ~ 0.36-0.48) + Line (`main`)
  2. Live side-by-side Strict 2-Hue Architecture Preview (`blue + coral` on ~80% neutral canvas)
     + Multi-Series Bar/Line Evaluation Chart rendered from the EXACT SAME theme!
"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.gridspec as gridspec
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from exp_plot_toolkit import configure_sigmod_rc, save_and_audit_exp_pdf  # noqa: E402
from icon_library import ICON_CATALOG  # noqa: E402
from palette_themes import COLOR_FAMILIES, THEMES, THEME_NAMES, set_paper_theme  # noqa: E402


def build_theme_gallery() -> None:
    configure_sigmod_rc(scale=1.0)
    fig = plt.figure(figsize=(13.6, 10.2), facecolor="#FFFFFF")
    fig.suptitle(
        f"Academic Figures v12 — 6 Whole-Paper Themes × Strict <=2-Hue Diagrams + 12-Family Multi-Series Plots\n"
        f"(Draw.io Diagrams Lock <=2 Hues via get_figure_palette() on ~80% Neutral Canvas · {len(ICON_CATALOG)} Icons + Matplotlib Plots Share 6-Stop Ramps)",
        fontsize=11.0, fontweight="bold", color="#1F242B", y=0.985,
    )

    outer = gridspec.GridSpec(
        3, 2, figure=fig, left=0.025, right=0.975, top=0.922, bottom=0.025,
        wspace=0.06, hspace=0.14,
    )

    for idx, tname in enumerate(THEME_NAMES):
        t = THEMES[tname]
        neut = t["neutrals"]
        ramps = t["ramps"]
        order = t["series_order"]

        r, c = divmod(idx, 2)
        card = gridspec.GridSpecFromSubplotSpec(
            2, 1, subplot_spec=outer[r, c], height_ratios=[1.12, 1.05], hspace=0.14,
        )

        # ---- TOP HALF: Card Frame + Header + 12 Paired Swatches (Draw.io mid + Plot bar + Line) ----
        ax_sw = fig.add_subplot(card[0, 0])
        ax_sw.set_xlim(0, 12.0)
        ax_sw.set_ylim(0, 2.35)
        ax_sw.axis("off")

        # Subtle background card border
        ax_sw.add_patch(patches.FancyBboxPatch(
            (0.02, 0.04), 11.96, 2.28, boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor=neut["stone_lt"], edgecolor=neut["rule"], linewidth=0.9, zorder=0,
        ))
        ax_sw.text(
            0.22, 2.08, f"{idx + 1}. {t['title']}   (`{tname}`)",
            fontsize=9.2, fontweight="bold", color=neut["ink"], va="center",
        )
        ax_sw.text(
            0.22, 1.80, f"{t['subtitle']}  ·  {t['venues']}",
            fontsize=5.65, color=neut["ink_sub"], va="center",
        )

        # Draw 12 family swatches
        for fi, fam in enumerate(COLOR_FAMILIES):
            rmp = ramps[fam]
            sx = 0.22 + fi * 0.965
            sw = 0.86
            # Top strip: Draw.io box fill (`mid`) with `dk` border
            ax_sw.add_patch(patches.Rectangle(
                (sx, 1.08), sw, 0.44, facecolor=rmp["mid"], edgecolor=rmp["dk"], linewidth=0.8, zorder=2,
            ))
            # Middle strip: Matplotlib bar fill (`bar`)
            ax_sw.add_patch(patches.Rectangle(
                (sx, 0.62), sw, 0.46, facecolor=rmp["bar"], edgecolor=neut["stroke"], linewidth=0.55, zorder=2,
            ))
            # Thin bottom stripe: Line/Arrow (`main`)
            ax_sw.add_patch(patches.Rectangle(
                (sx, 0.46), sw, 0.16, facecolor=rmp["main"], edgecolor="none", zorder=2,
            ))
            ax_sw.text(sx + sw / 2, 1.30, "arch", ha="center", va="center", fontsize=5.3, color=rmp["dk"], fontweight="bold", zorder=3)
            ax_sw.text(sx + sw / 2, 0.85, "plot", ha="center", va="center", fontsize=5.3, color="#FFFFFF", fontweight="bold", zorder=3)
            ax_sw.text(sx + sw / 2, 0.32, fam, ha="center", va="center", fontsize=6.2, fontweight="bold", color=neut["ink"])
            ax_sw.text(sx + sw / 2, 0.14, rmp["bar"], ha="center", va="center", fontsize=4.8, color=neut["ink_mut"], family="monospace")

        # ---- BOTTOM HALF: Live Side-by-Side Architecture Preview + Bar Chart + Line Chart ----
        bot = gridspec.GridSpecFromSubplotSpec(1, 3, subplot_spec=card[1, 0], width_ratios=[1.35, 1.0, 1.0], wspace=0.26)

        # (1) Mini Architecture Strip Preview (v12 Strict 2-Hue Discipline: blue tonal ladder + single coral accent + neutrals)
        ax_a = fig.add_subplot(bot[0, 0])
        ax_a.set_xlim(0, 10)
        ax_a.set_ylim(0, 4.4)
        ax_a.axis("off")
        ax_a.add_patch(patches.FancyBboxPatch(
            (0.1, 0.15), 9.8, 4.1, boxstyle="round,pad=0.02,rounding_size=0.22",
            facecolor="#FFFFFF", edgecolor=neut["rule_dk"], linewidth=0.9,
        ))
        ax_a.add_patch(patches.Rectangle((0.1, 3.45), 9.8, 0.8, facecolor=ramps["blue"]["mid"], edgecolor="none"))
        ax_a.text(0.45, 3.85, "Draw.io Plane (Strict 2-Hue: blue + coral)", fontsize=6.1, fontweight="bold", color=ramps["blue"]["dk"], va="center")
        cards = [
            (0.4, 1.65, 2.7, 1.45, "Router", "Cost Plan", "#FFFFFF", neut["stroke"], neut["ink"]),
            (3.65, 1.65, 2.7, 1.45, "Hot Path", "Fast Scan", ramps["blue"]["lt"], ramps["blue"]["dk"], ramps["blue"]["dk"]),
            (6.9, 1.65, 2.7, 1.45, "Cold / Cut", "Early Exit", ramps["coral"]["lt"], ramps["coral"]["dk"], ramps["coral"]["dk"]),
        ]
        for bx, by, bw, bh, bt, bs, bfc, bec, btc in cards:
            ax_a.add_patch(patches.FancyBboxPatch(
                (bx, by), bw, bh, boxstyle="round,pad=0.02,rounding_size=0.18",
                facecolor=bfc, edgecolor=bec, linewidth=1.05,
            ))
            ax_a.text(bx + bw / 2, by + bh * 0.66, bt, ha="center", va="center", fontsize=6.3, fontweight="bold", color=btc)
            ax_a.text(bx + bw / 2, by + bh * 0.28, bs, ha="center", va="center", fontsize=5.6, color=neut["ink_sub"])
        # Arrows & bottom 2-Hue tonal strip (neutral -> blue lt/mid/ln -> single coral accent)
        ax_a.annotate("", xy=(3.62, 2.38), xytext=(3.12, 2.38), arrowprops=dict(arrowstyle="-|>", color=neut["stroke"], lw=1.0, mutation_scale=7))
        ax_a.annotate("", xy=(6.87, 2.38), xytext=(6.37, 2.38), arrowprops=dict(arrowstyle="-|>", color=ramps["blue"]["main"], lw=1.0, mutation_scale=7))
        strip_specs = [
            (neut["slate_bg"], neut["rule_dk"], neut["ink"], "Hdr"),
            (ramps["blue"]["lt"], ramps["blue"]["dk"], ramps["blue"]["dk"], "S0"),
            (ramps["blue"]["mid"], ramps["blue"]["dk"], ramps["blue"]["dk"], "S1"),
            (ramps["blue"]["ln"], ramps["blue"]["dk"], ramps["blue"]["dk"], "Hot"),
            (ramps["coral"]["mid"], ramps["coral"]["dk"], ramps["coral"]["dk"], "Cold"),
        ]
        for si, (sfc, sec, stc, slbl) in enumerate(strip_specs):
            sx0 = 0.4 + si * 1.84
            ax_a.add_patch(patches.Rectangle((sx0, 0.42), 1.76, 0.78, facecolor=sfc, edgecolor=sec, lw=0.75))
            ax_a.text(sx0 + 0.88, 0.81, slbl, ha="center", va="center", fontsize=5.6, fontweight="bold", color=stc)

        # (2) Mini Grouped Bar Chart (6 series!)
        ax_b = fig.add_subplot(bot[0, 1])
        ax_b.spines["top"].set_visible(False)
        ax_b.spines["right"].set_visible(False)
        ax_b.spines["left"].set_color(neut["stroke"])
        ax_b.spines["bottom"].set_color(neut["stroke"])
        ax_b.grid(True, axis="y", linestyle="--", color=neut["grid"], lw=0.55, alpha=0.85)
        ax_b.set_axisbelow(True)
        xg = np.arange(2)
        bw = 0.14
        bar_fams = ["slate", "red", "coral", "indigo", "teal", "blue"]
        bar_vals = [
            [0.52, 0.46],
            [0.34, 0.28],
            [0.61, 0.54],
            [0.72, 0.68],
            [0.86, 0.82],
            [0.95, 0.92],
        ]
        for bi, (bfam, bv) in enumerate(zip(bar_fams, bar_vals)):
            htc = "///" if bfam == "red" else None
            ax_b.bar(
                xg + (bi - 2.5) * bw, bv, width=bw * 0.92,
                color=ramps[bfam]["bar"], edgecolor=neut["stroke"], lw=0.45, hatch=htc, zorder=3,
            )
        ax_b.text(
            1 + 2.5 * bw, 0.96, "2.8×", ha="center", va="bottom",
            fontsize=5.8, fontweight="bold", color=ramps["blue"]["dk"],
            bbox=dict(boxstyle="round,pad=0.08", fc="#FFFFFF", ec="none", alpha=0.95),
            zorder=5,
        )
        ax_b.set_xticks(xg)
        ax_b.set_xticklabels(["W1", "W2"], fontsize=6.0)
        ax_b.set_ylim(0, 1.15)
        ax_b.set_yticks([0.0, 0.5, 1.0])
        ax_b.tick_params(labelsize=5.6)
        ax_b.set_title("Eval Bars (6 Series)", fontsize=6.6, loc="left", pad=4, color=neut["ink"])

        # (3) Mini Multi-Curve Line Plot (5 series!)
        ax_l = fig.add_subplot(bot[0, 2])
        ax_l.spines["top"].set_visible(False)
        ax_l.spines["right"].set_visible(False)
        ax_l.spines["left"].set_color(neut["stroke"])
        ax_l.spines["bottom"].set_color(neut["stroke"])
        ax_l.grid(True, axis="both", linestyle="--", color=neut["grid"], lw=0.55, alpha=0.85)
        ax_l.set_axisbelow(True)
        xl = np.arange(5)
        curves = [
            ("blue",   [98, 96, 95, 93, 91], "-",  "o", 1.9, 6),
            ("teal",   [95, 91, 88, 84, 80], "-",  "^", 1.6, 5),
            ("amber",  [92, 82, 73, 62, 54], "--", "s", 1.3, 4),
            ("plum",   [88, 74, 58, 45, 36], "-.", "D", 1.2, 4),
            ("red",    [86, 62, 39, 22, 14], ":",  "v", 1.3, 4),
        ]
        ax_l.fill_between(xl, [87, 84, 83, 81, 79], [99, 98, 97, 96, 94], color=ramps["blue"]["lt"], alpha=0.8, zorder=1)
        for lfam, ly, ls, mk, lw, zo in curves:
            ax_l.plot(
                xl, ly, linestyle=ls, marker=mk, color=ramps[lfam]["main"],
                linewidth=lw, markersize=3.4, markeredgecolor="#FFFFFF", markeredgewidth=0.45, zorder=zo,
            )
        ax_l.set_xticks(xl)
        ax_l.set_xticklabels(["1", "4", "16", "64", "256"], fontsize=5.6)
        ax_l.set_ylim(0, 108)
        ax_l.set_yticks([0, 50, 100])
        ax_l.tick_params(labelsize=5.6)
        ax_l.set_title("Eval Curves (Same Ramp)", fontsize=6.6, loc="left", pad=4, color=neut["ink"])

    ex_dir = SKILL_DIR / "examples"
    save_and_audit_exp_pdf(
        fig,
        ex_dir / "theme_gallery.pdf",
        preview_png=ex_dir / "theme_gallery.png",
        dpi=200,
        tight=False,
    )
    set_paper_theme("morandi_sigmod")


if __name__ == "__main__":
    build_theme_gallery()
