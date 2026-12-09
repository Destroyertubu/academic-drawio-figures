# `academic-drawio-figures` (v20 — Evidence-Driven Figure Design Pipeline, Hybrid Publication Asset Policy, Real-Data Provenance & 4-Track Layered Audit)

> **Publication-Grade Editable Draw.io Architectures, AI / Cognitive / Systems Mechanism Schematics, Multi-Panel Hybrid Composites, Diagram-as-Code Topologies & Statistically Honest Matplotlib Plots**  
> *(*Nature* · *Nature Comms* · *NeurIPS* · *ICML* · *ICLR* · *CVPR* · *ICCV* · *ACL* · *EMNLP* · *SIGMOD* · *VLDB* · *ICDE* · *OSDI* · *SOSP* · *NSDI* · *FAST* · *ASPLOS* · *ISCA* · *EuroSys* · *SIGCOMM* · *MLSys*)*

An executable **Agent Skill** + Python toolkit for designing, assembling, and verifying scientific figures across papers, oral slides, posters, and `390 px` mobile feeds:
- **v20 8-Step Evidence-to-Figure Design Pipeline & Stdlib Planner** ([SKILL.md](SKILL.md), [scripts/figure_design_planner.py](scripts/figure_design_planner.py)): Structured `figure_spec` IR validation (`validate-spec`), relation-to-encoding decision routing, task-driven real reference study (`2–4` structurally matched published references), `2–3` distinct composition candidates (with a `1`-candidate `complexity="auxiliary"` fast-path), `4`-way domain asset routing (`route-assets`), text-free/arrow-free isolated AI symbolic asset prompting (`ai-prompt`), and multi-turn revision constraint preservation (`check-revision`).
- **Unified `asset_policy` (`"hybrid_publication"` Default vs. `"vector_only"`) & Editable Granularity** ([scripts/drawio_toolkit.py](scripts/drawio_toolkit.py), [scripts/composite_figure_toolkit.py](scripts/composite_figure_toolkit.py), [scripts/multi_engine_toolkit.py](scripts/multi_engine_toolkit.py)): Clearly separates container format (`.drawio`/`.svg`/`.pdf`), editable object granularity (`object_level_hybrid` vs. `full_vector_paths`), and vector path granularity. Supports controlled `>= 300 DPI` empirical photos/microscopy, licensed biomedical PNGs, and Matplotlib per-artist `rasterized=True` heavy scatter clouds alongside crisp editable vector text, math, axes, and connectors (`DrawioBuilder.add_asset_image`, `verify_pdf_asset_policy`), while strictly forbidding AI-generated empirical evidence and keeping `asset_policy="vector_only"` (`0` `/Image` XObjects) available on demand.
- **Strict Real-Data Isolation & Programmatic Experimental Plot Verification** ([scripts/exp_plot_toolkit.py](scripts/exp_plot_toolkit.py), [scripts/scientific_idioms.py](scripts/scientific_idioms.py)): Production plotters require verified experimental arrays and reject `None` or `provenance="generated"` inputs (synthetic showcase data builders live exclusively in [examples/demo_scientific_idioms.py](examples/demo_scientific_idioms.py)). Ships two-way *Weissgerber* statistical honesty (`validate_plot_data_provenance`), `plot_paired_comparison`, variable-driven Crameri color selection (`select_variable_colormap`), *PlotGen*-style `audit_experimental_plot` (`numeric_fidelity`, `text_and_units`, `visual_clarity`), and PyMuPDF z-ordered `audit_pdf_zero_overlap` (`--audit-overlap`).
- **Separated 4-Track Audit, 3-Tier `layered_audit` & Semantics-Aware Routing** ([scripts/drawio_toolkit.py](scripts/drawio_toolkit.py)): Separates hard gates (`scientific_correctness` + `readability_and_integrity`) from genre- and complexity-aware `style_and_composition` heuristics — adding *DiagramEval*-inspired `audit_semantic_graph` (node, directed-edge polarity, branch & loop verification), `edge_semantics` (`"dataflow" | "controlflow" | "topology" | "geometry" | "projection"` allowing straight oblique links on true graphs/rays/projections), and de-gamified `primitive_inventory`.

**Scope and validation.** Follow the user's skill-invocation and scope rules; these instructions do not override a slash-command-only policy. Project aesthetic targets are advisory heuristics subordinate to user constraints, venue specifications, and scientific accuracy. `export_drawio` uses the repository's SVG-subset + Chromium renderer (`renderer="toolkit_svg"`), not Draw.io Desktop; run density, CVD/luminance, mobile/talk readability, visual inspection (`read_file`), and native Draw.io Desktop round-trip checks separately as needed ([references/semantic-review-and-rendering.md](references/semantic-review-and-rendering.md)).

