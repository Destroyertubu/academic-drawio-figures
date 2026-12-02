# Top-Venue Composition, Cognitive-Load Budget & Fine-Grained Typography Study (v15)

> **Empirical Calibration Corpus**: **`N = 30`** pure-vector accepted system/DB design figures extracted via PyMuPDF from top-tier proceedings (**24 OSDI '26** + **5 OSDI '25** + **1 ICDE**; 7 double-column + 23 single-column), cross-referenced visually against 12 cropped benchmark plates (`accepted_fig_benchmarks/01..12`) and 4 **VLDB FastLanes** architectural/bit-layout plates, and benchmarked head-to-head against our current v14 Draw.io figures (`fig3_fused_execution`, `fig2_prismfloat_format`, `v14_borderless_showcase`, and `ex1`–`ex5`).
>
> **Raw Forensics Archive (workspace, outside skill repo)**: `ai_float_format_research/accepted_fig_benchmarks/composition_typography_forensics.json`

---

## Executive Diagnosis: Why v14 Looked "Clean" Yet `fig3` Still Felt Crowded & Overloaded

v14 (`anti-cartoon-aesthetic-calibration.md`) successfully eliminated *surface cartoon artifacts* (drop shadows, thick colored box borders, rainbow saturation, nested box-in-box spam). However, auditing our v14 figures against `N = 30` accepted OSDI '25/'26 and ICDE design figures exposes **four deeper composition & typographic pathologies** that made `fig3_fused_execution` feel dense, cramped, and visually exhausting:

| Pathology | Accepted Top-Venue Norm (`N = 30`) | Current v14 `fig3_fused_execution` | Root Cause |
| :--- | :---: | :---: | :--- |
| **1. Whole-Figure Cognitive Overload** | **`54` words** med (`65` in 2-col arch); **`5.9 w/in²`**; **`12` leaf / `2` primary** boxes | **`370` PDF words** (**`6.9×`** med!), **`16.0 w/in²`**, **`65` leaf / `23` primary** boxes | Attempting to explain *all* mechanism details + 4 workload pipelines + hardware stats in one figure |
| **2. Evaluation Metric Contamination** | **`0` hits med** (`P90 = 0`; only **`1/30 = 3.3%`** has `>= 2` hits) | **`10` PDF / `9` strict XML hits** (`NIAH`, `1959 GB/s`, `210 QPS`, `cuBLAS`, `2.51 TB/s`, 8 result cards) | Mixing §6 Evaluation results ("HOW FAST") into a §4/§5 Design figure ("HOW IT WORKS") |
| **3. Flat Typographic Hierarchy** | 4 distinct tiers: **`7.44 / 7.09 / 6.66 / 6.27 pt`**; multi-tier spread **`1.49 pt`** med | Collapsed to **`6.07 / 5.66 / 5.66 / 5.66 pt`** (spread **`0.41 pt`** — `3.6×` too flat!) | v7 `recommend_typography()` under-targeted `7.0/6.6/5.9/5.4 pt` and `fig3` squeezed all text into `9.8–10.5 px` |
| **4. Text-to-Box Border Scraping** | `v14_showcase` clean ref: `h_fill = 0.57`, `v_fill = 0.53`, `0%` severe crowding | **`16.9%` severe PDF crowding** (`v_fill_p90 = 0.87`, `v_pad = 0.4–1.0 pt`); **`23/72 (31.9%)` XML crowded** | Old `estimate_html_text_metrics()` used `line_height=1.18` & `char_w=0.50` (12–22% underestimate) and ignored `h_fill` + `whiteSpace=wrap` overflow |

---

## 1. Whole-Figure Cognitive Load & Information Budget

All PDF measurements below are normalized to exact printed inches (`7.0 in = 504 pt` for double-column `figure*`; actual printed width `3.0–4.5 in` for single-column `figure`).

### 1.1 Master Comparison Table (`N = 30` Accepted vs. v14 Figures)

| Metric | Accepted All (`N=30`) Med `[P25–P75]` (`P90`) | Accepted 2-Col Arch (`N=5`)* Med `[P25–P75]` | Accepted 1-Col (`N=23`) Med `[P25–P75]` | `v14_showcase` (Clean Ref) | `fig2` (v14 Bit-Grid) | `fig3` (v14 Pipeline) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Total Words (PDF)** | **`54.0`** `[45–65]` (`89`) | **`65.0`** `[55–82]` (`max 104`) | **`49.0`** `[40–57]` (`69`) | `133` *(XML: 115)* | `408`† *(XML: 341)* | **`370`** *(XML: 406)* |
| **Word Density (`words / in²`)** | **`5.9`** `[4.5–7.3]` (`10.8`) | **`4.3`** `[3.8–6.4]` (`max 7.4`) | **`5.7`** `[4.5–7.2]` (`10.5`) | **`6.8`** *(XML: 6.0)* | `16.0`† *(XML: 13.3)* | **`16.0`** *(XML: 17.7)* |
| **Leaf Text Boxes** | **`12.0`** `[8–14]` (`25`) | **`14.0`** `[13–25]` (`max 30`) | **`10.0`** `[8–13]` (`15`) | **`15`** *(XML: 9)* | `108`† *(98 grid cells)* | **`65`** *(XML: 72)* |
| **Primary Module Boxes** (`>=42×15pt`) | **`2.0`** `[0–5]` (`8`) | **`5.0`** `[2–8]` (`max 10`) | **`2.0`** `[0–3]` (`6`) | **`11`** *(XML: 9)* | `10` *(XML: 15)* | **`23`** *(XML: 26)* |
| **Eval Metric Hits** (`GB/s`, `NIAH`, `×`) | **`0.0`** `[0–0]` (`P90=0`) | **`0.0`** `[0–0]` (`max 0`) | **`0.0`** `[0–0]` (`P90=0`) | **`0`** | `2` (`3×`,`4×`; `0` strict) | **`10`** (`9` strict!) |
| **Ink Ratio** (non-white pixel frac) | **`0.42`** `[0.27–0.59]` (`0.70`) | **`0.50`** `[0.22–0.59]` (`max 0.62`) | **`0.40`** `[0.27–0.49]` (`0.70`) | `0.63` | `0.68` | **`0.75`** *(wall-to-wall)* |
| **Coarse Fg Occupancy** (`12px` grid) | **`0.78`** `[0.55–0.85]` (`0.90`) | **`0.73`** `[0.55–0.83]` (`max 0.87`) | **`0.78`** `[0.53–0.86]` (`0.90`) | `0.91` | `0.92` | **`0.94`** *(suffocating)* |
| **Subpanels** | `0` `[0–0]` (`P90=3`) | `0` (`max 0`) | `0` (`P90=2`) | `0` | `4` | `2` *(+4 sub-cards)* |

