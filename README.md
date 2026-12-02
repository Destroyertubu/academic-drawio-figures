# `academic-drawio-figures` (v15)

> **Publication-Grade Pure-Vector Draw.io Diagrams & Zero-Contrast-Shock Matplotlib Plots for Top-Tier CS/AI/Systems Conferences**  
> *(SIGMOD · VLDB · ICDE · OSDI · SOSP · NSDI · FAST · ASPLOS · ISCA · EuroSys · SIGCOMM · NeurIPS · MLSys)*

An executable **Agent Skill** + pure-Python toolkit for generating **authentic academic-print, borderless-by-default, uncluttered single-story editable `.drawio` XML** architecture & mechanism figures (with empirically calibrated **4-tier printed typography**, proportional Helvetica anti-crowding sizing, and an **`18`-Gate automated auditor**) and **harmonized high-density Matplotlib experimental plots** exported as **100% pure-vector LaTeX PDFs (`0` raster `/Image` XObjects)**.

---

## Visual Showcases (All Rendered Directly by This Toolkit — `0` Rasters)

### 1. Borderless Authentic Academic Print Architecture (`18/18` Gates PASS, `cartoon_score = 0`, `0` Crowded Cells, `fg = 0.625` Goldilocks, `1.9 pt` 4-Tier Spread)
Calibrated via PyMuPDF vector forensics on `N = 30` accepted OSDI '25/'26 + ICDE + VLDB FastLanes figures (`get_academic_print_style("steel_coral")`, `add_borderless_zone`, `add_clean_section_header`, `add_divider_line`, `add_stacked_module`, `add_memory_strip`, `11` fine-line v14 icons):
![v14 Borderless Academic Print Showcase](examples/v14_borderless_showcase.png)

### 2. NEW (v14): `20` Fine-Line Scientific & Stacked Composite Icons + `make_stacked_layer_svg()` Synthesizer
Part of the expanded **`131`-icon** pure-vector library (`0.80–1.05 px` dark charcoal ink, sharp `rx=0`, zero multi-color cartoon fills) — paired with zero-dependency live Iconify fetcher `scripts/fetch_iconify_svg.py` (`590,000+` open-source SVGs):
![v14 Scientific & Stacked Icon Gallery](examples/v14_icon_gallery.png)

### 3. Strict `<= 2`-Hue Whole-Paper Color Engine (`6` Themes × `7` Single-Diagram Presets + `12`-Family Plot Library)
![Whole-Paper Theme Gallery](examples/theme_gallery.png)

### 4. Multi-Party RPC Lifelines, Virtual→Physical Slot Map & Wire Header Zoom (`steel_coral` 2-Hue Preset)
![Protocol Lifelines and Memory Map](examples/ex4_protocol_and_memory_map.png)

### 5. Baseline-vs-Ours Scheduling Gantt & SQL-to-Sharded Radix DAG / Lifecycle FSM (`steel_coral` 2-Hue Preset)
![Timeline Contrast and Code-to-DAG](examples/ex5_timeline_and_code_dag.png)

### 6. Full Legacy Dual-Scale Icon Gallery (`111` v11 Icons Across `9` Categories) & Macro Platform Showcase (`ex3`)
<details>
<summary>Click to view the legacy v11 111-icon gallery & ex3 multimodal architecture</summary>

![111-Icon Gallery](examples/icon_gallery.png)
![Multimodal Platform Architecture](examples/ex3_multimodal_platform_arch.png)

</details>

---

## Core Capabilities (v15)

