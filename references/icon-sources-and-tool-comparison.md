# Scientific Domain Asset Ecosystem, Licensing Boundaries & Diagramming Toolchain Comparison (v20)

> **Purpose**: Authoritative, primary-source-verified reference answering three recurring engineering and scholarly questions in publication figure design (*Nature*, *NeurIPS*, *ICML*, *ICLR*, *ACL*, *EMNLP*, *CVPR*, *SIGMOD*, *VLDB*, *OSDI*, *SOSP*, *NSDI*, *ASPLOS*):
> 1. **Part A — Domain Asset Routing, Formats & Per-Source Licensing**: Where to source authentic vector icons and domain illustrations across CS/AI/Systems and Biomedical/Neuroscience (Draw.io native stencils, local `143`-icon library, Iconify, SVG Repo, Bioicons, SciDraw, Servier Medical Art, authorized BioRender, and isolated text-free/arrow-free AI symbolic asset generation).
> 2. **Part B — Scientific Diagramming Engines & 2013–2026 Literature Foundations**: Why raw Draw.io defaults look cartoonish, how 9 diagramming paradigms compare under `asset_policy="hybrid_publication"` vs. `"vector_only"`, and the exact capabilities and boundaries of 2025–2026 AI figure systems (*PaperBanana*, *PaperBanana-Interact*, *SciSketch*, *SciFig*, *AutoFigure-Edit*, *DiagramEval*, *PlotGen*, *Chart2Code*) alongside core visualization science (*Nature* specs, *Matplotlib* rasterization, *Weissgerber 2015*, *Rougier 2014*, *Crameri 2020*, *Borkin 2013*).

---

## Part A — 4-Way Semantic Asset Routing & Authoritative Domain Sources

### A.0 The v20 4-Way Semantic Asset Plan (`figure_design_planner.py route-assets`)

Before searching for an icon or generating an image, classify every visual entity in `figure_spec` via `route_entity_asset(entity, domain=..., image_gen_available=...)`:

| Semantic Role | Examples | Mandatory Routing & Hard Boundaries |
| :--- | :--- | :--- |
| **`exact_mechanism`** | Tensor shapes, attention masks, bit/page tables, math junctions (`⊕`, `⊗`), circuit/graph topologies | **`native_geometry_or_code`** (`DrawioBuilder` primitives, Direct SVG, Typst+CeTZ/Fletcher, or Matplotlib vector geometry so individual nodes/ports/fields stay editable). |
| **`empirical_evidence`** | Real input photos, model outputs, Grad-CAM maps, training curves, microscopy, cortical recordings | **`verified_user_data_only`**. **HARD SCIENTIFIC BOUNDARY**: Empirical evidence must **NEVER** be AI-generated or silently synthesized (`DrawioBuilder.add_asset_image` and `validate_plot_data_provenance` raise `ValueError` on `provenance="generated"`!). |
| **`symbolic_illustration`** | GPUs, servers, sensors, documents, robots, organs, cells, lab apparatus | **Domain-matched curated retrieval first** (`cs_ai`: local `143` icons → Iconify consistent set → SVG Repo per-asset license; `bio_med`/`neuro`: Bioicons → SciDraw → Servier Medical Art → authorized BioRender), falling back to **isolated text-free / number-free / axis-free / arrow-free AI symbolic generation** (`build_isolated_ai_asset_prompt`) when image generation is available, or `local_icon_or_geometric_fallback` when unavailable. |
| **`uncertain_or_missing`** | Unconfirmed hardware SKU, unmeasured anatomy, pending module | **`explicit_placeholder_or_omit`** (render an explicitly labeled abstract schematic block or omit until confirmed). |

---

### A.1 Draw.io Built-In Native Stencil Libraries (Zero External Dependencies)

Draw.io bundles thousands of vector stencils inside `jgraph/drawio`. Embedding them via XML `style="..."` requires zero external downloads. **Each built-in library uses a distinct XML syntax** — guessing `shape=mxgraph.<lib>.<name>` silently renders an empty rectangle for several sets (`cisco19`, `azure2`, `aws4` tiles):

