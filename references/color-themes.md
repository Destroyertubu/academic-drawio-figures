# Whole-Paper Unified Color Themes, Strict `<= 2`-Hue Diagram Presets, Crameri Scientific Colormaps & CVD/Medium Profiles (v17 — 信·达·雅)

Visual comparison gallery: inspect [examples/theme_gallery.png](../examples/theme_gallery.png) (100% pure-vector PDF: [examples/theme_gallery.pdf](../examples/theme_gallery.pdf)).  
Single source of truth: [scripts/palette_themes.py](../scripts/palette_themes.py).

> [!IMPORTANT]
> **v12 Strict `<= 2`-Hue Diagram Law**: The 12 families below are a **whole-paper & multi-series Matplotlib library** (`get_series_cycle(n)`). **NEVER mix `>= 3` hue sectors (e.g., red + yellow + blue + green) inside ONE Draw.io figure!** Every Draw.io diagram MUST lock a strict 1-Hue or 2-Hue preset via `FP = get_figure_palette("steel_coral" | "teal_amber" | "blue_amber" | "blue_teal" | "indigo_amber" | "mono_blue" | "mono_teal")` on a ~75–85% neutral white/stone/slate canvas (enforced automatically by Gate #13 `hue_clutter_warning`).

| Preset Name | Primary Hue (Tonal Ladder) | Single Accent / Alert Hue | Hue Sectors | Recommended Figure Types |
| :--- | :---: | :---: | :---: | :--- |
| **`steel_coral`** *(Default)* | `blue` (`pri_lt`→`pri_mid`→`pri_ln`→`pri_dk`) | `coral` / `red` *(same `red_coral` sector!)* | `2` | Architectures, Baseline-vs-Ours contrasts, timelines, eviction/pruning cuts |
| **`teal_amber`** | `teal` | `amber` | `2` | Modern cloud/streaming platforms + single focal optimizer/policy accent |
| **`blue_amber`** | `blue` | `amber` | `2` | Compute planes + focal policy/attention callout (no red alerts) |
| **`blue_teal`** | `blue` | `teal` | `2` | Calm cool-analogous dual-tier or dual-mode format diagrams |
| **`indigo_amber`** | `indigo` | `amber` | `2` | Graph/IR/compiler/ML architectures with warm focal accent |
| **`mono_blue`** | `blue` | *(neutral `slate` only)* | `1` | Single-column wire/byte layouts, mathematical schematics, dense tables |
| **`mono_teal`** | `teal` | *(neutral `slate` only)* | `1` | Single-column storage/index layouts & relational pipelines |

---

## 1. Why Whole-Paper Unified Color Harmony Matters (Zero Contrast Shock!)

A frequent visual flaw in academic manuscripts is **cross-figure dissonance**: Draw.io architecture diagrams on page 3 use pale dusty pastels (`HSV sat = 0.08–0.15`), while Matplotlib evaluation charts on pages 7–11 jump abruptly to neon Tailwind or Matplotlib default colors (`HSV sat = 0.80–1.00`, e.g., `#1f77b4`, `#ff7f0e`, `#DC2626`, `#C87D28`). Flipping between pages creates a jarring visual shock and makes the manuscript look stitched together from different authors.

In **v11**, **Draw.io architecture & mechanism diagrams**, **all 111 Morandi duotone SVG icons across 9 categories**, and **all Matplotlib experimental plots** derive from **ONE active whole-paper theme** and **ONE continuous 6-stop perceptual HSL tonal ramp** per color family:

| Tonal Stop | Key in `PALETTE` | Key in `EXP_PALETTE` | Target Lightness (`L`) | Target HSV Sat | Role Across the Paper |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Wash** | `<fam>_lt` | `<fam>_lt` | `0.950` | `0.03–0.05` | Draw.io soft zones, Matplotlib CI bands & shaded regions (`axvspan`) |
| **Arch Fill** | `<fam>_mid` | `<fam>_mid` | `0.885` | `0.06–0.12` | Draw.io box fills, group headers, 111 duotone icon inner fills |
| **Soft Border** | `<fam>_ln` | `<fam>_ln` | `0.748` | `0.18–0.28` | Draw.io borders, fallback/secondary Matplotlib bars, muted hatches |
| **Plot Fill** | `<fam>_bar` | `<fam>` | `0.50–0.60` | `0.31–0.59` | Matplotlib bar fills, scatter markers, stacked area fills (**zero shock!**) |
| **Line / Arrow** | `<fam>` | `<fam>_line` | `0.39–0.48` | `0.41–0.68` | Draw.io arrows & accent stripes **AND** Matplotlib curves/strokes (exact hex match!) |
| **Deep Ink** | `<fam>_dk` | `<fam>_dk` | `0.26–0.33` | `0.42–0.62` | Matching high-contrast headings, crisp card borders, bar-top callout numbers |

**Zero-Shock Guarantee**: Every hue shares the **exact same hue angle** from Draw.io `mid` → Matplotlib `bar` → shared `main` curves/arrows → `dk` text, with a gentle saturation bridge (`~0.08 → ~0.42 → ~0.52`, never `0.08 → 0.90`!).

---

## 2. One-Line Whole-Paper Theme Switching & Cross-Figure Auditor

Lock **one theme** for the entire paper once (either in Python or via environment variable):

```python
# Option A: Python API (call at top of BOTH Draw.io and Matplotlib figure scripts)
from palette_themes import set_paper_theme, get_series_cycle, audit_paper_color_harmony
set_paper_theme("morandi_sigmod")  # Switches Draw.io + 111 icons + Matplotlib simultaneously!

# Option B: Shell / Makefile environment variable (locks every script in a build!)
# export ACADEMIC_FIG_THEME=nordic_slate

# Option C: Draw.io CLI
# python3 drawio_toolkit.py --list-themes
# python3 drawio_toolkit.py --theme nordic_slate --validate-and-export fig.drawio --pdf fig.pdf
```

### Multi-Series Palette Cycle (Up to 12 Harmonious Series!)
When a plot compares 6–12 engines, layers, workloads, or ablations, pull directly from `get_series_cycle(n, kind="bar"|"line")` instead of inventing ad-hoc colors:
```python
from palette_themes import get_series_cycle
bar_colors  = get_series_cycle(8, kind="bar")   # 8 mutually distinct harmonized bar fills
line_colors = get_series_cycle(8, kind="line")  # Exact darker companion curves for razor contrast
```

### Automated Cross-Figure Whole-Paper Harmony Audit
After exporting all Draw.io + Matplotlib PDFs for a manuscript, verify zero contrast shock across the entire paper:
```python
from palette_themes import audit_paper_color_harmony
rep = audit_paper_color_harmony(["figures/fig1_arch.pdf", "figures/fig2_eval.pdf", ...], theme_name="morandi_sigmod")
assert not rep["contrast_shock_warning"], rep
```
Pass gates: `neon_outliers == []` (zero colors with HSV `sat > 0.78`), `sat_gap_eval_minus_arch <= 0.48`, and `theme_match_pct >= 80%`.

---

## 3. How to Pick One of the 6 Curated Themes

| Theme Key | Personality & Canvas Tone | Plot `bar` HSV Sat | Recommended Venues / Style Precedents |
| :--- | :--- | :---: | :--- |
| **`morandi_sigmod`** *(Default)* | Warm stone neutral + dusty mineral hues; classic scholarly calm | `0.31–0.48` | **SIGMOD, VLDB, OSDI, SOSP, EuroSys** (all-around safest default) |
| **`nordic_slate`** | Crisp cool glacial canvas + fjord blue, pine teal & lingonberry | `0.31–0.50` | **VLDB, RetroInfer/PDX style, EuroSys, ASPLOS, ISCA** |
| **`editorial_nature`** | Slightly crisper gallery-print chroma, balanced neutral chrome | `0.41–0.59` | **SIGMOD, NeurIPS, ICML, MLSys, Nature/Science** |
| **`botanical_earth`** | Warm studio parchment + eucalyptus, moss, ochre, sienna & fig | `0.31–0.50` | **SIGMOD, VLDB (`LeCo`/`BtrBlocks` vibe), CHI, Systems Design** |
| **`mineral_vermeer`** | Classical Dutch mineral pigments — Lapis, Malachite, Ochre, Madder | `0.36–0.55` | **SIGMOD, VLDB, NeurIPS, ICLR, Visual Storytelling Papers** |
| **`okabe_calm`** | Colorblind-maximized Okabe-Ito hue angles softly muted to zero shock | `0.38–0.60` | **All Venues — ACM/IEEE Accessibility & Print-Safe Gold Standard** |

> [!TIP]
> **Never mix themes inside one paper!** Pick **one** theme for the entire manuscript. If you maintain multiple papers in one repo (e.g., Paper A + Paper B), each paper can adopt its own signature theme (or share `morandi_sigmod`) so every paper is internally 100% unified.

---

## 4. Complete Exact Hex Tables (6 Themes × 12 Harmonious Families)

All 12 families work simultaneously in **Draw.io primitives** (`PALETTE["<fam>_mid"]`, `PALETTE["<fam>"]`), **all 111 duotone icons** (`icon_accent="<fam>"`), and **Matplotlib plots** (`EXP_PALETTE["<fam>"]`, `EXP_PALETTE["<fam>_line"]`).

### Theme 1: `morandi_sigmod` — Morandi SIGMOD *(Default)*
- **Neutrals**: `white #FFFFFF`, `stone_lt #F7F7F5`, `slate_lt #F3F4F6`, `slate_bg #E8EAED`, `rule #D0D5DC`, `rule_dk #9AA3AE`, `stroke #2D3139`, `ink #1F242B`, `grid #E1E5EA`
- **Saturation Bridge**: Draw.io `mid = [0.06, 0.10]` → Plot `bar = [0.31, 0.48]` → Line `main = [0.41, 0.62]`

| Family | `lt` (Wash) | `mid` (Draw.io) | `ln` (Border) | `bar` (Plot Fill) | `main` (Line/Arrow) | `dk` (Ink) | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EEF2F6` | `#D7E2EC` | `#A9BFD5` | `#608AB3` | `#436E98` | `#2E4A66` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EFF5F3` | `#D9EAE3` | `#ACD1C2` | `#5DA789` | `#45876D` | `#2F5A49` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F1F5EF` | `#DFE9DA` | `#B8CFAE` | `#80AB6E` | `#5F8A4C` | `#425F35` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F3EE` | `#EEE5D6` | `#D7C3A1` | `#BE9C62` | `#A17C3D` | `#6A532A` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F6F0EE` | `#EDDCD7` | `#D6B2A7` | `#BD8270` | `#A95E47` | `#754233` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F6EEEF` | `#ECD7D9` | `#D5A9AB` | `#B86B70` | `#A3484E` | `#743539` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#F0EFF5` | `#DCDAE9` | `#B2AFCF` | `#7B75AD` | `#5B5496` | `#403C68` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F5F0F4` | `#E9DBE6` | `#CEB0C9` | `#A974A0` | `#905587` | `#633B5C` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EFF5F6` | `#D8E8EB` | `#ABCDD2` | `#65A3AE` | `#468590` | `#315B63` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F4F5EF` | `#E6E9DA` | `#C5CDAC` | `#96A567` | `#77844A` | `#525B34` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F5F2EF` | `#EAE1DA` | `#D0BDAD` | `#AC896D` | `#8F6A4C` | `#634A36` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F1F2F4` | `#DEE1E5` | `#B7BDC7` | `#788596` | `#5A6677` | `#3E4651` | Dense Oracle / Reference Baseline / Neutral Chrome |

### Theme 2: `nordic_slate` — Nordic Slate
- **Neutrals**: `white #FFFFFF`, `stone_lt #F5F7FA`, `slate_lt #F0F3F7`, `slate_bg #E4E8EE`, `rule #CCD3DD`, `rule_dk #939FAD`, `stroke #29303B`, `ink #1C222B`, `grid #DCE2EA`
- **Saturation Bridge**: Draw.io `mid = [0.06, 0.10]` → Plot `bar = [0.31, 0.50]` → Line `main = [0.41, 0.61]`

| Family | `lt` | `mid` | `ln` | `bar` | `main` | `dk` | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EEF1F7` | `#D6DFED` | `#A6BAD7` | `#5C81B8` | `#3E649D` | `#2B4469` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EFF6F5` | `#D8ECEA` | `#AAD4D0` | `#55AAA1` | `#3F8881` | `#2B5A55` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F0F5F1` | `#DAE9DD` | `#AFCEB5` | `#6DA678` | `#4E885A` | `#355A3C` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F3EE` | `#EDE4D6` | `#D6C1A3` | `#BD9B68` | `#A27B40` | `#6C532D` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F6F0EE` | `#EDDBD7` | `#D6B1A7` | `#BF8273` | `#AD5C48` | `#754033` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F6EEF0` | `#ECD7DB` | `#D5A9B1` | `#B66777` | `#9F4658` | `#70333F` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#EFEFF6` | `#D8DAEB` | `#ABAED2` | `#6F74B4` | `#4D529E` | `#363A6D` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F4F0F5` | `#E7DAE9` | `#CAAFCE` | `#A373AA` | `#86528E` | `#5E3A64` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EEF4F6` | `#D7E7ED` | `#A7CAD6` | `#5E9EB5` | `#3F8097` | `#2B5564` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F3F5F0` | `#E3E9DB` | `#C1CEB0` | `#90A771` | `#6F874F` | `#4C5C37` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F5F2F0` | `#E9E1DB` | `#CEBEB0` | `#A98D74` | `#8D6E53` | `#604B39` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F1F2F4` | `#DDE1E6` | `#B5BEC9` | `#718398` | `#546578` | `#394450` | Dense Oracle / Reference Baseline / Neutral Chrome |

### Theme 3: `editorial_nature` — Editorial Print (Nature / SIGMOD)
- **Neutrals**: `white #FFFFFF`, `stone_lt #F8F8F6`, `slate_lt #F4F5F7`, `slate_bg #E9ECEF`, `rule #D1D6DD`, `rule_dk #99A1AC`, `stroke #252A32`, `ink #191E24`, `grid #E2E6EB`
- **Saturation Bridge**: Draw.io `mid = [0.07, 0.11]` → Plot `bar = [0.41, 0.59]` → Line `main = [0.49, 0.67]`

| Family | `lt` | `mid` | `ln` | `bar` | `main` | `dk` | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EDF2F7` | `#D5E1EF` | `#A3BDDB` | `#4B7EB9` | `#346398` | `#254365` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EEF7F5` | `#D6EDE9` | `#A6D7CE` | `#49A794` | `#368777` | `#255A50` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F0F6EF` | `#DBEBD8` | `#B0D2AB` | `#68AB5E` | `#4C8943` | `#345C2E` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F3ED` | `#EFE5D4` | `#DAC39E` | `#C09756` | `#A37935` | `#6A5024` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F7F0EE` | `#EEDCD5` | `#DAB2A4` | `#C17B62` | `#A9593C` | `#733E2B` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F7EEEF` | `#EED5D8` | `#D9A4AA` | `#BB5862` | `#A13B45` | `#6F2A31` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#F0EFF6` | `#DBD8EC` | `#B1AAD4` | `#7063B1` | `#534596` | `#3A3168` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F5EFF4` | `#EAD9E5` | `#D1ACC6` | `#AA6495` | `#8E4879` | `#613353` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EEF5F7` | `#D6E8ED` | `#A6CCD7` | `#519CB3` | `#3A7E92` | `#285461` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F4F6EF` | `#E7EBD8` | `#C9D1A8` | `#96A657` | `#778440` | `#50582C` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F6F2EF` | `#EBE0D8` | `#D3BCAA` | `#AC7F5D` | `#8A6142` | `#60442F` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F1F2F4` | `#DEE1E6` | `#B6BDC7` | `#6E7C91` | `#546072` | `#39404C` | Dense Oracle / Reference Baseline / Neutral Chrome |

### Theme 4: `botanical_earth` — Botanical Earth (Studio Warm)
- **Neutrals**: `white #FFFFFF`, `stone_lt #FAF8F3`, `slate_lt #F4F1EB`, `slate_bg #EBE6DD`, `rule #D6CFC3`, `rule_dk #A49B8E`, `stroke #342F2A`, `ink #231F1B`, `grid #E6E0D6`
- **Saturation Bridge**: Draw.io `mid = [0.06, 0.11]` → Plot `bar = [0.31, 0.50]` → Line `main = [0.41, 0.65]`

| Family | `lt` | `mid` | `ln` | `bar` | `main` | `dk` | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EFF3F6` | `#D8E3EB` | `#ABC1D2` | `#658FAE` | `#487394` | `#314D63` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EFF6F3` | `#D8EBE5` | `#ABD2C5` | `#58A78D` | `#41866F` | `#2C584A` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F0F5EF` | `#DDEADA` | `#B4D0AD` | `#76AA6A` | `#588B4B` | `#3B5C33` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F4EE` | `#EEE6D5` | `#D8C6A0` | `#C0A060` | `#A4803A` | `#6C5528` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F7F0EE` | `#EEDCD6` | `#D9B4A5` | `#C08168` | `#AB5E40` | `#75422E` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F6EFEE` | `#EDD8D7` | `#D6AAA7` | `#B76662` | `#9E4742` | `#6E3330` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#F0F0F5` | `#DBDBE9` | `#B0B1CE` | `#7476A9` | `#555790` | `#3B3D63` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F5F0F3` | `#E9DAE3` | `#CEAFC1` | `#A87090` | `#8E5274` | `#60394F` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EFF5F5` | `#DAE8EA` | `#ADCDD0` | `#6AA3AA` | `#4B858B` | `#345B5F` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F4F5EF` | `#E6EAD9` | `#C5CFA9` | `#92A65C` | `#748544` | `#4F5A2F` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F6F2EF` | `#ECE1D8` | `#D4BDAA` | `#AF845F` | `#8F6642` | `#61462E` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F3F2F1` | `#E5E2DF` | `#C3BDB6` | `#8D8274` | `#70665A` | `#4C463E` | Dense Oracle / Reference Baseline / Neutral Chrome |

### Theme 5: `mineral_vermeer` — Mineral Vermeer (Pigment Classic)
- **Neutrals**: `white #FFFFFF`, `stone_lt #F8F7F4`, `slate_lt #F2F3F5`, `slate_bg #E7E8EB`, `rule #D0D2D8`, `rule_dk #9A9EA8`, `stroke #2C3038`, `ink #1E2229`, `grid #E0E2E7`
- **Saturation Bridge**: Draw.io `mid = [0.06, 0.11]` → Plot `bar = [0.36, 0.55]` → Line `main = [0.44, 0.66]`

| Family | `lt` | `mid` | `ln` | `bar` | `main` | `dk` | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EEF1F7` | `#D6DEEE` | `#A5B8D9` | `#5277B7` | `#395C98` | `#283F67` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EEF6F4` | `#D7ECE7` | `#A9D5CA` | `#51A993` | `#3B8774` | `#295B4F` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F0F5EF` | `#DBE9DA` | `#B0CFAF` | `#6EA86C` | `#4F894D` | `#355B34` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F4ED` | `#EFE7D4` | `#DAC99F` | `#C2A65E` | `#A68738` | `#6D5927` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F7F0EE` | `#EEDDD6` | `#D9B4A5` | `#BE7F64` | `#A75E3F` | `#72412D` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F7EEEF` | `#EDD6DA` | `#D7A6AE` | `#B95F6E` | `#9D3E4E` | `#6C2D37` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#F1EFF5` | `#DDD9EA` | `#B5ACD1` | `#7A6BAE` | `#5D4C95` | `#403564` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F5EFF4` | `#E9DAE8` | `#CFAFCC` | `#A86CA2` | `#8C4F86` | `#61385D` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EEF4F6` | `#D7E6ED` | `#A7C8D6` | `#5B99B4` | `#3E7A93` | `#2B5364` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F4F5EF` | `#E8EADA` | `#C9CEAA` | `#9CA561` | `#7B8346` | `#545931` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F6F2EF` | `#EBE2D8` | `#D2BFAB` | `#AB855E` | `#896643` | `#5F4730` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F1F2F4` | `#DEE2E5` | `#B7BFC6` | `#768593` | `#596673` | `#3C454D` | Dense Oracle / Reference Baseline / Neutral Chrome |

### Theme 6: `okabe_calm` — Okabe-Ito Calm (12-Hue CVD-Safe)
- **Neutrals**: `white #FFFFFF`, `stone_lt #F7F8F9`, `slate_lt #F2F4F7`, `slate_bg #E7EAF0`, `rule #CFD5DF`, `rule_dk #97A0AE`, `stroke #2A3039`, `ink #1C2129`, `grid #DFE4EC`
- **Saturation Bridge**: Draw.io `mid = [0.07, 0.12]` → Plot `bar = [0.38, 0.60]` → Line `main = [0.46, 0.68]`

| Family | `lt` | `mid` | `ln` | `bar` | `main` | `dk` | Recommended Semantic Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `blue` | `#EDF3F7` | `#D4E4EF` | `#A2C4DB` | `#4A8DBA` | `#337099` | `#244B66` | Primary / Ours-1 / Compute / Exact Symbolic (O4) |
| `teal` | `#EEF7F4` | `#D6EEE7` | `#A5D9CB` | `#48AD92` | `#348972` | `#245C4D` | Secondary / Ours-2 / Index / Streaming / Memory (O2) |
| `sage` | `#F0F5EF` | `#DBEADA` | `#B1D0AD` | `#70AA6A` | `#518B4B` | `#375C33` | Verified / Pass / Compression / Exact Match |
| `amber` | `#F7F4ED` | `#F0E5D4` | `#DBC49D` | `#C39C58` | `#A87E35` | `#6F5425` | Focal Policy / Optimizer / Attention / KV (O3) |
| `coral` | `#F6EEEF` | `#ECD7DA` | `#D5A9AE` | `#B86B75` | `#9F4652` | `#6D3139` | Cold Tier / Write Path / Delta / Incremental Update |
| `red` | `#F7F0ED` | `#EFDBD4` | `#DBB1A2` | `#BF7155` | `#A45437` | `#713B28` | Alert / Failure Cliff / Stale Heuristic / Parametric (O1) |
| `indigo` | `#EFEFF6` | `#D9D8EC` | `#ADAAD4` | `#6863B1` | `#4B4596` | `#353168` | Hybrid / Graph / Metadata / Multi-Modal Engine |
| `plum` | `#F6EEF3` | `#ECD7E3` | `#D5A9C2` | `#B66794` | `#9F4679` | `#6D3153` | MoE / Multi-Model / Ablation / 8th Data Series |
| `cyan` | `#EEF4F7` | `#D6E6EE` | `#A5C7D9` | `#76ABC6` | `#4490B6` | `#2F6079` | Async Prefetch / Pipeline / Cache Hit / 9th Series |
| `olive` | `#F7F6EE` | `#EEEBD6` | `#D7D2A1` | `#BCB35F` | `#9E943B` | `#676028` | Storage Tier / Checkpointing / Archival / 10th Series |
| `bronze` | `#F5F2EF` | `#EAE1D9` | `#D1BEAC` | `#A7805D` | `#846143` | `#5A432F` | CPU Host / Legacy Codec / PCIe / 11th Series |
| `slate` | `#F1F2F4` | `#DEE1E6` | `#B6BEC7` | `#718093` | `#576475` | `#3B444F` | Dense Oracle / Reference Baseline / Neutral Chrome |

---

## 5. v17 「雅」 Perceptually Uniform & CVD-Safe Scientific Colormaps (`SCIENTIFIC_COLORMAPS`)

For **continuous heatmaps, Representational Similarity Analysis (RSA) matrices, CLIP $N \times N$ contrastive grids, Grad-CAM / SAE feature attributions, and human cortical alignment maps**, never use ad-hoc rainbow/`jet` or red-green (`RdYlGn`) colormaps. Following **Crameri, Shephard & Heron (*Nature Communications* 2020)** and the **`s-ink.org` scientific colour map flowchart**, `palette_themes.py` provides 12 CIE-$L^*a^*b^*$-calibrated, Machado-CVD-verified colormaps in `SCIENTIFIC_COLORMAPS`:

| Colormap Name | `kind` | `pivot` | `cvd_safe` | `grayscale_monotonic` | CIE $L^*$ Profile | Primary Scientific & AI Use Cases |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`batlow`** *(Default Seq.)* | `sequential` | `None` | `True` | `True` | `12.1 → 93.8` *(↑)* | Universal scientific rainbow replacement; cortical alignment $r$, scaling surfaces |
| **`lipari`** | `sequential` | `None` | `True` | `True` | `5.7 → 95.5` *(↑)* | Feature attribution, Grad-CAM heatmaps, SAE dictionary activation intensity |
| **`navia`** | `sequential` | `None` | `True` | `True` | `5.7 → 97.9` *(↑)* | Oceanic-jade cool sequential map for spatial probability & medial cortical maps |
| **`lajolla`** | `sequential` | `None` | `True` | `True` | `97.5 → 4.7` *(↓)* | Light-to-dark warm ochre-terracotta map anchored cleanly on white paper backgrounds |
| **`oslo`** | `sequential` | `None` | `True` | `True` | `1.6 → 98.1` *(↑)* | Crisp fjord-blue monochrome sequential map with maximum grayscale dynamic range |
| **`vik`** *(Default Div.)* | `diverging` | `0.5` | `True` | `False` *(Λ-sym)* | `16.0 → 93.5 → 16.0` | Zero-centered RSA correlations, cosine similarity matrices, signed causal shifts |
| **`roma`** | `diverging` | `0.5` | `True` | `False` *(Λ-sym)* | `21.9 → 94.8 → 21.9` | CVD-safe earth-ochre ↔ cream ↔ cerulean replacement for `Spectral`/`RdYlBu` |
| **`broc`** | `diverging` | `0.5` | `True` | `False` *(Λ-sym)* | `19.0 → 95.4 → 18.9` | Editorial Prussian-blue ↔ stone ↔ olive-moss diverging map for ablation deltas |
| **`berlin`** | `diverging` | `0.5` | `True` | `False` *(V-sym)* | `75.0 → 5.7 → 75.0` | Dark-centered sky-blue ↔ charcoal ↔ coral-peach symmetric V-profile diverging map |
| **`romao`** | `cyclic` | `None` | `True` | `False` *(periodic)* | `22.0 → 90.8 → 22.0` | Seamless periodic phase, rotary positional angle (RoPE), orientation `[0, 2π]` |
| **`okabe_ito`** | `categorical` | `None` | `True` | `False` *(staggered)* | `19.7 .. 89.1` | 8-class CVD-universal qualitative palette for discrete t-SNE clusters & MoE experts |
| **`brewer_qual_calm`** | `categorical` | `None` | `True` | `False` *(staggered)* | `15.9 .. 80.8` | 8-class muted editorial qualitative palette with staggered lightness & full CVD safety |

### Scientific Colormap APIs (Matplotlib + Zero-Dependency Draw.io Sampling)

```python
from palette_themes import (
    SCIENTIFIC_COLORMAPS,
    get_scientific_cmap,
    sample_scientific_cmap,
    recommend_colormap,
)

# 1. Automated s-ink.org colormap selection flowchart
cmap_seq = recommend_colormap(data_kind="sequential")                     # -> "batlow"
cmap_div = recommend_colormap(data_kind="correlation", has_zero_pivot=True)  # -> "vik"
cmap_cyc = recommend_colormap(cyclic=True)                                # -> "romao"
cmap_cat = recommend_colormap(n_categories=6)                             # -> "okabe_ito"

# 2. Matplotlib LinearSegmentedColormap / ListedColormap (also supports "*_r" reversed names!)
mpl_cmap = get_scientific_cmap("vik")       # or get_scientific_cmap("batlow_r")

# 3. Zero-Matplotlib pure-Python hex sampler for Draw.io & SVG stepped colorbar legends
mid_hex = sample_scientific_cmap("vik", 0.5)     # -> "#EFECE6" (exact neutral pivot)
hi_hex  = sample_scientific_cmap("batlow", 0.85) # -> interpolated "#RRGGBB"
```

---

## 6. Automated Machado CVD Simulation & CIE $L^*a^*b^*$ Luminance Auditor

Every continuous colormap or discrete categorical palette can be audited programmatically across **Deuteranopia**, **Protanopia**, **Tritanopia** (via IEC 61966-2-1 linear sRGB → **Machado, Oliveira & Fernandes 2009** dichromacy projection), and **CIE 1976 $L^*a^*b^*$ luminance grayscale**:

```python
from palette_themes import simulate_cvd_hex, audit_colormap_cvd_and_luminance

# Simulate how any hex color appears to CVD or black-and-white print readers
deut_hex = simulate_cvd_hex("#D55E00", deficiency="deuteranopia")  # also: "protanopia", "tritanopia", "grayscale"

# Audit any SCIENTIFIC_COLORMAPS name, Matplotlib Colormap, or custom hex list
rep_ok  = audit_colormap_cvd_and_luminance("batlow", kind="sequential")
assert rep_ok["passed"] and rep_ok["luminance_monotonic"] and not rep_ok["gradient_cliff_warning"]

rep_div = audit_colormap_cvd_and_luminance("vik", kind="diverging")
assert rep_div["passed"] and rep_div["symmetric_v_profile"] and rep_div["min_cvd_delta"] >= 14.0

# Legacy rainbow/jet & red-green diverging maps automatically FAIL the audit:
rep_jet = audit_colormap_cvd_and_luminance("jet", kind="sequential")
# -> passed=False, warnings=["non_monotonic_luminance(...)", "grayscale_ambiguity(min_gray_delta=0.00<8.0)"]
```

### Hard Colormap Audit Gates (`audit_colormap_cvd_and_luminance`)
- **Sequential (`kind="sequential"`)**: Strict CIE $L^*$ monotonicity (`luminance_monotonic == True`, dynamic span `>= 42` $L^*$ units), zero grayscale fold-over (`grayscale` min $\Delta E \ge 8.0$), zero perceptual velocity cliffs (`gradient_cliff_warning == False`), and `min_cvd_delta >= 10.0`.
- **Diverging (`kind="diverging"`)**: Strict neutral midpoint (`pivot_chroma <= 18.0` at `t = 0.5`), opposite-direction monotonic arms with tight left-right luminance symmetry (`arm_symmetry_mae <= 6.0`), and cross-arm CVD separation `min_cvd_delta >= 14.0` (catching red-green collapse where opposite signs share identical luminance).
- **Cyclic (`kind="cyclic"`)**: Seamless endpoint closure ($\Delta E(t=0, t=1) \le 3.5$), smooth periodic luminance, and opposite-phase CVD separation `min_cvd_delta >= 14.0`.
- **Categorical (`kind="categorical"`)**: All pairwise category distances across Deuteranopia, Protanopia, and Tritanopia satisfy `min_cvd_delta >= 12.0`.

---

## 7. v17 「达」 Medium-Adaptive Profiles (`get_medium_profile`)

Per **Rougier, Droettboom & Bourne (*PLOS Comp Biol* 2014, Rule 2 / Fig. 3)**, a dense multi-series journal figure fails when pasted directly onto a conference projector slide or a `390 px` mobile WeChat/X tweet preview. Call `get_medium_profile(medium)` (in `palette_themes.py`) and `apply_medium_style(fig, axes, medium)` (in `exp_plot_toolkit.py`) to adapt typography, stroke weights, marker sizes, and text budgets to the target medium:

| Profile Key | `font_scale` | `stroke_scale` | `marker_scale` | `spine_lw` | `grid_alpha` | `min_pt` | `max_words_per_panel` | `progressive_focus` | Target Viewing Context |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`paper`** *(Default)* | `1.00×` | `1.00×` | `1.00×` | `0.78 pt` | `0.80` | `5.8 pt` | `45` | `False` | Self-paced journal/conference PDF (`3.33 in` / `7.0 in` columns) |
| **`talk`** | `1.45×` | `1.45×` | `1.35×` | `1.15 pt` | `0.35` | `10.0 pt` | `16` | `True` | Oral presentation slide (`16:9`, 15 m room, direct curve labels, `<= 2` focal series) |
| **`poster`** | `1.72×` | `1.60×` | `1.50×` | `1.30 pt` | `0.48` | `12.0 pt` | `24` | `False` | Walk-by conference poster card at `1.5–2.0 m` viewing distance |
| **`social_mobile`** | `1.38×` | `1.36×` | `1.30×` | `1.05 pt` | `0.40` | `9.5 pt` | `18` | `True` | Mobile research tweet / WeChat promotion card (`390 px` width without pinch-zoom) |
