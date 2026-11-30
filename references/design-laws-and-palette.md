# Top-Conference Visual Design Laws, Prose-to-Figure Mechanism Primitives, Anti-Box-itis Grammar, Unified 6-Theme × 12-Family Palette, Dual-Scale Iconography, Container-to-Text Proportions & Text Budgets (v11)

Empirically calibrated against three complementary published-paper datasets:
1. **30 landmark 2020–2025 systems papers (`systems-corpus-30`)** across `10` top venues (`8` OSDI, `4` NSDI, `4` SIGMOD, `3` ASPLOS, `3` SOSP, `3` VLDB, `2` FAST, `1` ISCA, `1` NeurIPS, `1` SIGCOMM; **`419` total figures**, **`213` non-evaluation design figures**, **`202` matched to citing main-body prose**, **`118` explanatory figures visually audited across `30/30` papers** — `DistServe`, `Sarathi-Serve`, `AlpaServe`, `SGLang`, `Mooncake`, `Splitwise`, `ServerlessLLM`, `MegaScale`, `LoongServe`, `CacheGen`, `Alpa`, `SkyPilot`, `Orca`, `SpotServe`, `vAttention`, `ClickHouse`, `FastLanes`, `LeCo`, `TiDB`, `PolarDB-IMCI`, `CacheLib`, `Kangaroo`, `Tectonic`, `Pond`, `Midas`, `Caladan`, `Demikernel`, `Firecracker`, `PDX`, `Starling`) for the **v11 Prose-to-Figure Playbook (`U1–U10`) and `15` new + `2` upgraded mechanism primitives** (modeled in [../examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png) and [../examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png)).
2. **21 published 2023–2026 database & systems papers** (`FastLanes`, `RetroInfer`, `PDX`, `LeCo`, `Starling`, `RaBitQ`, `GaussDB-Vector`, `BtrBlocks`, `ALP`, `λ-Tune`, `GTS`, `Galois`, `GPUJoins`, `PQCache`, `DFLOP`, plus 6 SIGMOD E&A papers; **`n = 577` measured vector leaf containers**, `18` arch figures, `61` eval plots) via direct PyMuPDF bounding-box, text-span, and RGB/HSV sampling.
3. **12 published systems/DB/AI-infra architecture diagrams + industrial-track blueprints** (`VLDB'21 Fangorn`, `VLDB'24 ByteDance Spark`, `SIGMOD'22 Photon`, `VLDB'25 Flink 2.0`, `ICDE'24 Xorbits`, `VLDB'25 Xoscar`, `arXiv'25 Ray Data`, `NeurIPS'25 Data-Juicer 2.0`, `OSDI'18 Ray`, `SOSP'23 vLLM`, modeled in [../examples/ex3_multimodal_platform_arch.png](../examples/ex3_multimodal_platform_arch.png)) for the **Anti-Box-itis visual grammar & `box_monotony_warning` gate**.

---

## 1. Seven Core Lessons From Real Top-Conference Figures (v11)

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

### Lesson 4 — Breaking "Box-itis": Pictorial Overviews + v11 Native Mechanism Primitives (`58` `add_*` Methods)

#### Part A: Eliminating the 6 "Box-itis" Anti-Patterns in Architecture Overviews (modeled in [ex3](../examples/ex3_multimodal_platform_arch.png))
1. **Uniform `add_icon_card` Grid Monotony ("Excel-of-Cards")**: Replace uniform card grids with **borderless pictorial tiles** (`add_icon_tile`) inside open split stages (`add_split_stage`). Cap `add_icon_card <= 50%` of actors (compute/optimizer engines only).
2. **Spidery `18–20 px` Wireframe Icons & Wrong Metaphors**: Use the **`111` dual-scale `1.6–1.9 px` contour icons** (`scripts/icon_library.py`) at **`28–44 px` unboxed** with exact domain pictograms.
3. **Flat Thin-Line Edges Everywhere**: Enforce a **3-tier connector hierarchy**: macro stage hops → bold `add_block_arrow(...)`; primary dataflow → solid `add_edge(...)`; metadata/stats/feedback/backpressure arcs → smooth Bezier `add_edge(..., curved=True, dashed=True, edge_label="...")`.
4. **Plain Rectangles for Queues, Replicated Workers & Mediators**: Replicated workers (`×N`) → `add_stacked_container(...)` + `add_ellipsis(...)`; bounded queues → `add_slot_queue(...)` + `add_callout_label(...)`; cross-tier mediators → `add_bridge_banner(...)`.
5. **Heavy `add_titled_group` Header-Banner Fatigue**: Default architecture stages to open headerless `add_split_stage(...)` / `add_stacked_container(...)`; reserve `add_titled_group(...)` for explicit swimlanes or paired `(a)/(b)` contrasts.
6. **Missing Native Cloud, Multi-Doc & Chevron Idioms**: Use native `add_cloud(...)`, `add_multi_doc(...)`, `add_chevron_flow(...)`, `add_cylinder(...)` (storage ONLY), and `add_cube(...)` (3D tensors ONLY).