| Pillar | What It Provides |
| :--- | :--- |
| **NEW (v15): Single-Story Cognitive Budget & Fine-Grained 4-Tier Typography** | Calibrated on `N = 30` accepted OSDI '25/'26 + ICDE + VLDB figures ([references/top-venue-composition-and-typography-study.md](references/top-venue-composition-and-typography-study.md)). Enforces strict per-component text/line budgets (`<= 2` lines, `0` §6 eval-metric cards in design figures), 4-tier printed typography (`7.8 / 7.0 / 6.3 / 5.8 pt` via `recommend_typography()`), proportional Helvetica sizing helpers (`estimate_text_box_fit()`, `recommended_box_size()`), **Gate 17 (`text_crowding_warning`)**, and **Gate 18 (`information_overload_warning`)**. |
| **Authentic Academic Print & Anti-Cartoon Calibration (v14)** | Empirically calibrated on `N = 30` accepted OSDI '25/'26 + ICDE + VLDB FastLanes papers ([references/anti-cartoon-aesthetic-calibration.md](references/anti-cartoon-aesthetic-calibration.md)). Replaces SaaS colored header bars, bubble corners, thick candy outlines, colored body text, and cute Unicode badges with `get_academic_print_style()` (`#111111` Regular ink, `0.85 px` `#1F2937` strokes, `rounded=0` / `arcSize <= 4`, `end_size=4.5`, `add_clean_section_header`). |
| **Borderless-by-Default & Selective Framing (v14)** | Eliminates "框来框去" box-in-box-in-box clutter using `add_borderless_zone`, `add_zone(borderless=True)`, `add_divider_line`, `add_clean_section_header`, and `add_stacked_module` — reserving visible borders strictly for physical/isolation boundaries (`max_border_nesting_depth <= 2`). |
| **3-Tier Pure-Vector Icon Ecosystem (`131` Local + `590K+` Iconify + Stacked Synthesis)** | **Tier 1**: `131` zero-dependency SVGs across `10` categories (incl. `20` fine-line scientific & stacked composites in [scripts/icon_library.py](scripts/icon_library.py)). **Tier 2**: stdlib CLI [scripts/fetch_iconify_svg.py](scripts/fetch_iconify_svg.py) fetching/sanitizing/recoloring `carbon` / `ph:*-thin` / thinned `lucide` & `tabler` SVGs. **Tier 3**: parametric `make_stacked_layer_svg()` & `add_stacked_module()` ([references/icon-sources-and-tool-comparison.md](references/icon-sources-and-tool-comparison.md)). |
| **`62` Native Editable Draw.io Primitives** | Borderless/stacked/print primitives + RPC sequence lifelines (`add_sequence_diagram`), Baseline-vs-Ours contrasts (`add_contrast_pair`), Gantt/swimlane timelines (`add_timeline_lanes` + `add_span_bracket` + `add_dimension_bar`), addressable slot rails & links (`add_slot_rail` + `add_mapping_links`), zoom lenses (`add_zoom_callout`), annotated SQL/DSL snippets (`add_code_snippet`), split-color trees/DAGs (`add_tree_dag`), lifecycle FSMs (`add_state_machine`), ring buffers (`add_ring_buffer`), and Anti-Box-itis idioms. |
| **Strict `<= 2`-Hue Discipline + FastLanes Concrete Traceability** | `get_figure_palette("steel_coral" \| "teal_amber" \| "blue_amber" \| "blue_teal" \| "indigo_amber" \| "mono_blue" \| "mono_teal")` keeps `~80–90%` neutral ground + at most 2 hue sectors; Law 11 enforces exact bit/byte rulers, concrete lane/index grids, single-element highlight traces, and explicit offset-pointer arrows. |
| **`18`-Gate Automated Draw.io Auditor + Pixel-Density Auditor** | Enforces all **18 Draw.io gates** — including Goldilocks **Gate 14 `whitespace_bloat_warning`** (`0.42–0.76` ideal fg), **Gate 15 `border_spam_warning`**, **Gate 16 `cartoon_look_warning`**, **Gate 17 `text_crowding_warning`**, **Gate 18 `information_overload_warning`**, `hue_clutter_warning`, `box_monotony_warning`, `subcaption_position_warning`, `0` geometry overlaps/crossings, **`0` `/Image` XObjects** — plus pixel-level `exp_plot_toolkit.py --audit-density`. |
| **30-Paper Prose-to-Figure Playbook + 7-Toolchain Comparison** | `U1–U10` archetype decision matrix & 5 Bidirectional Sync Laws ([references/prose-to-figure-playbook.md](references/prose-to-figure-playbook.md)) + honest 8-dimension comparison of Draw.io v15 vs. **D2+TALA**, **Typst-CeTZ/Fletcher**, **HTML/CSS Grid→PDF**, **TikZ**, **Figma/Penpot**, and **Mermaid/PaperBanana/AutoFigure**. |
| **Zero-Contrast-Shock High-Density Matplotlib Toolkit** | [scripts/exp_plot_toolkit.py](scripts/exp_plot_toolkit.py) (`EXP_PALETTE`, `get_series_cycle(n)`, `apply_tight_academic_layout`, `tighten_ylim`, `audit_figure_density`, `audit_paper_color_harmony`) unifies Draw.io figures and Matplotlib evaluation plots on one theme with zero whitespace bloat. |

