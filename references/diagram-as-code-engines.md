# Multi-Engine Diagram-as-Code Guide (`academic-drawio-figures`)

> **Purpose**: Complete multi-engine routing, syntax cookbook, and automated render-and-verify pipeline extending `academic-drawio-figures` beyond Draw.io v16 + Matplotlib into the full **Diagram-as-Code ecosystem** — pairing **Declarative Auto-Layout** (**D2, Mermaid, Graphviz/DOT, PlantUML, Python Diagrams, Structurizr DSL**) with **Precision / Post-Editable Vector** (**Draw.io v16, Direct Pure SVG / HTML-SVG, Typst + CeTZ / Fletcher, TikZ, Excalidraw, React Flow + ELK/Dagre**) and **Kroki** unified rendering.
>
> See also [references/icon-sources-and-tool-comparison.md](./icon-sources-and-tool-comparison.md) for the 8-dimension academic-print deep dive & 3-tier vector icon catalog.

---

## 1. Two Core Paradigms: Auto-Layout vs. Precision / Editable Vector

Choose the paradigm first — it determines whether AI spends effort on **structure** or **coordinates**:

| Paradigm | What the AI Specifies | When It Wins | Engines in This Skill |
| :--- | :--- | :--- | :--- |
| **Paradigm A — Declarative Auto-Layout** (*“有哪些节点、节点之间有什么关系”*) | Nodes, nested containers/clusters, and edges; the **layout engine** handles placement and orthogonal routing | Complex distributed topologies (`12–30+` nodes), query/call DAGs, standard UML protocols, cloud/K8s infra, multi-view C4 docs, fast doc flowcharts | **Tier 1 Primary**: **D2**, **Mermaid**<br>**Tier 2 Specialized**: **Graphviz/DOT**, **PlantUML**, **Python Diagrams**, **Structurizr DSL** |
| **Paradigm B — Precision Layout & Post-Edit Vector** (*“每个图形放在哪里、具体怎么画，或生成后拖拽修改”*) | Exact coordinates, bit/byte rulers, margins, typography, custom vector paths, native math, or GUI-draggable objects | Co-authored SIGMOD/VLDB/OSDI/SOSP camera-ready architectures, exact byte layouts (`U3`), aligned Gantt timelines (`U4`), math-rich proofs, advisor GUI edits | **Core**: **Draw.io v16 (`drawio_toolkit.py`)**<br>**Tier 1 Primary**: **Direct Pure SVG / HTML-SVG**, **Typst + CeTZ / Fletcher**<br>**Tier 2 Specialized**: **Excalidraw JSON**, **LaTeX TikZ**, **React Flow + ELK/Dagre** *(interactive web)* |
| **Quantitative Data Plots** | Verbatim CSV/JSON benchmarks, CDFs, rooflines, latency breakdowns | **ALL** empirical evaluation charts (`U5`) — NEVER draw data charts in diagram engines! | **Core**: **Matplotlib (`scripts/exp_plot_toolkit.py`)** |

---

## 2. Complete Tiered Engine Selection Matrix

### Tier 1 — Primary Engines (Default Systems/DB Paper & Engineering Routing)

