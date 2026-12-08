# Top-Conference Visual Design Laws, `信·达·雅` Scientific Figure Pillars, Authentic Academic Print (Anti-Cartoon), Adaptive Framing (`F0–F3`), 4-Tier Medium-Adaptive Typography, Strict Connector Geometry & Universal Zero-Overlap 20-Gate Auditor (v19)

Empirically calibrated against six complementary published-paper datasets:
1. **v17 AI, Cognitive Neuroscience & Scientific Visualization Benchmark Corpus (`xin-da-ya-corpus`)**: `NeuroCogMap` (Figs. 1, 3, 5), `NeurIPS 2025 Oral MoE` (`arXiv:2505.22323` Fig. 1), classic AI `达` exemplars (`ResNet` Figs. 1–2, `U-Net` Fig. 1, `Transformer` Figs. 1–2, `CLIP` Fig. 1, `Grad-CAM` Fig. 1), and methodological `信·达·雅` papers (`Weissgerber et al. PLOS Biology 2015`, `Wattenberg et al. Distill 2016`, `Rougier et al. PLOS Comp Biol 2014`, `Crameri et al. Nature Comms 2020`, `s-ink.org`, `Nature Figure Guide`) — establishing **Laws 18–20 (`信·达·雅`)**, `6` native AI/cognitive `DrawioBuilder` primitives (`69` `add_*` methods total), `12` Category 11 icons (`143` total), medium-adaptive `recommend_typography(..., medium=...)`, and genre-aware `audit_academic_quality(..., figure_genre=...)` ([xin-da-ya-methodology-and-ai-archetypes.md](./xin-da-ya-methodology-and-ai-archetypes.md)).
2. **44 visually audited Systems & DB design figures across 32 published/accepted papers (`adaptive-framing-corpus-44`)**: `25` Systems/Storage/Arch/MLSys (`80%` framed, `100%` overviews framed, `0/25` SaaS header bars) + `19` DB/Data-Systems (`53%` framed, `47%` `F0` borderless, `0/19` SaaS bars) — establishing **v16 Law 13 (Adaptive Context-Driven Framing `F0–F3`)**, `add_boundary_frame()`, and flagship `F3` showcase [../examples/v16_adaptive_framing_showcase.png](../examples/v16_adaptive_framing_showcase.png) ([adaptive-framing-and-boundaries.md](./adaptive-framing-and-boundaries.md)).
2. **30 accepted OSDI '25/'26 + ICDE + 4 VLDB FastLanes vector figures (`anti-cartoon-corpus-30` & `composition-typography-corpus-30`)** measured via direct PyMuPDF stroke/chroma/radius/typography/cognitive-load forensics vs. internal Draw.io controls ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md), [top-venue-composition-and-typography-study.md](./top-venue-composition-and-typography-study.md), `F0` showcase [../examples/v14_borderless_showcase.png](../examples/v14_borderless_showcase.png)) — establishing **Law 15 (Anti-Cartoon Print)**, **Law 16 (Single-Story Scope & Anti-Information-Overload)**, **Law 17 (Per-Component Text Budget, Breathing Padding & 4-Tier Printed Typography)**, and **Gates 15–18**.
2. **30 landmark 2020–2025 systems papers (`systems-corpus-30`)** across `10` top venues (`8` OSDI, `4` NSDI, `4` SIGMOD, `3` ASPLOS, `3` SOSP, `3` VLDB, `2` FAST, `1` ISCA, `1` NeurIPS, `1` SIGCOMM; **`419` total figures**, **`213` non-evaluation design figures**, **`202` matched to citing main-body prose**, **`118` explanatory figures visually audited across `30/30` papers**) for the **Prose-to-Figure Playbook (`U1–U10`) and mechanism primitives** ([../examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png), [../examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png)).
3. **21 published 2023–2026 database & systems papers** (`FastLanes`, `RetroInfer`, `PDX`, `LeCo`, `Starling`, `RaBitQ`, `GaussDB-Vector`, `BtrBlocks`, `ALP`, `λ-Tune`, `GTS`, `Galois`, `GPUJoins`, `PQCache`, `DFLOP`, plus 6 SIGMOD E&A papers; **`n = 577` measured vector leaf containers**, `18` arch figures, `61` eval plots) via direct PyMuPDF bounding-box, text-span, and RGB/HSV sampling.
4. **12 published systems/DB/AI-infra architecture diagrams + industrial-track blueprints** (`VLDB'21 Fangorn`, `VLDB'24 ByteDance Spark`, `SIGMOD'22 Photon`, `VLDB'25 Flink 2.0`, `ICDE'24 Xorbits`, `VLDB'25 Xoscar`, `arXiv'25 Ray Data`, `NeurIPS'25 Data-Juicer 2.0`, `OSDI'18 Ray`, `SOSP'23 vLLM`) for the **Anti-Box-itis visual grammar & `box_monotony_warning` gate**.

---

## 1. Ten Core Lessons From Real Top-Conference Figures (v14)

Treat numerical aesthetic thresholds as project review heuristics, not conference requirements or evidence of acceptance probability. User scope, publication format, and semantic accuracy take precedence; record justified exceptions. Strict export blocking is opt-in, and density, visual, and native-render checks are separate. See [semantic review and rendering](semantic-review-and-rendering.md).

### Lesson 0 — Match the Visual Archetype to the Citing Prose FIRST (v11!)
Across `30` landmark systems papers, **over 60% of the highest-impact design figures are NOT generic box-and-arrow overviews** — they are **Mechanism Figures** (`U2` contrasts, `U3` byte/page pointer maps, `U4` Gantt/state timelines, `U7` trees/DAGs/FSMs, `U8` RPC sequence protocols, `U9` code-to-plan panels, `U10` zoom lenses). Always start from [prose-to-figure-playbook.md](./prose-to-figure-playbook.md) to pick one of `U1–U10` directly from the paragraph's explanatory verb and apply the **5 Text–Figure Bidirectional Synchronization Laws** (`❶–❺` step anchoring & `(§N)` tags, concrete running examples, control-vs-data legends, dual-mode / 3-part captions, and neutral-baseline vs. focal-novelty tinting).

### Lesson 1 — Split Overloaded Figures (One Figure = One Core Idea)
A common mistake is packing an entire system (architecture + bit format + pruning math + SQL index + storage engine) into 1–2 giant dense diagrams. Real top papers split cleanly into **focused, self-contained figures** placed right next to the paragraphs that explain them:
- **`HiState`**: Fig 3 = eviction failure mode (single-column, 2 simple panels); Fig 4 = 3-part system overview (single-column!).
- **`LeCo (SIGMOD'24)`**: Fig 3 = module framework (`27` words); Fig 7 = 1-row storage byte format; Fig 8 = worked string-compression example — **3 separate simple figures**, never jammed together!
- **`PDX (SIGMOD'25)`**: Fig 1 = layout intuition; Fig 2 = IVF blocks; Fig 3 = SIMD kernel; Fig 4 = PDXearch pruning — each figure teaches **one** mechanism clearly.
- **Concrete Splitting Threshold**:
  - Target **`<= 10–14` primary elements** per figure (up to `<= 18` for clean 4-stage platforms like `ex3`).
  - If a figure requires `> 3` sub-panels or mixes **system architecture + wire format + theoretical proof**, split it into 2–3 focused figures (prefer crisp single-column figures `~440–480 px` when possible!).

### Lesson 2 — Symmetric Subfigure Layout & Bottom-Aligned Subcaptions
- **Subfigure Captions ALWAYS Go BELOW Each Panel**: Across `HiState Fig 3 & 5`, `Marconi Fig 3`, `PolarKV Fig 3`, `Starling Fig 2`, `TiDB Fig. 5`, `Firecracker Fig. 1`, and ACM/PVLDB style guides, `(a) ...`, `(b) ...`, `(c) ...` sit **centered beneath** each subfigure — NEVER at the top!
- **Symmetric Grids Only**:
  - `1 × 2`: two equal-height panels side-by-side; `(a)` and `(b)` share the exact same bottom `y`-baseline (`ex4`, `ex5`).
  - `1 × 3`: three equal-height panels side-by-side (e.g., `PolarKV Fig 3`, `Alpa Fig. 6`).
  - `2 × 1`: stacked Baseline `(a)` vs. Ours `(b)` sharing the same horizontal axis (`HiState Fig 3`, `ex5(a)` via `add_contrast_pair(orientation="vertical")`).
  - `2 × 2`: four balanced quadrants (`Starling Fig. 2`, `SGLang Fig. 4`).
  - **Best Practice in LaTeX**: When panels are independent, export each panel as a separate tight PDF (`fig2a.pdf`, `fig2b.pdf`) and assemble them with `\begin{subfigure}[b]{0.48\textwidth} ... \caption{...}\end{subfigure}` so subfigure captions render in native LaTeX font below each graphic! When keeping panels inside one `.drawio`, use `add_subcaption(x, y, w, "(a) ...")` (or `add_contrast_pair(..., subcaptions=...)`) at the bottom of each panel.