---

## Core Capabilities (v20)

| Pillar | What It Provides |
| :--- | :--- |
| **NEW (v20): 8-Step Figure Planner & `figure_spec` IR** | `100%` Python stdlib [scripts/figure_design_planner.py](scripts/figure_design_planner.py) (`validate_figure_spec`, `route_entity_asset`, `build_isolated_ai_asset_prompt`, `check_revision_preservation`) + on-demand progressive loading of `1–2` task-relevant `references/*.md` files from a slimmed `~24 KB` [SKILL.md](SKILL.md) orchestrator. |
| **NEW (v20): `hybrid_publication` vs. `vector_only` Asset Policy** | `DrawioBuilder.add_asset_image` (SVG + header-inspected `>= 300 DPI` PNG/JPEG with `asset_manifest` provenance), `verify_pdf_asset_policy`, and `audit_svg(..., asset_policy=...)` matching *Nature* final-artwork specs while blocking `role="empirical_evidence", provenance="generated"`. |
| **NEW (v20): Real-Data Provenance & 3-Track Plot Audit** | Strict isolation of synthetic demo builders into `examples/demo_scientific_idioms.py`; `validate_plot_data_provenance` (blocks summary-to-raw scatter/violin/paired fabrication), `plot_paired_comparison`, `select_variable_colormap`, and `audit_experimental_plot`. |
| **NEW (v20): `audit_semantic_graph`, 3-Tier `layered_audit` & `edge_semantics`** | *DiagramEval* + *PaperBanana-Interact* structural graph checker (`audit_semantic_graph`), 3-tier `layered_audit` (`scientific_correctness`, `readability_and_integrity`, `style_and_composition`), semantics-aware oblique routing (`edge_semantics`), and de-gamified `complexity="auxiliary"` fast-path. |
| **Native Editable Draw.io Primitives & `143` Vector Icons** | [scripts/drawio_toolkit.py](scripts/drawio_toolkit.py) + [scripts/icon_library.py](scripts/icon_library.py): `add_orthogonal_edge`, `add_uniform_arc_edge`, adaptive `F0–F3` `add_boundary_frame`, ResNet/Transformer/U-Net/CLIP/MoE primitives, FastLanes memory/slot/timeline/RPC/DAG helpers, proportional Helvetica `recommended_box_size`, and medium-adaptive 4-tier `recommend_typography`. |
| **Hybrid Multi-Panel Composer & Medium Readability Auditor** | [scripts/composite_figure_toolkit.py](scripts/composite_figure_toolkit.py) (`PanelSpec`, `compose_hybrid_vector_figure`, `audit_spatial_balance`, `audit_mobile_and_talk_readability`) uniting Draw.io/SVG schematics with Matplotlib panels (`nature_lower` `a–d` or `informs_paren` `(a)–(d)`). |
| **Whole-Paper Color Engine & `12` Crameri Scientific Colormaps** | [scripts/palette_themes.py](scripts/palette_themes.py): `6` academic themes × `12` harmonized plot families + `SCIENTIFIC_COLORMAPS` (`batlow`, `vik`, `roma`, `lipari`, `navia`, `okabe_ito`, ...), Machado 3-CVD + CIE $L^*$ `audit_colormap_cvd_and_luminance`, and `get_medium_profile`. |
| **Multi-Engine Diagram-as-Code CLI** | [scripts/multi_engine_toolkit.py](scripts/multi_engine_toolkit.py) + [references/diagram-as-code-engines.md](references/diagram-as-code-engines.md): unified theming, rendering, and `layered_audit` across **D2 (`--layout=tala\|elk`), Mermaid, Direct SVG, Typst+CeTZ/Fletcher, Graphviz/DOT, PlantUML, Python Diagrams, Structurizr DSL, Excalidraw & TikZ**. |

---

## Visual Capability Showcases (Local Regression & Layout Examples)

*(Note: Quantitative/manifold showcase plates below use explicit synthetic demo data from `examples/demo_scientific_idioms.py` [`provenance="synthetic_demo"`] solely to demonstrate visual idioms and layout regression. Production manuscript plots require verified user data.)*

