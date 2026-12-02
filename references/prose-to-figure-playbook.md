# Prose-to-Figure Playbook: Mapping Systems Paper Text to Optimal Visual Archetypes (v15)

> **Empirical Foundation**: Derived from direct prose-and-figure auditing of **30 landmark systems papers** (`2020–2025`, `10` top venues: `8` OSDI, `4` NSDI, `4` SIGMOD, `3` ASPLOS, `3` SOSP, `3` VLDB, `2` FAST, `1` ISCA, `1` NeurIPS, `1` SIGCOMM; **`419` total figures**, **`213` non-evaluation design/motivation figures** [`50.8%`], **`202` matched to citing main-body paragraphs**, and **`118` explanatory figures visually inspected across `30/30` papers**), reinforced in v14–v15 by **30 accepted OSDI '25/'26 + ICDE + 4 VLDB FastLanes vector/typography/cognitive-load forensics benchmarks** ([anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md), [top-venue-composition-and-typography-study.md](./top-venue-composition-and-typography-study.md)) and a **7-toolchain engine selection study** ([icon-sources-and-tool-comparison.md](./icon-sources-and-tool-comparison.md)).
>
> **Worked Visual Showcases**: Inspect **[examples/v14_borderless_showcase.png](../examples/v14_borderless_showcase.png)** (v14 gold-standard borderless academic-print architecture, `16/16` gates PASS, `cartoon_score=0`), **[examples/v14_icon_gallery.png](../examples/v14_icon_gallery.png)** (`20` fine-line scientific & stacked icons + `make_stacked_layer_svg`), [examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png) (RPC lifelines, virtual→physical slot map, zoom bitfield header, hop latency bar), and [examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png) (Baseline-vs-Ours Gantt timeline, annotated SQL→sharded Radix DAG, lifecycle FSM).

---

## 1. Core Principle: Choose the *Archetype* From Your Prose Before Touching Layout!

The single biggest reason generated academic figures fail to clarify a manuscript is **Archetype Mismatch** — drawing a generic boxes-and-arrows architecture diagram for a paragraph that actually explains a **scheduling stall**, a **virtual-to-physical page mapping**, a **2PC/live-migration RPC protocol**, a **radix-tree eviction trace**, or a **SQL-to-operator DAG**.

Across all `30` audited systems papers, **system overviews (`24/30`) represent only ~15% of all design figures**. Over **60% of the highest-impact explanatory figures are *Mechanism Figures*** (timelines, before-vs-after contrasts, byte/page pointer maps, sequence protocols, trees/DAGs/FSMs, and code-to-plan panels).

**Golden Rule of v11**: Read the exact main-body paragraph(s) your figure will sit beside, match the paragraph's **explanatory verb** to the Decision Matrix below, select the winning visual archetype + exact v11 `drawio_toolkit.py` primitives FIRST, and lock prose and figure together using the **5 Text–Figure Bidirectional Synchronization Laws**.

---

## 2. Actionable Prose-to-Figure Decision Matrix (10 Canonical Archetypes `U1–U10`)

