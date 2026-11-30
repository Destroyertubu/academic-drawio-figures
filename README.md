# `academic-drawio-figures` (v12)

> **Publication-Grade Pure-Vector Draw.io Diagrams & Zero-Contrast-Shock Matplotlib Plots for Top-Tier CS/AI/Systems Conferences**  
> *(SIGMOD · VLDB · ICDE · OSDI · SOSP · NSDI · FAST · ASPLOS · ISCA · EuroSys · SIGCOMM · NeurIPS · MLSys)*

An executable **Agent Skill** + pure-Python toolkit for generating **editable native `.drawio` XML** architecture & mechanism figures and **harmonized Matplotlib experimental plots** exported as **100% pure-vector LaTeX PDFs (`0` raster `/Image` XObjects)**.

---

## Visual Showcases (All Rendered Directly by This Toolkit — `0` Rasters, `13/13` Audit Gates PASS)

### 1. Strict `<= 2`-Hue Whole-Paper Color Engine (`6` Themes × `7` Single-Diagram Presets + `12`-Family Plot Library)
![Whole-Paper Theme Gallery](examples/theme_gallery.png)

### 2. Anti-Box-itis Industrial Platform Architecture (`teal_amber` 2-Hue Preset)
![Multimodal Platform Architecture](examples/ex3_multimodal_platform_arch.png)

### 3. Multi-Party RPC Lifelines, Virtual→Physical Slot Map & Wire Header Zoom (`steel_coral` 2-Hue Preset)
![Protocol Lifelines and Memory Map](examples/ex4_protocol_and_memory_map.png)

### 4. Baseline-vs-Ours Scheduling Gantt & SQL-to-Sharded Radix DAG / Lifecycle FSM (`steel_coral` 2-Hue Preset)
![Timeline Contrast and Code-to-DAG](examples/ex5_timeline_and_code_dag.png)

### 5. `111` Themeable Dual-Scale Morandi Duotone Pure-Vector SVG Icons (`9` Categories)
<details>
<summary>Click to view the full 111-icon specimen gallery</summary>

![111-Icon Gallery](examples/icon_gallery.png)

</details>

---

## Core Capabilities (v12)

| Pillar | What It Provides |
| :--- | :--- |
| **Strict `<= 2`-Hue Diagram Discipline (v12)** | Separates single-diagram Draw.io palettes (`get_figure_palette("steel_coral" \| "teal_amber" \| "blue_amber" \| "blue_teal" \| "indigo_amber" \| "mono_blue" \| "mono_teal")`) from the 12-family Matplotlib multi-series library (`get_series_cycle(n)`). Eliminates red+yellow+blue+green rainbows by locking `~75–85%` neutral white/stone canvas + 1 primary tonal ladder + at most 1 accent hue. |
| **30-Paper Prose-to-Figure Playbook (`U1–U10`)** | Empirically calibrated on 30 landmark systems papers (`419` figs, `213` design figs, `118` visually audited across 10 venues) with a 10-archetype decision matrix and 5 Text–Figure Bidirectional Synchronization Laws ([references/prose-to-figure-playbook.md](references/prose-to-figure-playbook.md)). |
| **`58` Native Editable Draw.io Primitives** | Multi-party RPC sequence lifelines (`add_sequence_diagram`), Baseline-vs-Ours contrasts (`add_contrast_pair` + `add_status_badge`), Gantt/swimlane timelines (`add_timeline_lanes` + `add_span_bracket` + `add_dimension_bar`), addressable slot rails & links (`add_slot_rail` + `add_mapping_links`), trapezoidal zoom lenses (`add_zoom_callout`), annotated SQL/DSL snippets (`add_code_snippet`), split-color trees/DAGs (`add_tree_dag`), lifecycle FSMs (`add_state_machine`), ring buffers (`add_ring_buffer`), plus Anti-Box-itis stage/pictorial idioms (`add_split_stage`, `add_stacked_container`, `add_icon_tile`, `add_block_arrow`, `add_slot_queue`, `add_bridge_banner`). |
| **`111` Single-Hue Pure Duotone SVG Icons** | 9 domains (`Multimodal`, `Cloud/Infra`, `Dataflow`, `Hardware`, `Storage/Index`, `AI/LLM`, `Clients`, `Operators`, `Verify/Metrics`), zero external raster/font dependencies, synced across all 6 themes × 12 accents ([references/icon-catalog.md](references/icon-catalog.md)). |
| **`13`-Gate Automated Quality Auditor** | Automatically enforces `hue_clutter_warning` (`<= 2` perceptual hue sectors), `vivid_color_warning`, `subcaption_position_warning` (bottom-aligned `(a)/(b)`), `polygon_overuse_warning`, `complexity_warning`, `tiny_font_warning` (`5.3–7.0 pt` printed), `bloated_container_warning`, `cramped_container_warning`, `verbose_box_warning`, `bullet_list_warning`, `text_overload_warning`, `box_monotony_warning`, and `code_snippet_overload_warning`, plus strict geometry validation (0 overlaps, 0 edge-box crossings) and **`0` `/Image` XObjects**. |
| **Zero-Contrast-Shock Matplotlib Toolkit** | [scripts/exp_plot_toolkit.py](scripts/exp_plot_toolkit.py) + `audit_paper_color_harmony()` unify Draw.io architecture figures and Matplotlib evaluation plots on the exact same continuous 6-stop HSL tonal ramps. |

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
# Run built-in v12 strict 2-Hue self-test (validates all 13 gates + 0 raster PDF export)
python3 scripts/drawio_toolkit.py --self-test --png /tmp/selftest.png --pdf /tmp/selftest.pdf

