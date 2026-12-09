---
name: academic-drawio-figures
description: >-
  Design, assemble, and audit publication-grade scientific figures (v20):
  editable Draw.io architectures, AI/cognitive/systems mechanism schematics,
  multi-panel hybrid composites, Diagram-as-Code topologies, and statistically
  honest Matplotlib plots. Implements an 8-step workflow from paper evidence
  extraction (figure_spec IR), visual encoding, reference study, and 4-way
  domain asset routing to hybrid_publication or vector_only export, 4-track
  layered verification, and medium adaptation.
---

# Academic Figures, Scientific Schematics & Experimental Plots (v20)

Design, assemble, and verify publication-grade **editable `.drawio` architectures**, **AI / cognitive / systems mechanism schematics**, **multi-panel hybrid composites**, **Diagram-as-Code topologies**, and **statistically honest Matplotlib experimental plots** for top venues (*Nature*, *Nature Communications*, *NeurIPS*, *ICML*, *ICLR*, *CVPR*, *OSDI*, *SOSP*, *NSDI*, *SIGMOD*, *VLDB*, *ASPLOS*, *ISCA*, *MLSys*) as well as oral slides, posters, and `390 px` mobile feeds.

## Scope, Hierarchy & Honest Review Policy

- **User invocation & scope first**: Follow the user's invocation and task-scope policies; mentioning a figure never overrides a slash-command-only rule or authorizes external network fetches outside user scope.
- **Science over scores**: Project thresholds are diagnostic heuristics, not conference mandates or acceptance predictors. Scientific accuracy, target venue specs, and explicit user constraints always override aesthetic heuristics; document reasoned domain exceptions instead of distorting a mechanism to clear a style warning.
- **Honest verification states**: Keep `renderer="toolkit_svg"`, `quality_status`, `density_audit`, and `visual_review="not_run"` distinct. Never report visual or native Draw.io Desktop verification unless actually performed.

---

## On-Demand Progressive Reference Loading

**Do NOT bulk-read all `references/*.md` files or fixed `examples/*` showcases at startup.** Load **only the 1–2 reference files** required for your active task:

| Current Task / Question | Load ONLY These Reference File(s) |
| :--- | :--- |
| Map manuscript prose to visual relations / archetypes (`U1–U15`) & sync text/captions | [references/prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md) |
| Design AI, interpretability, or cognitive-neuroscience mechanisms (`U11–U15`, `信·达·雅`) | [references/xin-da-ya-methodology-and-ai-archetypes.md](./references/xin-da-ya-methodology-and-ai-archetypes.md) |
| Check anti-toy visual metaphors, explanatory craft & Goldilocks spatial balance | [references/publication-parity-rubric.md](./references/publication-parity-rubric.md) |
| Route domain icons/assets, verify licenses (Iconify/SVG Repo/Bioicons/SciDraw/Servier/BioRender) & compare engines / AI figure tools | [references/icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md), [references/icon-catalog.md](./references/icon-catalog.md) |
| Build/audit statistical, manifold, paired, RSA, or cortical plots & data provenance | [references/exp-plot-standards.md](./references/exp-plot-standards.md) |
| Check editable granularity, asset manifests, `asset_policy` & native Draw.io Desktop round-trips | [references/semantic-review-and-rendering.md](./references/semantic-review-and-rendering.md) |
| Tune print typography, framing (`F0–F3`), connector routing & layered Draw.io gates | [references/design-laws-and-palette.md](./references/design-laws-and-palette.md) *(deep empirical forensics only if needed: [adaptive-framing-and-boundaries.md](./references/adaptive-framing-and-boundaries.md), [top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md), [anti-cartoon-aesthetic-calibration.md](./references/anti-cartoon-aesthetic-calibration.md))* |
| Lock whole-paper themes, Crameri scientific colormaps, CVD safety & medium profiles | [references/color-themes.md](./references/color-themes.md) |
| Author via D2, Mermaid, Direct SVG, Typst+CeTZ/Fletcher, DOT, PlantUML, Diagrams, Structurizr, Excalidraw, TikZ, or Kroki | [references/diagram-as-code-engines.md](./references/diagram-as-code-engines.md) |
| Reuse bilingual user/swarm prompt templates & review checklists | [references/prompt-templates.md](./references/prompt-templates.md) |

