# 「信 · 达 · 雅」 Methodology, Visual Forensics & AI / Cognitive Publication Figure Playbook (v17)

> **Empirical Calibration Corpus (`v17-xin-da-ya-corpus-11`, `24` Inspected Original Plates)**:
> Direct PyMuPDF vector/typography measurements and pixel-level visual forensics across **11 landmark AI, Cognitive Neuroscience, and Scientific Visualization publications**:
> 1. **Integrative Cognitive & AI Mechanism Composites**: **NeuroCogMap** (*arXiv:2607.00397*, July 2026: Graphical Overview `Figure_1.png`, Paper Fig. 1 `Figure_2.png`, Hallucination Pathology Fig. 2 `Figure_3.png`, Human Brain Cortical Alignment Fig. 4 `Figure_5.png`) and **NeurIPS 2025 Oral MoE** (*Advancing Expert Specialization for Better MoE*, *arXiv:2505.22323*, Fig. 1 `main-clean.png` & PDF p. 2).
> 2. **Classic AI 「达」 Mechanism Exemplars**: **ResNet** (*CVPR 2016*, *arXiv:1512.03385* Figs. 1, 2, 5), **U-Net** (*MICCAI 2015*, *arXiv:1505.04597* Fig. 1), **Transformer** (*NeurIPS 2017*, Vaswani et al. Figs. 1–2), **CLIP** (*ICML 2021*, Radford et al. Fig. 1), and **Grad-CAM** (*ICCV 2017*, *arXiv:1610.02391v3* Figs. 1–2).
> 3. **Methodological 「信 · 达 · 雅」 Pillars**: **Weissgerber et al.** (*PLOS Biology* 2015, `10.1371/journal.pbio.1002128` Figs. 1–2), **Wattenberg, Viégas & Johnson** (*Distill* 2016, `misread-tsne` Secs. 1–6), **Rougier, Droettboom & Bourne** (*PLOS Computational Biology* 2014, `10.1371/journal.pcbi.1003833` Figs. 3 & 6), and **Crameri, Shephard & Heron** (*Nature Communications* 2020, `s41467-020-19160-7` Figs. 1, 2, 5, 6 + Fabio Crameri *Scientific Colour Maps* + `s-ink.org` + *Nature* Figure Preparation Guide).
>
> **Local High-DPI Benchmark Reference Cache (intentionally outside skill git repo)**: `/tmp/academic_drawio_ref_cache/` (complete manifest in §2.3 for side-by-side visual verification).
>
> **Flagship v17 Pure-Vector Showcases (`0` raster `/Image` XObjects)**:
> - [../examples/v17_neurocogmap_cognitive_composite.png](../examples/v17_neurocogmap_cognitive_composite.png) (`U15` Integrative 4-panel cognitive-cortical hybrid composite)
> - [../examples/v17_classic_ai_and_moe_da.png](../examples/v17_classic_ai_and_moe_da.png) (`U11–U14` ResNet, U-Net, CLIP & NeurIPS Oral MoE `2×2` schematic showcase)
> - [../examples/v17_xin_statistical_and_embedding_honesty.png](../examples/v17_xin_statistical_and_embedding_honesty.png) (Law 18 `信` Weissgerber distributions, paired slopegraph & Distill multi-perplexity t-SNE)
> - [../examples/v17_da_ya_medium_and_crameri_color.png](../examples/v17_da_ya_medium_and_crameri_color.png) (Laws 19–20 `达` Paper-vs-Talk/Mobile redesign + `雅` Crameri perceptual/CVD/grayscale verification)

---

## 1. The Unified 「信 · 达 · 雅」 Triad for Scientific Figures (Laws 18–20)

Prior versions (`v11–v16`) calibrated `academic-drawio-figures` deeply for Systems and Database proceedings (`OSDI`, `SOSP`, `SIGMOD`, `VLDB`, `ICDE`), establishing Laws 1–17, Adaptive Framing (`F0–F3`), 4-tier printed typography, and the 18-gate Draw.io quality auditor. Upgrading to **v17** extends that rigorous pure-vector engineering foundation across **AI/ML (`NeurIPS`, `ICML`, `ICLR`, `CVPR`), Cognitive/Neuroscience (`Nature`, `Nature Communications`, `Nature Human Behaviour`), and Multi-Medium Academic Communication** through Yan Fu's classical triad — **信 (Faithfulness), 达 (Expressiveness), 雅 (Elegance)**:

| Pillar & v17 Law | Core Epistemic Question | Canonical Scientific Authorities | Primary Failure Modes Eliminated | v17 Toolkit Enforcement |
| :--- | :--- | :--- | :--- | :--- |
| **「信」 Faithfulness**<br/>*(Law 18 — Statistical, Projection & Mechanistic Honesty)* | *Does the visual geometry truthfully represent the underlying distribution, individual trajectories, manifold sensitivity, and causal mechanism without hiding variance or fabricating clusters?* | Weissgerber et al. (*PLOS Biol* 2015); Wattenberg et al. (*Distill* 2016); NeuroCogMap (*arXiv:2607.00397* Fig. 2/3) | Naked `Mean ± SE` dynamism bars hiding outliers/bimodality/small-$n$; bar charts masking reversed paired tasks; cherry-picked single-perplexity t-SNE plots interpreted for cluster size/distance; conflating behavioral output with internal mechanism | `plot_raincloud_or_dot_box`, `plot_paired_slopegraph`, `plot_embedding_manifold_grid`, multi-level phenomenon → probe → causal intervention panel separation |
| **「达」 Expressiveness**<br/>*(Law 19 — Mechanism-to-Geometry Mapping & Medium Adaptation)* | *Does spatial geometry directly encode mathematical/tensor transformations in `< 5 s`, and is the visual density adapted to the viewing medium (Print vs. Talk vs. Mobile)?* | ResNet, U-Net, Transformer, CLIP, Grad-CAM, NeurIPS'25 Oral MoE; Rougier et al. (*PLOS Comp Biol* 2014) | Generic uniform boxes for multi-scale CNNs/attentions/contrastive losses; radius-scaled bubbles inflating area quadratically; pasting dense `7.0 in` paper figures onto projector slides or `390 px` mobile promotion posts | Archetypes `U11–U15` (`add_math_op_node`, `add_skip_arc`, `add_tensor_volume_bar`, `add_contrastive_matrix_grid`, `add_moe_routing_fan`), `encode_bubble_area`, `get_medium_profile`, `audit_mobile_and_talk_readability` |
| **「雅」 Elegance**<br/>*(Law 20 — Perceptually Uniform, CVD/Grayscale-Safe Color & Multi-Panel Cohesion)* | *Are color gradients perceptually uniform (`ΔE ∝ Δdata`), readable under all forms of color-vision deficiency (CVD) and grayscale print, and harmonized with calm print typography?* | Crameri, Shephard & Heron (*Nature Comms* 2020); `s-ink.org`; *Nature* Figure Guide; v14–v16 Anti-Cartoon Print Laws | `jet`/`rainbow` false yellow/cyan cliffs; red-green ambiguity under Deuteranopia/Protanopia; non-monotonic grayscale luminance inversion; rasterized `imshow`/Gouraud colorbar artifacts; colliding multi-panel labels | `SCIENTIFIC_COLORMAPS` (`batlow`, `vik`, `roma`, `lipari`, `navia`, `okabe_ito`), `recommend_colormap`, `audit_colormap_cvd_and_luminance`, `0`-raster `pcolormesh` + `compose_hybrid_vector_figure` |

> **Hierarchy of Priorities (`信 > 达 > 雅`)**: Never sacrifice **信** (truthfulness of data/mechanism) for decorative symmetry, and never apply **雅** (color/aesthetic polish) to rescue an incomprehensible layout (**达**). A top-venue figure achieves all three simultaneously: *truthful evidence (`信`), isomorphic visual grammar adapted to the medium (`达`), and calm, universally accessible perceptual harmony (`雅`)*.

---

## 2. Quantitative Vector, Pixel & Typography Forensics Across the Benchmark Corpus

### 2.1 Direct PyMuPDF & Pixel Measurements (`N = 11` Benchmark Papers)

Every PDF and HTML source figure was downloaded to `/tmp/academic_drawio_ref_cache/raw/`, cropped to `220 DPI` inspection plates, and audited for vector primitives, embedded raster `/Image` XObjects, printed stroke weights (`pt`), printed font sizes (`pt`), aspect ratios, ink density, and dominant chromatic `#RRGGBB` swatches:

