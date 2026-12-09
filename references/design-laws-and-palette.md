# Top-Conference Visual Design Laws, Layered 3-Tier Quality Architecture, Adaptive Framing (`F0–F3`), 4-Tier Typography & Semantics-Aware Connector Routing (v20)

Empirically calibrated across published systems, database, AI, cognitive-neuroscience, and visualization benchmarks:
1. **`41`-paper Prose-to-Figure Corpus**: `30` systems/DB papers (`419` figures, `213` design figures across OSDI, SOSP, NSDI, SIGMOD, VLDB, FAST, ASPLOS, ISCA, SIGCOMM) + `11` AI/cognitive/vis benchmarks (*NeuroCogMap*, *NeurIPS'25 Oral MoE*, *ResNet*, *U-Net*, *Transformer*, *CLIP*, *Grad-CAM*, *Weissgerber*, *Distill t-SNE*, *Rougier*, *Crameri*).
2. **Vector, Framing & Typography Forensics**: `N = 44` Systems/DB framing figures ([adaptive-framing-and-boundaries.md](./adaptive-framing-and-boundaries.md)), `N = 30` OSDI/ICDE/VLDB vector & cognitive-load figures ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md), [top-venue-composition-and-typography-study.md](./top-venue-composition-and-typography-study.md)), and `n = 577` measured SIGMOD/VLDB leaf text containers.

---

## 1. The v20 Three-Tier Layered Audit Architecture (`layered_audit`)

Project rules are never flat Pass/Fail dogmas. `audit_academic_quality(..., asset_policy="hybrid_publication", complexity="flagship", genre="systems")` in [scripts/drawio_toolkit.py](../scripts/drawio_toolkit.py) and `scripts/multi_engine_toolkit.py` separate findings into **three explicit severity tiers**:

| Severity Tier (`layered_audit` Key) | Gate Behavior | What Belongs Here |
| :--- | :---: | :--- |
| **1. `scientific_correctness`** | **Hard Fail** | Dangling/unconnected/reversed causal edges, missing required `figure_spec` entities/relations (`audit_semantic_graph`), AI-generated `empirical_evidence` (`provenance="generated"`), summary-to-raw statistical fabrication (`validate_plot_data_provenance`), dropped `revision_constraints` (`check_revision_preservation`). |
| **2. `readability_and_integrity`** | **Hard Fail** | Text-on-text / text-on-stroke / unintended box overlaps (Gate 20 `element_overlap_warning`, `audit_pdf_zero_overlap`), severe border-scraping/clipped text (Gate 17 `text_crowding_warning`), unreadable micro-fonts (`< 4.5–5.3 pt`, Gate 6 `tiny_font_warning`), broken image data URIs, muddy `< 300 DPI` print rasters (`LOW_ASSET_DPI`). |
| **3. `style_and_composition`** | **Genre- & Complexity-Aware Advisory** | Hue count (Gate 2), framing depth (Gate 15), anti-cartoon styling (Gate 16), connector style (Gate 19), whitespace/spatial equilibrium (Gate 14 / Law 22), word/module budgets (Gates 9–13, 18), neutral `primitive_inventory`. Supports reasoned domain exceptions! |

---

## 2. Variable-Driven Color Discipline & Whole-Paper Theme Lock (Laws 4, 10, 20)

