# Publication Visual Parity Standard & Anti-Toy-Diagram Rubric (v18)

> **Why v18 Exists:** Passing negative defect gates (`0` overlaps, `0` raster `/Image` XObjects, `cartoon_score == 0`, `crowded_cell_count == 0`) is **necessary**, NOT **sufficient** for Nature, Science, NeurIPS Oral, ICML, or OSDI/SIGMOD publication parity! A sterile 3-box flowchart or a 7-wedge cartoon brain passes every automated hygiene check — and still fails an experienced reader's 3-second visual benchmark against real papers like *NeuroCogMap*, *Advancing Expert Specialization for Better MoE (NeurIPS'25 Oral)*, *U-Net*, *CLIP*, *Transformer*, *ResNet*, *Grad-CAM*, *Weissgerber (PLOS Biol.)*, *Distill t-SNE*, *Rougier (PLOS Comp. Biol.)*, and *Crameri (Nature Comms.)*.

---

## 1. The Anti-Toy-Diagram Law (Law 21 — Positive Visual Parity)

Never collapse a landmark scientific or AI visual metaphor into a postage-stamp box caricature. Enforce these **8 Concrete Visual-Parity Substitutions**:

| Common "Toy / Caricature" Failure (REJECT!) | v18 Publication-Parity Standard (USE THIS!) | Direct Skill API |
| :--- | :--- | :--- |
| Flat rectangle labeled `"LLM Layers"` or `"4-Tier Hierarchy"` | **Tilted Isometric 3D Stacked Layer Planes** (`L1..L32`) & **4-Tier Tilted Isometric Cognitive Hierarchy Pyramid** (`Perception → Representation → Abstraction → Application`) with side-extrusion depth | `DrawioBuilder.add_isometric_plane_stack`, `add_isometric_hierarchy_pyramid`, `scientific_idioms.plot_isometric_layer_stack`, `plot_isometric_hierarchy_pyramid` |
| Flat 7-slice cartoon bean/potato brain with white text boxes pasted over lobes | **3D Analytic-Phong Sulcal-Shaded Inflated Human Cortical Hemispheres** (`~5,000+` pure-vector triangles, real Sylvian/Central/STS/IPS/Calcarine sulcal relief, smooth continuous scalar field, luminous studio softbox lighting, `0` rasters!) | `exp_plot_toolkit.plot_cortical_or_functional_map(..., style="inflated_3d")` / `scientific_idioms.plot_3d_inflated_cortex` |
| Generic arrow list for circuit/feature-to-layer mappings | **Circular Bezier Chord Connectome** (weighted solid activation / dashed inhibition chords) + **Layer × Parcel Proportional Bubble Matrix** + **Multi-Stage Cubic-Bezier Alluvial/Sankey Ribbons** | `scientific_idioms.plot_circular_chord_connectome`, `plot_layer_parcel_bubble_matrix`, `plot_alluvial_sankey_flow` |
| Plain multi-series bar chart for 6-benchmark × 4-method evaluation or flat bar shift plot | **Radial Polar Grouped Bar Chart with Centered `Overall Avg.` Inset** (for circular multi-benchmark comparisons) + **Shaded Green/Rose Half-Plane 95% CI Forest Shift Plot** + **Mirrored Bi-Directional Correspondence Bars** + **Paired Lower-Triangle Bracketed RSA Strip** | `scientific_idioms.plot_radial_polar_grouped_bars`, `plot_ci_forest_shift`, `plot_mirrored_correspondence_bars`, `plot_split_lower_triangle_rsa_pair`, `plot_correspondence_card_grid` |
| 6 single boxes claiming to be U-Net | **True 5-Level Paired Double-Conv U-Net**: proportional bar height ($\propto \log H$) & width ($\propto \log C$), dashed crop region, **white copied skip slab glued flush (`0 px`) against blue up-conv slab**, rotated vertical resolution labels, and full 5-color semantic arrow legend (`conv 3×3`, `copy and crop`, `max pool`, `up-conv`, `conv 1×1`) | `DrawioBuilder.add_unet_paired_stage` |
| Rectangular `"Text Encoder"` / `"Image Encoder"` boxes claiming to be CLIP | **True CLIP Funnel Trapezoid Encoders**, stacked prompt/image card decks, orthogonal bus-forking `T_1..T_N` & `I_1..I_N` vector rails, `... / ⋱` $N\times N$ contrastive diagonal matrix, and stage `(2)→(3)` zero-shot cosine-row argmax | `DrawioBuilder.add_trapezoid_encoder`, `add_stacked_card_deck`, `add_vector_rail`, `add_fork_fan_edges`, `add_contrastive_matrix_grid` |
| 1 tiny router box + 60-dot scatter claiming to be MoE Oral Fig. 1 | **Full Formula-to-Dynamics-to-Manifold Visual Proof**: top display equations ($\mathcal{L}_v$, $\mathcal{L}_o$) → Before/After numerical routing score matrix → 64-expert token balance + sorted variance spectrum + 500-step training divergence → **True Circular Venn Overlap → Repulsion** + **2,400+ pt High-Density 3-Arm t-SNE** | `scientific_idioms.plot_moe_routing_dynamics`, `plot_venn_specialization_contrast`, `plot_dense_3arm_tsne` |
| 5-point toy line chart for Rougier Paper-vs-Talk, or missing Transformer/Grad-CAM | **Authentic 210-Trajectory Dynamical System with Origin Inset (Paper) vs. 7 Bold Exemplars + Separatrix + Enlarged Warm Inset (Talk/Mobile)**; **True Vaswani `N×` Transformer Stack + Sine PE + Micro Attention**; **Controlled `Cat × Dog × Method` Grad-CAM Attribution Grid** | `scientific_idioms.plot_rougier_paper_vs_talk_dynamical`, `plot_gradcam_attribution_grid`, `DrawioBuilder.add_transformer_block`, `add_sine_pe_node` |
| **Pure-text / prose-card case-study sub-panel** (rectangular text boxes filled with descriptive sentences and zero data graphics — thin & hollow!) | **Visual-Evidence Correspondence Triads**: every case-study / comparison row MUST embed real visual evidence — e.g. **localized 3D cortical/feature ROI surface** + **observed-vs-null similarity distribution gauge** + **layer-depth activation profile (`L1..L32`) & tier strip** — keeping text strictly to concise IDs, `<= 4`-word labels, and metrics! | `scientific_idioms.plot_correspondence_card_grid` (`has_prose_only_cards == False`, `visual_elements >= 3 * n_cards`) |