| # | If Your Main-Body Prose Explains... *(Prose Trigger)* | Draw This Visual Archetype | Corpus Freq (`n/30`) | Exact v11 `drawio_toolkit.py` Primitives | Best-in-Class Paper Precedents & v11 Showcases |
| :-: | :--- | :--- | :---: | :--- | :--- |
| **U1** | **Component decomposition, tier disaggregation** (Compute/Storage, Prefill/Decode, User/Kernel), deployment modes, or **section roadmap (`§3–§6`)** | **Borderless Layered / Disaggregated System Overview** (Control vs. Data Plane + `(§N)` tags) | **`24/30`** (`80%`) | `get_academic_print_style`, `add_borderless_zone`, `add_clean_section_header`, `add_divider_line`, `add_stacked_module`, `add_icon_tile`, `add_bridge_banner`, `add_hardware_rail`, `add_curly_brace(direction="right")`, `add_legend` | `Zeno Fig. 3`, `KimFS Fig. 1`, `DPA-Store Fig. 3`, `DistServe Fig. 6`, `Mooncake Fig. 1`, [`v14_borderless_showcase`](../examples/v14_borderless_showcase.png) |
| **U2** | **Why baseline designs stall, fragment memory, waste I/O, over-transfer, or break isolation** — and the exact structural fix | **Paired Before-vs-After / Baseline-vs-Ours Contrast Frame** (`(a)` vs `(b)` + clean typographic verdict tags) | **`18/30`** (`60%`) | `add_contrast_pair` (or paired `add_borderless_zone` + `add_clean_section_header`), `add_block_arrow`, `add_subcaption` | `AlpaServe Fig. 1`, `Sarathi-Serve Figs. 7–8`, `Firecracker Fig. 1`, `Starling Figs. 1–3`, `PDX Figs. 1 & 3`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **U3** | **Physical wire/byte format, bitfield header, page/block table indirection, prefix-hash dedup, or cross-mesh resharding** | **Physical Memory / Page Layout + Addressable Pointer Mapping Rail** | **`15/30`** (`50%`) | `add_slot_rail`, `add_mapping_links`, `add_memory_strip(pointers=, top_pins=, tag_colors=, wavy_end=)`, `add_zoom_callout`, `add_struct_table`, `add_status_badge`, `add_phase_strip` | `vAttention Figs. 1 & 5`, `FastLanes Figs. 6–7`, `Midas Fig. 5`, `Mooncake Fig. 3`, `PolarDB-IMCI Figs. 4 & 7`, `LeCo Figs. 7–8`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |
| **U4** | **Batch/request scheduling, prefill–decode stalls, pipeline bubbles, async overlap, preemption grace periods, or stepwise state mutations (`t=0..4`)** | **Multi-Lane Execution Timeline (Gantt) or Discrete-Time State-Evolution Swimlane** | **`14/30`** (`47%`) | `add_timeline_lanes(discrete_grid=False\|True)`, `add_span_bracket`, `add_contrast_pair`, `add_curly_brace(direction="right")`, `add_status_badge` | `Sarathi-Serve Figs. 7–8`, `AlpaServe Fig. 1`, `Splitwise Figs. 2 & 11`, `MegaScale Fig. 4`, `SpotServe Figs. 1b & 4a`, `Pond Fig. 9`, `Kangaroo Fig. 6`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png) |
| **U5** | **Empirical motivation in §1–§3** (roofline regimes, slowdown deltas, straggler heatmaps, bandwidth cliffs, memory stranding, burst skew) | **Annotated Empirical Diagnostic Plot** (with regime shading, delta arrows & callouts) | **`12/30`** (`40%`) | `exp_plot_toolkit.py` (`set_paper_theme`, 4-channel emphasis, shaded `axvspan`, `add_better_arrow`) | `DistServe Fig. 2`, `Sarathi-Serve Fig. 5`, `MegaScale Fig. 7`, `CacheGen Fig. 7`, `Caladan Fig. 1`, `Pond Figs. 2–5` |
| **U6** | **Distributed parallelism (TP/PP/DP/SP/ZeRO), ring attention, SIMD register lanes, or CXL/PCIe per-hop nanosecond latency budgets** | **Tensor-Sharding / SIMD / Hardware Datapath + Latency Dimension Bar** | **`11/30`** (`37%`) | `add_dimension_bar`, `add_matrix_grid`, `add_zoom_callout`, `add_slot_rail`, `add_cube`, `add_legend` | `Orca Figs. 5–6`, `Alpa Fig. 2`, `LoongServe Figs. 1, 8, 9`, `Pond Figs. 1 & 7`, `PDX Fig. 3`, `ClickHouse Fig. 7`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |
| **U7** | **Prefix/radix tree split & LRU eviction, constrained-decoding FSM, worker lifecycle states, or physical query/compute operator DAGs** | **Editable Labeled Tree / Radix Trie / Operator DAG / Compact FSM** | **`11/30`** (`37%`) | `add_tree_dag` (supports split two-tone sharded nodes & `new`/`hit`/`evicted` states), `add_state_machine` (accept ring & curved self-loops), `add_legend`, `add_status_badge` | `SGLang Figs. 3–4`, `Alpa Fig. 1`, `SkyPilot Fig. 4`, `ClickHouse Figs. 8–9`, `PolarDB-IMCI Fig. 8`, `Firecracker Fig. 4`, [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png) |
| **U8** | **Multi-round RPC protocol, live migration failover windows, 2PC locking, Raft replication, or paired Lookup vs. Insert/Evict fast paths** | **Multi-Party RPC Sequence Lifeline Diagram** *(or Twin Shared-Skeleton Read/Write Panels)* | **`9/30`** (`30%`) *(+`4/15` twin R/W)* | `add_sequence_diagram`, `add_span_bracket`, `add_ring_buffer`, `add_step_badge`, `add_legend`, `add_phase_strip` | `ServerlessLLM Fig. 4`, `TiDB Figs. 1 & 5`, `ClickHouse Fig. 6`, `Mooncake Fig. 4`, `Demikernel Fig. 4`, `Kangaroo Figs. 3–4`, [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png) |
| **U9** | **DSL/Python/C++ API ergonomics, SQL query/DDL semantics, or how user code maps directly onto compiler passes & runtime optimizations** | **Annotated Code / SQL / DSL-to-Plan Panel** | **`9/30`** (`30%`) | `add_code_snippet(highlight_lines=, annotations=)`, `add_tree_dag`, `add_callout_label`, `add_block_arrow` | `SGLang Fig. 2`, `Alpa Fig. 4`, `ClickHouse Figs. 4, 8, 9`, `PolarDB-IMCI Figs. 3 & 8`, `CacheLib Figs. 7–8`, [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png) |
| **U10** | **Connecting a cluster/segment/table overview directly to micro-level kernel tiling, port pipeline, or 10-byte object header internals** | **Macro-to-Micro Zoom-In Projection Lens** | **`8/30`** (`27%`) | `add_zoom_callout(style="trapezoid"\|"dashed_rays")`, `add_memory_strip`, `add_dimension_bar`, `add_timeline_lanes` | `MegaScale Fig. 3c`, `Midas Fig. 5`, `Pond Fig. 1`, `ClickHouse Fig. 7`, `Splitwise Fig. 10`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png) |

