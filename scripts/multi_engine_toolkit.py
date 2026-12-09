#!/usr/bin/env python3
"""
multi_engine_toolkit.py — Multi-Engine Diagram-as-Code Renderer, Active-Theme
Starter Emitter, Programmatic Excalidraw Builder, SVG Academic-Print Auditor,
and 0-Raster Chrome PDF/PNG + Density/Harmony Verification Pipeline for
`academic-drawio-figures` (SIGMOD, VLDB, ICDE, OSDI, SOSP, NSDI, FAST, ISCA,
ASPLOS, EuroSys, SIGCOMM, NeurIPS, MLSys).

Supports two complementary diagramming paradigms alongside Draw.io v16 & Matplotlib:
  1. Declarative / Auto-Layout ("describe nodes & relations"):
       - Tier 1 Primary : D2 (`.d2` — TALA / ELK / Dagre), Mermaid (`.mmd`)
       - Tier 2 Extended: Graphviz/DOT (`.dot`/`.gv`), PlantUML (`.puml`),
                          Python Diagrams (`.py`), Structurizr DSL (`.dsl`)
  2. Precision / Post-Editable Vector ("control exact layout or drag-edit"):
       - Core Existing  : Draw.io v16 XML (`.drawio` via `drawio_toolkit.py`)
       - Tier 1 Primary : Direct Pure SVG (`.svg` / HTML-SVG), Typst + CeTZ / Fletcher (`.typ`)
       - Tier 2 Extended: Excalidraw JSON (`.excalidraw`), LaTeX TikZ (`.tex`),
                          React Flow + ELK / Dagre (interactive graph web apps)

Unified 4-Step Diagram-as-Code QA Loop (Local CLI first, optional Kroki API):
  Generate source -> Render (Local CLI / Kroki / Chrome) -> Visual 2x PNG inspect
  -> Revise & Verify (0 raster `/Subtype /Image`, SVG purity, density & harmony).

Privacy Guard for Unpublished Double-Blind Manuscripts:
  By default (`--backend auto`), only local CLIs or a self-hosted `KROKI_URL`
  (`docker run -d -p 8000:8000 yuzutech/kroki`) are invoked. Pass `--backend kroki`
  or `--allow-kroki` explicitly to render non-confidential drafts via `https://kroki.io`.

CLI Usage:
  python3 scripts/multi_engine_toolkit.py doctor
  python3 scripts/multi_engine_toolkit.py list-engines
  python3 scripts/multi_engine_toolkit.py emit-theme d2 --theme morandi_sigmod --preset steel_coral --slot double
  python3 scripts/multi_engine_toolkit.py audit-svg path/to/fig.svg
  python3 scripts/multi_engine_toolkit.py render path/to/fig.svg --png preview.png --pdf fig.pdf --theme morandi_sigmod
  python3 scripts/multi_engine_toolkit.py render path/to/arch.d2 --backend kroki --png preview.png --pdf arch.pdf --svg arch.svg
"""

from __future__ import annotations

import argparse
import base64
import colorsys
import inspect
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

try:
    from palette_themes import (
        THEME_NAMES,
        audit_paper_color_harmony,
        classify_hue_sector,
        get_active_theme,
        is_neutral_hex,
        set_paper_theme,
    )
    from drawio_toolkit import (
        find_chrome_binary,
        get_academic_print_style,
        recommend_typography,
    )
    from exp_plot_toolkit import audit_figure_density
except ImportError:
    import importlib.util as _ilu

    _here = Path(__file__).resolve().parent

    _pt_spec = _ilu.spec_from_file_location("palette_themes", _here / "palette_themes.py")
    assert _pt_spec and _pt_spec.loader
    _pt_mod = _ilu.module_from_spec(_pt_spec)
    _pt_spec.loader.exec_module(_pt_mod)
    THEME_NAMES = _pt_mod.THEME_NAMES
    audit_paper_color_harmony = _pt_mod.audit_paper_color_harmony
    classify_hue_sector = _pt_mod.classify_hue_sector
    get_active_theme = _pt_mod.get_active_theme
    is_neutral_hex = _pt_mod.is_neutral_hex
    set_paper_theme = _pt_mod.set_paper_theme

    _dt_spec = _ilu.spec_from_file_location("drawio_toolkit", _here / "drawio_toolkit.py")
    assert _dt_spec and _dt_spec.loader
    _dt_mod = _ilu.module_from_spec(_dt_spec)
    _dt_spec.loader.exec_module(_dt_mod)
    find_chrome_binary = _dt_mod.find_chrome_binary
    get_academic_print_style = _dt_mod.get_academic_print_style
    recommend_typography = _dt_mod.recommend_typography

    _ep_spec = _ilu.spec_from_file_location("exp_plot_toolkit", _here / "exp_plot_toolkit.py")
    assert _ep_spec and _ep_spec.loader
    _ep_mod = _ilu.module_from_spec(_ep_spec)
    _ep_spec.loader.exec_module(_ep_mod)
    audit_figure_density = _ep_mod.audit_figure_density


# ==============================================================================
# SYSTEMS/DB SLOT GEOMETRY & ENGINE REGISTRY
# ==============================================================================

SLOT_GEOMETRY: Dict[str, Dict[str, Any]] = {
    "double": {"slot_pt": 504.0, "slot_in": 7.00, "canvas_w": 860, "typo_slot": "double"},
    "acm_double": {"slot_pt": 485.0, "slot_in": 6.74, "canvas_w": 860, "typo_slot": "double"},
    "single": {"slot_pt": 240.0, "slot_in": 3.33, "canvas_w": 430, "typo_slot": "single"},
}

CUTE_UNICODE_CHARS = set("★☆✓✔✗✘⚡🔥🎯💡🚀✨👍👎😀😊🤖🧠")

ENGINE_REGISTRY: Dict[str, Dict[str, Any]] = {
    "drawio": {
        "display": "Draw.io v16 XML (`drawio_toolkit.py`)",
        "paradigm": "precision_editable",
        "tier": "core",
        "extensions": (".drawio", ".xml"),
        "local_cli": None,
        "kroki_type": None,
        "best_for": "Co-authored SIGMOD/VLDB/OSDI/SOSP papers needing 100% pure-vector PDF, GUI drag-edit for advisors, adaptive F0–F3 framing & 18-gate audit (U1–U10).",
        "install_hint": "Built-in (requires Google Chrome/Chromium + PyMuPDF).",
    },
    "d2": {
        "display": "D2 (`d2lang.com` — TALA / ELK / Dagre)",
        "paradigm": "auto_layout",
        "tier": "tier1_primary",
        "extensions": (".d2",),
        "local_cli": "d2",
        "kroki_type": "d2",
        "best_for": "Layered distributed systems, microservice & storage topologies (`12–30+` nodes) with nested containers & automatic orthogonal routing (U1, U7, U8).",
        "install_hint": "brew install d2   # or: curl -fsSL https://d2lang.com/install.sh | sh",
    },
    "mermaid": {
        "display": "Mermaid (`.mmd` / Markdown)",
        "paradigm": "auto_layout",
        "tier": "tier1_primary",
        "extensions": (".mmd", ".mermaid"),
        "local_cli": "mmdc",
        "kroki_type": "mermaid",
        "best_for": "Quick flowcharts, sequence/state/ER diagrams, design docs & GitHub READMEs (use custom base theme or promote to Draw.io/D2/SVG for camera-ready).",
        "install_hint": "npm install -g @mermaid-js/mermaid-cli",
    },
    "svg": {
        "display": "Direct Pure SVG (`.svg` → Chrome 0-Raster PDF)",
        "paradigm": "precision_vector",
        "tier": "tier1_primary",
        "extensions": (".svg",),
        "local_cli": None,
        "kroki_type": None,
        "best_for": "Exact byte/bitfield layouts, hardware datapaths, custom annotations & editorial architecture diagrams with zero overlap and full visual control (U1, U3, U6, U10).",
        "install_hint": "Built-in (uses local Google Chrome/Chromium + PyMuPDF).",
    },
    "typst": {
        "display": "Typst + CeTZ / Fletcher (`.typ`)",
        "paradigm": "precision_vector",
        "tier": "tier1_primary",
        "extensions": (".typ",),
        "local_cli": "typst",
        "kroki_type": None,
        "best_for": "Formal bit/memory maps, trees/DAGs, state machines, flowcharts & math-heavy protocol proofs with native hairlines & sub-second compile (U3, U4, U6, U7).",
        "install_hint": "brew install typst   # or: cargo install typst-cli",
    },
    "graphviz": {
        "display": "Graphviz / DOT (`.dot` / `.gv`)",
        "paradigm": "auto_layout",
        "tier": "tier2_specialized",
        "extensions": (".dot", ".gv"),
        "local_cli": "dot",
        "kroki_type": "graphviz",
        "best_for": "Query operator DAGs, call graphs, dependency graphs, network topologies & auto-generated program graphs (U7).",
        "install_hint": "brew install graphviz",
    },
    "plantuml": {
        "display": "PlantUML (`.puml`)",
        "paradigm": "auto_layout",
        "tier": "tier2_specialized",
        "extensions": (".puml", ".pu", ".plantuml"),
        "local_cli": "plantuml",
        "kroki_type": "plantuml",
        "best_for": "Standard UML class, sequence, activity, component & deployment diagrams emphasizing strict UML software-engineering semantics (U8).",
        "install_hint": "brew install plantuml",
    },
    "diagrams": {
        "display": "Python Diagrams (`diagrams.mingrammer.com`)",
        "paradigm": "auto_layout",
        "tier": "tier2_specialized",
        "extensions": (".py",),
        "local_cli": "dot",
        "kroki_type": None,
        "best_for": "Cloud infrastructure & Kubernetes deployment topologies (AWS/Azure/GCP/K8s icons); batch/config-driven generation via Python loops (Graphviz backend).",
        "install_hint": "pip install diagrams && brew install graphviz",
    },
    "structurizr": {
        "display": "Structurizr DSL (`.dsl` — C4 Model)",
        "paradigm": "auto_layout",
        "tier": "tier2_specialized",
        "extensions": (".dsl",),
        "local_cli": "structurizr-cli",
        "kroki_type": "structurizr",
        "best_for": "Long-lived C4 architecture documentation generating consistent System Context, Container & Component views from one shared model.",
        "install_hint": "brew install structurizr-cli   # or render via Kroki",
    },
    "excalidraw": {
        "display": "Excalidraw JSON (`.excalidraw`)",
        "paradigm": "precision_editable",
        "tier": "tier2_specialized",
        "extensions": (".excalidraw",),
        "local_cli": None,
        "kroki_type": "excalidraw",
        "best_for": "AI-generated draft -> human drag-edit workflow, whiteboard design discussions & teaching slides (rebuild cleanly in Draw.io/SVG/Typst for camera-ready).",
        "install_hint": "Open .excalidraw at excalidraw.com / VS Code Excalidraw ext, or render via Kroki.",
    },
    "tikz": {
        "display": "LaTeX TikZ / PGF (`forest`, `tikz-cd` — `.tex`)",
        "paradigm": "precision_vector",
        "tier": "tier2_specialized",
        "extensions": (".tex",),
        "local_cli": "tectonic",
        "kroki_type": "tikz",
        "best_for": "Compact inline `.tex` schematics, formal trees (`forest`), automata & proofs sharing exact LaTeX macros and fonts (U3, U7).",
        "install_hint": "brew install tectonic   # or TeX Live (pdflatex)",
    },
    "reactflow": {
        "display": "React Flow + ELK / Dagre (Web App)",
        "paradigm": "interactive_web",
        "tier": "tier2_specialized",
        "extensions": (".tsx", ".jsx"),
        "local_cli": "node",
        "kroki_type": None,
        "best_for": "Interactive architecture explorers, query-plan visualizers & workflow editors with draggable, expandable, dynamically added nodes.",
        "install_hint": "npm install @xyflow/react elkjs @dagrejs/dagre",
    },
    "matplotlib": {
        "display": "Matplotlib (`exp_plot_toolkit.py`)",
        "paradigm": "quantitative_plot",
        "tier": "core",
        "extensions": (".py",),
        "local_cli": None,
        "kroki_type": None,
        "best_for": "ALL quantitative evaluation plots: bar, line, CDF, latency breakdown, roofline, scaling & heatmaps (U5).",
        "install_hint": "Built-in (matplotlib + numpy + PyMuPDF).",
    },
}

EXT_TO_ENGINE: Dict[str, str] = {
    ".drawio": "drawio",
    ".d2": "d2",
    ".mmd": "mermaid",
    ".mermaid": "mermaid",
    ".svg": "svg",
    ".typ": "typst",
    ".dot": "graphviz",
    ".gv": "graphviz",
    ".puml": "plantuml",
    ".pu": "plantuml",
    ".plantuml": "plantuml",
    ".dsl": "structurizr",
    ".excalidraw": "excalidraw",
    ".tex": "tikz",
}


