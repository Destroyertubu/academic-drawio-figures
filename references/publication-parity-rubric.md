# Publication Visual Parity, Explanatory Subtraction & Spatial-Equilibrium Rubric (v20)

> **Purpose:** Passing negative hygiene gates (`0` text overlaps, `cartoon_score == 0`, `crowded_cell_count == 0`) is **necessary**, not **sufficient**, for *Nature*, *Nature Communications*, *NeurIPS*, *ICML*, *OSDI*, or *SIGMOD* figures. At the same time, genuine scientific visual craft never means fabricating dense point clouds or piling decorative 3D primitives onto simple diagrams. In **v20**, visual parity is governed by **relational encoding fidelity**, **real-data statistical honesty**, the **Explanatory Subtraction Test**, and **Two-Sided Goldilocks Spatial Balance**.

---

## 1. Anti-Toy-Diagram Visual Encodings & Explanatory Subtraction (Law 21)

### 1.1 The Explanatory Subtraction Test (*Borkin et al., IEEE InfoVis 2013*)
Recognizable visual metaphors and concrete structural representations improve reader comprehension and recall (*Borkin et al., 2013*) **only when bounded by scientific faithfulness**. Before adding any isometric stack, 3D surface, chord ribbon, frame, or icon, ask:
> *"What exact scientific relation, dimension, or boundary is lost if this visual element is removed or flattened?"*

- **Keep & encode structurally** when geometry directly represents a scientific variable (e.g., slab height/width = spatial resolution/channels; trapezoid = dimensionality compression; isometric plane stack = indexed transformer layers `L1..LN`; inflated cortical mesh = anatomical sulcal topology; alluvial width = conserved flow mass).
- **Strip & keep minimal (`complexity="auxiliary"` fast-path)** when a clean 2D block, timeline, or direct plot communicates the mechanism without clutter. `primitive_inventory` counts in `drawio_toolkit.py` are **neutral diagnostic metadata** — never pile up 3D stacks, trapezoids, or ribbons on auxiliary figures to game a craft score!

### 1.2 Relation-Driven Visual Substitutions (No Caricature Boxes, No Rigid Point Quotas)

| "Toy / Caricature" Anti-Pattern (Avoid) | v20 Relation-Faithful Encoding (Use When Relation Warrants) | Toolkit API (`scripts/*`) |
| :--- | :--- | :--- |
| Flat prose box labeled `"LLM Layers"` or `"Hierarchy"` when layer depth / tier mapping is the claim | **Indexed Isometric Layer Planes** (`L1..LN`) or **Tilted Hierarchy Pyramid** where vertical/depth axis maps to actual layer index or abstraction tier | `DrawioBuilder.add_isometric_plane_stack`, `add_isometric_hierarchy_pyramid`, `scientific_idioms.plot_isometric_layer_stack`, `plot_isometric_hierarchy_pyramid` |
| Cartoon potato/bean brain with text boxes pasted over lobes | **Anatomical Cortical Parcel Map** (`C^1` Catmull-Rom pial parcels or 3D analytic-Phong sulcal-shaded inflated hemispheres driven by real parcel scores) | `exp_plot_toolkit.plot_cortical_or_functional_map`, `scientific_idioms.plot_3d_inflated_cortex` |
| Unordered arrow list for weighted region-to-layer connectivity | **Circular Bezier Chord Connectome**, **Layer × Parcel Proportional Bubble Matrix**, or **Multi-Stage Alluvial/Sankey Flow** driven by measured weights | `scientific_idioms.plot_circular_chord_connectome`, `plot_layer_parcel_bubble_matrix`, `plot_alluvial_sankey_flow` |
| Naked `Mean ± SE` bar charts hiding distributions or paired shifts | **Raincloud / Jittered Dot-Box** (when raw values exist), **Paired Comparison / Slopegraph** (when paired IDs exist), or **95% CI Forest / Mirrored Shift** (when reporting effect intervals) | `exp_plot_toolkit.plot_raincloud_or_dot_box`, `plot_paired_comparison`, `plot_paired_slopegraph`, `scientific_idioms.plot_ci_forest_shift`, `plot_mirrored_correspondence_bars`, `plot_split_lower_triangle_rsa_pair` |
| 6 identical text boxes claiming to be U-Net | **Multi-Scale Paired Double-Conv U-Net**: bar height $\propto$ spatial resolution, width $\propto$ channels, dashed crop region, flush copied skip slab, and operation arrow legend | `DrawioBuilder.add_unet_paired_stage`, `add_tensor_volume_bar` |
| Uniform boxes claiming to be CLIP contrastive pretraining | **Funnel Trapezoid Encoders**, input card decks, bus-forking `T_1..T_N` & `I_1..I_N` vector rails, $N\times N$ diagonal inner-product grid, and zero-shot row readout | `DrawioBuilder.add_trapezoid_encoder`, `add_stacked_card_deck`, `add_vector_rail`, `add_fork_fan_edges`, `add_contrastive_matrix_grid` |
| Disconnected router box without gating weights or real training evidence | **Fork-and-Merge MoE Routing Graph** (explicit top-$k$ weights, active vs. dimmed inactive experts) paired with **verified** load/variance logs & embedding manifolds at their true experimental $n$ | `DrawioBuilder.add_moe_routing_fan`, `scientific_idioms.plot_moe_routing_dynamics`, `plot_dense_3arm_tsne`, `exp_plot_toolkit.plot_embedding_manifold_grid` |
| Dense print plot pasted verbatim onto slides/mobile, or uncontrolled attribution thumbnails | **Medium-Adapted Redesign** (`paper` full verified trajectories vs. `talk`/`social_mobile` progressive exemplar focus); **Fixed-Input Counterfactual Attribution Grid** using real images & real attribution maps | `exp_plot_toolkit.apply_medium_style`, `scientific_idioms.plot_rougier_paper_vs_talk_dynamical`, `plot_gradcam_attribution_grid`, `DrawioBuilder.add_transformer_block`, `add_sine_pe_node` |
| Pure-text prose cards inside case-study sub-panels | **Visual-Evidence Correspondence Cards**: pair concise IDs (`<= 4` words) with real localized data views (e.g., ROI activation, null-vs-observed distribution, layer profile) | `scientific_idioms.plot_correspondence_card_grid` |