### Lesson 3 — Whole-Paper Theme Lock + Strict `<= 2`-Hue Single-Diagram Discipline (v12 — Zero Rainbow Clutter & Zero Contrast Shock)
Direct vector fill sampling across `HiState`, `PolarKV`, `Narwhal`, `SplitZip`, `IBP`, `RetroInfer`, `LeCo`, and `PDX` reveals two simultaneous laws:
1. **Strict `<= 2`-Hue Discipline Inside Every Single Draw.io Diagram (NEW in v12!)**: Never paint red + yellow + blue + green inside one architecture or timeline figure! Keep **~75–85% of the canvas neutral white/warm-stone/slate** (neutral charcoal text, neutral hardware-rail titles, neutral `(a)/(b)` subcaptions, and neutral frames), differentiate normal tiers using a **1-hue tonal gradient (`pri_lt` → `pri_mid` → `pri_ln` → `pri_dk`)**, and reserve **at most 1 contrasting accent hue** (e.g., `coral`/`red` sharing the `red_coral` sector for bottlenecks/evictions/pruning cuts) via `FP = get_figure_palette("steel_coral" | "teal_amber" | "blue_amber" | "blue_teal" | "indigo_amber" | "mono_blue" | "mono_teal")`.
2. **Whole-Paper Saturation Bridge Across Draw.io & Matplotlib**: Real paper Draw.io fills cluster at **`HSV saturation = 0.06–0.24`** (`L = 0.84–0.96`), while multi-series evaluation plots draw cleanly from the SAME theme's **12-family library** at **`HSV saturation = 0.35–0.58`** — NEVER jumping from `0.08` pastel diagrams to `0.90` neon Tailwind bar charts!
- **Hard 2-Hue, Saturation & Cross-Figure Harmony Guards**: `audit_academic_quality()` enforces **`hue_clutter_warning`** (`distinct_hue_sectors > 2` across all vertices, edges, inline text, miniature SVGs, and dominant icon hues) AND `vivid_color_warning` (`HSV sat > 0.35`), while `audit_paper_color_harmony(pdf_paths)` guards whole-paper saturation cohesion.

```python
# v12 Strict 2-Hue Draw.io Diagram Usage (Default: morandi_sigmod + steel_coral)
from palette_themes import set_paper_theme, get_figure_palette, EXP_PALETTE, get_series_cycle

set_paper_theme("morandi_sigmod")        # Lock 1 theme across the entire paper!
FP = get_figure_palette("steel_coral")   # Strict 2-Hue Draw.io diagram palette (pri=blue, acc=coral, alt=red + neutrals!)
# Multi-series Matplotlib evaluation plots draw up to 12 baselines from the SAME theme:
bar_colors = get_series_cycle(8, kind="bar")
```

---

### Lesson 4 — Breaking "Box-itis": Adaptive Framing, Print Primitives, Native Systems & AI Mechanism Primitives (`69` `add_*` Methods)

#### Part A: Eliminating the 6 "Box-itis" Anti-Patterns in Architecture Overviews
1. **Uniform `add_icon_card` Grid Monotony ("Excel-of-Cards")**: Replace uniform card grids with **borderless pictorial tiles** (`add_icon_tile`) inside open borderless zones (`add_borderless_zone`) or split stages (`add_split_stage`). Cap `add_icon_card <= 50%` of actors (compute/optimizer engines only).
2. **Spidery `18–20 px` Wireframe Icons & Multi-Color Cartoon Clipart**: Use the **`143` pure-vector icons** (`scripts/icon_library.py` — prioritizing the `32` fine-line Categories 10–11 scientific/AI/cognitive icons at `0.80–1.05 px` charcoal ink), live Iconify (`scripts/fetch_iconify_svg.py`), or parametric `make_stacked_layer_svg()`.
3. **Flat Heavy Lines Everywhere**: Enforce crisp hairline print strokes (`0.85 px` `#1F2937` boxes, `0.95 px` orthogonal edges with compact `end_size=4.5`), using dashed lines for async/control flows and bold `add_block_arrow(...)` strictly for major macro stage hops.
4. **Plain Rectangles for Queues, Replicated Layers & Mediators**: Replicated layers/shards/arrays (`×N`) → crisp sharp `add_stacked_module(layers=3, ...)` or `add_stacked_container(...)` + `add_ellipsis(...)`; bounded queues → `add_slot_queue(...)` + `add_callout_label(...)`; cross-tier mediators → `add_bridge_banner(...)`.
5. **SaaS Colored `add_titled_group` Header-Banner Fatigue**: Retire colored rounded header bars completely on new diagrams! Default architecture stages to **`add_borderless_zone(...)` + `add_clean_section_header(rule="bottom")` + `add_divider_line(...)`** ([v14_borderless_showcase.png](../examples/v14_borderless_showcase.png)).
6. **Missing Native Cloud, Multi-Doc & Chevron Idioms**: Use native `add_cloud(...)`, `add_multi_doc(...)`, `add_chevron_flow(...)`, `add_cylinder(...)` (storage ONLY), and `add_cube(...)` (3D tensors ONLY).

#### Part B: v14–v16 Academic-Print, Adaptive Framing & Borderless Primitives (`scripts/drawio_toolkit.py`)
Demonstrated end-to-end in [../examples/v16_adaptive_framing_showcase.png](../examples/v16_adaptive_framing_showcase.png) (`F3` Hybrid, `18/18` PASS, `cartoon_score=0`) and [../examples/v14_borderless_showcase.png](../examples/v14_borderless_showcase.png) (`F0` Borderless, `18/18` PASS, `cartoon_score=0`):