| Benchmark Figure | Venue / Year | Printed Slot (`W × H in`, `AR`) | PDF Vector Drawings / Raster `/Image` | Median Stroke (`pt`) | Printed Font Tiers (`pt`) | Ink Ratio | Measured Dominant Palette (`#RRGGBB`) & Craft Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **ResNet Fig. 2** *(Residual Block)* | CVPR 2016 | `3.19 × 1.40 in` (`2.28`, 1-col) | **`9 / 0`** *(100% vector)* | **`0.68 pt`** | `7.30 / 8.17 / 9.25` | `0.046` | `#020304` pure black ink on `#FFFFFF`; `0%` colored fill; crisp sharp rectangles + smooth cubic right skip arc into `⊕`. |
| **U-Net Fig. 1** *(Multi-Scale Arch)* | MICCAI 2015 | `5.10 × 3.82 in` (`1.33`, 2-col) | **`76 / 0`** *(100% vector)* | **`0.68 pt`** | `5.27 / 7.53 / 8.97` | `0.073` | `#719ECE` steel-blue feature slabs, `#FFFFFF` copied slabs, `#B2B2B2` skip arrows, 4 semantic operation arrow hues (`#00007F`, `#7F0000`, `#007F00`, `#007F7F`). |
| **Transformer Fig. 1** *(Macro Stack)* | NeurIPS 2017 | `3.65 × 4.72 in` (`0.77`, 1-col) | `0 / 1` *(raster PNG in PDF!)* | `~0.9 pt` *(px)* | `~7.5 / 8.5` *(px)* | `0.285` | Soft pastel semantic fills (peach attention, sky FFN, pale lime `Add & Norm`, blush embedding) inside `#F5F5F5` rounded `Nx` container. *v17 upgrades to `0`-raster vector!* |
| **Transformer Fig. 2** *(Attention Micro)* | NeurIPS 2017 | `5.78 × 2.89 in` (`2.00`, 2-col) | `0 / 2` *(raster PNG in PDF!)* | `~0.9 pt` *(px)* | `9.96` *(titles)* | `0.121` | `1 × 2` Macro-to-Micro pairing: `(left)` 5-op vertical tensor pipeline (`Q,K,V`); `(right)` `h`-stacked isometric parallel attention heads + curly brace `h`. |
| **CLIP Fig. 1** *(3-Stage Contrastive)* | ICML 2021 | `6.97 × 2.71 in` (`2.57`, 2-col) | **`131 / 5`** *(photos only)* | **`0.45 pt`** | `4.49* / 5.38 / 6.73 / 8.97` | `0.185` | `#4D4D4D` hairline strokes; `#D9E7FB` ice-blue diagonal `(I_i·T_i)`, `#D5E7D4` sage Image Encoder, `#E1D5E7` lavender Text Encoder; monospace prompt text. *(`4.49 pt` is subscript `1..N`)* |
| **Grad-CAM Fig. 1** *(Cat/Dog Grid)* | ICCV 2017 | `6.90 × 4.65 in` (`1.48`, 2-col) | Raster photo + heatmap grid | `—` | `~6.8` (`(a)–(l)`) | `0.487` | `2 × 6` controlled factorial grid: Row 1 = `'Cat'` target, Row 2 = `'Dog'` target on the **exact same input photo** across 6 attribution methods. *(Uses legacy `jet` — v17 upgrades to Crameri + explicit colorbar!)* |
| **Grad-CAM Fig. 2** *(Mechanism Flow)* | ICCV 2017 | `7.04 × 2.74 in` (`2.57`, 2-col) | `0 / 1` *(raster in PDF)* | `~0.8 pt` | `~6.5 / 8.0` | `0.168` | Dual-arrow encoding: black forward `Activations` (`→`) vs. blue backward `Gradients` (`←`) + right-hand curly-brace task modularity (`Image Classification (or) Captioning (or) VQA`). |
| **NeurIPS'25 Oral MoE Fig. 1** | NeurIPS 2025 | `5.88 × 2.26 in` (`2.60`, 2-col) | `25,226 / 17` *(shadow badges!)* | **`1.00 pt`** | `3.25–4.06` *(ticks!)* / `5.41–5.68` | `0.186` | `#800021` burgundy, `#567D99` steel blue, `#D59D49` ochre, `#466066` dark slate, `#D5E7D4`/`#FFE6CC` schematic circles. *Narrative triumph, but `3.25 pt` micro-ticks & `17` raster shadow overlays — fixed in v17!* |
| **NeuroCogMap Overview & Figs. 1, 2, 4** | arXiv Jul 2026 | `7.1 × 7.0–10.0 in` (`0.71–1.02`) | `10k–16k / 15–135` *(3D brains/shadows)* | `~0.6–0.8 pt` | `~6.0 / 7.2 / 8.5` | `0.191–0.286` | Calm 4-hue Nature palette: dusty rose `#B86888`, sage teal `#68A8A8`, warm ochre `#D8C888`, soft olive `#98B878`; bold lowercase `a–g` declarative titles. *v17 renders cortical parcels & RSA matrices in `100%` pure vector (`0` raster)!* |
| **Weissgerber Figs. 1–2** | PLOS Biol 2015 | `7.0 × 3.9–4.9 in` (`1.42–1.79`) | Pure monochrome vector | `~0.75 pt` | `~7.0 / 8.5 / 10.0` | `0.053–0.054` | Ultra-minimalist `#000000` ink (`ink_ratio = 5.3%`), zero gridlines, open top/right spines (`L`-axes), raw jittered dots & paired individual slope lines aligned on shared $y$-axis. |
| **Distill t-SNE Secs. 1–3** | Distill 2016 | `1 × 6` small multiples (`1.29` blk) | Live SVG / Canvas | `0.50 pt` frame | `~7.5 / 8.5` | `0.070–0.085` | `1` `Original` panel + vertical hairline divider + `5` `Perplexity: 2..100` square de-ticked `#E2E8F0` frames; royal blue vs. amber dots; explicit `Perplexity` & `Step: 5,000` metadata below every frame. |
| **Rougier Figs. 3 & 6** | PLOS CB 2014 | `7.0 × 3.45 in` (`2.03`) / `2.98` | Pure vector | `0.4 pt` vs `1.6 pt` | `~6.5 pt` vs `~11 pt` | `0.244` | Direct A/B proof of Journal (`250` thin curves, full ticks) vs. Oral Talk (`7` bold curves, dashed boundary, `2.2×` zoom inset, minimal `0/1` endpoints) + disc area vs. radius perceptual distortion. |
| **Crameri Figs. 1, 2, 5, 6** | Nat Comms 2020 | `7.2 × 4.1–7.0 in` (`0.98–1.77`) | Vector + test photos | `0.65 pt` | `4.5 / 6.0 / 7.0 / 8.0` | `0.098–0.471` | Side-by-side Earth/Apple/Marie-Curie distortion test (`jet` vs `batlow`), 4-column CVD + Greyscale strip matrix (`Deuteranopia`, `Protanopia`, `Tritanopia`, `Grey scale`), and deterministic colormap decision tree. |

### 2.2 Three Critical Forensics Discoveries That Shape v17 Engineering

1. **Hairline Stroke Universality Across Systems AND Classic AI (`0.45–0.68 pt`)**:
   ResNet Fig. 2 (`0.68 pt`), U-Net Fig. 1 (`0.68 pt`), and CLIP Fig. 1 (`0.45 pt`) exhibit the **exact same `0.45–0.68 pt` hairline vector stroke weight** as our `N = 30` accepted OSDI '25/'26 systems corpus (`median = 0.68 pt` in [anti-cartoon-aesthetic-calibration.md](./anti-cartoon-aesthetic-calibration.md)). Heavy `1.5–2.5 pt` colored outlines are universally absent across authentic landmark papers in *both* AI and Systems.
2. **Eliminating the "Composite Shrinkage & Raster Drop-Shadow Trap" (`NeurIPS'25 Oral MoE` & `NeuroCogMap` PDF Audit)**:
   Inspecting `moe_oral.pdf` and `neurocogmap.pdf` with PyMuPDF exposes a pervasive modern authoring bug: when authors paste Matplotlib figures into PowerPoint/Illustrator and add translucent drop-shadow callout badges or `ax.imshow()` / Gouraud colorbars, PDF export silently embeds `15–135` raster `/Image` XObjects and shrinks subplot tick labels down to an unreadable **`3.25–4.06 pt`**. Our v17 `composite_figure_toolkit.py` (`compose_hybrid_vector_figure`) + `exp_plot_toolkit.py` (`ax.pcolormesh(..., shading="flat")`) solves both flaws structurally: **100% pure-vector PDFs (`0` `/Image` XObjects)** with printed typography locked to **`>= 5.5–5.8 pt`** across all sub-panels.
3. **arXiv HTML Figure-Numbering Shift Forensics (`arXiv:2607.00397`)**:
   In LaTeX manuscripts that include an unnumbered front-matter Graphical Abstract (`\includegraphics{Figure_1.png}` without `\caption`), LaTeX's `figure` counter does not increment, whereas image filenames start at `Figure_1.png`. Consequently, in `https://arxiv.org/html/2607.00397v1`:
   - `Figure_1.png` (`993 × 1404 px`) = **Unnumbered Graphical Overview Framework (`a–g`)** (`达` full-paper visual roadmap);
   - `Figure_2.png` (`988 × 1053 px`) = **Paper Figure 1** (*NeuroCogMap reveals multi-level cognitive structure in LLMs*, `a1–d2`);
   - `Figure_3.png` (`977 × 1111 px`) = **Paper Figure 2** (*Hallucination representational pathology analysis*, `a–g` — `信` multi-level attribution, detection & causal intervention);
   - `Figure_4.png` (`991 × 512 px`) = **Paper Figure 3** (*Refusal-failure behavioural-control pathology*);
   - `Figure_5.png` (`992 × 971 px`) = **Paper Figure 4** (*Convergent functional organization in LLMs and human cortex*, `a–e` — `综合设计` cortical surfaces + raw-dot bars + parcel cards + RSA matrices);
   - `Figure_6.png` (`992 × 858 px`) = **Paper Figure 5** (*Cognitively grounded two-step task model discovery*).

