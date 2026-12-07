# Reusable Prompt Templates for Academic Figures, AI/Cognitive Composites & Experimental Plots (v17 — 「信 · 达 · 雅」 Unified AI, Cognitive/Neuroscience & Systems Publication Figure Suite)

Copy and adapt these bilingual (`中文` / `English`) prompts when instructing an agent (single-agent or `/swarm`) to start from **Prose-to-Figure Archetype Selection (`U1–U15`) + Target Medium (`paper` / `talk` / `poster` / `social_mobile`) + Adaptive Framing (`F0–F3`) + Single-Story Scope + Multi-Engine Routing**, build **non-cartoon, context-adaptively framed, uncluttered** native Draw.io diagrams (`69` `add_*` helpers incl. `add_math_op_node`, `add_skip_arc`, `add_tensor_volume_bar`, `add_contrastive_matrix_grid`, `add_moe_routing_fan`, `add_colorbar_legend`, `add_boundary_frame`), **3-Tier pure-vector icons (`143` local across `11` categories + `fetch_iconify_svg.py` + `add_stacked_module`)**, **Nature/NeuroCogMap-caliber multi-panel hybrid vector composites (`composite_figure_toolkit.py`)**, and **distribution-honest, Crameri CVD/grayscale-verified `0`-raster Matplotlib plots (`exp_plot_toolkit.py` + `palette_themes.py`)**, then review the **genre-aware 18 Draw.io audit checks** and separately run density, harmony, CVD/luminance, mobile/talk readability, and visual/native checks. See [semantic review and rendering](semantic-review-and-rendering.md) and [xin-da-ya-methodology-and-ai-archetypes.md](xin-da-ya-methodology-and-ai-archetypes.md).

**Scope / 使用边界:** Templates do not activate a skill automatically; honor the user's invocation policy. Numerical aesthetic targets are project heuristics, subordinate to user scope, publication format, and semantics; they do not predict acceptance. / 模板不会自动触发 skill，先遵守用户的调用规则。数值审美阈值是项目默认启发式，用户范围、投稿格式和语义准确性优先，不能据此推断录用概率。

---

## 1. Systems & DB Architecture / Mechanism Diagram Prompt (v17 — `U1–U10`, Adaptive Framing `F0–F3`, Single-Story, 4-Tier Typography, Anti-Crowding Academic Print)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17)，根据我给出的论文正文段落与核心机制，绘制**顶会印刷质感、无卡通感、单图单主线、零撑框、语义自适应外框（`F0–F3`）**的可编辑原生 Draw.io 图（`.drawio` XML + 2× 预览 PNG 视觉把关，确认无误后再导出 100% 纯矢量 PDF；先参考 `references/adaptive-framing-and-boundaries.md`、`references/top-venue-composition-and-typography-study.md`、`references/anti-cartoon-aesthetic-calibration.md`、`examples/v16_adaptive_framing_showcase.png`、`examples/v14_borderless_showcase.png`、`examples/v14_icon_gallery.png`、`references/icon-sources-and-tool-comparison.md` 与 `references/prose-to-figure-playbook.md`）：
> 0. **第 0 步——单图单主线（Law 16）、图型选择（`U1–U15`）、自适应外框（`F0–F3`）与引擎路由**：
>    - 先锁定本图只回答**一个核心机理问题**，在纯架构/设计图（§3–§5）中**严禁塞入 §6 实验加速比/吞吐结果卡片（如 `GB/s`、`QPS`、`NIAH`、`ΔPPL`、`vs cuBLAS`）！**（仅保留 `128B`、`32 lanes`、`1024-elem` 等结构不变量）；双栏架构图目标 `60–120` 词（上限 `<= 180` 词、`<= 10.5 w/in²`、`<= 16` 主模块、`0%` 三行卡片），单栏 `<= 95` 词 / `<= 8` 主模块；若内容超出预算，立刻拆分为两张专注小图！（Gate 18 `information_overload_warning == False`）
>    - 按 `U1–U15` 选定图型，并依 `N=44` 顶会实证选择 **`F0`（时间线/字节条/RPC/纯逻辑流无框）/ `F1`（虚线存储域/局部范围框）/ `F2`（细实线物理硬件/节点/对比卡）/ `F3`（混合：外层 `add_boundary_frame` 框物理域+内部无框浅底与分割线）**，同时确认 Draw.io v17 vs. `composite_figure_toolkit.py` / `D2 --layout=tala` / `Direct SVG` / `Typst-CeTZ` / `exp_plot_toolkit.py`。
> 1. **精细四级印刷字号 + 以字定框（Law 17 — 彻底杜绝文字撑到框边！）**：
>    - 调用 `TY = recommend_typography(canvas_w, slot, medium="paper")` 严格落实 **4 级印刷字号（`T1 7.8pt / T2 7.0pt / T3 6.3pt / T4 5.8pt`，底部子图标题 `6.8pt`，档差 `>= 1.2pt`，离散档位 `<= 4`）**——双栏 `880px→7.0in` 对应 **`13.5 / 12.0 / 11.0 / 10.0 px`**，单栏 `440px→3.33in` 对应 **`14.5 / 13.0 / 11.5 / 10.5 px`**；
>    - 每个部件严控字数与行数：区标题 `1` 行（`2–4` 词）、主模块框 **`1–2` 行（严禁 `>= 3` 行！`2–5` 词，“粗体名词 + 浅灰机制短标签”）**、微槽位 `1` 行（`1–2` 词）、边标注 `1` 行（`1–3` 词配白底光晕）；
>    - **画框前一律调用 `recommended_box_size(text, font_size, bold=, icon_w=, compact=)` 与 `estimate_text_box_fit(...)`**：主模块锁定 `h_fill <= 0.72`、`v_fill <= 0.70`、`h_pad >= 10px`、`v_pad >= 7px`（`12/11px` 两行卡高度须 **`>= 38–42px`**，严禁 `27px` 压扁！），微槽位 `h_fill <= 0.78`、`v_fill <= 0.75`（Gate 17 `text_crowding_warning == False`，`0` 处撑框！）。
> 2. **语义自适应外框（Law 13）+ 黄金呼吸密度（Law 12）+ 防卡通印刷质感（Law 15）**：
>    - 先说明每个外框包含/排除什么、跨界意味着什么，再为必要的物理硬件/节点/隔离域调用 `add_boundary_frame(...)`；出现 GPU 部件并不自动需要多套一层框。仅表示关联时优先留白、对齐、短标签或分割线；保留 `F0–F3` 和内部 `add_borderless_zone` / `add_clean_section_header` / `add_divider_line`。
>    - `0` 彩色圆角 SaaS 顶栏、`rounded=0`（外框/软节点 `arc_size <= 4..6`）、`0.85–0.90 px` `#1F2937` / `#64748B` 墨线、`#111111` 常规体正文、`end_size = 4.5` 紧凑箭头、`0` 卡通 Unicode（`★✓✗⚡`）（Gate 15 `border_spam_warning == False`、`depth <= 2`；Gate 16 `cartoon_look_warning == False`、`cartoon_score == 0`）。
> 3. **三层纯矢量图标（`143` 枚 / `11` 类，Law 14）+ FastLanes 具象追踪（Law 11）+ 分离式导出与评审**：
>    - 图标只在有助识别时使用并配短标签；可选本地 `143` 枚图标（优先第 10–11 类细线科研与 AI/神经图标）或少量原生几何组合；联网找图仅在用户范围内按需进行并记录来源/许可证。存储格式/硬件图保留经正文核对的位/字节标尺、索引和单元素追踪。
>    - 导出默认 `strict_quality=False`（仅明确要求阻断时加 `--strict-quality`）。记录 `renderer="toolkit_svg"`、`quality_warnings` 和 `quality_status`；密度审计需另跑，实际用 `read_file` 目检 PNG/PDF 后才报告视觉审查，需要原生一致性时用 Draw.io Desktop 打开保存核验。