| Semantic Need (v14–v16) | Exact Primitive / Helper & Key Defaults | Empirical Benchmark Precedent |
| :--- | :--- | :--- |
| **Semantic Outer Domain Frame (`F1`/`F2`/`F3`, v16)** | `add_boundary_frame(x, y, w, h, title="", subtitle="", border_style="solid"\|"dashed", title_pos="top_left_inset"\|"top_outside"\|"top_border_pill", fill="white"\|"wash"\|"none", stroke=None, stroke_width=0.9, arc_size=0, ...)` | `CoPilotIO Fig. 4`, `InfiniGen Fig. 6`, `GIDS Fig. 1`, `PQCache Fig. 5`, [`v16_adaptive_framing_showcase`](../examples/v16_adaptive_framing_showcase.png) |
| **Calibrated Academic Print Style Preset** | `get_academic_print_style(preset="steel_coral")` → returns `ink="#111111"`, `stroke="#1F2937"`, `stroke_width=0.85`, `edge_width=0.95`, `arrow_size=4.5`, `arc_size=0`, `soft_arc=3`, `bg="#FFFFFF"`, `wash_neutral="#F5F6F8"` + strict `<= 2`-hue semantic washes | `N=30` OSDI '25/'26 + ICDE + VLDB forensics ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md)) |
| **Borderless Stage / Logical Region** | `add_borderless_zone(x, y, w, h, title="", fill=..., accent_bar="top"\|"left"\|"none", arc_size=2, ...)` & `add_zone(..., borderless=True)` *(native `shape=borderlessZone`, `strokeColor=none`)* | `04_KimFS`, `07_Song`, `10_KVMesh`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Pure Typographic Section Heading (0 SaaS Bars)** | `add_clean_section_header(x, y, w, title, subtitle="", h=20.0, rule="bottom"\|"left"\|"none", rule_color="#1F2937", rule_width=0.85, ...)` | `02_ZENO`, `10_KVMesh`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Minimalist Plane / Tier Divider** | `add_divider_line(x1, y1, x2, y2, dashed=False, color=..., stroke_width=1.0, label="", label_bg="none", ...)` | `04_KimFS` (`User / Kernel / Device`), [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Sharp Stacked Hardware / Layer Composite** | `add_stacked_module(x, y, w, h, label="", layers=3, dx=5.0, dy=-4.0, fill="#FFFFFF", stroke="#1F2937", stroke_width=0.85, arc_size=0, icon=None, ...)` | `02_ZENO` (`Mapping Store`), `06_DPAStore`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Compact Print Arrowhead Control** | `add_edge(..., stroke_width=0.95, end_size=4.5)` *(honored directly in SVG `<marker>` defs)* | `02_ZENO`, `05_DeepEP`, `07_Song`, `FastLanes` |

#### Part C: v11 Explanatory Mechanism Primitives (`15` Mechanism Helpers in `scripts/drawio_toolkit.py`)
Modeled directly from our `30`-paper systems corpus and demonstrated end-to-end in [../examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png) and [../examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png):

| Archetype / Semantic Need | Exact v11 Primitive & Key Parameters | Corpus Precedent & Showcase |
| :--- | :--- | :--- |
| **Multi-Party RPC / 2PC / Migration Sequence (`U8`)** | `add_sequence_diagram(x, y, w, h, actors, messages, activations=None, spans=None, time_axis=False, actor_h=28.0, ...)` *(supports slanted async arrows `y_frac1`, `self_loop`, circled `step` badges, vertical spans)* | `ServerlessLLM Fig. 4`, `TiDB Fig. 5`, `ClickHouse Fig. 6`, [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png) |
| **Before-vs-After / Baseline-vs-Ours Contrast (`U2`)** | `add_contrast_pair(x, y, w, h, panels=None, left_title="", right_title="", orientation="horizontal"\|"vertical", gap=16.0, bridge_label="", left_status=None, right_status=None, left_accent="slate", right_accent="blue", subcaptions=None, ...)` | `Firecracker Fig. 1`, `Starling Fig. 2`, `AlpaServe Fig. 1`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **Verdict / Failure / Prune Micro-Badges (`U2/U3/U7`)** | `add_status_badge(cx, cy, kind="check"\|"cross"\|"warn"\|"halt"\|"prune", r=8.0, label="", accent=None, align_x="center", ...)` | `Starling Figs. 1–2`, `LeCo Fig. 6`, `Mooncake Fig. 3`, `PDX Fig. 4`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png), [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **Gantt Scheduling & Discrete-Time State Grid (`U4`)** | `add_timeline_lanes(x, y, w, h, lanes, t_max=10.0, time_ticks=None, events=None, arrows=None, spans=None, discrete_grid=False, ...)` *(blocks support `bar`, hatched `bubble`, `chevron`, `idle`)* | `Sarathi-Serve Figs. 7–8`, `Splitwise Fig. 11`, `SpotServe Fig. 1b`, `Pond Fig. 9`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **Horizontal / Vertical Latency Span Bracket (`U4/U8`)** | `add_span_bracket(p0, p1, label="", stroke=None, dashed=False, tick_len=6.0, label_side="auto", double_arrow=True, ...)` | `Sarathi-Serve Fig. 7`, `ServerlessLLM Fig. 4`, `SpotServe Fig. 1b`, [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png), [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **Per-Hop Hardware Latency Dimension Bar (`U6`)** | `add_dimension_bar(x, y, segments, tick_h=7.0, label_pos="bottom", total_label="", ...)` | `Pond Figs. 1 & 7`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) (`4ns + 2ns + 19ns = 25ns`) |
| **Addressable Virtual→Physical Slot Rails & Links (`U3`)** | `add_slot_rail(x, y, w, h, slots, orientation="horizontal"\|"vertical", title="", fills=None, hatched_indices=(), dimmed_indices=(), ...)` + `add_mapping_links(src_cids, tgt_cids, mappings, direction="horizontal"\|"vertical", curve_bulge=0.0, ...)` | `vAttention Figs. 1 & 5`, `Alpa Fig. 6`, `CacheLib Figs. 10–11`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |
| **Macro-to-Micro Zoom-In Projection Lens (`U10`)** | `add_zoom_callout(src, dst, style="trapezoid"\|"dashed_rays", fill=None, fill_opacity=0.48, direction="auto", ...)` | `Midas Fig. 5`, `Pond Fig. 1`, `MegaScale Fig. 3c`, `ClickHouse Fig. 7`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |
| **Pointer-Arc & Bitfield Wire Memory Strip (`U3` — Upgraded)** | `add_memory_strip(..., pointers=None, top_pins=None, tag_colors=None, wavy_end=False)` | `FastLanes Figs. 6–7`, `Midas Fig. 5`, `PolarDB-IMCI Fig. 7`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |
| **Annotated SQL / DSL / API Code Snippet (`U9`)** | `add_code_snippet(x, y, w, h, lines, language="sql"\|"python"\|"json"\|"c"\|"cli", title="", line_numbers=False, highlight_lines=(), annotations=None, annotation_w=0.0, accent="blue", ...)` *(cap `<= 10` lines!)* | `SGLang Fig. 2`, `ClickHouse Figs. 4, 8, 9`, `PolarDB-IMCI Figs. 3 & 8`, [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png) |
| **Editable Radix Tree / Sharded Operator DAG (`U7`)** | `add_tree_dag(x, y, w, h, nodes, edges, default_node_w=58.0, default_node_h=24.0, ...)` *(native `splitRect` two-tone sharded nodes & `normal`/`new`/`hit`/`evicted` states)* | `SGLang Fig. 3`, `Alpa Fig. 1`, `ClickHouse Fig. 8`, [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png) |
| **Compact Lifecycle / Decoding FSM (`U7`)** | `add_state_machine(x, y, w, h, states, transitions, ...)` *(native `doubleCircle` accept states, curved bidirectional arcs & self-loops)* | `Firecracker Fig. 4`, `SGLang Fig. 4`, [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png) |
| **Live Segmented Ring Buffer (`U8`)** | `add_ring_buffer(cx, cy, r_outer, r_inner=None, segments=12, seg_colors=None, head_idx=None, tail_idx=None, center_label="", ...)` | `Kangaroo Figs. 3–4, 6` (circular KLog wheel) |
| **Inline Semantic Legend & Phase Footer (`U1–U10`)** | `add_legend(x, y, items, orientation="horizontal"\|"vertical", frame=False, ...)` + `add_phase_strip(x, y, w, phases, h=18.0, ...)` | `ClickHouse Fig. 6`, `TiDB Fig. 1`, `CacheLib Figs. 10–11`, [`ex4`](../examples/ex4_protocol_and_memory_map.png) |
| **4-Direction Labeled Curly Brace (`U1/U4` — Upgraded)** | `add_curly_brace(x, y, w, h, direction="down"\|"up"\|"left"\|"right", label="", label_w=0.0, label_h=0.0, ...)` | `Mooncake Fig. 1`, `Sarathi-Serve Fig. 7`, `Splitwise Fig. 11`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |

#### Part D: v17 Native Editable AI Architecture, Cognitive Schematic & Colorbar Primitives (`6` New Helpers in `scripts/drawio_toolkit.py`)
100% pure native Draw.io `<mxCell>` primitives (`0` raster `/Image` XObjects in exported PDFs) designed for NeurIPS/ICML/ICLR/CVPR and Nature/Science AI & cognitive figures:

| Archetype / Semantic Need (v17 `信·达·雅`) | Exact v17 Primitive & Key Parameters | Canonical Benchmark Precedent |
| :--- | :--- | :--- |
| **Residual / Transformer Math Junction (`U11`)** | `add_math_op_node(x, y, symbol="+", size=20, stroke="#1F2937", fill="#FFFFFF", font_size=11.0, label_below=None)` *(supports `"+"`, `"×"`, `"⊕"`, `"⊗"` circles & auto-sized `"Concat"`, `"Norm"` blocks)* | `ResNet Fig. 2`, `Transformer Figs. 1–2`, [`v17_classic_ai_and_moe_da`](../examples/v17_classic_ai_and_moe_da.png) |
| **Obstacle-Aware Curved / Orthogonal Residual Skip (`U11`)** | `add_skip_arc(src_id, dst_id, side="right"\|"left"\|"top"\|"bottom", offset=34, label="", dashed=False, stroke="#1F2937", stroke_width=1.0, curved=True)` *(auto-clears wider intermediate conv/attn blocks)* | `ResNet Fig. 2` (`curved=True`), `Transformer Fig. 1` (`curved=False`), [`v17_classic_ai_and_moe_da`](../examples/v17_classic_ai_and_moe_da.png) |
| **U-Net Spatialized Multi-Scale Volume Bar (`U12`)** | `add_tensor_volume_bar(x, y, w, h, depth_dx=5, depth_dy=-4, fill="#DCE6F2", stroke="#1F2937", ch_label="", res_label="", font_size=9.5)` *(3-face isometric extruded prism: `h` = spatial res, `w` = channels)* | `U-Net Fig. 1` (Ronneberger et al.), [`v17_classic_ai_and_moe_da`](../examples/v17_classic_ai_and_moe_da.png) |
| **CLIP Labeled $N\times N$ Contrastive Grid (`U13`)** | `add_contrastive_matrix_grid(x, y, n=4, cell_size=22, row_prefix="T", col_prefix="I", diag_fill="#D6E6F4", off_fill="#F8FAFC", stroke="#1F2937", accent_stroke="#2B5B84", font_size=9.5)` | `CLIP Fig. 1` (Radford et al.), [`v17_classic_ai_and_moe_da`](../examples/v17_classic_ai_and_moe_da.png) |
| **MoE Top-k Router & Specialization Fan (`U14`)** | `add_moe_routing_fan(x, y, w, h, tokens, router_label="Gating Router", experts=None, active_routes=None, primary_fill="#EBF1F6", accent_fill="#F5E6DF", stroke="#1F2937")` | `NeurIPS 2025 Oral MoE Fig. 1` (`arXiv:2505.22323`), [`v17_classic_ai_and_moe_da`](../examples/v17_classic_ai_and_moe_da.png) |
| **Stepped Crameri Scientific Colorbar Strip (`U14/U15`)** | `add_colorbar_legend(x, y, w=110, h=10, stops=None, cmap_name="batlow", low_label="Low", high_label="High", mid_label=None, title=None, font_size=9.5)` *(syncs with `sample_scientific_cmap`)* | `Grad-CAM Fig. 1`, `NeuroCogMap Fig. 5`, `Crameri Nature Comms 2020` |

#### Automated v19 Genre-Aware **20-Gate** Academic Quality Auditor (`audit_academic_quality`)
`audit_academic_quality(path, slot_pt=None, figure_genre="systems_arch")` enforces all **20 warning gates** with **v17–v19 genre-aware hue, multi-panel, strict connector-routing & 2D zero-overlap calibration**:
- **`figure_genre="systems_arch"` (Default)**: keeps ALL 18 strict Systems/DB gates 100% unchanged (`<= 2` categorical hue sectors, `<= 18` actors, `<= 180` words 2-col).
- **`figure_genre in ("ai_mechanism", "cognitive_composite", "talk_slide")`**: allows verified semantic multi-region / multi-operation palettes up to **`<= 4` CVD-safe hue sectors** (e.g., U-Net 4-operation arrow legend or NeuroCogMap 4-lobe cortical partition) without false-positive `hue_clutter_warning` (continuous 1D `add_colorbar_legend` step cells are excluded from categorical hue clutter across all genres), while **STILL strictly enforcing** `vivid_color_warning`, `cartoon_look_warning` (`C1` SaaS header bars, `C2` bubble corners, `C3/C4` chromatic border/text spam, `C6` cute Unicode), `text_crowding_warning`, `border_spam_warning`, `subcaption_position_warning`, and `bullet_list_warning`!
1. `vivid_color_warning` (fills `HSV sat > 0.35`, strokes `> 0.72`)
2. **`hue_clutter_warning` (v12)**: flags any Draw.io diagram using **`>= 3` distinct perceptual hue sectors** (`red_coral`, `amber_gold`, `green_teal`, `blue_cyan`, `indigo_violet`, `plum_magenta`) across vertices, edges, inline text, data miniatures, and dominant icon hues — structurally banning red+yellow+blue+green rainbows!
3. `subcaption_position_warning` (`(a)/(b)/(c)` placed above instead of below)
4. `polygon_overuse_warning` (`> 3` decorative polygons)
5. `complexity_warning` (overcrowded actor counts)
6. `tiny_font_warning` (median printed leaf font `< 5.3 pt` or min `< 4.5 pt`)
7. `bloated_container_warning` (`text_h / box_h < 44%`)
8. `cramped_container_warning` (`text_h / box_h > 96%`)
9. `verbose_box_warning` (`> 12` words or `> 3` lines in a leaf box)
10. `bullet_list_warning` (bullet lists `•` inside boxes)
11. `text_overload_warning` (`> 175` total words/figure)
12. `box_monotony_warning` (`actor_count >= 6` AND `box_like_ratio > 0.72`, OR `>= 5` icon cards with `icon_card_ratio > 0.50`, OR `actor_count >= 8` with `distinct_visual_kinds <= 2`)
13. `code_snippet_overload_warning` (`> 10` lines in `add_code_snippet`)
14. **`whitespace_bloat_warning` (v13/v15 Goldilocks)**: computes geometric foreground occupancy (`4 px` grid) across canvas & major containers (`area >= 5,500 px²`) and flags excess outer margin (`> 18%`), sparse canvas (`< 38%`), or hollow containers (`fg_fill < 50%` or `max_dead_rect > 22%`), while reporting `fg_goldilocks_status` (`goldilocks` band **`0.42–0.76`**; warns authors visually when approaching `suffocating > 0.86`).
15. **`border_spam_warning` (v14/v16 — Law 13 Anti-Box-in-Box Gate)**: builds the strict geometric containment DAG across visible-bordered containers and flags `max_border_nesting_depth >= 3`, wall-to-wall all-bordered zone spam (`>= 8` zones & `>= 99%`), or excessive bordered box density (`> 0.90` & `>= 14` boxes & `>= 4` bordered zones & `depth >= 2`). Authentic `F1`/`F2`/`F3` hardware/node frames (`add_boundary_frame`, `depth <= 2`) pass cleanly, and `audit_academic_quality()` reports `framing_mode` (`F0_borderless` / `F1_dashed_boundary` / `F2_solid_boundary` / `F3_hybrid_framed`) + `boundary_frame_count`.
16. **`cartoon_look_warning` (v14 — Law 15 Anti-Cartoon Gate)**: deterministically scores **6 empirical OSDI/VLDB print indicators** directly from `.drawio` XML ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md)), triggering when **`cartoon_score >= 2`**: `C1_saas_header_bar` (+2), `C2_bubble_corners` (+2), `C3_chromatic_border_spam` (+1/+2), `C4_chromatic_body_text` (+1/+2), `C5_heavy_stroke_or_overbold` (+1), `C6_cute_unicode_or_fat_arrow` (+1 each).
17. **`text_crowding_warning` (NEW in v15 — Law 17 Anti-Border-Scraping & Typography Gate)**: uses proportional Helvetica `estimate_text_box_fit()` (validated `0.00–0.03` abs error vs. Chromium PDF, incl. bold widening, `1.08·fs_0 + Σ 1.32·fs_i` ink height, `whiteSpace=wrap` overflow, and embedded icon deduction) across **ALL bordered/filled leaf boxes (including `role="decor"`)**:
    - **Warn Cell**: `h_fill > 0.85` OR `v_fill_wrap > 0.82` OR `v_pad < 2.0 px` OR (`plain_len >= 3` and `h_pad < 4.0 px`).
    - **Severe Cell**: `h_fill > 0.92` OR `v_fill_wrap > 0.88` OR `v_pad < 1.2 px` OR (`plain_len >= 3` and `h_pad < 2.0 px`).
    - Triggers when **`severe_crowded_count >= 1`** OR **`warn / leaf_box_count > 15%`** OR **`distinct_font_tiers > 5`**, returning exact `rec_w × rec_h` fixes from `recommended_box_size()`.