# ==============================================================================
# ENVIRONMENT DIAGNOSTICS (`doctor`)
# ==============================================================================

def _find_binary(names: Sequence[str]) -> Optional[str]:
    extra_dirs = ["/opt/homebrew/bin", "/usr/local/bin", "/Library/TeX/texbin", str(Path.home() / ".local/bin"), str(Path.home() / ".cargo/bin")]
    env_path = os.environ.get("PATH", "")
    search_path = os.pathsep.join([env_path] + [d for d in extra_dirs if d not in env_path])
    for name in names:
        hit = shutil.which(name, path=search_path)
        if hit:
            return hit
    return None


def _python_module_ok(mod_name: str) -> bool:
    try:
        __import__(mod_name)
        return True
    except Exception:
        return False


def check_engines() -> Dict[str, Any]:
    """Inspect local CLIs, Chrome, PyMuPDF, Python packages, and Kroki configuration."""
    try:
        chrome_bin: Optional[str] = find_chrome_binary()
    except FileNotFoundError:
        chrome_bin = None

    kroki_env = os.environ.get("KROKI_URL", "").strip()
    fitz_ok = _python_module_ok("fitz")
    diagrams_ok = _python_module_ok("diagrams")

    cli_probes = {
        "d2": _find_binary(["d2"]),
        "mmdc": _find_binary(["mmdc"]),
        "dot": _find_binary(["dot"]),
        "plantuml": _find_binary(["plantuml"]),
        "typst": _find_binary(["typst"]),
        "structurizr": _find_binary(["structurizr-cli", "structurizr"]),
        "tectonic": _find_binary(["tectonic"]),
        "pdflatex": _find_binary(["pdflatex"]),
        "node": _find_binary(["node"]),
        "npx": _find_binary(["npx"]),
    }

    engines_status: Dict[str, Dict[str, Any]] = {}
    for key, meta in ENGINE_REGISTRY.items():
        local_ok = False
        local_path: Optional[str] = None
        if key in ("drawio", "svg"):
            local_ok = chrome_bin is not None
            local_path = chrome_bin
        elif key == "matplotlib":
            local_ok = _python_module_ok("matplotlib")
            local_path = sys.executable if local_ok else None
        elif key == "diagrams":
            local_ok = diagrams_ok and (cli_probes["dot"] is not None)
            local_path = cli_probes["dot"]
        elif key == "tikz":
            local_path = cli_probes["tectonic"] or cli_probes["pdflatex"]
            local_ok = local_path is not None
        elif key == "structurizr":
            local_path = cli_probes["structurizr"]
            local_ok = local_path is not None
        elif key == "reactflow":
            local_path = cli_probes["node"]
            local_ok = local_path is not None
        elif meta["local_cli"]:
            local_path = cli_probes.get(meta["local_cli"])
            local_ok = local_path is not None

        kroki_supported = meta["kroki_type"] is not None
        mode = (
            "local_ready"
            if local_ok
            else ("kroki_fallback_available" if kroki_supported else "install_required")
        )
        engines_status[key] = {
            "display": meta["display"],
            "paradigm": meta["paradigm"],
            "tier": meta["tier"],
            "local_ok": local_ok,
            "local_path": local_path,
            "kroki_supported": kroki_supported,
            "kroki_type": meta["kroki_type"],
            "mode": mode,
            "install_hint": meta["install_hint"],
        }

    return {
        "chrome": chrome_bin,
        "pymupdf_fitz": fitz_ok,
        "python_diagrams_pkg": diagrams_ok,
        "kroki_url_env": kroki_env or None,
        "engines": engines_status,
    }


# ==============================================================================
# ACTIVE-THEME SNIPPET / PREAMBLE EMITTER (ALL 10 DIAGRAM-AS-CODE ENGINES)
# ==============================================================================

def emit_theme_snippet(
    engine: str,
    *,
    theme: Optional[str] = None,
    preset: str = "steel_coral",
    slot: str = "double",
    canvas_w: Optional[int] = None,
) -> str:
    """Emit an academic-print starter template calibrated to active Systems/DB theme & column slot."""
    eng = engine.lower().strip()
    if theme:
        set_paper_theme(theme)
    active_theme = get_active_theme()
    ap = get_academic_print_style(preset)
    if slot not in SLOT_GEOMETRY:
        raise ValueError(f"Unknown slot {slot!r}. Choose from: {list(SLOT_GEOMETRY)}")
    geom = SLOT_GEOMETRY[slot]
    cw = int(canvas_w or geom["canvas_w"])
    ty = recommend_typography(cw, geom["typo_slot"])
    slot_in = geom["slot_in"]
    slot_pt = geom["slot_pt"]

    if eng == "d2":
        return f"""# D2 Academic-Print Starter — Theme: {active_theme} | Preset: {preset} | {slot} ({slot_in} in)
# Render locally:  d2 --layout=tala --pad=12 arch.d2 arch.svg   (or --layout=elk)
# Render via tool: python3 scripts/multi_engine_toolkit.py render arch.d2 --theme {active_theme} --png preview.png --pdf arch.pdf

direction: right

vars: {{
  d2-config: {{
    pad: 12
    theme-id: 0
  }}
}}

classes: {{
  neutral_box: {{
    style: {{
      fill: "{ap['white']}"
      stroke: "{ap['stroke']}"
      stroke-width: 1
      font-color: "{ap['ink']}"
      border-radius: 0
      shadow: false
    }}
  }}
  primary_box: {{
    style: {{
      fill: "{ap['pri_lt']}"
      stroke: "{ap['pri_dk']}"
      stroke-width: 1
      font-color: "{ap['ink']}"
      border-radius: 0
      shadow: false
    }}
  }}
  accent_box: {{
    style: {{
      fill: "{ap['acc_lt']}"
      stroke: "{ap['acc_dk']}"
      stroke-width: 1
      font-color: "{ap['ink']}"
      border-radius: 0
      shadow: false
    }}
  }}
  boundary_frame: {{
    style: {{
      fill: "{ap['wash_neutral']}"
      stroke: "{ap['stroke']}"
      stroke-width: 1
      font-color: "{ap['ink']}"
      border-radius: 0
    }}
  }}
  dashed_domain: {{
    style: {{
      fill: "{ap['white']}"
      stroke: "{ap['stroke_muted']}"
      stroke-width: 1
      stroke-dash: 4
      font-color: "{ap['ink']}"
      border-radius: 0
    }}
  }}
  borderless_zone: {{
    style: {{
      fill: "{ap['wash_neutral']}"
      stroke: "transparent"
      font-color: "{ap['ink']}"
    }}
  }}
  data_edge: {{
    style: {{
      stroke: "{ap['stroke']}"
      stroke-width: 1
      font-color: "{ap['ink']}"
    }}
  }}
  ctrl_edge: {{
    style: {{
      stroke: "{ap['acc_dk']}"
      stroke-width: 1
      stroke-dash: 4
      font-color: "{ap['acc_dk']}"
    }}
  }}
}}

client: "Client Req" {{ class: neutral_box }}
host: "Host DRAM Control Plane" {{
  class: dashed_domain
  sched: "Scheduler (§3)" {{ class: primary_box }}
  worker: "Async Compactor" {{ class: neutral_box }}
}}
nvme: "NVMe Tier" {{
  class: boundary_frame
  wal: "Append Log" {{ shape: cylinder; class: accent_box }}
}}
client -> host.sched: "RPC" {{ class: data_edge }}
host.sched -> host.worker: "enqueue" {{ class: ctrl_edge }}
host.sched -> nvme.wal: "read" {{ class: data_edge }}
host.worker -> nvme.wal: "flush" {{ class: data_edge }}
"""

    if eng == "mermaid":
        return f"""%% Mermaid Academic-Print Starter — Theme: {active_theme} | Preset: {preset}
%%{{init: {{
  'theme': 'base',
  'themeVariables': {{
    'fontFamily': 'Helvetica, Arial, sans-serif',
    'fontSize': '{ty["tier3_px"]:.0f}px',
    'primaryColor': '{ap["pri_lt"]}',
    'primaryTextColor': '{ap["ink"]}',
    'primaryBorderColor': '{ap["stroke"]}',
    'secondaryColor': '{ap["wash_neutral"]}',
    'tertiaryColor': '{ap["acc_lt"]}',
    'lineColor': '{ap["stroke"]}',
    'background': '{ap["white"]}',
    'mainBkg': '{ap["white"]}',
    'clusterBkg': '{ap["wash_neutral"]}',
    'clusterBorder': '{ap["stroke"]}'
  }}
}}}}%%
flowchart LR
  classDef neutral fill:{ap['white']},stroke:{ap['stroke']},stroke-width:1px,color:{ap['ink']};
  classDef primary fill:{ap['pri_lt']},stroke:{ap['pri_dk']},stroke-width:1px,color:{ap['ink']};
  classDef accent fill:{ap['acc_lt']},stroke:{ap['acc_dk']},stroke-width:1px,color:{ap['ink']};

  C["Client Query"]:::neutral --> P["Query Planner"]:::primary
  P --> E["Vectorized Exec"]:::primary
  E --> S[("Columnar Store")]:::accent
"""

    if eng == "svg":
        ch = 164
        box_y = 52
        box_h = 56
        w1, w2, w3 = 200, 220, 210
        if cw < 700:
            w1 = w2 = w3 = max(100, (cw - 88) // 3)
        gap = max(20, (cw - 68 - w1 - w2 - w3) // 2)
        x1 = 34
        x2 = x1 + w1 + gap
        x3 = x2 + w2 + gap
        frame_w = (x3 + w3 + 20) - 14
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}">
  <!-- Academic-Print Pure SVG — Theme: {active_theme} | Preset: {preset} | {slot} ({slot_in} in = {slot_pt:.1f} pt) -->
  <!-- 4-Tier Printed px: T1={ty['tier1_px']} T2={ty['tier2_px']} T3={ty['tier3_px']} T4={ty['tier4_px']} Subcap={ty['subcaption_px']} -->
  <defs>
    <style>
      .t1 {{ font: 700 {ty['tier1_px']:.1f}px Helvetica, Arial, sans-serif; fill: {ap['ink']}; }}
      .t2 {{ font: 700 {ty['tier2_px']:.1f}px Helvetica, Arial, sans-serif; fill: {ap['ink']}; }}
      .t3 {{ font: 400 {ty['tier3_px']:.1f}px Helvetica, Arial, sans-serif; fill: {ap['ink_sub']}; }}
      .t4 {{ font: 400 {ty['tier4_px']:.1f}px Helvetica, Arial, sans-serif; fill: {ap['ink']}; }}
      .subcap {{ font: 700 {ty['subcaption_px']:.1f}px Helvetica, Arial, sans-serif; fill: {ap['ink']}; }}
      .frame {{ fill: {ap['wash_neutral']}; stroke: {ap['stroke']}; stroke-width: {ap['stroke_width']}; }}
      .box-neutral {{ fill: {ap['white']}; stroke: {ap['stroke']}; stroke-width: {ap['stroke_width']}; }}
      .box-pri {{ fill: {ap['pri_lt']}; stroke: {ap['pri_dk']}; stroke-width: {ap['stroke_width']}; }}
      .box-acc {{ fill: {ap['acc_lt']}; stroke: {ap['acc_dk']}; stroke-width: {ap['stroke_width']}; }}
      .wire {{ fill: none; stroke: {ap['stroke']}; stroke-width: {ap['edge_width']}; }}
      .wire-ctrl {{ fill: none; stroke: {ap['acc_dk']}; stroke-width: {ap['edge_width']}; stroke-dasharray: 4 3; }}
    </style>
    <marker id="arrow-ink" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{ap['stroke']}"/>
    </marker>
    <marker id="arrow-acc" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse">
      <path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="{ap['acc_dk']}"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="{cw}" height="{ch}" fill="{ap['white']}"/>
  <rect x="14" y="12" width="{frame_w}" height="116" class="frame"/>
  <text x="26" y="34" class="t1">Storage &amp; Execution Datapath ({slot})</text>
  <rect x="{x1}" y="{box_y}" width="{w1}" height="{box_h}" class="box-neutral"/>
  <text x="{x1 + w1 / 2:.1f}" y="{box_y + 24}" text-anchor="middle" class="t2">Page Header (64 B)</text>
  <text x="{x1 + w1 / 2:.1f}" y="{box_y + 42}" text-anchor="middle" class="t3">LSN 299 | off=0x40</text>
  <rect x="{x2}" y="{box_y}" width="{w2}" height="{box_h}" class="box-pri"/>
  <text x="{x2 + w2 / 2:.1f}" y="{box_y + 24}" text-anchor="middle" class="t2">Vectorized Decoder (§3)</text>
  <text x="{x2 + w2 / 2:.1f}" y="{box_y + 42}" text-anchor="middle" class="t3">32 SIMD lanes (AVX-512)</text>
  <rect x="{x3}" y="{box_y}" width="{w3}" height="{box_h}" class="box-acc"/>
  <text x="{x3 + w3 / 2:.1f}" y="{box_y + 24}" text-anchor="middle" class="t2">Exception Patch Table</text>
  <text x="{x3 + w3 / 2:.1f}" y="{box_y + 42}" text-anchor="middle" class="t3">Direct offset pointer</text>
  <line x1="{x1 + w1}" y1="{box_y + box_h / 2:.1f}" x2="{x2}" y2="{box_y + box_h / 2:.1f}" class="wire" marker-end="url(#arrow-ink)"/>
  <line x1="{x2 + w2}" y1="{box_y + box_h / 2:.1f}" x2="{x3}" y2="{box_y + box_h / 2:.1f}" class="wire-ctrl" marker-end="url(#arrow-acc)"/>
  <text x="{cw // 2}" y="{ch - 13}" text-anchor="middle" class="subcap">(a) Precision Pure-Vector SVG Systems Schematic</text>
</svg>
"""

    if eng == "typst":
        return f"""// Typst + CeTZ / Fletcher Academic-Print Starter
// Theme: {active_theme} | Preset: {preset} | {slot} ({slot_in} in = {slot_pt:.1f} pt)
// Compile: typst compile figure.typ figure.pdf
#import "@preview/fletcher:0.5.7" as fletcher: diagram, node, edge

#set page(width: {slot_in}in, height: auto, margin: 4pt, fill: rgb("{ap['white']}"))
#set text(font: ("New Computer Modern", "Helvetica"), size: 7.5pt, fill: rgb("{ap['ink']}"))

#let c_ink    = rgb("{ap['ink']}")
#let c_stroke = rgb("{ap['stroke']}")
#let c_wash   = rgb("{ap['wash_neutral']}")
#let c_pri_lt = rgb("{ap['pri_lt']}")
#let c_pri_dk = rgb("{ap['pri_dk']}")
#let c_acc_lt = rgb("{ap['acc_lt']}")
#let c_acc_dk = rgb("{ap['acc_dk']}")

#align(center)[
  #diagram(
    spacing: (18mm, 10mm),
    node-stroke: 0.7pt + c_stroke,
    edge-stroke: 0.75pt + c_stroke,
    node-corner-radius: 0pt,
    node((0, 0), [*Logical Slot* $V_0$], fill: white, name: <v0>),
    node((1, 0), [*Page Table* $M(V_0)$], fill: c_pri_lt, stroke: 0.7pt + c_pri_dk, name: <pt>),
    node((2, 0), [*Physical Frame* $P_2$], fill: c_acc_lt, stroke: 0.7pt + c_acc_dk, name: <p2>),
    edge(<v0>, <pt>, "-|>", label: [lookup]),
    edge(<pt>, <p2>, "-|>", stroke: (paint: c_acc_dk, thickness: 0.75pt, dash: "dashed"), label: [DMA]),
  )
  #v(4pt)
  #text(weight: "bold", size: 7pt)[(a) Virtual-to-Physical Mapping Path]
]
"""

    if eng == "graphviz":
        return f"""// Graphviz / DOT Academic-Print Starter — Theme: {active_theme} | Preset: {preset}