| Engine & Format | Paradigm | Best-Fit Systems/DB Archetypes (`U1–U10`) & Tasks | Trade-Offs & Required Guardrails |
| :--- | :--- | :--- | :--- |
| **Draw.io v16 XML** (`.drawio` via `drawio_toolkit.py`) | Precision + GUI Edit | **Default for co-authored papers (`U1–U4`, `U6`, `U8`, `U10`)**: adaptive `F0–F3` system overviews, byte layouts, RPC lifelines, Gantt timelines | Universal advisor GUI drag-editing + `63` primitives + `131` local icons + `18`-gate auditor + `0`-raster Chrome PDF. |
| **D2** (`.d2`) | Auto-Layout *(Tier 1)* | **Layered system/storage/microservice architectures (`U1`, `U7`, `U8`, `12–30+` nodes)** with multi-layer nested containers & dense cross-edges | Pluggable layout engines (`--layout=tala` [MPL-2.0 since v0.9.0] / `elk` / `dagre`); inject active paper theme via `multi_engine_toolkit.py emit-theme d2` and use `style.stroke: transparent` for borderless sub-zones. |
| **Mermaid** (`.mmd` / Markdown) | Auto-Layout *(Tier 1)* | **Rapid flowcharts, sequence, state, ER diagrams & technical doc / GitHub README architecture overviews** | Concise & fast to iterate; style with `%%{init: {'theme': 'base', ...}}%%` (`emit-theme mermaid`) for clean docs, and promote to Draw.io / D2 / SVG / Typst when camera-ready micro-layout precision is required. |
| **Direct Pure SVG** (`.svg`) *(+ HTML/CSS Grid + Inline SVG)* | Precision Vector *(Tier 1)* | **Strict-dimension schematics, exact bit/byte layouts, custom hardware datapaths, dense multi-column grids & technical illustrations (`U1`, `U3`, `U6`, `U9`, `U10`)** | Full visual precision over size, margins, colors, fonts & curves; start from `emit-theme svg --slot double\|single`, audit with `audit-svg` (`0` `<image>`/`<filter>`), export to `0`-raster PDF via local Chrome. |
| **Typst + CeTZ / Fletcher** (`.typ`) | Precision Vector *(Tier 1)* | **Math-heavy schematics, formal memory maps, state machines, flowcharts, trees/DAGs & commutative/protocol proofs (`U3`, `U4`, `U6`, `U7`)** | `CeTZ` (TikZ/Processing-inspired vector drawing) + `Fletcher` (node-and-arrow diagrams on CeTZ); native math + body-text co-typesetting, `0.6–0.8 pt` print hairlines, sub-second pure-vector PDF compile. |
| **Matplotlib** (`exp_plot_toolkit.py`) | Quantitative Plot | **ALL empirical evaluation figures (`U5`)**: bar, line, CDF, roofline, latency breakdown, heatmap | Shares the exact locked `palette_themes.py` theme; verified by `audit_figure_density()` + `audit_paper_color_harmony()`. |

### Tier 2 — Specialized Extended Engines

| Engine & Format | Paradigm | When to Choose This Engine | Trade-Offs & Guardrails |
| :--- | :--- | :--- | :--- |
| **Graphviz / DOT** (`.dot` / `.gv`) | Auto-Layout | **Dependency graphs, call graphs, query operator DAGs, network graphs (`U7`)** — including programmatically generated DOT | Delegates node/edge layout (`dot`, `neato`, `fdp`, `sfdp`) + `subgraph cluster_*`; split dense graphs or constrain ranks (`rank=same`, `splines=ortho`). |
| **PlantUML** (`.puml`) | Auto-Layout | **Standard UML software design (`U8`)**: class, sequence, activity, component & deployment diagrams emphasizing formal UML semantics | Comprehensive UML diagram types; apply `skinparam shadowing false` + `roundCorner 0` (`emit-theme plantuml`). |
| **Python Diagrams** (`.py`, `diagrams`) | Auto-Layout (Code) | **Cloud / infrastructure / Kubernetes deployment topologies** (AWS, Azure, GCP, K8s icons) & **batch/config-driven generation** via Python loops/functions | Requires `pip install diagrams` + local Graphviz (`dot`); set `outformat="svg", show=False` and route through `multi_engine_toolkit.py render` for `0`-raster PDF. |
| **Structurizr DSL** (`.dsl`) | Auto-Layout (Model) | **Continuously maintained C4 software architecture docs** needing consistent *System Context + Container + Component* views | **D2 vs. Structurizr**: Use **D2** to describe *one* diagram's components/groups directly; use **Structurizr DSL** to maintain a **shared model** generating an overall architecture + subsystem drill-down views. High modeling overhead for a single figure. |
| **Excalidraw** (`.excalidraw` JSON) | Editable Draft | **“AI drafts first → human drags & refines”**, whiteboard architecture discussions, teaching schematics | Open JSON format; use `build_excalidraw_json(...)` in `multi_engine_toolkit.py` so boxes, container-bound text, and bound arrows stay attached during drag-editing. Rebuild cleanly in Draw.io/SVG/Typst for camera-ready PDFs. |
| **LaTeX TikZ / PGF** (`.tex`) | Precision Vector | Inline `.tex` trees (`forest`), automata, and compact schematics sharing exact LaTeX macros & fonts | Steep maintenance for co-authors; prefer Typst + CeTZ/Fletcher or Direct SVG unless `.tex` macro parity is mandatory. |
| **React Flow + ELK / Dagre** (`.tsx`) | Interactive Web App | **Interactive graph web applications** (draggable, click-to-expand, dynamic architecture browsers, query-plan viewers, workflow editors) | Frontend web stack (`@xyflow/react` + `elkjs` / `@dagrejs/dagre`); requires web frontend code rather than static LaTeX PDF export. |