| Draw.io Namespace | Source File (`jgraph/drawio`) | Verified XML Style Syntax | Count | Academic Print Caveats |
| :--- | :--- | :--- | :---: | :--- |
| **`mxgraph.aws4` (bare glyphs)** | `Sidebar-AWS4.js` | `shape=mxgraph.aws4.<name>;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | **571** | **Best native option for print**: bare monochrome vector glyphs with no marketing square; fully recolorable via `fillColor=`. |
| **`mxgraph.aws4` (resource tiles)** | `Sidebar-AWS4.js` | `shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.<name>;fillColor=#3B6998;strokeColor=#ffffff;` | **329** | Square badge tile; override vivid AWS orange/purple/pink with muted theme fills. |
| **`mxgraph.cisco19`** | `Sidebar-Cisco19.js` | `shape=mxgraph.cisco19.rect;prIcon=<name>;fillColor=#FAFAFA;strokeColor=#1F2937;` | **149** | **Syntax trap**: MUST use `shape=mxgraph.cisco19.rect;prIcon=...` (NOT `shape=mxgraph.cisco19.<name>`). Clean datacenter & network silhouettes. |
| **`mxgraph.networks`** | `Sidebar-Network.js` | `shape=mxgraph.networks.<name>;fillColor=#FFFFFF;strokeColor=#1F2937;strokeWidth=1;` | **59** | Override default gray/blue `strokeWidth=2` to white fill + `1px` charcoal stroke. |
| **`mxgraph.gcp2`** | `Sidebar-GCP2.js` | Legacy: `shape=mxgraph.gcp2.<name>;` (`compute_engine_2`, `external_data_center`) | ~10 stencil + inline SVGs | Modern GCP2 items are multi-color Base64 SVGs; avoid multi-color marketing badges in print papers. |
| **`mxgraph.azure2`** | `Sidebar-Azure2.js` | **Not a stencil**: `shape=image;aspect=fixed;image=img/lib/azure2/<cat>/<Name>.svg;` | 59+ paths | **Portability trap**: relative `img/lib/azure2/...` breaks outside Draw.io's webapp bundle and cannot be recolored via `fillColor=`. Prefer inline data-URI SVGs. |
| **`mxgraph.basic`** | `Sidebar-Basic.js` | `shape=mxgraph.basic.<name>;` (`isocube`, `patternFillRect`, `polygon`, `cone`) + `shape=partialRectangle;` | 20+ | `partialRectangle` (`top=0;bottom=0`) is ideal for open-sided dividers. |
| **`mxgraph.infographic`** | `Sidebar-Infographic.js` | `shape=mxgraph.infographic.<name>;` (`cylinder`, `shadedCube`, `shadedPyramid`, `parallelogram`) | 22+ | Avoid decorative ribbons/dials; use geometric primitives with flat monochrome fills only when structurally meaningful. |

#### Source-Verified Draw.io Native `style=` Cookbook for CS/Systems Components

| Component | Recommended Native Draw.io `style=` String | Verified Alternatives |
| :--- | :--- | :--- |
| **GPU / AI Accelerator** | `shape=mxgraph.aws4.g4ad_instance;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.ec2_g5g_instance`, `mxgraph.aws4.ec2_dl1_instance` |
| **Physical Server / Blade** | `shape=mxgraph.aws4.traditional_server;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.servers`, `mxgraph.cisco19.rect;prIcon=ucs_c_series_server;` |
| **Database / Relational Store** | `shape=mxgraph.aws4.generic_database;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `shape=cylinder3;size=8;fillColor=#FFFFFF;strokeColor=#1F2937;strokeWidth=1;` |
| **SSD / Disk / Cold Storage** | `shape=mxgraph.aws4.disk;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.dense_storage_node`, `mxgraph.cisco19.rect;prIcon=storage;` |
| **Network Switch / Router** | `shape=mxgraph.cisco19.rect;prIcon=l3_switch;fillColor=#FAFAFA;strokeColor=#1F2937;sketch=0;aspect=fixed;` | `prIcon=router`, `prIcon=nexus_9300`, `mxgraph.networks.switch` |
| **Bounded Queue / Broker** | `shape=mxgraph.aws4.queue;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | Tier 1 `slot_queue` or native `add_slot_queue` |
| **Compute Cluster / Rack** | `shape=mxgraph.aws4.cluster;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.hdfs_cluster`, `mxgraph.networks.rack` |
| **Security / Isolation / Lock** | `shape=mxgraph.aws4.shield2;fillColor=#1F2937;strokeColor=none;sketch=0;aspect=fixed;` | `mxgraph.aws4.ssl_padlock`, `mxgraph.cisco19.rect;prIcon=firewall;` |

---

### A.2 CS/AI/Systems & Biomedical/Science Asset Sources: Formats & Exact Licensing Rules