### Section-by-Section Paper Figure Blueprint

| Manuscript Section | Primary Goal of Prose | Winning Archetype(s) | Empirical Exemplars |
| :--- | :--- | :--- | :--- |
| **§1 Introduction (Page 1–2 Hook)** | Prove the problem exists & preview the structural insight in `< 5 s` | **U2 Contrast** (paired with **U4 Timeline** or **U3 Layout**) or **U1 Compact Overview** | `AlpaServe Fig. 1`, `PDX Fig. 1`, `CacheGen Fig. 1`, `Mooncake Fig. 1`, `FastLanes Fig. 1` |
| **§2 Background & Motivation** | Quantify baseline bottleneck, roofline regime, or structural flaw | **U5 Annotated Diagnostic Plot** + **U2 Baseline Failure Counterexample** | `DistServe Fig. 2`, `Sarathi-Serve Fig. 5`, `LoongServe Fig. 4`, `Firecracker Fig. 1`, `Pond Figs. 1–5` |
| **§3 System Overview** | Establish global mental model, control vs. data planes, & paper roadmap | **U1 Layered / Disaggregated Architecture** stamped with `(§4)`, `(§5)`, `(§6)` | `PolarDB-IMCI Fig. 2`, `ClickHouse Fig. 2`, `LoongServe Fig. 5`, `Midas Fig. 4`, `SpotServe Fig. 3` |
| **§4–§5 Core Algorithms & Mechanisms** | Teach *how* each novel mechanism executes, maps memory, schedules, or commits | **U3 Memory Map**, **U4 Gantt / State Trace**, **U7 Tree/DAG/FSM**, **U8 Sequence**, **U9 Code-to-Plan**, **U10 Zoom Lens** | `Sarathi-Serve Fig. 7`, `SGLang Figs. 2–4`, `ServerlessLLM Fig. 4`, `TiDB Fig. 5`, `FastLanes Fig. 7`, `vAttention Fig. 5`, `ClickHouse Fig. 8` |
| **§6 Implementation / Hardware Integration** | Clarify OS/kernel bypass, hardware datapath, or API surface | **U6 Hardware Datapath / Latency Bar**, **U1 Software Stack Bypass**, **U9 API Panel** | `Pond Fig. 7`, `vAttention Fig. 6`, `Demikernel Figs. 2–3`, `Caladan Fig. 2` |