---

## 2. Five Positive Publication-Craft Dimensions (Mandatory Visual Review Gate)

Before declaring ANY figure complete, inspect the rendered 2× PNG via `read_file` and score all **5 Positive Craft Dimensions** (require **>= 4/5 on every dimension**; zero tolerance for Dimension 5 micro-defects):

1. **Structural Visual Metaphor Fidelity (`1–5`)**: Does geometry itself encode the scientific structure (e.g., U-Net height/width = resolution/channels, CLIP trapezoid = dimensionality funnel, isometric planes = layer depth, 3D inflated cortex = anatomical sulcal topology, Sankey width = flow mass)?
2. **Real Scientific Data Density (`1–5`)**: Do quantitative/projection panels look driven by genuine rich scientific evidence (hundreds/thousands of points in manifolds/trajectories, full 95% CIs, raw parcel dots behind bars, paired individual slopes, realistic multi-block RSA structure) — never sparse 20-dot toy placeholders?
3. **Aesthetic Luminosity & Layered Depth (`1–5`)**: Are colors serene, luminous, perceptually uniform, and CVD-safe (`batlow`, `vik`, `lipari`, `neurocog_div`, Nature Morandi pastels `#9DC29B / #DFC98A / #CE8FA0 / #7BAEB0`) with soft depth hierarchy — zero dark muddiness, zero neon rainbow/jet distortion, zero cartoon SaaS banners?
4. **Spacious Canvas Allocation & Multi-Panel Narrative Flow (`1–5`)**: Does every complex figure receive the canvas real estate it genuinely needs (e.g. dedicated full-width rows or full-page Nature plates — NEVER cramming 4 landmark architectures into postage-stamp quadrants)? Does the eye follow a clear narrative arc (`a → b → c → ...`) within 5 seconds?
5. **Zero Micro-Defects & Cross-Platform Glyph/Vector Purity (`Pass/Fail`)**:
   - **`0` raster `/Image` XObjects** in PDF and **`0` `<image>`** tags in SVG (`pcolormesh` + `PolyCollection`, NEVER `imshow` or default Gouraud colorbars).
   - **`0` missing-glyph tofu boxes (`▯`)** (use Mathtext `$\vdots$`, `$\ddots$`, `$\cdots$` and portable ASCII/Latin tags unless explicit CJK font embedding is configured).
   - **`0` text–curve / text–arrow / legend–peak / border collisions** and **`0` stretched non-circular circles** (`set_aspect("equal")` on all Venn, chord, polar, cortical, and RSA panels).
   - **Printed legibility `>= 5.5 pt`** in paper mode (`>= 9–11 pt` in `talk`/`social_mobile` mode).