> [!WARNING]
> **Critical Format & Licensing Boundaries (v20 Audit Rule)**:
> Never assume an aggregator grants blanket `CC0` or `SVG` exports. Always record `source`, `author`, `license`, `asset_format`, and `target_dpi` in the figure's Asset Manifest (`DrawioBuilder.asset_manifest` / `figure_spec.assets`):
> - **Iconify (`https://iconify.design`)**: Aggregates 289 open-source sets (590,165+ SVGs). **Iconify itself is NOT a single license** — check the **per-set SPDX license & notices** (`carbon`: `Apache-2.0`; `ph`, `tabler`: `MIT`; `lucide`: `ISC` + `MIT` Feather notices) and **lock one consistent icon family** per figure so stroke weights and corner radii never clash.
> - **SVG Repo (`https://www.svgrepo.com`)**: Third-party upload aggregator with **heterogeneous per-asset licenses** (`CC0`, `MIT`, `CC BY`, `PD`, editorial/non-commercial). **Never assume blanket CC0** — verify the individual asset's author & license page, sanitize `<filter>`/`<script>`/`<image>`, and unify stroke width.
> - **Bioicons (`https://bioicons.com`)**: 2,500+ life-science/apparatus SVGs (`duerrsimon/bioicons`). **Licenses vary per icon** (`CC0`, `CC BY 3.0`, `CC BY 4.0`, `MIT`, `BSD`) — check and record each icon's exact author and license string.
> - **SciDraw (`https://scidraw.io`)**: Peer-contributed neuroscience, model-organism, and lab-rig vector drawings (SVG/AI/EPS) backed by Zenodo DOIs under **`CC BY 4.0`** — record author, Zenodo DOI, and `CC BY 4.0` attribution.
> - **Servier Medical Art (`https://smart.servier.com`)**: 3,000+ biomedical, anatomical, and cellular illustrations distributed officially as **PowerPoint (`.pptx`) and high-resolution `.png` files — NO official `.svg` download**! Licensed under **`CC BY 4.0`** (attribution to Servier Medical Art required). Embed `>= 300 DPI` PNGs cleanly via `DrawioBuilder.add_asset_image(..., asset_format="png", license="CC-BY-4.0")` under `asset_policy="hybrid_publication"`, or extract PPTX vector shapes if `asset_policy="vector_only"` is required.
> - **BioRender (`https://www.biorender.com`)**: Proprietary biomedical illustration suite. **BioRender Illustrations export as PNG, JPEG, or paid-plan PDF** (not open redistributable SVG icon packs) and are **distinct from BioRender Graphing** (its statistical plotting product). Use **only** user-supplied exports backed by an **authorized BioRender subscription/publication license** with mandatory *"Created in BioRender..."* citation.

#### Verified Asset & Icon Source Directory

| Source / Collection | Prefix / Domain | Format(s) | Exact Licensing Rule | Best Fit & Print Guidance |
| :--- | :---: | :---: | :--- | :--- |
| **Local `scripts/icon_library.py`** | Built-in (`143` icons) | Pure SVG (`32×32`) | Repo `MIT` | **Default offline CS/AI/Neuro print glyphs** (`11` categories incl. Cat 10 Stacked & Cat 11 AI/Neuro-Cognitive at `0.80–1.05 px` charcoal ink). |
| **IBM Carbon Icons** (Iconify) | `carbon` (`2,644`) | Pure SVG | Per-set `Apache-2.0` | **★★★★★ Best CS/Systems technical blueprint set** (sharp 90° corners, ~`1.0–1.25 px` optical stroke). |
| **Phosphor Icons** (Iconify) | `ph` (`9,072`) | Pure SVG | Per-set `MIT` | **★★★★★ Best ultra-fine** (`-thin` / `-light` weights avoid ink bloat at `16–32 px`). |
| **Lucide** (Iconify) | `lucide` (`2,170`) | Pure SVG | Per-set `ISC` + `MIT` Feather notices | **★★★★☆** (★★★★★ after `fetch_iconify_svg.py` thins `stroke-width` from `2` to `1.35`). |
| **Tabler Icons** (Iconify) | `tabler` (`6,898`) | Pure SVG | Per-set `MIT` | **★★★★☆** (★★★★★ once thinned to `1.35`; broad topology/GPU/stack vocabulary). |
| **EOS / Material Sharp** (Iconify) | `eos-icons` / `material-symbols` | Pure SVG | `MIT` / `Apache-2.0` | Filter `*-outlined` / `*-outline-sharp`; avoid `-rounded` or heavy filled consumer UI blobs. |
| **Simple Icons / Academicons** | `simple-icons` / `academicons` | Pure SVG | `CC0-1.0` (+TM) / `OFL-1.1` | Ecosystem logos (PyTorch, CUDA, DuckDB — respect brand TM) & scholarly badges (arXiv, ORCID, DOI). |
| **Bioicons** | `bioicons.com` (`2,500+`) | Pure SVG | **Per-asset** (`CC0` / `CC BY` / `MIT` / `BSD`) | Life sciences, molecular biology, chemistry & lab hardware; verify each icon's individual license & author. |
| **SciDraw** | `scidraw.io` (`600+`) | SVG / EPS / AI | **`CC BY 4.0`** (Zenodo DOIs) | Rodent/primate/fly behavior rigs, electrophysiology, optics & neuroscience schematics; cite author + DOI. |
| **Servier Medical Art** | `smart.servier.com` (`3,000+`) | **`.pptx` & `.png` (NO official `.svg`)** | **`CC BY 4.0`** | Anatomy, organs, cells, organelles & medical devices; use `>= 300 DPI` PNG under `hybrid_publication` with Servier attribution. |
| **BioRender (Authorized)** | `biorender.com` | **PNG / JPEG / paid PDF** *(Illustrations != Graphing)* | **Proprietary user publication license** | Only when user supplies licensed exports + BioRender publication license citation; keep outer figure labels/arrows in editable vector code when assembling hybrids. |
| **SVG Repo** | `svgrepo.com` (`500K+`) | SVG | **Mixed per-asset** (never assume CC0!) | Last-resort external search: check individual author/license, strip `<filter>`/`<image>`, normalize stroke weight. |