// Render: dot -Tsvg dag.dot -o dag.svg
digraph QueryPlan {{
  rankdir=LR;
  bgcolor="{ap['white']}";
  pad="0.12";
  nodesep="0.32";
  ranksep="0.45";
  splines=ortho;

  graph [fontname="Helvetica", fontsize=11, fontcolor="{ap['ink']}", color="{ap['stroke']}", penwidth=0.85];
  node  [fontname="Helvetica", fontsize=10, fontcolor="{ap['ink']}", shape=box, style="filled", fillcolor="{ap['white']}", color="{ap['stroke']}", penwidth=0.85, margin="0.14,0.08"];
  edge  [fontname="Helvetica", fontsize=9,  fontcolor="{ap['ink']}", color="{ap['stroke']}", penwidth=0.90, arrowsize=0.6];

  subgraph cluster_exec {{
    label="Execution DAG (§4)";
    labeljust="l";
    style="filled";
    fillcolor="{ap['wash_neutral']}";
    color="{ap['stroke']}";

    scan [label="Parquet Scan"];
    filt [label="SIMD Filter", fillcolor="{ap['pri_lt']}", color="{ap['pri_dk']}"];
    agg  [label="Hash Agg", fillcolor="{ap['acc_lt']}", color="{ap['acc_dk']}"];
    scan -> filt -> agg;
  }}
  sink [label="Output Batch"];
  agg -> sink [label="zero-copy"];
}}
"""

    if eng == "plantuml":
        return f"""@startuml
' PlantUML Academic-Print Starter — Theme: {active_theme} | Preset: {preset}
skinparam shadowing false
skinparam roundCorner 0
skinparam backgroundColor {ap['white']}
skinparam defaultFontName Helvetica
skinparam defaultFontColor {ap['ink']}
skinparam defaultFontSize 11
skinparam ArrowColor {ap['stroke']}
skinparam ArrowThickness 0.9
skinparam ParticipantBackgroundColor {ap['white']}
skinparam ParticipantBorderColor {ap['stroke']}
skinparam BoxBackgroundColor {ap['wash_neutral']}
skinparam BoxBorderColor {ap['stroke']}

participant "Coordinator" as C
participant "Shard-0" as S0 {ap['pri_lt']}
participant "WAL Log" as W {ap['acc_lt']}

C -> S0 : Prepare(tx=42)
S0 -> W : Append(LSN 299)
W --> S0 : FsyncAck
S0 --> C : VoteCommit
@enduml
"""

    if eng == "diagrams":
        return f'''# Python Diagrams Starter — Theme: {active_theme} | Preset: {preset}
# Requires: pip install diagrams && brew install graphviz
from diagrams import Cluster, Diagram, Edge
from diagrams.aws.compute import ECS
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB

graph_attr = {{
    "bgcolor": "{ap['white']}",
    "fontname": "Helvetica",
    "fontcolor": "{ap['ink']}",
    "pad": "0.2",
    "splines": "ortho",
}}
node_attr = {{"fontname": "Helvetica", "fontcolor": "{ap['ink']}", "fontsize": "10"}}
edge_attr = {{"color": "{ap['stroke']}", "penwidth": "1.0", "fontname": "Helvetica", "fontsize": "9"}}

with Diagram(
    "Disaggregated Service Topology",
    filename="service_topology",
    outformat="svg",
    show=False,
    graph_attr=graph_attr,
    node_attr=node_attr,
    edge_attr=edge_attr,
):
    ingress = ELB("Ingress")
    with Cluster("Service Tier", graph_attr={{"bgcolor": "{ap['pri_lt']}", "pencolor": "{ap['pri_dk']}"}}):
        services = [ECS("API A"), ECS("API B")]
    db = RDS("PostgreSQL")
    ingress >> services >> Edge(color="{ap['pri_dk']}") >> db
'''

    if eng == "structurizr":
        return f"""// Structurizr DSL (Shared C4 Model -> Multiple Views) — Theme: {active_theme} | Preset: {preset}
workspace "Distributed Storage System" "Single model generating Context + Container + Component views" {{
  model {{
    client = person "Application Client"
    sys = softwareSystem "Disaggregated Storage Engine" {{
      router = container "Metadata Router" "Consistent hashing" "Rust"
      cache = container "DRAM Cache Tier" "Zero-copy slab pool" "C++"
      store = container "NVMe Extent Store" "Append-only segments" "C++ / io_uring" "Database"
      router -> cache "Routes hot keys"
      cache -> store "Flushes dirty extents"
    }}
    client -> router "Issues Get/Put RPC"
  }}
  views {{
    container sys "Containers" {{
      include *
      autoLayout lr
    }}
    styles {{
      element "Element" {{
        background "{ap['white']}"
        color "{ap['ink']}"
        stroke "{ap['stroke']}"
        shape Box
      }}
      element "Container" {{
        background "{ap['pri_lt']}"
        stroke "{ap['pri_dk']}"
      }}
      element "Database" {{
        shape Cylinder
        background "{ap['acc_lt']}"
        stroke "{ap['acc_dk']}"
      }}
      relationship "Relationship" {{
        color "{ap['stroke']}"
        thickness 1
      }}
    }}
  }}
}}
"""

    if eng == "excalidraw":
        demo = build_excalidraw_json(
            nodes=[
                {"id": "req", "label": "Client RPC", "x": 40, "y": 80, "w": 130, "h": 52, "role": "neutral"},
                {"id": "sched", "label": "Scheduler (§3)", "x": 230, "y": 80, "w": 150, "h": 52, "role": "primary"},
                {"id": "nvme", "label": "NVMe Tier", "x": 440, "y": 80, "w": 130, "h": 52, "role": "accent"},
            ],
            edges=[
                {"src": "req", "dst": "sched", "label": "dispatch"},
                {"src": "sched", "dst": "nvme", "label": "io_uring"},
            ],
            theme=active_theme,
            preset=preset,
        )
        return json.dumps(demo, indent=2, ensure_ascii=False)

    if eng == "tikz":
        def _rgb_hex(h: str) -> str:
            return h.lstrip("#").upper()

        return f"""% LaTeX TikZ Academic-Print Preamble — Theme: {active_theme} | Preset: {preset}
\\documentclass[tikz,border=4pt]{{standalone}}
\\usepackage{{amsmath,amssymb}}
\\usetikzlibrary{{arrows.meta,positioning}}
\\definecolor{{ink}}{{HTML}}{{{_rgb_hex(ap['ink'])}}}
\\definecolor{{strk}}{{HTML}}{{{_rgb_hex(ap['stroke'])}}}
\\definecolor{{prilt}}{{HTML}}{{{_rgb_hex(ap['pri_lt'])}}}
\\definecolor{{pridk}}{{HTML}}{{{_rgb_hex(ap['pri_dk'])}}}
\\definecolor{{acclt}}{{HTML}}{{{_rgb_hex(ap['acc_lt'])}}}
\\definecolor{{accdk}}{{HTML}}{{{_rgb_hex(ap['acc_dk'])}}}
\\tikzset{{
  every node/.style={{font=\\sffamily\\scriptsize, text=ink}},
  acadbox/.style={{draw=strk, line width=0.6pt, fill=white, inner sep=4pt, minimum height=18pt}},
  pribox/.style={{acadbox, draw=pridk, fill=prilt}},
  accbox/.style={{acadbox, draw=accdk, fill=acclt}},
  wire/.style={{-{{Stealth[length=4pt,width=3pt]}}, draw=strk, line width=0.65pt}},
}}
\\begin{{document}}
\\begin{{tikzpicture}}[node distance=12mm]
  \\node[acadbox] (v) {{$V_0$}};
  \\node[pribox, right=of v] (m) {{Index $M$}};
  \\node[accbox, right=of m] (p) {{$P_2$}};
  \\draw[wire] (v) -- (m);
  \\draw[wire] (m) -- (p);