---

## 3. The 5 Text–Figure Bidirectional Synchronization Laws

Top-conference papers never drop an unanchored figure beside prose. Across `30` papers (`202` citing prose paragraphs), **5 synchronization laws** make text and figure act as one unified cognitive instrument:

### Law 1 — Exact 1-to-1 Step-Number & Section-Roadmap Anchoring
- **When prose walks through `>= 3` sequential operations, protocol rounds, or failover windows**: stamp circled step numbers (`❶..❼` or color-matched `①..⑦`), dual-loop tags (`A1–A5 / B1–B3`), or column-aligned Roman numerals (`(I) | (II) | (III)` via `add_phase_strip`) directly on figure edges/columns AND echo the **exact identical symbols verbatim inside the citing paragraph**.
  - *Verified examples*: `ServerlessLLM Fig. 4` (`"between steps ❷ and ❸"`), `ClickHouse Fig. 6` (blue `①②`, teal `③⑤`, red `④⑥` in matching colors in prose & arrows), `Kangaroo Figs. 3–4` (`①, ②a, ②b, ③a, ③b`), `Splitwise Fig. 10` (`CLS ①`, `MLS ②`, `Pending Queue ④`), `Pond Fig. 11` (`A1–A5`, `B1–B3`), `CacheLib Figs. 10–11` (`(I)(II)(III)`), and [`ex4_protocol_and_memory_map.png`](../examples/ex4_protocol_and_memory_map.png) (`❶–❺` + `(I) Map Page | (II) Decode Hdr | (III) Hop Budget`).
- **When a figure overviews the whole system (§3)**: embed lightweight section tags `(§4)`, `(§5)`, `(§6)` inside the novel subsystem tiles so the overview doubles as a visual Table of Contents (`PolarDB-IMCI Fig. 2`, `ClickHouse Fig. 2`, `Midas Fig. 4`, `SGLang Figs. 1–2`, `LoongServe Fig. 5`, `SpotServe Fig. 3`).

### Law 2 — Concrete Worked Running-Example Binding & FastLanes-Grade Traceability (Kill Abstract `Req_i / Block_k` & Hollow Clipart!)
- **Never fill mechanism, wire-format, or hardware-mapping figures with sterile generic placeholders** (`Req_1..Req_n`, `Data A`, `Node X`, `Key_i`) or hollow dashed boxes holding tiny floating icons! Pick **one tiny, memorable concrete running example** (`3–4` requests, `1` concrete element/outlier `x[64]` at `(G0, L0, v2)`, `1` short SQL query, `1` 32-byte tape) and bind the main-body prose — and ideally `2–3` consecutive figures — directly to it!
- **4 FastLanes-Grade Concrete Traceability Anchors (Mandatory for `U3`/`U6`/`U10` Data-Structure & Execution Diagrams)**:
  1. **Exact Bit/Byte Ruler**: Display exact struct field order, bit ranges (`[31] | [30:23] | ...`), and byte offsets (`0B | 32B | 64B | 112B | 128B`) verified 100% against source code.
  2. **Concrete Element / Lane / Slot Index Grid**: Show real element & lane indices (`x[0]..x[1023]`, `L0..L31`, `v0..v31`, `Sec 0..3`, `ZMM0/ZMM1`) — never hide indexing inside an opaque box!
  3. **Single-Element End-to-End Highlight Trace**: Use the single restrained accent fill + crisp typographic tag (`[outlier]`, never cute `★` Unicode!) to trace one concrete element (`x[64] → v2: 111_2 → SWAR+POPC → Plane_Esc[esc_off+pos]`) across every panel.
  4. **Explicit Offset-Pointer Arrows**: Route crisp dashed offset arrows directly from header fields (`e_top → E3`, `esc_off → Esc`) to their exact payload streams; never draw vague trapezoid zoom rays from one header subfield across sibling planes!
