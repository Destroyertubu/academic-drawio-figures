# Adaptive Context-Driven Framing & Domain Boundaries (`academic-drawio-figures` v16)

> **Empirical Calibration Corpus**: **`N = 44`** visually audited design, architecture, memory-layout, and timeline figures extracted via PyMuPDF across **`32` published/accepted top-venue papers**:
> - **Systems, Storage, Architecture & MLSys (`N = 25` figures across `20` papers)**: `FAST'25–'26` (`Mooncake`, `IMPRESS`, `SolidAttention`), `OSDI'24–'26` (`CoPilotIO`, `ECHO`, `InfiniGen`), `SOSP'23–'25` (`vLLM`, `PowerInfer`, `DiffKV`, `HedraRAG`, `Pie`), `EuroSys'25` (`CacheBlend`, `HCache`, `Pensieve`), `ASPLOS'23/'25` (`BaM`, `Orion`, `CENT`), and `MLSys'24–'25` (`FlashInfer`, `LServe`, `Atom`).
> - **Database & Data-Systems (`N = 19` figures across `12` papers)**: `SIGMOD'24–'25` (`LeCo`, `PDX`, `Starling`, `PQCache`), `VLDB/PVLDB'24–'25` (`SIEVE`, `GIDS`), `ICDE'26–'27` (`DiaLSM`, `CuEVM`, `StreamShield`), `SIGCOMM'24` (`CacheGen`), and `USENIX ATC'24` (`CachedAttention`).

---

## 1. Why v16 Retires Dogmatic `"Borderless-by-Default"`: The Anti-Extremism Law

Early Draw.io drafts suffered from **cartoon box-in-box clutter** (`depth >= 3`, thick colored outlines, SaaS top banner strips). Removing outer borders entirely (`v14–v15`) fixed box-spam, **but swung to the opposite extreme** — erasing real hardware domains (`GPU HBM`, `Host DRAM`, `NVMe SSD`), cluster nodes (`Worker-0..N`), trust zones, and paired contrast cards that systems and DB reviewers explicitly scan for.

Direct visual forensics across **`44` real top-venue figures (`32` papers)** proves **top conferences are neither "frame-everything" nor "borderless-everything"**:

| Empirical Dimension (`N = 44` Figures) | **Systems / Storage / Arch / MLSys (`n=25`)** | **DB / Data-Systems (`n=19`)** | **Combined (`N=44`) & v16 Rule** |
| :--- | :---: | :---: | :--- |
| **Framed (`F1` + `F2` + `F3`)** | **`20 / 25` (`80%`)** | **`10 / 19` (`53%`)** | **`30 / 44` (`68%`) use explicit outer/domain frames** |
| **Pure Borderless (`F0`)** | `5 / 25` (`20%`) | `9 / 19` (`47%`) | **`14 / 44` (`32%`) go borderless for timelines, byte formats & pipelines** |
| **System / Hardware Overview Subset** | **`17 / 17` (`100%`) framed** | Framed whenever HW/phases/nodes split | **NEVER strip outer boundaries off multi-tier hardware or node overviews** |
| **Full-Width Colored SaaS Header Bars** | **`0 / 25` (`0%`)** | **`0 / 19` (`0%`)** | **`0 / 44` (`0%`)** — plain inset, external, or compact astride pill labels only |
| **Max Border Nesting `depth <= 2`** | **`25 / 25` (`100%`)** *(0:5, 1:9, 2:11)* | **`19 / 19` (`100%`)** | **`44 / 44` (`100%`)** — hard ceiling `max_border_nesting_depth <= 2` |
| **Achromatic / Dark-Slate Frame Strokes** | **`18 / 20` framed (`90%`)** | Majority thin black/slate (`0.8–1.2 px`) | Default frame strokes to `#1F2937` / `#64748B` (`0.85–1.0 px`) |