---

## Core v20 Scientific Figure Workflow (Steps 0–7)

### Step 0 — Paper-to-Figure Evidence Extraction (`figure_spec` IR)

Before choosing shapes or coordinates, extract a lightweight structured **`figure_spec`** (JSON/YAML, validated via `scripts/figure_design_planner.py validate-spec` / `validate_figure_spec(spec)`):
1. **Claim & Source Grounding**: Extract `id`, `main_claim`, and exact `evidence_refs` (manuscript section/paragraph, equations, struct/code definitions, verified CSV/JSON logs).
2. **Entities, Directed Relations & Baseline Delta**: Enumerate `entities` (with semantic roles), directed `relations` (`source`, `target`, `label`, `semantics`), and what structurally or quantitatively changes vs. the baseline.
3. **Empirical Inputs & Data Provenance**: Record available `data` (`provenance="observed"` raw arrays vs. summary-only `mean`/`std`/`ci` vs. missing inputs — never silently invent missing numbers).
4. **Target Medium, Policy & Complexity**: Lock `target_size` (`single`, `double`, or full-page plate), `medium` (`"paper"` | `"talk"` | `"poster"` | `"social_mobile"`), `asset_policy` (`"hybrid_publication"` default | `"vector_only"`), `complexity` (`"flagship"` | `"standard"` | `"auxiliary"`), and **1–3 `reader_questions`** the figure must answer in `< 10 s`.
5. **Optional Whole-Paper Figure Plan**: When planning a full manuscript (§1–§6), assign one primary claim per figure so mega-figures are split cleanly and §6 benchmark tables/timings do not contaminate pure §3–§5 mechanism schematics (unless intentionally building a `U14`/`U15` mechanism-to-evidence composite).

### Step 1 — Scientific Relation → Visual Encoding Decision Table

Encode the paper's actual causal, mathematical, or structural relation using **position, scale, direction, grouping, and color** so geometry itself carries scientific meaning. **Use rectangular boxes only when boxes carry true block, module, memory-page, or hardware-boundary (`F1–F3`) semantics**:

| Scientific / Empirical Relation | Visual Encoding (Position · Scale · Direction · Grouping · Color) | Primary Toolkit Primitives & Archetypes |
| :--- | :--- | :--- |
| **1. Input → representation transformation** | Progressive spatial geometry & math junctions (`⊕`, `⊗`, `Norm`), funnel encoders, obstacle-clearing skip arcs | `DrawioBuilder.add_trapezoid_encoder`, `add_math_op_node`, `add_skip_arc`, `add_transformer_block` (`U11`, `U13`) |
| **2. Scheduling, contention & RPC timing** | Continuous horizontal/vertical time axis, aligned swimlanes, hatched stall bubbles, latency brackets, RPC lifelines | `add_timeline_lanes`, `add_span_bracket`, `add_sequence_diagram` (`U4`, `U8`, `F0` borderless) |
| **3. Conditional / sparse MoE routing** | Fork-and-merge routing graph with explicit top-$k$ gating weights, highlighted active vs. dimmed inactive expert branches | `add_moe_routing_fan`, `add_fork_fan_edges`, paired with real load/specialization plots (`U14`) |
| **4. Multi-scale / hierarchical encoding** | Bar height $\propto$ spatial resolution ($H\times W$), bar width $\propto$ channel depth ($C$), dead-level skip concatenation, or tilted isometric layer stacks | `add_tensor_volume_bar`, `add_unet_paired_stage`, `add_isometric_plane_stack`, `add_isometric_hierarchy_pyramid` (`U12`) |
| **5. Storage, KV-cache & memory mapping** | Exact bit/byte offset rulers, indexed virtual→physical slot rails (`V0→P2`), explicit offset-pointer arrows, 1-element end-to-end trace | `add_slot_rail`, `add_mapping_links`, `add_memory_strip`, `add_zoom_callout` (`U3`, `U6`, `U10`) |
| **6. Baseline-vs-method structural delta** | Paired shared spatial skeleton (`(a)` vs. `(b)`) holding workload/inputs invariant while toggling only the intervention + typographic verdicts | `add_contrast_pair`, `add_boundary_frame`, `add_clean_section_header` (`U2`) |
| **7. Repeated trials & paired interventions** | Raw jittered observations + half-violin/IQR (when raw values exist), paired per-task/subject slope trajectories, or honest CI intervals (if summary-only) | `exp_plot_toolkit.plot_raincloud_or_dot_box`, `plot_paired_comparison`, `plot_paired_slopegraph` (`U5`) |
| **8. Accuracy–cost / latency Pareto frontier** | 2D frontier with **area-proportional** bubbles (`encode_bubble_area`), roofline/bound curves, directional `↑/↓ better` cues, collision-free labels | `encode_bubble_area`, `place_non_overlapping_labels`, `tighten_ylim` (`U5`) |
| **9. Model × task / layer × region matrix** | Pure-vector `pcolormesh` heatmap, proportional bubble matrix, or $N\times N$ contrastive diagonal grid with variable-matched Crameri colormap | `plot_similarity_matrix`, `add_contrastive_matrix_grid`, `scientific_idioms.plot_layer_parcel_bubble_matrix` (`U13`, `U15`) |
| **10. Mechanism + diagnostic / causal evidence** | Multi-panel hybrid composite separating *(i)* conceptual mechanism, *(ii)* internal representational probe, and *(iii)* causal intervention / attribution | `composite_figure_toolkit.compose_hybrid_vector_figure` + `PanelSpec` (`U14`, `U15`) |