- *Verified examples*:
    - `FastLanes Figs. 1, 6, 7`: concrete bit squares, `1,024`-element index grid (`0..1023`), and 16-row table (`Alice/Bob`, `CWI`, `100/101`) mapped byte-for-byte onto raw byte indices `0..31` with explicit `[offset, size]` pointer arrows.
    - `Orca Figs. 4 → 5`: requests `x1..x4` carry from the Request Pool straight into concrete tensor shapes `[7, H] → [7, 3H] → [2, 3H]`.
    - `Sarathi-Serve Figs. 7 → 8`: requests `A, B, C, D` (`A_d, B_d, C_p1, C_p2`) stay identical across 4 scheduling policies and PP bubble analysis (modeled in [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png)).
    - `SGLang Figs. 2 → 4`: concrete JSON prefix `{"summary": "` proves 4-step vs. 1-step compressed FSM decoding.
    - `Kangaroo Fig. 6` & `PolarDB-IMCI Figs. 5–6`: concrete counters (`A 4, B 2, C 1, D 0`, `RRIP 0|1|0|0`) and concrete log numbers (`LSN 299..304`, `TID 100..102`) let reviewers hand-verify invariants in seconds.

### Law 3 — Explicit Control-Plane vs. Data-Plane & Semantic Visual Coding
- **Never draw control RPCs, bulk data transfers, and async feedback loops with identical thin lines.** Separate visual channels unambiguously and declare them in a **compact inline legend (`add_legend`)** whenever `>= 3` visual codes appear (`15/30` papers!):
  - **Line style / weight**: Bold block arrows = macro stage transitions (`add_block_arrow`); solid heavy = primary data plane; thin/dashed = control plane, metadata, or async replication (`Firecracker Fig. 2` light control vs. heavy data; `Orca Fig. 7` solid gRPC vs. dashed NCCL; `TiDB Fig. 1` dashed quorum vs. dotted async; [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png) `Control RPC | KV Data Stream | Async Ack`).
  - **Cross-panel color lock & active dimming**: Keep the same entity color across panels (`FastLanes Fig. 7` columns; `ClickHouse Fig. 8` rotated stage rails; `Alpa Fig. 6` red slow cross-mesh vs. green fast intra-mesh), and dim untouched/inactive slots (`dimmed_indices=(...)` in `add_slot_rail`) so the active path pops immediately (`CacheLib Figs. 10–11`, [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png)).

### Law 4 — Dual-Mode & 3-Part Self-Contained Caption Anatomy
Across `213` extracted design figures (median `22` words, `IQR 10–40`), top venues converge on **two crisp caption modes** — never rambling prose dumps:
1. **Mode A — Concise Architecture Overview (`4–22` words)**: When an overview is visually self-evident, keep the caption razor-short: `[System + Scope + Optional (§N) anchor]` (e.g., *"Figure 6: DistServe Runtime System Architecture."* or *"Figure 2: Overview of PolarDB-IMCI (§3.1)."*).
2. **Mode B — 3-Part Self-Contained Mechanism / Contrast Caption (`35–110` words)**: For timelines, memory maps, protocols, and contrasts, structure the caption into **3 tight sentences**:
   - **Part 1 — Claim / Scope**: State *what mechanism or comparison* is illustrated (and anchor `§N`).
   - **Part 2 — Visual Key**: Decode abbreviations, line weights, badges, or markers (*"Subscript `d` denotes decode, `p` prefill; solid lines show data path, dashed lines show control RPCs; `*` indicates layer-wise async transfer."*).
   - **Part 3 — Takeaway Verdict**: State the one-sentence structural conclusion (*"By chunking `C_p`, Sarathi-Serve eliminates decode stalls for `A` and `B` without hurting compute utilization."*).
- **Pro Tip (`Mooncake Fig. 4` Offload)**: Instead of stuffing a 15-word caveat inside a box, attach `*` or `†` to a compact edge label (`Async Load†`) and define `†` in Part 2 of the caption!