---

## Installation as an Agent Skill

### Option 1 — Universal Skills CLI
```bash
npx skills add Destroyertubu/academic-drawio-figures
```

### Option 2 — Direct Git Clone

```bash
# Antigravity
git clone https://github.com/Destroyertubu/academic-drawio-figures.git \
  ~/.gemini/config/skills/academic-drawio-figures

# Claude Code
git clone https://github.com/Destroyertubu/academic-drawio-figures.git \
  ~/.claude/skills/academic-drawio-figures

# Codex / OpenCode / Universal Agents
git clone https://github.com/Destroyertubu/academic-drawio-figures.git \
  ~/.agents/skills/academic-drawio-figures
```

---

## Quickstart CLI & Python Usage

### Prerequisites
- Python 3.9+ (`matplotlib`, `numpy`, `pymupdf` / `fitz`)
- Headless Chromium / Google Chrome (for pure-vector PDF & 2× Retina PNG export)

### CLI Commands
```bash
# 1. Run built-in v15 academic-print self-test (validates all 18 gates + 0 raster PDF export)
python3 scripts/drawio_toolkit.py --self-test --png /tmp/selftest.png --pdf /tmp/selftest.pdf

# 2. List the 6 whole-paper themes, 7 strict <= 2-Hue presets, and 131 pure-vector icons
python3 scripts/drawio_toolkit.py --list-themes
python3 scripts/drawio_toolkit.py --list-presets
python3 scripts/drawio_toolkit.py --list-icons

# 3. Search & fetch open-source Iconify SVG icons (auto-sanitized & recolored to theme ink)
python3 scripts/fetch_iconify_svg.py --search "neural network" --prefix carbon,ph,lucide,tabler
python3 scripts/fetch_iconify_svg.py --fetch carbon:machine-learning-model \
  --theme morandi_sigmod --role ink --stroke-width 1.15 --drawio-style

# 4. Validate & export any .drawio XML to 2x PNG preview + tight 0-raster LaTeX PDF
python3 scripts/drawio_toolkit.py \
  --validate-and-export path/to/fig.drawio \
  --png path/to/preview_fig.png \
  --pdf path/to/fig.pdf

# 5. Audit exported PDF/PNG outer margins, top legend asymmetry & interior dead whitespace
python3 scripts/exp_plot_toolkit.py --audit-density path/to/fig.pdf

# 6. Regenerate v14 flagship showcases, legacy ex1–ex5 & theme gallery
python3 examples/build_v14_examples.py
python3 scripts/build_theme_gallery.py
python3 scripts/build_examples.py
```