---

### A.3 Anti-Cartoon Icon Styling & Isolated AI Symbolic Asset Protocol

1. **Fine-Line Blueprint Consistency (`0.85–1.35 px` optical stroke)**: Keep icons within **one visual family** per figure, rendered in neutral dark charcoal (`#1F2937` / `#111827`) or one muted theme accent (`FP["pri_dk"]`). Avoid multi-color SaaS marketing tiles, thick solid blobs (`fluent:*-filled`), and emoji.
2. **Isolated AI Symbolic Asset Generation (`build_isolated_ai_asset_prompt`)**:
   - **When allowed**: *Strictly* for `role="symbolic_illustration"` objects (e.g., a custom experimental rig, robot end-effector, or specialized apparatus absent from Iconify/Bioicons/SciDraw/Servier) when image generation is available in the user's environment. **Never** use AI generation for `empirical_evidence` or `exact_mechanism`!
   - **Strict isolation constraints**: Generate a **standalone object on a clean transparent/solid-removable background** at `>= 300 DPI` print resolution, explicitly forbidding **all text, letters, numbers, coordinate axes, scale bars, and relationship arrows** (`figure_design_planner.py ai-prompt`).
   - **Post-generation verification & hybrid assembly**: Verify structural anatomy against the returned `semantic_checklist`, embed via `DrawioBuilder.add_asset_image(..., role="symbolic_illustration", provenance="generated", target_dpi=300)`, and add every label, math symbol, callout, and arrow in native editable vector code!

---

### A.4 Live-Verified CS/AI/Systems/DB Iconify ID Directory (74/74 HTTP-200 Verified)

Consumed directly by `scripts/fetch_iconify_svg.py` (`--search` / `--fetch`):