\\end{{tikzpicture}}
\\end{{document}}
"""

    raise ValueError(
        f"Unsupported theme emitter engine {engine!r}. "
        "Choose from: d2, mermaid, svg, typst, graphviz, plantuml, diagrams, structurizr, excalidraw, tikz."
    )


# ==============================================================================
# PROGRAMMATIC EXCALIDRAW JSON BUILDER (PROPER TEXT + ARROW BINDINGS)
# ==============================================================================

def build_excalidraw_json(
    nodes: Sequence[Dict[str, Any]],
    edges: Sequence[Dict[str, Any]],
    *,
    groups: Optional[Sequence[Dict[str, Any]]] = None,
    theme: Optional[str] = None,
    preset: str = "steel_coral",
    roughness: int = 0,
) -> Dict[str, Any]:
    """Build a valid `.excalidraw` v2 JSON file with bound container text and bound arrows."""
    if theme:
        set_paper_theme(theme)
    ap = get_academic_print_style(preset)

    role_styles = {
        "neutral": (ap["white"], ap["stroke"], "solid"),
        "primary": (ap["pri_lt"], ap["pri_dk"], "solid"),
        "accent": (ap["acc_lt"], ap["acc_dk"], "solid"),
        "dashed": (ap["white"], ap["stroke_muted"], "dashed"),
        "wash": (ap["wash_neutral"], ap["stroke"], "solid"),
    }

    elements: List[Dict[str, Any]] = []
    node_map: Dict[str, Dict[str, Any]] = {}
    bound_map: Dict[str, List[Dict[str, str]]] = {}

    def _base(el_id: str, el_type: str, x: float, y: float, w: float, h: float, stroke: str, bg: str, stroke_style: str = "solid") -> Dict[str, Any]:
        return {
            "id": el_id,
            "type": el_type,
            "x": float(x),
            "y": float(y),
            "width": float(w),
            "height": float(h),
            "angle": 0,
            "strokeColor": stroke,
            "backgroundColor": bg,
            "fillStyle": "solid",
            "strokeWidth": 1,
            "strokeStyle": stroke_style,
            "roughness": int(roughness),
            "opacity": 100,
            "groupIds": [],
            "frameId": None,
            "roundness": None,
            "seed": abs(hash(el_id)) % 2_000_000_000,
            "version": 1,
            "versionNonce": (abs(hash(el_id)) * 7) % 2_000_000_000,
            "isDeleted": False,
            "boundElements": [],
            "updated": 1,
            "link": None,
            "locked": False,
        }

    for idx, grp in enumerate(groups or []):
        gid = str(grp.get("id", f"grp_{idx}"))
        gx, gy, gw, gh = float(grp["x"]), float(grp["y"]), float(grp["w"]), float(grp["h"])
        bg, st, ss = role_styles.get(str(grp.get("role", "wash")), role_styles["wash"])
        if grp.get("dashed"):
            ss = "dashed"
        elements.append(_base(gid, "rectangle", gx, gy, gw, gh, st, bg, ss))
        if grp.get("title"):
            tid = f"{gid}_title"
            t_el = _base(tid, "text", gx + 10, gy + 8, max(80.0, gw - 20), 20.0, ap["ink"], "transparent")
            t_el.update({
                "text": str(grp["title"]),
                "fontSize": 14,
                "fontFamily": 2,
                "textAlign": "left",
                "verticalAlign": "top",
                "containerId": None,
                "originalText": str(grp["title"]),
                "lineHeight": 1.25,
            })
            elements.append(t_el)

    for idx, n in enumerate(nodes):
        nid = str(n.get("id", f"node_{idx}"))
        nx, ny = float(n["x"]), float(n["y"])
        nw, nh = float(n.get("w", 140)), float(n.get("h", 52))
        bg, st, ss = role_styles.get(str(n.get("role", "neutral")), role_styles["neutral"])
        tid = f"{nid}_text"
        rect = _base(nid, "rectangle", nx, ny, nw, nh, st, bg, ss)
        bound_map[nid] = [{"id": tid, "type": "text"}]
        rect["boundElements"] = bound_map[nid]
        node_map[nid] = {"x": nx, "y": ny, "w": nw, "h": nh, "el": rect}
        elements.append(rect)

        label = str(n.get("label", nid))
        t_el = _base(tid, "text", nx + 8, ny + (nh - 18) / 2.0, max(20.0, nw - 16), 18.0, ap["ink"], "transparent")
        t_el.update({
            "text": label,
            "fontSize": int(n.get("font_size", 13)),
            "fontFamily": 2,
            "textAlign": "center",
            "verticalAlign": "middle",
            "containerId": nid,
            "originalText": label,
            "lineHeight": 1.25,
        })
        elements.append(t_el)

    for idx, e in enumerate(edges):
        eid = str(e.get("id", f"edge_{idx}"))
        src_id, dst_id = str(e["src"]), str(e["dst"])
        if src_id not in node_map or dst_id not in node_map:
            raise KeyError(f"Edge {eid!r} references unknown node ({src_id!r} -> {dst_id!r})")
        sn, dn = node_map[src_id], node_map[dst_id]
        sx, sy = sn["x"] + sn["w"], sn["y"] + sn["h"] / 2.0
        dx, dy = dn["x"], dn["y"] + dn["h"] / 2.0
        if abs(dn["x"] - sn["x"]) < abs(dn["y"] - sn["y"]):
            sx, sy = sn["x"] + sn["w"] / 2.0, sn["y"] + (sn["h"] if dn["y"] >= sn["y"] else 0.0)
            dx, dy = dn["x"] + dn["w"] / 2.0, dn["y"] + (0.0 if dn["y"] >= sn["y"] else dn["h"])
        elif dn["x"] < sn["x"]:
            sx, sy = sn["x"], sn["y"] + sn["h"] / 2.0
            dx, dy = dn["x"] + dn["w"], dn["y"] + dn["h"] / 2.0

        stroke = ap["acc_dk"] if e.get("role") == "accent" else ap["stroke"]
        ss = "dashed" if e.get("dashed") else "solid"
        vx, vy = dx - sx, dy - sy
        arrow = _base(eid, "arrow", sx, sy, abs(vx), abs(vy), stroke, "transparent", ss)
        arrow.update({
            "points": [[0.0, 0.0], [vx, vy]],
            "lastCommittedPoint": None,
            "startBinding": {"elementId": src_id, "focus": 0.0, "gap": 4.0},
            "endBinding": {"elementId": dst_id, "focus": 0.0, "gap": 4.0},
            "startArrowhead": None,
            "endArrowhead": "arrow",
        })
        bound_map[src_id].append({"id": eid, "type": "arrow"})
        bound_map[dst_id].append({"id": eid, "type": "arrow"})
        elements.append(arrow)

        if e.get("label"):
            ltid = f"{eid}_label"
            arrow["boundElements"].append({"id": ltid, "type": "text"})
            lt = _base(ltid, "text", sx + vx / 2.0 - 30.0, sy + vy / 2.0 - 16.0, 60.0, 16.0, stroke, "transparent")
            lt.update({
                "text": str(e["label"]),
                "fontSize": 11,
                "fontFamily": 2,
                "textAlign": "center",
                "verticalAlign": "middle",
                "containerId": eid,
                "originalText": str(e["label"]),
                "lineHeight": 1.2,
            })
            elements.append(lt)

    return {
        "type": "excalidraw",
        "version": 2,
        "source": "academic-drawio-figures/multi_engine_toolkit.py",
        "elements": elements,
        "appState": {
            "gridSize": None,
            "viewBackgroundColor": ap["white"],
        },
        "files": {},
    }


# ==============================================================================
# PURE-VECTOR SVG ACADEMIC-PRINT AUDITOR
# ==============================================================================

def _parse_svg_length_px(val: Optional[str]) -> Optional[float]:
    if not val:
        return None
    m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*(px|pt|in|cm|mm)?\s*$", val.strip())
    if not m:
        return None
    num = float(m.group(1))
    unit = (m.group(2) or "px").lower()
    factors = {"px": 1.0, "pt": 96.0 / 72.0, "in": 96.0, "cm": 96.0 / 2.54, "mm": 96.0 / 25.4}
    return num * factors[unit]


def parse_svg_dimensions(svg_text: str) -> Tuple[float, float, Tuple[float, float, float, float]]:
    root = ET.fromstring(svg_text)
    vb_raw = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    w_attr = _parse_svg_length_px(root.attrib.get("width"))
    h_attr = _parse_svg_length_px(root.attrib.get("height"))

    if vb_raw:
        parts = [float(p) for p in re.split(r"[\s,]+", vb_raw.strip()) if p]
        if len(parts) == 4 and parts[2] > 0 and parts[3] > 0:
            vx, vy, vw, vh = parts
            w_px = w_attr if (w_attr and w_attr > 0) else vw
            h_px = h_attr if (h_attr and h_attr > 0) else vh
            return w_px, h_px, (vx, vy, vw, vh)

    if w_attr and h_attr and w_attr > 0 and h_attr > 0:
        return w_attr, h_attr, (0.0, 0.0, w_attr, h_attr)

    return 860.0, 280.0, (0.0, 0.0, 860.0, 280.0)


def _hex_hsv(h: str) -> Optional[Tuple[float, float, float]]:
    s = h.strip()
    if re.fullmatch(r"#[0-9A-Fa-f]{3}", s):
        s = "#" + "".join(c * 2 for c in s[1:])
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", s):
        return None
    return colorsys.rgb_to_hsv(int(s[1:3], 16) / 255.0, int(s[3:5], 16) / 255.0, int(s[5:7], 16) / 255.0)


ACADEMIC_PRINT_NEUTRALS = {
    "#000000", "#111111", "#111827", "#1F2937", "#374151", "#4B5563",
    "#64748B", "#6B7280", "#9CA3AF", "#CBD5E1", "#D1D5DB", "#E2E8F0",
    "#E5E7EB", "#F1F5F9", "#F3F4F6", "#F5F6F8", "#F6F7F9", "#F8FAFC", "#FFFFFF",
}

VALID_ASSET_POLICIES: Tuple[str, ...] = ("hybrid_publication", "vector_only")
OBLIQUE_EXEMPT_GENRES = {
    "topology", "geometry", "graph", "projection",
    "plot", "quantitative_plot", "manifold",
}
OBLIQUE_EXEMPT_EDGE_SEMANTICS = {"topology", "geometry", "graph", "projection"}
MULTI_HUE_COLOR_SEMANTICS = {
    "categorical_multi", "continuous_colormap", "diverging_plus_context",
}
MULTI_HUE_GENRES = {
    "multi_domain", "multi_domain_plot", "plot", "quantitative_plot",
    "heatmap", "manifold", "composite",
}


def _resolve_asset_policy(
    asset_policy: Optional[str] = "hybrid_publication",
    *,
    strict_pure_vector: Optional[bool] = None,
) -> str:
    norm = "hybrid_publication" if asset_policy is None else str(asset_policy).strip().lower()
    if norm not in VALID_ASSET_POLICIES:
        raise ValueError(
            f"Invalid asset_policy={asset_policy!r}; expected one of {VALID_ASSET_POLICIES}."
        )
    if strict_pure_vector is True:
        return "vector_only"
    return norm


def _validate_svg_image_element(elem: ET.Element) -> Optional[str]:
    """Return None when an `<image>` element has a valid non-empty href and positive bounds, else an error reason."""
    href = (
        elem.attrib.get("href")
        or elem.attrib.get("{http://www.w3.org/1999/xlink}href")
        or elem.attrib.get("xlink:href")
        or ""
    ).strip()
    if not href:
        return "empty_href"
    w_px = _parse_svg_length_px(elem.attrib.get("width"))
    h_px = _parse_svg_length_px(elem.attrib.get("height"))
    if w_px is None or h_px is None or w_px <= 0 or h_px <= 0:
        return "invalid_or_missing_bounds"
    low = href.lower()
    if low.startswith("data:image/"):
        if ";base64," in low:
            b64_part = href.split(";base64,", 1)[1].strip()
            if not b64_part:
                return "empty_data_uri_payload"
            try:
                raw = base64.b64decode(b64_part, validate=True)
            except Exception:
                return "corrupt_base64_payload"
            if low.startswith("data:image/png;base64,"):
                if len(raw) < 24 or not raw.startswith(b"\x89PNG\r\n\x1a\n"):
                    return "invalid_png_signature"
            elif low.startswith(("data:image/jpeg;base64,", "data:image/jpg;base64,")):
                if len(raw) < 4 or not raw.startswith(b"\xff\xd8"):
                    return "invalid_jpeg_signature"
            elif low.startswith("data:image/svg+xml;base64,"):
                txt = raw.decode("utf-8", errors="replace")
                if "<svg" not in txt.lower():
                    return "invalid_svg_data_uri"
            elif len(raw) < 4:
                return "truncated_image_payload"
        else:
            if "," not in href or not href.split(",", 1)[1].strip():
                return "empty_data_uri"
    return None


def _point_to_bbox_dist(px: float, py: float, bbox: Tuple[float, float, float, float]) -> float:
    x0, y0, x1, y1 = bbox
    dx = max(x0 - px, 0.0, px - x1)
    dy = max(y0 - py, 0.0, py - y1)
    return math.hypot(dx, dy)


def _bbox_strictly_contains(outer: Tuple[float, float, float, float], inner: Tuple[float, float, float, float]) -> bool:
    ox0, oy0, ox1, oy1 = outer
    ix0, iy0, ix1, iy1 = inner
    if (ox1 - ox0) <= (ix1 - ix0) + 1.0 and (oy1 - oy0) <= (iy1 - iy0) + 1.0:
        return False
    return ox0 <= ix0 + 1.0 and oy0 <= iy0 + 1.0 and ox1 >= ix1 - 1.0 and oy1 >= iy1 - 1.0


def _parse_open_path_points(d_attr: str) -> Tuple[List[Tuple[float, float]], bool]:
    """Extract ordered waypoint coordinates and whether curve commands exist from an open SVG path."""
    tokens = re.findall(r"[A-Za-z]|[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?", d_attr)
    pts: List[Tuple[float, float]] = []
    has_curves = False
    cmd = ""
    i = 0
    cx, cy = 0.0, 0.0
    while i < len(tokens):
        tok = tokens[i]
        if tok.isalpha():
            cmd = tok
            i += 1
            if cmd in ("Z", "z"):
                break
            continue
        try:
            if cmd in ("M", "L", "T"):
                cx, cy = float(tokens[i]), float(tokens[i + 1])
                pts.append((cx, cy))
                i += 2
            elif cmd in ("m", "l", "t"):
                cx += float(tokens[i])
                cy += float(tokens[i + 1])
                pts.append((cx, cy))
                i += 2
            elif cmd == "H":
                cx = float(tokens[i])
                pts.append((cx, cy))
                i += 1
            elif cmd == "h":
                cx += float(tokens[i])
                pts.append((cx, cy))
                i += 1
            elif cmd == "V":
                cy = float(tokens[i])
                pts.append((cx, cy))
                i += 1
            elif cmd == "v":
                cy += float(tokens[i])
                pts.append((cx, cy))
                i += 1
            elif cmd == "C":
                has_curves = True
                cx, cy = float(tokens[i + 4]), float(tokens[i + 5])
                pts.append((cx, cy))
                i += 6
            elif cmd == "c":
                has_curves = True
                cx += float(tokens[i + 4])
                cy += float(tokens[i + 5])
                pts.append((cx, cy))
                i += 6
            elif cmd in ("S", "Q"):
                has_curves = True
                cx, cy = float(tokens[i + 2]), float(tokens[i + 3])
                pts.append((cx, cy))
                i += 4
            elif cmd in ("s", "q"):
                has_curves = True
                cx += float(tokens[i + 2])
                cy += float(tokens[i + 3])
                pts.append((cx, cy))
                i += 4
            elif cmd == "A":
                has_curves = True
                cx, cy = float(tokens[i + 5]), float(tokens[i + 6])
                pts.append((cx, cy))
                i += 7
            elif cmd == "a":
                has_curves = True
                cx += float(tokens[i + 5])
                cy += float(tokens[i + 6])
                pts.append((cx, cy))
                i += 7
            else:
                i += 1
        except (IndexError, ValueError):
            break
    return pts, has_curves


def audit_svg(
    svg_source: Path | str,
    *,
    asset_policy: str = "hybrid_publication",
    strict_pure_vector: Optional[bool] = None,
    diagram_genre: str = "systems",
    genre: Optional[str] = None,
    color_semantics: str = "accent_focus",
    edge_semantics: Optional[str] = None,
    multi_domain: bool = False,
    expected_relations: Optional[Sequence[Any]] = None,
    expected_spec: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Audit an SVG file or string with v20 `asset_policy` (`"hybrid_publication"` | `"vector_only"`),
    genre- & task-aware hue/oblique checks, and a 3-tier `layered_audit`:
      - `scientific_correctness`: dangling/reversed/missing edges, active scripts, generated empirical assets
      - `readability_and_integrity`: vector_only raster rejection, broken `<image>` href/bounds, SVG filter risks, tiny fonts
      - `style_and_composition`: genre-aware hue count, oblique routing, vivid neon fills, cute Unicode
    """
    policy = _resolve_asset_policy(asset_policy, strict_pure_vector=strict_pure_vector)
    norm_genre = str(genre or diagram_genre or "systems").strip().lower()
    norm_color_sem = str(color_semantics or "accent_focus").strip().lower()
    norm_edge_sem = str(edge_semantics or "").strip().lower()

    if isinstance(svg_source, Path) or (
        isinstance(svg_source, str) and not svg_source.lstrip().startswith("<") and Path(svg_source).exists()
    ):
        svg_text = Path(svg_source).read_text(encoding="utf-8")
        source_name = Path(svg_source).name
    else:
        svg_text = str(svg_source)
        source_name = "<inline-svg>"

    root = ET.fromstring(svg_text)
    local_root = root.tag.split("}")[-1].lower()
    if local_root != "svg":
        raise ValueError(f"{source_name}: root tag must be <svg>, found <{local_root}>")

    w_px, h_px, vb = parse_svg_dimensions(svg_text)
    vx, vy, vw, vh = vb
    images = 0
    broken_images = 0
    broken_image_reasons: List[str] = []
    generated_empirical_images = 0
    scripts = 0
    filters = 0
    tiny_fonts: List[float] = []
    cute_hits: List[str] = []

    for elem in root.iter():
        tag = elem.tag.split("}")[-1].lower()
        if tag == "image":
            images += 1
            err = _validate_svg_image_element(elem)
            if err is not None:
                broken_images += 1
                broken_image_reasons.append(err)
            role = (
                elem.attrib.get("data-role")
                or elem.attrib.get("role")
                or elem.attrib.get("asset_role")
                or ""
            ).strip().lower()
            prov = (
                elem.attrib.get("data-provenance")
                or elem.attrib.get("provenance")
                or elem.attrib.get("asset_provenance")
                or ""
            ).strip().lower()
            if role == "empirical_evidence" and prov in ("generated", "ai_generated", "synthetic"):
                generated_empirical_images += 1
        elif tag == "script":
            scripts += 1
        elif tag == "filter":
            filters += 1
        txt = (elem.text or "") + (elem.tail or "")
        for ch in txt:
            if ch in CUTE_UNICODE_CHARS and ch not in cute_hits:
                cute_hits.append(ch)

    # Walk drawable elements outside <defs>/<marker> to extract nodes, texts, oblique segments, and edges
    raw_shapes: List[Dict[str, Any]] = []
    text_items: List[Dict[str, Any]] = []
    connectors: List[Dict[str, Any]] = []
    defined_node_ids: set[str] = set()

    def _walk(el: ET.Element, inh_sem: str = "", inh_node_id: str = "", inh_role: str = "", inh_prov: str = "") -> None:
        tag = el.tag.split("}")[-1].lower()
        if tag in ("defs", "marker", "clippath", "mask", "pattern", "symbol", "style", "metadata"):
            return
        el_id = (el.attrib.get("data-node-id") or el.attrib.get("id") or "").strip()
        if el_id:
            defined_node_ids.add(el_id)
        cur_sem = (el.attrib.get("data-edge-semantics") or el.attrib.get("edge_semantics") or inh_sem).strip().lower()
        cur_node_id = el_id or inh_node_id
        cur_role = (el.attrib.get("data-role") or el.attrib.get("role") or el.attrib.get("asset_role") or inh_role).strip().lower()
        cur_prov = (el.attrib.get("data-provenance") or el.attrib.get("provenance") or el.attrib.get("asset_provenance") or inh_prov).strip().lower()

        if tag == "image" and cur_role == "empirical_evidence" and cur_prov in ("generated", "ai_generated", "synthetic"):
            nonlocal generated_empirical_images
            if generated_empirical_images == 0:
                generated_empirical_images += 1

        if tag == "text":
            label_txt = " ".join("".join(el.itertext()).split())
            tx = _parse_svg_length_px(el.attrib.get("x")) or 0.0
            ty = _parse_svg_length_px(el.attrib.get("y")) or 0.0
            fs_attr = el.attrib.get("font-size")
            if not fs_attr and "style" in el.attrib:
                m_fs = re.search(r"font-size\s*:\s*([0-9.]+(?:px|pt)?)", el.attrib["style"], re.IGNORECASE)
                if m_fs:
                    fs_attr = m_fs.group(1)
            fs_px = _parse_svg_length_px(fs_attr) if fs_attr else None
            if fs_px is not None and 0 < fs_px < 5.5 and len(label_txt) >= 2:
                tiny_fonts.append(round(fs_px, 2))
            if label_txt:
                text_items.append({"text": label_txt, "x": tx, "y": ty, "id": cur_node_id})

        elif tag in ("rect", "circle", "ellipse", "polygon", "image"):
            bbox: Optional[Tuple[float, float, float, float]] = None
            if tag in ("rect", "image"):
                rx = _parse_svg_length_px(el.attrib.get("x")) or 0.0
                ry = _parse_svg_length_px(el.attrib.get("y")) or 0.0
                rw = _parse_svg_length_px(el.attrib.get("width")) or 0.0
                rh = _parse_svg_length_px(el.attrib.get("height")) or 0.0
                if rw > 0 and rh > 0:
                    is_canvas_bg = (rw >= 0.88 * vw and rh >= 0.88 * vh and tag == "rect")
                    if not is_canvas_bg:
                        bbox = (rx, ry, rx + rw, ry + rh)
            elif tag == "circle":
                cx = _parse_svg_length_px(el.attrib.get("cx")) or 0.0
                cy = _parse_svg_length_px(el.attrib.get("cy")) or 0.0
                r = _parse_svg_length_px(el.attrib.get("r")) or 0.0
                if r > 0:
                    bbox = (cx - r, cy - r, cx + r, cy + r)
            elif tag == "ellipse":
                cx = _parse_svg_length_px(el.attrib.get("cx")) or 0.0
                cy = _parse_svg_length_px(el.attrib.get("cy")) or 0.0
                rx = _parse_svg_length_px(el.attrib.get("rx")) or 0.0
                ry = _parse_svg_length_px(el.attrib.get("ry")) or 0.0
                if rx > 0 and ry > 0:
                    bbox = (cx - rx, cy - ry, cx + rx, cy + ry)
            elif tag == "polygon":
                coords = [float(v) for v in re.findall(r"[+-]?(?:\d+\.?\d*|\.\d+)", el.attrib.get("points", ""))]
                if len(coords) >= 6:
                    xs, ys = coords[0::2], coords[1::2]
                    bbox = (min(xs), min(ys), max(xs), max(ys))
            if bbox is not None:
                cls_attr = (el.attrib.get("class") or "").lower()
                raw_shapes.append(
                    {
                        "id": cur_node_id,
                        "tag": tag,
                        "bbox": bbox,
                        "is_frame_class": "frame" in cls_attr,
                        "labels": [],
                    }
                )

        elif tag in ("line", "polyline", "path"):
            pts: List[Tuple[float, float]] = []
            has_curves = False
            is_connector = False
            style_str = (el.attrib.get("style") or "").lower()
            cls_str = (el.attrib.get("class") or "").lower()
            has_end_m = bool(el.attrib.get("marker-end") and el.attrib.get("marker-end") != "none") or ("marker-end:" in style_str and "marker-end:none" not in style_str.replace(" ", ""))
            has_start_m = bool(el.attrib.get("marker-start") and el.attrib.get("marker-start") != "none") or ("marker-start:" in style_str and "marker-start:none" not in style_str.replace(" ", ""))
            src_attr = el.attrib.get("data-source") if "data-source" in el.attrib else el.attrib.get("data-src", el.attrib.get("source"))
            dst_attr = el.attrib.get("data-target") if "data-target" in el.attrib else el.attrib.get("data-dst", el.attrib.get("target"))
            explicit_dangling = str(el.attrib.get("data-dangling", "")).strip().lower() in ("1", "true", "yes")

            if tag == "line":
                x1 = _parse_svg_length_px(el.attrib.get("x1")) or 0.0
                y1 = _parse_svg_length_px(el.attrib.get("y1")) or 0.0
                x2 = _parse_svg_length_px(el.attrib.get("x2")) or 0.0
                y2 = _parse_svg_length_px(el.attrib.get("y2")) or 0.0
                pts = [(x1, y1), (x2, y2)]
                is_connector = True
            elif tag == "polyline":
                coords = [float(v) for v in re.findall(r"[+-]?(?:\d+\.?\d*|\.\d+)", el.attrib.get("points", ""))]
                pts = list(zip(coords[0::2], coords[1::2]))
                is_connector = len(pts) >= 2
            elif tag == "path":
                d_raw = (el.attrib.get("d") or "").strip()
                if d_raw and not d_raw.lower().endswith("z"):
                    fill_v = (el.attrib.get("fill") or "").strip().lower()
                    if (
                        has_end_m
                        or has_start_m
                        or bool(cur_sem)
                        or src_attr is not None
                        or dst_attr is not None
                        or explicit_dangling
                        or fill_v == "none"
                        or "fill:none" in style_str.replace(" ", "")
                        or any(k in cls_str for k in ("wire", "edge", "arrow", "conn", "link"))
                    ):
                        pts, has_curves = _parse_open_path_points(d_raw)
                        is_connector = len(pts) >= 2

            if is_connector and len(pts) >= 2:
                if has_start_m and not has_end_m:
                    pts = list(reversed(pts))
                connectors.append(
                    {
                        "id": el_id,
                        "pts": pts,
                        "has_curves": has_curves,
                        "directed": has_end_m or has_start_m or (src_attr is not None) or (dst_attr is not None) or explicit_dangling,
                        "edge_semantics": cur_sem,
                        "src_attr": src_attr,
                        "dst_attr": dst_attr,
                        "explicit_dangling": explicit_dangling,
                    }
                )

        for child in el:
            _walk(child, cur_sem, cur_node_id, cur_role, cur_prov)

    _walk(root)

    # Identify leaf node shapes (exclude outer container frames that strictly contain smaller shapes)
    leaf_nodes: List[Dict[str, Any]] = []
    for idx_s, sh in enumerate(raw_shapes):
        contains_other = any(
            idx_o != idx_s and _bbox_strictly_contains(sh["bbox"], other["bbox"])
            for idx_o, other in enumerate(raw_shapes)
        )
        if not sh["is_frame_class"] and not contains_other:
            leaf_nodes.append(sh)
    if not leaf_nodes:
        leaf_nodes = list(raw_shapes)

    # Attach nearby text labels to leaf nodes
    known_tokens: set[str] = {nid.lower() for nid in defined_node_ids if nid}
    for ti in text_items:
        known_tokens.add(ti["text"].lower())
        best_node: Optional[Dict[str, Any]] = None
        best_d = 24.0
        for nd in leaf_nodes:
            d = _point_to_bbox_dist(ti["x"], ti["y"], nd["bbox"])
            if d <= best_d:
                best_d = d
                best_node = nd
        if best_node is not None:
            best_node["labels"].append(ti["text"])

    for idx_n, nd in enumerate(leaf_nodes):
        if not nd["id"]:
            nd["id"] = nd["labels"][0] if nd["labels"] else f"shape_{idx_n}"
        known_tokens.add(str(nd["id"]).lower())
        for lb in nd["labels"]:
            known_tokens.add(lb.lower())

    # Evaluate oblique lines & directed graph connectivity / dangling / reversed edges
    oblique_total = 0
    oblique_unjustified = 0
    dangling_edges: List[Dict[str, Any]] = []
    extracted_edges: List[Dict[str, Any]] = []

    for idx_c, conn in enumerate(connectors):
        pts = conn["pts"]
        c_sem = conn["edge_semantics"]
        exempt_oblique = (
            (norm_genre in OBLIQUE_EXEMPT_GENRES)
            or (norm_edge_sem in OBLIQUE_EXEMPT_EDGE_SEMANTICS)
            or (c_sem in OBLIQUE_EXEMPT_EDGE_SEMANTICS)
        )
        if not conn["has_curves"]:
            is_oblique = any(
                abs(b[0] - a[0]) > 2.0 and abs(b[1] - a[1]) > 2.0
                for a, b in zip(pts[:-1], pts[1:])
            )
            if is_oblique:
                oblique_total += 1
                if not exempt_oblique:
                    oblique_unjustified += 1

        cid = conn["id"] or f"edge_{idx_c}"
        if conn["explicit_dangling"]:
            dangling_edges.append({"edge": cid, "reason": "explicit_data_dangling"})
            continue

        src_a = conn["src_attr"]
        dst_a = conn["dst_attr"]
        if src_a is not None or dst_a is not None:
            s_clean = (src_a or "").strip()
            t_clean = (dst_a or "").strip()
            if not s_clean or not t_clean:
                dangling_edges.append({"edge": cid, "reason": "missing_endpoint_id", "source": s_clean, "target": t_clean})
                continue
            if s_clean.lower() not in known_tokens or t_clean.lower() not in known_tokens:
                dangling_edges.append({"edge": cid, "reason": "unknown_endpoint_id", "source": s_clean, "target": t_clean})
                continue
            extracted_edges.append({"edge": cid, "source_tokens": {s_clean.lower()}, "target_tokens": {t_clean.lower()}})
            continue

        if conn["directed"] and len(leaf_nodes) >= 2:
            p0, p1 = pts[0], pts[-1]
            out_of_bounds = (
                p0[0] < vx - 12.0 or p0[0] > vx + vw + 12.0 or p0[1] < vy - 12.0 or p0[1] > vy + vh + 12.0
                or p1[0] < vx - 12.0 or p1[0] > vx + vw + 12.0 or p1[1] < vy - 12.0 or p1[1] > vy + vh + 12.0
            )
            src_nd = min(leaf_nodes, key=lambda n: _point_to_bbox_dist(p0[0], p0[1], n["bbox"]))
            dst_nd = min(leaf_nodes, key=lambda n: _point_to_bbox_dist(p1[0], p1[1], n["bbox"]))
            d0 = _point_to_bbox_dist(p0[0], p0[1], src_nd["bbox"])
            d1 = _point_to_bbox_dist(p1[0], p1[1], dst_nd["bbox"])
            t0 = min((math.hypot(p0[0] - t["x"], p0[1] - t["y"]) for t in text_items), default=999.0)
            t1 = min((math.hypot(p1[0] - t["x"], p1[1] - t["y"]) for t in text_items), default=999.0)
            if out_of_bounds or (d0 > 45.0 and t0 > 45.0) or (d1 > 45.0 and t1 > 45.0):
                dangling_edges.append(
                    {"edge": cid, "reason": "unattached_endpoint", "start": p0, "end": p1}
                )
            elif d0 <= 45.0 and d1 <= 45.0:
                s_toks = {str(src_nd["id"]).lower()} | {lb.lower() for lb in src_nd["labels"]}
                t_toks = {str(dst_nd["id"]).lower()} | {lb.lower() for lb in dst_nd["labels"]}
                extracted_edges.append({"edge": cid, "source_tokens": s_toks, "target_tokens": t_toks})

    # Check expected directed relations if supplied via `expected_relations` or `expected_spec`
    req_rels: List[Tuple[str, str]] = []
    raw_rels: List[Any] = []
    if expected_relations:
        raw_rels.extend(expected_relations)
    if isinstance(expected_spec, dict) and isinstance(expected_spec.get("relations"), list):
        raw_rels.extend(expected_spec["relations"])
    for item in raw_rels:
        if isinstance(item, (tuple, list)) and len(item) >= 2:
            req_rels.append((str(item[0]).strip(), str(item[1]).strip()))
        elif isinstance(item, dict):
            u = str(item.get("source") or item.get("src") or item.get("from") or "").strip()
            v = str(item.get("target") or item.get("dst") or item.get("to") or "").strip()
            if u and v:
                req_rels.append((u, v))

    def _tok_match(needle: str, tok_set: set[str]) -> bool:
        nl = needle.lower()
        return any(nl == tk or nl in tk or tk in nl for tk in tok_set if tk)

    reversed_edges: List[Dict[str, Any]] = []
    missing_relations: List[Tuple[str, str]] = []
    for u_exp, v_exp in req_rels:
        fwd = any(
            _tok_match(u_exp, e["source_tokens"]) and _tok_match(v_exp, e["target_tokens"])
            for e in extracted_edges
        )
        if fwd:
            continue
        rev = any(
            _tok_match(v_exp, e["source_tokens"]) and _tok_match(u_exp, e["target_tokens"])
            for e in extracted_edges
        )
        if rev:
            reversed_edges.append({"expected": (u_exp, v_exp), "found": (v_exp, u_exp)})
        else:
            missing_relations.append((u_exp, v_exp))

    shadow_css = bool(re.search(r"(?:drop-shadow|box-shadow)\s*\(|filter\s*:\s*url\(", svg_text, re.IGNORECASE))

    hex_matches = set(re.findall(r"#[0-9A-Fa-f]{6}\b", svg_text))
    hue_sectors: set[str] = set()
    vivid_hexes: List[str] = []
    multi_hue_allowed = (
        multi_domain
        or (norm_color_sem in MULTI_HUE_COLOR_SEMANTICS)
        or (norm_genre in MULTI_HUE_GENRES)
    )
    max_allowed_hues = 12 if multi_hue_allowed else 2
    vivid_sat_limit = 0.85 if multi_hue_allowed else 0.65
    vivid_val_limit = 0.85 if multi_hue_allowed else 0.35

    for hx in sorted(hex_matches):
        if hx.upper() in ACADEMIC_PRINT_NEUTRALS or is_neutral_hex(hx):
            continue
        sec = classify_hue_sector(hx)
        if sec:
            hue_sectors.add(sec)
        hsv = _hex_hsv(hx)
        if hsv and hsv[1] > vivid_sat_limit and hsv[2] > vivid_val_limit:
            vivid_hexes.append(hx)

    raster_blocked = (policy == "vector_only" and images > 0) or (broken_images > 0)
    warnings = {
        "raster_image_warning": raster_blocked,
        "broken_image_warning": broken_images > 0,
        "script_warning": scripts > 0,
        "filter_raster_risk_warning": (filters > 0) or shadow_css,
        "vivid_color_warning": len(vivid_hexes) > 0,
        "hue_clutter_warning": len(hue_sectors) > max_allowed_hues,
        "oblique_line_warning": oblique_unjustified > 0,
        "cute_unicode_warning": len(cute_hits) > 0,
        "dangling_edge_warning": len(dangling_edges) > 0,
        "reversed_edge_warning": len(reversed_edges) > 0,
    }

    sci_issues: List[str] = []
    if scripts > 0:
        sci_issues.append(f"ACTIVE_SCRIPT_TAGS({scripts})")
    if generated_empirical_images > 0:
        sci_issues.append(f"FORBIDDEN_GENERATED_EMPIRICAL_ASSET({generated_empirical_images})")
    if dangling_edges:
        sci_issues.append(f"DANGLING_EDGES({len(dangling_edges)})")
    if reversed_edges:
        sci_issues.append(f"REVERSED_EDGES({len(reversed_edges)})")
    if missing_relations:
        sci_issues.append(f"MISSING_EXPECTED_RELATIONS({len(missing_relations)})")

    read_issues: List[str] = []
    if policy == "vector_only" and images > 0:
        read_issues.append(f"RASTER_IMAGE_FORBIDDEN_IN_VECTOR_ONLY({images})")
    if broken_images > 0:
        read_issues.append(f"BROKEN_IMAGE_ASSET({','.join(broken_image_reasons)})")
    if (filters > 0) or shadow_css:
        read_issues.append("SVG_FILTER_OR_DROP_SHADOW_RASTER_RISK")
    if tiny_fonts:
        read_issues.append(f"UNREADABLE_TINY_FONT_PX({min(tiny_fonts)})")

    style_warnings: List[str] = []
    if warnings["hue_clutter_warning"]:
        style_warnings.append(f"HUE_COUNT_EXCEEDS_BUDGET({len(hue_sectors)}>{max_allowed_hues})")
    if warnings["vivid_color_warning"]:
        style_warnings.append(f"VIVID_SATURATED_HEX({len(vivid_hexes)})")
    if warnings["oblique_line_warning"]:
        style_warnings.append(f"UNJUSTIFIED_OBLIQUE_LINES({oblique_unjustified})")
    if warnings["cute_unicode_warning"]:
        style_warnings.append(f"CUTE_UNICODE_DECORATION({''.join(cute_hits)})")

    layered_audit = {
        "scientific_correctness": {
            "passed": len(sci_issues) == 0,
            "severity": "hard_fail",
            "issues": sci_issues,
            "dangling_edges": dangling_edges,
            "reversed_edges": reversed_edges,
            "missing_relations": missing_relations,
        },
        "readability_and_integrity": {
            "passed": len(read_issues) == 0,
            "severity": "hard_fail",
            "issues": read_issues,
            "broken_images": broken_images,
            "tiny_fonts_px": tiny_fonts,
        },
        "style_and_composition": {
            "passed": len(style_warnings) == 0,
            "severity": "advisory",
            "warnings": style_warnings,
            "diagram_genre": norm_genre,
            "color_semantics": norm_color_sem,
            "edge_semantics": norm_edge_sem or None,
            "max_allowed_hues": max_allowed_hues,
            "oblique_lines_total": oblique_total,
            "oblique_lines_unjustified": oblique_unjustified,
        },
    }

    pure_vector_ok = (images == 0) and (scripts == 0) and not ((filters > 0) or shadow_css)
    hard_pass = (
        layered_audit["scientific_correctness"]["passed"]
        and layered_audit["readability_and_integrity"]["passed"]
    )
    strict_pass = hard_pass and layered_audit["style_and_composition"]["passed"]
    editable_granularity = (
        "object_level_hybrid" if (images > 0 and broken_images == 0) else "full_vector_paths"
    )

    return {
        "file": source_name,
        "asset_policy": policy,
        "editable_granularity": editable_granularity,
        "diagram_genre": norm_genre,
        "color_semantics": norm_color_sem,
        "width_px": round(w_px, 1),
        "height_px": round(h_px, 1),
        "viewBox": tuple(round(v, 2) for v in vb),
        "images": images,
        "broken_images": broken_images,
        "scripts": scripts,
        "filters": filters,
        "shadow_css": shadow_css,
        "hue_sectors": sorted(hue_sectors),
        "vivid_hexes": vivid_hexes,
        "cute_unicode": cute_hits,
        "oblique_lines": oblique_total,
        "oblique_lines_unjustified": oblique_unjustified,
        "warnings": warnings,
        "layered_audit": layered_audit,
        "pure_vector_ok": pure_vector_ok,
        "hard_pass": hard_pass,
        "passed": hard_pass,
        "pass": strict_pass,
    }


