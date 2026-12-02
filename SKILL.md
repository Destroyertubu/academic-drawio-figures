---
name: academic-drawio-figures
description: >-
  End-to-end workflow, empirical Prose-to-Figure Playbook calibrated on 30 landmark
  systems papers across 10 top venues (`419` figs, `213` design figs, `118` visually
  audited — 10-archetype `U1–U10` Decision Matrix + 5 Text–Figure Bidirectional
  Synchronization Laws), v15 Authentic Academic Print, Borderless Framing,
  Single-Story Cognitive Budget & Fine-Grained 4-Tier Typography Standard calibrated
  via PyMuPDF forensics on 30 accepted OSDI '25/'26 + ICDE + VLDB FastLanes papers
  (`references/anti-cartoon-aesthetic-calibration.md`,
  `references/top-venue-composition-and-typography-study.md`), `62` native editable
  Draw.io primitives (`add_borderless_zone`, `add_clean_section_header`,
  `add_divider_line`, `add_stacked_module`, `get_academic_print_style`, plus v15
  proportional Helvetica fit/sizing helpers `estimate_text_box_fit`,
  `recommended_box_size`, 4-tier `recommend_typography`, multi-party RPC sequence
  lifelines, Baseline-vs-Ours contrasts, Gantt & swimlane timelines, slot rails,
  zoom lenses, annotated code snippets, split-color tree/radix/operator DAGs &
  FSMs, ring buffers, 4-direction curly braces, legends & phase strips), 3-Tier
  Purposeful Icon Sourcing (`131` pure-vector SVG icons across `10` categories
  incl. `20` v14 fine-line scientific & stacked composites + `make_stacked_layer_svg`
  + stdlib Iconify CLI `scripts/fetch_iconify_svg.py` +
  `references/icon-sources-and-tool-comparison.md`), a single-source-of-truth
  whole-paper unified color engine (`palette_themes.py`) with 6 curated academic
  themes × strict `<= 2`-hue single-diagram presets + 12-family Matplotlib
  multi-series library (zero contrast shock + automated cross-figure harmony audit),
  17 empirically calibrated Top-Conference Figure Laws (incl. Law 16 Single-Story
  Scope & Anti-Information-Overload + Law 17 Per-Component Text Budget, Breathing
  Padding & 4-Tier Printed Typography `7.8/7.0/6.3/5.8 pt`), 18-gate automated
  Draw.io auditor (`hue_clutter_warning`, `box_monotony_warning`,
  `code_snippet_overload_warning`, `whitespace_bloat_warning` [Goldilocks `0.42–0.76`],
  `border_spam_warning`, `cartoon_look_warning`, `text_crowding_warning`,
  `information_overload_warning`), Multi-Engine Selection Matrix (Draw.io v15 vs
  Typst-CeTZ/Fletcher vs D2+TALA vs HTML/CSS Grid→PDF vs TikZ vs Figma/Penpot),
  4-channel experimental plot emphasis + pixel-density auditor (`exp_plot_toolkit.py`),
  and pure-vector Python/Draw.io toolkit for SIGMOD, VLDB, ICDE, OSDI, SOSP, NSDI,
  FAST, ISCA, ASPLOS, EuroSys, SIGCOMM, NeurIPS, and MLSys papers in editable native
  Draw.io (.drawio) XML and 100% pure-vector LaTeX PDFs (0 raster /Image XObjects).
  Use whenever the user asks to translate paper prose into the optimal figure
  archetype, design non-cartoon borderless uncluttered system architectures or
  mechanism diagrams, fix cramped text scraping box borders or information-overloaded
  diagrams, calibrate 4-tier printed typography, break box monotony or box-in-box
  border spam, source or synthesize clean scientific/stacked vector icons, compare
  Draw.io against Typst/D2/HTML-SVG/TikZ, enforce FastLanes-grade concrete
  traceability, unify whole-paper colors across Draw.io and Matplotlib plots, or
  export publication-grade academic figures.
---

# Academic Figures & Experimental Plots (Authentic Academic Print, Single-Story Cognitive Budget, Fine-Grained 4-Tier Typography, Borderless-by-Default & 18-Gate Pure-Vector Standard — v15)

Design and export **editable `.drawio` XML** architecture & mechanism diagrams AND **zero-contrast-shock Matplotlib experimental evaluation plots** as **100% pure-vector LaTeX PDFs (`0` raster `/Image` XObjects)** that look genuinely indistinguishable from published OSDI, SOSP, NSDI, FAST, SIGMOD, VLDB, ICDE, ISCA, ASPLOS, EuroSys, SIGCOMM, NeurIPS, and MLSys papers (`Zeno`, `KimFS`, `DeepEP`, `DPA-Store`, `HSPMD`, `Quake`, `KV-Mesh`, `Mirage`, `MaxFrame`, `DistServe`, `Sarathi-Serve`, `SGLang`, `Mooncake`, `ServerlessLLM`, `vAttention`, `ClickHouse`, `FastLanes`, `LeCo`, `PolarDB-IMCI`, `CacheLib`, `Kangaroo`, `Pond`, `Midas`, `Firecracker`, `PDX`, `Starling`).