### Law 5 — Visual Focus-on-Novelty, Shared Spatial Skeletons & Quantifiable Verdicts
- **Isolate novelty visually**: Render inherited/baseline tiers in calm white or soft stone (`stone_lt` / `slate_lt`) and apply richer Morandi theme tints (`blue_mid`, `teal_mid`, `amber_mid`) **ONLY to your 1–2 novel components** (`PolarDB-IMCI Fig. 2`, `ServerlessLLM Fig. 1`, `vAttention Fig. 6`).
- **Hold the spatial skeleton fixed across contrasts and paired paths**:
  - In **Baseline vs. Ours** (`U2`), hold the *exact same* workload/inputs/tier geometry fixed while toggling only the mechanism (`Sarathi-Serve Fig. 7`, `AlpaServe Fig. 1`, `Starling Fig. 2`, [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png)).
  - In **Read vs. Write / Lookup vs. Evict** (`U8`), split into twin panels sharing ONE identical hardware/memory template instead of jamming bidirectional arrows onto one figure (`Kangaroo Figs. 3–4`, `CacheLib Figs. 10–11`).
- **Use crisp typographic verdicts (avoid cute Unicode `★✓✗⚡` inside cells!)**: Label failure points cleanly (`Stalled`, `Mismatch`, `Preempted`, `Free`) and novel resolutions (`No stalls`, `Hit`, `3/4 useful`) — reserving vector `add_status_badge` only when visual symbol coding is essential, and keeping decorative Unicode characters strictly at `0` (Gate 16 `C6`).

---

## 4. Eight Real Worked Prose-to-Figure Recipes (With Exact v11–v14 Primitives)

Use these condensed recipes — extracted directly from our `30`-paper audit — to translate manuscript paragraphs into clean v11 figures:

1. **Recipe 1 — "Colocating X and Y Causes Head-of-Line Stalls; Our Chunking Eliminates Them"** (`OSDI'24 Sarathi-Serve Fig. 7` + `ISCA'24 Splitwise Fig. 11` → [`ex5(a)`](../examples/ex5_timeline_and_code_dag.png))
   - *Archetype*: **U4 Timeline + U2 Contrast**.
   - *v11/v14 Calls*: `add_contrast_pair(orientation="vertical", bridge_label="Chunk Prefill", left_status=("cross", "TBT Stalled"), right_status=("check", "No Stalls"))` → inside each panel call `add_timeline_lanes(lanes=[...], events=[...], spans=[...])` (using `"bubble"` for hatched stall gaps and `"chevron"` for decode waves) + `add_curly_brace(direction="right", label="TBT+" / "SLA OK")`.
2. **Recipe 2 — "Double Indirection / Virtual-to-Physical Page Mapping & Deferred Reclamation"** (`ASPLOS'25 vAttention Figs. 1 & 5` + `OSDI'22 Alpa Fig. 6` → [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png))
   - *Archetype*: **U3 Addressable Memory/Slot Mapping**.
   - *v11 Calls*: Two aligned `add_slot_rail(..., dimmed_indices=(...))` rails (`Virtual` + `Phys.`) connected via `add_mapping_links(v_cids, p_cids, mappings=[...], direction="vertical")` + `add_status_badge(..., kind="check"|"cross")` (`Hit` / `Free`) + `add_legend(...)`.
3. **Recipe 3 — "Compact Wire / Object Header Bitfields + Offset Pointer Arcs + Zoom-In"** (`VLDB'25 FastLanes Fig. 7` + `NSDI'24 Midas Fig. 5` + `SIGMOD'23 PolarDB-IMCI Fig. 7` → [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png))
   - *Archetype*: **U3 Wire Layout + U10 Zoom Lens**.
   - *v11 Calls*: `add_zoom_callout(src_slot_cid, strip_rect, style="trapezoid")` magnifying a single physical slot into `add_memory_strip(..., pointers=[(3, 4, "bottom", "offset ptr", True)], top_pins=[(0, "1b"), (1, "2b")], tag_colors=[...], wavy_end=True)`.
