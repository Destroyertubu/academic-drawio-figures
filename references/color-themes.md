# Whole-Paper Unified Color Themes, Strict `<= 2`-Hue Diagram Presets & 12-Family Plot Palettes (v12)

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