#### Part B: v11 Explanatory Mechanism Primitives (`15` New + `2` Upgraded in `scripts/drawio_toolkit.py`)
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

#### Automated v12 **13-Gate** Academic Quality Auditor (`audit_academic_quality`)
`audit_academic_quality()` enforces all **13 warning gates** (`== False` required on every figure):
1. `vivid_color_warning` (fills `HSV sat > 0.35`, strokes `> 0.72`)
2. **`hue_clutter_warning` (NEW in v12)**: flags any Draw.io diagram using **`>= 3` distinct perceptual hue sectors** (`red_coral`, `amber_gold`, `green_teal`, `blue_cyan`, `indigo_violet`, `plum_magenta`) across vertices, edges, inline text, data miniatures, and dominant icon hues — structurally banning red+yellow+blue+green rainbows!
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

- **Verified Showcase Benchmarks (`12/12` gates PASS, `0` rasters)**:
  - `ex1_llm_serving_arch`: `box_like=43%`, `rich=8`, `6` kinds, `89` words → PASS
  - `ex2_query_format_pipeline`: `box_like=40%`, `rich=8`, `5` kinds, `99` words → PASS
  - `ex3_multimodal_platform_arch`: `box_like=47%`, `rich=17`, `8` kinds, `50` words → PASS
  - **`ex4_protocol_and_memory_map`**: `box_like=0%`, `rich=10`, `5` kinds, `36` words, `v11_mech=4` → PASS
  - **`ex5_timeline_and_code_dag`**: `box_like=0%`, `rich=13`, `7` kinds, `75` words, `v11_mech=6` → PASS

---

### Lesson 5 — Authentic Enclosing Structures, Domain Data Visuals & Controlled Nesting (No Forced Polygon Circus!)
**Do NOT replace plain modules with arbitrary hexagons, diamonds, slanted parallelograms, or tilted trapezoids!** Combine the v10/v11 stage, pictorial, and mechanism primitives above with authentic enclosing structures and **real domain data visuals**:

| Structural Need | Authentic Top-Conference Form | `drawio_toolkit.py` Primitive | Real-Paper Precedent |
| :--- | :--- | :--- | :--- |
| **Open Stage / Replicated Worker Container** | Open rounded envelope with dashed split (`add_split_stage`) or 3-layer offset worker frame (`add_stacked_container`) | `add_split_stage(...)`, `add_stacked_container(...)` | `Photon Fig. 1`, `Fangorn Fig. 3`, `DistServe Fig. 6`, `ex3` |
| **Explicit Swimlane / Paired `(a)/(b)` Subsystem (`depth = 1–2`)** | Clean white or soft-stone container with a **muted header bar** (reserve for explicit swimlanes or contrasts to avoid banner fatigue!) | `add_titled_group(...)`, `add_contrast_pair(...)` | `HiState Fig 4`, `SplitZip Fig 1`, `ex4`, `ex5` |
| **VM / Node / Hardware / Phase Perimeter** | **Thin dashed rounded perimeter** (`1.0 px`, `#9AA3AE`, `stroke-dasharray`) grouping co-located hardware or pipeline stages | `add_dashed_group(...)` | `PolarKV Fig 4`, `Firecracker Fig. 1`, `ex5(b)` |
| **Soft Background Region** | **Borderless ultra-light tint wash** (`#EEF3F8`, `#EFF5F0`, `#F7F7F5`) without heavy frames | `add_zone(...)` | `PolarKV Fig 4`, `DeepSeek-V3 Fig 1` |
| **Hardware Tier Label (`GPU`, `CPU`, `SSD`)** | **Borderless Left Rail** (icon + bold label + subtle vertical accent rule) | `add_hardware_rail(...)` | `HiState Fig 4`, `RetroInfer Fig 5` |
| **Span / Field / Objective Grouping (4 Directions)** | **Curly Brace** (`up`/`down`/`left`/`right` + optional `label`) spanning contiguous segments, lanes, or optimization goals | `add_curly_brace(...)` | `FastLanes Fig 7`, `Mooncake Fig. 1`, `Sarathi-Serve Fig. 7`, `ex5(a)` |
| **Descriptors / Metadata / Escape / Index Tables** | **Actual Multi-Row Struct / Key-Value Table** (header row + clean hairline rows!) | `add_struct_table(...)` | `RetroInfer Fig 9`, `Starling Fig 2`, `SplitZip Fig 1` |
| **Byte Formats / Bitfields / Buffer Tapes** | **Flush Contiguous Cell Strip** (touching segments + optional `pointers`, `top_pins`, `tag_colors`, `wavy_end`) | `add_memory_strip(...)` | `FastLanes Figs. 6–7`, `Midas Fig. 5`, `PolarDB-IMCI Fig. 7`, `ex4(b)` |
| **Warp Lanes / Quantization / Sparsity / Masks** | **2D Shaded Matrix / Tile Grid** (clean rows × cols showing exact access/pruning pattern) | `add_matrix_grid(...)` | `PDX Figs 3–4`, `IBP Fig 1`, `RaBitQ Fig 2` |
| **Trees / Graphs / Clusters / Operator DAGs / FSMs** | **Native Editable Tree/DAG/FSM** (`add_tree_dag`, `add_state_machine`) or compact thumbnail (`add_graph_mini`) | `add_tree_dag`, `add_state_machine`, `add_graph_mini` | `SGLang Figs 3–4`, `ClickHouse Fig 8`, `Firecracker Fig 4`, `ex5(b)` |
| **Physical Storage Disk / NVMe / 3D Tensor / Funnel** | `add_cylinder` (persistent storage ONLY), `add_cube` (3D tensors ONLY), `add_trapezoid` (volume shrinking/expanding ONLY) | `add_cylinder`, `add_cube`, `add_trapezoid` | `PolarKV Fig 4`, `SplitZip Fig 1`, `DeepSeek-V3 Fig 1` |
| **Lightweight Tags / States / Inline Math** | **Subtle Pill (`add_pill`)**, **Operator Circle (`add_operator_node`: `⊕`/`⊗`/`∩`)**, **Left-Accent Callout (`add_accent_callout`)**, **Verdict Badge (`add_status_badge`)** | `add_pill`, `add_operator_node`, `add_accent_callout`, `add_status_badge` | `RetroInfer`, `SplitZip`, `Starling`, `ex4`, `ex5` |

#### Nesting Guidelines (When Nesting Helps vs. Hurts)
- **Good Nesting (`depth = 1–2`)**: An `add_split_stage`, `add_stacked_container`, `add_contrast_pair`, or `add_titled_group`/`add_dashed_group` cleanly enclosing **borderless pictorial tiles or concrete inner mechanism visuals** (a timeline lane, slot rail, sequence diagram, code snippet, memory strip, or struct table with `6–10 px` inner margins).
- **Bad Nesting (`depth >= 3` SaaS card-soup)**: Wrapping every single inner module in a drop-shadowed padded white card with 30 px empty air and decorative rounded metric pills inside it.

---

### Lesson 6 — Dual-Scale Morandi Duotone Iconography (`111` Icons Across `9` Categories — v11)
Plain text-only rectangles slow down architectural scanning, while tiny `18 px` grey-well icons everywhere create monotonous "Excel-of-Cards" grids. Follow the **v11 Dual-Scale Duotone Iconography System** (`scripts/icon_library.py`, full `111`-icon directory across `9` categories in [icon-catalog.md](./icon-catalog.md) and visual gallery in [../examples/icon_gallery.png](../examples/icon_gallery.png)):