# ==============================================================================
# KROKI UNIFIED RENDERING API ADAPTER
# ==============================================================================

def encode_kroki_diagram(source: str) -> str:
    """Encode diagram text using Kroki's standard deflate + URL-safe base64 format."""
    compressed = zlib.compress(source.encode("utf-8"), level=9)
    return base64.urlsafe_b64encode(compressed).decode("ascii")


def render_via_kroki(
    source: str,
    kroki_type: str,
    *,
    out_format: str = "svg",
    kroki_url: Optional[str] = None,
    timeout: int = 30,
) -> bytes:
    """Render diagram source via a Kroki endpoint (self-hosted `KROKI_URL` or `https://kroki.io`)."""
    base_url = (kroki_url or os.environ.get("KROKI_URL") or "https://kroki.io").rstrip("/")
    url = f"{base_url}/{kroki_type}/{out_format}"
    req = urllib.request.Request(
        url,
        data=source.encode("utf-8"),
        headers={
            "Content-Type": "text/plain; charset=utf-8",
            "User-Agent": "academic-drawio-figures-multi-engine/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:400]
        raise RuntimeError(f"Kroki HTTP {exc.code} at {url}: {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Kroki unreachable at {url}: {exc.reason}") from exc


# ==============================================================================
# CHROME SVG -> 2x RETINA PNG & 0-RASTER PURE-VECTOR PDF EXPORTER
# ==============================================================================

def _verify_pdf_pure_vector(pdf_path: Path) -> Dict[str, Any]:
    raw = pdf_path.read_bytes()
    if not raw.startswith(b"%PDF-"):
        raise AssertionError(f"{pdf_path.name}: invalid PDF header")
    raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))

    import fitz

    doc = fitz.open(str(pdf_path))
    try:
        pages = len(doc)
        if pages != 1:
            raise AssertionError(f"{pdf_path.name}: expected 1 page, got {pages}")
        pg = doc[0]
        fitz_img = len(pg.get_images())
        if fitz_img != 0 or raw_img != 0:
            raise AssertionError(
                f"{pdf_path.name}: raster image detected (fitz_images={fitz_img}, raw_/Image={raw_img})!"
            )
        return {
            "pdf_bytes": len(raw),
            "pdf_pages": pages,
            "pdf_rect_pt": (round(pg.rect.width, 1), round(pg.rect.height, 1)),
            "pdf_drawings": len(pg.get_drawings()),
            "pdf_fonts": len(pg.get_fonts()),
            "pdf_images": 0,
            "pure_vector_ok": True,
        }
    finally:
        doc.close()


