# Top-Conference Experimental, Statistical, Manifold, Cortical & Medium-Adaptive Plot Standards (v20)

Empirically calibrated against **61 published SIGMOD & VLDB experimental evaluation plots** across 14 papers (`RetroInfer`, `PDX`, `LeCo`, `BtrBlocks`, `ALP`, `FastLanes`, `RaBitQ`, `PQCache`, `GPUJoins`, `GTS`, `Starling`, plus SIGMOD E&A benchmarks) and foundational scientific visualization literature (*Weissgerber et al., PLOS Biology 2015*; *Wattenberg et al., Distill 2016*; *Rougier et al., PLOS Comp. Biol. 2014*; *Crameri et al., Nature Comms. 2020*; *PlotGen 2025*; *Chart2Code ACL 2026*; *Nature* Figure Guide; *Matplotlib* per-artist rasterization), powered by [palette_themes.py](../scripts/palette_themes.py), [exp_plot_toolkit.py](../scripts/exp_plot_toolkit.py), and [scientific_idioms.py](../scripts/scientific_idioms.py).

---

## 0. v20 Hard Scientific Integrity Contract: Real-Data Isolation & Provenance Guard

1. **Strict Production vs. Demo-Data Isolation**:
   - Production plotters in [scripts/exp_plot_toolkit.py](../scripts/exp_plot_toolkit.py) and [scripts/scientific_idioms.py](../scripts/scientific_idioms.py) (`plot_dense_3arm_tsne`, `plot_gradcam_attribution_grid`, `plot_moe_routing_dynamics`, etc.) **require real verified experimental/embedding/attribution inputs** and raise `ValueError` when required data arrays are `None`/empty or tagged `provenance="generated"`.
   - Synthetic layout-demonstration generators live **exclusively** in `examples/demo_scientific_idioms.py` (`demo_dense_3arm_tsne`, `demo_moe_routing_dynamics`, `demo_gradcam_attribution_grid`, etc.), tagged explicitly with `{"is_demo": True, "provenance": "synthetic_demo", "demo_notice": "Illustrative synthetic data for visual layout demonstration only"}`. Never import `demo_scientific_idioms.py` in production manuscript figures!
2. **Two-Way Weissgerber Statistical Honesty (`validate_plot_data_provenance`)**:
   - **When raw observations exist** (`raw_values`, `paired_ids`): unmask hidden skew, outliers, bimodality, and per-task consistency using `plot_raincloud_or_dot_box`, `plot_paired_comparison`, or `plot_paired_slopegraph`.
   - **When ONLY summary statistics exist** (`mean` / `std` / `se` / `ci` without `raw_values`, or group aggregates without `paired_ids`): `validate_plot_data_provenance(data_spec, plot_kind)` **raises `ValueError`** if `plot_kind` requests raw scatter, jitter, violin, raincloud, or paired lines! Plot honest point-interval / CI forest / error-bar summaries instead — **never fabricate synthetic raw points behind summary statistics**.
   ```python
   from exp_plot_toolkit import validate_plot_data_provenance

   # Validates provenance ("observed") and ensures raw arrays exist for distribution/paired plots:
   prov = validate_plot_data_provenance(
       {"raw_values": {"Baseline": base_vals, "Ours": ours_vals}, "provenance": "observed"},
       plot_kind="raincloud",
   )
   ```

---

## 1. Empirical Findings From Published Evaluation Plots