### English Version
> Activate `academic-drawio-figures` (v17) to design **authentic top-venue academic-print, single-story, zero-crowding, context-adaptively framed (`F0–F3`)** Draw.io diagrams directly from my manuscript prose (inspect `references/adaptive-framing-and-boundaries.md`, `references/top-venue-composition-and-typography-study.md`, `references/anti-cartoon-aesthetic-calibration.md`, `examples/v16_adaptive_framing_showcase.png`, `examples/v14_borderless_showcase.png`, `examples/v14_icon_gallery.png`, and `references/prose-to-figure-playbook.md` first; output editable `.drawio` XML + 2× Retina `preview_*.png` first, and export 100% pure-vector PDFs only after visual sign-off):
> 0. **Step 0 — Single-Story Scope (Law 16), Archetype (`U1–U15`), Framing Mode (`F0–F3`) & Engine Routing**:
>    - Lock **ONE core structural thesis** per figure. **NEVER embed §6 evaluation result cards (`GB/s`, `QPS`, `NIAH`, `ΔPPL`, `vs cuBLAS`) in pure §3–§5 architecture diagrams** (keep mechanism invariants only). Stay inside empirical cognitive budgets — 2-col Arch: `60–120` target words (`<= 180` cap, `<= 10.5 w/in²`, `<= 16` primary modules, `0%` `>= 3`-line cards, `0` eval hits); 1-col Arch: `<= 95` words, `<= 8` primary (`information_overload_warning == False`).
>    - Match `U1–U15`, pick semantic framing (**`F0`** borderless timelines/lifelines/bytes, **`F1`** dashed tier/scope, **`F2`** solid hairline HW/node/contrast, or **`F3`** hybrid outer domains + borderless inner stages), and verify Draw.io v17 vs. `composite_figure_toolkit.py` / `D2 --layout=tala` / `Direct SVG` / `Typst-CeTZ` / `exp_plot_toolkit.py`.
> 1. **Fine-Grained 4-Tier Printed Typography & Text-Driven Box Sizing (Law 17 — Zero Border Scraping!)**:
>    - Call `TY = recommend_typography(canvas_w, slot, medium="paper")` for **4-tier printed scale (`7.8 / 7.0 / 6.3 / 5.8 pt`, bottom subcaption `6.8 pt`, spread `>= 1.2 pt`, `<= 4` tiers)** — e.g., `13.5 / 12.0 / 11.0 / 10.0 px` on `880 px → 7.0 in`.
>    - Size EVERY box bottom-up via **`recommended_box_size(...)`** and **`estimate_text_box_fit(...)`**: primary `h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10 px, v_pad >= 7 px` (`>= 38–42 px` tall for 2-line cards); compact micro-slots `h_fill <= 0.78, v_fill <= 0.75` (`text_crowding_warning == False`, `0` severe cells).
> 2. **Adaptive Framing (Law 13), Goldilocks Density (Law 12) & Anti-Cartoon Print (Law 15)**:
>    - State what each frame contains/excludes before calling `add_boundary_frame(...)`; keep `max_border_nesting_depth <= 2`, `0` colored SaaS header bars, `rounded=0` (`arc_size <= 4..6`), `0.85–0.90 px` `#1F2937`/`#64748B` hairlines, `#111111` Regular ink, `end_size=4.5`, and `0` cute Unicode (`★✓✗⚡`) (`cartoon_score == 0`).
> 3. **3-Tier Pure-Vector Icons (`143` Icons / `11` Categories, Law 14), FastLanes Traceability (Law 11) & Separate Export/Review**:
>    - Use icons from the `143`-icon library (or simple native composition) only when they aid recognition, with short labels; preserve struct-verified bit/byte rulers and single-element traces for `U3`/`U6`. Record `renderer="toolkit_svg"`, `quality_warnings`, and `quality_status`, run density checks separately, inspect PNG/PDF via `read_file`, and test native draw.io round-trip when required.

