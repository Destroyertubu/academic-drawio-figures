# Empirical Anti-Cartoon Aesthetic Calibration (OSDI / SIGMOD / VLDB / ICDE Vector Forensics)

> **Purpose**: Scientifically define what makes a systems/database figure look like an **authentic top-venue printed research paper** (OSDI, SOSP, SIGMOD, VLDB, ICDE) rather than a **"cartoonish" SaaS dashboard, Canva infographic, or PowerPoint slide deck**. Every threshold below is empirically calibrated via PyMuPDF vector/typography forensics on **30 real pure-vector architecture, pipeline, and memory-layout figures** from accepted papers, paired directly against **5 internal Draw.io control figures** (`ex1`–`ex3`, `fig2`, `fig3`).
>
> **Companion Visual Reference Set** (workspace directory, intentionally outside skill git repo):
> `/Users/gauss/正心以中修身以和/博士/科研/存储格式/ai_float_format_research/accepted_fig_benchmarks/` (12 cropped 220-DPI accepted PNGs + `vector_forensics_refined.json`), supplemented by 4 VLDB '23/'25 FastLanes figures in `paper/figures/ref_fastlanes/`.

---

## 1. Empirical Corpus & Vector Forensics Results (`N = 30` Accepted vs `N = 5` Draw.io Controls)

### 1.1 Corpus Composition
- **Accepted Top-Venue Corpus (`N = 30`, 100% pure vector, `0` raster images)**:
  - **OSDI 2026 (`24` figures from `22` papers)**: `cheng` Fig. 5 (MPK compiler), `huang-wenxuan` Fig. 3 (ZENO), `jiang-yapeng` Fig. 6 (Kairox), `kim-jongyul` Fig. 1 (FS architectures), `mao-ziming-uep` Fig. 3 (DeepEP GPU-NIC), `schimmelpfennig` Figs. 3–4 (DPA-Store), `song` Fig. 2 (LLC address mapping), `li-haoyang` Fig. 5 (HSPMD), plus 16 additional OSDI '26 system/workflow figures (`hu-kang`, `hu-weifang`, `he-baoding`, `kim-donghyun`, `li-tianyu`, `chen-luofan`, `chen-zhenqian`, `destefano`, `patel`, `qiang`, `ren` ×2, `teguia`, `tornow`, `wang-yuanqing`).
  - **OSDI 2025 (`5` figures from `4` papers)**: `Quake` Fig. 2 (Vector DB), `KV-Mesh` Fig. 5 (KV cache concat vs shift), `Mirage` Figs. 2 & 5 (GPU hierarchy & µGraph), `FuseLink` Fig. 4.
  - **ICDE (`1` figure)**: `MaxFrame-Pipeline` Fig. 4 (direct architectural counterpart to Draw.io control `ex3`).
  - **Visual-Only Reference (`4` PNGs)**: VLDB '23/'25 `FastLanes` Figs. 1, 3, 6, 7.
- **Internal Draw.io Controls (`N = 5`, measured with identical PyMuPDF script + direct XML parser)**:
  - `examples/ex1_llm_serving_arch.{pdf,drawio}`
  - `examples/ex2_query_format_pipeline.{pdf,drawio}`
  - `examples/ex3_multimodal_platform_arch.{pdf,drawio}`
  - `paper/figures/fig2_prismfloat_format.{pdf,drawio}`
  - `paper/figures/fig3_fused_execution.{pdf,drawio}`

### 1.2 Master Quantitative Forensics Table (PDF Vector Primitives + Direct Draw.io XML)

Color neutrality is measured by perceptual RGB chroma $C = \max(R,G,B) - \min(R,G,B)$ (where $R,G,B \in [0,1]$): **achromatic black/charcoal print ink** satisfies $C \le 0.04, L \le 0.35$ (`#000000`–`#333333`); **chromatic colored strokes/text** satisfy $C > 0.14$ (e.g., `#2F5577` steel blue $C=0.28$, `#8C4A32` terracotta $C=0.35$, `#2D6A4F` green $C=0.24$).