### 2.3 Canonical Benchmark Reference Cache Manifest (`/tmp/academic_drawio_ref_cache/`)

All benchmark plates below are pre-rendered at high resolution for direct visual inspection via `read_file`:

| Archetype / Law Group | Cached Reference PNG Path (`/tmp/academic_drawio_ref_cache/...`) | Original Source & Exact Scope |
| :--- | :--- | :--- |
| **`U15` NeuroCogMap** | `/tmp/academic_drawio_ref_cache/neurocogmap_html_Figure_1.png` | `arXiv:2607.00397v1` Graphical Overview (`a–g` end-to-end cognitive mapping) |
| **`U15` NeuroCogMap** | `/tmp/academic_drawio_ref_cache/neurocogmap_html_Figure_2.png` | `arXiv:2607.00397v1` Paper Fig. 1 (`a–d` left schematic margin + right quantitative grid) |
| **`U15` + Law 18 `信`** | `/tmp/academic_drawio_ref_cache/neurocogmap_html_Figure_3.png` | `arXiv:2607.00397v1` Paper Fig. 2 (`a–g` hallucination circuit/parcel/capability/intervention) |
| **`U15` + Law 20 `雅`** | `/tmp/academic_drawio_ref_cache/neurocogmap_html_Figure_5.png` | `arXiv:2607.00397v1` Paper Fig. 4 (`a–e` human cortical alignment, raw-dot bars & RSA matrices) |
| **`U14` NeurIPS Oral MoE** | `/tmp/academic_drawio_ref_cache/moe_oral_fig1_main_clean.png` | `arXiv:2505.22323v5` HTML clean Fig. 1 (`L_v` routing diversification + `L_o` specialization) |
| **`U14` NeurIPS Oral MoE** | `/tmp/academic_drawio_ref_cache/moe_oral_2025_fig1_pdf_crop.png` | `arXiv:2505.22323` PDF p. 2 Fig. 1 + full structured `Left / Right` caption |
| **`U11` ResNet** | `/tmp/academic_drawio_ref_cache/resnet_2015_fig1_degradation.png` | `arXiv:1512.03385` p. 1 Fig. 1 (20-layer vs 56-layer train/test motivation plot) |
| **`U11` ResNet** | `/tmp/academic_drawio_ref_cache/resnet_2015_fig2_residual_block.png` | `arXiv:1512.03385` p. 2 Fig. 2 (canonical `F(x) + x` curved skip residual block) |
| **`U11` ResNet** | `/tmp/academic_drawio_ref_cache/resnet_2015_fig5_bottleneck_block.png` | `arXiv:1512.03385` p. 6 Fig. 5 (`3×3` standard vs `1×1 → 3×3 → 1×1` bottleneck comparison) |
| **`U12` U-Net** | `/tmp/academic_drawio_ref_cache/unet_2015_fig1_pdf_crop.png` | `arXiv:1505.04597` p. 2 Fig. 1 + caption (5-scale volume bars + copy-and-crop skips) |
| **`U12` U-Net** | `/tmp/academic_drawio_ref_cache/unet_fig1_architecture.png` | Freiburg official U-Net architecture PNG (`1555 × 1036`) |
| **`U11` Transformer** | `/tmp/academic_drawio_ref_cache/transformer_2017_fig1_architecture.png` | NeurIPS 2017 p. 3 Fig. 1 (Encoder–Decoder `Nx` macro stack with orthogonal skip arcs) |
| **`U11` Transformer** | `/tmp/academic_drawio_ref_cache/transformer_2017_fig2_attention.png` | NeurIPS 2017 p. 4 Fig. 2 (`Scaled Dot-Product` vs `h`-stacked `Multi-Head Attention`) |
| **`U13` CLIP** | `/tmp/academic_drawio_ref_cache/clip_2021_fig1_contrastive_zero_shot.png` | PMLR v139 `radford21a` p. 2 Fig. 1 (`(1)` $N\times N$ contrastive → `(2)` prompt → `(3)` zero-shot) |
| **`U14` Grad-CAM** | `/tmp/academic_drawio_ref_cache/gradcam_2017_fig1_cat_dog_grid.png` | `arXiv:1610.02391v3` p. 2 Fig. 1 (`2 × 6` fixed-input `'Cat'` vs `'Dog'` attribution grid) |
| **`U14` Grad-CAM** | `/tmp/academic_drawio_ref_cache/gradcam_2017_fig2_overview.png` | `arXiv:1610.02391v3` p. 4 Fig. 2 (Forward activations vs backward blue gradients schematic) |
| **Law 18 `信` Weissgerber** | `/tmp/academic_drawio_ref_cache/weissgerber_2015_fig1_bar_vs_scatter.png` | *PLOS Biol* 2015 Fig. 1 (`A` bar hides `B` Symmetric, `C` Outlier, `D` Bimodal, `E` Unequal $n$) |
| **Law 18 `信` Weissgerber** | `/tmp/academic_drawio_ref_cache/weissgerber_2015_fig2_paired_trajectories.png` | *PLOS Biol* 2015 Fig. 2 (Bar vs paired individual trajectory slopegraphs & difference dots) |
| **Law 18 `信` Distill t-SNE** | `/tmp/academic_drawio_ref_cache/distill_2016_tsne_sec1_perplexity.png` | *Distill* 2016 Sec. 1 (`Original` vs `Perplexity: 2, 5, 30, 50, 100` at `Step: 5,000`) |
| **Law 18 `信` Distill t-SNE** | `/tmp/academic_drawio_ref_cache/distill_2016_tsne_sec2_cluster_sizes.png` | *Distill* 2016 Sec. 2 (Density equalization: dense & sparse clusters appear identical in size) |
| **Law 18 `信` Distill t-SNE** | `/tmp/academic_drawio_ref_cache/distill_2016_tsne_sec3_cluster_distances.png` | *Distill* 2016 Sec. 3 (Global inter-cluster distances distort across perplexities & sample counts) |
| **Law 19 `达` Rougier** | `/tmp/academic_drawio_ref_cache/rougier_2014_fig3_paper_vs_talk.png` | *PLOS Comp Biol* 2014 Fig. 3 (Journal 250-trajectory detail vs Oral Talk 7-trajectory simplification) |
| **Law 19 `达` Rougier** | `/tmp/academic_drawio_ref_cache/rougier_2014_fig6_area_vs_radius.png` | *PLOS Comp Biol* 2014 Fig. 6 (Disc area vs disc radius distortion & full-range vs truncated bars) |
| **Law 20 `雅` Crameri** | `/tmp/academic_drawio_ref_cache/crameri_2020_fig1_perceptual_distortion.png` | *Nature Comms* 2020 Fig. 1 (`Original` grayscale vs `jet` distortion vs `batlow` fidelity) |
| **Law 20 `雅` Crameri** | `/tmp/academic_drawio_ref_cache/crameri_2020_fig2_cvd_and_grayscale.png` | *Nature Comms* 2020 Fig. 2 (`viridis/cividis/batlow` vs `jet` across 3 CVDs + Grey scale) |
| **Law 20 `雅` Crameri** | `/tmp/academic_drawio_ref_cache/crameri_2020_fig5_colormap_classes.png` | *Nature Comms* 2020 Fig. 5 (Sequential, Diverging, Multi-sequential, Cyclic × Continuous/Discrete/Cat) |
| **Law 20 `雅` Crameri** | `/tmp/academic_drawio_ref_cache/crameri_2020_fig6_decision_flowchart.png` | *Nature Comms* 2020 Fig. 6 (Deterministic dataset-to-colormap selection flowchart) |

---

## 3. Deep Visual Forensics of NeuroCogMap (`arXiv:2607.00397`) & Integrative Composites (`U15`)

NeuroCogMap (*NeuroCogMap Reveals Cognitive Organization of Large Language Models*, July 2026) represents the state-of-the-art **Nature-style integrative AI + cognitive neuroscience composite archetype (`U15`)**, uniting conceptual mechanism schematics, anatomical cortical maps, distribution-honest statistical evidence, causal interventions, and block-clustered similarity matrices inside one cohesive visual language.

### 3.1 Multi-Panel Grid Architecture & Left-Margin Conceptual Anchoring

Across NeuroCogMap's flagship plates (`Figure_1.png`, `Figure_2.png`, `Figure_3.png`, `Figure_5.png`), four structural composition patterns recur consistently:

1. **Conceptual-to-Empirical Reading Flow (Top-to-Bottom or Left-Margin-to-Right-Grid)**:
   - **Left-Margin Schematic Spine (`Figure_2.png` = Paper Fig. 1)**: A `20%`-width left column draws 4 minimalist vertical conceptual icons (`Functional Atlas` → `Cognitive Atlas` → `Capability-Parcel Mapping` → `Cognitive Hierarchy`, separated by thin `#CBD5E1` vertical rules from the `80%`-width quantitative panels `a1–a3`, `b1–b3`, `c1–c2`, `d1–d2`). Readers never lose track of *which abstraction level* each statistical row tests!
   - **Top Contrastive Pipeline Banner (`Figure_3.png` = Paper Fig. 2 `a`)**: A full-width (`100%`) conceptual schematic at the top (`a Multi-level NeuroCogMap Framework for Pathology Analysis`) defines the 4 levels (`Circuit-level` → `Parcel-level` → `Capability-level` → `Hierarchy-level`) with explicit vertical `↕ Δ Contrast` arrows between `Normative Responses` (teal dashed frame) and `Pathological Responses` (rose dashed frame), while rows `b–g` underneath deliver the empirical proof for each exact column!
