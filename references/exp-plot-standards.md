# Top-Conference Experimental Result Plot Standards (v11 — Whole-Paper Zero-Contrast-Shock)

Empirically calibrated against **61 published SIGMOD & VLDB experimental evaluation plots** across 14 papers (`RetroInfer` VLDB'26, `PDX` SIGMOD'25, `LeCo` SIGMOD'24, `BtrBlocks` SIGMOD'23, `ALP` SIGMOD'24, `FastLanes` VLDB'25, `RaBitQ` SIGMOD'24, `PQCache` SIGMOD'25, `GPUJoins` SIGMOD'25, `GTS` SIGMOD'24, `Starling` SIGMOD'24, and SIGMOD E&A benchmarks), powered by the **v11 single-source-of-truth whole-paper theme engine** ([palette_themes.py](../scripts/palette_themes.py), [color-themes.md](./color-themes.md), visual gallery [../examples/theme_gallery.png](../examples/theme_gallery.png)).

---

## 1. Empirical Findings From Published SIGMOD/VLDB Evaluation Plots

| Visual Dimension | Published SIGMOD/VLDB Benchmark (`61` plots) | Common Draft Pitfall | v11 Hard Standard |
| :--- | :--- | :--- | :--- |
| **Distinct hues per plot** | **Median `5`** `[IQR 3–7]` (up to 12 in multi-engine suites) | Ad-hoc rainbow bars with colliding hues | **`<= 5` primary hues per subplot** (up to **12 harmonized families** via `get_series_cycle(n)` when comparing many systems; use tints/`///` hatches for sub-variants) |
| **Data HSV Saturation** | **Median `0.50`** `[IQR 0.42–0.65]` (`RetroInfer 0.40`, `LeCo 0.47`, `Galois 0.43`) | Neon Tailwind `0.85–1.00` creating visual shock against calm Draw.io figs | **Continuous 6-stop ramp from the EXACT same paper theme**: gentle `bar` fills (`sat 0.31–0.59`) + darker `*_line` curves (`sat 0.41–0.68`) → **zero Arch↔Eval contrast shock!** |
| **Printed Font Size** | **Median `5.6–7.5 pt`** (`RetroInfer 6.8pt`, `FastLanes 8.0pt`, `BtrBlocks 7.2pt`) | Authoring at `10.6 in` width then shrinking to `7.0 in` (`3.5 pt` annotations!) | **1:1 physical inches** (`7.0 in` spanning / `3.33 in` 1-col); ticks `6.3–6.8 pt`, labels `7.0–7.6 pt`, annotations **`>= 5.8 pt`**; `DejaVu Sans` first for full Unicode (`→`, `↓`, `×`, `≤`) |
| **Method Color Identity** | **100% locked across entire paper** (`RetroInfer`=Blue, `BtrBlocks`=Sage, `LeCo`=Warm Amber) | "Ours" flips Blue → Teal → Orange across Figs 1–8; Theorem drawn in Red | **Single Paper-Wide Theme (`set_paper_theme(...)`) + Method Color Registry** verified via `audit_paper_color_harmony(...)` |
| **Legends** | **Frameless top bar above subplots** (`RetroInfer Fig 10/13`, `PDX Fig 8`) | Thick boxed legends colliding with curves + stacked callout boxes | `frameon=False` centered/left above axes (or whisper-thin `alpha=0.88` only in truly empty corners) |
| **Subfigure Titles** | **ALWAYS centered BELOW each subplot** (`(a) ...`, `(b) ...` under x-axis) | `ax.set_title("(a) ...")` placed on top of subplots (collides with top legend & violates ACM/IEEE convention) | **Hard Law (`top_subcaption_warning`)**: Place ALL panel titles `(a)/(b)/(c)` **below** each subplot via `ax.set_xlabel(...)` / `set_bottom_subcaption(...)`; **never** use `ax.set_title(...)` on multi-panel figures |
| **Callouts & Emphasis** | **Borderless speedup numbers (`5.2×`, `↓75%`) + `↗ better` corner glyph** (`LeCo Fig 18`, `BtrBlocks Fig 8`) | 3–4 thick-bordered multi-line prose boxes floating over every subplot | **Max 1–2 crisp borderless/whisper-tinted callouts per subplot**; move multi-sentence takeaways to caption/prose |

---

## 2. Unified Whole-Paper Theme Palette (`EXP_PALETTE` — 6 Themes × 12 Families)

Instead of hardcoding separate Matplotlib colors, `exp_plot_toolkit.py` pulls **`EXP_PALETTE`, `EA_PALETTE`, `SERIES_CYCLE`, and `SERIES_LINE_CYCLE` live from `palette_themes.py`**. Calling `set_paper_theme("<theme>")` (choose `morandi_sigmod`, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, or `okabe_calm`) updates **every Draw.io diagram, every SVG icon, and every Matplotlib plot in lockstep**!

### Default Theme (`morandi_sigmod`) Semantic Mapping — Bar Fill vs. Line Stroke
Use **bar-fill tokens** (`ours_primary`, `<fam>`) for filled bars/areas so large ink surfaces glide seamlessly alongside Draw.io pastel pages, and use **line-stroke tokens** (`ours_primary_line`, `<fam>_line`) for thin curves/borders so thin lines stay razor-crisp!

| Semantic Role | Bar Fill Token (`bar`) | Default Hex | Line Stroke Token (`main`) | Default Hex | Usage Across Paper |
| :--- | :--- | :---: | :--- | :---: | :--- |
| **Ours — Primary** | `ours_primary` / `blue` | `#608AB3` | `ours_primary_line` / `blue_line` | `#436E98` | Primary proposed method / exact symbolic $\mathcal{O}_4$ (`CertiFormat-INT8`, `DuckDB/SQL`) |
| **Ours — Secondary** | `ours_secondary` / `teal` | `#5DA789` | `ours_secondary_line` / `teal_line` | `#45876D` | Secondary proposed variant (`CertiFormat-BF16`, `CertiCol`, $\mathcal{O}_2$ / Denoising) |
| **Ours — Tertiary** | `ours_tertiary` / `amber` | `#BE9C62` | `ours_tertiary_line` / `amber_line` | `#A17C3D` | Third proposed variant / warm complement (`CertiFormat-INT4`, $\mathcal{O}_3$ KV / Attention) |
| **Verified / Exact** | `aux_sage` / `sage` | `#80AB6E` | `sage_line` | `#5F8A4C` | Lossless / verified / exact-match pass series |
| **Baseline — Primary** | `baseline_dark` | `#5A6677` | `slate_dk` | `#3E4651` | Strong dense/reference baseline (`Dense BF16`, `Full Prefill`, `Direct-NL`) |
| **Baseline — Secondary** | `baseline_mid` / `slate` | `#788596` | `slate_line` | `#5A6677` | Uncompressed / secondary neutral baseline (`GPU Uncomp.`, `vLLM APC=Off`) |
| **Baseline — Soft Tint** | `baseline_lt` / `slate_ln` | `#B7BDC7` | `rule_dk` | `#9AA3AE` | Fallback / minor component / shaded reference bar |
| **Failure / Alert — Primary** | `alert_primary` / `red` | `#B86B70` | `alert_primary_line` / `red_line` | `#A3484E` | Failing heuristic / collapse cliff / parametric wall (`Quest-25%`, `KV-Only Stale`, $\mathcal{O}_1$) |
| **Failure / Alert — Secondary** | `alert_secondary` / `coral` | `#BD8270` | `alert_secondary_line` / `coral_line` | `#A95E47` | Secondary weaker baseline / moderate drift (`KV-Only Mid`, `DuckDB InMem`) |
| **Extended Series 7–11** | `indigo`, `plum`, `cyan`, `olive`, `bronze` | `#7B75AD`, `#A974A0`, `#65A3AE`, `#96A567`, `#AC896D` | `*_line` | `#5B5496`, `#905587`, `#468590`, `#77844A`, `#8F6A4C` | Multi-engine / MoE / ablation / storage-tier / codec series (full 12-family tables in [color-themes.md](./color-themes.md)) |
| **Soft Tints (CI / Regions)** | `ours_lt_blue`, `ours_lt_teal`, `ours_lt_amber`, `alert_lt` | `#A9BFD5`, `#ACD1C2`, `#D7C3A1`, `#D5A9AB` | `*_lt` (`#EEF2F6`, ...) | Wash | Paired fallback bars, confidence bands (`alpha=0.22`), danger/safe `axvspan` |
| **Chrome (Identical to Draw.io)** | `ink`, `ink_sub`, `spine`, `grid` | `#1F242B`, `#4A525E`, `#2D3139`, `#E1E5EA` | — | — | Labels, ticks, left/bottom spines (`0.80 pt`), subtle dashed grid (`0.55 pt`) |

> [!IMPORTANT]
> **Bar-Label Legibility Rule**: On harmonized `bar` fills (`L = 0.50–0.60`), white bold text reads crisply on darker families (`blue`, `teal`, `indigo`, `red`, `slate`), while on lighter warm families (`amber`, `olive`, `sage`) use `color=EXP_PALETTE["ink"]` (or place the label just above the bar in `color=EXP_PALETTE["<fam>_dk"]`) for effortless print contrast!

---

## 3. The 4-Channel Emphasis Rule (Making "Ours" & Key Cliffs Pop Effortlessly)

Never rely on color alone to distinguish your proposed method or a critical phase transition. Combine **4 orthogonal visual channels**:

1. **Hue & Saturation Contrast (Quiet Baselines, Confident Focus)**:
   - Keep standard baselines (`Dense BF16`, `Full Prefill`, `GPU Raw`, `BM25`) in **cool neutral slate/gray** (`#5A6677` / `#788596`), failing/stale baselines in **muted crimson/terracotta** (`#B86B70` / `#BD8270`), and your proposed system in **Morandi Steel Blue (`#608AB3` fill / `#436E98` line) / Spruce Teal (`#5DA789` fill / `#45876D` line)** from `EXP_PALETTE`.
   - **Never** assign red/crimson to your own theorem, roofline bound, or winning configuration (use `#2D3139` charcoal dashed for analytical rooflines/bounds!).
2. **Line Weight, Line Style, Marker & Elevation (`zorder`)**:
   - **Ours**: Solid (`-`), heaviest stroke (`lw=2.0–2.2`), filled high-contrast marker (`o`, `^`, `*`) with crisp white edge (`mec="white", mew=0.6`), highest `zorder=6`.
   - **Baselines**: Lighter (`lw=1.2–1.5`), dashed/dotted (`--`, `-.`, `:`) or hollow markers (`mfc="white"`), lower `zorder=3–4`.
   - **Grouped Bars**: Place **Ours on the rightmost (or leftmost) consistent slot** with crisp `edgecolor="#1F242B", lw=0.75`; distinguish sub-variants of the same family (e.g., `INT8` vs `INT4`, or `CPU` vs `I/O`) using **tints or subtle hatches (`///`, `...`)** rather than inventing random new hues (`LeCo` style).
3. **Borderless Delta Callouts & Directional Cues (`LeCo` + `BtrBlocks` Style)**:
   - Put crisp **borderless** numbers directly above winning bars or inflection points (`2.97×`, `0.00%`, `−75.1%`, `k* = 25`), colored to match their series.
   - Add a tiny unobtrusive directional indicator (`↑ higher is better` or `↓ lower is better`) via `add_better_arrow(...)` when metrics switch direction across panels (e.g., throughput vs. latency vs. mismatch).
   - **Ban boxed prose paragraphs inside plots**: At most **1–2 concise callouts per subplot** (`<= 6` words each); if a callout needs a background for legibility over gridlines, use a subtle borderless white mask (`alpha=0.88`, `edgecolor="none"`) rather than a thick colored box border!
4. **1:1 Physical-Width Authoring, Compact Heights & Shared Flush-Top / Embedded Legends (v13 Anti-Whitespace Bloat Law)**:
   - **Tighten 2-Column Heights (`2.0–2.45 in`)**: Author spanning 2-column multi-panel figures at **`figsize=(7.0, 2.05–2.45)`** (retire bloated `2.9–3.3 in` plots!) and single-column figures at `figsize=(3.33, 1.9–2.35)` so Matplotlib point sizes equal exact compiled PDF point sizes with crisp information density.
   - **Ban Asymmetric Multi-Row Per-Panel Legends (`top_asymmetry_frac <= 0.075`)**: Never stack a 3-row legend above Panel `(a)` while leaving empty white void bands above Panels `(b)/(c)`! Use either (i) a **single-row flush-top shared legend** (`frameon=False`, `top=0.875`) or (ii) **embed compact legends inside a natural empty quadrant** of the axes so all panel tops align cleanly at `top=0.965`.
   - **Strict `ylim` Headroom (`1.12–1.20×` Data Peak) & Compact Reference Labels**: Use **`tighten_ylim(ax, y_max=peak, headroom=1.16)`** so plots never waste `> 25%` of vertical height on empty sky. Place reference-line labels flush alongside dashed baselines (NEVER draw tall vertical arrows that inflate `ylim` by `25%`!).
   - **Tight Margins & Automated Pixel-Density Gate**: Call **`apply_tight_academic_layout(fig, wspace=0.22–0.26, top_legend_rows=0|1)`**, export via **`save_and_audit_exp_pdf(..., tight=True, pad_inches=0.02)`**, and verify **`audit_figure_density(pdf_path)["status"] == "PASS"`**:
     - `outer_margin_frac <= 0.11` (zero bloated outer white border),
     - `top_asymmetry_frac <= 0.075` (zero asymmetric multi-row legend void band),
     - `max_dead_rect_frac <= 0.095` (zero large contiguous interior empty sky),
     - `empty_tile_frac <= 0.25` (`< 1%` ink) and `low_ink_tile_frac <= 0.30` (`< 2%` ink) across all `6×12` interior macro-tiles (line-plot safe while catching dead quadrants).