| Forensics Metric (PyMuPDF PDF Region, Caption Excluded) | **Accepted Top-Venue (`N=30`) Med [P10 – P90]** | **Draw.io Controls (`N=5`) Med (Mean)** | **Empirical Contrast & Print Signal** |
| :--- | :---: | :---: | :--- |
| **Rendered Stroke Width — Median (`pt`)** | **`0.68 pt`** `[0.33 – 0.98]` | `0.79 pt` (`0.78 pt`) | Top venues use crisp hairline `0.40–0.70 pt` (`0.75–1.0 px` Draw.io) |
| **Rendered Stroke Width — P90 (`pt`)** | **`0.72 pt`** `[0.33 – 1.12]` | `1.01 pt` (`1.03 pt`) | Controls have heavy `1.25–1.50 px` outer/accent outlines |
| **Achromatic Black/Charcoal Strokes (`C≤0.04, L≤0.35`)** | **`75.9%`** `[0.0% – 100.0%]` | **`0.0%`** (`0.0%`) | **Smoking gun**: 4 of 12 benchmarks are `100.0%` pure `#000`; controls use `0%` true neutral black (tinted slate `#1E293B` or colored borders) |
| **Chromatic Colored Strokes (`C > 0.14`)** | **`8.7%`** `[0.0% – 57.1%]` | **`50.0%`** (`45.5%`) | **`5.7×`** excess colored borders in controls (`48%–78%` in XML!) |
| **Rounded-Corner Box Share (`box_rounded_pct`)** | **`9.9%`** `[0.0% – 77.8%]` | **`45.5%`** (`42.9%`) | Half of accepted papers use **`0.0%`** rounded boxes (`rounded=0`); `ex1/ex2/ex3` use **`100%`** rounded boxes in XML |
| **Median Corner Radius (`pt`, when rounded)** | **`1.54 pt`** `[0.00 – 6.24]` | `2.00 pt` (`2.90 pt`) | Controls hit XML `arcSize = 6–8` med, up to **`22–50`** (pill cards!) |
| **Neutral Fill Area (White / Pure Light Gray, `C≤0.04`)** | **`85.4%`** `[23.0% – 99.2%]` | `82.5%` (`80.4%`) | Accepted figures stay `~85–95%` white/neutral ground |
| **Pastel Tinted Fill Area (`0.04 < C ≤ 0.18`)** | **`2.0%`** `[0.0% – 35.8%]` | **`15.8%`** (`18.7%`) | Controls blanket **`7.9×`** more area in pastel washes |
| **SaaS/PPT Colored Header Bars (`hdr_bars / fig`)** | **`0`** `[0 – 0]` *(29/30 = 0!)* | **`1`** (`3.6`; `fig2=6, fig3=9`) | **#1 Cartoon Trigger**: `96.7%` of accepted papers have **ZERO** colored header bars |
| **Pure Achromatic Black Text (`ch_black_pct`)** | **`100.0%`** `[63.4% – 100.0%]` | **`0.7%`** (`1.8%`) | Accepted papers print text in pure `#000000` ink |
| **Chromatic Colored Body Text (`C > 0.14`)** | **`0.0%`** `[0.0% – 31.9%]` | **`34.7%`** (`36.4%`) | **Canva/PPT Disease**: controls match text hue to box border (`20%–60%` in XML!) |
| **Bold Text Ratio (`ch_bold_pct`)** | **`18.7%`** `[0.0% – 51.9%]` | **`51.4%`** (`51.0%`) | **`2.8×`** over-bolded (`47%–83%` of cells bolded in Draw.io XML!) |
| **Cute Unicode Symbols (`★ ✓ ✗ ⚡ 🔥`)** | **`0`** `[0 – 0]` *(30/30 = 0!)* | `0` (`1.0`; `fig2=4, fig3=1`) | **`0 / 30`** accepted papers use decorative Unicode badges |