*\*Accepted 2-Col Arch (`N=5`) = `04_KimFS`, `06_DPAStore`, `12_MaxFrame`, `15_He`, `20_DeStefano`. The remaining 2 double-column figures in our 30-paper corpus (`01_Cheng` 6-panel compiler IR with `415` words / `140` micro cells; `08_HSPMD` 3-panel code+workflow with `343` words / `34` boxes) are multi-panel code/table diagrams — and even those two have **zero evaluation metrics** (`eval = 0`) and lower occupancy (`0.78–0.84`) than `fig3` (`0.94`).*
*†`fig2` is a **Bit-Grid / Memory-Layout diagram** (same archetype as VLDB FastLanes & `01_Cheng`): `98/108` leaf cells are uniform 1-word address slots (`x[0]..x[1023]`, `0%` 3-line cells, `0%` severe crowding). Gate 18 explicitly separates **Architecture/Pipeline** figures from **Bit-Grid/Table** figures (§4.3).*

### 1.2 The Goldilocks Breathing-Room Zone

Top-venue figures avoid *both* whitespace bloat and wall-to-wall suffocation:

- **Too Empty (Whitespace Bloat)**: `ink_ratio < 0.18` or `coarse_fg_occ < 0.45` — triggers Gate 13 (`whitespace_bloat_warning`).
- **Goldilocks Academic Print Zone**: **`ink_ratio ∈ [0.25, 0.62]`** (median `0.42–0.50`) and **`coarse_fg_occ ∈ [0.55, 0.85]`** (median `0.73–0.78`). Open white corridors (`18–28 px` gutters between zones, `12–16 px` gaps between peer modules) act as *implicit grouping* without needing heavy container borders!
- **Suffocating / Wall-to-Wall Overload**: `ink_ratio > 0.70` AND `coarse_fg_occ > 0.90` (like `fig3` at `0.75 / 0.94`). Every square inch is filled with tinted cards, sub-badges, and metrics, leaving zero eye-rest corridors.

### 1.3 The Design-vs-Evaluation Separation Law (`29/30 = 96.7%` Pure Mechanism)

Across all `N = 30` accepted top-venue design figures:
- **`27/30 (90.0%)`** contain **zero** evaluation numbers (`eval_metric_hits = 0`).
- **`29/30 (96.7%)`** contain **`< 2`** evaluation numbers (the sole exception with `>= 2` hits is `25_osdi26_schimmel_fig4`, an empirical bottleneck breakdown figure rather than a system architecture).
- **Hard Rule**: Design/Architecture figures (§3–§5) teach **HOW** (dataflow, memory layout, warp/thread mapping, control invariants). **NEVER** embed §6 benchmark result cards (`1959 GB/s`, `210 QPS`, `2.51 TB/s vs cuBLAS`, `100% NIAH`, `100% Recall`) inside a design figure — those numbers belong in §6 Evaluation plots/tables. Structural constants (e.g., `128B`, `1024-elem`, `32 lanes`, `4 planes`) are mechanism invariants and remain encouraged!

### 1.4 Whole-Figure Hard Budgets (v15 Targets)

| Diagram Class | Target Words | Hard Cap (Gate 18) | Target `words / in²` | Hard Cap `words / in²` | Primary Boxes Cap | Max `>=3`-Line Boxes | Max Eval Metric Hits |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Double-Col Architecture / Pipeline** (`7.0 in`) | `60–120` | **`<= 180`** | `4.0–7.5` | **`<= 10.5`** | **`<= 16`** *(ideal `6–12`)* | **`<= 12%`** *(ideal `0%`)* | **`<= 1`** *(ideal `0`)* |
| **Single-Col Architecture / Mechanism** (`3.33 in`) | `35–65` | **`<= 95`** | `4.5–8.0` | **`<= 11.0`** | **`<= 8`** *(ideal `3–6`)* | **`<= 12%`** *(ideal `0%`)* | **`<= 1`** *(ideal `0`)* |
| **Bit-Grid / Memory-Table Layout** (`fig2`, FastLanes) | `120–280` | **`<= 360`** | `8.0–13.5` | **`<= 15.0`** | **`<= 16`** *(excl. uniform micro cells)* | **`0%`** | **`<= 1`** *(ideal `0`)* |