| Research Domain | Primary Technical Print IDs (Sharp / Thin First) | Secondary Tunable-Stroke IDs (`sw=2 → 1.35`) | Coverage Gap → Local `scripts/icon_library.py` / Native Geometry |
| :--- | :--- | :--- | :--- |
| **Neural Net / AI / ML** | `eos-icons:neural-network`, `carbon:machine-learning-model`, `carbon:machine-learning`, `carbon:model-alt`, `carbon:ai-launch`, `ph:brain-thin` | `lucide:brain-circuit`, `tabler:brain` | Attention matrices, Transformer stacks, residual skips, MoE top-$k$ routers, SAE dictionaries → local `attention_matrix`, `transformer_stack`, `residual_skip_block`, `router_gate_top_k`, `sae_dictionary` or native `DrawioBuilder` primitives. |
| **Graph / Topology / Tree / DAG** | `carbon:network-4`, `carbon:flow-data`, `ph:graph-thin`, `mdi:graph-outline` | `tabler:topology-complex`, `tabler:topology-star-3`, `tabler:binary-tree`, `tabler:binary-tree-2`, `lucide:network`, `lucide:git-fork` | B+-Tree with leaf links, HNSW skip-layer graph, Radix trie → local `bplus_tree`, `gnn_graph`, `hnsw_graph`, `radix_tree`, or native `add_tree_dag`. |
| **GPU / CPU / Chip** | `carbon:chip`, `ph:cpu-thin`, `mdi:gpu` | `lucide:gpu`, `tabler:gpu`, `lucide:cpu`, `tabler:cpu` | SM/Tensor-Core dies, NVLink GPU clusters, SIMD lanes → local `gpu_chip`, `gpu_card_stack`, `simd_register_stack`, `mma_tile_3d`. |
| **Tensor / Matrix / Stack / Layers** | `carbon:layers`, `carbon:cube`, `carbon:view-matrix`, `ph:stack-thin` | `tabler:stack-2`, `tabler:stack-3`, `tabler:matrix`, `lucide:layers`, `lucide:grid-3x3` | 3D tensor slabs, bit-planes, Paged KV blocks → local `tensor_stack`, `bit_planes`, `kv_cache_pages`, or native `add_tensor_volume_bar` / `add_stacked_module`. |
| **Database / Table / Storage** | `carbon:data-base`, `carbon:object-storage`, `carbon:block-storage`, `ph:database-thin` | `lucide:database`, `tabler:database` | LSM-tree runs, columnar stripes, page pools, hash buckets → local `lsm_tree`, `page_pool`, `chained_hash_buckets`, `table_col`. |
| **SSD / NVMe / Memory / HBM** | `carbon:vmdk-disk`, `ph:hard-drives-thin`, `material-symbols:memory-outline`, `mdi:harddisk`, `mdi:memory` | `lucide:hard-drive`, `lucide:memory-stick`, `tabler:memory` | 3D HBM die stacks, NVMe flash arrays, checkpoint deltas → local `hbm_stack`, `nvme_ssd_stack`, `checkpoint_delta`. |
| **Server / Cluster / Cloud** | `carbon:bare-metal-server`, `carbon:edge-cluster`, `carbon:assembly-cluster`, `carbon:cloud`, `eos-icons:cluster-outlined` | `lucide:server`, `tabler:server`, `lucide:cloud` | Replicated `×N` workers → local `worker_pool` or native `add_stacked_module`. |
| **Pipeline / Queue / Cache** | `eos-icons:pipeline-outlined`, `ph:queue-thin`, `carbon:flash`, `carbon:data-bin`, `mdi:queue` | `tabler:pipeline`, `lucide:workflow`, `lucide:zap` | Ring buffers, tokenized FIFO slots → local `ring_buffer`, `slot_queue`, or native `add_ring_buffer` / `add_slot_queue`. |
| **Vector Search / Security** | `carbon:chart-scatter`, `carbon:search-locate`, `carbon:security`, `carbon:locked`, `ph:shield-check-thin` | `tabler:vector`, `lucide:scatter-chart`, `lucide:radar`, `lucide:shield`, `lucide:lock` | Query-star + radius-pruning ANN search → local `vector_index`. |

---

## Part B — Scientific Diagramming Toolchains & 2013–2026 Research Foundations

### B.1 Root Causes of "Cartoonish" Default Draw.io Diagrams (vs. Academic Print)

Default Draw.io drafts fail top-venue visual standards due to **three structural mistakes** and **six vector style defaults** — not because `.drawio` XML is inherently inferior:
1. **Unmotivated Box-in-Box Over-Framing**: Wrapping every concept in `3–4` nested borders instead of reserving `add_boundary_frame` (`F1–F3`, `depth <= 2`) for real hardware/node/phase boundaries and keeping timelines/byte strips open (`F0`).
2. **Uniform Box Monotony**: Replacing spatial mechanisms (tensors, timelines, memory pointers, routing fans) with identical prose-stuffed cards.
3. **SaaS UI Defaults vs. TeX/TikZ/CeTZ Print Defaults**:

| Visual Parameter | "Cartoon / SaaS PPT" Default (Avoid) | Authentic OSDI / NeurIPS / *Nature* Print (`get_academic_print_style`) |
| :--- | :--- | :--- |
| **Zone Headers** | Colored rounded top-banner strips (`[⚡ Title]`) | Clean bold typography on white or `0.75 pt` bottom hairline rule (`add_clean_section_header`) |
| **Corner Radius** | Bubble corners (`rounded=1;arcSize=10–20`) | Sharp `rounded=0` (`arcSize=0`) or micro-corners (`arcSize <= 4`) |
| **Stroke Width & Color** | Thick `1.5–2.0 px` candy borders matching box fill | Fine `0.6–1.0 pt` (`0.85 px`) dark charcoal/black (`#1F2937` / `#111827`) |
| **Fill Saturation** | Medium-saturation pastel fills everywhere (`S = 0.25–0.45`) | `75–90%` white (`#FFFFFF`) / neutral wash (`#F5F6F8`); muted focal tint (`S <= 0.16`) on novelty only |
| **Typography & Badges** | All-bold colored text, `shadow=1`, cute Unicode (`★✓✗⚡`) | Regular `#111111` body text, `shadow=0`, crisp typographic tags (`[hot]`, `Hit`, `Stalled`) |
| **Connectors** | Crooked oblique lines or multi-inflection S-bends | Pure straight / 90° Manhattan (`add_orthogonal_edge`), single uniform arc (`add_uniform_arc_edge`), or explicit `edge_semantics="topology"\|"geometry"\|"projection"` |