### The Anti-Extremism Law (`Law 13` in v16)
1. **Ban Box-in-Box Spam (`depth >= 3`)**: Never wrap logical sub-steps, minor labels, or 3 nested layers in thick chromatic rectangles (`border_spam_warning`, `cartoon_look_warning`).
2. **Ban Dogmatic Borderless Erasure**: Never flatten real physical hardware tiers (`GPU`, `CPU/Host DRAM`, `NVMe SSD`), distributed nodes (`Scheduler`, `Worker-0..N`, `TaskManager`), trust boundaries (`User` vs. `Runtime`), disjoint lifecycles (`Offline Index` vs. `Online Query`), or multi-row `(a)/(b)` contrast panels into unframed rectangles just to chase `depth = 0`.
3. **Frame by Semantic Meaning (`F0–F3`)**: State what the frame contains/excludes and what crossing it means (placement, ownership, execution scope, or phase). Use `add_boundary_frame(...)` when that domain matters, and `add_borderless_zone(...)`, whitespace, alignment, or a divider otherwise. A GPU icon/component alone does not require an extra enclosure.

The numeric/style targets in this reference are project defaults, not universal conference requirements. User constraints, publication format, and accurate semantics take precedence. See [semantic review and rendering](semantic-review-and-rendering.md).

---

## 2. The Four Framing Modes (`F0 / F1 / F2 / F3`) & Decision Matrix

| Mode | Visual Form & Nesting | When to Use *(Semantic Trigger)* | Real Top-Venue Precedents | `drawio_toolkit.py` Primitives |
| :---: | :--- | :--- | :--- | :--- |
| **`F0`** | **Pure Borderless / Divider-Only** (`depth = 0`) | **Timelines & Gantt schedules**, **multi-party RPC / DMA lifelines**, **byte/bitfield/page strips & sparse tensor grids**, **horizontal protocol stacks**, or **pure single-domain logical dataflows** | `SolidAttention Fig. 5`, `CachedAttention Fig. 8`, `BaM Fig. 3`, `FlashInfer Fig. 2`, `Pensieve Fig. 5`, `Pie Fig. 3`, `LeCo Figs. 3 & 7`, `CuEVM Figs. 1–2`, `CacheGen Fig. 6`, `SIEVE Fig. 5` | `add_borderless_zone`, `add_clean_section_header(rule="bottom")`, `add_divider_line`, `add_timeline_lanes`, `add_sequence_diagram`, `add_memory_strip`, `add_slot_rail` |
| **`F1`** | **Dashed / Dotted Boundary Frame** (`depth = 1`, `border_style="dashed"`) | **Logical memory-tier ownership** (`CPU Memory` / `GPU Memory` / `Storage(SSD)`), **single operator/loop scope**, **grouped matrix/tensor tiles inside an open flow**, or **end-to-end software boundary vs. external prompts** | `GIDS Fig. 1`, `CacheBlend Fig. 11`, `Orion Fig. 7`, `Atom Fig. 1`, `StreamShield Fig. 2c` (`TM1–TM4` dashed inside `Group`) | `add_boundary_frame(..., border_style="dashed", stroke="#64748B", arc_size=0..3)` or `add_dashed_group(...)` |
| **`F2`** | **Solid Hairline Outer Frame / Panel Card** (`depth = 1–2`, `border_style="solid"`) | **Physical hardware nodes & servers** (`Host CPU`, `GPU`, `Storage`, `CXL Device`), **replicated distributed workers** (`Scheduler`, `Worker-0..N`), **trust/privilege isolation** (`Users` vs. `Runtime`), **disjoint offline-vs-online phases**, or **multi-row `(a)/(b)` Solution contrast panels** | `CoPilotIO Fig. 4`, `vLLM Fig. 4`, `PowerInfer Fig. 2`, `DiffKV Fig. 7`, `Pie Fig. 2`, `HCache Fig. 7`, `Pensieve Fig. 7`, `BaM Fig. 1`, `CENT Fig. 4`, `Starling Figs. 1–2`, `PQCache Fig. 5`, `SIEVE Fig. 4`, `CachedAttention Fig. 5` | `add_boundary_frame(..., border_style="solid", stroke="#1F2937", stroke_width=0.85..1.0, arc_size=0..3)` + `add_stacked_module` |
| **`F3`** | **Hybrid (Framed Boundary + Borderless Internal Stages / Washes)** (`depth = 1–2`) | **Best default for complex `U1` system overviews**: frame real hardware/storage/node domains (`GPU`, `NVMe Pool`, `Vector Index`, `Prefill/Decode Pool`) with `add_boundary_frame`, while organizing logical control planes (`Conductor`, `Indexer`, `Cost Model`) and internal multi-stage pipelines **borderlessly** via washes and hairline dividers! | `Mooncake Fig. 2`, `IMPRESS Fig. 6`, `SolidAttention Fig. 3`, `ECHO Fig. 5`, `InfiniGen Fig. 6`, `PowerInfer Fig. 1`, `HedraRAG Fig. 2`, `LServe Fig. 5`, `PDX Figs. 3–4`, [`v16_adaptive_framing_showcase.png`](../examples/v16_adaptive_framing_showcase.png) | **Outer**: `add_boundary_frame(...)` (`solid`/`dashed`); **Inner**: `add_borderless_zone(...)`, `add_divider_line(...)`, `add_clean_section_header(...)`, `add_memory_strip(...)` |