Backed by:
- **NEW (v15) Top-Venue Composition, Cognitive-Load & Fine-Grained Typography Study** (`N = 30` accepted OSDI '25/'26 + ICDE + VLDB FastLanes PyMuPDF forensics — [references/top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md)): empirically calibrates whole-figure word/module budgets, §6 eval-metric separation, **4-tier printed typography (`7.8 / 7.0 / 6.3 / 5.8 pt`)**, proportional Helvetica **`estimate_text_box_fit()` & `recommended_box_size()`** (`0.00–0.03` abs error vs. Chromium PDF), **Gate 17 (`text_crowding_warning`)**, and **Gate 18 (`information_overload_warning`)**,
- **v14 Authentic Academic Print & Anti-Cartoon Calibration** (`N = 30` accepted OSDI/ICDE/VLDB vector forensics — [references/anti-cartoon-aesthetic-calibration.md](./references/anti-cartoon-aesthetic-calibration.md), flagship showcase [examples/v14_borderless_showcase.png](./examples/v14_borderless_showcase.png)),
- **v14 Borderless-by-Default, Stacked Composites & 3-Tier Icon Ecosystem** (`62` `DrawioBuilder.add_*` methods in [scripts/drawio_toolkit.py](./scripts/drawio_toolkit.py), **`131` pure-vector SVG icons across `10` categories** incl. `20` fine-line scientific & stacked composites + `make_stacked_layer_svg` in [scripts/icon_library.py](./scripts/icon_library.py), stdlib live Iconify fetcher [scripts/fetch_iconify_svg.py](./scripts/fetch_iconify_svg.py), and 7-toolchain comparison [references/icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md)),
- **v15 `18`-Gate Automated Draw.io Auditor** (adding **Gate 17 `text_crowding_warning`** & **Gate 18 `information_overload_warning`** on top of Goldilocks **Gate 14 `whitespace_bloat_warning`** [`0.42–0.76` ideal fg band], **Gate 15 `border_spam_warning`**, **Gate 16 `cartoon_look_warning`**, `hue_clutter_warning`, `box_monotony_warning`, and `code_snippet_overload_warning`),
- **30-Paper Empirical Prose-to-Figure Playbook** (`419` total figs, `213` design figs, `202` prose-matched, `118` visually audited across `10` top venues — [references/prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md)),
- **6-Theme Whole-Paper Color Engine** (Strict `<= 2`-Hue Draw.io Presets + 12-Family Multi-Series Matplotlib Library — [scripts/palette_themes.py](./scripts/palette_themes.py), [examples/theme_gallery.png](./examples/theme_gallery.png)),
- **Unified High-Density Experimental Plot Toolkit** ([scripts/exp_plot_toolkit.py](./scripts/exp_plot_toolkit.py): `apply_tight_academic_layout`, `tighten_ylim`, `audit_figure_density`, `audit_paper_color_harmony`).

---

## Core Philosophy: The 17 Top-Conference Figure Laws (v15)

Before drawing anything, inspect [top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md), [anti-cartoon-aesthetic-calibration.md](./references/anti-cartoon-aesthetic-calibration.md), [icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md), [prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md), [color-themes.md](./references/color-themes.md), [design-laws-and-palette.md](./references/design-laws-and-palette.md), [exp-plot-standards.md](./references/exp-plot-standards.md), [icon-catalog.md](./references/icon-catalog.md), and [examples/](./examples/) (especially **`v14_borderless_showcase.png`**, **`v14_icon_gallery.png`**, `ex4`, and `ex5`). Always enforce these **17 laws**:

1. **Choose the Visual Archetype From Your Prose FIRST & Synchronize Bidirectionally**:
   - **Never blindly default to a box-and-arrow overview!** Across `30` landmark systems papers, `> 60%` of the most cited design figures are **Mechanism Figures** — not static architecture boxes.
   - Match the citing paragraph's explanatory verb to the **10-Archetype Decision Matrix (`U1–U10`)** in [references/prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md):
     - `U1` Layered/Disaggregated Overview (`24/30`) → `add_borderless_zone`, `add_clean_section_header`, `add_divider_line`, `add_stacked_module`, `add_icon_tile`, `add_split_stage`, `add_bridge_banner`, `add_curly_brace(direction="right")`
     - `U2` Baseline-vs-Ours Contrast (`18/30`) → `add_contrast_pair` + clean typographic verdict tags (`add_status_badge` only when visual symbol coding is essential; avoid cute Unicode)
     - `U3` Physical Byte/Page Layout & Pointer Mapping (`15/30`) → `add_slot_rail`, `add_mapping_links`, `add_memory_strip(pointers=, top_pins=, tag_colors=, wavy_end=)`, `add_zoom_callout`, `add_phase_strip`
     - `U4` Execution Gantt / Discrete-Time State Swimlane (`14/30`) → `add_timeline_lanes` + `add_span_bracket` + vertical `add_curly_brace`
     - `U5` Annotated Empirical Diagnostic (§1–§3, `12/30`) → `exp_plot_toolkit.py` (regime bands, delta arrows, callouts)
     - `U6` Parallelism / SIMD / Per-Hop Hardware Datapath (`11/30`) → `add_dimension_bar`, `add_matrix_grid`, `add_zoom_callout`, `add_cube`
     - `U7` Dynamic Tree / Radix Trie / Operator DAG / FSM (`11/30`) → `add_tree_dag` (two-tone `split` sharded nodes + `new`/`hit`/`evicted` states), `add_state_machine`
     - `U8` Multi-Party RPC / Migration / 2PC Sequence (`9/30`, +twin R/W) → `add_sequence_diagram` + `add_ring_buffer` + `add_legend`
     - `U9` Annotated Code / SQL / DSL-to-Plan (`9/30`) → `add_code_snippet` (`<= 10` lines, highlighted lines + right leader annotations) + `add_tree_dag`
     - `U10` Macro-to-Micro Zoom-In Projection Lens (`8/30`) → `add_zoom_callout(style="trapezoid"|"dashed_rays")`
   - Enforce the **5 Text–Figure Bidirectional Synchronization Laws**: (i) 1-to-1 `❶–❺` step badges, `(§N)` roadmap tags & `(I)–(III)` phase strips echoed verbatim in prose; (ii) **1 concrete worked running example** (`A_d/C_p1`, `V0→P2`, `LSN 299`) instead of abstract `Req_i`; (iii) explicit control-vs-data wire coding + `add_legend`; (iv) dual-mode Overview (`4–22` words) or 3-part Mechanism caption (`Scope + Visual Key + Takeaway`); (v) neutral baselines vs. focal novelty tinting.
2. **One Figure = One Core Concept (Split Overloaded Mega-Figures!)**:
   - Never cram 4–6 unrelated mechanisms into one giant overcrowded canvas.
   - Keep each diagram focused on **1 primary message** (typically `6–14` primary actors; `<= 18` for compact multi-stage platforms; `<= 2–3` tightly coupled panels). Split overloaded mega-figures into crisp single-column (`~400–440 px`) or compact spanning (`~820–860 px`) figures placed beside the exact paragraphs that explain them.
3. **Logical Subfigure Grids & Mandatory Bottom-Only Subcaptions (`子图标题统一在下方` — ALL Engines!)**:
   - Arrange multi-panel figures on **clean, symmetrical grids**: `1×2` (`ex4`, `ex5`), `1×3`, `2×1` (`add_contrast_pair(orientation="vertical")`), or `2×2`.
   - **Universal Bottom-Subcaption Law**: Subfigure titles `(a) ...`, `(b) ...`, `(c) ...`, `(a1) ...` MUST sit centered **BELOW** each subfigure across **every figure type** — Draw.io (`add_subcaption(...)`), LaTeX (`\subfloat`), AND Matplotlib multi-panel plots (`ax.set_xlabel("(a) ...", fontweight="bold")` or `set_bottom_subcaption(ax, ...)`). **NEVER** place `(a)/(b)/(c)` subfigure titles on TOP of subplots via `ax.set_title(...)`! Enforced automatically by Draw.io Gate `subcaption_position_warning` AND Matplotlib Gate `top_subcaption_warning`.