---

### B.2 8-Dimension Comparison of Scientific Figure & Diagram-as-Code Toolchains (v20)

| Toolchain / Paradigm | 1. Layout Stability | 2. Print Aesthetics | 3. Native Math | 4. Assets & Hybrid Support | 5. Export & Editable Granularity | 6. Co-Author GUI Edit | 7. Agent Reliability | 8. Best-Fit Scenarios |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1. Draw.io XML + Audited Builder (`drawio_toolkit.py` v20)** | **★★★★☆** *(`recommended_box_size` + Gate 20)* | **★★★★☆** *(adaptive `F0–F3` + `academic_print`)* | **★★★☆☆** *(HTML sub/sup + Unicode)* | **★★★★★** *(`143` local SVGs + Iconify + `add_asset_image` >=300 DPI)* | **★★★★★** *(`full_vector_paths` or `object_level_hybrid` PDF + `.drawio`)* | **★★★★★ Best** *(browser & Desktop GUI)* | **★★★★☆** *(with `audit_semantic_graph` + `layered_audit`)* | **`U1–U4, U6, U8, U10–U14`** — co-authored systems & AI mechanism schematics |
| **2. Hybrid Multi-Panel Composer (`composite_figure_toolkit.py`)** | **★★★★★** *(namespaced SVG panels + header bands)* | **★★★★★** *(*Nature* `a–d` or `(a)–(d)`)* | **★★★★☆** *(Matplotlib Mathtext + SVG)* | **★★★★★** *(unites Draw.io/SVG + Matplotlib + empirical rasters)* | **★★★★★** *(`verify_pdf_asset_policy` across `hybrid_publication` / `vector_only`)* | **★★★☆☆** *(panel sources remain editable)* | **★★★★★** | **`U14, U15`** — multi-panel schematic + empirical/cortical/statistical plates |
| **3. D2 (`d2 --layout=tala\|elk`, MPL-2.0)** | **★★★★★ Best** *(TALA/ELK orthogonal auto-layout)* | **★★★★☆** *(`emit-theme d2`)* | **★★★★☆** *(native `\|latex ...\|`)* | **★★★★☆** *(SVG `icon:` URLs, `sql_table`, grids)* | **★★★★★** *(vector SVG/PDF)* | **★★★☆☆** *(clean Git text DSL)* | **★★★★★ Best** *(zero manual `(x,y)` math)* | **`U1, U7, U8`** — complex `12–30+` node distributed/service topologies |
| **4. Direct Pure SVG / HTML+CSS Grid → PDF** | **★★★★★ Best** *(exact vector or CSS Grid reflow)* | **★★★★★ Best** *(editorial precision)* | **★★★★☆** *(KaTeX / inline SVG)* | **★★★★★** *(inline SVG + controlled `<image>` under `hybrid_publication`)* | **★★★★★** *(vector PDF via Chrome when `0` CSS filters/shadows)* | **★★☆☆☆** *(code-only)* | **★★★★★** | **`U1–U4, U6, U9–U13`** — exact-dimension schematics, byte rulers, custom curves |
| **5. Typst + CeTZ / Fletcher** | **★★★★☆** *(relative anchors, `<50 ms` compile)* | **★★★★★ Best** *(TeX-grade hairlines)* | **★★★★★ Best** *(native Typst math)* | **★★★☆☆** *(SVG/PNG import + procedural loops)* | **★★★★★** *(native vector PDF)* | **★★★☆☆** *(code-only)* | **★★★★☆** | **`U3, U4, U6, U7, U11`** — math-heavy blocks, commutative diagrams, trees, FSMs |
| **6. Mermaid / DOT / PlantUML / Diagrams / Structurizr** | **★★★☆☆–★★★★☆** *(domain auto-layout)* | **★★★☆☆–★★★★☆** *(`emit-theme`)* | **★★☆☆☆** | **★★★★☆** *(Python Diagrams cloud packs)* | **★★★★☆–★★★★★** *(CLI / local Kroki → SVG/PDF)* | **★★★☆☆–★★★★☆** | **★★★★☆–★★★★★** | **DOT**: DAGs (`U7`) · **PlantUML**: UML (`U8`) · **Diagrams**: cloud/K8s · **Structurizr**: multi-view C4 |
| **7. LaTeX TikZ / PGF (`tikz`, `forest`)** | **★★★☆☆** *(drifts on large multi-zone graphs)* | **★★★★★ Best** *(exact TeX font/macro match)* | **★★★★★ Best** | **★★☆☆☆** | **★★★★★** | **★★☆☆☆** | **★★☆☆☆** | Compact mathematical proofs, inline `.tex` trees & automata |
| **8. Matplotlib (`exp_plot_toolkit.py` + `scientific_idioms.py`)** | **★★★★★** *(`place_non_overlapping_labels` + `--audit-overlap`)* | **★★★★★** *(theme-locked + Crameri CVD-safe)* | **★★★★☆** *(Mathtext / LaTeX)* | **★★★★★** *(vector `pcolormesh` + `hybrid_publication` `AxesImage`/`rasterized=True`)* | **★★★★★** *(crisp vector axes/text + verified data provenance)* | **★★★☆☆** *(reproducible script)* | **★★★★★** *(`audit_experimental_plot`)* | **`U5, U14, U15`** — ALL empirical, statistical, manifold, cortical & matrix plots |
| **9. End-to-End Bitmap AI Generators** *(e.g. PaperBanana Visualizer)* | **★★☆☆☆** | **★★★★☆** *(high visual polish)* | **★★☆☆☆** *(rasterized math/text typos)* | **★★★☆☆** *(uncontrolled hallucination risk)* | **★☆☆☆☆** *(**flat raster bitmap**; `0` object editability)* | **★☆☆☆☆** *(pixel repainting only)* | **★★★☆☆** | **Visual ideation ONLY** — never use end-to-end bitmap generation for final diagrams or empirical evidence! |