### Community Nuance: Systems (`OSDI/FAST/SOSP/MLSys`) vs. DB (`SIGMOD/VLDB/ICDE`)
- **Systems / Storage / Arch (`80%` framed, `100%` of overviews framed)**: Default to **`F2` or `F3`** whenever `GPU HBM`, `Host DRAM`, `NVMe SSD`, `NIC`, or `Worker` isolation exists. Only drop to `F0` for pure timelines, lifelines, page/tensor layouts, or horizontal dashed stacks.
- **Database / Data-Systems (`53%` framed, `47%` `F0`)**: Use **`F0`** freely for byte/columnar formats (`LeCo Fig. 7`), operator/DAG mechanics (`SIEVE Fig. 5`), and pure single-node logical pipelines (`LeCo Fig. 3`); switch to **`F1`/`F2`/`F3`** immediately for multi-tier memory ownership (`GIDS Fig. 1`), SIMD/index containment (`PDX Figs. 3–4`), offline-vs-online phase splits (`SIEVE Fig. 4`), or full-stack `(a)/(b)` contrast cards (`Starling Fig. 2`).

---

## 3. Authentic Frame Styling & Top-Venue Label Placements (Zero SaaS Chrome!)

All **`44 / 44`** audited figures have **ZERO full-width colored SaaS header bars** (`C1 = 0`). Frame containers achieve visual clarity through thin strokes and clean typographic label anchoring:

### 3.1 Three Authentic Label Styles (`title_pos` in `add_boundary_frame`)
1. **`"top_left_inset"` *(Most Common — `CoPilotIO`, `vLLM`, `InfiniGen`, `CENT`, `GIDS`, `StreamShield Fig. 2c`)*:**
   - Plain `#111111` Bold text placed cleanly inside the upper-left corner of the frame (`0` banner bar, `0` background pill), optionally paired with a hairline underline or subtle neutral wash.
2. **`"top_outside"` *(Clean Print Standard — `ZENO`, `Pensieve Fig. 7`, `Pie Fig. 2`, `CachedAttention Fig. 5`, `LeCo Fig. 7`)*:**
   - Plain `#111111` Bold label floating cleanly `4–8 px` **above** the top border of the frame (`0` stroke collision), leaving 100% of the framed interior for hardware/worker modules.