def _pdf_to_preview_png(pdf_path: Path, png_path: Path, *, dpi: int = 200) -> int:
    import fitz

    png_path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(str(pdf_path))
    try:
        pix = doc[0].get_pixmap(dpi=dpi, alpha=False)
        pix.save(str(png_path))
        return png_path.stat().st_size
    finally:
        doc.close()


def _verify_pdf_policy(pdf_path: Path, asset_policy: str = "hybrid_publication") -> Dict[str, Any]:
    policy = _resolve_asset_policy(asset_policy)
    if policy == "vector_only":
        rep = _verify_pdf_pure_vector(pdf_path)
        rep.update(
            {
                "asset_policy": "vector_only",
                "raster_xobject_count": 0,
                "editable_granularity": "full_vector_paths",
                "passed": True,
            }
        )
        return rep

    raw = pdf_path.read_bytes()
    if not raw.startswith(b"%PDF-"):
        raise AssertionError(f"{pdf_path.name}: invalid PDF header")
    raw_img = len(re.findall(rb"/Subtype\s*/Image\b", raw))

    import fitz

    doc = fitz.open(str(pdf_path))
    try:
        pages = len(doc)
        if pages != 1:
            raise AssertionError(f"{pdf_path.name}: expected 1 page, got {pages}")
        pg = doc[0]
        fitz_img = len(pg.get_images(full=True))
        drawings = len(pg.get_drawings())
        fonts = len(pg.get_fonts())
        rect_pt = (round(pg.rect.width, 1), round(pg.rect.height, 1))
    finally:
        doc.close()

    raster_count = max(fitz_img, raw_img)
    if raster_count > 0 and fonts == 0 and drawings <= 1:
        raise AssertionError(
            f"{pdf_path.name}: hybrid PDF contains raster XObjects ({raster_count}) but no vector text or drawings!"
        )
    return {
        "asset_policy": "hybrid_publication",
        "raster_xobject_count": raster_count,
        "editable_granularity": "object_level_hybrid" if raster_count > 0 else "full_vector_paths",
        "passed": True,
        "pdf_bytes": len(raw),
        "pdf_pages": pages,
        "pdf_rect_pt": rect_pt,
        "pdf_drawings": drawings,
        "pdf_fonts": fonts,
        "pdf_images": fitz_img,
        "pure_vector_ok": raster_count == 0,
    }