4. **Recipe 4 — "Multi-Round Live Migration / 2PC Commit / Replication With Failure Windows"** (`OSDI'24 ServerlessLLM Fig. 4` + `VLDB'20 TiDB Fig. 5` + `VLDB'24 ClickHouse Fig. 6` → [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png))
   - *Archetype*: **U8 Sequence Lifeline Protocol**.
   - *v11 Calls*: `add_sequence_diagram(actors=[...], messages=[...], activations=[...], spans=[{"label": "2PC / Migrate", ...}], time_axis=True)` (with `step=1..5`, `y_frac1` for slanted async KV streams, and `self_loop=True` for `Flush WAL` / `Write locally`) + `add_legend(...)` decoding control vs. data vs. async lines.
5. **Recipe 5 — "SQL Query / DSL Program Compiles Directly Into Parallel Operators & Runtime Optimizations"** (`NeurIPS'24 SGLang Fig. 2` + `VLDB'24 ClickHouse Fig. 8` + `SIGMOD'23 PolarDB-IMCI Fig. 8` → [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png))
   - *Archetype*: **U9 Code/SQL Panel + U7 Operator DAG**.
   - *v11 Calls*: `add_code_snippet(lines=[...], language="sql", line_numbers=True, highlight_lines=(1, 3), annotations=[(1, "Radix Reuse (§4)", "blue"), (3, "Bit-Filter (§3)", "teal")])` (keep `<= 10` lines to pass `code_snippet_overload_warning`!) paired with `add_tree_dag(...)`.
6. **Recipe 6 — "Dynamic Prefix Tree / Sharded DAG / Worker Lifecycle FSM"** (`NeurIPS'24 SGLang Figs. 3–4` + `OSDI'22 Alpa Fig. 1` + `NSDI'20 Firecracker Fig. 4` → [`ex5(b)`](../examples/ex5_timeline_and_code_dag.png))
   - *Archetype*: **U7 Editable Tree / DAG / FSM**.
   - *v11 Calls*: `add_tree_dag(...)` supporting `shape="split"` two-tone sharded operators (`Merge (G0, G1)`) and semantic `state="normal"|"new"|"hit"|"evicted"` (dashed red `×` badge), paired with `add_state_machine(...)` (`Idle → Busy (accept ring) → Evict` with curved bidirectional transition arcs).
7. **Recipe 7 — "Disaggregated Borderless Architecture With Explicit Control/Data Planes & Concrete Tier Formats"** (`OSDI'26 Zeno Fig. 3` + `KimFS Fig. 1` + `DPA-Store Fig. 3` + `FAST'25 Mooncake Fig. 1` → **[`v14_borderless_showcase`](../examples/v14_borderless_showcase.png)**)
   - *Archetype*: **U1 Borderless Layered / Disaggregated Overview (v14 Gold Standard)**.
   - *v14 Calls*: `AP = get_academic_print_style("steel_coral")` → `add_clean_section_header(rule="bottom")` + `add_borderless_zone(fill=AP["wash_neutral"])` + `add_divider_line(dashed=True)` + sharp `add_stacked_module(layers=3, icon=..., icon_accent="blue"|"coral")` + borderless `add_icon_tile(...)` + embedded concrete `add_memory_strip(...)` + crisp orthogonal `add_edge(..., stroke_width=0.95, end_size=4.5)` + `add_legend(...)` (`16/16` gates PASS, `cartoon_score=0`, `max_border_nesting_depth=0`)!
8. **Recipe 8 — "Per-Hop Hardware Datapath & Granular Latency / Parallelism Breakdown"** (`ASPLOS'23 Pond Figs. 1 & 7` + `VLDB'24 ClickHouse Fig. 7` + `NSDI'24 MegaScale Fig. 3c` → [`ex4(b)`](../examples/ex4_protocol_and_memory_map.png))
   - *Archetype*: **U6 Hardware Datapath + U10 Zoom Lens**.
   - *v11 Calls*: `add_zoom_callout(...)` into hardware/pipeline blocks + aligned `add_dimension_bar(x, y, segments=[(w1, "4ns Port", ...), (w2, "2ns Arb", ...), (w3, "19ns CXL.mem", ...)], total_label="= 25ns")` + `add_phase_strip(...)` underneath.