1. **Lock One Theme Across the Manuscript**: Call `set_paper_theme("<name>")` (`morandi_sigmod` default, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, `okabe_calm` — [color-themes.md](./color-themes.md)).
2. **Choose Color Encoding by Variable Nature (*Crameri et al., Nature Comms 2020*)**:
   - **Pure structural `systems_arch` diagrams**: Default to `AP = get_academic_print_style("steel_coral")` (`get_figure_palette("steel_coral" | "teal_amber" | "blue_amber" | "blue_teal" | "indigo_amber" | "mono_blue" | "mono_teal")`) — `80–90%` white/neutral ground (`#FFFFFF`, `#F5F6F8`), `#111111` ink, `#1F2937` hairline strokes, and `1` primary tonal ramp + at most `1` restrained focal accent (`<= 2` hue sectors prevents decorative rainbow boxes).
   - **Multi-category, semantic-key, continuous & diverging variables**: Never force an artificial 2-hue cap onto multi-class data or continuous fields! Use `select_variable_colormap(var_kind, n_categories, cvd_safe=True)` / `recommend_colormap`:
     - `"sequential"` → `batlow`, `lipari`, `navia`, `lajolla`, `oslo` (monotonic CIE $L^*$).
     - `"diverging"` (zero pivot) → `vik`, `roma`, `broc`, `berlin` (symmetric CIE $L^*$).
     - `"cyclic"` → `romao`.
     - `"categorical"` → `okabe_ito`, `brewer_qual_calm`, or harmonized `get_series_cycle(n)` (`color_semantics in {"categorical_multi", "continuous_colormap", "diverging_plus_context"}` in `multi_engine_toolkit.py`; `figure_genre in ("ai_mechanism", "cognitive_composite", "talk_slide")` + `add_colorbar_legend` exclusion in `drawio_toolkit.py`).
   - Verify colormaps via `audit_colormap_cvd_and_luminance` (`0` `jet`/rainbow maps) and cross-figure cohesion via `audit_paper_color_harmony(pdf_paths)`.

---

## 3. Adaptive Framing (`F0–F3`), Anti-Cartoon Print, Primitives & `add_asset_image`

### 3.1 Adaptive Context-Driven Framing (Law 13 — `N = 44` Empirical Study)
Before adding an outer frame, state what it contains/excludes and what an edge crossing it means (`max_border_nesting_depth <= 2`, `0` SaaS colored top banners):
- **`F0` Pure Borderless**: Execution timelines (`U4`), RPC lifelines (`U8`), byte/bitfield strips (`U3`), open single-domain pipelines (`add_borderless_zone`, `add_clean_section_header`, `add_divider_line`).
- **`F1` Dashed Boundary**: Logical memory-tier ownership (`CPU`/`GPU`/`SSD`), operator scopes, system perimeter (`add_boundary_frame(..., border_style="dashed", stroke="#64748B")`).
- **`F2` Solid Hairline Frame**: Physical hardware/nodes, privilege boundaries, disjoint offline/online phases, `(a)/(b)` contrast cards, `N×` repeated neural stacks (`add_boundary_frame(..., border_style="solid", stroke="#1F2937", stroke_width=0.9)`).
- **`F3` Hybrid Framing *(Default for Multi-Tier Overviews)***: Outer `add_boundary_frame` on physical hardware/nodes + open borderless internal stages.

### 3.2 Authentic Academic Print Defaults (Law 15 — Gate 16 `cartoon_look_warning`)
`AP = get_academic_print_style("steel_coral")` enforces the six OSDI/VLDB/NeurIPS print invariants:
1. **`0` Colored SaaS Header Bars (`C1`)** → use `add_clean_section_header(rule="bottom")` or `title_pos="top_left_inset" | "top_outside" | "top_border_pill"`.
2. **Sharp `rounded=0` or Micro-Corners `arcSize <= 4` (`C2`)** → never `arcSize >= 10` bubble pills.
3. **Achromatic Dark-Ink Strokes (`C3`)** → `#1F2937` / `#111827` (`<= 30%` chromatic borders).
4. **Pure Black Regular Body Text (`C4`)** → `#111111` (`fontStyle=0` body; bold headings `<= 35%`).
5. **Crisp Hairline Weights & Compact Arrowheads (`C5`)** → `stroke_width=0.85`, `edge_width=0.95`, `end_size=4.5`.
6. **`0` Cute Unicode Badges (`C6`)** → never `★ ☆ ✓ ✔ ✗ ✘ ⚡ 🔥`; use typographic tags (`[hot]`, `[outlier]`, `Hit`, `Miss`).