---

### B.3 Primary Research Foundations & 2025–2026 AI Figure System Boundaries

v20's 8-step architecture synthesizes empirical visualization standards with lessons from recent scientific figure generation and evaluation benchmarks — adopting what works while enforcing strict engineering boundaries where current AI pipelines fail:

1. **PaperBanana** (*Zhu et al., ICML 2026*, `arXiv:2601.23265`):
   - *Contribution*: Multi-agent framework (*Retriever → Planner → Stylist → Visualizer → Critic*) demonstrating that retrieving structurally similar reference figures improves layout planning, and crucially revealing that **visual stylization frequently degrades structural fidelity** (requiring the *Critic* to re-verify against source text after *Stylist* passes).
   - *Boundary*: Its methodology *Visualizer* outputs **monolithic raster bitmaps**, preventing object-level editing in Draw.io/Illustrator and risking hallucinated text/math glyphs. v20 adopts reference-driven planning (Step 2) and post-stylization `audit_semantic_graph` re-checking (Step 6a), while restricting image generation strictly to **isolated text-free / number-free / axis-free / arrow-free symbolic assets** inside a 4-layer editable vector assembly (Steps 4–5).
2. **PaperBanana-Interact** (*2026-08*):
   - *Contribution & Boundary*: Addresses multi-turn interactive figure refinement, exposing how iterative edits often overwrite or drift away from previously confirmed relations, labels, and user constraints. v20 codifies deterministic spec- and graph-level regression checks via `check_revision_preservation(prev_spec, next_spec)` (Step 7).
3. **SciSketch** (*EMNLP 2025 System Demonstrations*):
   - *Contribution & Boundary*: Interactive prose/sketch-to-diagram workflow showing the value of exploring distinct coarse structural layouts with human-in-the-loop control before committing to fine styling — motivating v20 Step 3 (comparing 2–3 genuinely distinct `organization_logic` candidates on flagship figures while keeping a 1-candidate fast-path for `complexity="auxiliary"`).
4. **SciFig** (*2026 arXiv v3*):
   - *Contribution & Boundary*: Proposes end-to-end scientific figure synthesis and evaluation; however, **as of its 2026 arXiv v3 preprint, the official code/artifact release is still marked `"Coming Soon"`**. Production skill workflows therefore must not depend on unreleased SciFig checkpoints or external services, relying instead on local stdlib `figure_design_planner.py` and audited vector/hybrid toolkits.
5. **AutoFigure & AutoFigure-Edit** (*AutoFigure 2026; AutoFigure-Edit, ACL 2026 System Demonstrations*, `arXiv:2603.06674`):
   - *Contribution & Boundary*: Shifts AI diagram generation from flat bitmaps toward **symbolic editable SVG / mxGraph (`.drawio`) XML** and localized object-level editing with OCR/VLM feedback loops. Confirms v20's 4-layer editable assembly design, while demonstrating that open-ended LLM XML edits still require deterministic geometric and topological gates (`audit_semantic_graph`, `recommended_box_size`, `audit_pdf_zero_overlap`) to guarantee zero text collisions and exact bit-level/causal accuracy.