| Icon Role | Primitive | Recommended Size | Visual Rule |
| :--- | :--- | :--- | :--- |
| **Borderless Pictorial Tile (Default for Data/Storage/Catalog)** | `add_icon_tile(..., icon="cloud_upload", fill="none", stroke="none")` | **`28–44 px`** | Zero box chrome; stands cleanly inside an open `add_split_stage` with crisp 1–2 line label above or below. |
| **Multi-Icon Modality Strip** | `add_icon_tile(..., icons=[("audio_note","blue"), ("image_frame","amber"), ("video_cam","coral")])` | **`24–28 px`** | Groups heterogeneous multimodal icons in one clean strip with zero per-icon sub-boxes. |
| **Tinted Portrait Container Slot** | `add_icon_tile(..., icon="container_cube", fill=P["teal_lt"], stroke=P["teal_dk"])` | **`30–36 px`** | Soft vertical tint for CPU/GPU container pods or MicroVMs inside `add_stacked_container`; **NO inner grey icon-well**. |
| **Borderless External Actor / Sink** | `add_actor_node(..., icon="query_sql", icon_accent="blue")` | **`26–30 px`** | No box border around external queries, users, CDC streams, or cloud buckets (`PolarKV`/`Narwhal` style). |
| **Hardware Tier Left Rail** | `add_hardware_rail(..., icon="gpu_cluster")` | **`24–28 px`** | Anchors GPU / Host DRAM / NVMe horizontal swimlanes with a thin vertical accent bar. |
| **Compact Module / Sequence Actor / Callout** | `add_icon_card`, `add_accent_callout`, `add_sequence_diagram(actors=...)` | **`16–22 px`** | Crisp inline duotone icons inside compute cards (**cap `add_icon_card <= 50%` of actors**), certified callouts, and RPC lifelines (`ex4(a)`). |
| **Subsystem Header Badge** | `add_titled_group(..., title_align="left", icon="page_table")` | **`14–16 px`** | Sits cleanly inside the muted header band on the left of the title; zero extra box height. |

- **Dual-Scale Duotone Cohesion (v11)**: All **`111` icons** (`89` v10 + `22` corpus-mined systems/DB/OS/AI icons) use a 32×32 pixel-aligned viewBox, bold `1.6–1.9 px` charcoal outlines (`#2D3139`), and structured Morandi `MID`/`LN`/`BAR` duotone fills (`0` `<image>`, `0` `<pattern>`, `0` `<filter>`, `0` `<text>`) themeable across **all 12 color families** and synced atomically with `set_paper_theme(...)` across all **6 whole-paper themes** (`7,992` pure-vector SVGs verified).
- **Anti-Clutter & Metaphor Discipline**: Never stack detached micro-icons *above* boxes, and never substitute wrong metaphors (`lsm_tree` vs `btree_index`, `radix_tree`, `bloom_filter`, `page_table`, `simd_lanes`, `cxl_switch`, `nvlink_fabric`, `microvm_sandbox`, `os_kernel`, `evict_trash`, `live_migrate`, `fsm_automaton`, `token_seq`).

---

## 2. Empirical Container-to-Text Proportions & Printed-Scale Typography Laws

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
- **Calibration Rule** (use `recommend_typography(canvas_w, slot)` & `fit_box_height(...)` in `drawio_toolkit.py`):