# List the 6 whole-paper themes, 7 strict <= 2-Hue single-diagram presets, and 111 icons
python3 scripts/drawio_toolkit.py --list-themes
python3 scripts/drawio_toolkit.py --list-presets
python3 scripts/drawio_toolkit.py --list-icons

# Validate & export any .drawio XML to 2x PNG preview + tight 0-raster LaTeX PDF
python3 scripts/drawio_toolkit.py \
  --validate-and-export path/to/fig.drawio \
  --png path/to/preview_fig.png \
  --pdf path/to/fig.pdf

# Regenerate all showcases & theme gallery
python3 scripts/build_theme_gallery.py
python3 scripts/build_examples.py
```

### Python API (Strict 2-Hue Diagram)
```python
from pathlib import Path
from scripts.drawio_toolkit import (
    DrawioBuilder, set_paper_theme, get_figure_palette, export_drawio
)

set_paper_theme("morandi_sigmod")
FP = get_figure_palette("steel_coral")  # Primary: blue ladder | Accent: coral/red | ~80% neutrals

b = DrawioBuilder("my-fig", "System Mechanism", 860, 300)
# Build using FP["pri_lt"], FP["pri_mid"], FP["pri_dk"], FP["acc_lt"], FP["acc_dk"], FP["white"], FP["stone_lt"], FP["ink"]
Path("my_fig.drawio").write_text(b.to_xml_string(), encoding="utf-8")
res = export_drawio(Path("my_fig.drawio"), png_path=Path("preview_my_fig.png"), pdf_path=Path("my_fig.pdf"))
assert not res["academic_quality"]["hue_clutter_warning"]
assert res["pdf_images"] == 0
```

---

## Repository Layout

```text
academic-drawio-figures/
├── SKILL.md                             # Main Agent Skill instructions (v12)
├── README.md
├── LICENSE                              # MIT
├── scripts/
│   ├── drawio_toolkit.py                # 58 native Draw.io primitives + 13-gate auditor + 0-raster exporter
│   ├── palette_themes.py                # 6 whole-paper themes + 7 strict 1–2 Hue presets + harmony auditor
│   ├── icon_library.py                  # 111 single-hue pure-vector Morandi duotone SVG icons (9 categories)
│   ├── exp_plot_toolkit.py              # Harmonized Matplotlib evaluation plot toolkit (0-raster audit)
│   ├── build_examples.py                # Generates ex1–ex5 & icon_gallery
│   ├── build_theme_gallery.py           # Generates theme_gallery.{png,pdf}
│   └── fetch_ref_papers.py              # Optional benchmark paper PDF downloader
├── references/
│   ├── prose-to-figure-playbook.md      # 30-paper U1–U10 Archetype Matrix + 5 Bidirectional Sync Laws
│   ├── color-themes.md                  # Exact 6-stop hex tables + 7 strict 2-Hue diagram presets
│   ├── design-laws-and-palette.md       # Empirical proportion laws (n=577) + 13-gate auditor specs
│   ├── icon-catalog.md                  # Full 111-icon directory across 9 categories
│   ├── exp-plot-standards.md            # 4-channel experimental plot emphasis guide
│   └── prompt-templates.md              # Bilingual (EN/ZH) copy-paste agent prompts
└── examples/
    ├── theme_gallery.{png,pdf}
    ├── icon_gallery.{drawio,png,pdf}
    └── ex{1..5}_*.{drawio,png,pdf}      # 5 verified v12 showcases (13/13 gates PASS, 0 rasters)
```

---

## License

MIT License — see [LICENSE](LICENSE).