3. **`"top_border_pill"` *(Selective Accent — `LServe Fig. 5`, `IMPRESS Fig. 6` notched border)*:**
   - Compact auto-fitted label chip astride the top hairline (`fill="#FFFFFF"` or soft neutral/single-accent tint, `#1F2937` stroke, `0` full-width bar span!). Keep compact (`<= 35%` of frame width) so it never degrades into a SaaS banner bar.

### 3.2 Stroke, Corner & Nesting Guardrails (Synced With Gates 15 & 16)
- **Stroke Weight & Color (`18/20` systems framed figures are achromatic)**: Use `0.85–1.00 px` `#1F2937` (`solid` for physical/node hardware boundaries, `#64748B` `dashed` for logical/memory-tier/zoom boundaries). Reserve chromatic outer strokes (`<= 30%` of vertices) strictly for multi-pool cluster roles (*Mooncake*) or one focal engine (*HedraRAG*).
- **Corner Radius Consistency**: Use sharp **`arc_size=0`** (`rounded=0`) for hardware racks, memory pools, and byte-aligned storage boundaries (`IMPRESS`, `InfiniGen`, `vLLM`, `DiffKV`, `PQCache`, `GIDS`), or subtle **`arc_size=2..4`** for soft subsystem/execution domains (`CoPilotIO`, `SolidAttention`) — NEVER mix bubble corners (`arcSize >= 10`)!
- **Hard Nesting Ceiling (`max_border_nesting_depth <= 2`)**: Frame the domain once (`depth = 1`), place concrete leaf modules/stacked cards inside (`depth = 2`), and if a third logical grouping is needed (e.g., *Control Plane* inside a framed host, or sub-stages inside a framed worker), use **borderless washes (`add_borderless_zone`) or `add_divider_line`** (`F3` Hybrid!) instead of nesting a 3rd rectangle.

---

## 4. `DrawioBuilder.add_boundary_frame(...)` API & Auditor Integration (`v16`)

```python
b.add_boundary_frame(
    x, y, w, h,
    title="GPU Execution Domain",
    subtitle="",
    border_style="solid",         # "solid" (#1F2937 default) | "dashed" (#64748B, dashPattern 5 3)
    title_pos="top_left_inset",   # "top_left_inset" | "top_outside" | "top_border_pill"
    fill="white",                 # "white" | "wash" | "none" | "#HEX"
    stroke=None,                  # None -> #1F2937 (solid) or #64748B (dashed)
    stroke_width=0.9,
    arc_size=0,                   # 0 (sharp hardware) or 2..6 (restrained domain rounding; < 10)
    title_size=10.2,
    pill_fill="#FFFFFF",
    pill_stroke=None,
)
```

- **Metadata & 18-Gate Audit (`audit_academic_quality`)**: Emits `role=zone;semanticKind=boundary_frame;borderStyle=...;titlePos=...` and reports **`framing_mode`** (`"F0_borderless"` | `"F1_dashed_boundary"` | `"F2_solid_boundary"` | `"F3_hybrid_framed"`) plus **`boundary_frame_count`**.
- **Gate Calibration**: Authentic `F1`/`F2`/`F3` frames (`depth <= 2`, thin achromatic strokes, plain or compact pill labels) pass **Gate 15 (`border_spam_warning == False`)** and **Gate 16 (`cartoon_look_warning == False`, `cartoon_score == 0`)**, while `depth >= 3` box-in-box clutter, full-width SaaS header bars (`C1`), and bubble corners (`arcSize >= 10`, `C2`) remain strictly flagged.
- **Worked Showcase**: See [../examples/v16_adaptive_framing_showcase.png](../examples/v16_adaptive_framing_showcase.png) (`F3` Hybrid: solid hairline GPU & NVMe boundaries + dashed Host DRAM control plane + borderless internal stages & concrete byte strip) alongside [../examples/v14_borderless_showcase.png](../examples/v14_borderless_showcase.png) (`F0` Borderless).