### Step 2 — Task-Driven Real Reference Figure Study

For **`complexity: "flagship"`** figures, actively study **2–4 real published reference figures** matched *first by relational structure* (e.g., conditional routing, multi-scale hierarchy, cross-tier parallelism, discrete timeline, multimodal/cortical alignment — not merely surface keywords). Record each studied figure in `figure_spec.reference_figures`:
- `source`: paper citation, venue, and figure number.
- `reading_path`: visual traversal order (e.g., left-to-right macro-to-micro, top-down objective-to-manifold, `a → b → c` causal triangulation).
- `area_allocation`: primary mechanism/evidence vs. secondary context area ratio.
- `borrowable_encoding`: concrete object representations, spatial axes, wire coding, or inset conventions worth adapting.
- `non_transferable_content`: source-paper-specific data, claims, or domain artifacts that must **not** carry over.

*(Note: Repository plates in [examples/](./examples/) are optional local capability examples and regression targets, not a mandatory startup reading list or the sole default template.)*

### Step 3 — Compare 2–3 Structurally Distinct Low-Fi Composition Candidates

- **Flagship Exploration (`complexity: "flagship"`)**: Draft **2–3 structurally distinct low-fi composition candidates** in `figure_spec.candidates` that differ genuinely in **`organization_logic`** (cosmetic color/theme swaps are rejected by `validate_figure_spec`):
  - `global_plus_zoom`: macro system/model context (`~35%` area) + zoomed core innovation lens (`~65%` area).
  - `baseline_vs_intervention_evidence`: baseline bottleneck → structural/loss intervention → empirical payoff.
  - `object_trace_through_stages`: one concrete token, KV page, SQL query, or input sample traced end-to-end across transformations.
  - Use asymmetric/unequal panel widths (`2:1`, `3:2`), panoramic aspect ratios, zoom insets, or cross-sections whenever dictated by information weight.
- **Auxiliary Fast-Path (`complexity: "auxiliary"`)**: For simple auxiliary schematics, appendix callouts, or single-panel plots, set `complexity: "auxiliary"` to take the **1-candidate fast-path** — never turn 3-candidate drafting or 3D primitives into busywork.

### Step 4 — Active 4-Way Asset Plan, Domain Source Routing & Isolated AI Asset Generation

Route every visual entity by semantic role via `route_entity_asset(entity, domain=..., image_gen_available=...)` (`scripts/figure_design_planner.py route-assets`):