4. **Strict `<= 2`-Hue Single-Diagram Discipline + Whole-Paper Theme Lock (NEVER Mix Red+Yellow+Blue+Green!)**:
   - Lock **ONE curated theme** across the **entire paper** via `set_paper_theme("<name>")` (or env `ACADEMIC_FIG_THEME=<name>`) from [scripts/palette_themes.py](./scripts/palette_themes.py) — choosing among **6 curated academic themes**: `morandi_sigmod` *(Default)*, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, and `okabe_calm` ([examples/theme_gallery.png](./examples/theme_gallery.png), [references/color-themes.md](./references/color-themes.md)).
   - **CRITICAL SEPARATION**: The 12 families per theme exist for **multi-series Matplotlib evaluation plots** (`get_series_cycle(n)`). **A single Draw.io diagram MUST NEVER mix `>= 3` chromatic hue sectors**! Always pair **`AP = get_academic_print_style("steel_coral")`** (which wraps `get_figure_palette("steel_coral" | "teal_amber" | "blue_amber" | "blue_teal" | "indigo_amber" | "mono_blue" | "mono_teal")`):
     - **80–90% Neutral Ground**: pure `#FFFFFF`, ultra-light neutral wash (`#F5F6F8`), pure `#111111` ink, and `#1F2937` hairline strokes. Keep section titles, hardware rails, and `(a)/(b)` subcaptions strictly neutral charcoal/black!
     - **1 Primary Hue Tonal Ladder + At Most 1 Restrained Accent Hue**: reserve pale fills strictly for focal contrast/novelty (`C <= 0.18`).
   - Enforced automatically by Gate #13 **`hue_clutter_warning`** (`distinct_hue_sectors > 2` → FAIL) alongside `vivid_color_warning`. Ban vivid web/Tailwind neon colors, giant dark monolith boxes, and `shadow=1`.
5. **Break Box Monotony ("Anti-Box-itis") — Pictorial Tiles, Stacked Modules & Native Mechanism Idioms**:
   - **NEVER wrap every actor, modality, storage backend, or queue in uniform rectangular boxes or tiny `18–20 px` icon-well `add_icon_card` grids!** Cap `add_icon_card <= 50%` of actors and keep `box_like_ratio <= 0.72` (enforced by `box_monotony_warning`).
   - Combine borderless `add_borderless_zone(...)` + `add_clean_section_header(...)` + `add_divider_line(...)`, sharp `add_stacked_module(...)` for replicated layers/shards/arrays, borderless `add_icon_tile(...)`, clean thin orthogonal arrows (`end_size=4.5`), tokenized `add_slot_queue(...)`, native `add_cylinder`/`add_cube`, AND the **v11–v14 mechanism primitives** (`v14_borderless_showcase`, `ex4`, `ex5`).
6. **Authentic Enclosing Structures, Domain Data Visuals & Controlled Nesting (NO Forced Polygon Circus!)**:
   - Combine concrete data visuals (`add_struct_table`, `add_memory_strip`, `add_slot_rail`, `add_matrix_grid`, `add_tree_dag`, `add_state_machine`, `add_ring_buffer`, `add_code_snippet`, `add_operator_node`, `add_accent_callout`) with borderless grouping (`add_borderless_zone`, `add_divider_line`) and at most `1–2` visible border levels only at true hardware/isolation boundaries (`add_dashed_group`, `add_hardware_rail`, 4-direction `add_curly_brace`). Keep decorative polygons `<= 2` per figure.
7. **Rich Dual-Scale & Fine-Line Scientific Vector Iconography (`131` Local Icons Across `10` Categories — v14!)**:
   - Draw from **`131` handcrafted 32×32 pure-vector SVG icons** in [scripts/icon_library.py](./scripts/icon_library.py) (full catalog in [references/icon-catalog.md](./references/icon-catalog.md), specimen sheets in [examples/v14_icon_gallery.png](./examples/v14_icon_gallery.png) & [examples/icon_gallery.png](./examples/icon_gallery.png)), spanning **10 categories**:
     - **NEW Category 10 — Scientific & Stacked Composites (`20` v14 fine-line academic-print icons, `0.80–1.05 px` dark charcoal ink, sharp `rx=0`)**:
       - *Graph / Neural (`5`)*: `neural_net`, `gnn_graph`, `attention_matrix`, `transformer_stack`, `moe_experts_stack`
       - *Silicon / 3D Tensors (`5`)*: `gpu_chip`, `gpu_card_stack`, `simd_register_stack`, `mma_tile_3d`, `tensor_stack`
       - *Stacked Memory / Storage / Bit-Planes (`5`)*: `kv_cache_pages`, `hbm_stack`, `nvme_ssd_stack`, `bit_planes`, `checkpoint_delta`
       - *Retrieval / DB Internals (`5`)*: `embedding_space`, `vector_index`, `bplus_tree`, `page_pool`, `chained_hash_buckets`
     - **Categories 1–9 (`111` v11 dual-scale icons)**: Multimodal Media (`9`), Cloud & Container Infra (`14`), Dataflow & Queues (`9`), Hardware & Compute (`14`), Storage & Indexes (`19`), AI & LLM Runtime (`13`), Clients & Streams (`7`), Operators & Control (`14`), Verify & Metrics (`12`).
   - Prefer **Category 10 fine-line icons** and monochrome `ink`/`neutral` tones on new academic-print figures; see Law 14 for online Iconify fetching & parametric stacked-layer synthesis!
8. **Empirically Calibrated Container-to-Text Proportions & True Printed Legibility**:
   - Calibrated on **21 SIGMOD/VLDB papers (`n = 577` leaf boxes)**: printed median **`6.01 pt`** (`66%–78%` of 9pt body) with snug vertical fill **`67%–86%`**.
   - Always compute **`printed_pt = font_px × (slot_pt / canvas_W)`** (`recommend_typography(canvas_w, slot)` & `fit_box_height(...)`): prefer compact spanning canvases **`820–860 px`** (`title 10.8–11.5 px`, `body 9.6–10.4 px`, `subcaption 11.0 px`) so compiled PDF text ALWAYS prints at **`5.6–7.0 pt`** (enforced by `tiny_font_warning`, `bloated_container_warning`, `cramped_container_warning`).