2. **Nature Bold-Lowercase Declarative Panel Headers (`label_style="nature_lower"`)**:
   - Every major zone starts at top-left with **8.5–9.0 pt Bold Sans-Serif lowercase `a`, `b`, `c`, `d`**, followed immediately (`6 px` gap, zero parentheses, zero colon) by a **7.8–8.2 pt Regular Sans-Serif verb-led or noun-claim title**:
     - `a Multi-level NeuroCogMap Framework for Pathology Analysis`
     - `b Trace Circuit Level Hallucination Pathology`
     - `c Identify Hallucination-related Parcel Shifts`
     - `e Localize Hallucination in Cognitive Hierarchy`
     - `g Mitigate Hallucination by Parcel Intervention`
   - Sub-panels within a row use bold `a1`, `a2`, `a3` (`a1 Parcel Number Selection`, `a2 Cognitive Homogeneity of Parcels`).
   - Unlike single-mechanism systems figures (where `(a)`/`(b)` sit centered below twin contrast subfigures per INFORMS/ACM style), **4-to-7-panel Nature/NeurIPS hybrid composites (`U15`) use top-left bold lowercase `a–g` headers** so the reader's eye enters each panel through its claim before scanning the axes. `PanelSpec(..., label_style="nature_lower" | "informs_paren")` in `scripts/composite_figure_toolkit.py` supports both conventions natively.
3. **Calm 4-Hue Muted Nature Palette (`HSV Sat = 0.22–0.38`)**:
   - Pixel quantization across `Figure_2.png`, `Figure_3.png`, and `Figure_5.png` confirms zero neon colors. Four desaturated scientific hues carry consistent cross-figure semantics:
     - **Dusty Rose / Burgundy (`#B86888` / `#9E5A6D`, wash `#F8D8D8`)**: NeuroCogMap (Ours), target intervention, or `Application/Representation` focal highlight;
     - **Sage / Slate Teal (`#68A8A8` / `#5F9595`, wash `#DCECEB`)**: Normative/Truthful responses, Language baseline, within-layer similarity;
     - **Warm Sand / Ochre (`#D8C888` / `#E2CE94`, wash `#F6F0D8`)**: Hallucinated/Unrelated comparison group, partial match, `Abstraction` layer;
     - **Soft Olive Green (`#98B878` / `#8CB382`, wash `#E4EFE0`)**: Secondary embedding baseline (`Word2Vec` / `SomMot` / `DorsAttn` network).
   - In `scripts/drawio_toolkit.py`, `audit_academic_quality(..., figure_genre="cognitive_composite")` explicitly permits up to `<= 4` CVD-safe semantic lobe/hierarchy hues while maintaining strict zero-tolerance (`cartoon_score == 0`) on SaaS header bars, bubble pills, chromatic body text, and cute Unicode.
4. **Signature Visual Idioms inside NeuroCogMap (`Figure_1.png` & `Figure_5.png`)**:
   - **4-Tier Isometric Cognitive Hierarchy Stack (`Figure_1.png c` & `Figure_2.png d`)**: Four tilted diamond planes stacked vertically along a central dashed axis (`Perception Layer` bottom → `Representation Layer` → `Abstraction Layer` → `Application Layer` top), echoed in Category 11 icon `cognitive_hierarchy`.
   - **Cortical Hemisphere Parcel Alignment (`Figure_5.png a`)**: Left-hand horizontal bar chart (`WordRate` → `NeuroCogMap`, with `mean r` and right-aligned `BH-adjusted P < 0.001` column) paired directly beside `LH lateral` and `RH lateral` cortical surface parcel maps shaded on a symmetric zero-centered diverging scale (`[-0.60, 0.00, +0.60]`), replicated in 100% pure vector (`0` raster!) by `plot_cortical_or_functional_map(ax, region_scores, view="lateral"|"medial", cmap="batlow"|"vik")`.
   - **Concrete Human↔LLM Parcel Correspondence Cards (`Figure_5.png d`)**: `2 × 2` concrete case-study pairs (`7Networks_RH_DorsAttn_Post_3` ↔ `Rank = 1, Sim. = 0.734` ↔ `LLM_Parcel_147`) naming exact `Parcel Names` and 1-sentence functional `Description` — fulfilling Text–Figure Synchronization Law 2 (concrete worked examples over abstract `Parcel_i` placeholders!).
   - **Block-Bracketed Lower-Triangular RSA Matrices (`Figure_5.png e`)**: Paired `Human` (top) vs. `NeuroCogMap` (bottom) representational similarity heatmaps partitioned by anatomical region brackets (`ParOper`, `FrOperIns`, `PFCl`, `Med` / `Temp`, `Par`, `PFC`, `pCunPCC`) and linked vertically by `↕ r = 0.774, P = 3.1e-8`, supported directly by `plot_similarity_matrix(..., group_spans=..., cmap="vik")`.

---

## 4. Deep Visual Forensics of Classic AI 「达」 Archetypes & NeurIPS'25 Oral MoE (`U11–U14`)

Why did ResNet Fig. 2, U-Net Fig. 1, Transformer Fig. 1–2, CLIP Fig. 1, Grad-CAM Fig. 1–2, and NeurIPS 2025 Oral MoE Fig. 1 become canonical across thousands of citations? Because each invents an **isomorphic visual grammar (`达`)** where **spatial geometry directly encodes the mathematical operation** — never generic uniform boxes!

### 4.1 `U11` — Minimalist Residual / Attention Math Block & Macro-Micro Stack (*ResNet Fig. 2, Transformer Figs. 1–2*)

- **Visual Forensics of ResNet Fig. 2 (`resnet_2015_fig2_residual_block.png`)**:
  - **Radical Minimalism (`ink_ratio = 0.046`, `12` words total)**: Two sharp `#FFFFFF` rectangles (`weight layer`, `stroke = 0.68 pt #020304`, aspect ratio `~3.8 : 1`), vertical spine arrows (`x` → `weight layer` → `relu` → `weight layer` → `⊕` → `relu`), mathematical brace/expression `F(x)` on the left of the stacked layers and `F(x) + x` on the left of `⊕`.
  - **Skip-Arc Geometry**: Branches horizontally from the input `x` stem *above* the first weight layer, sweeps smoothly in a single cubic Bezier curve to the right (`offset ≈ 34–42 px` clear of the box right edge, labeled `x` above `identity` outside the arc), and enters the right port (`0°`) of the circular addition node `⊕` (`diameter ≈ 18–20 px`) cleanly at right angles to the main vertical spine.
- **Visual Forensics of Transformer Figs. 1–2 (`transformer_2017_fig1_architecture.png`, `fig2_attention.png`)**:
  - **Macro-vs-Micro Two-Figure Split**: Rather than cramming `MatMul → Scale → Mask → SoftMax → MatMul` inside the Encoder–Decoder tower, Fig. 1 (`3.65 × 4.72 in`, portrait `AR = 0.77`) shows the macro dataflow using rounded `#F5F5F5` `Nx` repeat frames (`F2` boundary frames with `Nx` outside left/right) and crisp **orthogonal rounded-elbow skip arcs** bypassing `Multi-Head Attention` and `Feed Forward` directly into thin `Add & Norm` bars; Fig. 2 (`5.78 × 2.89 in`, `1 × 2` landscape `AR = 2.00`) zooms into `(left) Scaled Dot-Product Attention` and `(right) Multi-Head Attention` (`h` offset 3-layer stacked parallel modules + right curly brace `h`).
- **v17 `DrawioBuilder` Rules (`add_math_op_node` + `add_skip_arc`)**:
  - Use `add_math_op_node(x, y, symbol="+"|"×"|"⊕"|"⊗", size=20)` centered strictly on the main tensor spine (`cx_op == cx_layer`).
  - Route `add_skip_arc(src_id, dst_id, side="right"|"left", offset=34, curved=True|False)` so the arc clears all intermediate boxes by **`>= 18 px`** (`>= 10 pt` printed) and never crosses text labels.

### 4.2 `U12` — Spatialized Multi-Scale Tensor Topology (*U-Net Fig. 1*)