---

## 2. Per-Component Text Budget & Line-Count Discipline

### 2.1 Empirical Line-Count Distribution (`N = 30` Accepted vs. v14)

| Metric | Accepted All (`N=30`) Med `[P25–P75]` | Accepted 2-Col Arch (`N=5`) Med `[P25–P75]` | `v14_showcase` | `fig2` (Bit-Grid) | `fig3` (Overloaded) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1-Line Boxes (%)** | **`64.0%`** `[40.0–87.5%]` | **`64.3%`** `[61.5–77.8%]` | `40.0%` | `75.0%` | **`38.5%`** *(collapsed!)* |
| **2-Line Boxes (%)** | **`30.0%`** `[2.9–38.5%]` | **`35.7%`** `[22.2–36.7%]` | `60.0%` | `25.0%` | `46.2%` |
| **`>= 3`-Line Boxes (%)** | **`0.0%`** `[0.0–10.0%]` | **`0.0%`** `[0.0–0.0%]` | **`0.0%`** | **`0.0%`** | **`15.4%`** *(10 cards!)* |
| **Words / Primary Box (Med)** | **`2.0`** `[0–5]` (`P90=9`) | **`3.5`** `[2–6]` | `5.0` | `3.0` | **`6.0`** *(3× overall med!)* |
| **Words / Micro Slot (Med)** | **`2.0`** `[1–2]` | **`2.0`** `[1–2]` | `2.0` | `2.0` | `4.0` *(2× med!)* |

> **Key Takeaway**: Across accepted double-column architectures, **100% of median boxes are 1 or 2 lines** (`64%` 1-line, `36%` 2-line, **`0%` 3+ lines**). The moment a diagram introduces `3+`-line paragraph cards (`fig3`: 10 cards, `15.4%`), vertical crowding spikes and the diagram reads like a PowerPoint slide instead of a systems paper figure.

### 2.2 Per-Component Strict Text Budget Table

| Component Role | Max Lines | Target Words (Hard Cap) | Max Chars / Line | Formatting Rule | Example (Good vs. Bad) |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **Zone / Section Header** (`Tier 1`) | **`1`** | `2–4` (`<= 6`) | `<= 32` | Bold title + optional `(§X.Y)`, left-aligned above thin hairline (`0` heavy box) | Good: `Warp-Fused Decode (§4)` · Bad: `Three-Stage Warp-Fused Bit-Plane Decode with Zero HBM Writeback` |
| **Primary Module Box** (`Tier 2 + 3`) | **`1–2`** *(hard cap `2`)* | `2–5` (`<= 8`) | `<= 22` | Line 1: bold `2–3` word noun; optional Line 2: `2–4` word mechanism tag (regular, `-0.7 pt` smaller, muted slate) | Good: `<b>Bit-Plane Loader</b><br/>128B Warp LDG` · Bad: 3-line card with 14 words & benchmark numbers |
| **Micro Slot / Grid Cell / Chip** (`Tier 3`) | **`1`** *(rarely `2` if `h >= 34 px`)* | `1–2` (`<= 3`) | `<= 12` | Monospace or clean sans; uniform cell width/height across arrays | Good: `E3 (3b)` or `x[0]` · Bad: `S1: T0..1 (k=4) / 66M L2-Res` in `79×27px` |
| **Edge / Arrow Label** (`Tier 4`) | **`1`** *(max `2` short)* | `1–3` (`<= 4`) | `<= 18` | Pure verb/data tag on white halo (`labelBackgroundColor=#FFFFFF`); zero full clauses | Good: `Top-k survivors` · Bad: `Prunes 99.85% of vectors before loading M2..3` |
| **Legend / Key Item** (`Tier 3/4`) | **`1`** | `1–3` (`<= 4`) | `<= 18` | Compact inline strip (`1` horizontal row, `<= 4` items) | Good: `Hot E+M0..1` · Bad: multi-sentence legend footnotes |

---

## 3. Fine-Grained 4-Tier Printed Font-Size Hierarchy (v15 Scale)

### 3.1 Empirical Printed Typography (`N = 30` Accepted vs. Current v14)

PyMuPDF glyph-level measurements across all `N = 30` accepted figures reveal **both** larger baseline legibility AND a distinct multi-tier typographic scale compared to v7/v14 defaults:

| Typography Tier | Accepted All (`N=30`) Med `[P25–P75]` | Accepted 2-Col Arch (`N=5`) Med `[P25–P75]` | Current `fig3` (v14) | Current `fig2` (v14) | Current `v14_showcase` | **v15 Target Printed `pt`** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tier 1: Zone / Panel Title** (Bold) | **`7.44 pt`** `[6.80–7.97]` | **`7.03 pt`** `[6.89–7.87]` | `6.07 pt` *(too small!)* | `6.07 pt` | `6.21 pt` | **`7.8 pt`** (`7.4–8.2 pt`) |
| **Tier 2: Primary Module Name** (Bold) | **`7.09 pt`** `[5.75–7.49]` | **`7.03 pt`** `[6.66–7.87]` | `5.66 pt` *(flat!)* | `5.72 pt` | `5.96 pt` | **`7.0 pt`** (`6.8–7.3 pt`) |
| **Tier 3: Subtitle / Micro Cell** (Reg) | **`6.66 pt`** `[5.61–7.44]` | **`7.03 pt`** `[6.66–7.87]` | `5.66 pt` *(flat!)* | `5.72 pt` | `5.66 pt` | **`6.3 pt`** (`6.0–6.6 pt`) |
| **Tier 4: Edge Label / Bit Ruler** (Reg/Ital) | **`6.27 pt`** `[5.31–7.31]` | **`6.66 pt`** `[6.33–7.87]` | `5.66 pt` *(flat!)* | `4.62 pt`* *(sub-5.5!)* | `5.66 pt` | **`5.8 pt`** (`5.5–6.2 pt`) |
| **Top-to-Bottom Spread (`T1 − T4`)** | **`1.49 pt`** med (`P75=2.86`)† | **`1.20 pt`** | **`0.41 pt`** *(flat soup!)* | **`0.40 pt`** *(excl. `<sub>`)* | **`0.61 pt`** | **`2.0 pt`** (`>= 1.2 pt`) |
| **Distinct Font-Size Tiers** (`0.5 pt` bins) | **`3.0`** `[2–4]` | **`3.0`** `[3–4]` | `3` *(all within `0.4pt`)* | `4` *(with `<sub>`)* | `3` | **`3–4`** (**hard cap `<= 4`**) |
| **Hard Legibility Floor (`P10`)** | **`5.64 pt`** med | **`6.00 pt`** | `5.66 pt` | `4.62 pt`* | `5.66 pt` | **`>= 5.5 pt`** *(excl. `<sub>`/`<sup>`)* |

*\*`fig2` contains 13 HTML `<sub>`/`<sup>` subscript tags, which Chromium renders at `~0.8×` (`5.72 × 0.8 = 4.62 pt`). Raising Tier 3 from `5.72 pt` to `6.3 pt` lifts subscripts cleanly above `5.0 pt` while keeping all regular text `>= 5.8 pt`.*
*†Computed over accepted figures with `>= 2` distinct tiers.*

### 3.2 Exact Draw.io `fontSize (px)` Conversion Table (v15)

Use `font_px = round(target_pt * canvas_w / slot_pt, 1)` (where `7.0 in = 504 pt`, ACM `sigconf_2col = 485 pt`, `3.33 in = 240 pt`, ACM `sigconf_1col = 236 pt`).

| Tier & Role | Target Printed `pt` | Font Weight & Color | **2-Col `880 px` → `7.0 in` (`0.573×`)** | **2-Col `880 px` → ACM `485 pt` (`0.551×`)** | **2-Col `960 px` → `7.0 in` (`0.525×`)** | **1-Col `440 px` → `3.33 in` (`0.545×`)** |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| **Tier 1 — Zone / Panel Header** | **`7.8 pt`** | Bold (`fontStyle=1`), Ink `#1E293B` | **`13.5 px`** | **`14.0 px`** | **`15.0 px`** | **`14.5 px`** |
| **Tier 2 — Primary Node Title** | **`7.0 pt`** | Bold (`fontStyle=1`), Ink `#1E293B` | **`12.0 px`** | **`12.5 px`** | **`13.5 px`** | **`13.0 px`** |
| **Tier 3 — Subtitle / Param / Micro Cell** | **`6.3 pt`** | Regular (`0`), Slate `#475569` (sub) / Ink (cell) | **`11.0 px`** | **`11.5 px`** | **`12.0 px`** | **`11.5 px`** |
| **Tier 4 — Edge Label / Bit Ruler / Legend** | **`5.8 pt`** | Regular (`0`) or Italic (`2`), Slate `#475569` | **`10.0 px`** | **`10.5 px`** | **`11.0 px`** | **`10.5 px`** |
| **Subcaption `(a) ... (b) ...`** | **`6.8 pt`** | Bold `(a)` + Regular, Ink `#1E293B` | **`12.0 px`** | **`12.5 px`** | **`13.0 px`** | **`12.5 px`** |

### 3.3 Exact Upgrade Patch for `drawio_toolkit.py` (`recommend_typography()`)

Current v7 `recommend_typography()` (`scripts/drawio_toolkit.py:166-186`) targets `7.0 / 6.6 / 5.9 / 5.4 pt` — producing flat `0.4–0.6 pt` hierarchies and sub-5.5 pt micro text. Upgrading to **v15 4-Tier Printed Hierarchy**:
- `header_px`: `font_px_for_printed_pt(7.8, canvas_w, slot_pt)` *(was `7.0`)*
- `title_px`: `font_px_for_printed_pt(7.0, canvas_w, slot_pt)` *(was `6.6`)*
- `body_px`: `font_px_for_printed_pt(6.3, canvas_w, slot_pt)` *(was `5.9`)*
- `micro_floor_px`: `font_px_for_printed_pt(5.8, canvas_w, slot_pt)` *(was `5.4` — guarantees zero `< 5.5 pt` drift!)*
- `subcaption_px`: `font_px_for_printed_pt(6.8, canvas_w, slot_pt)` *(was `6.5`)*
- **Hierarchy Audit Rule**: Every figure with `>= 2` text roles MUST satisfy **`t1_hdr_pt - t4_edge_pt >= 1.0 pt`** (ideal `1.5–2.2 pt`) AND **`distinct_fs_tiers <= 4`** (counting `0.5 pt` printed bins, excluding `<sub>`/`<sup>`).

---

## 4. Text-to-Box Breathing Margin Forensics & Engineering Spec for Gates 17–18