---

## 3. Quick Goal-to-Tool Lookup

| Primary Goal | First Choice | Alternative / Escalation |
| :--- | :--- | :--- |
| Camera-ready SIGMOD/VLDB/OSDI/SOSP figure with advisor GUI drag-edit | **Draw.io v16 (`drawio_toolkit.py`)** | **Direct Pure SVG / HTML-SVG** |
| Fast flowchart for README or technical documentation | **Mermaid** | **D2** (if nested containers grow) |
| Layered system architecture, nested modules & grouped components (`12–30+` nodes) | **D2** (`--layout=tala` / `elk`) | **Draw.io v16** (`<= 16` modules) |
| Dependency graph, call graph, query operator DAG, network graph | **Graphviz / DOT** | **D2** (multi-tier container grouping) |
| Standard UML class / sequence / activity / component / deployment diagram | **PlantUML** | **Draw.io `add_sequence_diagram`** (for camera-ready RPCs) |
| Cloud / Kubernetes deployment topology with AWS/Azure/GCP/K8s icons (or config-driven batch) | **Python Diagrams** | **D2** (clean non-cloud boxes) |
| Long-lived multi-level C4 architecture documentation (overview + drill-down views) | **Structurizr DSL** | **D2** (single standalone view) |
| AI draws initial draft, human continues drag-editing | **Excalidraw** (`.excalidraw`) or **Draw.io v16** | Finalize camera-ready in **Draw.io v16** |
| Formula-rich paper method diagram, exact byte/bit layout, or fine visual illustration | **Direct Pure SVG**, **Typst + CeTZ/Fletcher**, or **TikZ** | **Draw.io v16** (if GUI editing required) |
| Interactive graph app (draggable / expandable / dynamic nodes) | **React Flow + ELK / Dagre** | — |
| Quantitative evaluation plots (bar, line, CDF, roofline, heatmap) | **Matplotlib (`exp_plot_toolkit.py`)** | Never fake plots in diagram tools |

---

## 4. Kroki Unified Rendering & Mandatory 4-Step QA Loop

**Kroki (`https://kroki.io`)** wraps **Mermaid, PlantUML, Graphviz, D2, Excalidraw, Structurizr** behind one unified rendering API. Combined with local CLIs and headless Chrome, `scripts/multi_engine_toolkit.py` enforces a strict **4-Step Loop**:

1. **Generate Active-Theme Source**: Run `python3 scripts/multi_engine_toolkit.py emit-theme <engine> --theme <theme> --preset <preset> --slot double|single` to lock `#111111` ink, `0.85–1.0 px` hairlines, sharp corners, and `<= 2` hue sectors matching `palette_themes.py`.
2. **Render (Local CLI First, Optional Kroki Fallback)**: Run `python3 scripts/multi_engine_toolkit.py render <source> --png preview.png --pdf fig.pdf --svg fig.svg --theme <theme>`.
   - Uses local offline CLIs (`d2`, `mmdc`, `dot`, `plantuml`, `typst`, `tectonic`, `diagrams`, and built-in **Chrome** for `.svg`/`.drawio`) by default.
   - **Double-Blind Confidentiality Rule**: For unpublished manuscripts, NEVER send diagram source to public `https://kroki.io` — either install the local CLI or run a local Docker container (`docker run -d -p 8000:8000 yuzutech/kroki` + `export KROKI_URL=http://localhost:8000`). Pass `--backend kroki` only for non-confidential drafts.