18. **`information_overload_warning` (NEW in v15 — Law 16 Single-Story Cognitive Load & Eval-Separation Gate)**: auto-detects **Bit-Grid / Memory-Table** (`n_leaf >= 35`, `>= 65%` `<= 2`-word cells, `0%` 3-line) vs. **Architecture / Pipeline**, counts ALL visible non-subcaption words (incl. `role="decor"` + edges), and triggers if ANY of 5 empirical caps fail:
    - `word_budget`: `> 180` (2-col arch) / `> 95` (1-col arch) / `> 360` (bit-grid),
    - `word_density`: `> 10.5 w/in²` (arch) / `> 15.0 w/in²` (bit-grid),
    - `primary_box_overload`: `> 16` primary modules (`>= 70×26 px`, 2-col arch) / `> 8` (1-col arch),
    - `multiline_card_bloat`: `> 12.0%` leaf boxes with `>= 3` lines (when `n_leaf >= 10`),
    - `eval_metric_contamination`: `>= 2` strict §6 evaluation hits (`GB/s`, `TB/s`, `QPS`, `NIAH`, `PPL`, `cuBLAS`, `× speedup`, `% recall/drop`, etc.).
19. **`crooked_or_nonuniform_edge_warning` (NEW in v19 — Law 23 Strict Connector Geometry Gate)**:
    - **Zero Slanted / Crooked Segments (`oblique_edge_count`, `oblique_edges`)**: flags ANY non-curved polyline segment across all connectors, sequence arrows, DAG branches, and callout leaders with BOTH `|dx| > 2.0 px` and `|dy| > 2.0 px` (reporting exact `edge_id`, `source`, `target`, `p0`, `p1`, `dx`, `dy`).
    - **Zero Inflection / S-Bend Curves (`nonuniform_curve_count`, `nonuniform_curves`)**: samples every `curved=1` edge and flags signed-curvature reversals (`curvature_sign_reversal`) or double-peak B-waist pinches (`non_unimodal_curvature_pinch`), ensuring every arc is a single circular arc (`SVG A R R`) or single symmetric quadratic Bezier (`Q`).
20. **`element_overlap_warning` (NEW in v19 — Law 24 Universal 2D Zero-Overlap Gate)**: evaluates exact SVG painter's-algorithm z-order across all vertices, tight proportional-Helvetica text glyph bounding boxes, badges, container borders, lifelines, and sampled edge shafts:
    - `text_overlap_count` (`text_overlaps`): Text-vs-Text glyph bbox intersection,
    - `box_overlap_count` (`box_overlaps`): unintended sibling/cross-parent Box-vs-Box overlap (excluding valid parent containers, `add_stacked_module` / `add_stacked_card_deck` / 2.5D isometric slabs, and explicit `top_border_pill` / `bridge_banner` headers),
    - `border_text_collision_count` (`border_text_collisions`): Text or un-haloed Badge sitting on a container/box border or lifeline/divider without an intervening post-border opaque fill halo (`B.z < H.z <= t.z`),
    - `edge_pierce_count` (`edge_pierces`): Edge shaft piercing through an unrelated text box (without post-shaft opaque halo) or unrelated sibling module.

#### Concrete Data-Structure / Mechanism Traceability Law & Anti-Whitespace Bloat (FastLanes Standard — Law 11)
When drawing storage formats, wire headers, memory/page layouts, SIMD/Warp hardware mappings, or register-fused operator pipelines (`U3`/`U6`/`U10`), **NEVER draw hollow dashed boxes with tiny floating clipart icons**. Enforce the **4 FastLanes-Grade Concrete Anchors**:
1. **Exact Bit/Byte Ruler (`100%` Struct Parity)**: Match exact C/C++ header field order, bit ranges (`[31] | [30:23] | ...`), and byte offsets (`0B | 32B | 64B | 112B | 128B`) verbatim against the wire specification.
2. **Concrete Element / Lane / Slot Index Grid**: Show real element/lane indices (`x[0]..x[1023]`, `L0..L31`, `v0..v31`, `Sec 0..3`, `ZMM0/ZMM1`) rather than abstract summary labels.
3. **Single Highlighted Running Element End-to-End Trace**: Tint one concrete element/outlier (`x[64]` at `(G0, L0, v2)`) in the single accent hue (using accent cell fill + crisp tag `[outlier]`, NEVER cute `★` Unicode!) and trace it continuously across all panels.
4. **Explicit Offset-Pointer Arrows**: Connect header offset fields directly to their target byte streams via crisp dashed pointer arrows (`e_top → E3`, `esc_off → Esc`); never emit ambiguous trapezoid zoom rays from one header subfield across unrelated sibling streams.