### 3.3 Core `DrawioBuilder` Primitives & Controlled Hybrid Assets (`scripts/drawio_toolkit.py`)

| Category | Key `DrawioBuilder` Methods | v20 Usage Notes |
| :--- | :--- | :--- |
| **Framing & Print Layout** | `add_boundary_frame`, `add_borderless_zone`, `add_clean_section_header`, `add_divider_line`, `add_hardware_rail`, `add_curly_brace`, `add_subcaption`, `add_legend` | Place `(a)/(b)` subcaptions **below** panels (`U1–U14`); use `PanelSpec(label_style="nature_lower")` for *Nature* `a–d` composites. |
| **Controlled Vector & Raster Assets (NEW v20)** | `add_asset_image(cell_id, x, y, w, h, image_uri_or_path, *, role="symbolic_illustration", source="", author="", license="", provenance="curated", asset_format="", target_dpi=300, semantic_check="", ...)` + `add_icon`, `add_icon_tile`, `add_stacked_module` | Supports SVG & `>= 300 DPI` PNG/JPEG under `asset_policy="hybrid_publication"` (computes effective print DPI from PNG/JPEG headers; logs to `self.asset_manifest`). **Hard-rejects** `role="empirical_evidence", provenance="generated"`, and rejects rasters when `asset_policy="vector_only"`. |
| **Connectors & Routing (v19–v20)** | `add_orthogonal_edge`, `add_uniform_arc_edge`, `add_edge(..., edge_semantics=...)`, `add_skip_arc`, `add_fork_fan_edges`, `add_block_arrow` | Default `dataflow`/`controlflow` to straight or 90° Manhattan; pass `edge_semantics="topology" \| "geometry" \| "projection"` when straight oblique edges carry structural meaning. |
| **Systems & DB Mechanisms (`U2–U10`)** | `add_contrast_pair`, `add_timeline_lanes`, `add_span_bracket`, `add_dimension_bar`, `add_slot_rail`, `add_mapping_links`, `add_memory_strip`, `add_zoom_callout`, `add_sequence_diagram`, `add_code_snippet`, `add_tree_dag`, `add_state_machine`, `add_ring_buffer`, `add_struct_table`, `add_matrix_grid` | Enforce **Law 11 FastLanes Traceability** on `U3`/`U6`/`U10`: exact bit/byte ruler (`0B..128B`), explicit slot indices (`L0..L31`), 1 highlighted element traced end-to-end, and explicit offset-pointer arrows. |
| **AI & Cognitive Mechanisms (`U11–U15`)** | `add_math_op_node`, `add_transformer_block`, `add_sine_pe_node`, `add_unet_paired_stage`, `add_tensor_volume_bar`, `add_trapezoid_encoder`, `add_stacked_card_deck`, `add_vector_rail`, `add_contrastive_matrix_grid`, `add_moe_routing_fan`, `add_isometric_plane_stack`, `add_isometric_hierarchy_pyramid`, `add_colorbar_legend` | Encode math/tensor dimensions in geometry. **De-gamified `primitive_inventory`**: never force 3D/isometric primitives onto simple `complexity="auxiliary"` diagrams! |

---

## 4. Printed-Scale 4-Tier Typography, Box Sizing & Cognitive Budget (Laws 8–9, 12, 16–17)

### 4.1 Exact Printed-Scale Formula & 4-Tier Table (`recommend_typography`)
$$\text{font}_{\text{printed}}\;(\text{pt}) \;=\; \text{font}_{\text{drawio}}\;(\text{px}) \;\times\; \frac{W_{\text{slot}}\;(\text{pt})}{W_{\text{px}}\;(\text{px})}$$