#### Direct Draw.io XML Forensics on the 5 Controls (Bridging PDF Metrics → Gate 16 XML Rules)

| Control `.drawio` File | `strokeWidth` Med / P90 (`px`) | `rounded=1` Share (`arcSize` Med / Max) | Chromatic Stroke (`C>0.14`) | Chromatic Text (`C>0.14`) | Bold Text Cells | SaaS Header Bars | Cute Badges |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `ex1_llm_serving_arch.drawio` | `1.35 / 1.50 px` | **`100.0%`** (`6.0 / 50.0`) | `48.1%` | `21.1%` | **`63.2%`** | `1` | `0` |
| `ex2_query_format_pipeline.drawio` | `1.15 / 1.45 px` | **`100.0%`** (`6.0 / 8.0`) | **`62.5%`** | `35.3%` | `29.4%` | `1` | `0` |
| `ex3_multimodal_platform_arch.drawio` | `1.15 / 1.35 px` | **`100.0%`** (`8.0 / 22.0`) | `35.0%` | `29.6%` | **`59.3%`** | `0` *(bubble pills)* | `0` |
| `fig2_prismfloat_format.drawio` | `0.90 / 1.45 px` | `7.5%` (`5.0 / 6.0`) | **`63.2%`** | `20.3%` | `46.6%` | **`6`** | **`4`** (`★`) |
| `fig3_fused_execution.drawio` | `1.00 / 1.25 px` | `2.4%` (`5.0 / 5.0`) | **`77.6%`** | **`59.5%`** | **`83.3%`** | **`9`** | **`1`** (`✓`) |

---

## 2. Visual Anatomy of the 12 Cropped Benchmarks (+ 4 VLDB FastLanes Figures)

All 12 benchmarks were cropped at 220 DPI to `ai_float_format_research/accepted_fig_benchmarks/` and visually audited alongside `ref_fastlanes/*.png` and our 5 controls:

| Benchmark PNG (`accepted_fig_benchmarks/`) | Venue / Paper | Rendered Stroke (`pt`) | Black / Color Stroke | Rounded % | Bold % / Color Text % | Key Non-Cartoon Craft Pattern to Emulate |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `01_osdi26_cheng_fig5_mpk_compiler.png` | OSDI '26 (MPK) | *(filled paths)* | `—` | `28.6%` | `35.0% / 0.0%` | Borderless pale stage tints (`strokeColor=none`) + compact linearized task table `(f)` |
| `02_osdi26_huang_zeno_fig3_arch.png` | OSDI '26 (ZENO) | `0.51 / 1.02` | **`81.8% / 10.9%`** | **`0.0%`** | `43.6% / 2.3%` | **Gold Standard Architecture**: Zone titles sit *above* thin dashed frames (0 header bars); sharp 0.5pt black boxes; crisp stacked white pages in `Mapping Store`; 1 muted blue accent only |
| `03_osdi26_jiang_kairox_fig6_overview.png` | OSDI '26 (Kairox) | `0.33 / 0.33` | `58.3% / 39.8%` | `0.0%` | `20.7% / 0.0%` | Ultra-fine `0.33pt` crisp linework; pure black text (`0%` colored); concrete timeline strip embedded |
| `04_osdi26_kim_fs_fig1_arch_compare.png` | OSDI '26 (Kim FS) | **`0.42 / 0.42`** | **`100.0% / 0.0%`** | **`0.0%`** | **`0.0% / 0.0%`** | **Gold Standard Borderless Layering**: 0 outer boxes — only 2 thin horizontal black rules (`User / Kernel / Device`); 100% sharp white vs 1 single teal accent; 0% bold |
| `05_osdi26_mao_uep_fig3_gpu_comm.png` | OSDI '26 (DeepEP) | `0.50 / 0.50` | **`100.0% / 0.0%`** | `0.0%` | **`0.0% / 0.0%`** | Borderless swimlane rows (`CPU / GPU / NW`); hairline 0.5pt black strokes around pale semantic tokens (`C/P/R`); zero bold, zero colored text |
| `06_osdi26_schimmel_dpastore_fig3_arch.png` | OSDI '26 (DPA-Store) | `0.70 / 0.70` | `22.5% / 32.0%` | `0.0%` | `38.2% / 47.4%` | **Gold Standard Stacked Data Structures**: Sharp white `Inner`/`Leaf` tree nodes + offset light-gray stacked cards + stacked ring queues; subtle watermark zone labels (`NIC DRAM`/`Host DRAM`), 0 header bars |
| `07_osdi26_song_llc_fig2_mem_layout.png` | OSDI '26 (Song LLC) | **`0.42 / 0.42`** | **`100.0% / 0.0%`** | **`0.0%`** | **`8.2% / 0.0%`** | **Gold Standard Hardware Layout**: 100% sharp right angles, `0.42pt` pure black ink, borderless pale cream band holding 3 concrete `Way×Set` grids + braces, 1 single traced green cell |
| `08_osdi26_li_hspmd_fig5_workflow.png` | OSDI '26 (HSPMD) | `0.69 / 0.92` | `69.2% / 0.0%` | `0.0%` | **`0.1% / 27.1%`** | **Gold Standard Engineering Icons**: Tiny monochrome thin-line (`0.7pt` pure black) `User`/`Planner`/`Gear` glyphs — zero color fill inside icons; code snippet cleanly paired with graph |
| `09_osdi25_quake_fig2_vecdb_arch.png` | OSDI '25 (Quake) | `0.71 / 1.42` | **`100.0% / 0.0%`** | **`0.0%`** | `85.5% / 0.0%` | 100% pure black-and-white vector blueprint (0 colored fills, 0 rounded boxes); concrete geometric partition bars replace clipart |
| `10_osdi25_kvmesh_fig5_kv_layout.png` | OSDI '25 (KV-Mesh) | `0.60 / 0.60` | `72.4% / 27.6%` | `80.0%` | `18.3% / 0.0%` | Borderless light-gray (`#EAEAEA`) step columns with plain black titles *above* the zone; sharp white memory cells with thin 2-hue KV strips |
| `11_osdi25_mirage_fig2_gpu_mem.png` | OSDI '25 (Mirage) | `0.40 / 0.40` | `0.0% / 100.0%` | `0.0%` | **`0.0% / 0.0%`** | Ultra-clean flat sharp rectangles (`0.40pt`), 0% bold, 0% rounded, clean right-hand legend |
| `12_icde_maxframe_fig4_arch.png` | ICDE (MaxFrame) | `0.63 / 0.72` | `43.2% / 52.3%` | `0.0%` | `35.1% / 0.0%`* | **Direct A/B Control vs `ex3`**: Uses **pure monochrome dark icons** (zero colored clipart fill!), crisp micro-radius (`arcSize ≈ 3–4`), thin `0.63pt` strokes, and pure dark neutral text |
| `ref_fastlanes/01..04_fls*.png` | VLDB '23/'25 | `~0.5–0.8` | Black + 1 Red | **`0.0%`** | Low / `0.0%` | 100% sharp right-angle bit/byte grids (`0%` rounded, `0` header bars, `0` icons), concrete byte indices `0..31`, crisp thin arrows with explicit offset traces |

*\*Note on `12_icde_maxframe_fig4_arch.png`: PyMuPDF logged `#1E293B` slate text (`C=0.11`) as non-pure-black in Pass 1, while chroma-accurate Pass 2 confirms `0.0%` chromatic text (`C > 0.14`) — strictly dark ink, unlike `ex3`'s green/brown tinted text!*