9. **Strict Architecture Text Budget, Code Budget & Focal Hierarchy ("Structure in Figure, Numbers in Eval, Proofs in Text!")**:
   - Calibrated on **18 SIGMOD/VLDB arch figures (`n = 186` boxes)**: median **`3.0 words/box`** (`1–2` lines) and **`71 words/fig`** (`ex4 = 36`, `ex3 = 50`, `ex5 = 75`), `< 2%` bullet lists or micro-timings.
   - **KEEP**: Component role + `(§N)`, 1 core mechanism/symbol, 1 concrete worked example (`A_d`, `V0→P2`, `SELECT ...`).
   - **CUT**: ❌ Bullet lists (`•`), ❌ eval benchmark timings/speedups (`11.9μs`, `−55.4%`), ❌ bloated code blocks (`> 10` lines), ❌ multi-sentence prose callouts! Enforced automatically by `verbose_box_warning`, `bullet_list_warning`, `text_overload_warning`, and `code_snippet_overload_warning`.
10. **Whole-Paper Unified Plot Palette, 4-Channel Emphasis, Cross-Figure Harmony Audit & 0-Raster Provenance**:
    - Use [exp_plot_toolkit.py](./scripts/exp_plot_toolkit.py) + [palette_themes.py](./scripts/palette_themes.py) + [exp-plot-standards.md](./references/exp-plot-standards.md) so Matplotlib plots share the **exact same active theme and 6-stop tonal ramps** (`EXP_PALETTE`, 12-hue `get_series_cycle(n)`), 4-channel emphasis, and locked method-color registry.
    - Run **`audit_paper_color_harmony(pdf_paths, theme_name)`** across ALL figure PDFs to verify **`contrast_shock_warning == False`**, `0` neon outliers, and **`fitz_images == 0` AND raw `/Subtype /Image == 0`**, with every number verbatim to verified CSV/JSON.
11. **Concrete Data-Structure / Mechanism Traceability Law (FastLanes-Grade Visual Clarity)**:
    - For **storage formats, memory/wire layouts, hardware mappings, and register-fused operator pipelines (`U3`/`U6`/`U10`)**, strictly **BAN abstract hollow boxes + floating small clipart icons**! Anchor every format/mechanism diagram with **4 Concrete Traceability Anchors**:
      1. **Exact Bit/Byte Ruler (`100%` source-struct parity)**: Exact field order, bit slices (`[15] | [14:7] | [6:5] ...`), and byte offsets (`0B | 32B | 64B | 112B | 128B`) verified verbatim against header/struct definitions.
      2. **Concrete Element / Lane / Slot Indexing Grid**: Explicit indices (`x[0]..x[1023]`, `L0..L31`, `v0..v31`, `Sec 0..3`, `ZMM0/ZMM1`) — never write only `"1,024 vals"` inside an empty box!
      3. **Single Highlighted Running Element End-to-End Trace**: Mark **one concrete element or outlier** in the single accent hue (using crisp typographic tags like `[outlier]` or a colored cell — NEVER cute `★` Unicode!) and trace it continuously across panels.
      4. **Explicit Offset-Pointer Arrows (Zero Ambiguous Zoom Rays)**: Draw crisp dashed pointer arrows from the exact header offset field (`e_top → E3`, `esc_off → Esc`) directly to its target byte stream; NEVER pull vague trapezoid zoom rays across unrelated sibling payloads!
12. **Anti-Whitespace Bloat & Goldilocks Breathing-Density Law (Calibrated in v15)**:
    - **Draw.io Diagrams (`Gate 14: whitespace_bloat_warning` + Goldilocks Band)**: Every major container MUST maintain **foreground coverage `>= 50%`** (`fg_fill >= 0.50`) and **max contiguous interior dead zone `<= 22%`** (`max_dead_rect <= 0.22`), with outer blank margins `<= 18%` and overall canvas foreground fill `>= 38%`. **Equally avoid suffocation**: target the empirically calibrated **Goldilocks foreground band `0.42–0.76`** (`fg_goldilocks_status == "goldilocks"`; `N=30` OSDI/ICDE median ink ratio `0.42–0.50`, coarse occupancy `0.73–0.78`), leaving clean `18–28 px` inter-zone corridors rather than packing `fg > 0.88` wall-to-wall!
    - **Matplotlib Experimental Plots (`apply_tight_academic_layout`, `tighten_ylim`, `audit_figure_density`)**: Tighten spanning 2-column multi-panel heights to **`2.0–2.45 in`**; ban asymmetric multi-row per-subplot legends (`top_asymmetry_frac <= 0.075`); lock `ylim` upper headroom to **`1.12–1.20×` data peak** via `tighten_ylim(...)`; export with `tight=True, pad_inches=0.02` (`outer_margin_frac <= 0.11`, `max_dead_rect_frac <= 0.095`).
13. **Borderless-by-Default & Selective Framing Law (v14 — Eliminate "框来框去" Box-in-Box Clutter!)**:
    - **Default to NO outer borders for logical groups and pipeline stages!** Real OSDI/SIGMOD/VLDB papers (`KimFS`, `DeepEP`, `Song LLC`, `KV-Mesh`, `v14_borderless_showcase.png`) communicate grouping via **spatial alignment, subtle borderless background washes (`add_borderless_zone(stroke=none)` or `add_zone(..., borderless=True)`), pure typographic headings (`add_clean_section_header`), and single hairline dividers (`add_divider_line`)**.
    - **Reserve visible borders strictly for real physical, isolation, or atomic-component boundaries** (e.g., GPU vs. Host DRAM, Kernel vs. User space, concrete leaf modules, memory byte strips, stacked hardware layers).
    - **Hard Depth Gate (`Gate 15: border_spam_warning`)**: Strictly **ban `>= 3` nested visible-bordered containers (`max_border_nesting_depth <= 2`, target `0–1` as in `v14_borderless_showcase`!)** and flag wall-to-wall framed zone spam (`bordered_zone_count >= 8` with `>= 99%` bordered zones, or `bordered_box_density > 0.90` with `>= 14` bordered boxes and `depth >= 2`).