| Target LaTeX Slot (`W_slot`) | Recommended Canvas (`px`) | Scale Factor | Header Band (`px` / `h`) | Card Title (`px`) | Body / Cell (`px`) | Micro Floor (`px`) | Bottom Subcaption (`px`) | Printed Result (`pt`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **2-Col Spanning (`sigconf`/`vldb`, `485 pt`) — Compact** | **`820–860 × 270–340`** | `0.56–0.59×` | `11.4–12.0` (`h=24–25`) | `10.8–11.5` | `9.6–10.4` | `>= 9.0` | `11.0–11.4` | **`5.6–7.0 pt`** (`63–78%` body) |
| **2-Col Spanning (`sigconf`/`vldb`, `485 pt`) — Wide** | **`900–940 × 290–365`** | `0.52–0.54×` | `12.6–13.4` (`h=25–26`) | `11.8–12.6` | `10.6–11.4` | `>= 9.8` | `11.8–12.4` | **`5.6–7.0 pt`** (`63–78%` body) |
| **1-Col Focused (`sigconf`/`vldb`, `236 pt`)** | **`390–430 × 190–290`** | `0.55–0.60×` | `11.5–12.2` (`h=24`) | `10.8–11.5` | `9.8–10.5` | `>= 9.0` | `10.8–11.2` | **`5.6–6.9 pt`** (`63–77%` body) |
| **Single-Column `acmsmall` (`376 pt`)** | **`640–700 × 240–320`** | `0.54–0.59×` | `11.6–12.4` (`h=24–25`) | `11.0–11.6` | `9.8–10.6` | `>= 9.2` | `11.0–11.6` | **`5.7–7.0 pt`** (`57–70%` of 10pt) |

### Four Snug Container-to-Text Laws (Enforced by `audit_academic_quality`!)
1. **Snug Vertical Hugging (`text_h / box_h = 58–86%`)**: Never put 2–3 lines of text inside an overly tall box (`< 44%` vertical fill triggers `bloated_container_warning`; `> 96%` triggers `cramped_container_warning`). Target `pad_y = 0.25–0.55 em` (`box_h ≈ sum(line_heights) + 0.72 * med_font_px` via `fit_box_height()`). Pictorial and mechanism primitives (`add_icon_tile`, `add_block_arrow`, `add_slot_queue`, `add_timeline_lanes`, `add_sequence_diagram`, `add_slot_rail`, `add_code_snippet`, `add_tree_dag`, `add_state_machine`) are handled semantically without false bloat alarms.
2. **Snug Horizontal Hugging (`text_w / box_w = 65–88%`)**: Leaf text regions should leave `~0.5–0.9 em` horizontal margin on each side — not `3–6 em` of empty air!
3. **Proportional Header Bands & Icons**: Size `titled_group` headers at `header_h ≈ 1.9–2.1 × title_px` with `icon_size ≈ 1.3 × title_px`; size `icon_card` icons at `~1.8–2.0 × title_px`; size borderless `icon_tile` / `actor_node` icons at `~2.8–3.8 × label_px` (`28–44 px`).
4. **Hard Printed Legibility Gate (`tiny_font_warning`)**: `audit_academic_quality()` automatically computes `est_printed_font_pt = font_px * (slot_pt / canvas_W)` and flags any diagram whose median printed leaf font `< 5.3 pt` or minimum leaf font `< 4.5 pt`.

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
- **Do NOT rainbow-tint all 8 boxes equally!** Keep standard/inherited infrastructure (Host DRAM, Legacy Row Store, Cold Parquet, Baseline Panel) in **calm white (`#FFFFFF`) or soft stone (`#F7F7F5`)** with `#4B5563` charcoal strokes.
- Reserve **richer Morandi tints (`blue_mid`, `amber_mid`, `teal_mid`, `coral_mid`) + `1.4–1.6 px` darker strokes + verdict badges (`✓/✗`)** exclusively for your **1–2 novel contributions** (`PolarDB-IMCI Fig. 2`, `ex5(a)`). Readers immediately spot what is *new* in `< 1 second`!

---

## 3. Technical Gotchas (Draw.io XML + 0-Raster Chrome PDF)

1. **Draw.io SVG URI Semicolon Bug**: Always write `image=data:image/svg+xml,<base64>` (comma directly before base64 — NEVER `;base64;`).
2. **Strictly `0` Raster `/Image` XObjects**: Never use `<pattern>`, `shadow=1`, CSS `box-shadow`, or SVG `<filter>`. Always use `<clipPath>` + diagonal `<line>` strokes for hatches and assert `fitz_images == 0` AND `raw /Subtype /Image == 0`.
3. **Inline SVG ID Namespacing**: Prefix every `id="..."` and `url(#...)` inside embedded SVGs with `f"{cid}_{id}"`.
4. **Tight Single-Page Cropping**: Crop to the union bounding box (+ `4–6 px` pad), set `@page { size: Wpx Hpx; margin: 0; }`, and pass `--no-pdf-header-footer`.