### 1. Multi-Panel Cognitive & Cortical Alignment Composites (`examples/v18_neurocogmap_*.png`)
3D sulcal-shaded inflated cortical hemispheres, isometric layer stacks & hierarchy pyramids, circular Bezier chord connectomes, Layer×Parcel bubble matrices, alluvial/Sankey flows, 95% CI forest shifts, radial polar charts, and lower-triangle RSA matrices:
![v18 NeuroCogMap Overview and Structure](examples/v18_neurocogmap_overview_and_structure.png)
![v18 NeuroCogMap Hallucination and Cortex](examples/v18_neurocogmap_hallucination_and_cortex.png)

### 2. Editable Native Draw.io Classic AI Mechanisms (`ResNet`, `Transformer`, `5-Level U-Net`, `CLIP` & Attribution Grid)
100% native editable `.drawio` XML (`examples/v18_classic_ai_unet_resnet_transformer.drawio`, `examples/v18_classic_ai_clip_and_gradcam.drawio`):
![v18 Classic AI ResNet Transformer U-Net](examples/v18_classic_ai_unet_resnet_transformer.png)
![v18 Classic AI CLIP and Grad-CAM](examples/v18_classic_ai_clip_and_gradcam.png)

### 3. Optimization-to-Manifold & `信 · 达 · 雅` Methodology Demonstrations
![v18 MoE Oral Optimization to Evidence](examples/v18_moe_oral_optimization_to_evidence.png)
![v18 Xin Da Ya Methodology Masterclass](examples/v18_xin_da_ya_methodology_masterclass.png)

### 4. Adaptive `F3` Hybrid Framing, `F0` Borderless Print, Mechanics (`ex4`, `ex5`), Icons & Whole-Paper Themes
![v16 Adaptive Hybrid Framing Showcase](examples/v16_adaptive_framing_showcase.png)
![v14 Borderless Academic Print Showcase](examples/v14_borderless_showcase.png)

<details>
<summary>Click to view protocol/memory/timeline examples (ex4, ex5), 143-icon galleries, theme gallery & v17 compact variants</summary>

![Protocol Lifelines and Memory Map](examples/ex4_protocol_and_memory_map.png)
![Timeline Contrast and Code-to-DAG](examples/ex5_timeline_and_code_dag.png)
![v14 Scientific & Stacked Icon Gallery](examples/v14_icon_gallery.png)
![Whole-Paper Theme Gallery](examples/theme_gallery.png)
![111-Icon Gallery](examples/icon_gallery.png)
![Multimodal Platform Architecture](examples/ex3_multimodal_platform_arch.png)
![v17 NeuroCogMap Cognitive Composite](examples/v17_neurocogmap_cognitive_composite.png)
![v17 Classic AI and MoE Da Showcase](examples/v17_classic_ai_and_moe_da.png)
![v17 Xin Statistical and Embedding Honesty](examples/v17_xin_statistical_and_embedding_honesty.png)
![v17 Da Ya Medium and Crameri Color](examples/v17_da_ya_medium_and_crameri_color.png)

</details>

---

## Installation as an Agent Skill

```bash
# Option 1 — Universal Skills CLI
npx skills add Destroyertubu/academic-drawio-figures

# Option 2 — Direct Git Clone (Antigravity / Claude Code / Codex & Universal Agents)
git clone https://github.com/Destroyertubu/academic-drawio-figures.git ~/.gemini/config/skills/academic-drawio-figures
git clone https://github.com/Destroyertubu/academic-drawio-figures.git ~/.claude/skills/academic-drawio-figures
git clone https://github.com/Destroyertubu/academic-drawio-figures.git ~/.agents/skills/academic-drawio-figures
```

---

## Quickstart CLI & Python Usage

### Prerequisites
- Python 3.9+ (`matplotlib`, `numpy`, `pymupdf` / `fitz`, `Pillow`; `figure_design_planner.py` and `fetch_iconify_svg.py` use 100% Python stdlib)
- Headless Chromium / Google Chrome (for SVG-to-PDF & 2× Retina PNG export)