def svg_to_pdf_and_png(
    svg_path: Path | str,
    *,
    png_path: Optional[Path | str] = None,
    pdf_path: Optional[Path | str] = None,
    scale: int = 2,
    asset_policy: str = "hybrid_publication",
    verify_pure_vector: Optional[bool] = None,
) -> Dict[str, Any]:
    """Export any standalone `.svg` to 2x Retina PNG preview + tightly cropped PDF via Chrome."""
    policy = _resolve_asset_policy(asset_policy, strict_pure_vector=verify_pure_vector)
    svg_p = Path(svg_path)
    svg_text = svg_p.read_text(encoding="utf-8")
    w_px, h_px, (vx, vy, vw, vh) = parse_svg_dimensions(svg_text)
    pw = max(1, int(math.ceil(w_px)))
    ph = max(1, int(math.ceil(h_px)))
    chrome = find_chrome_binary()

    svg_clean = re.sub(r"^\s*<\?xml[^>]*\?>\s*", "", svg_text, count=1)
    svg_clean = re.sub(r"^\s*<!DOCTYPE[^>]*>\s*", "", svg_clean, count=1)
    svg_framed = re.sub(
        r"<svg\b[^>]*>",
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{pw}px" height="{ph}px" viewBox="{vx} {vy} {vw} {vh}" style="display:block;background:#FFFFFF;">',
        svg_clean,
        count=1,
    )

    info: Dict[str, Any] = {
        "svg_file": str(svg_p),
        "width_px": pw,
        "height_px": ph,
        "viewBox": (vx, vy, vw, vh),
    }

    if png_path is not None:
        png_p = Path(png_path)
        png_p.parent.mkdir(parents=True, exist_ok=True)
        html = (
            "<!DOCTYPE html><html><head><meta charset='utf-8'/>"
            f"<style>html,body{{margin:0;padding:0;width:{pw}px;height:{ph}px;background:#FFFFFF;overflow:hidden;}}</style>"
            f"</head><body>{svg_framed}</body></html>"
        )
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
            tf.write(html)
            tmp_html = Path(tf.name)
        try:
            subprocess.run(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--hide-scrollbars",
                    f"--force-device-scale-factor={int(scale)}",
                    f"--window-size={pw},{ph}",
                    f"--screenshot={png_p}",
                    tmp_html.as_uri(),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            info["png_path"] = str(png_p)
            info["png_bytes"] = png_p.stat().st_size
        finally:
            tmp_html.unlink(missing_ok=True)

    if pdf_path is not None:
        pdf_p = Path(pdf_path)
        pdf_p.parent.mkdir(parents=True, exist_ok=True)
        pdf_html = (
            "<!DOCTYPE html><html><head><meta charset='utf-8'/>"
            f"<style>@page{{size:{pw}px {ph}px;margin:0;}}"
            "*,html,body{-webkit-print-color-adjust:exact;print-color-adjust:exact;}"
            f"html,body{{margin:0;padding:0;width:{pw}px;height:{ph}px;background:#FFFFFF;overflow:hidden;}}</style>"
            f"</head><body>{svg_framed}</body></html>"
        )
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tfp:
            tfp.write(pdf_html)
            tmp_pdf_html = Path(tfp.name)
        try:
            subprocess.run(
                [
                    chrome,
                    "--headless=new",
                    "--disable-gpu",
                    "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_p}",
                    tmp_pdf_html.as_uri(),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
        finally:
            tmp_pdf_html.unlink(missing_ok=True)

        info["pdf_path"] = str(pdf_p)
        if verify_pure_vector is False:
            info["pdf_bytes"] = pdf_p.stat().st_size
        else:
            info.update(_verify_pdf_policy(pdf_p, asset_policy=policy))

    return info


# ==============================================================================
# UNIFIED MULTI-ENGINE RENDER PIPELINE
# ==============================================================================

def detect_engine(source_path: Path | str, engine: str = "auto") -> str:
    if engine and engine.lower() != "auto":
        e = engine.lower().strip()
        if e not in ENGINE_REGISTRY:
            raise ValueError(f"Unknown engine {engine!r}. Valid: {sorted(ENGINE_REGISTRY)}")
        return e
    ext = Path(source_path).suffix.lower()
    if ext == ".py":
        return "diagrams"
    if ext in EXT_TO_ENGINE:
        return EXT_TO_ENGINE[ext]
    raise ValueError(f"Cannot infer diagram engine from extension {ext!r}. Specify --engine explicitly.")


def render_diagram(
    source_path: Path | str,
    *,
    engine: str = "auto",
    svg_path: Optional[Path | str] = None,
    png_path: Optional[Path | str] = None,
    pdf_path: Optional[Path | str] = None,
    backend: str = "auto",
    allow_kroki: bool = False,
    kroki_url: Optional[str] = None,
    layout: Optional[str] = None,
    theme: Optional[str] = None,
    asset_policy: str = "hybrid_publication",
    diagram_genre: str = "systems",
    color_semantics: str = "accent_focus",
    edge_semantics: Optional[str] = None,
    check_density: bool = True,
    check_harmony: bool = True,
) -> Dict[str, Any]:
    """
    Unified render + verify entry point across all supported Diagram-as-Code engines.
      - Local CLI first (`backend="auto"`), optional Kroki fallback (`backend="kroki"`,
        `allow_kroki=True`, or `KROKI_URL` env var for self-hosted Docker Kroki).
      - Produces SVG (where applicable), 2x PNG preview for visual QA, and PDF verified
        under `asset_policy` (`"hybrid_publication"` default or `"vector_only"`).
      - Runs genre- & task-aware SVG audit (`layered_audit`), `audit_figure_density`, and `audit_paper_color_harmony`.
    """
    policy = _resolve_asset_policy(asset_policy)
    src_p = Path(source_path)
    if not src_p.exists():
        raise FileNotFoundError(f"Diagram source not found: {src_p}")

    eng = detect_engine(src_p, engine)
    if eng == "drawio":
        from drawio_toolkit import export_drawio

        exp_kw: Dict[str, Any] = {
            "png_path": Path(png_path) if png_path else None,
            "pdf_path": Path(pdf_path) if pdf_path else None,
        }
        if "asset_policy" in inspect.signature(export_drawio).parameters:
            exp_kw["asset_policy"] = policy
        res = export_drawio(src_p, **exp_kw)
        out: Dict[str, Any] = {
            "engine": "drawio",
            "asset_policy": policy,
            "backend_used": "local_chrome",
            "export": res,
        }
        if check_density and pdf_path and Path(pdf_path).exists():
            out["density"] = audit_figure_density(Path(pdf_path))
        return out

    meta = ENGINE_REGISTRY[eng]
    report: Dict[str, Any] = {
        "engine": eng,
        "asset_policy": policy,
        "source": str(src_p),
        "backend_used": None,
    }

    def _attach_pdf_audits(p_pdf: Optional[Path | str]) -> None:
        if not p_pdf or not Path(p_pdf).exists():
            return
        p_obj = Path(p_pdf)
        if check_density:
            report["density"] = audit_figure_density(p_obj)
        if check_harmony:
            report["harmony"] = audit_paper_color_harmony([p_obj], theme_name=theme or get_active_theme())

    def _run_svg_audit(p_svg: Path) -> Dict[str, Any]:
        return audit_svg(
            p_svg,
            asset_policy=policy,
            diagram_genre=diagram_genre,
            color_semantics=color_semantics,
            edge_semantics=edge_semantics,
        )

    if eng == "svg":
        report["backend_used"] = "local_chrome"
        report["svg_audit"] = _run_svg_audit(src_p)
        report["layered_audit"] = report["svg_audit"]["layered_audit"]
        if svg_path and Path(svg_path).resolve() != src_p.resolve():
            Path(svg_path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_p, svg_path)
        if png_path or pdf_path:
            report["export"] = svg_to_pdf_and_png(src_p, png_path=png_path, pdf_path=pdf_path, asset_policy=policy)
        _attach_pdf_audits(pdf_path)
        return report

    if eng == "typst":
        typst_bin = _find_binary(["typst"])
        if not typst_bin:
            raise RuntimeError(f"Typst CLI not found. Install via: {meta['install_hint']}")
        report["backend_used"] = "local_cli:typst"
        with tempfile.TemporaryDirectory() as td:
            out_pdf = Path(pdf_path) if pdf_path else Path(td) / f"{src_p.stem}.pdf"
            out_pdf.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run([typst_bin, "compile", str(src_p), str(out_pdf)], check=True, capture_output=True, text=True)
            exp = _verify_pdf_policy(out_pdf, asset_policy=policy)
            exp["pdf_path"] = str(out_pdf)
            if png_path:
                exp["png_path"] = str(png_path)
                exp["png_bytes"] = _pdf_to_preview_png(out_pdf, Path(png_path), dpi=200)
            if svg_path:
                Path(svg_path).parent.mkdir(parents=True, exist_ok=True)
                subprocess.run([typst_bin, "compile", str(src_p), str(svg_path)], check=True, capture_output=True, text=True)
                report["svg_audit"] = _run_svg_audit(Path(svg_path))
                report["layered_audit"] = report["svg_audit"]["layered_audit"]
            report["export"] = exp
            _attach_pdf_audits(out_pdf if pdf_path else None)
        return report

    if eng == "tikz":
        tectonic_bin = _find_binary(["tectonic"])
        pdflatex_bin = _find_binary(["pdflatex"])
        if backend != "kroki" and (tectonic_bin or pdflatex_bin):
            with tempfile.TemporaryDirectory() as td:
                td_p = Path(td)
                if tectonic_bin:
                    report["backend_used"] = "local_cli:tectonic"
                    subprocess.run([tectonic_bin, str(src_p), "--outdir", str(td_p)], check=True, capture_output=True, text=True)
                else:
                    report["backend_used"] = "local_cli:pdflatex"
                    subprocess.run([pdflatex_bin, "-interaction=nonstopmode", f"-output-directory={td_p}", str(src_p)], check=True, capture_output=True, text=True)
                built_pdf = td_p / f"{src_p.stem}.pdf"
                out_pdf = Path(pdf_path) if pdf_path else built_pdf
                if pdf_path:
                    out_pdf.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(built_pdf, out_pdf)
                exp = _verify_pdf_policy(out_pdf, asset_policy=policy)
                if png_path:
                    exp["png_path"] = str(png_path)
                    exp["png_bytes"] = _pdf_to_preview_png(out_pdf, Path(png_path), dpi=200)
                report["export"] = exp
                _attach_pdf_audits(out_pdf if pdf_path else None)
            return report

    if eng == "diagrams":
        if not (_python_module_ok("diagrams") and _find_binary(["dot"])):
            raise RuntimeError(f"Python Diagrams requires `diagrams` + Graphviz `dot`. Install via: {meta['install_hint']}")
        report["backend_used"] = "local_python:diagrams"
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            subprocess.run([sys.executable, str(src_p.resolve())], cwd=str(td_p), check=True, capture_output=True, text=True)
            svgs = sorted(td_p.glob("*.svg"))
            if not svgs:
                raise RuntimeError(f"{src_p.name} did not emit an .svg file (set outformat='svg', show=False).")
            gen_svg = svgs[0]
            target_svg = Path(svg_path) if svg_path else gen_svg
            if svg_path:
                target_svg.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(gen_svg, target_svg)
            report["svg_audit"] = _run_svg_audit(target_svg)
            report["layered_audit"] = report["svg_audit"]["layered_audit"]
            if png_path or pdf_path:
                report["export"] = svg_to_pdf_and_png(target_svg, png_path=png_path, pdf_path=pdf_path, asset_policy=policy)
            _attach_pdf_audits(pdf_path)
        return report

    with tempfile.TemporaryDirectory() as td:
        tmp_svg = Path(svg_path) if svg_path else Path(td) / f"{src_p.stem}.svg"
        tmp_svg.parent.mkdir(parents=True, exist_ok=True)

        rendered_locally = False
        if backend in ("auto", "local"):
            if eng == "d2" and _find_binary(["d2"]):
                cmd = [_find_binary(["d2"]), "--pad=12"]
                if layout:
                    cmd.append(f"--layout={layout}")
                cmd.extend([str(src_p), str(tmp_svg)])
                subprocess.run(cmd, check=True, capture_output=True, text=True)
                report["backend_used"] = "local_cli:d2"
                rendered_locally = True
            elif eng == "mermaid" and _find_binary(["mmdc"]):
                subprocess.run([_find_binary(["mmdc"]), "-i", str(src_p), "-o", str(tmp_svg)], check=True, capture_output=True, text=True)
                report["backend_used"] = "local_cli:mmdc"
                rendered_locally = True
            elif eng == "graphviz" and _find_binary(["dot"]):
                engine_bin = _find_binary([layout or "dot"]) or _find_binary(["dot"])
                subprocess.run([engine_bin, "-Tsvg", str(src_p), "-o", str(tmp_svg)], check=True, capture_output=True, text=True)
                report["backend_used"] = f"local_cli:{Path(engine_bin).name}"
                rendered_locally = True
            elif eng == "plantuml" and _find_binary(["plantuml"]):
                out_dir = tmp_svg.parent
                subprocess.run([_find_binary(["plantuml"]), "-tsvg", "-o", str(out_dir), str(src_p)], check=True, capture_output=True, text=True)
                produced = out_dir / f"{src_p.stem}.svg"
                if produced != tmp_svg and produced.exists():
                    shutil.move(str(produced), str(tmp_svg))
                report["backend_used"] = "local_cli:plantuml"
                rendered_locally = True

        if not rendered_locally:
            kroki_type = meta.get("kroki_type")
            has_self_hosted = bool(kroki_url or os.environ.get("KROKI_URL"))
            use_kroki = kroki_type is not None and (backend == "kroki" or allow_kroki or has_self_hosted)
            if not use_kroki:
                raise RuntimeError(
                    f"Local CLI for `{eng}` is not installed.\n"
                    f"  Option 1 (Local offline): {meta['install_hint']}\n"
                    f"  Option 2 (Self-hosted Docker Kroki, safe for unpublished papers): "
                    f"docker run -d -p 8000:8000 yuzutech/kroki && KROKI_URL=http://localhost:8000 ...\n"
                    f"  Option 3 (Public Kroki API, non-confidential drafts only): re-run with --backend kroki"
                )
            src_text = src_p.read_text(encoding="utf-8")
            svg_bytes = render_via_kroki(src_text, kroki_type, out_format="svg", kroki_url=kroki_url)
            tmp_svg.write_bytes(svg_bytes)
            target_host = (kroki_url or os.environ.get("KROKI_URL") or "https://kroki.io").rstrip("/")
            report["backend_used"] = f"kroki:{target_host}/{kroki_type}/svg"

        report["svg_audit"] = _run_svg_audit(tmp_svg)
        report["layered_audit"] = report["svg_audit"]["layered_audit"]
        if png_path or pdf_path:
            report["export"] = svg_to_pdf_and_png(tmp_svg, png_path=png_path, pdf_path=pdf_path, asset_policy=policy)
        _attach_pdf_audits(pdf_path)

    return report


# ==============================================================================
# CLI ENTRYPOINT
# ==============================================================================

def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Multi-engine Diagram-as-Code toolkit for academic-drawio-figures (D2, Mermaid, SVG, Typst, Graphviz, PlantUML, Diagrams, Structurizr, Excalidraw, TikZ, Kroki)."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_doc = sub.add_parser("doctor", help="Check installed local diagram CLIs, Chrome, PyMuPDF, and Kroki readiness.")
    p_doc.add_argument("--json", action="store_true", dest="as_json")

    sub.add_parser("list-engines", help="List all supported diagram engines, paradigms, tiers, and best-fit Systems/DB archetypes.")

    p_emit = sub.add_parser("emit-theme", help="Emit an active-theme academic-print starter header/template for a target engine.")
    p_emit.add_argument("engine", choices=["d2", "mermaid", "svg", "typst", "graphviz", "plantuml", "diagrams", "structurizr", "excalidraw", "tikz"])
    p_emit.add_argument("--theme", default="morandi_sigmod", choices=list(THEME_NAMES))
    p_emit.add_argument("--preset", default="steel_coral")
    p_emit.add_argument("--slot", default="double", choices=list(SLOT_GEOMETRY))
    p_emit.add_argument("--canvas-w", type=int, default=None)
    p_emit.add_argument("-o", "--out", default=None, help="Optional file path to write the emitted starter.")

    p_aud = sub.add_parser("audit-svg", help="Audit an SVG file under v20 asset_policy with genre-aware 3-tier layered_audit.")
    p_aud.add_argument("svg", help="Path to .svg file")
    p_aud.add_argument("--asset-policy", default="hybrid_publication", choices=list(VALID_ASSET_POLICIES))
    p_aud.add_argument("--genre", default="systems", dest="diagram_genre", help="Diagram genre (e.g. systems, topology, geometry, graph, projection, multi_domain)")
    p_aud.add_argument("--color-semantics", default="accent_focus", help="Color encoding semantics (accent_focus, categorical_multi, continuous_colormap, diverging_plus_context)")
    p_aud.add_argument("--edge-semantics", default=None, help="Optional edge routing semantics override (dataflow, topology, geometry, projection)")

    p_ren = sub.add_parser("render", help="Render a Diagram-as-Code source to SVG / 2x PNG / PDF and run density + harmony audits.")
    p_ren.add_argument("source", help="Input diagram source file (.svg, .d2, .mmd, .typ, .dot, .puml, .excalidraw, .dsl, .py, .tex, .drawio)")
    p_ren.add_argument("--engine", default="auto")
    p_ren.add_argument("--svg", default=None, help="Output .svg path")
    p_ren.add_argument("--png", default=None, help="Output 2x preview .png path")
    p_ren.add_argument("--pdf", default=None, help="Output .pdf path")
    p_ren.add_argument("--backend", default="auto", choices=["auto", "local", "kroki"])
    p_ren.add_argument("--allow-kroki", action="store_true", help="Permit fallback to public https://kroki.io when local CLI is missing.")
    p_ren.add_argument("--kroki-url", default=None, help="Custom Kroki base URL (e.g., http://localhost:8000).")
    p_ren.add_argument("--layout", default=None, help="Layout engine override (e.g., d2: tala/elk/dagre; graphviz: dot/neato/fdp).")
    p_ren.add_argument("--theme", default="morandi_sigmod", choices=list(THEME_NAMES))
    p_ren.add_argument("--asset-policy", default="hybrid_publication", choices=list(VALID_ASSET_POLICIES))
    p_ren.add_argument("--genre", default="systems", dest="diagram_genre")
    p_ren.add_argument("--color-semantics", default="accent_focus")
    p_ren.add_argument("--edge-semantics", default=None)
    p_ren.add_argument("--no-density", action="store_true")
    p_ren.add_argument("--no-harmony", action="store_true")

    args = parser.parse_args(argv)

    if args.cmd == "doctor":
        rep = check_engines()
        if args.as_json:
            print(json.dumps(rep, indent=2, ensure_ascii=False))
            return 0
        print(f"Chrome   : {rep['chrome'] or 'MISSING'}")
        print(f"PyMuPDF  : {'OK' if rep['pymupdf_fitz'] else 'MISSING'}")
        print(f"KROKI_URL: {rep['kroki_url_env'] or '(not set; pass --backend kroki or run local Docker Kroki)'}")
        print("-" * 78)
        for key, info in rep["engines"].items():
            tag = "LOCAL OK" if info["local_ok"] else ("KROKI OK" if info["kroki_supported"] else "INSTALL ")
            print(f"  {key:<12} [{info['tier']:<17}] {tag:<9} | {info['display']}")
        return 0

    if args.cmd == "list-engines":
        for key, meta in ENGINE_REGISTRY.items():
            print(f"{key:<12} | {meta['paradigm']:<18} | {meta['tier']:<17} | {meta['display']}")
            print(f"             Best for: {meta['best_for']}")
        return 0

    if args.cmd == "emit-theme":
        text = emit_theme_snippet(
            args.engine,
            theme=args.theme,
            preset=args.preset,
            slot=args.slot,
            canvas_w=args.canvas_w,
        )
        if args.out:
            Path(args.out).parent.mkdir(parents=True, exist_ok=True)
            Path(args.out).write_text(text, encoding="utf-8")
            print(f"Wrote {args.engine} starter to {args.out}")
        else:
            print(text)
        return 0

    if args.cmd == "audit-svg":
        rep = audit_svg(
            Path(args.svg),
            asset_policy=args.asset_policy,
            diagram_genre=args.diagram_genre,
            color_semantics=args.color_semantics,
            edge_semantics=args.edge_semantics,
        )
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0 if rep["hard_pass"] else 1

    if args.cmd == "render":
        rep = render_diagram(
            args.source,
            engine=args.engine,
            svg_path=args.svg,
            png_path=args.png,
            pdf_path=args.pdf,
            backend=args.backend,
            allow_kroki=args.allow_kroki,
            kroki_url=args.kroki_url,
            layout=args.layout,
            theme=args.theme,
            asset_policy=args.asset_policy,
            diagram_genre=args.diagram_genre,
            color_semantics=args.color_semantics,
            edge_semantics=args.edge_semantics,
            check_density=not args.no_density,
            check_harmony=not args.no_harmony,
        )
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