> [!IMPORTANT]
> **No Arbitrary Point or Trajectory Quotas — Real Data Only in Production!**
> Never invent or pad synthetic points/trajectories to hit fixed numbers (such as `2,400` t-SNE points or `210` curves). Plot the **exact verified sample size $n$ and real recorded trajectories** from the experiment (`validate_plot_data_provenance`). Production plotters in `scripts/scientific_idioms.py` and `scripts/exp_plot_toolkit.py` raise `ValueError` on `None`/empty inputs or `provenance="generated"` empirical data; synthetic layout-demo generators live strictly in `examples/demo_scientific_idioms.py` (`is_demo=True`, `provenance="synthetic_demo"`).

---

## 2. Five Positive Publication-Craft Dimensions (Visual Review Rubric)

Inspect the rendered 2× PNG / print-scale PDF via `read_file` and evaluate these five dimensions alongside the 3-tier `layered_audit`:

1. **Relational Encoding Fidelity**: Do position, scale, direction, grouping, and color encode the paper's actual causal/mathematical structure, passing `audit_semantic_graph` and the Explanatory Subtraction Test?
2. **Honest Empirical Evidence & Provenance**: Do quantitative, manifold, and attribution panels reflect verified experimental arrays (`validate_plot_data_provenance`, `audit_experimental_plot`) — unmasking raw observations when available, respecting summary-only bounds when raw observations are absent (*Weissgerber et al., 2015*), and never fabricating empirical rasters or point clouds?
3. **Variable-Matched Perceptual & CVD-Safe Color**: Are palettes and colormaps chosen by variable nature (`select_variable_colormap` / `recommend_colormap`: sequential, diverging, cyclic, categorical — *Crameri et al., 2020*) and verified via `audit_colormap_cvd_and_luminance` (`0` `jet`/rainbow distortion, `0` SaaS neon banners)?
4. **Intentional Area Allocation & Reading Path**: Does primary area weight match scientific importance (allowing unequal panel widths, zoom insets, or panoramic aspect ratios when needed), and can a reader answer the `figure_spec.reader_questions` within `5–10 seconds`?
5. **Micro-Defect Hygiene & Honest Asset/Editable Granularity (`Pass/Fail`)**:
   - **`asset_policy="hybrid_publication"` *(v20 Default)***: All text, math, axes, ticks, containers, and connectors remain crisp editable vector objects (`editable_granularity="object_level_hybrid"` when `>= 300 DPI` empirical images, licensed biomedical PNGs, isolated symbolic assets, or Matplotlib per-artist `rasterized=True` heavy scatter layers are present; `"full_vector_paths"` otherwise), matching *Nature* final-artwork specifications (`verify_pdf_asset_policy`).
   - **`asset_policy="vector_only"`**: `0` PDF `/Image` XObjects and `0` SVG `<image>` bitmaps (`verify_zero_raster_pdf`).
   - **`0` missing-glyph tofu boxes (`▯`)**, **`0` text/stroke overlaps** (`audit_pdf_zero_overlap`), **`0` stretched circles** (`set_aspect("equal")` on Venn, chord, polar, cortical, and square RSA panels), and **printed legibility `>= 5.5–5.8 pt`** in `paper` mode (`>= 9.5–10.0 pt` in `social_mobile` / `talk` mode).

---

## 3. Two-Sided Goldilocks Spatial-Equilibrium Law (Law 22)

Visual balance is two-sided: over-correcting *"too cramped"* creates hollow wide-margin layouts with dead zones; over-correcting *"too sparse"* creates suffocating wall-to-wall clutter.