### 4.1 Empirical Breathing Margins (`h_fill`, `v_fill`, Padding)

| Cohort / Figure | `h_fill` Med (`P90`) | `v_fill` Med (`P90`) | `h_pad` Med (`pt`) | `v_pad` Med (`pt`) | Crowded (`%`) | Severe (`%`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Accepted 2-Col Arch (`N=5`)** | **`0.67`** (`0.73`) | **`0.66`** (`0.71`) | **`6.1 pt`** | **`2.6 pt`** | low | low |
| **Accepted All (`N=30`)** *(incl. 1-char grid slots)* | `0.73` (`0.86`) | `0.68` (`0.79`) | `5.5 pt` | `2.7 pt` | *skewed by 1-char slots* | — |
| **`v14_borderless_showcase` (Clean Ref)** | **`0.57`** (`0.62`) | **`0.53`** (`0.56`) | **`16.6 pt`** | **`6.3 pt`** | `6.7%` (1 pill) | **`0.0%`** |
| **`fig2_prismfloat_format` (Bit-Grid)** | `0.41` (`0.61`) | `0.72` (`0.78`) | `9.8 pt` | `1.6 pt` | `0.0%` | **`0.0%`** |
| **`fig3_fused_execution` (CROWDED!)** | `0.68` (**`0.80`**) | `0.70` (**`0.87`**) | `6.7 pt` | **`1.0 pt`** *(P10!)* | **`27.7%`** *(18/65)* | **`16.9%`** *(11/65)* |

**Design Target (Comfortable Academic Print Cushion)**:
- **Primary Module Boxes (`1–2` lines)**: target **`h_fill ∈ [0.45, 0.72]`**, **`v_fill ∈ [0.48, 0.72]`**, **`h_pad >= 8 px`** (`>= 4.5 pt`), **`v_pad >= 5 px`** (`>= 2.8 pt`).
- **Compact Micro Slots / Grid Cells (`1` line)**: target **`h_fill <= 0.80`**, **`v_fill <= 0.75`**, **`h_pad >= 4 px`** (`>= 2.3 pt`), **`v_pad >= 2.5 px`** (`>= 1.4 pt`).

### 4.2 Calibrated Deterministic XML Estimator: `estimate_text_box_fit()` & `recommended_box_size()`

Why did old `estimate_html_text_metrics()` (`line_height=1.18`, `char_w=0.50`) fail to catch `fig3`? Because Chromium/Draw.io renders Helvetica/Arial with:
1. **Per-character proportional glyph widths** (`narrow=0.28`, `punct/space=0.34`, `lower=0.52`, `digit=0.55`, `upper=0.66`, `wide/math=0.80`, `bold × 1.06`) — uppercase/math tokens like `16×64 Swizzle`, `B Act (SMEM)`, and `W00` are `18–25%` wider than `0.50 × fs`!
2. **Exact ink height without spurious 1-line leading**:
   $$\text{est\_h} = 1.08 \cdot \text{fs}_0 + \sum_{i=1}^{n-1} 1.32 \cdot \text{fs}_i$$
   *(For 1 line: `1.08 × fs`; for 2 lines: `2.40 × fs`; for 3 lines: `3.72 × fs`.)*
3. **Silent `whiteSpace=wrap` line-wrapping detection**: When `whiteSpace=wrap` is active and a line's `lw > w - max(4, sp_l + sp_r + icon_w)`, Draw.io wraps it into `ceil(lw / wrap_avail_w)` lines, which spikes `v_fill_wrap` past `0.95–1.30`!

**Cross-Validation vs. PyMuPDF Ground Truth (Exact Rendered PDF Glyphs)**:

| Cell (`fig2` / `fig3` / `v14_showcase`) | Box (`px`) | `fs` (`px`) | Est `h_fill` | **PyMuPDF GT `h_fill`** | Est `v_fill` | **PyMuPDF GT `v_fill`** | Abs Err |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `fig2: pl_1` (`E3 (3b) / 3L·384B`) | `92×30` | `9.9` | `0.41` | `0.40` | `0.79` | `0.79` | **`0.01 / 0.00`** |
| `fig2: gc_0_0` (`x[0]`) | `55×16` | `9.9` | `0.32` | `0.35` | `0.67` | `0.67` | **`0.03 / 0.00`** |
| `fig3: w2_gs` (`grid.sync / τK gate`) | `75×27` | `10.2` | `0.58` | `0.59` | `0.91` | `0.94` | **`0.01 / 0.03`** |
| `fig3: w3_sw_h` (`16×64 Swizzle`) | `72×18` | `9.8` | `0.96` | `0.91` | `0.59` *(wrap `1.31`!)* | `0.65` | **`0.05 / 0.06`** |
| `fig3: w1_k` (`K (COL) / Page 128`) | `57×27` | `9.8` | `0.68` | `0.73` | `0.87` | `0.87` | **`0.05 / 0.00`** |
| `fig3: w2_s1` (`S1: T0..1 (k=4) / 66M L2-Res`) | `79×27` | `9.8` | `0.82` | `0.80` | `0.87` | `0.87` | **`0.02 / 0.00`** |
| `v14: Prefix Router` (2-line card) | `160×44` | `9.8` | `0.66` | `0.63` | `0.53` | `0.56` | **`0.03 / 0.03`** |

**Recommended Auto-Sizing Helper (`recommended_box_size()`)**:
Given HTML `text`, `font_px`, `sub_font_px`, optional `icon_w` (default `0`), and `target_fill = 0.72` (primary card) or `0.78` (compact slot):
```python
def recommended_box_size(
    html_text: str,
    font_px: float,
    icon_w: float = 0.0,
    compact: bool = False,
) -> tuple[int, int]:
    fit = estimate_text_box_fit(html_text, w=1000.0, h=1000.0, font_px=font_px, icon_w=icon_w)
    h_pad_min = 6.0 if compact else 10.0   # px per side
    v_pad_min = 4.0 if compact else 7.0    # px per side
    max_hf    = 0.78 if compact else 0.72
    max_vf    = 0.75 if compact else 0.70
    rec_w = max(fit["est_w"] / max_hf, fit["est_w"] + 2.0 * h_pad_min) + icon_w
    rec_h = max(fit["est_h"] / max_vf, fit["est_h"] + 2.0 * v_pad_min)
    return int(math.ceil(rec_w / 2.0) * 2), int(math.ceil(rec_h / 2.0) * 2)
```
*Sanity check at v15 `880px` 2-col (`Tier 2 = 12px` bold, `Tier 3 = 11px` reg)*:
- 2-line primary card `<b>Warp Loader</b><br/>128B Coalesced` → `est_w ≈ 98 px`, `est_h ≈ 27.5 px` → **`recommended_box_size` = `136 × 42 px`** (`h_fill = 0.72`, `v_fill = 0.65`, `h_pad = 19 px`, `v_pad = 7.2 px` — crisp, airy, zero border scraping!).
- 1-line compact micro-cell `E3 (3b)` (`11px`, `compact=True`) → `est_w ≈ 40 px`, `est_h ≈ 11.9 px` → **`52 × 20 px`** (`v_fill = 0.60`, `v_pad = 4.0 px`).

### 4.3 Exact Threshold Spec for Gate 17 (`text_crowding_warning`) & Gate 18 (`information_overload_warning`)

#### Gate 17: `text_crowding_warning` (Replaces blind spots in old `cramped_container_warning`)
Evaluated on every **bordered/filled leaf vertex box** (explicitly excluding: text-only floating labels with `fillColor=none` & `strokeColor=none`; background zones with `verticalAlign=top && w >= 140 && h >= 90`; and small circular step badges with `ellipse && w <= 22 && h <= 22 && len(plain) <= 2`):
- **Warn Cell**: `h_fill > 0.85` **OR** `v_fill_wrap > 0.82` **OR** `v_pad < 2.0 px` **OR** (`len(plain) >= 3` and `h_pad < 4.0 px`).
- **Severe Cell**: `h_fill > 0.92` **OR** `v_fill_wrap > 0.88` **OR** `v_pad < 1.2 px` **OR** (`len(plain) >= 3` and `h_pad < 2.0 px`).
- **Gate 17 Fires (`text_crowding_warning = True`)** iff: **`len(severe_cells) >= 1`** **OR** **`len(warn_cells) / n_leaf > 0.15`**.
- **Output payload**: returns `crowded_cells` sorted by `max(h_fill, v_fill_wrap)` with `(id, text, w, h, h_fill, v_fill_wrap, h_pad, v_pad, rec_w, rec_h)` so the author gets exact pixel fixes!

#### Gate 18: `information_overload_warning` (Multi-Axis Cognitive Load + Eval Contamination)
First auto-detects **Bit-Grid / Memory-Table Archetype**: `is_grid_fig = (n_leaf >= 35 and frac(words <= 2 and n_lines <= 2) >= 0.65 and pct_3plus_line == 0)`.
Strict Evaluation-Metric Regex (`EVAL_STRICT_PAT`, avoids false positives on structural counts like `4× lanes` or generic words):
```python
EVAL_STRICT_PAT = re.compile(
    r"(\b\d+(?:\.\d+)?\s*(?:GB/s|TB/s|MB/s|QPS|GFLOP/s|TFLOP/s|ms|µs|us|ns)\b"
    r"|\b(?:NIAH|PPL|R@10|R@1|cuBLAS|FlashAttn|FlashAttention|vLLM|SGLang)\b"
    r"|\b\d+(?:\.\d+)?\s*[×x]\s*(?:speedup|faster|smaller|reduction|compress|saving|L2|HBM|bw|throughput)\b"
    r"|\b\d+(?:\.\d+)?\s*%\s*(?:acc|recall|drop|loss|gain|faster|smaller|saving|reduction)\b)",
    re.I,
)
```
**Gate 18 Fires (`information_overload_warning = True`)** if **ANY** sub-check triggers:
1. **Word Budget**: `total_words > 180` (2-col arch) / `> 95` (1-col arch) / `> 360` (bit-grid).
2. **Word Density**: `words_per_sqin > 10.5` (arch) / `> 15.0` (bit-grid).
3. **Primary Module Overload**: `n_primary_boxes > 16` (2-col arch, `w >= 70 && h >= 26`) / `> 8` (1-col arch).
4. **3+ Line Card Bloat**: `pct_3plus_line > 12.0%` (when `n_leaf >= 10`).
5. **Evaluation Metric Contamination**: `len(eval_hits) >= 2` (in any design figure!).
*(Bonus typography check for Gate 17/18 companion or upgraded `tiny_font_warning`: flag **`flat_hierarchy_warning`** if `t1_hdr_pt - t4_edge_pt < 0.8 pt`, or `min_printed_pt < 5.5 pt` excluding `<sub>`/`<sup>`.)*

### 4.4 Discrimination Matrix Across All 8 Existing `.drawio` Figures (0% False Positives on Clean Diagrams!)

| `.drawio` File | Archetype | Words / `w/in²` | Prim / `L3+` / Eval | **Gate 17 (`text_crowding`)** | **Gate 18 (`info_overload`)** | `T1−T4` Spread |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `ex1_llm_serving_arch.drawio` | Arch | `104` / `5.5` | `10` / `0%` / `0` | **PASS** (`0/10`, `sev=0`) | **PASS** | `1.90 pt` |
| `ex2_query_format_pipeline.drawio` | Pipeline | `100` / `6.0` | `9` / `33%` / **`2`** | **PASS** (`0/9`, `sev=0`) | **FAIL** (`eval=2`: `'0% Drop'`, `'3.8× BW'`) | `1.25 pt` |
| `ex3_multimodal_platform_arch.drawio` | Arch | `73` / `4.2` | `9` / `0%` / `0` | **PASS** (`0/14`, `sev=0`) | **PASS** | `0.71 pt` *(tune)* |
| `ex4_protocol_and_memory_map.drawio` | Proto+Map | `78` / `4.1` | `6` / `0%` / `0` | **PASS** (`1/16`, `sev=0`) | **PASS** | `1.42 pt` |
| `ex5_timeline_and_code_dag.drawio` | Time+DAG | `112` / `6.0` | `7` / `4%` / `0` | **PASS** (`1/23`, `sev=0`) | **PASS** | `1.07 pt` |
| `v14_borderless_showcase.drawio` | Arch | `115` / `6.0` | `9` / `0%` / `0` | **PASS** (`0/9`, `sev=0`) | **PASS** | `0.61 pt` *(upgrade)* |
| `fig2_prismfloat_format.drawio` | **Bit-Grid** | `341` / `13.3` | `15` / `0%` / `0` | **PASS** (`0/86`, `sev=0`) | **PASS** *(grid-aware!)* | **`0.40 pt`** *(upgrade!)* |
| **`fig3_fused_execution.drawio`** | **Pipeline** | **`406` / `17.7`** | **`26` / `14%` / `9`** | **FAIL (`23/72`, `sev=3`)** | **FAIL (ALL 5 sub-checks!)** | **`0.40 pt`** *(upgrade!)* |

### 4.5 Surgical Hit-List for Redesigning `fig3_fused_execution` (and Polishing `fig2`)

**All 23 Gate-17 Crowded Cells in Current `fig3_fused_execution.drawio`** (every single one fixed automatically when redesigned under v15 budgets & `recommended_box_size()`):
- **3 Severe Cells (`v_fill_wrap > 0.90` or `h_fill > 0.92`)**:
  1. `w3_sw_h` (`72×18px`, `'16×64 Swizzle'`): `hf = 0.96`, wraps to 2 lines (`vfw = 1.31`, `hpad = 1.5px`) → widen to `>= 96×24px` (or abbreviate `16×64 Swiz`).
  2. `w3_g00` (`20×24px`, `'W00'`): `hf = 0.93`, `hpad = 0.7px` (along with `w3_g01`, `w3_g10`, `w3_g11` at `20×24px`) → widen micro-tile cells to `>= 30×24px` (or label `00..11`).
  3. `w2_gs` (`75×27px`, `'grid.sync / τK gate'`): `vfw = 0.91`, `vpad = 1.3px` (PyMuPDF GT: `vf = 0.94`, `vpad = 0.4pt`!) → increase 2-line height from `27px` to **`>= 38–42px`**.
- **20 Warn Cells**:
  - `w3_act` (`70×20px`, `'B Act (SMEM)'`): `hf = 0.90`, `hpad = 3.3px`.
  - `w2_pr` (`152×16px`, `'99.85% Pruned (UB < τK−δ)'`): `hf = 0.85`, `h=16px`.
  - `w3_reg` (`70×42px`, 3-line `'{a0..a3} / BF16 Regs / 0 W-SMEM'`): `vfw = 0.87`.
  - **14 identical `27–28px`-tall 2-line boxes** (`in_hdr`, `in_se`, `in_m`, `in_esc`, `w1_k`, `w1_kt`, `w1_v`, `w1_vm`, `w2_s1`, `w2_ub`, `w2_sv`, `w2_m23`, `w2_top`, `w3_c`): ALL have `vf = 0.84–0.87` (`vpad = 1.7–2.2px` XML / `1.0pt` PDF). **Rule**: A 2-line box at `11–12px` MUST be **`>= 38–44 px` tall** — NEVER `27–28 px`!
- **All 9 Gate-18 Eval-Metric Contamination Hits to Remove from `fig3`**: Strip the entire right/bottom §6 metric cards (`NIAH`, `1959 GB/s`, `100% Recall`, `210 QPS`, `1.75× L2`, `cuBLAS`, `2.43 TB/s`, `2.51 TB/s`, `32×`/`16×` result badges) and replace with **clean mechanism flow** targeting **`<= 130` total words**, **`<= 12` primary modules**, **`0` 3-line cards**, **`0` eval metrics**, and **`>= 1.5 pt` typographic spread** (`13.5 / 12.0 / 11.0 / 10.0 px` on `880px` canvas).
- **Targeted Polish for `fig2_prismfloat_format.drawio`**: Already PASSES Gate 17 (`0/86`) and Gate 18 (`grid=True`). Upgrade only its flat typography (`9.8–10.5 px`, `0.40 pt` spread) to the v15 4-tier scale (`13.5 / 12.0 / 11.0 / 10.0 px`) so zone headers visibly anchor the 4 bands and subscripts stay comfortably `>= 5.0 pt`.

---

## 5. Six Actionable Top-Venue Composition Laws (Distilled from 9 Accepted Benchmarks)

Synthesized directly from our visually audited OSDI '26, OSDI '25, ICDE, and VLDB FastLanes exemplar figures:

1. **Law 1 — One Figure, One Thesis (Mechanism Only; Zero §6 Metric Pollution)**
   - *Exemplars*: `12_MaxFrame` (`51 words`, `4.3 w/in²`, `0 eval`, `13 leaf boxes`), `04_KimFS` (`82 words`, `7.4 w/in²`, `0 eval`, `100%` 1-line), `09_Quake` (`29 words`, `5.5 w/in²`, `0 eval`, `5 leaf boxes`).
   - *Rule*: Decide the **single structural question** the figure answers (e.g., *"How does a single warp unpack bit-planes directly into registers/MMA across KV, VecDB, and GEMM?"*). Cut every benchmark throughput card, speedup callout, and secondary edge case; move those to §6 tables/plots or prose.

2. **Law 2 — Open-Canvas Whitespace Corridors Replace Container Boxes**
   - *Exemplars*: `06_DPAStore` (`104 words`, `6.4 w/in²`, `ink=0.59`, `fg=0.83`), `02_ZENO` (`61 words`, `8.1 w/in²`, `ink=0.40`), `15_He` (`55 words`, `2.6 w/in²`, `ink=0.22`).
   - *Rule*: Group related stages using **spatial alignment + `20–28 px` clean white gutters + a single hairline or subtle borderless tint** (`fillOpacity <= 20%`, zero dashed border cage) rather than wrapping every subsystem in a thick boxed card. Keep `ink_ratio ∈ [0.25, 0.62]` and `coarse_fg_occ <= 0.85`.

3. **Law 3 — Strict 2-Line Ceiling & "Noun + Tag" Micro-Copy**
   - *Exemplars*: `04_KimFS` (`100%` 1-line), `07_SongLLC` (`70%` 1-line / `30%` 2-line / `0%` 3-line), `12_MaxFrame` (`62%` / `38%` / `0%`), `v14_borderless_showcase` (`40%` / `60%` / `0%`).
   - *Rule*: Never write prose sentences or 3-line bulleted cards inside diagram boxes. Every primary box is at most **2 lines**: `<b>2–3 Word Component</b>` (`Tier 2`) + optional `2–4 Word Mechanism Spec` (`Tier 3`, muted slate). Every micro-cell or edge label is **1 line** (`<= 3` words).

4. **Law 4 — Clear 4-Tier Typographic Contrast (`>= 1.5 pt` Spread, `<= 4` Tiers, `>= 5.5 pt` Floor)**
   - *Exemplars*: `02_ZENO` (`8.2 / 6.6 / 5.6 / 5.1 pt`), `12_MaxFrame` (`6.9 / 5.8 / 5.7 / 5.3 pt`), `08_HSPMD` (`7.4 / 7.4 / 7.4 / 5.5 pt`), `26_Teguia` (`10.1 / 8.0 / 8.0 / 6.7 pt`).
   - *Rule*: Readers scan a figure in 3 seconds: **Zone Titles (`7.8 pt`) → Primary Modules (`7.0 pt`) → Subtitles/Slots (`6.3 pt`) → Edge Labels (`5.8 pt`)**. Never flatten all text into a `0.4 pt` band; equally never exceed `4` distinct size tiers.

5. **Law 5 — Text-Driven Box Sizing (Size the Box to the Label, Never Cram the Label into a Pre-Fixed Grid)**
   - *Exemplars*: `05_MaoDeepEP` (`h_pad = 7.5 pt`), `09_Quake` (`h_pad = 5.4 pt`, `v_pad = 5.1 pt`), `12_MaxFrame` (`h_pad = 8.1 pt`, `v_pad = 5.5 pt`), `v14_borderless_showcase` (`h_pad = 16.6 pt`, `v_pad = 6.3 pt`).
   - *Rule*: Always compute container dimensions bottom-up via `recommended_box_size()` so `h_fill <= 0.72` and `v_fill <= 0.70` (`h_pad >= 8–10 px`, `v_pad >= 5–7 px`). If a 2-line module doesn't fit in a narrow column, **shorten the label or increase figure aspect ratio** — never shrink box height to `27 px` or drop font size below `10 px`!

6. **Law 6 — Concrete Visual Data Structures Beat Abstract Boxes (FastLanes / LLC / DeepEP Paradigm)**
   - *Exemplars*: **VLDB FastLanes** (exact lane-transposed `1024`-value matrix + bit-width slice), `07_SongLLC` (byte-addressed cacheline bitfields, `45 words`), `05_MaoDeepEP` (NVLink/RDMA GPU-lane communication strip, `52 words`).
   - *Rule*: Replace verbose verbal descriptions (e.g., a 3-line card saying *"16×64 Swizzle loads W-tiles into BF16 registers with 0 W-SMEM"*) with a **clean visual schematic** (a compact register strip or byte-rail with `<= 2`-word labels and crisp arrows). Visually showing the layout communicates 3× more insight in 1/3 the word count.