---

## 2. Integrative Multi-Panel AI & Cognitive/Neuroscience Hybrid Composite Prompt (NEW v17 — `U15` NeuroCogMap Fig. 1, 3, 5 Caliber)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17) 的 **`U15` 跨面板混合纯矢量科研组图工作流**（先阅读 `references/xin-da-ya-methodology-and-ai-archetypes.md` §3、§8 与旗舰样板 **[`examples/v17_neurocogmap_cognitive_composite.png`](../examples/v17_neurocogmap_cognitive_composite.png)**），结合 `scripts/drawio_toolkit.py`、`scripts/exp_plot_toolkit.py` 与 `scripts/composite_figure_toolkit.py`，构建 **Nature / Nature Communications / NeurIPS 级 `100%` 纯矢量（`0` 光栅 `/Image` XObjects）多面板综合组图**：
> 1. **概念到实证的叙事网格与 Nature 左上粗体小写标题（`label_style="nature_lower"`）**：
>    - 采用 `compose_hybrid_vector_figure(panels=[PanelSpec("a".."d", ..., label_style="nature_lower", title="...")], width_in=7.1)` 将可编辑 Draw.io 机理示意图与 Matplotlib 统计/脑区/相关性子图无碰撞地拼入同一纯矢量 `.svg` + `.pdf` + `2×` `.png`（所有内部 `id`/`clipPath`/`<style>` 自动命名空间隔离，预留顶部标题带以彻底杜绝 viewBox 裁切或标题压轴！）。
> 2. **四类核心面板协同（「信 · 达 · 雅」三位一体）**：
>    - **面板 `a`（`达` 概念机理流）**：用 `drawio_toolkit.py`（`--figure-genre cognitive_composite`，支持 `<= 4` 种低饱和 CVD 安全语义色与第 11 类 `cortical_brain_lateral` / `cognitive_hierarchy` / `sae_dictionary` / `hallucination_probe` / `causal_intervention_clamp` 细线图标）清晰画出从隐藏层激活 → 稀疏字典/认知分区 → 层级抽象的机制管线，绑定具象样例（如 `LLM_Parcel_147`）；
>    - **面板 `b`（`雅` 纯矢量大脑皮层功能对齐图）**：调用 `plot_cortical_or_functional_map(ax, region_scores, view="lateral"|"medial", cmap="batlow")` 绘制 `0` 光栅平滑解剖皮层分区（支持叶区或 Yeo-7 网络映射），色标置于开放留白处绝不遮挡脑区标签；
>    - **面板 `c`（`信` 现象 → 内部探针 → 因果干预三阶证据分离，Law 18c）**：严禁把行为错误率与内部机制混为一谈！用 `plot_raincloud_or_dot_box` 展示真实样本点与分布，用 `plot_paired_slopegraph` 展示逐任务/逐分区因果钳制（Intervention）前后的配对轨迹与一致性提升；
>    - **面板 `d`（`雅` 零中心分块聚类相似性矩阵）**：调用 `plot_similarity_matrix(ax, rsa_mat, group_spans=..., cmap="vik", lower_triangle_only=False|True)`（内部基于 `pcolormesh(..., shading="flat")` 与纯矢量色标，严禁用会产生位图的 `imshow`！）。
> 3. **全链路校验**：运行 `audit_colormap_cvd_and_luminance("vik", kind="diverging")` 与 `audit_colormap_cvd_and_luminance("batlow", kind="sequential")`（确保 `passed == True`），运行 `composite_figure_toolkit.py verify-pdf` 确认 **`pdf_images == 0` 且 `raw_image_xobjects == 0`**，并用 `read_file` 逐面板目检确认 `0` 裁切、`0` 文字压线！

### English Version
> Activate `academic-drawio-figures` (v17) for **`U15` Integrative Multi-Panel Hybrid Scientific Composites** (inspect `references/xin-da-ya-methodology-and-ai-archetypes.md` §§3, 8 and **[`examples/v17_neurocogmap_cognitive_composite.png`](../examples/v17_neurocogmap_cognitive_composite.png)** first), uniting `scripts/drawio_toolkit.py`, `scripts/exp_plot_toolkit.py`, and `scripts/composite_figure_toolkit.py` into ONE **Nature / Nature Communications / NeurIPS-caliber `100%` pure-vector (`0` raster `/Image` XObjects) multi-panel composite**:
> 1. **Conceptual-to-Empirical Grid & Nature Declarative Headers (`label_style="nature_lower"`)**:
>    - Assemble panels via `compose_hybrid_vector_figure(panels=[PanelSpec("a".."d", ..., label_style="nature_lower", title="...")], width_in=7.1)` so Draw.io schematics and Matplotlib vector panels share a single collision-free `.svg` + `0`-raster `.pdf` + `2×` `.png` with reserved header breathing bands (zero clipped viewBox text or overlapping axis labels).
> 2. **Cohesive 4-Panel 「信 · 达 · 雅」 Evidence Architecture**:
>    - **Panel `a` (`达` Conceptual Mechanism Flow)**: Build an editable Draw.io schematic (`--figure-genre cognitive_composite`, allowing `<= 4` muted CVD-safe functional hues + Category 11 icons `cognitive_hierarchy`, `sae_dictionary`, `hallucination_probe`, `causal_intervention_clamp`) anchored to a concrete parcel/feature example (`LLM_Parcel_147`);
>    - **Panel `b` (`雅` Pure-Vector Human Cortical Alignment)**: Render lateral & medial pial-clipped cortical parcel maps via `plot_cortical_or_functional_map(ax, region_scores, view="lateral"|"medial", cmap="batlow")` (`0` rasters, non-colliding colorbar);
>    - **Panel `c` (`信` Phenomenon → Internal Probe → Causal Intervention Separation, Law 18c)**: Unmask raw distributions with `plot_raincloud_or_dot_box(...)` and prove causal steering/clamping efficacy across individual tasks via `plot_paired_slopegraph(...)`;
>    - **Panel `d` (`雅` Block-Partitioned RSA Similarity Matrix)**: Render via `plot_similarity_matrix(ax, rsa_mat, group_spans=..., cmap="vik")` using `pcolormesh(..., shading="flat")` (NEVER `ax.imshow()` or Gouraud colorbars!).
> 3. **Verification**: Assert `audit_colormap_cvd_and_luminance` `passed == True`, verify `pdf_images == 0` & `raw_image_xobjects == 0` via `composite_figure_toolkit.py verify-pdf`, and visually inspect the 2× PNG via `read_file` for zero clipping or text overlap.