| Visual Dimension | Published Benchmark (`61` plots) | Common Draft Pitfall | v20 Standard |
| :--- | :--- | :--- | :--- |
| **Color Selection by Variable Nature** | Categorical: median `5` `[IQR 3–7]`; Continuous/Diverging: perceptual ramps | Rainbow/jet maps, or artificially capping multi-series plots at 2 hues | **`select_variable_colormap(var_kind, n_categories, cvd_safe=True)`** (`"categorical"`, `"sequential"`, `"diverging"`, `"cyclic"` — *Crameri et al., 2020*; up to `12` harmonized theme families via `get_series_cycle(n)`) |
| **Data HSV Saturation** | **Median `0.50`** `[IQR 0.42–0.65]` | Neon Tailwind `0.85–1.00` clashing with calm schematics | **Continuous 6-stop ramp from the active paper theme**: gentle `bar` fills (`sat 0.31–0.59`) + crisp `*_line` strokes (`sat 0.41–0.68`) → zero Arch↔Eval contrast shock |
| **Printed Font Size** | **Median `5.6–7.5 pt`** | Authoring at `10.6 in` width then shrinking to `7.0 in` (`3.5 pt` text!) | **1:1 physical inches** (`7.0 in` spanning / `3.33 in` 1-col); ticks `6.3–6.8 pt`, labels `7.0–7.6 pt`, annotations **`>= 5.8 pt`** |
| **Method Color Identity** | **100% locked across entire paper** | "Ours" flips Blue → Teal → Orange across Figs 1–8 | **Single Paper-Wide Theme (`set_paper_theme(...)`) + Method Color Registry** verified via `audit_paper_color_harmony(...)` |
| **Legends & Labels** | **Frameless top bar** or direct collision-free curve labels | Thick boxed legends colliding with curves/peaks | `frameon=False` above axes, or **`place_non_overlapping_labels(ax, points_xy, labels, ...)`** + `--audit-overlap` |
| **Subfigure Titles** | **Centered BELOW each subplot** (`(a) ...`, `(b) ...`) in ACM/IEEE/INFORMS proceedings | `ax.set_title("(a) ...")` colliding with top legends | Place `(a)/(b)/(c)` **below** subplots via `set_bottom_subcaption(ax, ...)` (`top_subcaption_warning`); use `PanelSpec(..., label_style="nature_lower")` for *Nature* top-left `a–d` composites |

---

## 2. Variable-Driven Color Selection & Whole-Paper Theme Palette (`EXP_PALETTE`)

`exp_plot_toolkit.py` pulls `EXP_PALETTE`, `SERIES_CYCLE`, and `SERIES_LINE_CYCLE` live from [palette_themes.py](../scripts/palette_themes.py) (`morandi_sigmod`, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, `okabe_calm` — full hex tables in [color-themes.md](./color-themes.md)). Use **`select_variable_colormap`** to match color encoding to the scientific variable rather than applying a rigid 2-hue diagram rule to quantitative data:

```python
from exp_plot_toolkit import select_variable_colormap

cat_colors = select_variable_colormap("categorical", n_categories=6, cvd_safe=True)["colors"]
seq_cmap   = select_variable_colormap("sequential", cvd_safe=True)["cmap"]   # Crameri "batlow"
div_cmap   = select_variable_colormap("diverging", cvd_safe=True)["cmap"]    # Crameri "vik" (zero-centered)
cyc_cmap   = select_variable_colormap("cyclic", cvd_safe=True)["cmap"]       # Crameri "romao"
```

### Default Theme (`morandi_sigmod`) Semantic Role Tokens

| Semantic Role | Bar Fill Token (`bar`) | Default Hex | Line Stroke Token (`main`) | Default Hex | Typical Usage |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **Ours — Primary** | `ours_primary` / `blue` | `#608AB3` | `ours_primary_line` / `blue_line` | `#436E98` | Primary proposed method |
| **Ours — Secondary** | `ours_secondary` / `teal` | `#5DA789` | `ours_secondary_line` / `teal_line` | `#45876D` | Secondary proposed variant / ablation |
| **Ours — Tertiary** | `ours_tertiary` / `amber` | `#BE9C62` | `ours_tertiary_line` / `amber_line` | `#A17C3D` | Third variant / warm focal series |
| **Verified / Exact** | `aux_sage` / `sage` | `#80AB6E` | `sage_line` | `#5F8A4C` | Lossless / verified / exact-match series |
| **Baseline — Primary** | `baseline_dark` | `#5A6677` | `slate_dk` | `#3E4651` | Strongest reference baseline |
| **Baseline — Secondary** | `baseline_mid` / `slate` | `#788596` | `slate_line` | `#5A6677` | Secondary neutral baseline |
| **Failure / Alert** | `alert_primary` / `red` | `#B86B70` | `alert_primary_line` / `red_line` | `#A3484E` | Failing heuristic / collapse cliff (never assign red to your own bound/method!) |
| **Extended Series 7–12** | `coral`, `indigo`, `plum`, `cyan`, `olive`, `bronze` | Harmonized | `*_line` | Harmonized | Multi-baseline suites (`get_series_cycle(n)`) |
| **Chrome** | `ink`, `ink_sub`, `spine`, `grid` | `#1F242B`, `#4A525E`, `#2D3139`, `#E1E5EA` | — | — | Labels, ticks, `0.80 pt` spines, `0.55 pt` subtle dashed grid |