### Direct Case Study: Why `ex3_multimodal_platform_arch.png` Looks "Cartoonish" vs Real `12_icde_maxframe_fig4_arch.png`
Comparing these two nearly identical architectures side by side isolates the cartoon effect cleanly:
1. **Icons**: `12_MaxFrame` draws its table, music note, photo, camera, database, cloud, and cube in **strict monochrome dark charcoal ink (`#1F2937`) with zero colored fills**. `ex3` fills the music note green, the mountain/sun yellow-tan, the cloud mint-green, and the cubes green/gold with thick dark outlines — instantly turning a systems figure into a children's app icon pack.
2. **Corner Radii & Strokes**: `12_MaxFrame` uses subtle `0.63 pt` borders with tight micro-corners (`arcSize ≈ 3–4`); `ex3` inflates outer containers into huge bubble pills (`arcSize = 15–22`) with `1.15–1.35 px` thick outlines.
3. **Text Color & Weight**: `12_MaxFrame` prints every module label (`pandas-style DataFrame`, `Python UDF`, `CPU Container`) in crisp **regular-weight dark ink**; `ex3` colors the text green inside green-bordered boxes (`Python UDF`) and brown inside brown-bordered boxes (`AI Function`, `GPU Pod`) and bolds `59.3%` of all cells.

---

## 3. The 7 Root Pathologies of "Cartoon / SaaS PPT Look"

Ranked by visual impact observed across the 30 accepted papers vs 5 Draw.io controls:

1. **Pathology 1 — Web/SaaS Colored Header Strips with Embedded Tiny Icons** (`96.7%` absent in accepted OSDI/ICDE vs `1–9` per figure in `ex1`, `fig2`, `fig3`).
   - *Symptom*: Rounded tinted bar across the top of a container (`[⚡ On-Chip PrismTileCursor]`, `[▦ Four Register-Fused Pipelines]`) mimicking a Notion/Bootstrap UI card.
   - *Print Fix*: Remove colored header strips completely. Place plain/bold `#111111` title text directly **above** the zone (`02_ZENO`, `10_KVMesh`) or use `add_clean_section_header()` with a white/transparent background and a hairline `0.75–0.85 px` bottom rule.
2. **Pathology 2 — Chromatic Borders Replacing Achromatic Black/Charcoal Ink** (Accepted med `75.9%` pure black strokes & only `8.7%` chromatic vs Controls `0.0%` pure black & `48%–78%` chromatic in XML).
   - *Symptom*: Every blue box has a thick steel-blue border (`#2F5577`), every coral box has a thick terracotta border (`#8C4A32`), creating a pastel-outlined toy aesthetic.
   - *Print Fix*: Default **all structural strokes to pure achromatic ink (`#111111`–`#222222`, or `#1F2937` max)** — even around pale tinted fills (`02_ZENO`, `04_Kim`, `05_Mao`, `07_Song`, `10_KVMesh`). Reserve chromatic strokes exclusively for active runtime/control-flow arrows or 1 highlighted trace path (`<= 25%` of all strokes).
3. **Pathology 3 — Chromatic Body Text Matching Container Hue** (Accepted med **`0.0%`** colored text, `100.0%` black ink vs Controls **`34.7%`** PDF / `20%–60%` XML).
   - *Symptom*: Blue bold text inside blue boxes, brown bold text inside pink boxes (`ex1`, `ex3`, `fig2`, `fig3`).
   - *Print Fix*: Set **95–100% of text to `#000000` or `#111111`** (`#4B5563` only for secondary subtle annotations). Never match body text hue to its enclosing fill/border.
4. **Pathology 4 — Bubble Rounded Corners (`arcSize >= 10`)** (Accepted med `9.9%` rounded, `50%` of papers `0.0%` rounded vs `ex1/ex2/ex3` `100%` rounded with `arcSize` up to `22–50`).
   - *Symptom*: Pill-shaped modules and soft-cornered outer panels reminiscent of mobile app wireframes.
   - *Print Fix*: Default to **sharp right angles (`rounded=0`)** for all bit/byte layouts, memory grids, hardware blocks, tables, and stacked cards (`02_ZENO`, `04_Kim`, `06_DPAStore`, `07_Song`, `09_Quake`, `FastLanes`). Allow at most subtle micro-rounding **`arcSize <= 4`** (never `>= 10`) only on soft logical processes or API pills.