---

## 3. Classic AI Mechanism 「达」 & NeurIPS Oral Optimization-to-Evidence Prompt (NEW v17 — `U11–U14`: ResNet / Transformer / U-Net / CLIP / MoE Oral / Grad-CAM)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17) 的 **AI 核心机制同构几何表达（`U11–U14`，`--figure-genre ai_mechanism`）**（先参考 `references/xin-da-ya-methodology-and-ai-archetypes.md` §4 与旗舰样板 **[`examples/v17_classic_ai_and_moe_da.png`](../examples/v17_classic_ai_and_moe_da.png)**），**严禁把深度学习数学运算、多尺度张量或专家路由画成千篇一律的等大文字方框**，必须按机理选用原生可编辑原语让**空间几何直接编码数学变换**：
> - **`U11` 极简残差 / 注意力算子块与宏微双层栈（*ResNet Fig. 2, Transformer Figs. 1–2*）**：使用 `0.85 px` `#1F2937` 锐角白底算子层 + 主轴居中的 `add_math_op_node(x, y, symbol="⊕"|"+"|"×"|"Norm")` + 自动避障单峰平滑 C 弧或正交折线 `add_skip_arc(src, dst, side="right", offset=34, label="x (identity)", curved=True|False)`（标签动态锚定弧顶绝不撞中轴或裁边）；重复块用 `add_boundary_frame(..., title="N×")` 包裹，多头并行用 `add_stacked_module` + `add_curly_brace`；
> - **`U12` 空间化多尺度张量体积拓扑（*U-Net Fig. 1*）**：调用三维等轴测 `add_tensor_volume_bar(x, y, w, h, ch_label="64".."1024", res_label="256²".."32²")`，以**条高 `h` 映射空间分辨率 `H×W`、条宽 `w` 映射通道深度 `C`**（框内零废话文字！）；编码器与解码器同层严格水平对齐（`Δy == 0`）连接 `copy & crop` 跳连箭头，并确保下采样/上采样箭头绝不穿过分辨率数字标签，右下角配紧凑语义箭头 `add_legend`；
> - **`U13` `(1)–(3)` 多阶段对比预训练到零样本迁移（*CLIP Fig. 1*）**：`(1)` 梯形编码器接入 `add_contrastive_matrix_grid(..., row_labels=["T_1",...,"...","T_N"], col_labels=["I_1",...,"...","I_N"])`（冰蓝高亮正样本主对角线 `I_i·T_i` 与 `⋱`，`cartoon_score == 0`）；`(2)` 绑定**具象等宽字体提示词模板**（如 `A photo of a {object}.`，严禁抽象 `Class_k`）；`(3)` 切出 `1×N` 零样本预测行并复用同一对角高亮色；
> - **`U14` 优化目标到表征流形视觉实证 / 固定输入反事实归因网格（*NeurIPS'25 Oral MoE Fig. 1, Grad-CAM Fig. 1*）**：上方放置正则项/路由机理 `add_moe_routing_fan(...)`（自动换行零撑框，`text_crowding_warning == False`），下方/右侧经 `compose_hybrid_vector_figure` 拼入训练前后专家负载变化与 `plot_embedding_manifold_grid`（`Baseline (Overlap)` vs. `Ours (Specialized)` 纯矢量 KDE 等高线流形对比，字号锁定 `>= 5.8 pt`）；归因对比则保持同一输入样本固定不变构建 `Category × Method` 网格，并附 Crameri `add_colorbar_legend(..., cmap_name="batlow"|"lipari")`。

