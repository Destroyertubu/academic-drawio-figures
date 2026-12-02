# Scientific Vector Icon Ecosystem & Academic Diagramming Toolchain Comparison (v14)

> **Purpose**: Authoritative, primary-source-verified reference answering two recurring pain points in top-venue systems/AI/DB figure creation (SIGMOD, VLDB, OSDI, SOSP, NSDI, NeurIPS, ICML, ASPLOS):
> 1. **Part A — Where to source authentic, non-cartoon vector icons** (Draw.io native stencils, Iconify unified API & open-source SVG libraries, stroke-weight rules for academic print, 74 live-verified CS/AI/Systems Iconify IDs, and the 3-tier acquisition + stacked-geometry fallback workflow).
> 2. **Part B — Which diagramming engine reliably produces better publication figures than raw Draw.io** (root causes of Draw.io's "box-in-box" and "cartoonish" look, why TikZ/Typst-CeTZ/OSDI print figures look restrained, an 8-dimension comparison of 7 toolchains including 2025–2026 AI figure frameworks, and an actionable selection decision tree).
>
> All Iconify collection counts, SPDX licenses, and 74 example icon IDs below were **live-verified (HTTP 200)** against `https://api.iconify.design`, and all Draw.io native `shape=`/`resIcon=`/`prIcon=` strings were **source-verified** against `jgraph/drawio` (`dev` branch `src/main/webapp/js/diagramly/sidebar/Sidebar-*.js`).

---

## Part A — Authoritative Open-Source Vector Icon Ecosystem for Scientific Architecture Diagrams

### A.1 Draw.io Built-In Native Stencil Libraries (Zero External Dependencies)

Draw.io bundles thousands of vector stencils directly inside the renderer (`jgraph/drawio`). Embedding them via XML `style="..."` requires zero external downloads or base64 data URIs. However, **each built-in library uses a distinct XML syntax** — guessing `shape=mxgraph.<lib>.<name>` silently renders an empty rectangle for several libraries (`cisco19`, `azure2`, `aws4` tiles).

| Draw.io Namespace | Source File (`jgraph/drawio`) | Verified XML Style Syntax | Count | Academic Print Caveats |
| :--- | :--- | :--- | :---: | :--- |
| **`mxgraph.aws4` (bare glyphs)** | `Sidebar-AWS4.js` | `shape=mxgraph.aws4.<name>;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | **571** | **Best native option for print**: bare monochrome vector glyphs with no colored marketing square; fully recolorable via `fillColor=`. |
| **`mxgraph.aws4` (resource tiles)** | `Sidebar-AWS4.js` | `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<name>;fillColor=#3B6998;strokeColor=#ffffff;` | **329** | Square badge tile; override default vivid AWS orange/purple/pink with muted theme fills to avoid SaaS look. |
| **`mxgraph.cisco19`** | `Sidebar-Cisco19.js` | `shape=mxgraph.cisco19.rect;prIcon=<name>;fillColor=#FAFAFA;strokeColor=#1F2937;` | **149** | **Syntax trap**: MUST use `shape=mxgraph.cisco19.rect;prIcon=...` (NOT `shape=mxgraph.cisco19.<name>`). Clean technical datacenter & network hardware silhouettes. |
| **`mxgraph.networks`** | `Sidebar-Network.js` | `shape=mxgraph.networks.<name>;fillColor=#FFFFFF;strokeColor=#1F2937;strokeWidth=1;` | **59** | Default style (`fillColor=#CCCCCC;strokeColor=#6881B3;strokeWidth=2`) looks dated; override to white fill + `1px` charcoal stroke. |
| **`mxgraph.gcp2`** | `Sidebar-GCP2.js` | Legacy: `shape=mxgraph.gcp2.<name>;` (e.g., `compute_engine_2`, `external_data_center`, `hexIcon`) | ~10 stencil + inline SVGs | Modern GCP2 sidebar items are Base64 multi-color SVGs rather than recolorable stencils; avoid multi-color Google blue/red/yellow tiles in print figures. |
| **`mxgraph.azure2`** | `Sidebar-Azure2.js` | **Not a stencil**: `shape=image;aspect=fixed;image=img/lib/azure2/<cat>/<Name>.svg;` | 59+ paths | **Portability trap**: relative `img/lib/azure2/...` breaks in standalone viewers without Draw.io's webapp bundle and cannot be recolored via `fillColor=`. Prefer Tier 1/Tier 2 inline SVG. |
| **`mxgraph.basic`** | `Sidebar-Basic.js` | `shape=mxgraph.basic.<name>;` (`isocube`, `patternFillRect`, `polygon`, `cone`, `banner`) + `shape=partialRectangle;` | 20+ | `patternFillRect` (`fillStyle=diag\|grid`) and `partialRectangle` (`top=0;bottom=0`) are ideal for **hatching** and **open-sided borderless dividers**. |
| **`mxgraph.infographic`** | `Sidebar-Infographic.js` | `shape=mxgraph.infographic.<name>;` (`cylinder`, `shadedCube`, `shadedPyramid`, `ribbonSimple`, `parallelogram`) | 22+ | Avoid decorative ribbons/dials in serious systems papers; `cylinder` and `shadedCube` are useful only with flat monochrome fills. |

#### Source-Verified Draw.io Native `style=` Cookbook for High-Frequency CS/Systems Components

All `style` strings below use **anti-cartoon print overrides** (`sketch=0;aspect=fixed;outlineConnect=0;html=1;strokeWidth=1;`) and names verified directly in `jgraph/drawio` source:

| Component | Recommended Native Draw.io `style=` String | Verified Alternatives |
| :--- | :--- | :--- |
| **GPU / AI Accelerator** | `shape=mxgraph.aws4.g4ad_instance;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.ec2_g5g_instance`, `mxgraph.aws4.ec2_dl1_instance`, `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.neuron_ml_sdk;` |
| **Physical Server / Blade** | `shape=mxgraph.aws4.traditional_server;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.servers`, `mxgraph.cisco19.rect;prIcon=ucs_c_series_server;`, `mxgraph.networks.server` |
| **Database / Relational Store** | `shape=mxgraph.aws4.generic_database;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.db_on_instance2`, native `shape=cylinder3;size=8;fillColor=#FFFFFF;strokeColor=#1F2937;strokeWidth=1;` |
| **SSD / Disk / Cold Storage** | `shape=mxgraph.aws4.disk;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.dense_storage_node`, `mxgraph.aws4.cold_storage`, `mxgraph.cisco19.rect;prIcon=storage;`, `mxgraph.networks.external_storage` |
| **Network Switch / Router** | `shape=mxgraph.cisco19.rect;prIcon=l3_switch;fillColor=#FAFAFA;strokeColor=#1F2937;sketch=0;aspect=fixed;` | `prIcon=router`, `prIcon=nexus_9300`, `mxgraph.networks.switch`, `mxgraph.networks.load_balancer` |
| **Bounded Queue / Broker** | `shape=mxgraph.aws4.queue;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.sqs;` (recolored muted) |
| **In-Memory Cache / SRAM** | `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.elasticache;fillColor=#3B6998;strokeColor=#ffffff;sketch=0;aspect=fixed;` | `resIcon=mxgraph.aws4.memorydb_for_redis`, or Tier 1 `cache_sram` |
| **Compute Cluster / Rack** | `shape=mxgraph.aws4.cluster;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.hdfs_cluster`, `mxgraph.networks.rack`, `mxgraph.networks.supercomputer`, `resIcon=mxgraph.aws4.parallel_cluster` |
| **Security / Isolation / Lock** | `shape=mxgraph.aws4.shield2;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.ssl_padlock`, `mxgraph.cisco19.rect;prIcon=firewall;`, `mxgraph.networks.secured` |

---

### A.2 Authoritative Free & Open-Source SVG Icon Libraries & Unified Iconify API

**Iconify (`https://iconify.design`)** is the single highest-leverage programmatic icon backbone for automated scientific diagramming: it unifies **289 open-source icon collections (590,165+ clean SVGs, live-verified 2026)** behind one zero-auth REST API:
- **Search endpoint**: `https://api.iconify.design/search?query=<term>&prefixes=carbon,lucide,tabler,ph,eos-icons,mdi&limit=15`
- **Direct pure-SVG fetch**: `https://api.iconify.design/<prefix>/<name>.svg` (supports optional `?color=%231F2937&height=32`, or fetch raw `currentColor` SVG and rewrite `stroke-width`/`stroke` locally via `scripts/fetch_iconify_svg.py`).

#### Open-Source SVG Icon Library Panorama (Verified Counts, Licenses & Print Aesthetic Fit)

| Library / Platform | Iconify Prefix | Verified Count (2026) | License (SPDX) | Official Site / Repository | Native Stroke Geometry | Academic Print Fit |
| :--- | :---: | :---: | :--- | :--- | :--- | :---: |
| **IBM Carbon Icons** | `carbon` | **2,644** | `Apache-2.0` | [carbondesignsystem.com](https://carbondesignsystem.com/elements/icons/library/) · [github.com/carbon-design-system/carbon](https://github.com/carbon-design-system/carbon/tree/main/packages/icons) | `32×32` outlined paths, **sharp 90° corners**, ~`1.0–1.25px` optical stroke | **★★★★★ Best default** (enterprise technical blueprint feel) |
| **Phosphor Icons** (`-thin` / `-light`) | `ph` | **9,072** | `MIT` | [phosphoricons.com](https://phosphoricons.com/) · [github.com/phosphor-icons/core](https://github.com/phosphor-icons/core) | `256×256` dedicated **`-thin`** & **`-light`** weights | **★★★★★ Best ultra-fine** (zero bloat at 16–32px) |
| **Lucide** | `lucide` | **2,170** | `ISC` | [lucide.dev](https://lucide.dev/) · [github.com/lucide-icons/lucide](https://github.com/lucide-icons/lucide) | `24×24` native SVG `stroke` (`sw=2` default, **tunable to `1.25–1.5`**) | **★★★★☆** (★★★★★ once `stroke-width` is thinned to `1.3–1.5`) |
| **Tabler Icons** | `tabler` | **6,898** | `MIT` | [tabler.io/icons](https://tabler.io/icons) · [github.com/tabler/tabler-icons](https://github.com/tabler/tabler-icons) | `24×24` native SVG `stroke` (`sw=2` default, **tunable to `1.25–1.5`**) | **★★★★☆** (★★★★★ once thinned; richest CS/topology/GPU/stack set) |
| **EOS Icons** | `eos-icons` | **253** | `MIT` | [eos-icons.com](https://eos-icons.com/) · [gitlab.com/SUSE-UIUX/eos-icons](https://gitlab.com/SUSE-UIUX/eos-icons) | `24×24` crisp outlined variants (`*-outlined`) | **★★★★☆** (niche cloud/ML gems: literal `neural-network`, `cluster`, `pipeline`) |
| **Material Symbols** (`-outline-sharp`) | `material-symbols` | **15,806** | `Apache-2.0` | [fonts.google.com/icons](https://fonts.google.com/icons) · [github.com/google/material-design-icons](https://github.com/google/material-design-icons) | `24×24` (`-outline-sharp` avoids bubbly rounding) | **★★★★☆** (strictly filter `-outline-sharp`; avoid `-rounded` & solid fills) |
| **Material Design Icons** | `mdi` | **7,447** | `Apache-2.0` | [pictogrammers.com/library/mdi](https://pictogrammers.com/library/mdi/) · [github.com/Templarian/MaterialDesign](https://github.com/Templarian/MaterialDesign) | `24×24` filled-path; prefer `*-outline` | **★★★☆☆** (great fallback for `mdi:gpu`, `mdi:harddisk`, `mdi:graph-outline`, slightly heavier) |
| **Fluent UI System Icons** | `fluent` | **20,015** | `MIT` | [github.com/microsoft/fluentui-system-icons](https://github.com/microsoft/fluentui-system-icons) | `16–48px` `-regular` / `-filled` (soft consumer UI) | **★★★☆☆** (use `-regular` only when Carbon/Tabler/Lucide lack a match) |
| **Simple Icons** | `simple-icons` | **3,476** | `CC0-1.0` *(+ TM)* | [simpleicons.org](https://simpleicons.org/) · [github.com/simple-icons/simple-icons](https://github.com/simple-icons/simple-icons) | Monochrome brand marks (PyTorch, CUDA, Kubernetes, DuckDB, Arrow) | **★★★★☆** (ecosystem integration figures only; check brand trademark policy) |
| **AWS / Azure / GCP Official Packs** | *(ZIP / CDN)* | ~730 / ~620 / ~210 | AWS: `CC-BY-ND-2.0` · Azure: `MIT` · GCP: `Apache-2.0` | [aws.amazon.com/architecture/icons](https://aws.amazon.com/architecture/icons/) · [azure.microsoft.com/en-us/develop/icon-library](https://azure.microsoft.com/en-us/develop/icon-library) · [cloud.google.com/icons](https://cloud.google.com/icons) *(mirrors: [theSVG](https://github.com/glincker/thesvg), [CloudIcons](https://mjtpena.github.io/cloudicons/))* | Multi-color cloud service badges | **★★☆☆☆** (avoid unmodified multi-color tiles in print papers; AWS `CC-BY-ND` restricts derivative recoloring) |
| **Bioicons & SciDraw** | *(Web / Draw.io)* | 2,500+ / 600+ | Bioicons: per-icon `CC0`/`CC-BY`/`MIT` · SciDraw: `CC-BY 4.0` (Zenodo DOIs) | [bioicons.com](https://bioicons.com/) ([github.com/duerrsimon/bioicons](https://github.com/duerrsimon/bioicons)) · [scidraw.io](https://scidraw.io/) | Clean domain scientific SVGs (bio/chem/ML/lab apparatus; Bioicons integrates directly with Draw.io) | **★★★★☆** (essential for AI4Science, bioinformatics, robotics/sensor hardware) |
| **Academicons** | `academicons` | **158** | `OFL-1.1` | [jpswalsh.github.io/academicons](https://jpswalsh.github.io/academicons/) | Monochrome academic venue/repository glyphs (arXiv, ORCID, DOI, Zenodo) | **★★★★☆** (slides/posters/artifact badges) |
| **SVG Repo** | *(Web search)* | 500,000+ | **Mixed** (`CC0`, `MIT`, `PD`, `CC-BY`) | [svgrepo.com](https://www.svgrepo.com/) | Heterogeneous (mixed stroke weights & styles) | **★★☆☆☆** (last resort only: verify individual icon license, strip `<filter>`/`<image>`, unify stroke weight) |

---

### A.3 Anti-Cartoon Icon Selection & Post-Processing Rules

Icons are one of the fastest ways to make an otherwise rigorous systems architecture look like a **mobile app mockup or children's textbook**. Top-venue OSDI/SIGMOD/VLDB print figures follow four strict iconography rules:

1. **Prefer Fine-Line Technical Blueprint Geometry (`1.0–1.25px` optical stroke)**:
   - **Tier-A native choices**: **`carbon:*`** (square geometric corners on a `32×32` grid, zero puffy round caps) and **`ph:*-thin` / `ph:*-light`** (dedicated ultra-fine technical weights).
   - **Tier-A after 1-line post-processing**: **`lucide:*`** and **`tabler:*`** ship as raw `<svg stroke="currentColor" stroke-width="2" stroke-linecap="round">`. Rewriting `stroke-width="2"` → **`stroke-width="1.35"`** (and optionally `stroke-linecap="square"`) inside `scripts/fetch_iconify_svg.py` instantly converts soft UI icons into razor-sharp IEEE/ACM engineering line-art.
2. **Monochrome Ink First, Restrained Duotone Second**: Render icons in neutral dark charcoal (`#1F2937` / `#111827`) or a single desaturated theme stroke (`FP["pri_dk"]`); avoid rainbow multi-color marketing icons (GCP/Azure multi-color badges, SaaS gradient icons, emoji).
3. **Avoid Thick Solid Blobs & Bubbly Round Caps**: Reject `fluent:*-filled`, `material-symbols:*-rounded` solid icons, thick cartoon clipart, and hand-drawn sketchy icons (`sketch=1`) in camera-ready papers.
4. **Never Force a Wrong Metaphor**: Never use a generic "brain" or "magic wand" for a specific Transformer/GNN/Attention operator when a clean geometric topology (`neural_net`, `attention_matrix`, `tensor_stack`) communicates the actual data structure.

---

### A.4 Live-Verified CS/AI/Systems/DB Iconify ID Directory (74/74 HTTP-200 Verified)

Every ID below was **live-fetched and verified HTTP 200** from `https://api.iconify.design/<prefix>/<name>.svg` and audited for SVG geometry (`stroke` vs `filled-path`) so `scripts/fetch_iconify_svg.py` can consume them directly with zero 404s:

| Research Domain | Primary Technical Print IDs (Sharp / Thin First) | Secondary Tunable-Stroke IDs (`sw=2 → 1.35`) | Empirical Coverage Gap (Needs Tier 1 Local Stacked SVG) |
| :--- | :--- | :--- | :--- |
| **Neural Net / AI / ML** | `eos-icons:neural-network`, `carbon:machine-learning-model`, `carbon:machine-learning`, `carbon:model-alt`, `carbon:ai-launch`, `ph:brain-thin` | `lucide:brain-circuit`, `tabler:brain` | Only **1** literal neural-net topology icon exists across 8 major Iconify sets (`eos-icons:neural-network`); **0** icons for Attention Matrix, Transformer Stack, LoRA, or MoE Router → use Tier 1 `neural_net`, `attention_matrix`, `transformer_stack`. |
| **Graph / Topology / Tree / DAG** | `carbon:network-4`, `carbon:flow-data`, `ph:graph-thin`, `mdi:graph-outline` | `tabler:topology-complex`, `tabler:topology-star-3`, `tabler:binary-tree`, `tabler:binary-tree-2`, `lucide:network`, `lucide:git-fork` | **0** icons for B+-Tree with leaf links, HNSW skip-layer graph, or Radix Prefix Trie → use Tier 1 `bplus_tree`, `gnn_graph`, `hnsw_graph`, `radix_tree`. |
| **GPU / CPU / Chip** | `carbon:chip`, `ph:cpu-thin`, `mdi:gpu` | `lucide:gpu`, `tabler:gpu`, `lucide:cpu`, `tabler:cpu` | Generic `gpu` icons depict consumer gaming fan cards rather than SM/Tensor-Core dies or NVLink GPU clusters → use Tier 1 `gpu_chip`, `gpu_cluster`, `tensor_core`, `simd_lanes`. |
| **Tensor / Matrix / Stack / Layers** | `carbon:layers`, `carbon:cube`, `carbon:view-matrix`, `ph:stack-thin` | `tabler:stack-2`, `tabler:stack-3`, `tabler:matrix`, `lucide:layers`, `lucide:grid-3x3` | **0** icons for offset 3D tensor slices, bit-plane progressive truncation, or Paged KV blocks → use Tier 1 `tensor_stack`, `bit_planes`, `kv_cache_pages`, or `make_stacked_layer_svg()`. |
| **Database / Table / Storage** | `carbon:data-base`, `carbon:object-storage`, `carbon:block-storage`, `ph:database-thin` | `lucide:database`, `tabler:database` | **0** icons for LSM-tree sorted runs, columnar table stripes, buffer/page pools, or hash tables → use Tier 1 `lsm_tree`, `page_pool`, `hash_table`, `table_col`. |
| **SSD / NVMe / Memory / HBM** | `carbon:vmdk-disk`, `ph:hard-drives-thin`, `material-symbols:memory-outline`, `mdi:harddisk`, `mdi:memory` | `lucide:hard-drive`, `lucide:memory-stick`, `tabler:memory` | Live search for `ssd` returns **0 hits** across all 8 curated Iconify sets; **0** hits for 3D HBM die stacks or NVMe flash arrays → use Tier 1 `hbm_stack`, `nvme_ssd_stack`, `checkpoint_delta`. |
| **Server / Cluster / Cloud** | `carbon:bare-metal-server`, `carbon:edge-cluster`, `carbon:assembly-cluster`, `carbon:cloud`, `eos-icons:cluster-outlined` | `lucide:server`, `tabler:server`, `lucide:cloud` | Covered well for generic nodes/clouds; use Tier 1 `worker_pool` / `add_stacked_module()` when depicting `×N` replicated workers. |
| **Pipeline / Queue / Cache** | `eos-icons:pipeline-outlined`, `ph:queue-thin`, `carbon:flash`, `carbon:data-bin`, `mdi:queue` | `tabler:pipeline`, `lucide:workflow`, `lucide:zap` | **0** icons for ring buffers, bounded tokenized FIFO slots, or prefetch overlap lanes → use Tier 1 `ring_buffer`, `slot_queue`, `prefetch_pipe`. |
| **Vector Search / Security** | `carbon:chart-scatter`, `carbon:search-locate`, `carbon:security`, `carbon:locked`, `ph:shield-check-thin` | `tabler:vector`, `lucide:scatter-chart`, `lucide:radar`, `lucide:shield`, `lucide:lock` | Generic scatter icons lack query-star + radius-pruning ring semantics → use Tier 1 `vector_index` for ANN/exact vector search. |

---

### A.5 Three-Tier Icon Acquisition & Stacked Synthesis Workflow

Follow this strict fallback order whenever an architecture diagram requires a component icon:

```text
Need a scientific component icon?
 │
 ├─► Tier 1 [DEFAULT · Offline · 0-Config]: Local `scripts/icon_library.py`
 │     • 111 v11 icons + v14 stacked/geometric AI & Systems icons (`neural_net`, `gpu_chip`,
 │       `tensor_stack`, `kv_cache_pages`, `hbm_stack`, `nvme_ssd_stack`, `bit_planes`,
 │       `attention_matrix`, `vector_index`, `bplus_tree`, `checkpoint_delta`, ...).
 │     • Guaranteed 0 raster, 0 font drift, auto-themed to active `palette_themes.py`.
 │
 ├─► Tier 2 [Online · 590K+ Open SVGs]: `scripts/fetch_iconify_svg.py` (Iconify REST API)
 │     • Search priority: `carbon` → `ph` (`-thin`/`-light`) → `lucide`/`tabler` (auto-thin `sw=1.35`) → `eos-icons` → `material-symbols` (`-outline-sharp`).
 │     • Auto-sanitizes (`<image>`/`<script>`/`<filter>` stripped), normalizes stroke weight,
 │       recolors to active theme ink, and emits Draw.io `shape=image;image=data:image/svg+xml,...`.
 │     • For bio/chem/robotics papers, supplement with Bioicons (`bioicons.com`) / SciDraw (`scidraw.io`).
 │
 └─► Tier 3 [Zero-Dep Native or Geometric Synthesis]:
       • Standard IT/network hardware offline: use verified Draw.io `mxgraph.aws4.<bare>` or
         `mxgraph.cisco19.rect;prIcon=<name>` with thin monochrome print styling (`strokeWidth=1`).
       • Novel ML/Systems concepts with 0 existing icons anywhere: synthesize clean **offset
         stacked layers** via `icon_library.make_stacked_layer_svg(layers=3, ...)` or native
         Draw.io `add_stacked_module(...)` (rear lighter slices + crisp foreground geometry + 1 semantic badge).
```

---

## Part B — Objective Comparison of Stable Scientific Diagramming Toolchains (vs. Draw.io)

### B.1 Three Root Causes Behind Unsatisfactory Default Draw.io Diagrams

When researchers report dissatisfaction with Draw.io diagrams produced by humans or AI agents, the root causes trace back to **three structural defects** — not to the `.drawio` XML container itself:

1. **Over-Framing ("Box-in-Box-in-Box" Clutter)**: Draw.io makes drawing rectangles trivial, so drafts routinely wrap every logical group, stage, and sub-module in visible solid or dashed borders (`3–4` nested border layers). In contrast, published SIGMOD/OSDI/VLDB figures communicate grouping primarily via **spatial alignment, consistent whitespace gutters, borderless pale background bands, and single hairline dividers**, reserving explicit borders strictly for real physical/isolation boundaries (e.g., GPU vs. Host DRAM, Kernel vs. User space, Disk vs. Memory).
2. **Missing Domain-Specific Scientific Iconography**: Draw.io's default sidebars are built for enterprise IT/AWS cloud slides. Without specialized pure-vector CS/AI/DB glyphs (stacked tensors, HBM dies, KV pages, attention heatmaps, B+-trees, vector clusters), diagrams degrade into uniform boxes filled with dense prose.
3. **Manual Absolute Pixel Arithmetic (`x, y, w, h`)**: Unlike CSS Flexbox/Grid or D2's TALA/ELK layout engines, raw Draw.io XML has **no declarative constraint solver**. When an LLM guesses absolute coordinates without helper sizing math (`fit_box_height`) and automated post-render pixel audits, labels overflow, edges collide with text, and containers leave ugly dead whitespace.

---

### B.2 Why Default Draw.io Looks "Cartoonish" vs. Authentic OSDI / SIGMOD / TikZ / Typst-CeTZ Print Aesthetics

A frequent critique of Draw.io diagrams — even cleanly aligned ones — is that they carry a **"cartoonish / SaaS dashboard / cheap PPT" look** compared to figures in accepted OSDI, SOSP, SIGMOD, VLDB, or NeurIPS papers. The visual gulf comes from **six concrete vector-parameter defaults**, NOT from subjective artistic talent:

| Visual Parameter | Typical "Cartoon / SaaS PPT" Draw.io Default | Authentic OSDI / SIGMOD / VLDB / TikZ / Typst-CeTZ Print |
| :--- | :--- | :--- |
| **Zone Headers** | Colored rounded top-banner bars with inline icon badges (`[⚡ Title]`) resembling web UI cards | **Pure white canvas** with clean bold typography above the group, or a minimal `0.75pt` bottom hairline rule (`add_clean_section_header`) |
| **Corner Radius** | Large pill/bubble corners (`rounded=1;arcSize=10–20`) on every box and group | **Sharp 90° corners (`rounded=0`)** or restrained micro-corners (`arcSize=3–4`) — TikZ and CeTZ default to `rounded corners=0pt` |
| **Stroke Width & Color** | Thick `1.5–2.0px` colored candy borders matching each box's pastel fill | **Fine `0.6–1.0pt` pure black or dark charcoal (`#111827` / `#1F2937`)** lines; TikZ default `thin` is `0.4pt`, `semithick` is `0.6pt`, `thick` is `0.8pt` |
| **Fill Coverage & Saturation** | Every box filled with medium-saturation pastel/macaron tints (`HSV S = 0.25–0.45`) | **70–85% pure white (`#FFFFFF`) or ultra-light neutral gray (`#F8FAFC`)**; restrained low-saturation tint (`S <= 0.16`) strictly for focal novelty/contrast |
| **Typography & Badges** | All-bold text everywhere, emoji/decorative glyphs (`★`, `✓`, `✗` colored bubbles), oversized drop shadows (`shadow=1`) | **Regular weight** for body labels (bold strictly for titles/focal highlights), `shadow=0`, matching document serif/clean sans, minimal text labels |
| **Arrows & Icons** | Thick `1.5–2px` brightly colored arrows with oversized heads + thick round-capped UI icons | **Crisp `0.8–1.0pt` dark charcoal/black arrows** with compact `4–5px` classic/stealth heads + fine `1.0–1.25px` monochrome engineering icons |

**Why TikZ and Typst-CeTZ look academic "out of the box"**: Both engines inherit TeX's typographic defaults — `0.4–0.8pt` pure black hairlines, zero corner rounding, pure white backgrounds, and exact paper-body fonts (Computer Modern / Libertine). **Upgrading Draw.io to v14 (`get_academic_print_style()` + `add_borderless_zone()` + `add_divider_line()` + `add_clean_section_header()` + `add_stacked_module()` + Gates 14–16 [`whitespace_bloat_warning`, `border_spam_warning`, `cartoon_look_warning`])** explicitly imports those exact quantitative print parameters into editable `.drawio` XML!

---

### B.3 Comprehensive 8-Dimension Comparison of 7 Scientific Diagramming Toolchains (2025–2026)

| Toolchain / Paradigm | 1. Layout Stability (Zero Overlap) | 2. Borderless Print Aesthetics | 3. Native Math / LaTeX Support | 4. Icons & Stacked Geometry | 5. Pure-Vector PDF (`0` Raster) | 6. Co-Author Post-Editability | 7. AI Agent 1-Shot Reliability | 8. Best-Fit Archetypes (`U1–U10`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Draw.io XML + Audited Python Builder *(This Skill v14)*** | **★★★★☆** *(with `fit_box_height` + 15/16-Gate auditor; raw XML is ★★☆☆☆)* | **★★★★☆** *(v14 borderless + `academic_print` rules; raw defaults are ★★☆☆☆)* | **★★★☆☆** *(HTML sub/sup + Unicode math; MathJax export requires care)* | **★★★★★** *(130+ local SVGs + 590K Iconify + stacked modules)* | **★★★★★** *(pure vector PDF via Draw.io CLI / headless export)* | **★★★★★ Best** *(any advisor/co-author edits visually in browser/desktop)* | **★★★★☆** *(high via structured Python builder + automated lint loop)* | **`U1, U2, U3, U4, U6, U8, U10`** — system overviews, byte layouts, timelines, RPC sequences, co-authored papers |
| **2. Typst + CeTZ / Fletcher** (`cetz`, `typst-fletcher`) | **★★★★☆** *(relative anchors, grid coords in Fletcher, sub-second recompile)* | **★★★★★ Best** *(native print hairlines, zero UI clutter, paper font match)* | **★★★★★ Best** *(first-class native Typst math anywhere)* | **★★★☆☆** *(vector SVG import + clean procedural loops for stacks/grids)* | **★★★★★** *(native vector PDF in `< 50 ms`, tiny file size)* | **★★★☆☆** *(code-only; clean readable syntax, no drag-and-drop GUI)* | **★★★★☆** *(clean functional API, fast compile-inspect loop; smaller training corpus than TikZ/HTML)* | **`U3, U4, U6, U7, U10`** — formal bit/memory maps, trees/DAGs, automata, math-heavy algorithms & proofs |
| **3. D2 (Terrastruct + TALA / ELK / Dagre)** *(MPL-2.0 incl. TALA since v0.9.0, Sept 2026)* | **★★★★★ Best** *(TALA whiteboard orthogonal auto-layout + partial coordinate lock)* | **★★★★☆** *(clean modern styling; `style.stroke: transparent` for borderless groups)* | **★★★★☆** *(native `\|latex ...\|` math blocks)* | **★★★★☆** *(native `icon:` SVG URLs, `shape: sql_table`, `grid-rows`, `3d`/multiple stacks)* | **★★★★★** *(direct CLI `d2 in.d2 out.pdf` / `.svg`, zero browser dep)* | **★★★☆☆** *(very readable text DSL, Git-friendly; no free full-Canvas GUI drag)* | **★★★★★ Best** *(declarative graph syntax — AI never computes `(x, y)` coordinates!)* | **`U1, U7, U8`** — complex microservice/distributed topologies (`12–30` nodes), schemas, sequence flows |
| **4. LaTeX TikZ / PGF** (`tikz`, `forest`, `pgfplots`) | **★★★☆☆** *(relative `positioning` works for small graphs; complex multi-zone layouts drift easily)* | **★★★★★ Best** *(gold-standard SIGMOD/SOSP/NeurIPS print gravitas)* | **★★★★★ Best** *(exact LaTeX macros, symbols & paper font match)* | **★★☆☆☆** *(tedious to embed complex icons; great for geometric loops/matrices)* | **★★★★★** *(native PDF vector primitives inside TeX)* | **★★☆☆☆** *(steep syntax; co-authors dread editing 300-line TikZ files)* | **★★☆☆☆** *(LLMs frequently produce label overlaps & slow compile retries on complex architectures)* | **`U3, U7`** — compact mathematical schematics, trees (`forest`), automata, exact formula-embedded proofs |
| **5. HTML/CSS Flexbox & Grid + Inline SVG → Playwright / WeasyPrint PDF** | **★★★★★ Best** *(CSS Grid/Flexbox mathematically prevents box overlap & auto-reflows text!)* | **★★★★★ Best** *(borderless spacing, hairline dividers, editorial typography trivial in CSS)* | **★★★★☆** *(KaTeX / MathJax inline SVG renders crisply to vector PDF)* | **★★★★★** *(native inline SVG, direct Iconify SVGs, effortless CSS z-offset stacks)* | **★★★★☆** *(Playwright/WeasyPrint emit vector PDF; watch out for CSS shadows/filters triggering rasterization!)* | **★★☆☆☆** *(code-only HTML/CSS; non-coder advisors cannot drag boxes in GUI)* | **★★★★★ Best** *(LLMs have massive HTML/CSS/SVG mastery — highest 1-shot layout polish)* | **`U1, U2, U3, U4, U9`** — multi-column system overviews, dense bit-tables, code-to-plan panels, responsive grids |
| **6. Visual Vector Suites: Excalidraw (MIT) / Penpot (MPL-2.0) / Figma** | **★★★★★** *(human WYSIWYG control; Figma Auto Layout = visual Flexbox)* | **★★★★☆** *(Figma/Penpot: publication-grade; Excalidraw: sketchy whiteboard style — avoid for camera-ready unless clean font)* | **★★☆☆☆** *(requires external LaTeX-to-SVG plugin)* | **★★★★★** *(unlimited SVG paste, component libraries, layer stacks)* | **★★★★★** *(native SVG/PDF export; Penpot is SVG-native)* | **★★★★★ Best** *(real-time collaborative GUI; Figma dominates human-crafted NeurIPS/OSDI hero figs)* | **★☆☆☆☆** *(not scriptable by coding agents except crude Excalidraw JSON)* | **Human-polished hero figs (`U1, U10`)** — final camera-ready art direction when human time is available |
| **7. Mermaid (ELK / `architecture-beta`) & 2025–2026 AI Figure Agents** *(PaperBanana, AutoFigure, DeTikZify)* | **★★☆☆☆** *(Mermaid `architecture-beta` is rigid/anchor-fragile; AI agents vary widely)* | **★★★☆☆** *(Mermaid looks generic Markdown; PaperBanana looks sleek aesthetically)* | **★★☆☆☆** *(Mermaid limited; PaperBanana rasterizes math with occasional typos)* | **★★★☆☆** *(PaperBanana invents rich visuals; Mermaid limited to basic icons)* | **★☆☆☆☆–★★★★☆** *(**CRITICAL**: PaperBanana is **raster bitmap**; AutoFigure/DeTikZify output vector SVG/TikZ)* | **★☆☆☆☆–★★★★☆** *(PaperBanana uneditable pixels; AutoFigure SVG/XML & Mermaid editable)* | **★★★☆☆** *(fast brainstorming, unreliable for exact verified bit-level specs)* | **Ideation & rapid prototyping ONLY** *(never put raster AI outputs in SIGMOD/OSDI camera-ready PDFs!)* |

---

### B.4 Deep-Dive Honest Trade-Offs (2025–2026 Landscape)

1. **D2 + Open-Source TALA (`d2lang.com`, MPL-2.0)**:
   - **Major 2026 milestone**: In September 2026, Terrastruct open-sourced its flagship **TALA** orthogonal layout algorithm under **MPL-2.0** and bundled it natively into **D2 `v0.9.0+`** (`d2 --layout=tala`). Unlike Dagre/Graphviz (which stretches diagrams into lopsided vertical trees), TALA arranges multi-tier architectures into balanced 2D horizontal-vertical grids, supports `grid-rows`/`grid-columns`, native LaTeX math, custom SVG `icon:` links, and direct CLI PDF export with zero headless-browser dependency.
   - **Limitation**: Less suited for pixel-precise bit-field rulers (`U3`), exact aligned Gantt timelines (`U4`), or advisor GUI tweaking compared to Draw.io v14 or HTML/CSS Grid.
2. **HTML/CSS Flexbox & Grid + Inline SVG → Playwright / WeasyPrint PDF**:
   - **Why it often beats raw Draw.io in 1-shot AI generation**: Every LLM writes CSS Grid/Flexbox with near-100% precision. Text automatically wraps and pushes sibling elements without ever colliding, borderless layouts with crisp `1px solid #E2E8F0` dividers are effortless, inline SVGs (from Iconify or `icon_library.py`) drop straight in, and KaTeX renders real math.
   - **Two critical caveats**: (i) **Zero GUI editability** for collaborators who only use Draw.io/PowerPoint/Illustrator; (ii) **Vector-purity trap** — CSS `box-shadow`, `backdrop-filter`, `filter: blur()`, or complex CSS gradients can silently force Chromium to rasterize regions into `/Subtype /Image` XObjects in `page.pdf()`, so you MUST run a PyMuPDF `0`-raster check (`fitz_imgs == 0` and raw `/Subtype /Image == 0`) and prefer `WeasyPrint` or flat CSS + crisp `<svg>`!
3. **Typst + CeTZ / Fletcher (`typst.app`, `github.com/Jollywatt/typst-fletcher`)**:
   - **Why academics love it in 2025–2026**: Compiles in milliseconds (10–100× faster than `pdflatex` TikZ), offers clean functional scripting (loops for bit-planes, slot rails, matrix grids, stacked layers), native math typesetting, and crisp `0.5–0.8pt` black academic line aesthetics by default.
   - **Limitation**: Still procedural/coordinate-based (no automatic graph routing unless paired with `autograph`/Graphviz), and co-authors unfamiliar with Typst cannot visually drag elements.
4. **Mermaid (`architecture-beta` / ELK)**:
   - Useful for README docs and PR discussions, **unsuitable for top-conference camera-ready figures**: `architecture-beta` requires rigid manual side anchors (`L -- R`, `T -- B`) plus artificial junction nodes to avoid crossing chaos, and its styling hooks lack the typographic precision of SIGMOD/OSDI venues.
5. **2025–2026 AI Scientific Figure Frameworks (`PaperBanana`, `AutoFigure`, `DeTikZify`, `Plot2Code`)**:
   - **PaperBanana** (*Zhu et al., arXiv:2601.23265, ICML 2026*): Multi-agent pipeline (*Retriever → Planner → Stylist → Visualizer → Critic*) backed by VLM + image-generation models. Produces aesthetically impressive conceptual drafts and executable statistical plots, **but methodology diagrams are raster bitmaps** — violating pure-vector PDF standards, risking subtle text/symbol hallucinations, and preventing direct object-level editing (even with multi-turn *PaperBanana-Interact* follow-ups).
   - **AutoFigure & AutoFigure-Edit** (*arXiv:2602.03828 / arXiv:2603.06674, ICLR 2026*): Advances toward **symbolic editable SVG / draw.io-compatible mxGraph XML** with OCR verification loops, confirming that **structured vector/XML code generation + visual critique** is the right long-term architecture — though open multi-agent runs still need deterministic geometry/density gates (`15/16-Gate` auditor) to stay consistent on dense byte-level systems specs.
   - **DeTikZify** (*arXiv:2405.15306 / 2025–2026 follow-ups*) & **Plot2Code**: Valuable for converting hand-drawn sketches into starter TikZ code or benchmarking MLLM Matplotlib reconstruction, not standalone system-architecture authoring pipelines.

---

### B.5 Practical Selection Decision Tree (When to Use Draw.io v14 vs. Switch Engines)

Use this concrete routing table before writing a single line of diagram code:

| Scenario / Requirement | Recommended Primary Engine | Why (and Required Guardrails) |
| :--- | :--- | :--- |
| **Co-authored SIGMOD / VLDB / OSDI / SOSP paper where advisors/students must visually drag & tweak text/arrows later** | **Draw.io v14 (`drawio_toolkit.py` + `academic_print` + borderless zones + 16-Gate auditor)** | Only toolchain delivering **both** 100% pure-vector PDF **and** universal GUI editability; v14 fixes all 3 legacy Draw.io flaws (no box-in-box, anti-cartoon hairlines, 130+ stacked/Iconify icons). |
| **Dense bit-level memory layouts, multi-panel wire specs, or code-to-plan architecture where zero overlap matters most & authors are comfortable editing code** | **HTML/CSS Grid + Inline SVG → Playwright / WeasyPrint PDF** *(or Draw.io v14 if GUI editing is needed)* | CSS Grid/Flexbox guarantees zero label collision and ultra-clean borderless spacing on the first shot; always verify `0` raster `/Subtype /Image` XObjects and disable CSS shadows/filters. |
| **Complex distributed/microservice/pipeline topology (`12–30+` nodes, dense cross-edges) where manual edge routing becomes spaghetti** | **D2 (`d2 --layout=tala`, MPL-2.0)** | Open-source TALA solves orthogonal 2D edge routing automatically without manual `(x, y)` coordinates; pair with `style.stroke: transparent` borderless groups and clean thin icons. |
| **Mathematical commutative diagrams, automata, formal algorithm trees, or proofs tightly coupled with LaTeX/Typst equations** | **Typst + CeTZ / Fletcher** *(or **LaTeX TikZ / `forest`** if embedding directly in `.tex`)* | Unmatched typographic/math unity, native `0.5–0.8pt` black print gravitas, and sub-second iteration in Typst. |
| **Statistical / experimental evaluation plots (bar, line, CDF, roofline, heatmap)** | **Matplotlib (`scripts/exp_plot_toolkit.py`)** | Never draw quantitative charts in Draw.io/D2/TikZ; share exact whole-paper theme from `palette_themes.py` + run `audit_figure_density()` and `audit_paper_color_harmony()`. |
| **Early brainstorming / whiteboard concept exploration before committing to vector layout** | **Excalidraw** or **PaperBanana** (ideation only) | Rapidly explore visual metaphors and spatial grouping, then **rebuild cleanly in pure-vector Draw.io v14 / HTML-SVG / Typst / D2** for submission (never submit raster bitmap diagrams). |
| **Final camera-ready flagship Figure 1 with dedicated human designer polish** | **Figma** or **Penpot** (export pure-vector PDF) | Unrivaled manual kerning, optical alignment, and visual hierarchy when human design hours are available; verify font embedding and `0` raster images before LaTeX inclusion. |

---

### Quick Checklist Before Choosing & Drawing

1. **Can co-authors edit it?** If advisors expect `.drawio` / GUI edits → stay in **Draw.io v14** (`get_academic_print_style()`, `add_borderless_zone`, `add_divider_line`, `add_clean_section_header`, `add_stacked_module`).
2. **Need an icon?** Check **Tier 1 (`icon_library.py`)** first → **Tier 2 (`fetch_iconify_svg.py` using `carbon` / `ph:*-thin` / thinned `lucide` & `tabler`)** → **Tier 3 (monochrome `mxgraph.aws4.<bare>` or `make_stacked_layer_svg`)**.
3. **Avoid the Cartoon Trap**: Zero colored rounded icon-banner headers, zero `arcSize >= 10` bubbles, zero `>= 3` nested borders, zero `1.5–2px` candy borders, zero raster `/Image` XObjects.
4. **Still unhappy with coordinate layout on a complex graph?** Switch cleanly to **D2 `--layout=tala`** (auto-routed topologies), **HTML/CSS Grid + SVG → PDF** (dense multi-column grids), or **Typst + CeTZ/Fletcher** (math/trees/bit-structures) — then verify `0` raster images via PyMuPDF before embedding in LaTeX.