---

## 5. Pre-Drawing 11-Point Prose, Scope, Typography, Borderless & Print Checklist (v15)

Before writing a single coordinate in Python:
1. **Archetype Fit**: Did I pick one of `U1–U10` directly from the paragraph's explanatory verb (instead of defaulting to a box-and-arrow overview)?
2. **Engine Routing**: Is Draw.io v15 the best engine here (GUI co-author editability + pure-vector PDF), or should I route to **D2 `--layout=tala`** (dense `12–30+` node graph), **HTML/CSS Grid→PDF** (code-maintained dense table/layout), **Typst + CeTZ/Fletcher** (math/trees), or **`exp_plot_toolkit.py`** (plots)?
3. **Single-Story Scope & Zero §6 Eval Contamination (Law 16 / Gate 18)**: Does this figure answer **ONE structural question** cleanly (`60–120` target words, `<= 180` cap for 2-col arch / `<= 95` 1-col / `<= 360` bit-grid; `<= 16` primary boxes; `0%` `>= 3`-line cards; **`0` §6 eval numbers** like `GB/s`, `QPS`, `NIAH`, `vs cuBLAS`)? If it tries to explain 2+ independent mechanisms, **split it into 2 figures**!
4. **Worked Example & FastLanes Traceability**: Did I replace generic placeholders (`Req i`, `Key k`) with **one concrete running example** (`A_d/C_p1`, `V0→P2`, `0B..128B` byte ruler) referenced verbatim in prose?
5. **Bidirectional Anchors**: Do step badges (`❶..❺`), section tags (`(§4)`), phase labels (`(I)–(III)`), or bottom panel letters (`(a)/(b)`) match my `.tex` citing paragraph **1-to-1**?
6. **Fine-Grained 4-Tier Typography & Per-Component Budgets (Law 17 / Gate 17)**: Did I call `recommend_typography()` (`7.8 / 7.0 / 6.3 / 5.8 pt`, spread `>= 1.2 pt`, `<= 4` tiers) and size every box bottom-up via `recommended_box_size()` / `estimate_text_box_fit()` (`h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10 px, v_pad >= 7 px`; `>= 38–42 px` tall for 2-line cards; `<= 2` lines per primary box; `0` border scraping)?
7. **Borderless-by-Default Framing (Law 13 / Gate 15)**: Do logical stages use `add_borderless_zone` + `add_clean_section_header` + `add_divider_line` with `18–28 px` open white corridors, reserving visible borders strictly for physical/isolation boundaries or leaf modules (`max_border_nesting_depth <= 2`)?
8. **Authentic Academic Print / Anti-Cartoon Check (Law 15 / Gate 16)**: Did I initialize `get_academic_print_style()` (`0` colored SaaS header bars, `rounded=0` / `arcSize <= 4`, `0.85 px` `#1F2937` strokes, `#111111` Regular ink, `end_size=4.5`, `0` cute Unicode `★✓✗⚡`, `cartoon_score == 0`)?
9. **3-Tier Pure-Vector Icon Check (Law 14)**: Are icons sourced cleanly via Tier 1 (`131`-icon `icon_library.py`, prioritizing Category 10 fine-line glyphs) → Tier 2 (`scripts/fetch_iconify_svg.py --role ink --stroke-width 1.15`) → Tier 3 (`add_stacked_module` / `make_stacked_layer_svg`)?
10. **Goldilocks Density Band (Law 12 / Gate 14)**: Does overall foreground land in **`0.42–0.76` (`fg_goldilocks_status == "goldilocks"`)** — neither hollow (`< 0.38`) nor wall-to-wall suffocating (`> 0.86`) — with `audit_figure_density == PASS`?
11. **Plane Separation & Self-Contained Caption**: Are baseline tiers neutral white/stone, `<= 2` hue sectors total, Mode A (`<= 22` words) or Mode B (`Scope + Visual Key + Takeaway`) caption, zero bullets, and `<= 10` lines per `add_code_snippet`?