### CLI Commands
```bash
# 1. v20 Figure Design Planner (validate Figure IR, route 4-way assets, build text-free AI asset prompts, check revisions)
python3 scripts/figure_design_planner.py validate-spec path/to/figure_spec.json
python3 scripts/figure_design_planner.py route-assets path/to/figure_spec.json --domain cs_ai
python3 scripts/figure_design_planner.py ai-prompt \
  --object "Cryo-EM microscope column" --structures "electron gun,condenser lens,sample stage"
python3 scripts/figure_design_planner.py check-revision prev_spec.json next_spec.json

# 2. Draw.io self-test, theme/icon catalogs, and optional Iconify SVG fetch
python3 scripts/drawio_toolkit.py --self-test --png /tmp/selftest.png --pdf /tmp/selftest.pdf
python3 scripts/drawio_toolkit.py --list-themes
python3 scripts/drawio_toolkit.py --list-icons
python3 scripts/fetch_iconify_svg.py --search "neural network" --prefix carbon,ph,lucide,tabler

# 3. Validate & export .drawio (toolkit SVG renderer; layered_audit separates hard gates from style advisories)
python3 scripts/drawio_toolkit.py \
  --validate-and-export path/to/fig.drawio \
  --asset-policy hybrid_publication \
  --complexity flagship \
  --figure-genre systems_arch \
  --png path/to/preview_fig.png \
  --pdf path/to/fig.pdf

# 4. Verify PDF zero-overlap, density, asset_policy (hybrid_publication vs. vector_only), spatial balance & mobile legibility
python3 scripts/exp_plot_toolkit.py --audit-overlap path/to/fig.pdf
python3 scripts/exp_plot_toolkit.py --audit-density path/to/fig.pdf
python3 scripts/composite_figure_toolkit.py verify-asset-policy path/to/fig.pdf --asset-policy hybrid_publication --min-dpi 300
python3 scripts/composite_figure_toolkit.py verify-pdf path/to/fig.pdf --asset-policy vector_only
python3 scripts/composite_figure_toolkit.py audit-balance path/to/preview_fig.png --genre composite
python3 scripts/composite_figure_toolkit.py audit-readability path/to/fig.pdf --medium social_mobile

# 5. Multi-Engine Diagram-as-Code CLI (D2, Mermaid, Direct SVG, Typst, DOT, PlantUML, Diagrams, Structurizr, Excalidraw)
python3 scripts/multi_engine_toolkit.py doctor
python3 scripts/multi_engine_toolkit.py emit-theme d2 --theme morandi_sigmod --slot double -o arch.d2
python3 scripts/multi_engine_toolkit.py audit-svg arch.svg --asset-policy hybrid_publication --genre topology
python3 scripts/multi_engine_toolkit.py render arch.svg --png preview_arch.png --pdf arch.pdf --asset-policy hybrid_publication

# 6. Run full unit & acceptance test suites
python3 -B -m unittest discover -s tests -v
python3 -B scripts/test_multi_engine_toolkit.py
```

### Python API — (A) v20 Draw.io Editable Schematic, Controlled Hybrid Asset & Structural Graph Audit
```python
import sys
from pathlib import Path
sys.path.insert(0, "scripts")
from drawio_toolkit import (
    DrawioBuilder, set_paper_theme, get_academic_print_style,
    audit_semantic_graph, audit_academic_quality, export_drawio,
)

set_paper_theme("morandi_sigmod")
AP = get_academic_print_style("steel_coral")

b = DrawioBuilder("v20-multimodal-arch", "Hybrid Multimodal Mechanism", 520, 180, asset_policy="hybrid_publication")
b.add_boundary_frame(12, 14, 496, 152, title="Multimodal Encoder & Sparse Router", border_style="solid", fill="wash")

# Real empirical input or symbolic illustration embedded with explicit provenance & >=300 DPI check:
inp = b.add_rect(28, 56, 118, 42, "<b>Observed Input</b><br/>224×224 Patch Stream", fill=AP["bg"], stroke=AP["stroke"])
enc = b.add_rect(188, 56, 124, 42, "<b>Vision Encoder</b><br/>ViT Patch Tokens", fill=AP["bg"], stroke=AP["stroke"])
out = b.add_rect(354, 56, 134, 42, "<b>Top-k Expert Gate</b><br/>Active Experts {E1, E4}", fill=AP["pri_lt"], stroke=AP["stroke"])

b.add_orthogonal_edge(inp, enc, label="patches", stroke=AP["stroke"])
b.add_orthogonal_edge(enc, out, label="z_t", stroke=AP["stroke"])

xml_text = b.to_xml_string()
graph_audit = audit_semantic_graph(
    xml_text,
    expected_spec={
        "entities": ["Observed Input", "Vision Encoder", "Top-k Expert Gate"],
        "relations": [("Observed Input", "Vision Encoder"), ("Vision Encoder", "Top-k Expert Gate")],
    },
)
assert graph_audit["passed"], graph_audit

Path("multimodal_arch.drawio").write_text(xml_text, encoding="utf-8")
qa = audit_academic_quality(Path("multimodal_arch.drawio"), asset_policy="hybrid_publication", complexity="standard", genre="ai_mechanism")
assert qa["layered_audit"]["scientific_correctness"]["passed"]
res = export_drawio(Path("multimodal_arch.drawio"), png_path=Path("preview_arch.png"), pdf_path=Path("multimodal_arch.pdf"))
```