### Python API (v14 Authentic Academic Print & Borderless Architecture)
```python
from pathlib import Path
from scripts.drawio_toolkit import (
    DrawioBuilder, set_paper_theme, get_academic_print_style, export_drawio
)

set_paper_theme("morandi_sigmod")
AP = get_academic_print_style("steel_coral")  # #111111 ink, 0.85px #1F2937 strokes, rounded=0, <=2 hues

b = DrawioBuilder("my-arch", "Borderless System Architecture", 460, 128)
b.add_clean_section_header(10, 8, 206, "1. Compute Plane", rule="bottom", rule_color=AP["stroke"])
b.add_borderless_zone(10, 34, 206, 84, fill=AP["wash_neutral"], accent_bar="none")
m1 = b.add_stacked_module(
    22, 48, 178, 56,
    label="<b>Transformer Stack</b><br/>L0..L31 Layers",
    layers=3, fill=AP["bg"], stroke=AP["stroke"],
    stroke_width=AP["stroke_width"], arc_size=AP["arc_size"],
    icon="transformer_stack", icon_accent="blue",
)

b.add_divider_line(230, 10, 230, 118, dashed=True, color=AP["divider"])

b.add_clean_section_header(244, 8, 206, "2. KV Storage Tier", rule="bottom", rule_color=AP["stroke"])
b.add_borderless_zone(244, 34, 206, 84, fill=AP["wash_pri"], accent_bar="none")
m2 = b.add_stacked_module(
    256, 48, 178, 56,
    label="<b>KV Page Slabs</b><br/>HBM3e Bit-Planes",
    layers=3, fill=AP["bg"], stroke=AP["stroke"],
    stroke_width=AP["stroke_width"], arc_size=AP["arc_size"],
    icon="kv_cache_pages", icon_accent="coral",
)
b.add_edge(m1, m2, stroke=AP["stroke"], stroke_width=AP["edge_width"], end_size=AP["arrow_size"])

Path("my_arch.drawio").write_text(b.to_xml_string(), encoding="utf-8")
res = export_drawio(Path("my_arch.drawio"), png_path=Path("preview_my_arch.png"), pdf_path=Path("my_arch.pdf"))
aq = res["academic_quality"]
assert not aq["cartoon_look_warning"] and not aq["border_spam_warning"]
assert not aq["whitespace_bloat_warning"] and not aq["hue_clutter_warning"]
assert not aq["text_crowding_warning"] and not aq["information_overload_warning"]
assert res["pdf_images"] == 0
```

---

## Repository Layout

```text
academic-drawio-figures/
├── SKILL.md                                         # Main Agent Skill instructions (v15, 17 Laws, 18 Gates)
├── README.md
├── LICENSE                                          # MIT
├── scripts/
│   ├── drawio_toolkit.py                            # 62 native primitives + fit/sizing helpers + 18-gate auditor
│   ├── palette_themes.py                            # 6 whole-paper themes + 7 strict 1–2 Hue presets + harmony auditor
│   ├── icon_library.py                              # 131 pure-vector SVG icons (10 categories) + make_stacked_layer_svg
│   ├── fetch_iconify_svg.py                         # Zero-dep Iconify search/fetch/sanitize/recolor CLI
│   ├── exp_plot_toolkit.py                          # Harmonized Matplotlib plot toolkit + pixel-density auditor
│   ├── build_examples.py                            # Generates ex1–ex5 & legacy 111-icon gallery
│   ├── build_theme_gallery.py                       # Generates theme_gallery.{png,pdf}
│   └── fetch_ref_papers.py                          # Optional benchmark paper PDF downloader
├── references/
│   ├── top-venue-composition-and-typography-study.md # N=30 OSDI/ICDE/VLDB cognitive budget, 4-tier scale & Gates 17–18 (v15)
│   ├── anti-cartoon-aesthetic-calibration.md        # N=30 OSDI/ICDE/VLDB vector forensics + Gate 16 spec
│   ├── icon-sources-and-tool-comparison.md          # 3-Tier icon sourcing + 7-toolchain 8-dim comparison
│   ├── prose-to-figure-playbook.md                  # 30-paper U1–U10 Matrix + 5 Sync Laws + v15 routing
│   ├── color-themes.md                              # Exact 6-stop hex tables + 7 strict 2-Hue diagram presets
│   ├── design-laws-and-palette.md                   # Laws 1–17, proportion/typography laws & 18-gate auditor specs
│   ├── icon-catalog.md                              # Full 131-icon directory across 10 categories + Iconify API
│   ├── exp-plot-standards.md                        # 4-channel experimental plot emphasis & tight-layout guide
│   └── prompt-templates.md                          # Bilingual (EN/ZH) v15 copy-paste prompts & /swarm 18-gate rubric
└── examples/
    ├── build_v14_examples.py                        # Generates v14_borderless_showcase & v14_icon_gallery
    ├── v14_borderless_showcase.{drawio,png,pdf}     # Flagship academic-print showcase (18/18 PASS, score=0)
    ├── v14_icon_gallery.{drawio,png,pdf}            # 20 fine-line v14 icons + make_stacked_layer_svg demos
    ├── theme_gallery.{png,pdf}
    ├── icon_gallery.{drawio,png,pdf}
    └── ex{1..5}_*.{drawio,png,pdf}                  # 5 mechanism/architecture showcases (0 rasters)
```

---

## License

MIT License — see [LICENSE](LICENSE).