- **Visual Forensics of U-Net Fig. 1 (`unet_2015_fig1_pdf_crop.png`)**:
  - **Zero Text Inside Boxes — Geometry *Is* Tensor Shape**: Not a single blue slab contains words inside its interior! Instead, across `5` resolution scales (`572² → 284² → 140² → 68² → 32²`):
    - **Slab Height (`h`) encodes spatial resolution (`H × W`)**: monotonically stepping down from `~125 pt` at `572 × 572` to `~16 pt` at `32 × 32` (`h` scales sub-linearly/logarithmically `h ≈ h_min + k · log2(H/32)` so `32²` remains clickable and legible while `572²` fits the canvas).
    - **Slab Width (`w`) encodes channel depth (`C`)**: thickening from `1.5 pt` (`1` ch) → `3.5 pt` (`64` ch) → `6 pt` (`128` ch) → `11 pt` (`256` ch) → `20 pt` (`512` ch) → `34 pt` (`1024` ch bottleneck).
    - **Dual Orthogonal Coordinate Annotations**: Channel count (`64`, `128`, `256`, `512`, `1024`) sits horizontally centered **on top** of each slab (`7.53 pt`); spatial resolution (`572 x 572` or `284²`) sits rotated **`90°` vertically along the lower-left edge** (`5.27–5.8 pt` — raise to `>= 5.8 pt` in v17!).
    - **Concatenation Visual Proof**: In the expansive (right) path, each up-sampled blue slab is abutted immediately on its left by a **sharp `#FFFFFF` white-filled, `#719ECE`-stroked half-slab** receiving the horizontal `#B2B2B2` `copy and crop` skip arrow — visually *proving* channel doubling (`512 + 512 = 1024 → 512`) without a single equation!
    - **Bottom-Right 5-Arrow Operation Legend**: Fits cleanly inside the natural triangular whitespace under the right expansive arm (`conv 3x3, ReLU`, `copy and crop`, `max pool 2x2`, `up-conv 2x2`, `conv 1x1`).
- **v17 `DrawioBuilder` Rule (`add_tensor_volume_bar`)**:
  - Use `add_tensor_volume_bar(x, y, w, h, depth_dx=5, depth_dy=-4, ch_label=..., res_label=...)` with logarithmic height/width scaling (`w ∈ [8, 44] px`, `h ∈ [24, 136] px`) and symmetric `y`-alignment between encoder level $l$ and decoder level $l$ so horizontal skip arrows stay `100%` dead-level (`Δy == 0`).

### 4.3 `U13` — Multi-Stage Pretrain-to-Zero-Shot & Contrastive Similarity Grid (*CLIP Fig. 1*)

- **Visual Forensics of CLIP Fig. 1 (`clip_2021_fig1_contrastive_zero_shot.png`)**:
  - **Asymmetric Two-Column `1 + 2` Story Layout (`6.97 × 2.71 in`, `AR = 2.57`)**:
    - **Left `52%` — `(1) Contrastive pre-training`**: Stacked concrete caption cards (`Pepper the aussie pup` in monospace `5.4 pt`) → lavender trapezoid `Text Encoder` (`#E1D5E7`, narrowing left-to-right to signify compression into embedding vector!) → top header row `[T_1 | T_2 | T_3 | ... | T_N]`; stacked input photos → sage trapezoid `Image Encoder` (`#D5E7D4`) → left column `[I_1 | I_2 | I_3 | ... | I_N]^T`; intersecting inside an **`N × N` (`5 × 5` symbolic with `...`) inner-product matrix** where the **main diagonal `(I_1·T_1, I_2·T_2, I_3·T_3, ⋱, I_N·T_N)` is shaded ice-blue `#D9E7FB`** and all off-diagonal negatives `(I_i·T_j, i≠j)` stay crisp white `#FFFFFF` (`0.45 pt #4D4D4D` gridlines).
    - **Right-Top `48%` — `(2) Create dataset classifier from label text`**: Concrete class list (`plane`, `car`, `dog`, `...`, `bird`) feeds into template box `A photo of a {object}.` → `Text Encoder` → `[T_1..T_N]` row.
    - **Right-Bottom `48%` — `(3) Use for zero-shot prediction`**: Single test photo → `Image Encoder` → `[I_1]` → **`1 × N` row vector `[I_1·T_1 | I_1·T_2 | I_1·T_3 (highlighted #D9E7FB!) | ... | I_1·T_N]`** → downward arrow to winning prediction `A photo of a dog.`.
  - **Why CLIP Fig. 1 Is a Masterpiece of `达`**: Reusing the *exact same* purple `[T_1..T_N]` row, green `[I_1]` cell, and blue `#D9E7FB` winning inner-product cell across `(1)`, `(2)`, and `(3)` lets a reader grasp zero-shot transfer as "slicing one row of the pre-training matrix" in `< 4 seconds`!
- **v17 `DrawioBuilder` Rule (`add_contrastive_matrix_grid`)**:
  - Always include an explicit `...` / `⋱` penultimate index slot (`1, 2, 3, ..., N`), highlight the positive diagonal with calm blue tint + slightly stronger border (`accent_stroke="#2B5B84"`), and bind prompt boxes to **concrete domain strings** (never generic `Class_1..Class_K`).

### 4.4 `U14` — Optimization-to-Visual-Evidence & Controlled Attribution Grid (*NeurIPS'25 Oral MoE Fig. 1, Grad-CAM Figs. 1–2*)

- **Visual Forensics of NeurIPS 2025 Oral MoE Fig. 1 (`moe_oral_fig1_main_clean.png`)**:
  - **Formula-Anchored Dual-Effect Architecture**: Top header places the two novel regularizers side-by-side (`Routing Diversification (L_v)` left `56%` | `Expert Specialization (L_o)` right `44%`), and directly underneath proves *what each equation physically does to weights, load balance, and token embeddings*:
    1. *Mechanism transition*: Untrained routing score matrix → `Training (Ours)` → post-training discriminative routing matrix, linked via dashed zoom rays to the sorted feature-dimension variance spectrum (`Discriminative Routing Variance`) and 500-step training trajectory bifurcation (`Ours` variance grows vs. `Baseline` collapses) + 64-expert token load variance drop (`Experts Load Variance Decrease`).
    2. *Conceptual-to-Empirical Manifold Pairing*: Small schematic dashed Venn circles (`Experts Before Train` overlapping → upward transition → `Experts After Train` mutually repelling) sit immediately beside the actual 2D t-SNE scatter of `Top 3 Experts Token Embedding Visualization` (`Expert 29`, `Expert 44`, `Expert 61`), contrasting the baseline `OVERLAP` dashed ellipse against the 3 cleanly separated expert arms!
  - **v17 Quality Upgrade Over the Original**: Replace raster drop-shadow callout pills and `3.25 pt` shrunken Matplotlib ticks with native vector `add_moe_routing_fan(...)` + `plot_embedding_manifold_grid(...)` composed via `compose_hybrid_vector_figure(...)` at `>= 5.8 pt` printed font size and `0` label/axis overlap.
- **Visual Forensics of Grad-CAM Figs. 1–2 (`gradcam_2017_fig1_cat_dog_grid.png`, `fig2_overview.png`)**:
  - **Strict Counterfactual Control (`Category × Method` Grid)**: Fig. 1 holds the **input image 100% invariant** (one photo containing *both* a bulldog on top and a tabby cat below) across a `2 × 6` grid (`Row 1 = 'Cat'`, `Row 2 = 'Dog'` × `Original | Guided Backprop | Grad-CAM | Guided Grad-CAM | Occlusion | ResNet Grad-CAM`). BecauseGuided Backprop (`b` vs `h`) looks nearly identical across rows while Grad-CAM (`c` vs `i`) flips cleanly from cat to dog, class-discriminativeness is proven visually without needing summary numbers!
  - **Colorbar & Perceptual Upgrade (`雅` Fix)**: Legacy 2017 Grad-CAM overlays uncalibrated `jet` without a scale bar (`"Note that in (d, f, i, l), red regions corresponds to high score... while in (e, k), blue corresponds to evidence"` — forcing readers to parse prose to reverse color polarity!). In v17, always pair attribution heatmaps with an explicit `add_colorbar_legend(..., cmap_name="batlow"|"lajolla"|"vik", low_label="0.0", high_label="1.0")` and uniform Crameri sequential/diverging colormaps.

### 4.5 Prose-to-Figure Decision Matrix Extension (`U11–U15`)