### 3.1 Calibrated Two-Sided Reference Bands (`audit_spatial_balance` / `composite_figure_toolkit.py audit-balance`)

Measured over a `24 × 24` spatial tile grid across published multi-panel composites, architecture schematics, and empirical plot grids:

| Figure Genre (`--genre`) | Active Occupancy (`occ`) | Global Ink Ratio (`ink`) | Sparse Tiles (`low_t`) | Max Contiguous Dead Zone (`dead`) | Outer Blank Margin (`outer`) | Dense/Cramped Tiles (`dense_t`) | Quadrant Std (`quad_std`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`composite`** *(Multi-panel schematic + plot plates)* | **`0.83 – 0.96`** | **`0.18 – 0.38`** | **`0.05 – 0.24`** | **`<= 0.025`** | **`0.012 – 0.058`** | **`<= 0.32`** | **`<= 0.14`** |
| **`architecture`** *(Model / system / mechanism schematics)* | **`0.64 – 0.88`** | **`0.14 – 0.34`** | **`0.14 – 0.40`** | **`<= 0.042`** | **`0.012 – 0.060`** | **`<= 0.32`** | **`<= 0.18`** |
| **`plot_grid`** *(Multi-panel empirical & statistical grids)* | **`0.72 – 0.94`** | **`0.14 – 0.36`** | **`0.08 – 0.32`** | **`<= 0.035`** | **`0.012 – 0.060`** | **`<= 0.32`** | **`<= 0.16`** |

*(Treat `audit_spatial_balance` as a `style_and_composition` diagnostic: intentional asymmetric layouts or clean minimal `complexity="auxiliary"` figures may justify documented exceptions.)*

### 3.2 Anti-Pendulum Repair Rules

- **When flagged `too_sparse` — NEVER stuff decorative filler boxes, extra borders, or verbose prose**:
  1. Trim excess outer canvas margins and match the natural aspect ratio of the mechanism.
  2. Fit container heights snugly to text (`recommended_box_size`) to eliminate hollow card bellies.
  3. Scale primary mechanism/plot geometry gently (`+10–18%`) while preserving `18–28 px` inter-zone corridors.
- **When flagged `too_cramped` — NEVER shrink fonts below the `5.5 pt` legibility floor**:
  1. Widen inter-panel gutters by `8–15%` or split an overloaded mega-figure into two focused figures.
  2. Replace verbose multi-line box text with concise labels (`<= 2` lines) and visual structure.

---

## 4. Optional Local Capability & Regression Showcases (`examples/v18_*`)

The repository includes six local multi-panel regression plates (`examples/v18_*.{pdf,png,svg,drawio}`) built by `examples/build_v18_*.py` using explicit synthetic demo builders from `examples/demo_scientific_idioms.py` (`provenance="synthetic_demo"`). Use them as **optional local implementation examples** for specific visual idioms — never as a mandatory startup reading list or a substitute for studying **2–4 real published reference figures** matched to your task's relational structure (v20 Step 2):

| Local Showcase | Idioms Demonstrated | Files |
| :--- | :--- | :--- |
| **NeuroCogMap Overview Demo** | 3D inflated cortical trajectories, isometric layer stack → parcel cloud → hierarchy pyramid, arc connectome, Layer×Parcel bubble matrix, alluvial flow | `examples/v18_neurocogmap_overview_and_structure.{svg,pdf,png}` |
| **NeuroCogMap Evidence Demo** | Circular chord connectome, 95% CI forest shift, radial polar bars + inset, 3D inflated cortex, mirrored bars, correspondence cards, split lower-triangle RSA | `examples/v18_neurocogmap_hallucination_and_cortex.{svg,pdf,png}` |
| **MoE Routing-to-Manifold Demo** | Display objectives, before/after routing matrix, expert load/variance dynamics, Venn overlap-to-repulsion, 3-arm t-SNE *(synthetic demo data via `demo_scientific_idioms.py`)* | `examples/v18_moe_oral_optimization_to_evidence.{svg,pdf,png}` |
| **Classic AI Topologies (4A)** | Native editable `.drawio`: ResNet convex skip blocks, Transformer `N×` stack + sine PE + attention zoom, 5-level paired U-Net | `examples/v18_classic_ai_unet_resnet_transformer.{drawio,pdf,png}` |
| **CLIP & Attribution Grid (4B)** | Native editable `.drawio` CLIP trapezoid encoders + vector rails + contrastive matrix, paired with Grad-CAM attribution grid demo | `examples/v18_classic_ai_clip_and_gradcam.{drawio,svg,pdf,png}` |
| **Methodology Comparison Demo** | Weissgerber bar-vs-distribution + slopegraph, multi-perplexity t-SNE, Rougier paper-vs-talk redesign + area scaling, Crameri `jet`-vs-`batlow` & 4-mode CVD matrix | `examples/v18_xin_da_ya_methodology_masterclass.{svg,pdf,png}` |