14. **Purposeful 3-Tier Icon Sourcing & Stacked Geometric Synthesis Law (v14)**:
    - Never invent clunky multi-shape clipart by hand or use thick colorful consumer UI icons! Follow the **3-Tier Pure-Vector Icon Workflow** ([references/icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md), [references/icon-catalog.md](./references/icon-catalog.md)):
      - **Tier 1 (Default · Offline · Zero-Dep)**: Pick from the **`131` built-in pure-vector icons** in `scripts/icon_library.py` — starting with the `20` fine-line v14 **Category 10 Scientific & Stacked Composites** (`neural_net`, `gnn_graph`, `attention_matrix`, `transformer_stack`, `moe_experts_stack`, `gpu_chip`, `gpu_card_stack`, `simd_register_stack`, `mma_tile_3d`, `tensor_stack`, `kv_cache_pages`, `hbm_stack`, `nvme_ssd_stack`, `bit_planes`, `checkpoint_delta`, `embedding_space`, `vector_index`, `bplus_tree`, `page_pool`, `chained_hash_buckets`).
      - **Tier 2 (Online · 590,000+ Open-Source SVGs)**: When a specialized icon is absent locally, fetch & auto-sanitize via **`scripts/fetch_iconify_svg.py`** (Python stdlib only; searches `carbon` [Apache-2.0] → `ph:*-thin/-light` [MIT] → thinned `lucide`/`tabler` [`--stroke-width 1.15`] → `eos-icons`), which strips `<script>`/`<image>`/`<filter>`, recolors to your active `palette_themes.py` ink/role, and emits a ready-to-paste Draw.io `shape=image;image=data:image/svg+xml,...` style string.
      - **Tier 3 (Stacked Geometric Synthesis & Native Stencils)**: When no icon exists for a novel multi-layer/replicated ML or storage structure (e.g., *Sharded KV Slab*, *L0..L31 Transformer Stack*, *NVMe Array*), synthesize crisp offset stacked geometry natively via **`add_stacked_module(layers=3, dx=5, dy=-4, ...)`** (full-size architecture block) or **`icon_library.make_stacked_layer_svg(layers=2..4, shape="rect"|"iso", ...)`** (32×32 micro-icon), or use monochrome verified Draw.io `mxgraph.aws4.<bare>` stencils offline.
15. **Authentic Academic Print Aesthetic / Anti-Cartoon Law (v14 — Calibrated on `N = 30` Accepted OSDI '25/'26 + ICDE + VLDB Figures!)**:
    - Eliminate the "cartoon / SaaS dashboard / cheap PPT" look by calling **`AP = get_academic_print_style("steel_coral")`** (documented in [references/anti-cartoon-aesthetic-calibration.md](./references/anti-cartoon-aesthetic-calibration.md)) and obeying the **6 Empirical Print Standards** enforced automatically by **Gate 16 (`cartoon_look_warning`, triggers at `cartoon_score >= 2`)**:
      1. **Zero Colored SaaS Header Bars (`C1`, +2 pts)**: `29/30 (96.7%)` accepted papers have `0` colored rounded top-banner strips! Replace `add_titled_group` header bars with **`add_clean_section_header(rule="bottom")`** or plain `#111111` titles above borderless zones.
      2. **Sharp 90° or Micro-Rounded Corners (`C2`, +2 pts)**: Default to **`rounded=0`** (`arcSize=0`) for hardware blocks, byte layouts, tables, and `add_stacked_module` (`50%` of accepted OSDI/VLDB papers are `0%` rounded); cap soft logical nodes at **`arcSize <= 4`** (NEVER bubble corners `arcSize >= 10`!).
      3. **Achromatic Dark-Ink Structural Strokes (`C3`, +1/+2 pts)**: Default structural borders to pure charcoal/black **`#1F2937` / `#111827`** (`75.9%` med in accepted papers vs. `0%` in cartoon controls!). Keep chromatic borders **`<= 30%`** (reserve strictly for active trace arrows or 1 focal highlight).
      4. **Pure Black Body Text (`C4`, +1/+2 pts)**: Print `>= 88%` (target `95–100%`) of text in `#111111` / `#000000` (`#4B5563` for secondary subtitles) — NEVER match body text color to container border/fill hue (`0.0%` chromatic text med in accepted papers)!
      5. **Crisp Hairline Strokes & Restrained Boldness (`C5`, +1 pt)**: Use structural `strokeWidth = 0.85 px` (`0.68 pt` med rendered in OSDI/VLDB), edge `strokeWidth = 0.90–1.00 px`, compact arrowheads **`end_size = 4.5`** (`endSize <= 5.5`), and **Regular weight (`fontStyle=0`)** for body/cell text so Bold headings stay **`<= 35%`** (accepted med `18.7%`).
      6. **Zero Cute Unicode Badges or Multi-Color Thick Clipart (`C6`, +1 pt)**: **`0 / 30`** accepted papers use `★ ☆ ✓ ✔ ✗ ✘ ⚡ 🔥 🎯` in technical diagram text! Use clean typographic tags (`[hot]`, `[outlier]`, `Hit`, `Miss`) and fine-line monochrome/minimal-wash glyphs (`0.80–1.15 px`).
16. **Single-Story Scope & Anti-Information-Overload Law (NEW in v15 — Calibrated on `N = 30` Accepted OSDI/ICDE/VLDB Papers!)**:
    - Empirical forensics ([references/top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md)) shows accepted design figures contain a median of **`54` words** (`65` in 2-col arch; `5.9 w/in²`), **`12` leaf / `2–5` primary boxes**, **`0%` `>= 3`-line cards**, and **`0` §6 evaluation numbers (`29/30 = 96.7%` have `< 2` eval hits!)**.
    - **Mechanism Only in Design Figures (Zero §6 Result-Card Contamination)**: Keep structural invariants (`128B`, `1024-elem`, `32 lanes`, `4 planes`), NEVER cram §6 benchmark cards (`1959 GB/s`, `5,210 QPS`, `100% NIAH`, `ΔPPL`, `vs cuBLAS`) into §3–§5 architecture/mechanism diagrams!
    - **When to Split vs. Abstract**: If a draft exceeds **Gate 18 (`information_overload_warning`)** hard caps — **2-col Arch**: `<= 180` visible words *(target `60–120`)*, `<= 10.5 w/in²` *(target `4.0–7.5`)*, `<= 16` primary modules *(target `6–12`)*, `<= 12%` `>= 3`-line cards *(ideal `0%`)*, `<= 1` eval hit *(ideal `0`)*; **1-col Arch**: `<= 95` words, `<= 8` primary; **Bit-Grid / Memory-Table** (auto-detected): `<= 360` words, `<= 15.0 w/in²` — split into two focused figures or replace verbose multi-line boxes with concrete visual flow (see the **6 Top-Venue Composition Laws** in `top-venue-composition-and-typography-study.md` §5).