| # | If Your Main-Body Prose Explains... *(Prose Trigger)* | Draw This Visual Archetype | Exact v17 Primitives (`drawio_toolkit` / `exp_plot_toolkit` / `composite_figure_toolkit`) | Canonical Paper Precedents & v17 Showcases |
| :-: | :--- | :--- | :--- | :--- |
| **U11** | **Residual shortcut equations (`y = F(x) + x`), gating/attention math (`softmax(QK^T/√d)V`), or a repeated `N×` neural block paired with its internal operator graph** | **Minimalist Residual / Attention Math Block & Macro-Micro Stack** | `add_math_op_node`, `add_skip_arc(curved=True\|False)`, `add_boundary_frame` (`N×`), `add_stacked_module`, `add_curly_brace` | `ResNet Figs. 2 & 5`, `Transformer Figs. 1–2`, [`v17_classic_ai_and_moe_da (a)`](../examples/v17_classic_ai_and_moe_da.png) |
| **U12** | **Encoder–decoder spatial downsampling/upsampling, pyramid feature hierarchies, or channel concatenation where tensor `[C, H, W]` evolves stage-by-stage** | **Spatialized Multi-Scale Tensor Volume Topology** | `add_tensor_volume_bar` (`h ∝ log(H×W)`, `w ∝ log(C)`), level-aligned skip `add_edge`, semantic arrow `add_legend` | `U-Net Fig. 1`, `FPN Fig. 1`, [`v17_classic_ai_and_moe_da (b)`](../examples/v17_classic_ai_and_moe_da.png) |
| **U13** | **Contrastive `(I_i · T_j)` pre-training, cross-modal alignment, prompt-template synthesis, and downstream zero-shot / few-shot transfer** | **Numbered `(1)–(3)` Multi-Stage Pretrain-to-Zero-Shot & Contrastive Grid** | `add_contrastive_matrix_grid` (highlighted diagonal `I_i·T_i`), trapezoid encoders, concrete monospace prompt boxes | `CLIP Fig. 1`, `ALIGN / SigLIP overviews`, [`v17_classic_ai_and_moe_da (c)`](../examples/v17_classic_ai_and_moe_da.png) |
| **U14** | **How a training loss / router regularizer shapes expert load & latent clusters, OR counterfactual feature attribution across classes & methods** | **Optimization-to-Visual-Evidence & Controlled Attribution Grid** | `add_moe_routing_fan`, `add_colorbar_legend`, `plot_embedding_manifold_grid`, `compose_hybrid_vector_figure` | `NeurIPS'25 Oral MoE Fig. 1`, `Grad-CAM Figs. 1–2`, [`v17_classic_ai_and_moe_da (d)`](../examples/v17_classic_ai_and_moe_da.png) |
| **U15** | **Multi-level mechanistic interpretability, brain/cognitive alignment, pathology attribution → detection → causal intervention, and RSA matrices** | **Integrative Multi-Panel Hybrid Scientific Composite (`a–d` / `a–g`)** | `PanelSpec(label_style="nature_lower")`, `compose_hybrid_vector_figure`, `plot_cortical_or_functional_map`, `plot_similarity_matrix`, `plot_paired_slopegraph`, `plot_raincloud_or_dot_box` | `NeuroCogMap Overview & Figs. 1, 2, 4`, [`v17_neurocogmap_cognitive_composite`](../examples/v17_neurocogmap_cognitive_composite.png) |

---

## 5. Methodological Pillar I — 「信」 Faithfulness (Law 18: Statistical, Projection & Mechanistic Honesty)

### 5.1 Weissgerber et al. (*PLOS Biology* 2015): Unmasking Distributions Behind Bar & Line Graphs

Visual forensics of **Weissgerber et al. Fig. 1 (`weissgerber_2015_fig1_bar_vs_scatter.png`)** and **Fig. 2 (`weissgerber_2015_fig2_paired_trajectories.png`)** establish two non-negotiable statistical honesty rules for continuous and multi-task AI/scientific measurements:

1. **The Bar-Chart Equivalence Paradox (Weissgerber Fig. 1 `A–E`)**:
   - Panel `A` shows a standard `Mean ± SE` two-group bar chart (`Black ≈ 12.4 ± 1.2`, `White ≈ 16.6 ± 1.3`). Panels `B–E` plot **four radically different raw datasets that produce the EXACT SAME bar heights and error bars in Panel `A`**:
     - `B Symmetric` ($n_1=8, n_2=8$ unimodal shift: Welch $t$-test $p = 0.035$, Wilcoxon $p = 0.054$);
     - `C Outlier` (no true group shift — a single extreme outlier at $y = 25.0$ inflates the white mean: $t$-test $p = 0.050$, Wilcoxon $p = 0.073$);
     - `D Bimodal` (two distinct subpopulations split across upper and lower clusters: $t$-test $p = 0.026$, Wilcoxon **$p = 0.128$ non-significant!**);
     - `E Unequal n` ($n_1 = 12$ vs. $n_2 = 4$ underpowered group: equal-var $t$-test $p = 0.063$, unequal-var $p = 0.035$, Wilcoxon $p = 0.103$).
   - **Hard Rule (Law 18a — Continuous Sample Unmasking)**: Never use naked `Mean ± SE` bars for continuous distributions across seeds, prompts, subjects, parcels, or layers! Reserve bars strictly for **true counts, proportions, or bounded budgets anchored at zero** (e.g., latency breakdown or token count). For continuous distributions:
     - Small/medium sample sizes ($n \le 30$, e.g., $5$ seeds, $7$ cortical networks, $12$ tasks): **always overlay raw jittered sample dots** (`show_dots=True` in `plot_raincloud_or_dot_box`, matching NeuroCogMap Fig. 4b!).
     - Moderate/large sample sizes ($n > 20$, e.g., parcel correlations or token activations): use **Raincloud (`half-violin + IQR box + raw jittered dots`)** via `plot_raincloud_or_dot_box(...)` and explicitly report $n$ and the exact statistical test.
2. **The Paired-Trajectory Masking Trap (Weissgerber Fig. 2 `A–D`)**:
   - Panel `A` shows paired `Before vs. After` (`Baseline vs. Ours`) bars (`5.6 ± 1.0` vs. `8.6 ± 1.2`). Panels `B–D` reveal three mutually incompatible within-subject/within-task realities yielding that exact bar pair:
     - `B Consistent Improvement` (all `7/7` trajectories slope upward cleanly, paired $\Delta \approx +3.1 \in [+2.1, +3.9]$);
     - `C Skewed / Mixed Reversal` (`3/7` tasks actually **degrade**, while `2` huge jumps `+10..+12` drag the mean upward — median $\Delta \approx +0.4$!);
     - `D Bimodal Responder Split` (`4/7` responder tasks jump `+5.5`, while `3/7` non-responder tasks stay flat at $\Delta \approx 0.0$).
   - **Hard Rule (Law 18b — Paired Slopegraph Rule)**: Whenever comparing `Baseline vs. Ours` (or `Pre vs. Post Intervention`) across the **same** $K$ benchmarks, layers, subjects, or prompts ($3 \le K \le 25$), plot a **Paired Slopegraph (`plot_paired_slopegraph`)** connecting each entity `(before_k, after_k)` and color/style lines by direction consistency (`improved` vs. `regressed/flat`), optionally accompanied by paired difference $\Delta_k$ summary markers!

### 5.2 Wattenberg, Viégas & Johnson (*Distill* 2016): Honest Embedding & Manifold Visualization

Visual forensics of **Distill `misread-tsne` Sections 1–6 (`distill_2016_tsne_sec1..sec3.png`)** expose five pervasive misinterpretations of 2D non-linear projections (`t-SNE`, `UMAP`) in AI papers:

| Distill Section & Phenomenon | Observed Visual Distortion in Cached Plate | Mandatory v17 Honesty Rule (`plot_embedding_manifold_grid`) |
| :--- | :--- | :--- |
| **1. Perplexity Sensitivity** (`sec1_perplexity.png`) | Two clean Gaussian clusters (`Original`) shatter into micro-fragments at `Perplexity: 2`, form curved ribbons at `Perplexity: 5`, separate cleanly at `30` & `50`, and **merge into one mixed ball at `Perplexity: 100`** ($N = 100 \implies \text{perp} \ge N$ failure!). | **Never publish an unannotated single-hyperparameter t-SNE/UMAP to claim structure discovery.** Either display a **multi-perplexity diagnostic row** (e.g., `perp = 5, 30, 100`) OR stamp exact `(perplexity, steps, N)` metadata (`metric_badges`) inside the frame. |
| **2. Cluster Size Illusion** (`sec2_cluster_sizes.png`) | `Original` has one wide sparse cluster ($\sigma = 10$) and one tiny pinpoint cluster ($\sigma = 1$). Across **all** `Perplexity: 2..100`, t-SNE equalizes regional density so **both clusters appear identical in bounding-box diameter**! | **Never infer intrinsic variance or cluster dispersion from 2D t-SNE/UMAP blob area.** Report high-dimensional intra-cluster cosine/Euclidean variance quantitatively (as NeuroCogMap Fig. 1 `a2` does: `Mean (intra) = 0.638 vs Mean (inter) = 0.433, P < 0.0001`). |
| **3. Inter-Cluster Distance Illusion** (`sec3_cluster_distances.png`) | `Original` places Blue & Orange adjacent ($d = 10$) and Green far away ($d = 50$). At `Perplexity: 2, 5, 30` (and across all perplexities when $N = 200$/cluster!), all 3 clusters sit at the vertices of an **equilateral triangle**! | **Never measure 2D screen distance between t-SNE islands as semantic distance.** Pair embedding plots with an honest high-dimensional similarity matrix (`plot_similarity_matrix`) or quantitative separation badge (e.g., silhouette / linear probe AUROC). |
| **4–6. Early-Stopping Pinch, Noise Pareidolia & Topology** (`top_p4, p7, p9`) | Stopping at `Step: 10–120` creates fake 1D streaks; uniform 50D noise at `perp = 2–5` forms convincing fake "clusters"; concentric 50D spheres appear at multiple perplexities needed for containment. | Ensure convergence (`steps >= 1000`), use **de-ticked square light-gray frames (`#CBD5E1`, `0.6 pt`)** so readers do not read arbitrary t-SNE coordinates as physical units, and use smooth **KDE iso-density contours (`add_kde_contours=True`)** instead of hand-drawn arbitrary ovals. |

### 5.3 Epistemic Triangulation Rule (*NeuroCogMap Fig. 2 `Figure_3.png`*)

In AI interpretability, safety, and systems diagnosis, **Law 18c** forbids conflating correlation with mechanism:
- Separate **(1) Behavioral Phenomenon** (output error / hallucination rate) from **(2) Internal Representational Probe** (circuit/parcel activation shift with `95% CI` around `0`) and **(3) Causal Intervention** (clamping/steering parcel activations and measuring paired accuracy recovery `Standard` vs `Intervention`). Aligning these three epistemic stages across panels `(a) → (b/c) → (d)` turns a figure from an illustration into a **complete scientific argument**.