---

## 3. The 4-Channel Emphasis Rule & Tight Physical-Size Layout

1. **Hue & Saturation**: Quiet neutral slate baselines (`#5A6677` / `#788596`) vs. confident Morandi blue/teal proposed series (`#436E98` / `#45876D`).
2. **Stroke Weight, Style, Marker & `zorder`**: Ours = solid (`lw=2.0–2.2`), filled marker (`mec="white", mew=0.6`), `zorder=6`; Baselines = lighter (`lw=1.2–1.5`), dashed/dotted or hollow markers, `zorder=3–4`.
3. **Collision-Free Delta Callouts**: Max `1–2` concise borderless callouts (`2.97×`, `−75.1%`) + `add_better_arrow(...)` (`↑/↓ better`). For dense multi-point/Pareto/log-CDF labels, call **`place_non_overlapping_labels(ax, points_xy, labels, fontsize=7.0)`** for deterministic collision-free placement with `#FFFFFF` halos and Manhattan/straight leaders.
4. **1:1 Physical Authoring & Tight Headroom**: Author spanning 2-column grids at `figsize=(7.0, 2.05–2.45)` and 1-column plots at `figsize=(3.33, 1.9–2.35)`, lock upper headroom via `tighten_ylim(ax, y_max=peak, headroom=1.16)`, call `apply_tight_academic_layout(fig, ...)`, and export via `save_and_audit_exp_pdf(..., tight=True, pad_inches=0.02)`.

---

## 4. Distribution, Paired & Manifold Plotters (`exp_plot_toolkit.py`)

### 4.1 Independent Distributions & Paired Comparisons (*Weissgerber et al., 2015*)

1. **Group Distributions → `plot_raincloud_or_dot_box`** *(suppresses KDE half-violin automatically when $n < 4$ so density is never fabricated)*:
   ```python
   from exp_plot_toolkit import plot_raincloud_or_dot_box

   summary = plot_raincloud_or_dot_box(
       ax,
       data_dict={"Baseline": base_vals, "Ablation": abl_vals, "Ours": ours_vals},
       show_half_violin=True,
       show_box=True,
       show_dots=True,
       annotate_n=True,
   )
   ```
2. **Paired Before-vs-After / Per-Subject / Per-Task Comparisons → `plot_paired_comparison` & `plot_paired_slopegraph`**:
   ```python
   from exp_plot_toolkit import plot_paired_comparison, plot_paired_slopegraph

   # Clean paired dot / slope / difference view across matched tasks or subjects:
   paired_rep = plot_paired_comparison(
       ax1,
       before=baseline_scores,
       after=ours_scores,
       labels=["MMLU", "GSM8K", "HumanEval", "MATH", "SQL", "BioQA"],
   )
   # Or full directional slopegraph with concordant/regression coding:
   slope_rep = plot_paired_slopegraph(
       ax2,
       before=baseline_scores,
       after=ours_scores,
       labels=["MMLU", "GSM8K", "HumanEval", "MATH", "SQL", "BioQA"],
       cond_names=("Baseline", "Ours"),
       highlight_direction=True,
       higher_is_better=True,
   )
   ```