---

## 3. Two-Sided Goldilocks Spatial-Equilibrium & Anti-Pendulum Balance Law (Law 22)

> **Why Law 22 Exists:** Visual balance is **two-sided**, never a one-directional dial. Over-reacting to *"too cramped"* produces hollow, thin, wide-margin layouts with gaping empty corners; over-reacting to *"too sparse / thin"* produces suffocating, wall-to-wall stuffed canvases. Both extremes fail Nature and NeurIPS aesthetic discipline.

### 3.1 Empirically Calibrated Two-Sided Bands (`audit_spatial_balance` / `composite_figure_toolkit.py audit-balance`)

Calibrated directly on published reference plates (*NeuroCogMap Figs. 1, 3, 5*, *NeurIPS'25 Oral MoE Fig. 1*, *CLIP Fig. 1*, *Transformer Figs. 1–2*, *U-Net Fig. 1*, *Rougier Fig. 3*) over a `24 × 24` spatial tile grid:

| Figure Genre (`--genre`) | Active Occupancy (`occ`) | Global Ink Ratio (`ink`) | Sparse Tiles (`low_t`) | Max Contiguous Dead Zone (`dead`) | Outer Blank Margin (`outer`) | Dense/Cramped Tiles (`dense_t`) | Quadrant Std (`quad_std`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`composite`** *(Nature / NeuroCogMap / MoE multi-panel)* | **`0.83 – 0.96`** | **`0.18 – 0.38`** | **`0.05 – 0.24`** | **`<= 0.025`** | **`0.012 – 0.058`** | **`<= 0.32`** | **`<= 0.14`** |
| **`architecture`** *(ResNet / Transformer / U-Net / CLIP schematics)* | **`0.64 – 0.88`** | **`0.14 – 0.34`** | **`0.14 – 0.40`** | **`<= 0.042`** | **`0.012 – 0.060`** | **`<= 0.32`** | **`<= 0.18`** |
| **`plot_grid`** *(Multi-panel empirical & statistical grids)* | **`0.72 – 0.94`** | **`0.14 – 0.36`** | **`0.08 – 0.32`** | **`<= 0.035`** | **`0.012 – 0.060`** | **`<= 0.32`** | **`<= 0.16`** |

Every figure must report **`status == "balanced"` (`sparse_issues == []` AND `cramped_issues == []`)**:
- Violations below the lower bound trigger **`status = "too_sparse"`** (e.g., `excess_outer_margin`, `empty_dead_zone`, `sparse_tile_deserts`, `under_occupied_canvas`, `anemic_ink_weight`).
- Violations above the upper bound trigger **`status = "too_cramped"`** (e.g., `suffocated_outer_margin`, `over_occupied_wall_to_wall`, `over_inked_clutter`, `cramped_hotspot_tiles`, `no_breathing_tiles`).

### 3.2 Anti-Pendulum Repair Rules (NEVER Swing Between Extremes!)

- **When `status == "too_sparse"` — DO NOT stuff decorative filler boxes or verbose prose!** Instead, fix geometry cleanly in this exact order:
  1. **Tighten the room first**: trim wasted outer whitespace (`figsize` / `outer_pad_in` / Draw.io canvas `W × H`) and match the figure's natural aspect ratio (e.g., NeurIPS Oral MoE panoramic `W/H ≈ 2.68`, not a tall box with empty sky; authentic Ronneberger U-Net canyon `~1.6:1`, not a stretched `3:1` empty trough).
  2. **Eliminate hollow card bellies & asymmetric voids**: fit card heights snugly to their text (`min(0.32, ...)`), add the missing natural domain counterpart (e.g., the fixed `Cat & Dog` input scene column beside Grad-CAM heatmaps, or a vertical operation legend column flanking an expanding path), and align display equations symmetrically across header bands.
  3. **Scale primary visual weight gently (`+10–18%`)**: enlarge cortical hemispheres, chord ring radii, ribbon alpha, stroke contrast, and display math size while preserving crisp `18–28 px` inter-zone breathing corridors.
- **When `status == "too_cramped"` — DO NOT shrink everything into postage stamps!** Instead:
  1. **Restore clean breathing corridors** (`outer >= 0.015`, `low_t >= 0.05–0.14`) by widening panel gutters by `8–15%` or splitting an overloaded mega-plate into two focused figures (Law 2 / Law 16).
  2. **Trim redundant chrome & dense labels**, keeping `dense_t <= 0.32` and `crowded_cell_count == 0`.

---

## 4. v18 Verified Benchmark Plate Gallery (`examples/v18_*.{pdf,png,svg,drawio}`)

All **6 full-scale plates** pass **100% pure-vector (`0` rasters)**, **`craft_tier == "high"` / `cartoon == 0` / `crowded == 0`**, AND **Law 22 Two-Sided Goldilocks Spatial Balance (`status == "balanced"`, `sparse_issues == []`, `cramped_issues == []`)**:

| Plate | Target Benchmark Papers | Goldilocks Metrics (`occ / ink / dead / outer / dense`) | Pure-Vector Output |
| :--- | :--- | :---: | :--- |
| **Plate 1** | NeuroCogMap `Figure_1` (Human vs LLM 3D cortical alignment, isometric construction pipeline, connectome + Layer×Parcel bubble matrix + 4-stage alluvial flow) | `balanced` (`0.905 / 0.324 / 0.016 / 0.048 / 0.236`) | `examples/v18_neurocogmap_overview_and_structure.{svg,pdf,png}` |
| **Plate 2** | NeuroCogMap `Figure_3` + `Figure_5` (Circular chord connectome, half-plane 95% CI forest, radial polar AUROC + inset, 2×2 3D inflated cortex, mirrored bars, paired cards, split RSA) | `balanced` (`0.878 / 0.267 / 0.012 / 0.046 / 0.160`) | `examples/v18_neurocogmap_hallucination_and_cortex.{svg,pdf,png}` |
| **Plate 3** | NeurIPS 2025 Oral MoE `Figure_1` (Display objectives $\mathcal{L}_v, \mathcal{L}_o$, before/after routing matrix, 64-expert balance, variance spectrum, 500-step divergence, circular Venn repulsion, 2,400-pt 3-arm t-SNE) | `balanced` (`0.899 / 0.221 / 0.010 / 0.057 / 0.106`) | `examples/v18_moe_oral_optimization_to_evidence.{svg,pdf,png}` |
| **Plate 4A** | ResNet `Fig. 2/5` + Transformer `Fig. 1/2` + Full 5-Level U-Net `Fig. 1` (100% native editable `.drawio` + `0`-raster PDF) | `balanced` (`0.825 / 0.189 / 0.028 / 0.047 / 0.101`) | `examples/v18_classic_ai_unet_resnet_transformer.{drawio,pdf,png}` |
| **Plate 4B** | CLIP `Fig. 1` (trapezoid encoders, stacked decks, bus-forking rails, `⋱` contrastive matrix, zero-shot flow) + Grad-CAM `Fig. 1` (`4`-col `Input + 3 Methods` Crameri `batlow` grid) | `balanced` (`0.726 / 0.264 / 0.031 / 0.043 / 0.167`) | `examples/v18_classic_ai_clip_and_gradcam.{drawio,svg,pdf,png}` |
| **Plate 5** | Weissgerber `Fig. 1/2` + 5-Perplexity Distill t-SNE + Authentic 210-Trajectory Rougier `Fig. 3/6` + Crameri `Fig. 1/2` 2D perceptual surface, CIE $L^*$ & 4-mode CVD matrix | `balanced` (`0.936 / 0.274 / 0.010 / 0.042 / 0.179`) | `examples/v18_xin_da_ya_methodology_masterclass.{svg,pdf,png}` |