3. **Visually Inspect `preview.png` via `read_file` *(Mandatory Step!)***: Legal syntax only proves the graph compiles. Always inspect the 2× Retina PNG for:
   - Text overflow, border scraping, or micro-fonts below `5.5 pt` printed
   - Crossing edges, awkward orthogonal detours, or inverted arrow directions
   - Cramped container boundaries, excess dead whitespace, or missing bottom `(a)/(b)` subcaptions
4. **Revise, Verify & Archive Both Source and Output**: Re-render until clean, verify **`0` `/Subtype /Image` XObjects**, `audit-svg` (`pure_vector_ok == True`), **`audit_figure_density` PASS**, and **`audit_paper_color_harmony` PASS** across every figure in the manuscript — keeping **both** the editable source file and rendered `.pdf`/`.svg`.

---

## 5. Short Syntax Recipes

### Recipe A — D2 (Async Task / Layered Service Architecture)
```d2
direction: right
web: "Web Frontend"
services: "Service Layer" {
  api: "API Service"
  worker: "Async Worker"
}
db: "PostgreSQL" { shape: cylinder }

web -> services.api
services.api -> services.worker: "dispatch task"
services.api -> db: "query"
services.worker -> db: "write"
```

### Recipe B — Python Diagrams (Cloud Infra / Scriptable Batch)
```python
from diagrams import Diagram
from diagrams.aws.compute import ECS
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

with Diagram("Application", filename="architecture", outformat="svg", show=False):
    database = RDS("PostgreSQL")
    services = [ECS("API A"), ECS("API B")]
    ELB("Ingress") >> services >> database
```

### Recipe C — Typst + Fletcher (Formal Protocol / State Schematic)
```typst
#import "@preview/fletcher:0.5.7" as fletcher: diagram, node, edge
#set page(width: 3.33in, height: auto, margin: 4pt)
#diagram(
  spacing: (14mm, 8mm),
  node((0, 0), [$V_0$], stroke: 0.7pt, name: <v>),
  node((1, 0), [$M(V_0)$], stroke: 0.7pt, name: <m>),
  node((2, 0), [$P_2$], stroke: 0.7pt, name: <p>),
  edge(<v>, <m>, "-|>", label: [map]),
  edge(<m>, <p>, "-|>", stroke: (dash: "dashed"), label: [DMA]),
)
```

---

## 6. CLI Quick Reference (`scripts/multi_engine_toolkit.py`)

```bash
# 1. Check installed local CLIs, Chrome, PyMuPDF & Kroki readiness
python3 scripts/multi_engine_toolkit.py doctor
python3 scripts/multi_engine_toolkit.py list-engines

# 2. Emit active-theme academic-print starter code
python3 scripts/multi_engine_toolkit.py emit-theme d2 --theme morandi_sigmod --preset steel_coral --slot double -o arch.d2
python3 scripts/multi_engine_toolkit.py emit-theme svg --theme nordic_slate --preset teal_amber --slot double -o arch.svg
python3 scripts/multi_engine_toolkit.py emit-theme typst --theme morandi_sigmod --slot single -o map.typ
python3 scripts/multi_engine_toolkit.py emit-theme mermaid --theme morandi_sigmod -o flow.mmd
python3 scripts/multi_engine_toolkit.py emit-theme excalidraw --theme morandi_sigmod -o draft.excalidraw

# 3. Audit pure SVG for 0 rasters, 0 filters, <=2 hues & zero cute Unicode
python3 scripts/multi_engine_toolkit.py audit-svg arch.svg

# 4. Render & verify (0-raster PDF + 2x PNG + density + whole-paper harmony audit)
python3 scripts/multi_engine_toolkit.py render arch.svg --png preview_arch.png --pdf arch.pdf --theme morandi_sigmod
python3 scripts/multi_engine_toolkit.py render arch.d2 --layout tala --png preview_arch.png --pdf arch.pdf --svg arch.svg --theme morandi_sigmod
# Self-hosted Docker Kroki (safe for unpublished manuscripts) or public Kroki (--backend kroki, public drafts only):
KROKI_URL=http://localhost:8000 python3 scripts/multi_engine_toolkit.py render arch.d2 --png preview.png --pdf arch.pdf --svg arch.svg
python3 scripts/multi_engine_toolkit.py render flow.mmd --backend kroki --png preview.png --pdf flow.pdf --svg flow.svg
```