### 4.2 Honest Nonlinear Embedding Manifolds (*Wattenberg et al., Distill 2016*)
Never put fake Euclidean coordinate ticks on t-SNE/UMAP axes or pad point clouds with synthetic dots. Plot verified embeddings across multiple perplexities or training checkpoints with pure-vector 2D KDE iso-contours via `plot_embedding_manifold_grid(axes, embeddings_dict, cluster_labels, palette="okabe_ito", add_kde_contours=True, show_axes_frame=True, metric_badges=...)`.

---

## 5. Matrices, Cortical Maps & `asset_policy` (`hybrid_publication` vs. `vector_only`)

- **Compact Matrices & Anatomical Cortical Maps (`pcolormesh` + Vector Geometry)**:
  - `plot_similarity_matrix(ax, matrix, group_spans=..., cmap="vik", lower_triangle_only=False)` and `plot_cortical_or_functional_map(ax, region_scores, view="lateral"|"medial", cmap="batlow")` use `pcolormesh(..., shading="flat", rasterized=False)` and Catmull-Rom / triangle vector patches so axes, cell boundaries, and colorbars remain crisp vector paths (`0` accidental `imshow` / Gouraud colorbar bitmaps).
- **When Controlled Raster Layers Are Valid (`asset_policy="hybrid_publication"`, v20 Default)**:
  - Per *Nature* final-artwork specifications and *Matplotlib* per-artist rasterization (`rasterized=True`), two cases legitimately embed `>= 300 DPI` raster XObjects inside an otherwise vector figure (`editable_granularity="object_level_hybrid"`, verified via `verify_pdf_asset_policy(pdf_path, asset_policy="hybrid_publication", min_dpi=300)`):
    1. **Real Empirical Imagery (`AxesImage`)**: Real input photographs, microscopy, medical scans, or pixel-resolution empirical Grad-CAM overlays (`provenance="observed"`).
    2. **Heavy Scatter / Mesh Layers ($N \gtrsim 10^4$–$10^6$ points)**: Passing `rasterized=True` on the dense scatter/collection artist (with `fig.savefig(..., dpi=300)` or `600`) keeps PDF size lightweight and rendering instant while keeping all axes, spines, ticks, legends, and text **100% crisp vector glyphs**!
  - When a venue or task explicitly requires **`asset_policy="vector_only"`**, avoid `AxesImage` and `rasterized=True` and verify `0` `/Image` XObjects via `verify_zero_raster_pdf(pdf_path)`.

---

## 6. Perceptual Area Scaling, Medium Adaptation & 3-Track Plot Audit (`PlotGen`)

1. **Area-Proportional Bubbles (*Rougier et al., 2014*)**: Always map scalar magnitude to circle **area** via `areas = encode_bubble_area(values, min_area=24.0, max_area=300.0)`, never linear radius.
2. **Medium Adaptation (`paper` | `talk` | `poster` | `social_mobile`)**: Call `apply_medium_style(fig, axes=None, medium="talk"|"social_mobile")` and decompose dense multi-panel paper figures into 1-takeaway progressive views (`audit_mobile_and_talk_readability`).
3. **Programmatic 3-Track Experimental Plot Audit (`audit_experimental_plot` + `audit_pdf_zero_overlap`)**:
   - Inspired by *PlotGen* (2025) and *Chart2Code* (ACL 2026), verify every generated plot against ground-truth data before export:
   ```python
   from exp_plot_toolkit import audit_experimental_plot, audit_pdf_zero_overlap

   report = audit_experimental_plot(
       fig,
       expected_data={"series": {"Ours": ours_scores, "Baseline": baseline_scores}},
   )
   assert report["passed"], report  # Checks numeric_fidelity, text_and_units, and visual_clarity!

   fig.savefig("eval_plot.pdf", bbox_inches="tight", pad_inches=0.02, dpi=300)
   ov = audit_pdf_zero_overlap("eval_plot.pdf")
   assert ov["passed"], ov
   ```