1. **`exact_mechanism`** *(tensors, masks, bit/page layouts, math operators, circuits, graph topologies)* → **`native_geometry_or_code`** (`DrawioBuilder` native shapes, Direct SVG, Typst+CeTZ/Fletcher, or Matplotlib vector geometry so every node/port/field remains precisely editable).
2. **`empirical_evidence`** *(real input images, model predictions, Grad-CAM overlays, training logs, microscopy, fMRI/cortical recordings)* → **`verified_user_data_only`**. **Hard scientific boundary**: NEVER AI-generate or silently synthesize empirical evidence!
3. **`symbolic_illustration`** *(GPUs, servers, sensors, documents, robots, organs, cells, lab apparatus)* → active domain-matched retrieval:
   - **CS / AI / Systems (`domain="cs_ai"`)**: Local `scripts/icon_library.py` (`143` pure-vector icons across `11` categories) → **Iconify** (`scripts/fetch_iconify_svg.py`: enforce **one consistent icon family** per figure + record **per-set SPDX license**, e.g., `carbon` Apache-2.0, `ph`/`tabler` MIT, `lucide` ISC+MIT notices) → **SVG Repo** (verify **per-asset author & license** individually — **never assume blanket CC0**; sanitize and normalize stroke weight).
   - **Bio / Med / Neuro (`domain="bio_med"` / `"neuro"`)**: **Bioicons** (check **per-asset license**: CC0 / CC BY / MIT) → **SciDraw** (`CC BY 4.0`, Zenodo DOIs) → **Servier Medical Art** (**PPTX / high-res PNG only — no official SVG**, `CC BY 4.0`) → **authorized BioRender** (**PNG / JPEG / paid-PDF illustrations**, distinct from BioRender Graphing; requires user's valid publication license & citation).
   - **Isolated AI Symbolic Asset Generation** (`build_isolated_ai_asset_prompt` / `figure_design_planner.py ai-prompt`): ONLY when existing libraries cannot express a `symbolic_illustration` object **and** image generation is available in scope, generate a **standalone, isolated, transparent-background** illustration that is strictly **text-free, letter-free, number-free, axis-free, and relationship-arrow-free**. Verify structural accuracy against `semantic_checklist`, embed via `DrawioBuilder.add_asset_image(..., role="symbolic_illustration", provenance="generated", target_dpi=300)`, and author all labels, math, axes, and arrows in editable vector code! When image generation is unavailable, use `local_icon_or_geometric_fallback`.
4. **`uncertain_or_missing`** → **`explicit_placeholder_or_omit`** (render a clearly labeled schematic placeholder or omit pending user input).

Record lightweight **Asset Manifest** metadata (`id`, `role`, `source`, `author`, `license`, `provenance`, `asset_format`, `target_dpi`, `editable_granularity`, `semantic_check`) for every external or generated asset.

### Step 5 — 4-Layer Editable Assembly & `asset_policy` (`hybrid_publication` vs. `vector_only`)

Keep four layers cleanly separable in code: **(1) Semantic Layer** (`figure_spec` graph), **(2) Asset Layer** (`add_icon` / `add_asset_image`), **(3) Data Layer** (verified arrays/CSV/JSON), and **(4) Layout & Chrome Layer** (typography, framing `F0–F3`, connectors, legends, panel headers).

- **Distinguish Container Format, Editable Granularity & Vector Path Granularity**:
  - *Container format*: `.drawio` XML, `.svg`, `.pdf`.
  - *Editable object granularity*: `full_vector_paths` (every primitive is vector geometry) vs. `object_level_hybrid` (all text, math, axes, containers, and connectors remain crisp editable vector objects while embedded empirical photos, Servier/BioRender illustrations, isolated symbolic assets, or Matplotlib per-artist `rasterized=True` heavy scatter layers sit cleanly in the asset/data layer at `>= 300 DPI`, matching *Nature* final-artwork specifications).
  - *`asset_policy`*:
    - **`asset_policy="hybrid_publication"` *(v20 Default)***: Permits controlled `>= 300 DPI` PNG/JPEG assets (`DrawioBuilder.add_asset_image`), SVG `<image>` assets, and Matplotlib `AxesImage` / per-artist `rasterized=True` layers while enforcing vector text/axes/connectors and rejecting `role="empirical_evidence", provenance="generated"`.
    - **`asset_policy="vector_only"` *(or legacy `strict_pure_vector=True`)***: Strictly enforces `0` PDF `/Image` XObjects and `0` raster `<image>` tags across Draw.io, SVG, and composite exports.
- **Strict Real-Data vs. Demo-Data Isolation**:
  - Production plotters in [scripts/scientific_idioms.py](./scripts/scientific_idioms.py) and [scripts/exp_plot_toolkit.py](./scripts/exp_plot_toolkit.py) **require real data** and raise `ValueError` when inputs are `None`/empty or tagged `provenance="generated"`.
  - Synthetic layout-demonstration data builders live exclusively in `examples/demo_scientific_idioms.py` (`is_demo=True`, `provenance="synthetic_demo"`), isolated strictly to showcase/regression scripts.

### Step 6 — Separated 4-Track Audit (3 Severity Tiers)

Run and report **four independent verification tracks**:

1. **Track A — Scientific Structure** (`audit_semantic_graph(xml_source, expected_spec)` in `drawio_toolkit.py`):
   - *DiagramEval*-style node, directed-edge polarity, fork/merge branch, and feedback-loop verification against `figure_spec`.
   - *PaperBanana* post-stylization fidelity re-check: confirm visual styling never dropped, reversed, or mutated causal links.
2. **Track B — Experimental Numbers & Statistical Honesty** (`exp_plot_toolkit.py`):
   - `validate_plot_data_provenance(data_spec, plot_kind)`: enforces *Weissgerber* statistical honesty — unmasks raw values when available, **blocks fabricating raw scatter/jitter/violin/raincloud points or paired lines from summary-only `mean`/`std`/`ci` stats**, and rejects `provenance="generated"` empirical inputs.
   - `audit_experimental_plot(ax_or_fig, expected_data)`: *PlotGen*-inspired 3-part check returning `numeric_fidelity` (plotted artist arrays vs. ground truth), `text_and_units` (axis labels/units), and `visual_clarity` (legend/overlap sanity).
3. **Track C — Visual Expression & Readability**:
   - **Explanatory Subtraction Test**: Ask *"What scientific information is lost if this box, frame, icon, or 3D extrusion is removed?"* (*Borkin* memorability is valid only when bounded by comprehension).
   - Verify print-scale typography (`recommend_typography`, `recommended_box_size`, `>= 5.5–5.8 pt` paper floor; `audit_mobile_and_talk_readability` for `"talk"` / `"social_mobile"`), `audit_pdf_zero_overlap`, `audit_spatial_balance`, and **visually inspect** the rendered 2× PNG / PDF via `read_file`.
4. **Track D — Export Contract & Editable Granularity**:
   - Run `validate_drawio`, `audit_academic_quality(..., asset_policy=..., complexity=..., genre=...)`, and `verify_pdf_asset_policy(pdf_path, asset_policy=..., min_dpi=300)` (or `verify_zero_raster_pdf` for `vector_only`). Report `editable_granularity` (`"object_level_hybrid"` vs. `"full_vector_paths"`), `renderer="toolkit_svg"`, and honest `visual_review` / native Draw.io Desktop check states.

**Three-Tier Severity Separation (`layered_audit`)**:
- **`scientific_correctness` (Hard Fail)**: Dangling/reversed/missing required edges, AI-generated empirical assets, summary-to-raw data fabrication, violated revision constraints.
- **`readability_and_integrity` (Hard Fail)**: Text-on-text/stroke overlaps, severe text crowding/clipping, unreadable tiny fonts, broken image URIs, `< 300 DPI` muddy print rasters.
- **`style_and_composition` (Genre- & Complexity-Aware Advisory)**:
  - *Semantics-aware edge routing*: Straight oblique edges pass without penalty when `edge_semantics in {"topology", "geometry", "projection"}` (graphs, rays, 3D projections), while `dataflow`/`controlflow` pipelines default to pure straight / 90° Manhattan (`add_orthogonal_edge`) or single uniform-curvature arcs (`add_uniform_arc_edge`).
  - *Variable-driven Crameri color selection*: Pick encodings by variable nature via `select_variable_colormap(var_kind, n_categories, cvd_safe)` / `recommend_colormap` (`"categorical"`, `"sequential"`, `"diverging"`, `"cyclic"`) + `audit_colormap_cvd_and_luminance` rather than imposing a blanket 2-hue cap on multi-category or continuous data.
  - *De-gamified `primitive_inventory`*: Primitive counts are neutral diagnostics; clean minimal `complexity="auxiliary"` figures are never penalized for omitting 3D/isometric decoration.

### Step 7 — Constraint-Preserving Local Iteration (`PaperBanana-Interact`)

On every iterative edit round (swapping an icon, resizing panels, adjusting palette, or adapting paper → talk/mobile):
1. Encode preserved claims, entities, directed arrows, terminology, and data provenance in `revision_constraints`.
2. Run `check_revision_preservation(prev_spec, next_spec)` (`scripts/figure_design_planner.py check-revision`) and `audit_semantic_graph` to ensure local edits never silently drop or reverse previously confirmed scientific structure.

---

## Multi-Engine Routing & Core CLI Quickstart

| Figure Need | Primary Engine / Script | Key Guardrails |
| :--- | :--- | :--- |
| **Editable AI / Systems / DB schematics** | [scripts/drawio_toolkit.py](./scripts/drawio_toolkit.py) | `get_academic_print_style`, `recommended_box_size`, adaptive `F0–F3` framing, `add_orthogonal_edge` / `edge_semantics`, `add_asset_image`, `audit_semantic_graph` |
| **Multi-panel schematic + plot composites** | [scripts/composite_figure_toolkit.py](./scripts/composite_figure_toolkit.py) | `PanelSpec` (`informs_paren` `(a)` below or `nature_lower` `a` top-left), `compose_hybrid_vector_figure`, `verify_pdf_asset_policy` |
| **Empirical, statistical, manifold & cortical plots** | [scripts/exp_plot_toolkit.py](./scripts/exp_plot_toolkit.py), [scripts/scientific_idioms.py](./scripts/scientific_idioms.py) | Real data only (`validate_plot_data_provenance`, `audit_experimental_plot`), `select_variable_colormap`, `audit_pdf_zero_overlap` |
| **Auto-layout (`12–30+` nodes) / math / SVG DSLs** | [scripts/multi_engine_toolkit.py](./scripts/multi_engine_toolkit.py) | D2 (`--layout=tala\|elk`), Typst+CeTZ/Fletcher, Direct SVG, DOT, Mermaid, PlantUML, Diagrams, Structurizr (`emit-theme`, `render`, `layered_audit`) |
| **Whole-paper themes, colormaps & icons** | [scripts/palette_themes.py](./scripts/palette_themes.py), [scripts/icon_library.py](./scripts/icon_library.py), [scripts/fetch_iconify_svg.py](./scripts/fetch_iconify_svg.py) | `set_paper_theme`, `SCIENTIFIC_COLORMAPS`, `audit_colormap_cvd_and_luminance`, `get_medium_profile` |

```bash
# 1. Validate figure_spec IR, route 4-way assets, generate text-free AI asset prompts & check revisions
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/figure_design_planner.py validate-spec figure_spec.json
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/figure_design_planner.py route-assets figure_spec.json --domain cs_ai
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/figure_design_planner.py ai-prompt --object "Cryo-EM microscope column" --structures "electron gun,condenser lens,sample stage"
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/figure_design_planner.py check-revision prev_spec.json next_spec.json

# 2. Validate & export Draw.io (default --asset-policy hybrid_publication; pass vector_only or --complexity auxiliary as needed)
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/drawio_toolkit.py \
  --validate-and-export path/to/figure.drawio \
  --asset-policy hybrid_publication \
  --complexity flagship \
  --figure-genre systems_arch \
  --png path/to/preview_figure.png \
  --pdf path/to/figure.pdf

# 3. Verify compiled-PDF zero overlap, density, asset_policy / editable granularity, spatial balance & mobile/talk legibility
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/exp_plot_toolkit.py --audit-overlap path/to/figure.pdf
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/exp_plot_toolkit.py --audit-density path/to/figure.pdf
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/composite_figure_toolkit.py verify-pdf path/to/figure.pdf
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/composite_figure_toolkit.py audit-balance path/to/preview_figure.png --genre composite
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/composite_figure_toolkit.py audit-readability path/to/figure.pdf --medium social_mobile
```