17. **Fine-Grained Per-Component Text Budget, Inner Breathing Padding & 4-Tier Printed Typography Law (NEW in v15 — Eliminate Text Scraping Box Borders!)**:
    - **Size Every Box From Its Text Bottom-Up (NEVER Cram Text Into Pre-Fixed Grids!)**: Call **`recommended_box_size(text, font_size, bold=, icon_w=, compact=)`** and **`estimate_text_box_fit(...)`** (proportional Helvetica widths + `1.08·fs_0 + Σ 1.32·fs_i` ink height + `whiteSpace=wrap` overflow detection, validated `0.00–0.03` vs. Chromium PDF!).
      - *Primary Modules (`1–2` lines, hard cap `2` lines / `2–5` target words, `<= 8` cap)*: target **`h_fill <= 0.72`**, **`v_fill <= 0.70`**, **`h_pad >= 10 px`**, **`v_pad >= 7 px`** (a 2-line card at `12/11 px` needs **`>= 38–42 px` height** — NEVER `27 px`!).
      - *Micro Slots / Grid Cells (`1` line, `1–2` words)*: target **`h_fill <= 0.78`**, **`v_fill <= 0.75`**, **`h_pad >= 6 px`**, **`v_pad >= 4 px`**.
      - *Zone Headers (`1` line, `2–4` words)* · *Edge Labels (`1` line, `1–3` words on white halo)* · *Legend Items (`1` row, `<= 4` items)*.
    - **Fine-Grained 4-Tier Printed Font-Size Scale (`recommend_typography()`, `<= 4` tiers, spread `>= 1.2 pt`)**:
      - **Tier 1 (Zone/Panel Header, Bold)**: **`7.8 pt`** (`13.5 px` @ `880→7.0in` | `14.0 px` @ `880→485pt` | `14.5 px` @ `440→3.33in`)
      - **Tier 2 (Primary Module Title, Bold)**: **`7.0 pt`** (`12.0 px` | `12.5 px` | `13.0 px`)
      - **Tier 3 (Subtitle / Micro Cell, Regular)**: **`6.3 pt`** (`11.0 px` | `11.5 px` | `11.5 px`)
      - **Tier 4 (Edge Label / Bit Ruler / Legend)**: **`5.8 pt`** (`10.0 px` | `10.5 px` | `10.5 px`; guarantees `>= 5.5 pt` floor!)
      - **Bottom Subcaption `(a)/(b)`**: **`6.8 pt`** (`12.0 px` | `12.5 px` | `12.5 px`)
    - Enforced automatically by **Gate 17 (`text_crowding_warning`)** across ALL bordered/filled leaf boxes (including `role="decor"`): warns on `h_fill > 0.85 | v_fill_wrap > 0.82 | v_pad < 2.0 px | (len>=3 & h_pad < 4.0 px)`, fails on `>= 1` severe cell (`h_fill > 0.92 | v_fill_wrap > 0.88 | v_pad < 1.2 px | h_pad < 2.0 px`), `> 15%` warned leaf boxes, or `> 5` discrete font tiers — reporting exact `rec_w × rec_h` fixes!

---

## Multi-Engine Selection Matrix (When to Use Draw.io v15 vs. Switch Toolchains)

Before writing coordinates, confirm Draw.io v15 is the optimal engine for the task (full 7-toolchain 8-dimension analysis in [references/icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md)):

| Scenario / Requirement | Recommended Primary Engine | Key Reason & Required Guardrails |
| :--- | :--- | :--- |
| **Co-authored SIGMOD / VLDB / OSDI / SOSP paper needing both 100% pure-vector PDF & advisor GUI drag-editing** | **Draw.io v15 (`drawio_toolkit.py` + `get_academic_print_style()` + `recommended_box_size()` + 18-Gate Auditor)** | Only engine offering universal GUI editability + strict 18-Gate anti-cartoon / borderless / anti-crowding / anti-overload verification + 131 local & 590K Iconify SVGs. |
| **Complex distributed/microservice topology (`12–30+` nodes, dense cross-edges) where manual routing risks spaghetti** | **D2 (`d2 --layout=tala`, MPL-2.0 since v0.9.0)** | Open-source TALA auto-routes orthogonal 2D grids with zero manual `(x, y)` math; pair with `style.stroke: transparent` borderless groups & direct CLI PDF export. |
| **Dense multi-column tables, byte layouts, or code-to-plan panels where authors edit code & zero text overlap is paramount** | **HTML/CSS Grid + Inline SVG → WeasyPrint / Playwright PDF** *(or Draw.io v15 if GUI editing needed)* | CSS Grid/Flexbox mathematically prevents text overlap and makes hairline borderless grids trivial; disable CSS shadows/filters and verify `0` `/Subtype /Image` XObjects. |
| **Math-heavy commutative diagrams, formal trees, automata, or tightly coupled LaTeX/Typst proof schematics** | **Typst + CeTZ / Fletcher** *(or **LaTeX TikZ / `forest`**)* | Native `0.5–0.8 pt` print hairlines, first-class math typesetting, and sub-second Typst recompile. |
| **Experimental evaluation charts (bar, line, CDF, roofline, heatmap)** | **Matplotlib (`scripts/exp_plot_toolkit.py`)** | Never draw quantitative charts in Draw.io/D2/TikZ; lock the same `palette_themes.py` theme + run `audit_figure_density()` & `audit_paper_color_harmony()`. |
| **Early whiteboard ideation ONLY** | **Excalidraw / PaperBanana** *(NEVER for final PDF!)* | PaperBanana outputs raster bitmaps; always rebuild cleanly in pure-vector Draw.io v15 / HTML-SVG / Typst / D2 before submission. |

---

## Standard 7-Step Workflow (v15)