---

## 6. Methodological Pillar II — 「达」 Expressiveness (Law 19: Perceptual Honesty & Medium-Adaptive Redesign)

### 6.1 Perceptual Size & Axis Encoding (*Rougier et al. PLOS Comp Biol 2014, Fig. 6*)

Visual forensics of **Rougier Fig. 6 (`rougier_2014_fig6_area_vs_radius.png`)** demonstrate two classic perceptual distortions that mislead readers within `< 1 second`:
1. **Disc Area vs. Disc Radius (`encode_bubble_area`)**:
   - Encoding scalar values `[1.0, 0.8, 0.6, 0.4]` via **disc radius** (bottom-left red discs in Rougier Fig. 6) scales visual ink area by $r^2 \propto [1.00, 0.64, 0.36, 0.16]$ — making a `0.4×` value look **`6.25×` smaller** (`16%` area instead of `40%`)!
   - **Hard Rule (Law 19a)**: Always map scalar magnitude linearly to **marker area** ($A \propto v$, so radius $r \propto \sqrt{v}$). In Matplotlib `ax.scatter(..., s=areas)`, `s` is already in `points²` (area), so pass `encode_bubble_area(values, min_area=24.0, max_area=300.0)` directly — **never** square `values` before passing to `s`!
2. **Bar Baseline Honesty**:
   - Truncating a bar chart's y-axis to a narrow `[0.92, 1.00]` window (bottom-right red bars in Rougier Fig. 6) makes a `3%` fluctuation look like a `4×` cliff! When small differences around a non-zero baseline matter (e.g., `0.815` vs `0.861` AUROC/accuracy), either anchor bars at `0` with explicit value labels, OR switch to a **dot-and-CI forest plot / paired slopegraph** where non-zero axis limits are perceptually honest!

### 6.2 Medium-Adaptive Redesign: Paper vs. Oral Talk vs. Poster vs. Mobile Promotion (*Rougier Fig. 3 + WeChat/Social Mobile Legibility*)

Visual forensics of **Rougier Fig. 3 (`rougier_2014_fig3_paper_vs_talk.png`)** capture the exact transformation required when moving a result from a **printed journal page** (where a reader scrutinizes detail at `30 cm` for `60–120 seconds`) to an **oral talk slide** (viewed at `8–20 meters` for `15 seconds`) or a **mobile research promotion post** (WeChat Official Account / X / Bluesky viewed on a **`390 CSS px`-wide smartphone screen** without pinch-zooming!):

| Design Parameter | **Journal Print (`medium="paper"`)** *(Rougier Fig. 3 Left)* | **Oral Talk Slide (`medium="talk"`)** *(Rougier Fig. 3 Right)* | **Conference Poster (`medium="poster"`)** | **Mobile Tweet / WeChat (`medium="social_mobile"`)** |
| :--- | :---: | :---: | :---: | :---: |
| **Viewing Context & Dwell Time** | `30 cm` print/PDF · `60–120 s` | `8–20 m` projector · `10–20 s` | `1.2–2.0 m` walk-by · `20–30 s` | `390 px` phone feed · **`3–8 s` thumb scroll** |
| **Trajectory / Data Density** | Full ensemble (`250` fine `0.4 pt` curves + dense scatter inset) | **Progressive abstraction** (`7` representative `1.6 pt` curves + `1` dashed separatrix + `45%`-w cream zoom inset) | Moderate (`1–2` focal series bolded, background context muted) | **Single headline comparison** (`<= 3–4` series, `<= 2` stacked or `1×2` panels max) |
| **Minimum Printed / Effective Font** | **`>= 5.8 pt`** (`Tier 1–4: 7.8 / 7.0 / 6.3 / 5.8 pt`) | **`>= 14–18 pt`** (`1.55×` relative to normalized canvas; minimal `0` and `1` axis endpoints only!) | **`>= 11–14 pt`** (`1.30×` relative to normalized canvas) | **`>= 9.0 pt`** at `5.5 in` virtual width (**`>= 11–13 px`** when downscaled to `390 px` phone screen!) |
| **Stroke & Spine Weight** | `0.65–0.85 pt` boxes, `0.95 pt` edges, `0.6 pt` axes | **`1.4–2.0 pt`** curves/edges (`1.45×`), `1.1 pt` spines | **`1.2–1.6 pt`** (`1.25×`) | **`1.3–1.8 pt`** (`1.35×` — hairlines `< 0.6 pt` vanish on mobile subpixel downsampling!) |
| **Max Words per Panel / Slide** | `55–120` words (`<= 180` cap) | **`<= 25–35` words** (`0` multi-line footnotes; direct curve callouts) | `<= 60` words | **`<= 30–40` words** + bold 1-line takeaway title |
| **Multi-Panel Strategy** | Unified `a–d` / `a–g` composite (`7.0–7.1 in` 2-col) | **Decompose `a–d` into `3–4` sequential slides** (or dim `3` panels to `20%` opacity while spotlighting `1`!) | `2 × 2` modular cards with bold numbered takeaways | **Vertical `1-column` card stack (`AR ≈ 0.8–1.1`)** — NEVER wide `AR = 2.8` horizontal strips that shrink to a `138 px`-tall ribbon on phones! |

**Automated Enforcement in v17**:
- `get_medium_profile(medium)` (`scripts/palette_themes.py`) and `apply_medium_style(fig, axes, medium)` (`scripts/exp_plot_toolkit.py`) scale Matplotlib fonts, line widths, marker areas, tick density, and spine weights deterministically.
- `recommend_typography(canvas_w, slot, medium)` (`scripts/drawio_toolkit.py`) boosts Draw.io `header_px / title_px / body_px / micro_floor_px` for `"talk"`, `"poster"`, and `"social_mobile"`.
- `audit_mobile_and_talk_readability(path, medium)` (`scripts/composite_figure_toolkit.py`) downsamples rendered figures to mobile (`390 px` wide) and projector viewpoints to verify contrast, effective stroke survival, and text legibility before publication.

---

## 7. Methodological Pillar III — 「雅」 Elegance (Law 20: Perceptually Uniform, CVD-Safe & Grayscale-Verified Scientific Color)

### 7.1 Why `jet` / Rainbow Is Scientifically Dishonest (*Crameri et al. Nature Comms 2020, Figs. 1–3*)