5. **Pathology 5 — Heavy Strokes (`>= 1.3 px`) & Chunky Default Arrowheads (`endSize >= 6`)** (Accepted rendered med `0.68 pt`, P90 `0.72 pt` vs Draw.io XML `1.15–1.50 px` and unspecified `endSize=6`).
   - *Symptom*: Thick marker-pen outlines and oversized triangular arrowheads that crowd tight diagrams.
   - *Print Fix*: Set Draw.io base structural `strokeWidth = 0.80–0.95` (renders at `~0.55–0.68 pt` on a 7 in column!), edge `strokeWidth = 0.85–1.00`, and crisp compact arrowheads **`endSize = 4`–`5`** (`endArrow=block` or `classic`, `endFill=1`).
6. **Pathology 6 — Over-Bolding Flattening Visual Hierarchy** (Accepted med `18.7%` bold vs Controls `51.4%` PDF / up to `83.3%` XML cells).
   - *Symptom*: Every box label, metric, and subtitle is bolded, eliminating typographic contrast.
   - *Print Fix*: Use **Regular weight (`fontStyle=0`)** for all body labels, table cells, register names, and arrow labels. Restrict **Bold (`fontStyle=1`)** strictly to section/panel titles and primary module headings (target **`<= 30%`** of text cells bolded).
7. **Pathology 7 — Multi-Color Thick-Stroke Cartoon Clipart & Cute Unicode Badges** (`0 / 30` accepted papers use `★ ✓ ✗ ⚡`; `0 / 16` use multi-color clipart).
   - *Symptom*: Filled green clouds, colored music notes, award ribbons, thick cartoon block arrows, and `★` / `✓` / `⚡` badges inside technical text.
   - *Print Fix*: Ban all decorative Unicode symbols (`★ ✓ ✗ ⚡ 🔥 🎯`). Follow `08_HSPMD` and `12_MaxFrame`: all icons must be **monochrome fine-line engineering glyphs (`0.8–1.0 px` `#111827`/`#1F2937` stroke, crisp geometric silhouette, zero multi-color fills)** or **pure geometric stacked structures** (`02_ZENO` / `06_DPAStore`: sharp white offset cards with thin black stroke + optional single subtle neutral/muted tint).

---

## 4. Calibrated Engineering Specification for `drawio_toolkit.py` (`Law 15` & `Gate 16`)

### 4.1 Empirically Calibrated `academic_print` Default Style Table

Use these exact defaults in `drawio_toolkit.py` (`get_academic_print_style()`, `add_boundary_frame()`, `add_box()`, `add_stacked_module()`, `add_borderless_zone()`, `add_clean_section_header()`, `add_edge()`):