### Step 0 — Prose-to-Figure Archetype, Single-Story Scope & Engine Routing (ALWAYS DO FIRST!)
1. Read the exact citing paragraph(s) of the manuscript and consult [references/prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md) & [references/top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md).
2. Classify the paragraph's explanatory intent into **`U1–U10`**, lock **ONE single thesis** (strip all §6 evaluation result numbers!), and confirm **Draw.io v15** vs. D2/HTML-SVG/Typst/Matplotlib using the Multi-Engine Selection Matrix above.
3. Lock the **5 Bidirectional Sync elements** before drawing: (a) step badges (`❶–❺`) or `(§N)` tags matching prose, (b) 1 concrete running example, (c) control-vs-data visual key (`add_legend`), (d) Mode A or 3-part Mode B caption draft, and (e) neutral ground vs. focal novelty tinting.

### Step 1 — Reference, Showcases & 3-Tier Icon Selection
1. Inspect the academic-print references first: **[examples/v14_borderless_showcase.png](./examples/v14_borderless_showcase.png)** (`18/18` gates PASS, `cartoon_score=0`, `fg=0.625 goldilocks`, `spread=1.9 pt`, `0` crowded cells), **[examples/v14_icon_gallery.png](./examples/v14_icon_gallery.png)** (`20` fine-line icons + `make_stacked_layer_svg`), [examples/ex4_protocol_and_memory_map.png](./examples/ex4_protocol_and_memory_map.png), [examples/ex5_timeline_and_code_dag.png](./examples/ex5_timeline_and_code_dag.png), and [examples/theme_gallery.png](./examples/theme_gallery.png).
2. Select icons via **Law 14's 3-Tier Workflow**: Tier 1 local `131` icons (`drawio_toolkit.py --list-icons`, prioritizing Category 10 fine-line icons) → Tier 2 online `python3 scripts/fetch_iconify_svg.py --search "<term>"` / `--fetch <prefix:name> --theme <theme> --role ink --stroke-width 1.15 --drawio-style` → Tier 3 `add_stacked_module(...)` or `make_stacked_layer_svg(...)`.

### Step 2 — Scope Split, Text-Driven Box Sizing & v15 Primitive Plan
Before writing coordinates:
1. **Enforce Single-Story Cognitive Budget (Law 16)**: Target `60–120` words (`<= 180` cap for 2-col arch; `<= 95` for 1-col), `6–12` primary modules (`<= 16` cap), `0` 3-line cards, and **`0` §6 eval numbers**; split mega-figures cleanly!
2. **Initialize v15 Print Style & 4-Tier Typography**: Call `AP = get_academic_print_style("steel_coral")` and `TY = recommend_typography(canvas_w, slot)` (`tier1_px / tier2_px / tier3_px / tier4_px` → `7.8 / 7.0 / 6.3 / 5.8 pt`, `>= 1.2 pt` spread), and size every box bottom-up via **`recommended_box_size(...)`** so every leaf cell maintains `h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10 px, v_pad >= 7 px`.
3. **Pick a symmetric borderless layout** (`1×2`, `1×3`, `2×1`, `2×2`, or horizontal borderless lanes separated by `add_divider_line` with `18–28 px` open corridors), reserve `22–26 px` at the **bottom** for `add_subcaption(...)`, and map semantic roles to v15/v14/v11 primitives (`add_borderless_zone`, `add_clean_section_header`, `add_divider_line`, `add_stacked_module`, `add_sequence_diagram`, `add_contrast_pair`, `add_timeline_lanes`, `add_slot_rail`, `add_memory_strip`, `add_code_snippet`, `add_tree_dag`, `add_state_machine`).

### Step 3 — Author Parametric Generator with `drawio_toolkit.py`
Write a clean Python generator importing [drawio_toolkit.py](./scripts/drawio_toolkit.py):
- Produces **uncompressed native `<mxfile>` XML** (`.drawio`) editable in Draw.io Desktop, VS Code, and diagrams.net.
- Runs automated geometry + **v15 `18`-gate academic quality auditing** (`validate_drawio` + `audit_academic_quality`: `0` OOB, `0` unintended overlaps, `0` edge-crossing-shape hits, plus all **18 warning gates `== False`**: `vivid_color_warning`, `hue_clutter_warning`, `subcaption_position_warning`, `polygon_overuse_warning`, `complexity_warning`, `tiny_font_warning`, `bloated_container_warning`, `cramped_container_warning`, `verbose_box_warning`, `bullet_list_warning`, `text_overload_warning`, `box_monotony_warning`, `code_snippet_overload_warning`, `whitespace_bloat_warning` [`fg_goldilocks_status == "goldilocks"`], `border_spam_warning`, `cartoon_look_warning`, **`text_crowding_warning`**, and **`information_overload_warning`**).
- Runs **`audit_figure_density(pdf_or_png_path)`** from `exp_plot_toolkit.py` on every exported PDF/PNG to verify `status == "PASS"`.
- Renders **2× Retina PNG previews** (`preview_<name>.png`) first **without overwriting** existing manuscript `.pdf` figures.

### Step 4 — Mandatory Visual Gate (Inspect PNGs Before PDF Export!)
Open every `preview_<name>.png` with `read_file` and verify:
- **Zero Border Scraping & Clear 4-Tier Hierarchy (Law 17)**: Every box has visible inner breathing room (`0` text touching borders), clear visual jump from Zone Header → Module Title → Subtitle → Edge Label, and `<= 2` lines per primary box (`text_crowding_warning == False`).
- **Uncluttered Single-Story Clarity (Law 16)**: Readable in `< 5 seconds`, open white corridors (`fg ∈ [0.42, 0.76]`), zero §6 eval-metric wall (`information_overload_warning == False`).
- **Anti-Cartoon Print Gravitas & Borderless Framing (Laws 13 & 15)**: Zero colored SaaS header strips, sharp `rounded=0` / `arcSize <= 4`, `0.85 px` charcoal hairlines, `#111111` Regular ink, `4.5 px` arrowheads, zero cute Unicode (`★✓✗⚡`), `cartoon_score == 0`, `max_border_nesting_depth <= 2`.
- **Archetype Accuracy, Prose Sync & FastLanes Traceability**: Matches `U1–U10` verbatim, concrete running example & bit/byte rulers where applicable, symmetric bottom `(a)/(b)` subcaptions, zero overlaps/crossings, and verbatim data provenance.