- **Verified Showcase Benchmarks (`0` rasters)**:
  - **`v14_borderless_showcase` (Flagship)**: **`18/18` PASS (`0/18` warnings)**, `cartoon_score=0`, `max_border_nesting_depth=0`, `fg=0.625 (goldilocks)`, `crowded=0/10`, `103` words (`5.78 w/in²`, `0` eval hits), `4` font tiers (`1.9 pt` spread), `audit_figure_density=PASS`, `100%` theme match!
  - **`ex1, ex3, ex4, ex5`**: PASS Gates 14, 15, 17, 18 cleanly (`fg=0.46–0.76 goldilocks`); `ex2` is accurately caught by Gate 18 (`eval=2`: `'0% Drop'`, `'3.8× BW'`), and legacy cartoon controls `ex1–ex3` are caught by Gate 16 (`score=5–8`).

---

### Lesson 5 — Authentic Enclosing Structures, Domain Data Visuals & Controlled Nesting (No Forced Polygon Circus!)
**Do NOT replace plain modules with arbitrary hexagons, diamonds, slanted parallelograms, or tilted trapezoids!** Combine the v14 borderless/print primitives and v11 mechanism primitives with authentic enclosing structures and **real domain data visuals**:

| Structural Need | Authentic Top-Conference Form | `drawio_toolkit.py` Primitive | Real-Paper Precedent |
| :--- | :--- | :--- | :--- |
| **Semantic Hardware / Node / Phase Domain (`F1`/`F2`/`F3`)** | **Thin solid/dashed hairline frame** (`0.9 px` `#1F2937` / `#64748B`, `arc_size=0..4`) with plain inset/outside/compact-pill label | `add_boundary_frame(...)` | `CoPilotIO Fig. 4`, `InfiniGen Fig. 6`, `GIDS Fig. 1`, [`v16_adaptive_framing_showcase`](../examples/v16_adaptive_framing_showcase.png) |
| **Borderless Stage / Logical Region (`F0` or Inside `F3`)** | **Borderless soft neutral wash (`strokeColor=none`)** + pure typographic heading (`rule="bottom"`) + single hairline divider | `add_borderless_zone(...)`, `add_clean_section_header(...)`, `add_divider_line(...)`, `add_zone(..., borderless=True)` | `KimFS Fig. 1`, `Song LLC Fig. 2`, `KV-Mesh Fig. 5`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Stacked Hardware / Replicated Layer Composite** | **Sharp 2–4 offset stacked cards (`rounded=0`, `0.85 px` charcoal ink)** with auto rear tonal fade | `add_stacked_module(...)`, `add_stacked_container(...)` | `Zeno Fig. 3`, `DPA-Store Fig. 3`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **VM / Node / Hardware / Phase Perimeter** | **Thin dashed perimeter** (`0.85–1.0 px`, `#9AA3AE`, `stroke-dasharray`) strictly at true physical/isolation boundaries | `add_dashed_group(...)` | `PolarKV Fig 4`, `Firecracker Fig. 1`, `ex5(b)` |
| **Hardware Tier Label (`GPU`, `CPU`, `SSD`)** | **Borderless Left Rail** (icon + bold label + subtle vertical accent rule) | `add_hardware_rail(...)` | `HiState Fig 4`, `RetroInfer Fig 5` |
| **Span / Field / Objective Grouping (4 Directions)** | **Curly Brace** (`up`/`down`/`left`/`right` + optional `label`) spanning contiguous segments, lanes, or optimization goals | `add_curly_brace(...)` | `FastLanes Fig 7`, `Mooncake Fig. 1`, `Sarathi-Serve Fig. 7`, `ex5(a)` |
| **Descriptors / Metadata / Escape / Index Tables** | **Actual Multi-Row Struct / Key-Value Table** (header row + clean hairline rows!) | `add_struct_table(...)` | `RetroInfer Fig 9`, `Starling Fig 2`, `SplitZip Fig 1` |
| **Byte Formats / Bitfields / Buffer Tapes** | **Flush Contiguous Cell Strip** (touching segments + optional `pointers`, `top_pins`, `tag_colors`, `wavy_end`) | `add_memory_strip(...)` | `FastLanes Figs. 6–7`, `Midas Fig. 5`, `PolarDB-IMCI Fig. 7`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **Warp Lanes / Quantization / Sparsity / Masks** | **2D Shaded Matrix / Tile Grid** (clean rows × cols showing exact access/pruning pattern) | `add_matrix_grid(...)` | `PDX Figs 3–4`, `IBP Fig 1`, `RaBitQ Fig 2` |
| **Trees / Graphs / Clusters / Operator DAGs / FSMs** | **Native Editable Tree/DAG/FSM** (`add_tree_dag`, `add_state_machine`) or compact thumbnail (`add_graph_mini`) | `add_tree_dag`, `add_state_machine`, `add_graph_mini` | `SGLang Figs 3–4`, `ClickHouse Fig 8`, `Firecracker Fig 4`, `ex5(b)` |
| **Physical Storage Disk / NVMe / 3D Tensor / Funnel** | `add_cylinder` (persistent storage ONLY), `add_cube` (3D tensors ONLY), `add_trapezoid` (volume shrinking/expanding ONLY) | `add_cylinder`, `add_cube`, `add_trapezoid` | `PolarKV Fig 4`, `SplitZip Fig 1`, `DeepSeek-V3 Fig 1` |
| **Lightweight Tags / States / Inline Math** | **Subtle Pill (`add_pill`, `arcSize<=4`)**, **Operator Circle (`add_operator_node`: `⊕`/`⊗`/`∩`)**, **Left-Accent Callout (`add_accent_callout`)** | `add_pill`, `add_operator_node`, `add_accent_callout`, `add_status_badge` | `RetroInfer`, `SplitZip`, `Starling`, `ex4`, `ex5` |

#### Nesting Guidelines (When Nesting Helps vs. Hurts — Gate 15 `border_spam_warning`)

For each frame, identify what it contains/excludes and what crossing it means. A GPU component does not automatically need an extra enclosure; use an icon/label, whitespace, or alignment if no additional domain is explained. Preserve boundaries needed for placement, ownership, execution scope, or phase semantics. The depth targets below are defaults, not reasons to distort a mechanism.

- **Gold Standard (`depth = 0–1`)**: Borderless `add_borderless_zone` + `add_clean_section_header` + `add_divider_line` enclosing sharp atomic modules, stacked hardware layers, and concrete memory strips (`v14_borderless_showcase.png`).
- **Acceptable Maximum (`depth = 2`)**: One thin dashed physical/isolation boundary enclosing concrete leaf modules or data visuals.
- **Review (`depth >= 3` Box-in-Box Nesting)**: **Gate 15 (`border_spam_warning`)** flags this for review; it blocks export only under `strict_quality=True` / `--strict-quality`. Simplify redundant borders or document the semantic reason for nesting.

---

### Lesson 6 — Purposeful 3-Tier Pure-Vector Iconography (`143` Local Icons + `590K+` Iconify + Stacked Synthesis — Law 14)
Use a pictogram when it helps identify a component, with a short label; text or native mechanism geometry may already be sufficient. Follow the available **v14/v17 3-Tier Icon Workflow** routes ([icon-catalog.md](./icon-catalog.md), [icon-sources-and-tool-comparison.md](./icon-sources-and-tool-comparison.md)); local composition may precede optional online acquisition:
- **Tier 1 (Default · Offline)**: `143` pure-vector 32×32 SVGs in `scripts/icon_library.py` across **`11` categories** — prioritizing the **`20` v14 Category 10 Scientific & Stacked Composites** and the **`12` v17 Category 11 AI Mechanisms & Neuro-Cognitive icons** (`cortical_brain_lateral`, `cortical_brain_medial`, `cognitive_hierarchy`, `sae_dictionary`, `feature_attribution_heatmap`, `residual_skip_block`, `unet_skip_topology`, `contrastive_pair_matrix`, `router_gate_top_k`, `hallucination_probe`, `causal_intervention_clamp`, `cvd_prism_check`) drawn in fine `0.80–1.05 px` dark charcoal ink (`10,296` SVGs stress-tested, `0` errors).
- **Tier 2 (Optional Online)**: Within the user's scope, `scripts/fetch_iconify_svg.py` can search/fetch and sanitize/recolor SVGs. Record source, revision, license, and modifications; sanitization does not replace license review. Do not upload private material to locate a generic icon.
- **Tier 3 (Local Native Composition & Stencils)**: Use a few nodes/edges, grid cells, or device/storage shapes; group parts when they must move together. Use `add_stacked_module(...)` for layers or replication, or verified native stencils. `make_stacked_layer_svg(...)` is an SVG alternative, not the only fallback. SVG image cells scale cleanly but do not expose their internal paths as separate native draw.io cells.