Visual forensics of **Crameri Fig. 1 (`crameri_2020_fig1_perceptual_distortion.png`)** and **Fig. 2 (`crameri_2020_fig2_cvd_and_grayscale.png`)** prove that rainbow/`jet` colormaps violate *both* `信` (data truthfulness) and `雅` (universal accessibility):
1. **Perceptual Distortion & False Boundaries (Fig. 1 `a–c`)**: When applied to known ground-truth luminance images (Earth from space, an apple, and Henri Manuel's 1920 portrait of Marie Skłodowska-Curie), `jet` (`b`) fabricates sharp artificial contours around the narrow high-luminance yellow (`t ≈ 0.65`) and cyan (`t ≈ 0.35`) bands while crushing subtle variations inside wide dark-blue/red plateaus (`> 7.8%` CIE $\Delta E_{00}$ perceptual slope error). By contrast, **`batlow` (`c`)** preserves every true anatomical and geographic gradient seamlessly because its incremental perceptual lightness/color step $\Delta E$ is constant across $[0, 1]$.
2. **Total Failure Under CVD & Grayscale Print (Fig. 2)**: Across the 4-column accessibility test (`Deuteranopia` ~6% of males, `Protanopia`, `Tritanopia`, and `Grey scale` black-and-white print), `viridis`, `cividis`, `kry`, `thermal`, and **`batlow` pass `4/4` (`✓`)** with smooth monotonic dark-to-light progression. **`jet` fails `4/4` (`✗`)**: red and green collapse into indistinguishable muddy olive/brown bands under Deuteranopia/Protanopia, and grayscale luminance inverts non-monotonically (`dark → bright white center → dark`!), making high values indistinguishable from low values!

### 7.2 Deterministic Scientific Colormap Selection Tree (*Crameri Fig. 6 + `s-ink.org` → `recommend_colormap`*)

Visual forensics of **Crameri Fig. 5 (`crameri_2020_fig5_colormap_classes.png`)** and **Fig. 6 (`crameri_2020_fig6_decision_flowchart.png`)** encode the exact decision logic implemented in `recommend_colormap(...)` (`scripts/palette_themes.py`):

```
Given dataset
 ├── 1. Ordered data?
 │    ├── NO (Unordered classes / groups / methods, n <= 8)
 │    │    └── CLASS = Categorical ──► "okabe_ito" (high-distinctness) or "brewer_qual_calm" (muted print)
 │    │        *(Note from Crameri Fig. 5: NEVER slice diverging/cyclic maps into categorical swatches!
 │    │          Only categorical palettes or discrete sequential samples `batlowS` preserve class neutrality.)*
 │    └── YES (Ordered continuous or discrete ordinal metric)
 │         ├── 2. Has meaningful central / zero pivot (e.g., Δ activation, r ∈ [-0.6, +0.6], bias)?
 │         │    ├── YES ──► CLASS = Diverging (strict neutral pivot at t = 0.50!)
 │         │    │    ├── Light paper background (standard print) ──► Light-center diverging:
 │         │    │    │    "vik" (deep teal-blue ↔ warm ivory ↔ ochre-bronze) or
 │         │    │    │    "roma" (chestnut-umber ↔ pale cream ↔ steel blue) or "broc"
 │         │    │    └── Dark background (dark-mode talk/UI) ──► Dark-center diverging: "berlin"
 │         │    └── NO
 │         │         ├── 3. Periodic / circular quantity (phase θ ∈ [0, 2π), orientation)?
 │         │         │    └── YES ──► CLASS = Cyclic (wrap-around endpoints match) ──► "romao"
 │         │         └── NO ──► CLASS = Sequential (strict monotonic CIE L* dark → light or light → dark)
 │         │              ├── General multi-hue scientific heatmap / cortical map ──► "batlow" ("Scientific rainbow")
 │         │              ├── Warm attribution / saliency / density overlay ──► "lipari" or "lajolla"
 │         │              └── Cool calm ocean-slate / matrix magnitude ──► "navia" or "oslo"
 └── 4. Missing / NaN / background mask values present?
      └── Reserve pure background white `#FFFFFF` or neutral hatch `#E2E8F0` OUTSIDE the active colormap range!
```

### 7.3 Quantitative CVD, CIE $L^*$ Luminance & `0`-Raster Vector Verification Rules

Every v17 figure using continuous or categorical color must pass three automated checks:
1. **CIE $L^*$ Luminance Profile (`audit_colormap_cvd_and_luminance`)**:
   - **Sequential maps (`batlow`, `lipari`, `navia`, `lajolla`, `oslo`)**: $L^*(t)$ across $t \in [0, 1]$ must be **strictly monotonic** ($\min \Delta L^* \ge -0.5$, total span $|L^*(1) - L^*(0)| \ge 45$), guaranteeing 100% lossless black-and-white printing.
   - **Diverging maps (`vik`, `roma`, `broc`, `berlin`)**: $L^*(t)$ must form a **symmetric V- or $\Lambda$-profile** peaking (for light paper background) or troughing cleanly at $t = 0.50$ ($|L^*(0) - L^*(1)| \le 12$), so equal magnitudes $+\Delta$ and $-\Delta$ carry equal perceptual salience!
2. **3-CVD Distinguishability (`simulate_cvd_hex`)**:
   - Under Machado sRGB $\to$ Linear RGB $\to$ LMS simulation for **Deuteranopia, Protanopia, and Tritanopia**, categorical series palettes and diverging positive-vs-negative wings (`t = 0.15` vs `t = 0.85`) must maintain perceptual separation **`min_cvd_delta >= 14.0`** (CIE76/$\Delta E$ in Lab space) — preventing red- vs-green wing collapse.
3. **`100%` Pure-Vector Heatmap & Colorbar Rendering (`0` Raster `/Image` XObjects)**:
   - In Matplotlib (`>= 3.8`), `ax.imshow(...)` and default `fig.colorbar(...)` (`cb.solids` Gouraud mesh) emit embedded raster `/Subtype /Image` streams in PDF and `<image xlink:href="data:image/png;base64,...">` in SVG!
   - Always render matrices via **`ax.pcolormesh(..., shading="flat", edgecolors="face")` (or crisp vector `Rectangle` cells)** and render colorbars via stepped `pcolormesh(..., shading="flat")` patches (or Draw.io `add_colorbar_legend(...)` sampling `sample_scientific_cmap(name, t)`), ensuring PyMuPDF verifies **`len(page.get_images()) == 0`** on every exported PDF!

---

## 8. Multi-Panel Composition & Caption Architecture (*Nature* Figure Guide vs. Top-AI / Systems Venues)

When assembling multi-panel figures (`U11–U15`), match panel labeling, gutter spacing, and caption anatomy to the target venue family:

| Convention Dimension | ***Nature* / *Nature Comms* / Cognitive-AI Style (`U15`)** | **NeurIPS / ICML / CVPR / OSDI / SIGMOD Style (`U1–U14`)** |
| :--- | :--- | :--- |
| **Panel Badge Format & Placement** | **`a`, `b`, `c`, `d`** — **8–9 pt Bold lowercase sans-serif** at **top-left outside** each panel's data frame (`label_style="nature_lower"`), optionally followed on the same baseline by a concise regular-weight panel title (`a Prediction of human cortical responses`). | **`(a) ...`, `(b) ...`, `(c) ...`** — **6.8–7.2 pt Bold `(a)` + Regular subcaption** centered **strictly below** each subfigure sharing a common horizontal baseline (`label_style="informs_paren"` or Draw.io `add_subcaption`). |
| **Double-Column Width & Gutters** | `180–183 mm` (`7.08–7.20 in`); inter-panel whitespace corridors `0.16–0.24 in` (`12–18 pt`), optional hairline `#E2E8F0` `0.5 pt` zone dividers (`divider_rules`). | `175–178 mm` (`6.88–7.00 in`, `504 pt` US Letter / `485 pt` ACM); `16–24 px` (`9–14 pt`) open gutters between subpanels. |
| **Typography Family & Printed Floor** | Clean sans-serif (`Helvetica` / `Arial`), title `8.0 pt`, axis labels `6.5–7.0 pt`, ticks/annotations **`>= 5.5–6.0 pt`** (never `< 5.0 pt`!). | Clean sans-serif (`Helvetica` / `Arial`) + monospace (`Menlo` / `Courier`) for prompts/code/indices; 4-tier hierarchy **`7.8 / 7.0 / 6.3 / 5.8 pt`**. |
| **Caption Structure** | **4-Part Nature Anatomy**: **(1)** Bold 1-sentence declarative headline (`Fig. 4 | NeuroCogMap reveals convergent functional organization in LLMs and human cortex.`); **(2)** Panel-by-panel **`a, ... b, ... c, ...`** visual & methodological decoding; **(3)** Exact sample size $n$, error-bar definition (`mean ± s.e.m.` or `95% CI`), and test/multiple-comparison correction (`two-sided Wilcoxon`, `BH-adjusted P`); **(4)** Color/symbol key if not inline. | **3-Part Self-Contained Mechanism/Evidence Anatomy** (see [prose-to-figure-playbook.md](./prose-to-figure-playbook.md) Law 4): **(1)** Scope/Claim + `(§N)` anchor (`Figure 1: Two core effects of our method.`); **(2)** Directional/panel visual key (`Left — Routing Diversification... Right — Expert Specialization...`); **(3)** One-sentence structural takeaway verdict. |

### Pre-Publication 「信 · 达 · 雅」 Final Audit Checklist (`10/10` Required)

1. **`[信]` Continuous Distribution Honesty**: Zero naked `Mean ± SE` bars on continuous multi-seed / multi-parcel / multi-subject metrics — raw dots (`n <= 30`) or raincloud/box-dot overlays (`plot_raincloud_or_dot_box`) + explicit $n$ shown?
2. **`[信]` Paired Comparison Honesty**: Paired `Baseline vs. Ours` across shared tasks/layers/subjects plotted as a `plot_paired_slopegraph` (or overlaid individual paired lines) rather than decoupled group bars?
3. **`[信]` Embedding Projection Honesty**: Every 2D `t-SNE`/`UMAP` panel uses a de-ticked square frame, declares hyperparameters (`perp`, `steps`) or shows multi-perplexity stability (`plot_embedding_manifold_grid`), and never claims cluster size/distance from 2D blob area alone?
4. **`[信]` Epistemic Separation**: Behavioral outputs, internal representation probes, and causal interventions separated into clearly labeled stages/sub-panels?
5. **`[达]` Isomorphic Mechanism Grammar (`U1–U15`)**: Tensor shapes (`U12`), residual skips & math ops (`U11`), contrastive matrices (`U13`), or routing specialization (`U14`) encoded directly in spatial geometry rather than generic uniform text boxes?
6. **`[达]` Area-Proportional Size & Honest Baselines**: Bubble markers scaled by **area** (`encode_bubble_area`), and all bar charts anchored at `0`?
7. **`[达]` Medium-Specific Adaptation**: Exported profile matched to viewing medium (`get_medium_profile("paper"|"talk"|"poster"|"social_mobile")`), passing `audit_mobile_and_talk_readability` for slides/mobile posts?
8. **`[雅]` Crameri Perceptual & CVD/Grayscale Pass**: Zero `jet`/rainbow colormaps; colormap selected via `recommend_colormap(...)` and passing `audit_colormap_cvd_and_luminance(...)` (`passed == True`) across CIE $L^*$ monotonicity and Deuteranopia/Protanopia/Tritanopia?
9. **`[雅]` Authentic Academic-Print Craft**: Hairline `0.60–0.95 px` achromatic `#1F2937` strokes, `>= 5.5–5.8 pt` printed font floor, `0` SaaS header bars, `0` colliding labels/colorbars, `audit_academic_quality` `cartoon_score == 0`?
10. **`[雅]` `100%` Pure-Vector Export Contract**: PyMuPDF (`fitz`) confirms **`0` raster `/Image` XObjects** across all standalone and `compose_hybrid_vector_figure` multi-panel `.pdf` outputs?