| Target LaTeX Slot (`W_slot`) | Canvas (`px`) | Tier 1 Header (`7.8 pt`) | Tier 2 Module (`7.0 pt`) | Tier 3 Sub/Cell (`6.3 pt`) | Tier 4 Edge/Ruler (`5.8 pt`) | Bottom Subcaption (`6.8 pt`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **2-Col Spanning (`7.0 in = 504 pt`)** | `880 × 280–360` | `13.5 px` | `12.0 px` | `11.0 px` | `10.0 px` | `12.0 px` |
| **2-Col ACM/VLDB (`485 pt`)** | `880 × 280–360` | `14.0 px` | `12.5 px` | `11.5 px` | `10.5 px` | `12.5 px` |
| **1-Col Focused (`3.33 in = 240 pt`)** | `440 × 190–290` | `14.5 px` | `13.0 px` | `11.5 px` | `10.5 px` | `12.5 px` |

*(For `"talk"`, `"poster"`, and `"social_mobile"`, `recommend_typography(canvas_w, slot, medium=...)` scales tiers automatically by `1.45×`, `1.72×`, and `1.38×`.)*

### 4.2 Bottom-Up Box Sizing & Single-Story Triage (`recommended_box_size`)
- Size every leaf box from its text via `recommended_box_size(text, font_size, bold=..., icon_w=..., compact=...)` and `estimate_text_box_fit(...)`:
  - Primary modules (`1–2` lines, `2–5` words): `h_fill <= 0.72`, `v_fill <= 0.70`, `h_pad >= 10 px`, `v_pad >= 7 px` (`>= 38–42 px` tall for 2-line cards).
  - Micro-slots (`1` line, `1–2` words): `h_fill <= 0.78`, `v_fill <= 0.75`, `h_pad >= 6 px`, `v_pad >= 4 px`.
- **Single-Story Scope (Law 16 / Gate 18)**: Keep pure §3–§5 architecture diagrams focused on *mechanism* (`60–120` target words, `<= 180` cap 2-col / `<= 95` 1-col / `<= 360` bit-grid; `0` bullet lists `•`; `<= 10` code lines; `0` §6 benchmark cards like `GB/s`, `QPS`, `vs cuBLAS`). Keep overall foreground occupancy in the **Goldilocks breathing band `0.42–0.76`** with `18–28 px` open corridors.

---

## 5. Semantics-Aware Connector Routing (Law 23) & Universal Zero-Overlap (Law 24)

### 5.1 Connector Hierarchy & `edge_semantics` (Law 23 / Gate 19)
1. **Flowcharts, Pipelines & Data/Control Paths (`edge_semantics in {"dataflow", "controlflow"}`, Default)**:
   - *Priority 1*: Pure straight horizontal (`dy == 0`) or vertical (`dx == 0`) line via `add_orthogonal_edge(src, dst, ...)` whenever source and target share an unobstructed `>= 8 px` coordinate band.
   - *Priority 2*: Strict 90° Manhattan Z/L/U polyline via `add_orthogonal_edge(..., orientation=..., channel_pos=...)` with opaque `label_bg="#FFFFFF"` halos on labels.
   - *Priority 3*: Single constant-sign uniform-curvature arc (`0` S-bend inflections) via `add_uniform_arc_edge(src, dst, curvature=0.22, ...)` or `add_skip_arc(..., curved=True)`.
2. **Graph Topologies, Geometric Rays & 3D Projections (`edge_semantics in {"topology", "geometry", "projection"}`, NEW v20)**:
   - Straight oblique segments are **scientifically meaningful and permitted without oblique-routing penalty** when depicting network/circuit/GNN graph topologies (`"topology"`), optical/geometric rays or vector triangles (`"geometry"`), or zoom/isometric projections (`"projection"`). Pass `edge_semantics="..."` (or `diagram_genre in {"topology", "geometry", "graph", "projection"}` in `multi_engine_toolkit.py`).

### 5.2 Universal 2D & Compiled-PDF Zero-Overlap Proof (Law 24 / Gate 20)
- **Draw.io Gate 20 (`element_overlap_warning`)**: Evaluates z-ordered text-vs-text, unintended sibling box-vs-box, un-haloed text-on-border/lifeline, and edge-piercing collisions.
- **Compiled-PDF Auditor (`audit_pdf_zero_overlap`)**: Run `python3 scripts/exp_plot_toolkit.py --audit-overlap <pdf_paths...>` on exported PDFs to verify PyMuPDF `get_texttrace()` glyph bboxes against z-ordered vector strokes and page crop bounds (honoring post-stroke `#FFFFFF` halos).
- **Deterministic Matplotlib Label Solver**: Call `place_non_overlapping_labels(ax, points_xy, labels, fontsize=7.0)` on dense scatter, Pareto, and multi-curve plots.

---

## 6. Complete 20-Gate Summary & Technical Gotchas

| Gates | Diagnostic Name | Tier in `layered_audit` | Summary |
| :---: | :--- | :---: | :--- |
| **1–2** | `vivid_color_warning`, `hue_clutter_warning` | `style_and_composition` | Caps saturation; genre/variable-aware hue count (`<= 2` `systems_arch`, `<= 4` AI/cognitive/talk, colorbars excluded) |
| **3–5** | `subcaption_position_warning`, `polygon_overuse_warning`, `complexity_warning` | `style_and_composition` | Bottom `(a)/(b)` convention; `<= 3` decorative polygons; actor budget |
| **6, 17** | `tiny_font_warning`, `text_crowding_warning` | `readability_and_integrity` | `>= 5.3–5.8 pt` print legibility; proportional Helvetica box-fit & padding |
| **7–13, 18** | `bloated/cramped_container`, `verbose_box`, `bullet_list`, `text_overload`, `box_monotony`, `code_snippet_overload`, `information_overload` | `style_and_composition` | Word/line/code budgets, anti-box-itis diversity, §6 eval separation |
| **14–16** | `whitespace_bloat_warning`, `border_spam_warning`, `cartoon_look_warning` | `style_and_composition` | Goldilocks `0.42–0.76` occupancy; `depth <= 2` `F0–F3` framing; 6 OSDI print checks |
| **19** | `crooked_or_nonuniform_edge_warning` | `style_and_composition` | Straight/Manhattan/uniform-arc check (exempts `edge_semantics in {"topology", "geometry", "projection"}`) |
| **20** | `element_overlap_warning` | `readability_and_integrity` | Z-ordered 2D zero-overlap across text, boxes, borders, and edges |
| **Graph / Asset** | `audit_semantic_graph` + `validate_drawio(asset_policy=...)` | `scientific_correctness` / `readability_and_integrity` | Node/directed-edge topology accuracy; rejects generated empirical assets; enforces `hybrid_publication` (`>= 300 DPI`) vs. `vector_only` (`0` rasters) |

### Technical Export Gotchas
1. **Draw.io SVG Data-URI Syntax**: Always write `image=data:image/svg+xml,<base64>` (comma directly before base64 — **never** `;base64;`). Standard PNG/JPEG image cells in `add_asset_image` use `data:image/png,<base64>` / Draw.io-compatible image URIs handled automatically by the builder.
2. **Prevent Accidental Vector-Chrome Rasterization**: Never use `shadow=1`, CSS `box-shadow`, `backdrop-filter`, or SVG `<filter>` — these silently rasterize crisp vector text and borders in Chromium PDF export! Under `asset_policy="hybrid_publication"`, only explicit asset/data layers (`add_asset_image`, `AxesImage`, per-artist `rasterized=True` at `>= 300 DPI`) may emit `/Image` XObjects while text/axes/connectors stay vector; under `asset_policy="vector_only"`, `0` `/Image` XObjects are allowed.
3. **Inline SVG ID Namespacing & Tight Cropping**: Prefix internal SVG `id="..."` / `url(#...)` per cell/panel (`compose_hybrid_vector_figure` handles this automatically) and export single-page tightly cropped PDFs (`--no-pdf-header-footer`).