| Icon Role | Primitive | Recommended Size | Visual Rule |
| :--- | :--- | :---: | :--- |
| **Borderless Pictorial Tile** | `add_icon_tile(..., icon="bit_planes", fill="none", stroke="none")` | **`26–38 px`** | Zero box chrome; stands cleanly inside an `add_borderless_zone` with crisp Regular/Bold 1–2 line black label. |
| **Stacked Hardware / Layer Block** | `add_stacked_module(..., icon="transformer_stack", icon_accent="blue")` | **`22–26 px`** | Fine-line glyph paired inside a sharp `rounded=0` `0.85 px` stacked block (`v14_borderless_showcase.png`). |
| **Hardware Tier Left Rail** | `add_hardware_rail(..., icon="gpu_chip")` | **`22–26 px`** | Anchors GPU / Host DRAM / NVMe horizontal swimlanes with a thin vertical rule. |
| **Compact Module / Sequence Actor / Callout** | `add_icon_card`, `add_accent_callout`, `add_sequence_diagram(actors=...)` | **`16–22 px`** | Crisp inline icons inside compute cards (**cap `add_icon_card <= 50%`**) and RPC lifelines (`ex4(a)`). |

### Lesson 7 — Adaptive Context-Driven Framing (`F0–F3`, Law 13 — Anti-Extremism!)
- **Neither Frame-Everything NOR Borderless-Everything**: Empirical forensics across `N = 44` real top-venue figures ([adaptive-framing-and-boundaries.md](./adaptive-framing-and-boundaries.md)) proves **`80%` (`20/25`, `100%` of overviews) of Systems/MLSys** and **`53%` (`10/19`) of DB figures** frame real domains (`0/44` SaaS header bars, `44/44` `depth <= 2`).
- **Semantic Framing Decision (`F0–F3`)**: Use `add_boundary_frame(...)` (`solid` `#1F2937` for physical HW/nodes/contrast cards `F2`, `dashed` `#64748B` for memory/scope domains `F1`, or `F3` Hybrid outer HW bounds + internal `add_borderless_zone`/`add_divider_line` as in [`v16_adaptive_framing_showcase.png`](../examples/v16_adaptive_framing_showcase.png)), and reserve `F0` borderless ([`v14_borderless_showcase.png`](../examples/v14_borderless_showcase.png)) for timelines, RPC lifelines, byte layouts, and open pipelines (`max_border_nesting_depth <= 2`, Gate 15 `border_spam_warning == False`).

### Lesson 8 — Authentic Academic Print Aesthetic vs. Cartoon / SaaS PPT Look (Law 15)
Direct PyMuPDF vector forensics across **`N = 30` accepted OSDI '25/'26 + ICDE + VLDB FastLanes figures** ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md)) proves the "cartoon look" is caused by concrete vector defaults, NOT artistic taste:
- **Zero SaaS Header Bars**: `29/30 (96.7%)` accepted papers have `0` colored header strips → use `add_clean_section_header()`.
- **Achromatic Ink Majority**: `75.9%` med (`100%` P90) strokes are pure black/charcoal and **`100.0%`** med body text is pure black (`0.0%` chromatic text) → use `get_academic_print_style()` (`#111111` Regular ink, `#1F2937` `0.85 px` strokes, `<= 35%` Bold headings).
- **Sharp Geometry & Compact Arrows**: `9.9%` med rounded boxes (`50%` pure `rounded=0`), `0.68 pt` med rendered stroke width, `0 / 30` cute Unicode badges (`★✓✗⚡`) → default `rounded=0` (`arcSize <= 4` max), `end_size=4.5`, zero decorative Unicode (**Gate 16 `cartoon_look_warning`**).

### Lesson 9 — Honest Multi-Engine Routing (When to Switch Out of Draw.io)
Use **Draw.io v15** whenever co-authors/advisors require GUI drag-editing alongside 100% pure-vector PDFs; route to **D2 `--layout=tala`** (MPL-2.0) for dense `12–30+` node graphs, **HTML/CSS Grid + SVG → PDF** for code-maintained dense grids/tables, **Typst + CeTZ/Fletcher** (or TikZ) for math/formal trees, and **`exp_plot_toolkit.py`** for all quantitative charts ([icon-sources-and-tool-comparison.md](./icon-sources-and-tool-comparison.md)).

### Lesson 10 — Single-Story Cognitive Budget, 4-Tier Printed Typography & Text-Driven Box Sizing (Laws 16–17, v15)
Direct PyMuPDF composition forensics across **`N = 30` accepted OSDI '25/'26 + ICDE figures** ([top-venue-composition-and-typography-study.md](./top-venue-composition-and-typography-study.md)) resolves information overload and text-border scraping simultaneously:
- **Single-Story Scope & Zero §6 Eval Contamination (Law 16)**: Accepted figures carry **`54` words med** (`65` in 2-col arch, `5.9 w/in²`), **`2–5` primary boxes**, **`0%` `>= 3`-line cards**, and **`0` eval hits (`29/30 = 96.7%` have `< 2` eval hits)**. Keep §3–§5 design figures strictly focused on *HOW* (structural invariants only; move `GB/s`, `QPS`, `NIAH`, `ΔPPL`, `vs cuBLAS` to §6 plots/tables), and keep overall foreground in the **Goldilocks breathing band `0.42–0.76`** (open `18–28 px` inter-zone corridors!).
- **Fine-Grained Per-Component Text Budget & Text-Driven Sizing (Law 17)**: Always size boxes bottom-up via **`recommended_box_size(...)`** & **`estimate_text_box_fit(...)`** — primary cards (`1–2` lines, `2–5` words, `<= 22` chars/line) target **`h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10 px, v_pad >= 7 px`** (`>= 38–42 px` tall for 2-line cards at `12/11 px`); micro-slots (`1` line, `1–2` words) target **`h_fill <= 0.78, v_fill <= 0.75, h_pad >= 6 px, v_pad >= 4 px`**.

---

## 2. Empirical Container-to-Text Proportions & v15 4-Tier Printed-Scale Typography Laws

Direct PyMuPDF measurement of **`n = 577` leaf text containers** across **21 published SIGMOD & VLDB PDFs** reveals the exact proportional laws that separate crisp, effortless published diagrams (`FastLanes`, `RetroInfer`, `BtrBlocks`, `PQCache`, `Starling`, `GTS`, `GPUJoins`) from amateur "big empty box + tiny unreadable text" drafts:

### Empirical Benchmark Summary (`n = 577` Published SIGMOD/VLDB Leaf Containers)
| Container Category | Final Printed Font (`pt`) | Ratio to Body (`9–10 pt`) | Width Fill (`text_w / box_w`) | Height Fill (`text_h / box_h`) | Horizontal Pad (`em`) | Vertical Pad (`em`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **All Published Leaf Boxes (`n=577`)** | **`6.01 pt`** `[5.38–7.06]` | **`66%`** | **`70.8%`** `[51–88%]` | **`67.3%`** `[46–83%]` | **`0.78 em`** | **`0.40 em`** |
| **1-Line Leaf Boxes (`n=357`)** | **`6.67 pt`** `[5.72–7.31]` | **`70%`** | **`60.6%`** `[42–82%]` | **`55.7%`** `[41–73%]` | **`0.85 em`** | **`0.51 em`** |
| **2-Line Leaf Boxes (`n=125`)** | **`5.78 pt`** `[5.34–6.29]` | **`59%`** | **`81.9%`** `[70–95%]` | **`86.0%`** `[67–100%]` | **`0.54 em`** | **`0.19 em`** |
| **3+ Line Leaf Boxes (`n=95`)** | **`5.34 pt`** `[5.08–5.93]` | **`55%`** | **`86.8%`** `[76–94%]` | **`87.0%`** `[80–95%]` | **`0.70 em`** | **`0.43 em`** |
| **Canonical Top Exemplars** (`FastLanes`, `RetroInfer`, `BtrBlocks`) | **`6.87–7.06 pt`** | **`76–78%`** | **`52–58%`** | **`63–79%`** | **`0.80–1.03 em`** | **`0.30–0.37 em`** |

### The Exact Printed-Scale Typography Formula (Never Ship `3.8 pt` Text Again!)
When a Draw.io canvas of width $W_{\mathrm{px}}$ is tightly cropped and scaled by LaTeX to a printed slot width $W_{\mathrm{slot}}$ (in `pt`):
$$\text{font}_{\text{printed}}\;(\text{pt}) \;=\; \text{font}_{\text{drawio}}\;(\text{px}) \;\times\; \frac{W_{\text{slot}}\;(\text{pt})}{W_{\text{px}}\;(\text{px})}$$
- **Common Failure Mode**: Designing a `940–960 px` spanning canvas with `8.0–8.6 px` fonts prints at only **`3.8–4.3 pt`** (`42–48%` of 9pt `sigconf` body) and leaves `55–75%` of every leaf box as empty whitespace!
- **v15 4-Tier Printed Typography Table** (use upgraded `recommend_typography(canvas_w, slot)` + `recommended_box_size(...)` in `drawio_toolkit.py`; keeps spread **`T1 − T4 = 2.0 pt`** [`>= 1.2 pt`], `<= 4` discrete tiers, and **`>= 5.5 pt`** legibility floor):

| Target LaTeX Slot (`W_slot`) | Recommended Canvas (`px`) | Scale Factor | Tier 1 Header (`7.8 pt`) | Tier 2 Module (`7.0 pt`) | Tier 3 Sub/Cell (`6.3 pt`) | Tier 4 Edge/Ruler (`5.8 pt`) | Bottom Subcaption (`6.8 pt`) | Printed Range (`pt`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2-Col Spanning (`7.0 in = 504 pt`)** | **`880 × 280–360`** | `0.573×` | **`13.5 px`** | **`12.0 px`** | **`11.0 px`** | **`10.0 px`** | **`12.0 px`** | **`5.8–7.8 pt`** |
| **2-Col Spanning (`sigconf`/`vldb`, `485 pt`)** | **`880 × 280–360`** | `0.551×` | **`14.0 px`** | **`12.5 px`** | **`11.5 px`** | **`10.5 px`** | **`12.5 px`** | **`5.8–7.8 pt`** |
| **2-Col Wide (`7.0 in = 504 pt`)** | **`960 × 300–380`** | `0.525×` | **`15.0 px`** | **`13.5 px`** | **`12.0 px`** | **`11.0 px`** | **`13.0 px`** | **`5.8–7.8 pt`** |
| **1-Col Focused (`3.33 in = 240 pt`)** | **`440 × 190–290`** | `0.545×` | **`14.5 px`** | **`13.0 px`** | **`11.5 px`** | **`10.5 px`** | **`12.5 px`** | **`5.8–7.8 pt`** |

### Four Breathing-Margin & Typography Laws (Enforced by Gate 17 `text_crowding_warning`!)
1. **Text-Driven Breathing Cushion (`h_fill <= 0.72`, `v_fill <= 0.70`)**: Never shrink a 2-line primary card to `27 px` or cram labels into a pre-fixed grid! Size every leaf box via `recommended_box_size()` (`>= 38–42 px` tall for 2-line cards at `12/11 px`; `h_pad >= 10 px`, `v_pad >= 7 px`; compact 1-line micro-slots `h_pad >= 6 px`, `v_pad >= 4 px`). Gate 17 flags severe scraping (`h_fill > 0.92`, `v_fill_wrap > 0.88`, `v_pad < 1.2 px`, `h_pad < 2.0 px`) or `> 15%` warned leaf cells.
2. **Clear 4-Tier Hierarchy (`T1 − T4 >= 1.2 pt`, `<= 4` Tiers)**: Differentiate Zone Header (`7.8 pt`) → Primary Module (`7.0 pt`) → Subtitle/Cell (`6.3 pt`) → Edge/Ruler (`5.8 pt`); never flatten all text into a `0.4 pt` band or proliferate `> 5` arbitrary font sizes.
3. **Proportional Icons & Borders**: Deduct embedded side-by-side icon width before computing `h_fill` (`estimate_text_box_fit(..., icon_w=...)`); size stacked/card icons at `20–26 px` and borderless `icon_tile` glyphs at `26–38 px`.
4. **Hard Printed Legibility Floor (`>= 5.5 pt`)**: Keep all body/edge text `>= 5.8 pt` printed (so HTML `<sub>`/`<sup>` stay cleanly `>= 5.0 pt`).

- Font stack: `'Helvetica Neue', Helvetica, Arial, sans-serif` (and `'Menlo', 'Consolas', 'Courier New', monospace` for `add_code_snippet`).
- Avoid giant blank margins (`>= 75%` bounding-box fill).

---

## 2B. Empirical Text-Budget, Information-Triage & Visual Focus Laws

Direct PyMuPDF measurement across **18 published SIGMOD & VLDB architecture/explanatory figures (`n = 186` leaf boxes)** reveals why published top-conference diagrams feel effortlessly scannable while typical drafts feel like overcrowded posters:

| Text-Density Metric | Published SIGMOD/VLDB Arch Figs (`n = 186` boxes) | Overloaded Draft Anti-Pattern | **Hard Standard** |
| :--- | :---: | :---: | :--- |
| **Words per leaf box** | **`3.0 words`** `[IQR 1–4, P90 = 9]` | `8–16 words` (max `30–46`!) | **Target `2–6 words`** (`<= 12` hard gate: `verbose_box_warning`) |
| **Lines per leaf box** | **`1.0` median** (`56.5%` 1-line, `22.0%` 2-line) | `3–5` lines in every card | **`1–2` lines** for `>= 80%` of boxes (`<= 3` hard gate) |
| **Total words per figure** | **`71 words`** `[IQR 49–84]` (`LeCo Fig.3 = 27`, `ex4 = 36`, `ex3 = 50`, `ex5 = 75`) | `245–360 words` | **Target `35–120 words`** (`<= 175` hard gate: `text_overload_warning`) |
| **Code snippet lines (`add_code_snippet`)** | **`4–8 lines`** (`ClickHouse Fig. 8`, `PolarDB-IMCI Fig. 3`, `ex5(b) = 4 lines`) | `15–25`-line source file dump | **`<= 10` lines** hard gate (`code_snippet_overload_warning`) |
| **Boxes with bullet lists (`•`)** | **`1.6%`** (virtually zero!) | `15%–30%` of cards | **`0%`** (`bullet_list_warning`: NEVER put bullet lists in arch boxes!) |
| **Boxes with micro-eval metrics** | **`1.1%`** (`ms`, `μs`, `%`, `×`, `dB`, `KL=...`) | `30%–50%` of cards | **Keep architectural invariants only** (`384B`, `25ns` port spec, `B=32`); move benchmark latencies & speedups to Eval plots / Caption! |

### What Belongs Where? (The 3-Layer Triage Matrix)
| Information Type | In Figure? | Where It Belongs |
| :--- | :---: | :--- |
| **Module / Stage Name + `(§N)` Anchor** (`CertiRouter (§4)`, `AQE`, `Radix Reuse (§4)`) | **YES** (2–4 words, bold) | Tile/card title, bridge banner, or code leader annotation |
| **Core Mechanism / Wire Primitive** (`Size (28b)`, `RevPtr (48b)`, `4ns Port`) | **YES** (2–4 words, 1 line) | Memory strip, slot rail, dimension bar, or card subtitle |
| **1 Concrete Worked Example** (`A_d, B_d`, `C_p1`, `V0→P2`, `SELECT reg, AI_SUM(doc)`) | **YES** (`Sarathi-Serve`/`FastLanes`/`ClickHouse` gold standard!) | Inside `add_timeline_lanes` / `add_slot_rail` / `add_code_snippet` / `add_struct_table` |
| **Ordered Dataflow & Inline Token Labels** (`❶ → ❷ → ❸`, `(I)–(III)`, `*handles*`) | **YES** | Sequence arrows, block arrows, phase strip, curved labeled edges & `add_callout_label` |
| **Multi-bullet feature specs (`• A: ... • B: ...`)** | **NO!** | Move to Section body prose |
| **Benchmark timings & deltas (`11.9μs`, `227ms`, `−55.4%`, `2.89×`)** | **NO!** | Move to Evaluation Figures/Tables or 1-sentence Caption takeaway |
| **Repeated theorem sub-clause labels (`Thm. 1(1)`, `Thm. 1(2–3)`)** | **NO!** | Put once in bottom subcaption `(a) ... (Thm. 1)` |

### Visual Focal Hierarchy ("Neutral Background + 1–2 Highlighted Contributions")
- **Do NOT rainbow-tint all 8 boxes equally!** Keep standard/inherited infrastructure (Host DRAM, Legacy Row Store, Cold Parquet, Baseline Panel) in **pure white (`#FFFFFF`) or soft neutral wash (`#F5F6F8`)** with hairline `0.85 px` `#1F2937` charcoal ink strokes.
- Reserve **restrained low-saturation semantic fills (`pri_lt`/`acc_lt`, `C <= 0.18`) + crisp `0.85–1.0 px` dark ink strokes + concise typographic status tags (`Hit`, `Stalled`, `Hot` — zero cute Unicode `✓/✗/★`)** exclusively for your **1–2 novel contributions** (`v14_borderless_showcase.png`, `Zeno Fig. 3`). Readers immediately spot what is *new* in `< 1 second` without triggering a cartoon SaaS look!

---

## 3. Technical Gotchas (Draw.io XML + 0-Raster Chrome PDF)

1. **Draw.io SVG URI Semicolon Bug**: Always write `image=data:image/svg+xml,<base64>` (comma directly before base64 — NEVER `;base64;`).
2. **Strictly `0` Raster `/Image` XObjects**: Never use `<pattern>`, `shadow=1`, CSS `box-shadow`, or SVG `<filter>`. Always use `<clipPath>` + diagonal `<line>` strokes for hatches and assert `fitz_images == 0` AND `raw /Subtype /Image == 0`.
3. **Inline SVG ID Namespacing**: Prefix every `id="..."` and `url(#...)` inside embedded SVGs with `f"{cid}_{id}"`.
4. **Tight Single-Page Cropping**: Crop to the union bounding box (+ `4–6 px` pad), set `@page { size: Wpx Hpx; margin: 0; }`, and pass `--no-pdf-header-footer`.

---

## 4. Laws 18–20: The v17 `信·达·雅` Scientific Visualization Pillars

Extending Laws 1–17 across AI mechanisms, cognitive neuroscience, statistical/manifold diagnostics, oral talks, mobile scholarly communication, and perceptual color science ([xin-da-ya-methodology-and-ai-archetypes.md](./xin-da-ya-methodology-and-ai-archetypes.md)):

### Law 18 (`信` — Statistical, Mechanistic & Projection Faithfulness)
1. **Unmask Distributions Behind Summary Bars (*Weissgerber et al., PLOS Biology 2015*)**: Identical `Mean ± SE` bar charts regularly conceal symmetric vs. outlier-driven, bimodal, or unequal-$n$ distributions (Fig. 1) and mask inconsistent individual task/subject directions in paired designs (Fig. 2). For small-to-moderate $n$ or heterogeneous tasks, replace naked mean bars with raw jittered dots + half-violin / box summaries (`plot_raincloud_or_dot_box`) and paired trajectory slopegraphs (`plot_paired_slopegraph`).
2. **Multi-Perplexity & Density Honesty in Embedding Projections (*Wattenberg et al., Distill 2016*)**: Never over-interpret single-run t-SNE cluster diameters or inter-cluster gaps as metric ground truth. Report multiple perplexities / training checkpoints side-by-side with smooth KDE iso-contours and explicit metric badges (`plot_embedding_manifold_grid`).
3. **Separate Phenomenon, Internal Mechanism & Causal Intervention (*NeuroCogMap Fig. 3*)**: Do not conflate behavioral output errors with mechanistic proof. Structure interpretability evidence into distinct, labeled sub-panels separating *(i)* behavioral phenomenon, *(ii)* internal representation / linear probe readout, and *(iii)* causal activation intervention (`do(h)` clamping / steering trajectories).

### Law 19 (`达` — Medium-Adaptive Expressiveness & Spatialized AI Mechanism Geometry)
1. **Encode Math & Tensor Semantics Directly Into Geometry (`U11–U15`)**:
   - **Minimalist Math Junctions (`U11`, *ResNet Fig. 2, Transformer Figs. 1–2*)**: Express residual and gating equations (`F(x) + x`) directly via `add_math_op_node("+"|"⊕"|"×"|"Norm")` and obstacle-clearing `add_skip_arc(...)` rather than prose explanations inside boxes.
   - **Spatialized Tensor Dimensions (`U12`, *U-Net Fig. 1*)**: Map spatial resolution to bar height `h` and channel depth to bar width `w` using 3D isometric `add_tensor_volume_bar(...)` so contraction, bottleneck expansion, and horizontal copy-and-crop skip pathways read instantaneously without reading equations.
   - **Stage-Numbered Pretrain-to-Transfer & Optimization-to-Evidence Flows (`U13–U15`, *CLIP Fig. 1, NeurIPS Oral MoE Fig. 1, Grad-CAM Fig. 1, NeuroCogMap Figs. 1 & 5*)**: Pair concrete input prompts/tokens and structural schematics (`add_contrastive_matrix_grid`, `add_moe_routing_fan`, `add_colorbar_legend`) with unified multi-panel pure-vector composites (`compose_hybrid_vector_figure`).
2. **Redesign for the Viewing Medium — Never Paste a Dense Paper Figure Onto a Slide or Mobile Card (*Rougier et al., PLOS Comp Biol 2014 Fig. 3 & Fig. 6*)**:
   - Use `recommend_typography(canvas_w, slot, medium="paper"|"talk"|"poster"|"social_mobile")` in `drawio_toolkit.py` and `get_medium_profile(medium)` / `apply_medium_style(...)` in `palette_themes.py` & `exp_plot_toolkit.py`:
     - `"paper"`: `1.00×` font/stroke baseline (`5.8–7.8 pt` printed), high self-paced density.
     - `"social_mobile"`: `1.38×` font scale (`>= 9.5 pt` effective, `<= 18` words/panel), legible on a `390 px` mobile feed without pinch-zooming (`audit_mobile_and_talk_readability`).
     - `"talk"`: `1.45×` font/stroke scale (`>= 10.0 pt`, `<= 16` words/panel, direct curve labels, progressive 1-takeaway reveal).
     - `"poster"`: `1.72×` font scale (`>= 12.0 pt`, walk-by legibility at `1.5–2.0 m`).
   - Always scale scatter/bubble markers strictly by **area** (`encode_bubble_area`), never radius (*Rougier Fig. 6*).

### Law 20 (`雅` — Perceptually Uniform & CVD/Grayscale-Verified Scientific Color)
1. **Ban Rainbow / Jet Colormaps (*Crameri et al., Nature Comms 2020*)**: Non-uniform luminance gradients in `jet`/`rainbow` invent false visual boundaries where data are smooth, hide true gradients in flat green/cyan spans, and collapse under color-vision deficiency (CVD) and grayscale printing.
2. **Follow the `s-ink.org` Data-to-Colormap Decision Tree (`recommend_colormap`)**:
   - **Ordered Sequential (no zero pivot)** → `batlow` (universal scientific default), `lipari`, `navia`, `lajolla`, `oslo` (strictly monotonic CIE $L^*$).
   - **Zero-Centered Diverging ($\Delta = 0$ pivot)** → `vik`, `roma`, `broc`, `berlin` (symmetric V/Λ luminance around neutral midpoint).
   - **Cyclic / Phase ($0^\circ \equiv 360^\circ$)** → `romao`.
   - **Discrete Categorical** → `<= 2` hues for `figure_genre="systems_arch"` (`get_figure_palette`), up to `<= 4` verified semantic CVD-safe hues (`okabe_ito` / `brewer_qual_calm` / active Morandi theme) for `figure_genre in ("ai_mechanism", "cognitive_composite", "talk_slide")`.
3. **Programmatic CVD & Luminance Verification**: Validate every quantitative colormap and multi-hue palette with `audit_colormap_cvd_and_luminance(...)` and `simulate_cvd_hex(..., deficiency="deuteranopia"|"protanopia"|"tritanopia"|"grayscale")` so every distinction survives both colorblindness and black-and-white printing.

---

## 5. Laws 23–24 (v19): Strict Connector Routing Hierarchy & Universal Compiled-PDF Zero-Overlap Proof

### Law 23 — Strict Straight / 90° Manhattan Orthogonal / Single Uniform-Curvature Connector Standard
1. **Priority 1 — Pure Straight Axis-Aligned Line (`dy == 0` or `dx == 0`)**:
   - `DrawioBuilder.add_orthogonal_edge(src_id, dst_id, label="", *, orientation="auto", channel_pos=None, ...)` checks whether `src_id` and `dst_id` share an unobstructed vertical coordinate band (`overlap_y >= 8 px`, horizontal flow) or horizontal coordinate band (`overlap_x >= 8 px`, vertical flow). When clear, it solves exact `_shape_anchor` port coordinates on both shapes (including trapezoids, parallelograms, and stacked modules) so the connector is **100% pure horizontal or pure vertical (`0.00 px` slant)**.
2. **Priority 2 — Strict 90° Manhattan Polyline (`|dx| == 0` or `|dy| == 0` on every segment)**:
   - Otherwise `add_orthogonal_edge` (and `orthogonal=True` / `orthogonalEdgeStyle` in `compute_edge_polyline`) synthesizes an obstacle-clearing 90° Z-, L-, or U-polyline (`orientation="auto"|"horizontal"|"vertical"|"hv"|"vh"|"u_top"|"u_bottom"|"u_left"|"u_right"`, optional `channel_pos`) and places `label` with an opaque `label_bg="#FFFFFF"` halo on the longest straight segment clear of corners and borders.
3. **Priority 3 — Fallback Single Uniform-Curvature Curve (`0` Inflections)**:
   - When an arc is semantically essential (e.g., FSM loop, residual skip), `DrawioBuilder.add_uniform_arc_edge(src_id, dst_id, label="", *, curvature=0.22, side="auto", ...)` (and `curved=True` with 1 control waypoint) emits a single circular arc (`SVG A R R ...`) or single symmetric quadratic Bezier (`Q`) with strictly constant signed-curvature sign across `[0, 1]` and places `label` cleanly outside the apex.

### Law 24 — Universal Zero-Overlap Proof Across Draw.io + Matplotlib Compiled PDFs
1. **Compiled-PDF Z-Ordered Vector & Glyph Auditor (`audit_pdf_zero_overlap`)**:
   - `python3 scripts/exp_plot_toolkit.py --audit-overlap <pdf_paths...>` uses PyMuPDF `page.get_texttrace()` tight character bboxes + `page.get_drawings(extended=True)` z-ordered vector paths and PDF clip-scissor stacks (`type="clip"`), honoring opaque white background halos (`stroke.seqno < halo.seqno <= text.seqno`) while catching `text_text_overlaps` (`> tol_pt`), `text_stroke_overlaps` (un-occluded curves, bars, spines, ticks, arrow shafts, lifelines, or dashed reference lines slicing through glyph cores), and `clipped_elements` (touching/exceeding page cropbox).
2. **Deterministic Zero-Overlap Matplotlib Label Solver (`place_non_overlapping_labels`)**:
   - `place_non_overlapping_labels(ax, points_xy, labels, *, obstacles_xy=None, fontsize=7.0, leader_lw=0.65, colors=...)` solves label placement in rendered Axes-point (`pt`) coordinates (safe on linear, `semilogx`, `semilogy`, and `loglog` axes!), automatically avoiding all `ax` curves, markers, patches, existing texts, and spines with opaque `#FFFFFF` `clean_mask` halos and pure-straight or 90° Manhattan elbow leader lines.