### Step 5 — Export Tightly Cropped 100% Pure-Vector PDFs
```bash
python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/drawio_toolkit.py \
  --validate-and-export path/to/figure.drawio \
  --png path/to/preview_figure.png \
  --pdf path/to/figure.pdf

python3 ~/.gemini/config/skills/academic-drawio-figures/scripts/exp_plot_toolkit.py \
  --audit-density path/to/figure.pdf
```
Hard pass criteria (enforced automatically): `pages == 1`, tight `MediaBox`, **`fitz_images == 0` AND raw `/Subtype /Image == 0`**, clean **18-gate** `academic_quality` audit (`hue_clutter_warning`, `whitespace_bloat_warning`, `border_spam_warning`, `cartoon_look_warning`, **`text_crowding_warning`**, **`information_overload_warning`** all `False`), and **`audit_figure_density(pdf)["status"] == "PASS"`**.

### Step 6 — LaTeX Integration & Compiled Page Verification
Embed single-column figures at `0.96–1.00\columnwidth` and two-column spanning figures at `0.90–0.96\textwidth`, recompile (`pdflatex`/`tectonic`/`latexmk`), verify exact page budget and `0` errors, and visually inspect the rendered 150-DPI PDF pages via `read_file`.

---

## Playbook, Prompt Templates, Catalogs & Reusable Assets (v15)

- **NEW (v15) Top-Venue Composition, Cognitive-Load Budget & Fine-Grained 4-Tier Typography Study (`N=30` OSDI/ICDE/VLDB Forensics, Per-Component Budgets, `estimate_text_box_fit`/`recommended_box_size`, Gates 17–18 & 6 Composition Laws)**: [references/top-venue-composition-and-typography-study.md](./references/top-venue-composition-and-typography-study.md)
- **Empirical Anti-Cartoon Calibration (`N=30` OSDI '25/'26 + ICDE + VLDB FastLanes Forensics, 7 Pathologies, `academic_print` Defaults & Gate 16 Spec)**: [references/anti-cartoon-aesthetic-calibration.md](./references/anti-cartoon-aesthetic-calibration.md)
- **Authoritative Vector Icon Sources, 3-Tier Workflow & 7-Toolchain Scientific Diagramming Comparison (Draw.io v15 vs Typst-CeTZ vs D2+TALA vs HTML/CSS→PDF vs TikZ vs Figma vs AI Agents)**: [references/icon-sources-and-tool-comparison.md](./references/icon-sources-and-tool-comparison.md)
- **30-Paper Empirical Prose-to-Figure Playbook (`U1–U10` Decision Matrix + 5 Bidirectional Sync Laws + FastLanes Traceability + v15 Single-Story, Typography & Engine Routing)**: [references/prose-to-figure-playbook.md](./references/prose-to-figure-playbook.md)
- **6-Theme × 12-Family whole-paper color catalog & exact 6-stop hex tables**: [references/color-themes.md](./references/color-themes.md)
- **Visual galleries & worked showcases**: **[examples/v14_borderless_showcase.png](./examples/v14_borderless_showcase.png)** *(flagship, `18/18` PASS, `cartoon_score=0`, `fg=0.625 goldilocks`, `spread=1.9 pt`)*, **[examples/v14_icon_gallery.png](./examples/v14_icon_gallery.png)** *(20 fine-line icons + `make_stacked_layer_svg`)*, [examples/theme_gallery.png](./examples/theme_gallery.png), [examples/icon_gallery.png](./examples/icon_gallery.png), [examples/ex1_llm_serving_arch.png](./examples/ex1_llm_serving_arch.png), [examples/ex2_query_format_pipeline.png](./examples/ex2_query_format_pipeline.png), [examples/ex3_multimodal_platform_arch.png](./examples/ex3_multimodal_platform_arch.png), [examples/ex4_protocol_and_memory_map.png](./examples/ex4_protocol_and_memory_map.png), [examples/ex5_timeline_and_code_dag.png](./examples/ex5_timeline_and_code_dag.png)
- **`131`-icon pure-vector catalog (`10` categories incl. Category 10 Scientific & Stacked Composites + 3-Tier workflow & `fetch_iconify_svg.py` API)**: [references/icon-catalog.md](./references/icon-catalog.md)
- **Empirically calibrated design laws (Laws 1–17), FastLanes traceability, Borderless, Anti-Cartoon, Single-Story & 4-Tier Typography specs & `18`-gate auditor guide**: [references/design-laws-and-palette.md](./references/design-laws-and-palette.md)
- **Experimental result plot standards, 4-channel emphasis & Anti-Whitespace tight-layout guide**: [references/exp-plot-standards.md](./references/exp-plot-standards.md)
- **Archetype-first copy-paste prompts (Chinese & English — v15 Single-Story, 4-Tier Typography, Anti-Crowding, Borderless, Anti-Cartoon & `/swarm` 18-Gate rubric)**: [references/prompt-templates.md](./references/prompt-templates.md)
- **Single-source-of-truth 6-theme × 12-family color engine & cross-figure harmony auditor**: [scripts/palette_themes.py](./scripts/palette_themes.py)
- **`131`-icon themeable pure-vector SVG engine (`10` categories × `12` accents × `6` themes + `make_stacked_layer_svg`)**: [scripts/icon_library.py](./scripts/icon_library.py)
- **Zero-dependency live Iconify SVG fetcher, sanitizer & theme recolor CLI**: [scripts/fetch_iconify_svg.py](./scripts/fetch_iconify_svg.py)
- **Pure-vector Draw.io builder (`62` `add_*` methods + `get_academic_print_style` + `estimate_text_box_fit` + `recommended_box_size` + v15 4-tier `recommend_typography`), `18`-gate auditor & 0-raster PDF exporter**: [scripts/drawio_toolkit.py](./scripts/drawio_toolkit.py)
- **Unified Matplotlib experimental plot toolkit (`EXP_PALETTE`, `SERIES_CYCLE`, `apply_tight_academic_layout`, `tighten_ylim`, `audit_figure_density`, 0-raster auditor)**: [scripts/exp_plot_toolkit.py](./scripts/exp_plot_toolkit.py)
- **Gallery & showcase generators**: [examples/build_v14_examples.py](./examples/build_v14_examples.py), [scripts/build_theme_gallery.py](./scripts/build_theme_gallery.py), [scripts/build_examples.py](./scripts/build_examples.py)
- **Reference SIGMOD/VLDB paper downloader & figure page renderer**: [scripts/fetch_ref_papers.py](./scripts/fetch_ref_papers.py)