### English Version
> Activate `academic-drawio-figures` (v17) for **Isomorphic AI Mechanism Schematics (`U11–U14`, `--figure-genre ai_mechanism`)** (inspect `references/xin-da-ya-methodology-and-ai-archetypes.md` §4 and **[`examples/v17_classic_ai_and_moe_da.png`](../examples/v17_classic_ai_and_moe_da.png)** first). **NEVER draw residual equations, multi-scale CNNs/ViTs, contrastive losses, or MoE routers as uniform generic text boxes** — encode mathematical and tensor transformations directly into spatial geometry:
> - **`U11` Minimalist Residual / Attention Math Block & Macro-Micro Stack (*ResNet Fig. 2, Transformer Figs. 1–2*)**: Pair sharp `#FFFFFF` `#1F2937`-stroked operator blocks with spine-centered `add_math_op_node(..., symbol="⊕"|"+"|"×"|"Norm")` and unimodal obstacle-clearing `add_skip_arc(..., side="right", offset=34, label="x (identity)", curved=True|False)` (apex-centered label, zero divider collision or right-edge clipping); wrap repeated stacks in `add_boundary_frame(..., title="N×")` and parallel heads in `add_stacked_module`;
> - **`U12` Spatialized Multi-Scale Tensor Topology (*U-Net Fig. 1*)**: Use 3-face isometric `add_tensor_volume_bar(x, y, w, h, ch_label=..., res_label=...)` where bar height `h` maps to spatial resolution `H×W` and width `w` maps to channels `C` (zero prose inside slabs!), keep horizontal `copy & crop` skip arrows dead-level (`Δy == 0`), route pool/up-conv arrows cleanly clear of `res_label` text, and add a semantic arrow `add_legend`;
> - **`U13` `(1)–(3)` Multi-Stage Pretrain-to-Zero-Shot & Contrastive Grid (*CLIP Fig. 1*)**: Connect trapezoid encoders into `add_contrastive_matrix_grid` (highlighted diagonal `I_i·T_i` with `.../⋱` indices and `cartoon_score == 0`), show a **concrete monospace prompt** (`A photo of a {object}.`) in `(2)`, and reuse the exact `[T_1..T_N]` row and diagonal accent fill in `(3)`'s `1×N` zero-shot row;
> - **`U14` Optimization-to-Visual-Evidence & Counterfactual Attribution Grid (*NeurIPS'25 Oral MoE Fig. 1, Grad-CAM Fig. 1*)**: Translate loss/routing regularizers (`L_v`, `L_o`) directly into visual proof by pairing `add_moe_routing_fan(...)` (`0` crowded cells) with `plot_embedding_manifold_grid(...)` (`Baseline (Overlap)` vs. `Ours (Specialized)` with pure-vector 2D KDE contours at `>= 5.8 pt` printed ticks) via `compose_hybrid_vector_figure`; for attribution grids, hold the input invariant across `Category × Method` and attach `add_colorbar_legend(..., cmap_name="batlow"|"lipari")`.

---

## 4. 「信 · 雅」 Honest Statistical Distributions, Multi-Perplexity Embeddings & Crameri CVD-Verified Experimental Plots Prompt (v17 — Matplotlib)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17) 的**「信 · 雅」统计诚实性、科学色图与高密度零光栅实验绘图规范**（`scripts/palette_themes.py` + `scripts/exp_plot_toolkit.py` + `references/exp-plot-standards.md` + `references/color-themes.md`，参考样板 **[`examples/v17_xin_statistical_and_embedding_honesty.png`](../examples/v17_xin_statistical_and_embedding_honesty.png)** 与 **[`examples/v17_da_ya_medium_and_crameri_color.png`](../examples/v17_da_ya_medium_and_crameri_color.png)**）：
> 1. **「信」拒绝遮蔽分布的均值柱状图与单次挑拣的 t-SNE（Law 18 — Weissgerber & Distill）**：
>    - 多随机种子/多被试/多脑区/多样本连续指标**严禁只画光秃秃的 `Mean ± SE` 柱状图**！调用 `plot_raincloud_or_dot_box(...)` 同时展示半小提琴核密度、箱线 IQR 与原始抖动样本点（显式标注 $n$，注意留足顶部 `ylim` 绝不裁切离群点或小提琴尖端！）；
>    - 同一批任务/基准/被试上的 `Baseline vs. Ours` 或干预前后对比（$3 \le K \le 25$），调用 **`plot_paired_slopegraph(...)`** 连线揭示逐任务的涨跌方向一致性（留足右侧边距完整显示如 `HumanEval` 等标签，注释框避开折线！）；
>    - `t-SNE`/`UMAP` 降维图调用 **`plot_embedding_manifold_grid(..., add_kde_contours=True, show_axes_frame=True, metric_badges=...)`**：去刻度浅灰方框 + 多 `Perplexity`（如 `5 / 30 / 100`）稳定性对照或显式标注超参数与定量分离指标，留足 `~15%` 坐标边距防止 KDE 等高线贴边裁切，绝不把二维斑块面积或岛间距曲解为真实方差或全局距离！
> 2. **「雅」Crameri 感知均匀色图、Machado 三类色盲/灰度审计与全篇同主题（Law 20）**：
>    - 与 Draw.io 图共享同一 `set_paper_theme("<theme>")`、`EXP_PALETTE` 与锁定的方法–颜色注册表（基线中性 `slate`，退化基线低饱和 `red`/`coral`，本文方法固定 `blue`/`teal` + 四通道突出）；气泡大小一律用 **`encode_bubble_area(...)`** 按**面积**而非半径线性映射；
>    - **严禁使用 `jet` / `rainbow` 或红绿发散色图，且标题/图例严禁使用 `✓`/`✗` 等符号（改用 `[PASS]`/`[FAIL]` 等纯印刷标签）**！连续/矩阵色图一律通过 `s-ink.org` 决策树 `recommend_colormap(...)` 选取 `SCIENTIFIC_COLORMAPS`（顺序型 `batlow`/`lipari`/`navia`/`lajolla`/`oslo`，零中心发散型 `vik`/`roma`/`broc`/`berlin`，周期型 `romao`，离散型 `okabe_ito`/`brewer_qual_calm`），并通过 `audit_colormap_cvd_and_luminance(...)["passed"] == True`（CIE $L^*$ 单调/对称 + Deuteranopia/Protanopia/Tritanopia 色盲可分）。
> 3. **`100%` 纯矢量热力图/色标、底部子图标题与紧致像素密度门禁**：
>    - 热力图与色标一律走 `plot_similarity_matrix` / `pcolormesh(..., shading="flat")`（**严禁用 `ax.imshow()` 或 Gouraud `colorbar`**！）；双栏多子图高度压紧至 `2.0–2.45 in`，调用 `apply_tight_academic_layout(...)` 与 `tighten_ylim(...)`，`(a)/(b)/(c)` 统一底部居中（`top_subcaption_warning == False`），图例置于曲线上方的净空区绝不压数据线；全部通过 `0` 光栅校验、`--audit-density`（`PASS`）与 `audit_paper_color_harmony`（`contrast_shock_warning == False`）。

### English Version
> Activate `academic-drawio-figures` (v17) for **「信 · 雅」 Distribution-Honest, Crameri Perceptually Uniform, CVD-Verified & Zero-Raster Matplotlib Scientific Plots** (`scripts/palette_themes.py` + `scripts/exp_plot_toolkit.py` + `references/exp-plot-standards.md` + `references/color-themes.md`; inspect **[`examples/v17_xin_statistical_and_embedding_honesty.png`](../examples/v17_xin_statistical_and_embedding_honesty.png)** and **[`examples/v17_da_ya_medium_and_crameri_color.png`](../examples/v17_da_ya_medium_and_crameri_color.png)** first):
> 1. **「信」 Statistical & Manifold Honesty (Law 18 — Weissgerber & Distill)**:
>    - **Ban naked `Mean ± SE` bars on continuous multi-seed/subject/parcel distributions**: call `plot_raincloud_or_dot_box(...)` to unmask outliers, bimodality, and sample size $n$ (pad upper `ylim` so outlier dots and violin tips never clip!);
>    - For paired `Baseline vs. Ours` or `Pre vs. Post` across shared tasks/subjects ($3 \le K \le 25$), call **`plot_paired_slopegraph(...)`** (give full unclipped task names and place summary callouts in open whitespace clear of slope lines);
>    - For `t-SNE`/`UMAP` embeddings, call **`plot_embedding_manifold_grid(..., add_kde_contours=True, show_axes_frame=True, metric_badges=...)`** with de-ticked square frames, explicit panel headers (`Perplexity = 5, 30, 100`), and `~15%` axis padding so KDE contours never clip.
> 2. **「雅」 Crameri Colormaps, Machado 3-CVD + CIE $L^*$ Audit & Whole-Paper Harmony (Law 20)**:
>    - Share the exact `set_paper_theme("<theme>")` and locked method-color registry with Draw.io diagrams; scale bubble markers strictly by **area** via `encode_bubble_area(...)`;
>    - **Strictly ban `jet`/`rainbow` and cute `✓`/`✗` symbols**: select colormaps via `recommend_colormap(...)` from `SCIENTIFIC_COLORMAPS` (`batlow`, `lipari`, `navia`, `lajolla`, `oslo`, `vik`, `roma`, `broc`, `berlin`, `romao`, `okabe_ito`, `brewer_qual_calm`) and assert `audit_colormap_cvd_and_luminance(...)["passed"] == True`.
> 3. **`100%` Pure-Vector Rendering, Bottom Subcaptions & Tight Density**:
>    - Render matrices/colorbars via `plot_similarity_matrix` / `pcolormesh(..., shading="flat")` (**never** `ax.imshow()` or Gouraud `colorbar`), keep `(a)/(b)/(c)` subcaptions centered **below** subplots (`top_subcaption_warning == False`), place legends clear of data curves, and pass `0`-raster PDF verification, `--audit-density`, and `audit_paper_color_harmony`.

---

## 5. 「达」 Paper → Oral Talk Slide (`medium="talk"`) & WeChat / X Mobile Tweet (`medium="social_mobile"`) Adaptation Prompt (NEW v17)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17) 的**「达」跨媒介自适应重设计工作流**（参考 *Rougier Ten Simple Rules* Fig. 3/6、`references/xin-da-ya-methodology-and-ai-archetypes.md` §6、`references/color-themes.md` §7 与旗舰样板 **[`examples/v17_da_ya_medium_and_crameri_color.png`](../examples/v17_da_ya_medium_and_crameri_color.png)**），把我的论文原图重设计为适合 **学术会议 Oral 投影汇报（`medium="talk"`）** 及 **微信公众号 / X / 学术推文手机端免缩放阅读（`medium="social_mobile"`，`390 px` 视口）** 的纯矢量图：
> 1. **绝不直接把密集双栏论文图贴上 PPT 或手机推文！按媒介做渐进拆解与聚焦**：
>    - **论文印刷版（`medium="paper"`）**承载完整 `a–d` 多面板与多基线细节；
>    - **Oral 报告幻灯片（`medium="talk"`，`font_scale=1.45×`，`min_pt=10.0pt`，每面板 `<= 16` 词）**：将多面板组图拆分为**一页一结论**的递进页，只保留 `<= 2` 条加粗核心曲线/代表轨迹，去掉多行图例改为**曲线末端直接避让标注**（留足右侧 `xlim` 防止大号散点遮挡文字！）；
>    - **手机学术推文卡片（`medium="social_mobile"`，`font_scale=1.38×`，`stroke_scale=1.36×`，`min_pt=9.5pt`，每面板 `<= 18` 词）**：拒绝 `AR > 2.4` 的细长横条图（手机缩略后变成看不清的窄带），重排为紧凑单列或 `1×2` 高对比度卡片，线条加粗至 `>= 1.05–1.35 pt` 防止下采样断线。
> 2. **调用媒介配置与手机/投影可读性自动审计**：
>    - Draw.io 图调用 `recommend_typography(canvas_w, slot, medium="talk"|"social_mobile")`，Matplotlib 图调用 `apply_medium_style(fig, axes, medium="talk"|"social_mobile")` + `encode_bubble_area(...)`；
>    - 导出后**必须运行** `python3 scripts/composite_figure_toolkit.py audit-readability <fig.pdf> --medium social_mobile`（及 `--medium talk`），确保在 `390 px` 手机视口（`780 px` 2× Retina）与 `960 px` 投影视口下 `passed == True`（字高、WCAG 对比度、细线存活率全部达标），并用 `read_file` 目检确认无遮挡！

### English Version
> Activate `academic-drawio-figures` (v17) for **「达」 Medium-Adaptive Figure Redesign** (*Rougier et al. 2014* Figs. 3 & 6, `references/xin-da-ya-methodology-and-ai-archetypes.md` §6, `references/color-themes.md` §7, and **[`examples/v17_da_ya_medium_and_crameri_color.png`](../examples/v17_da_ya_medium_and_crameri_color.png)**) to adapt my dense paper figure for **Oral Conference Slides (`medium="talk"`)** and **Mobile Research Promotion Feeds (`medium="social_mobile"`, `390 px` logical viewport on WeChat / X / Bluesky)**:
> 1. **Progressive Decomposition & Visual Simplification (Never Paste Dense Print Figures Onto Slides or Mobile Cards!)**:
>    - **Oral Slide (`medium="talk"`, `1.45×` font/stroke, `min_pt=10.0 pt`, `<= 16` words/panel)**: Split 4-panel composites into 1-takeaway progressive slides, spotlight `<= 2` bold focal series, and replace multi-item legends with **direct curve-end labels** (widen right `xlim` and offset `xytext` so large `encode_bubble_area` markers never overlap labels!);
>    - **Mobile Feed Card (`medium="social_mobile"`, `1.38×` font, `1.36×` stroke, `min_pt=9.5 pt`, `<= 18` words/panel)**: Reflow wide horizontal banners into balanced `16:10` to `4:5` cards so smartphone readers grasp the headline result in `< 5 seconds` without pinch-zooming.
> 2. **Programmatic Profile Application & Downsampled Viewport Audit**:
>    - Apply `recommend_typography(canvas_w, slot, medium=...)` in Draw.io and `apply_medium_style(fig, axes, medium=...)` in Matplotlib;
>    - Verify every exported slide/mobile figure via `python3 scripts/composite_figure_toolkit.py audit-readability <fig.pdf> --medium social_mobile` (and `--medium talk`) to confirm `passed == True` (effective glyph px height, WCAG luminance contrast, and Lanczos hairline survival) + `0` raster `/Image` XObjects, and inspect via `read_file`.

---

## 6. Multi-Engine Diagram-as-Code Prompt (v17 — Draw.io v17 / Hybrid Composer / D2 / Mermaid / Direct SVG / Typst+CeTZ/Fletcher / Graphviz / PlantUML / Python Diagrams / Structurizr / Excalidraw / Kroki)

### 中文版
> 请激活 `academic-drawio-figures` skill (v17) 的多引擎 Diagram-as-Code 工作流（参考 `references/diagram-as-code-engines.md`、`references/icon-sources-and-tool-comparison.md`、`scripts/multi_engine_toolkit.py` 与 `scripts/composite_figure_toolkit.py`），按任务目标在「自动布局路线」「精细排版/可拖拽路线」与「跨引擎混合纯矢量组图路线」之间选型，并严格执行 4 步渲染目检闭环：
> 1. **按范式选型**：
>    - **自动布局路线**：分层系统架构/微服务/多模块分组图（`12–30+` 节点）用 **D2**（`--layout=tala|elk`），文档快速流程图/时序图/ER 图用 **Mermaid**，依赖图/调用图/算子 DAG 用 **Graphviz (DOT)**，标准 UML 用 **PlantUML**，云部署拓扑或脚本批量出图用 **Python Diagrams**，多视图共享 C4 模型用 **Structurizr DSL**；
>    - **精细排版/可拖拽与混合组图路线**：需要导师 GUI 拖改的顶会系统/AI 主图用 **Draw.io v17**（`69` 原语 + `143` 图标；草图可用 **Excalidraw JSON**）；Draw.io 示意图 + Matplotlib 统计/脑区/矩阵混合多面板组图用 **`composite_figure_toolkit.py`**；字节布局/公式密集图用 **Direct Pure SVG**、**Typst + CeTZ / Fletcher** 或内联 **TikZ**；交互式图应用用 **React Flow + ELK/Dagre**；统计与实验数据图一律用 **Matplotlib (`exp_plot_toolkit.py`)**。
> 2. **全篇同主题 + 4 步渲染目检**：先用 `python3 scripts/multi_engine_toolkit.py emit-theme <engine> --theme <theme> --preset <preset> --slot double|single` 注入统一学术印刷色盘；再经本地 CLI（未公开双盲稿件严禁上传公网 Kroki，请用本地 CLI 或自建 `KROKI_URL=http://localhost:8000`）渲染 2× `preview.png` 与 `0` 光栅 `.pdf`；**必须用 `read_file` 目检预览图**（查文字溢出、连线穿字、箭头方向、分组边界）并修改重渲，最终同时保留源码文件与纯矢量导出图，通过 `audit-svg`、`audit_figure_density` 与 `audit_paper_color_harmony`。

### English Version
> Activate `academic-drawio-figures` (v17)'s Multi-Engine Diagram-as-Code workflow (`references/diagram-as-code-engines.md`, `scripts/multi_engine_toolkit.py`, `scripts/composite_figure_toolkit.py`) to route cleanly across **Declarative Auto-Layout**, **Precision/Editable Vector**, and **Hybrid Multi-Panel Vector Composition**:
> 1. **Route by Paradigm**:
>    - **Auto-Layout**: **D2** (`--layout=tala|elk`) for `12–30+` node topologies, **Mermaid** for quick doc/README diagrams, **Graphviz/DOT** for DAGs, **PlantUML** for formal UML, **Python Diagrams** for cloud/K8s infra, and **Structurizr DSL** for multi-view C4 models.
>    - **Precision / Editable / Hybrid**: **Draw.io v17** (`69` primitives, `143` icons) for GUI drag-editable systems & AI mechanism figures; **`composite_figure_toolkit.py`** (`compose_hybrid_vector_figure`) for Nature/NeurIPS Draw.io + Matplotlib multi-panel composites; **Direct Pure SVG** or **Typst + CeTZ / Fletcher** (or **TikZ**) for exact-dimension layouts & math-rich schematics; **Matplotlib (`exp_plot_toolkit.py`)** for all statistical, manifold, cortical & RSA plots.
> 2. **Theme Lock & 4-Step Visual QA Loop**: Generate themed source via `emit-theme <engine> --theme <theme> --slot double|single`, render via local CLI first (or local Docker Kroki `KROKI_URL=http://localhost:8000` for confidential papers), **inspect the 2× PNG via `read_file`** for text overflow, arrow-over-text crossings, and boundaries, verify `audit-svg` + `0` `/Subtype /Image` XObjects + `audit_figure_density` + `audit_paper_color_harmony`, and archive **both** source and rendered outputs.

---

## 7. Multi-Agent `/swarm` Visual Gate, 「信 · 达 · 雅」 & Whole-Paper Harmony Rubric (v17 — 20-Law & Genre-Aware 18-Gate Standard)

```markdown
### v17 Project Review Checklist (20 Laws · Genre-Aware 18 Gates · 0-Raster · Xin-Da-Ya Parity)
Apply numeric targets as project defaults; user constraints, publication format, and semantics take precedence. Document justified exceptions.
1. **Single-Story Scope & Anti-Information-Overload (`Gate 18: information_overload_warning == False`)**: One clear thesis per figure (`<= 180` visible words / `<= 10.5 w/in²` / `<= 16` primary boxes for 2-col arch; `<= 95` / `<= 8` for 1-col; `<= 360` / `<= 15.0 w/in²` for bit-grids); `<= 12%` (ideal `0%`) `>= 3`-line cards; **`0` §6 eval-metric hits** in pure §3–§5 architecture diagrams (use `U14`/`U15` hybrid composites when pairing mechanism with training/mechanistic evidence).
2. **Medium-Adaptive 4-Tier Typography & Zero Text Crowding (`Gate 17: text_crowding_warning == False`)**: Every leaf box sized via `recommended_box_size()` / `estimate_text_box_fit()` — **`0` severe border-scraping cells**, **`0` clipped viewBox headers/outliers**, **`0` arrows crossing text**; distinct 4-tier printed scale (`7.8 / 7.0 / 6.3 / 5.8 pt` for `"paper"`, scaled via `recommend_typography(..., medium=...)` for `"talk"` / `"poster"` / `"social_mobile"`, floor `>= 5.5–5.8 pt`).
3. **Authentic Academic Print / Anti-Cartoon Gate (`Gate 16: cartoon_look_warning == False`, `cartoon_score == 0`)**: Built with `get_academic_print_style()` — `0` colored SaaS header bars, sharp `rounded=0` (`arc_size <= 4..6` max), hairline `0.85–0.90 px` `#1F2937`/`#64748B` strokes, pure `#111111` Regular body text, compact `end_size=4.5` arrowheads, `0` cute Unicode (`★✓✗⚡`), and genre-appropriate hue discipline (`<= 2` hues for `systems_arch`; `<= 4` semantic CVD-safe hues for `ai_mechanism` / `cognitive_composite` / `talk_slide`).
4. **Adaptive Framing (`F0–F3`) & Goldilocks Breathing Density (`Gate 15: border_spam_warning == False`, `Gate 14: whitespace_bloat_warning == False`)**: Semantic `add_boundary_frame` (`F1`/`F2`/`F3`, `max_border_nesting_depth <= 2`) vs. `F0` borderless zones/dividers; foreground in **Goldilocks `0.42–0.76`**; `exp_plot_toolkit.py --audit-density` PASS.
5. **「信」 Faithfulness (Law 18)**: Continuous multi-seed/parcel/subject metrics unmasked via `plot_raincloud_or_dot_box` (no deceptive naked `Mean ± SE` bars); paired within-task changes shown via `plot_paired_slopegraph`; t-SNE/UMAP projections framed honestly via `plot_embedding_manifold_grid` (multi-perplexity or explicit hyperparameter/metric badges + 2D KDE contours); phenomenon → probe → causal intervention separated cleanly.
6. **「达」 Expressiveness & Medium Fit (Law 19, `U1–U15`)**: Matches `U1–U15` (spatialized AI geometry via `add_math_op_node`, `add_skip_arc`, `add_tensor_volume_bar`, `add_contrastive_matrix_grid`, `add_moe_routing_fan`, `add_colorbar_legend`; FastLanes bit/byte rulers for `U3`/`U6`); scatter bubbles scaled strictly by **area** (`encode_bubble_area`); oral slides & `390 px` mobile cards pass `composite_figure_toolkit.py audit-readability --medium talk|social_mobile`.
7. **「雅」 Perceptual/CVD Color, `0`-Raster Contract & Separate Review Recording (Law 20)**: Zero `jet`/rainbow maps; colormaps selected via `recommend_colormap` from `SCIENTIFIC_COLORMAPS` (`batlow`, `vik`, `roma`, `lipari`, `navia`, `okabe_ito`, ...) passing `audit_colormap_cvd_and_luminance` (`passed == True`); heatmaps/colorbars/cortices rendered via `pcolormesh(..., shading="flat")` / pure vector (`verify_zero_raster_pdf`: `pdf_images == 0` AND `raw_image_xobjects == 0`); record `renderer="toolkit_svg"`, `quality_warnings`, separate density/harmony/visual reviews (`read_file` inspection), and native draw.io checks when required.
```