### Python API — (B) v20 Provenance-Verified Experimental Plot & Multi-Panel Hybrid Composite
```python
import sys
import matplotlib.pyplot as plt
sys.path.insert(0, "scripts")
from exp_plot_toolkit import (
    validate_plot_data_provenance, select_variable_colormap,
    plot_paired_comparison, plot_cortical_or_functional_map, audit_experimental_plot,
)
from composite_figure_toolkit import (
    PanelSpec, compose_hybrid_vector_figure, verify_pdf_asset_policy,
)

before_vals = [61.2, 54.0, 68.5, 49.0, 72.1]
after_vals  = [69.4, 62.8, 74.1, 58.3, 78.6]
tasks       = ["MMLU", "MATH", "GPQA", "ARC", "GSM8K"]

validate_plot_data_provenance(
    {"raw_values": {"Before": before_vals, "After": after_vals}, "paired_ids": tasks, "provenance": "observed"},
    plot_kind="paired_comparison",
)

cmap = select_variable_colormap("sequential", cvd_safe=True)["cmap"]  # -> "batlow"
fig_brain, ax_b = plt.subplots(figsize=(3.2, 2.2))
plot_cortical_or_functional_map(
    ax_b, {"Prefrontal": 0.46, "Temporal": 0.44, "Parietal": 0.39, "Occipital": 0.14},
    view="lateral", cmap=cmap, show_colorbar=True, cbar_label="Alignment r",
)

fig_pair, ax_p = plt.subplots(figsize=(3.2, 2.2))
plot_paired_comparison(ax_p, before=before_vals, after=after_vals, labels=tasks)
ax_p.set_ylabel("Accuracy (%)")
assert audit_experimental_plot(fig_pair)["passed"]

comp = compose_hybrid_vector_figure(
    panels=[
        PanelSpec("a", fig_brain, x_in=0.05, y_in=0.05, w_in=3.45, h_in=2.45,
                  title="Cortical Functional Alignment", label_style="nature_lower"),
        PanelSpec("b", fig_pair, x_in=3.60, y_in=0.05, w_in=3.45, h_in=2.45,
                  title="Paired Task Intervention", label_style="nature_lower"),
    ],
    out_svg="composite.svg", out_pdf="composite.pdf", out_png="preview_composite.png",
    width_in=7.1, asset_policy="hybrid_publication",
)
policy_rep = verify_pdf_asset_policy("composite.pdf", asset_policy="hybrid_publication", min_dpi=300)
assert policy_rep["passed"]
```

---

## Repository Layout