| Style Parameter | Legacy Cartoon Default (`ex1–ex3`, old `fig2/3`) | **Calibrated `academic_print` Default (OSDI/VLDB/SIGMOD)** | Calibration Anchor (`N=30` + `N=44` Framing Audit) |
| :--- | :--- | :--- | :--- |
| Primary Structural & Domain Stroke Color | Colored (`#2F5577`, `#8C4A32`) / Slate `#1E293B` | **`#1F2937` / `#111827` solid (`0.85–0.90 px`) or `#64748B` dashed (`add_boundary_frame`)** | `75.9%` med (`100%` P90) achromatic ink; **`18/20` (`90%`)** framed Systems figs are achromatic |
| Structural Box `strokeWidth` | `1.2–1.6 px` | **`0.85–0.90 px`** (range `0.75–1.00 px`) | Rendered `0.68 pt` med (`0.42–0.72 pt`) |
| Stacked Module `strokeWidth` & `arcSize` | `1.15–1.5 px`, `arcSize=7–12` | **`0.85 px`**, **`rounded=0`** (sharp `arcSize=0` or max `2`) | `02_ZENO` & `06_DPAStore` sharp stacked white cards |
| Borderless Zone `arcSize` | `8–15` (soft pill panel) | **`0`–`3`** (clean crisp subtle wash `#F5F6F8`, `strokeColor=none`) | `07_Song` & `10_KVMesh` sharp pale ground |
| General Box & Domain Frame `rounded` / `arcSize` | `rounded=1;arcSize=6–22` | **`rounded=0`** default (`arc_size=0..4` on `add_boundary_frame`, max `<= 6` for soft domains) | `9.9%` med rounded; `1.54 pt` med radius; zero `arcSize >= 10` bubbles |
| Connector Edge `strokeWidth` & `endSize` | `1.3–2.0 px`, `endSize=6` (default) | **`0.90–1.00 px`**, **`endSize=4.5`** (`4–5`), `#1F2937` ink | Crisp hairline flows (`02`, `04`, `05`, `07`) |
| Body Text Color & Weight | Colored (`#2F5577`/`#8C4A32`), `fontStyle=1` (`51–83%` bold) | **`#111111` pure black ink**, **`fontStyle=0` (Regular)**; Bold headers only (`<= 30%`) | `100.0%` black text med; `18.7%` bold med |
| Panel / Domain Header | Colored rounded bar + tiny icon (`add_titled_group`) | **`add_clean_section_header()`** or `add_boundary_frame(..., title_pos="top_left_inset"\|"top_outside"\|"top_border_pill")` | **`44 / 44` (`100%`)** audited Systems/DB figs have **`0` colored SaaS header bars** (`29/30` in `N=30`) |
| Semantic Color Budget | Colored border + pastel fill + colored text + colored icon | **Pure white/neutral ground (`>= 80%` area)** + thin black border + **max 1–2 muted semantic fills** (`C <= 0.18`) or single-hue highlight trace | `85.4%` med neutral fill area |
| Custom SVG Icon Spec (`icon_library.py` / Iconify) | Multi-color duotone fills + `1.6–2.0 px` thick rounded strokes | **Monochrome thin-line (`0.85–1.1 px` `#111827`/`#1F2937`, `stroke-linecap="square/round"`, max 1 subtle tint wash `opacity<=0.18` or pure white fill)** | `08_HSPMD`, `12_MaxFrame`, IBM Carbon / Lucide thin / Tabler thin |

### 4.2 Exact Specification for **Gate 16 (`cartoon_look_warning`)** in `drawio_toolkit.py`

Gate 16 should parse the `.drawio` XML cells directly (deterministic, zero external dependencies) and compute **6 concrete cartoon-look indicators**, triggering `cartoon_look_warning = True` when **any critical trigger fires OR `cartoon_score >= 2`**:

| Sub-Check ID | Exact XML Detection Rule (on `mxCell` vertices & edges) | **PASS Band (Academic Print)** | **WARN / Trigger Threshold** | Validation on 5 Legacy Controls (`ex1–3`, `fig2–3`) |
| :--- | :--- | :---: | :---: | :--- |
| **`C1_saas_header_bar`** *(Critical)* | Any vertex with `w >= 110`, `14 <= h <= 34`, `w/h >= 4.0`, colored/tinted `fillColor` (`C > 0.04` & `L < 0.93`) sitting flush at top (`dy <= 6`) of a larger container (or carrying a title icon + `swimlane` tinted header) | **`0`** | **`>= 1`** (+2 pts, auto-triggers!) | **Flags `ex1 (1)`, `ex2 (1)`, `fig2 (6)`, `fig3 (9)`** |
| **`C2_bubble_corners`** *(Critical)* | Any structural box (`w >= 24, h >= 16`, non-ellipse) with `rounded=1` AND `arcSize >= 10` (or `rounded=1` share **`> 55%`** of all boxes with `arcSize >= 6`) | `arcSize <= 4`, rounded share `<= 35%` | `max_arcSize >= 10` OR (`rounded_pct > 55%` & `med_arcSize >= 6`) (+2 pts) | **Flags `ex1 (100%, max=50)`, `ex2 (100%, med=6)`, `ex3 (100%, max=22)`** |
| **`C3_chromatic_border_spam`** | Fraction of stroked non-edge vertices whose `strokeColor` has RGB chroma `C > 0.14` (excluding thin accent bars `w<=4` or `h<=4`) | **`<= 30%`** (target `0–15%`) | **`> 40%`** (+1 pt; `> 60%` = +2 pts) | **Flags `ex1 (48%)`, `ex2 (63%)`, `fig2 (63%)`, `fig3 (78%)`** |
| **`C4_chromatic_body_text`** | Fraction of text-bearing vertices whose `fontColor` has RGB chroma `C > 0.14` | **`<= 12%`** (target `0–5%`) | **`> 18%`** (+1 pt; `> 30%` = +2 pts) | **Flags `ex1 (21%)`, `ex2 (35%)`, `ex3 (30%)`, `fig2 (20%)`, `fig3 (60%)`** |
| **`C5_heavy_stroke_or_overbold`** | Median vertex `strokeWidth > 1.15 px` OR P90 `strokeWidth >= 1.6 px`, OR bold text-cell ratio **`> 45%`** (with `>= 8` text cells) | `sw_med <= 1.0 px`, `bold_pct <= 35%` | `sw_med > 1.15 px` OR `bold_pct > 45%` (+1 pt) | **Flags `ex1 (1.35px, 63%)`, `ex3 (59%)`, `fig2 (47%)`, `fig3 (83%)`** |
| **`C6_cute_unicode_or_fat_arrow`** | Presence of decorative Unicode symbols (`★☆✓✔✗✘⚡🔥🎯📌💡`) in any cell `value`, OR median edge `endSize >= 6.5` | **`0`** cute symbols, `endSize <= 5.5` | `cute_symbols >= 1` (+1 pt) OR `endSize_med >= 6.5` (+1 pt) | **Flags `fig2 (4 ★)`, `fig3 (1 ✓)`** |

**Calibration Cross-Check (Zero False Negatives on Controls, Zero False Positives on Accepted Standards)**:
- All **5/5 legacy controls** score **`3–6` points** (`ex1`: C1+C2+C3+C4+C5 = 7 pts; `ex2`: C1+C2+C3+C4 = 6 pts; `ex3`: C2+C4+C5 = 4 pts; `fig2`: C1+C3+C4+C5+C6 = 7 pts; `fig3`: C1+C3+C4+C5+C6 = 8 pts) → **100% accurately caught by Gate 16**!
- A diagram built with the calibrated `academic_print` preset (`0` SaaS header bars, `rounded=0` / `arcSize <= 4`, `#1F2937` `0.85 px` strokes, `#111111` Regular body text with `<= 30%` Bold headings, `endSize=4.5`, `0` cute symbols, `<= 25%` chromatic highlight strokes) scores **`0` points** → **100% clean PASS**, matching the empirical distributions of `02_ZENO`, `04_Kim`, `05_Mao`, `07_Song`, `08_HSPMD`, `09_Quake`, `12_MaxFrame`, and `VLDB FastLanes`!

> **Note for `drawio_toolkit.py` (`#111` & v16 Framing Alignment)**: Stacked structures (`02_ZENO`, `06_DPAStore`) and ground washes (`07_Song`, `10_KVMesh`) use sharp or micro-rounded corners (`arcSize = 0–3`) and hairline strokes (`0.80–0.95 px`), and our `N = 44` follow-up study ([adaptive-framing-and-boundaries.md](./adaptive-framing-and-boundaries.md)) confirms **outer hardware/node/phase frames (`add_boundary_frame`, `F1/F2/F3`, `depth <= 2`) pass Gate 16 at `cartoon_score = 0`** whenever strokes stay achromatic/hairline (`0.85–1.0 px`) with zero full-width SaaS header bars (`0/44`)!