6. **DiagramEval** (*EMNLP 2025*):
   - *Contribution*: Formalizes scientific diagram evaluation by extracting **node-and-directed-edge semantic graphs** to measure entity coverage, directed causal polarity, and branching topology rather than relying on subjective VLM aesthetics — directly grounding `audit_semantic_graph(xml_source, expected_spec)` in `drawio_toolkit.py` (Step 6, Track A).
7. **PlotGen** (*2025*) & **Chart2Code** (*ACL 2026*):
   - *Contribution*: *Chart2Code* (ACL 2026) benchmarks hierarchical chart-to-code reproduction and complex multi-subplot statistical plotting, showing frequent series omissions, axis/unit mismatches, and label overlaps in unchecked LLM code; *PlotGen* (2025) separates **numeric data verification**, **textual/unit verification**, and **visual clarity critique** — directly motivating `audit_experimental_plot(ax_or_fig, expected_data)` and `audit_pdf_zero_overlap` in `exp_plot_toolkit.py` (Step 6, Track B).
8. **Nature Portfolio Figure Specifications & Matplotlib Per-Artist Rasterization**:
   - *Nature* final-artwork guidelines require editable vector text/lines in PDF/EPS/SVG while expecting photographic imagery, microscopy, and dense continuous-tone overlays as `>= 300 DPI` RGB rasters (`>= 600 DPI` for combo line+tone rasters). Likewise, *Matplotlib*'s `Artist.set_rasterized(True)` (`rasterized=True`) selectively rasterizes heavy artists (e.g., $10^5$-point scatter clouds) at target print DPI while keeping axes, ticks, math, and labels 100% crisp vector paths. Together, these ground v20's default **`asset_policy="hybrid_publication"`** (`editable_granularity="object_level_hybrid"`) alongside opt-in **`asset_policy="vector_only"`**.
9. **Foundational Scientific Visualization Principles**:
   - **Weissgerber et al.** (*PLOS Biology 2015*): Unmask raw distributions and paired trajectories behind `Mean ± SE` bars when raw data exist, and **never fabricate raw scatter/violin points when only summary statistics exist** (`validate_plot_data_provenance`).
   - **Rougier, Droettboom & Bourne** (*PLOS Computational Biology 2014*): Adapt density, typography, and progressive focus to the viewing medium (`paper`, `talk`, `poster`, `social_mobile`), and scale circle markers strictly by **area** (`encode_bubble_area`), never radius.
   - **Crameri, Shephard & Heron** (*Nature Communications 2020* + `s-ink.org`): Eliminate non-uniform `jet`/rainbow distortion; select perceptually uniform, CVD-safe colormaps by variable nature (`select_variable_colormap` / `recommend_colormap`: sequential, diverging, cyclic, categorical).
   - **Borkin et al.** (*IEEE InfoVis / TVCG 2013*): Concrete visual encodings and recognizable symbols aid memorability **only when subordinate to comprehension and scientific accuracy** (enforced via the Explanatory Subtraction Test).

---

### B.4 Practical Engine Selection Quick Guide

| If You Need... | Choose This Engine | Required v20 Verification |
| :--- | :--- | :--- |
| **Advisor/co-author GUI drag-editing + crisp vector/hybrid PDF** | **Draw.io v20 (`scripts/drawio_toolkit.py`)** | `audit_semantic_graph`, `audit_academic_quality` (`layered_audit`), `audit_pdf_zero_overlap`, visual `read_file` check |
| **Multi-panel schematic + empirical/cortical/statistical composite** | **Hybrid Composer (`scripts/composite_figure_toolkit.py`)** | `verify_pdf_asset_policy` (`hybrid_publication` default or `vector_only`), `audit_spatial_balance` |
| **`12–30+` node distributed/service graph without manual `(x,y)` math** | **D2 (`--layout=tala\|elk`)** via `multi_engine_toolkit.py` | `emit-theme d2`, local CLI render (`KROKI_URL=http://localhost:8000` if Docker Kroki), `layered_audit`, visual `read_file` check |
| **Math-intensive block diagrams, trees, or exact-dimension byte maps** | **Typst + CeTZ / Fletcher** or **Direct SVG** | `emit-theme typst\|svg`, `verify_pdf_asset_policy`, `audit_pdf_zero_overlap` |
| **Any quantitative, statistical, manifold, RSA, or cortical chart** | **Matplotlib (`exp_plot_toolkit.py` + `scientific_idioms.py`)** | Real data only (`validate_plot_data_provenance`), `audit_experimental_plot`, `select_variable_colormap`, `audit_pdf_zero_overlap` |