```text
academic-drawio-figures/
├── SKILL.md                                         # Slimmed v20 Agent Skill orchestrator (Steps 0–7 + progressive reference routing)
├── README.md
├── LICENSE                                          # MIT
├── scripts/
│   ├── figure_design_planner.py                     # NEW (v20): Stdlib Figure IR validator, 4-way asset router, AI asset prompt & revision checker
│   ├── drawio_toolkit.py                            # v20: asset_policy, add_asset_image, edge_semantics, 3-tier layered_audit & audit_semantic_graph
│   ├── composite_figure_toolkit.py                  # v20: hybrid_publication / vector_only multi-panel composer & verify_pdf_asset_policy
│   ├── multi_engine_toolkit.py                      # v20: Multi-engine Diagram-as-Code CLI with genre-aware layered_audit
│   ├── exp_plot_toolkit.py                          # v20: validate_plot_data_provenance, plot_paired_comparison, select_variable_colormap, audit_experimental_plot, audit_pdf_zero_overlap
│   ├── scientific_idioms.py                         # v20: 14 Nature/NeurIPS vector idioms (strictly requiring real verified input data)
│   ├── palette_themes.py                            # 6 themes + 7 2-Hue presets + 12 Crameri SCIENTIFIC_COLORMAPS + CVD/L* auditor + medium profiles
│   ├── icon_library.py                              # 143 pure-vector SVG icons across 11 categories + make_stacked_layer_svg
│   ├── fetch_iconify_svg.py                         # Zero-dep Iconify search/fetch/sanitize/recolor CLI
│   ├── test_multi_engine_toolkit.py                 # Multi-engine & SVG->PDF verification suite
│   ├── build_examples.py                            # Generates ex1–ex5 & legacy 111-icon gallery
│   ├── build_theme_gallery.py                       # Generates theme_gallery.{png,pdf}
│   └── fetch_ref_papers.py                          # Optional benchmark paper PDF downloader
├── tests/
│   ├── test_v20_acceptance_scenarios.py             # NEW (v20): 8-scenario end-to-end forward acceptance suite
│   ├── test_v20_data_isolation.py                   # NEW (v20): Real-data vs. demo-data isolation & provenance/plot audit tests
│   ├── test_v20_drawio_policy.py                    # NEW (v20): Draw.io asset_policy, add_asset_image, edge_semantics & audit_semantic_graph tests
│   ├── test_v20_hybrid_and_planner.py               # NEW (v20): Hybrid composite policy & figure_design_planner tests
│   ├── test_v19_routing_and_zero_overlap.py         # Law 23–24 connector routing, Gates 19–20, PDF zero-overlap & label solver suite
│   ├── test_v18_publication_parity.py               # Showcase plates, 3D cortical mesh & AI Draw.io primitive regression tests
│   ├── test_v17_xin_da_ya.py                        # Crameri CVD/L*, statistical/cortical & mobile/talk legibility regression tests
│   ├── test_export_contract.py                      # Export contract, arrow validation & native padding tests
│   ├── test_stacked_group.py                        # Native borderless stacked-module group tests
│   └── test_semantic_example.py                     # Controlled semantic-framing example test
├── references/
│   ├── prose-to-figure-playbook.md                  # v20 Steps 0–3 front-end + U1–U15 Matrix + 5 Sync Laws + 13 Worked Recipes
│   ├── publication-parity-rubric.md                 # v20 Explanatory Subtraction Test, relation-driven metaphors & Goldilocks balance
│   ├── icon-sources-and-tool-comparison.md          # v20 4-way asset routing, licensing rules & 2013–2026 figure research/tool boundaries
│   ├── semantic-review-and-rendering.md             # v20 editable granularity, asset manifests, 4-track audit & native Desktop checks
│   ├── exp-plot-standards.md                        # v20 real-data isolation, Weissgerber provenance, variable colormaps & 3-track plot audit
│   ├── design-laws-and-palette.md                   # v20 3-tier layered_audit, F0–F3 framing, 4-tier typography & edge_semantics
│   ├── prompt-templates.md                          # Bilingual (ZH/EN) v20 prompts (Steps 0–7, auxiliary fast-path, iterative revision, /swarm)
│   ├── xin-da-ya-methodology-and-ai-archetypes.md   # Deep dive on AI, NeuroCogMap & scientific visualization archetypes (U11–U15)
│   ├── diagram-as-code-engines.md                   # D2, Mermaid, Direct SVG, Typst+CeTZ/Fletcher, DOT, PlantUML, Diagrams, Structurizr, Kroki
│   ├── color-themes.md                              # 6-theme hex tables, 12 Crameri colormaps, CVD specs & medium profiles
│   ├── icon-catalog.md                              # Full 143-icon catalog across 11 categories
│   ├── adaptive-framing-and-boundaries.md           # Empirical N=44 Systems/DB framing study (F0–F3)
│   ├── top-venue-composition-and-typography-study.md # Empirical N=30 OSDI/ICDE/VLDB cognitive budget & typography forensics
│   └── anti-cartoon-aesthetic-calibration.md        # Empirical N=30 OSDI/ICDE/VLDB vector print forensics
└── examples/
    ├── demo_scientific_idioms.py                    # NEW (v20): Explicit synthetic demo data builders (is_demo=True) isolated from production scripts
    ├── build_v18_*.py / v18_*.{drawio,svg,png,pdf}  # Local capability & regression showcase plates
    ├── build_v17_xin_da_ya_showcases.py / v17_*     # Compact methodology & medium showcases
    ├── build_v16_examples.py / v16_*                # F3 Hybrid framing showcase + build_semantic_framing_example.py
    ├── build_v14_examples.py / v14_*                # F0 Borderless print & 20 fine-line icon showcase
    └── theme_gallery.* / icon_gallery.* / ex{1..5}_* # Whole-paper theme specimen & mechanism showcases
```

---

## License

MIT License — see [LICENSE](LICENSE).
