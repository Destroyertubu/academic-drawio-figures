# Reusable Prompt Templates for Scientific Figures, Hybrid Composites & Experimental Plots (v20)

Copy and adapt these bilingual (`中文` / `English`) templates when instructing an agent (single-agent or `/swarm`) to execute the **v20 8-Step Scientific Figure Workflow** — progressive 1–2 reference loading, `figure_spec` evidence extraction, relation-to-encoding design, task-driven real reference study, 2–3 distinct composition candidates (or `auxiliary` fast-path), 4-way domain asset routing, `hybrid_publication` vs. `vector_only` editable assembly, 4-track layered verification, and constraint-preserving iterative refinement.

**Scope / 使用边界**: Templates do not bypass the user's invocation or network/tool scope policy. Numeric aesthetic thresholds are advisory heuristics; explicit user requirements, venue specs, and scientific accuracy always take precedence. / 模板不覆盖用户的调用与权限边界。数值审美阈值为参考启发式，用户要求、期刊格式与科学准确性始终优先。

---

## 1. Flagship End-to-End Scientific Figure Prompt (v20 Steps 0–7)

### 中文版
> 请按 `academic-drawio-figures` (v20) 的 **Steps 0–7 科研制图工作流**为我的论文段落设计主图（按需只加载 `1–2` 个相关 `references/*.md`，不要一次性全量读取所有参考文档）：
> 1. **Step 0–1（证据提取与关系→视觉编码）**：从正文、公式、代码与真实实验日志中提取 `figure_spec`（`main_claim`、`evidence_refs`、实体与有向关系、相对基线的变化、数据来源 `provenance`、目标尺寸与媒介 `medium`、`asset_policy="hybrid_publication"` 或 `"vector_only"`、`complexity="flagship"` 及 `1–3` 个读者核心问题），并用 `python3 scripts/figure_design_planner.py validate-spec` 校验；按因果/结构关系用位置、尺度、方向、分组与色彩直接编码机理，**仅在确实代表模块、内存页或物理边界（`F1–F3`）时才画矩形框**。
> 2. **Step 2–3（真实参考图结构研习与 `2–3` 套异构构图对比）**：优先按**关系结构**（如条件路由、多尺度层级、跨层并行、时间线、多模态对齐）研习 `2–4` 张真实发表参考图（记录阅读路径、主次面积比、可借鉴编码与不可照搬的源论文内容）；设计 `2–3` 套**信息组织逻辑真正不同**的低保真构图候选（如 `global_plus_zoom`、`baseline_vs_intervention_evidence`、`object_trace_through_stages`，支持不等宽面板与局部放大，严禁只换配色的伪候选）。
> 3. **Step 4–5（四路语义资产规划与四层可编辑组装）**：用 `route-assets` 对每个对象分流：`exact_mechanism` 走原生几何/代码；`empirical_evidence` **只准使用真实观测数据/图像（严禁 AI 生成或静默伪造！）**；`symbolic_illustration` 检索同风格开源库并核验逐套/逐资产许可证（Iconify 统一图标集、SVG Repo/Bioicons 逐资产协议、SciDraw CC BY 4.0、Servier PPTX/PNG CC BY 4.0、用户已授权 BioRender），确需 AI 生成独立符号插图时必须用 `ai-prompt` 生成**透明背景、零文字、零数字、零坐标轴、零关系箭头**的单体素材并经 `add_asset_image` 嵌入，所有文字、公式与箭头一律用矢量代码绘制。
> 4. **Step 6–7（四轨分离审计与保约束迭代）**：分别运行并汇报 (a) `audit_semantic_graph` 结构图核验，(b) `validate_plot_data_provenance` + `audit_experimental_plot` 数据核验，(c) 减法解释力测试、`--audit-overlap` 与 `read_file` 实际目检，(d) `validate_drawio` / `verify_pdf_asset_policy` 导出与可编辑粒度核验；多轮修改时运行 `check-revision` 确保已确认的因果箭头与数据零丢失。

### English Version
> Use `academic-drawio-figures` (v20) **Steps 0–7** to design a flagship figure from my manuscript text (load only the `1–2` relevant `references/*.md` files for this task):
> 1. **Steps 0–1 (`figure_spec` IR & Relational Encoding)**: Extract `figure_spec` (`main_claim`, exact `evidence_refs`, `entities`, directed `relations`, baseline delta, empirical `data` provenance, `target_size`, `medium`, `asset_policy="hybrid_publication"` or `"vector_only"`, `complexity="flagship"`, and `1–3` `reader_questions`) and validate via `python3 scripts/figure_design_planner.py validate-spec`. Encode causal/mathematical relations via position, scale, direction, grouping, and color — using boxes only for true modules, memory pages, or semantic boundaries (`F1–F3`).
> 2. **Steps 2–3 (Real Reference Study & 2–3 Distinct Candidates)**: Study `2–4` real published reference figures matched first by *relational structure* (recording `reading_path`, `area_allocation`, `borrowable_encoding`, and `non_transferable_content`), then compare `2–3` composition candidates differing genuinely in `organization_logic` (`global_plus_zoom`, `baseline_vs_intervention_evidence`, `object_trace_through_stages`), allowing asymmetric panel widths and zoom insets.
> 3. **Steps 4–5 (4-Way Asset Plan & 4-Layer Editable Assembly)**: Route assets via `route-assets`: `exact_mechanism` → native code/geometry; `empirical_evidence` → verified user data only (**never** AI-generated or silently synthesized); `symbolic_illustration` → curated libraries with verified per-set/per-asset licenses (Iconify consistent family, SVG Repo/Bioicons per-asset license, SciDraw CC BY 4.0, Servier PPTX/PNG CC BY 4.0, or user-authorized BioRender), using `ai-prompt` for an isolated transparent-background **text-free / number-free / axis-free / arrow-free** asset only when libraries lack the object and image generation is available. Keep Semantic, Asset, Data, and vector Layout layers separable.
> 4. **Steps 6–7 (4-Track Audit & Revision Preservation)**: Run and report (a) `audit_semantic_graph`, (b) `validate_plot_data_provenance` + `audit_experimental_plot`, (c) Explanatory Subtraction Test, `--audit-overlap`, and `read_file` visual inspection, and (d) `validate_drawio` / `verify_pdf_asset_policy` (`editable_granularity`); preserve confirmed constraints across edits via `check-revision`.

---

## 2. Systems & DB Architecture / Mechanism Schematic Prompt (`U1–U10`, `F0–F3`, Semantics-Aware Routing)

### 中文版
> 请按 `academic-drawio-figures` (v20)（按需查阅 `references/prose-to-figure-playbook.md` 与 `references/design-laws-and-palette.md`）将以下系统/数据库论文机理绘制为可编辑原生 `.drawio` 图：
> - **单图单主线与具象追踪**：锁定单一机理主题，纯架构/机理图（§3–§5）不塞 §6 评测吞吐/加速比卡片；存储格式/页表/硬件数据通路（`U3`/`U6`/`U10`）必须给出与源码一致的位/字节标尺（`0B..128B`）、显式槽位索引（`V0→P2`）与单元素端到端高亮追踪。
> - **以字定框与四级印刷字号**：调用 `get_academic_print_style("steel_coral")`、`recommend_typography(canvas_w, slot, medium="paper")`（`7.8 / 7.0 / 6.3 / 5.8 pt`）与 `recommended_box_size(...)`，保证 `0` 文字擦边、正文 `#111111` 常规体、`0` 彩色 SaaS 顶栏、`0` 卡通符号（`★✓✗⚡`）。
> - **自适应外框（`F0–F3`）与语义连线（`edge_semantics`）**：物理硬件/节点边界用 `add_boundary_frame`（`depth <= 2`），时间线/字节条/纯逻辑流保持 `F0` 无框；数据流/控制流默认使用 `add_orthogonal_edge`（纯直线或 90° 正交折线），图拓扑/几何射线/三维投影显式标记 `edge_semantics="topology"|"geometry"|"projection"`。
> - **校验与导出**：运行 `audit_semantic_graph`、`--validate-and-export`（检查 3 层 `layered_audit`）、`exp_plot_toolkit.py --audit-overlap`，并用 `read_file` 目检 2× PNG。

### English Version
> Use `academic-drawio-figures` (v20) (load `references/prose-to-figure-playbook.md` and `references/design-laws-and-palette.md`) to build an editable `.drawio` systems/database schematic:
> - **Single-Story & Concrete Traceability**: Focus on one core mechanism (`0` §6 benchmark cards in §3–§5 schematics); for memory/wire/hardware mappings (`U3`/`U6`/`U10`), include exact bit/byte rulers (`0B..128B`), explicit slot indices (`V0→P2`), and a single concrete element traced end-to-end.
> - **Text-Driven Sizing & 4-Tier Print Typography**: Initialize `get_academic_print_style("steel_coral")`, `recommend_typography(canvas_w, slot, medium="paper")` (`7.8 / 7.0 / 6.3 / 5.8 pt`), and `recommended_box_size(...)` (`0` border-scraping cells, `#111111` Regular ink, `0` SaaS banners, `0` cute Unicode).
> - **Adaptive Framing (`F0–F3`) & Semantics-Aware Edges**: Reserve `add_boundary_frame` (`depth <= 2`) for physical/isolation boundaries and `F0` borderless for timelines/byte layouts; route pipelines via `add_orthogonal_edge` and mark true graph/ray/projection links with `edge_semantics="topology"|"geometry"|"projection"`.
> - **Audit**: Run `audit_semantic_graph`, `--validate-and-export` (`layered_audit`), `exp_plot_toolkit.py --audit-overlap`, and `read_file` visual inspection.

---

## 3. AI Mechanism & Multi-Panel Hybrid Composite Prompt (`U11–U15`, `hybrid_publication`)

### 中文版
> 请按 `academic-drawio-figures` (v20)（按需加载 `references/xin-da-ya-methodology-and-ai-archetypes.md` 与 `references/exp-plot-standards.md`）构建 **AI 机理图或多面板混合组图（`U11–U15`）**：
> - **几何同构机理**：残差/注意力运算用 `add_math_op_node` + `add_skip_arc` / `add_transformer_block`（`U11`）；多尺度张量用 `add_unet_paired_stage` / `add_tensor_volume_bar` 映射空间分辨率与通道数（`U12`）；对比学习用 `add_trapezoid_encoder` + `add_contrastive_matrix_grid`（`U13`）；条件 MoE 路由用 `add_moe_routing_fan` 显式画出 top-$k$ 权重与激活/静默专家分叉合并图（`U14`，经 `audit_semantic_graph` 核验）。
> - **真实数据隔离与混合出版策略（`asset_policy="hybrid_publication"`）**：所有流形（`plot_embedding_manifold_grid` / `plot_dense_3arm_tsne`）、训练动态（`plot_moe_routing_dynamics`）、皮层图、RSA 矩阵与归因图**必须绑定用户真实实验数据**（严禁在正式论文图中调用 `examples/demo_scientific_idioms.py` 合成演示数据，也严禁 AI 伪造实证图像！）；真实输入照片/显微图像/实证归因图通过 `add_asset_image(..., role="empirical_evidence", provenance="observed", target_dpi=300)` 或 `compose_hybrid_vector_figure` 拼入，保持全部文字、公式、坐标轴与箭头为可编辑纯矢量（`verify_pdf_asset_policy`）。

### English Version
> Use `academic-drawio-figures` (v20) (load `references/xin-da-ya-methodology-and-ai-archetypes.md` and `references/exp-plot-standards.md`) to construct an **AI mechanism schematic or multi-panel hybrid composite (`U11–U15`)**:
> - **Isomorphic Mechanism Geometry**: Encode math junctions via `add_math_op_node` + `add_skip_arc` / `add_transformer_block` (`U11`), multi-scale `[C, H, W]` evolution via `add_unet_paired_stage` / `add_tensor_volume_bar` (`U12`), contrastive pretraining via `add_trapezoid_encoder` + `add_contrastive_matrix_grid` (`U13`), and conditional MoE top-$k$ fork/merge routing via `add_moe_routing_fan` (`U14`, verified with `audit_semantic_graph`).
> - **Real-Data Isolation & `asset_policy="hybrid_publication"`**: Drive all manifold, routing-dynamics, cortical, RSA, and attribution panels strictly from **verified real experimental data** (never use `examples/demo_scientific_idioms.py` synthetic demos in real manuscript figures, and never AI-generate `empirical_evidence`!). Embed legitimate `>= 300 DPI` empirical images via `add_asset_image(..., role="empirical_evidence", provenance="observed")` or `compose_hybrid_vector_figure`, verifying vector text/axes/connectors and `editable_granularity` via `verify_pdf_asset_policy`.

---

## 4. Statistically Honest & Programmatically Audited Experimental Plots Prompt (`exp_plot_toolkit.py`)

### 中文版
> 请使用 `academic-drawio-figures` (v20)（查阅 `references/exp-plot-standards.md`）绘制并程序化校验实验数据图：
> 1. **双向统计诚实性（`validate_plot_data_provenance`）**：有原始重复观测值时用 `plot_raincloud_or_dot_box` 展示分布与样本点，配对实验用 `plot_paired_comparison` 或 `plot_paired_slopegraph`；**若只有汇总统计量（`mean ± std/SE/CI` 无原始样本点或无配对 ID），严禁伪造抖动散点、小提琴核密度或配对连线**，必须如实绘制区间/误差棒图！
> 2. **按变量性质选色（`select_variable_colormap`）**：与全篇共享 `set_paper_theme(...)`；按变量性质（`"categorical"` / `"sequential"` / `"diverging"` / `"cyclic"`）选用 Crameri / Okabe-Ito 色盘并通过 `audit_colormap_cvd_and_luminance`（严禁 `jet`/rainbow）；散点气泡一律用 `encode_bubble_area` 按面积缩放，密集标注调用 `place_non_overlapping_labels`。
> 3. **三轨数值与零重叠校验**：导出前调用 `audit_experimental_plot(fig, expected_data=...)` 核验曲线/柱高数值、坐标轴单位与视觉清晰度，导出后运行 `exp_plot_toolkit.py --audit-overlap` 与 `read_file` 目检。

### English Version
> Use `academic-drawio-figures` (v20) (load `references/exp-plot-standards.md`) to plot and programmatically audit experimental results:
> 1. **Two-Way Statistical Honesty (`validate_plot_data_provenance`)**: Unmask raw observations via `plot_raincloud_or_dot_box` and paired tasks/subjects via `plot_paired_comparison` or `plot_paired_slopegraph` when raw arrays exist; **when only summary stats (`mean ± std/SE/CI`) exist, strictly refuse to fabricate raw scatter jitter, violins, or fake paired trajectories**!
> 2. **Variable-Driven Crameri Color (`select_variable_colormap`)**: Lock whole-paper theme via `set_paper_theme(...)`, select colors by variable kind (`"categorical"`, `"sequential"`, `"diverging"`, `"cyclic"`), pass `audit_colormap_cvd_and_luminance` (`0` `jet`/rainbow), scale bubbles by area (`encode_bubble_area`), and solve dense labels via `place_non_overlapping_labels`.
> 3. **Programmatic Plot Audit**: Verify plotted arrays, axis units, and visual clarity via `audit_experimental_plot(fig, expected_data=...)`, then run `exp_plot_toolkit.py --audit-overlap` and `read_file` inspection.

---

## 5. Auxiliary Fast-Path (`complexity="auxiliary"`) & Multi-Turn Revision Prompt (`PaperBanana-Interact`)

### 中文版
> - **辅助小图快速通道（`complexity="auxiliary"`）**：本图为简单辅助示意图，请在 `figure_spec` 中设 `complexity="auxiliary"`，直接走 **1-候选快速通道**（无需起草 3 套候选草图，也绝不堆砌无关的三维等轴测装饰原语），保持极简清晰并通过 `audit_semantic_graph` 与零重叠检查。
> - **多轮保约束局部修改（`PaperBanana-Interact`）**：仅执行我本次要求的局部修改（如替换某图标、调整面板宽度比或适配 `medium="talk"|"social_mobile"`），将其余已确认实体、有向因果箭头、术语与数据来源写入 `revision_constraints.preserve`，修改后运行 `python3 scripts/figure_design_planner.py check-revision prev_spec.json next_spec.json` 与 `audit_semantic_graph`，确保零结构漂移。

### English Version
> - **Auxiliary Figure Fast-Path (`complexity="auxiliary"`)**: Set `complexity="auxiliary"` in `figure_spec` to use the **1-candidate fast-path** (skip 3-candidate drafting and omit decorative 3D/isometric primitives), keeping minimal crisp geometry verified by `audit_semantic_graph` and zero-overlap checks.
> - **Constraint-Preserving Local Iteration (`PaperBanana-Interact`)**: Apply only the requested local change (e.g., swapping an icon, adjusting panel ratios, or adapting to `medium="talk"|"social_mobile"`), lock previously confirmed entities, causal arrows, terminology, and data provenance in `revision_constraints.preserve`, and run `python3 scripts/figure_design_planner.py check-revision prev_spec.json next_spec.json` + `audit_semantic_graph` to guarantee zero structural drift.

---

## 6. Isolated Text-Free / Arrow-Free Symbolic AI Asset Prompt (`figure_design_planner.py ai-prompt`)

Use **only** for `role="symbolic_illustration"` objects absent from curated icon/scientific libraries (never for `empirical_evidence` or `exact_mechanism`):

```bash
python3 scripts/figure_design_planner.py ai-prompt \
  --object " Two-photon microscope objective above mouse cranial window" \
  --structures "objective lens barrel,immersion droplet,coverslip ring" \
  --view-angle "front-isometric" \
  --style "clean scientific line-and-tint" \
  --background "transparent"
```
> **Hard Prompt Guardrails**: Standalone isolated object on a clean transparent background, `>= 300 DPI`, restrained technical line-and-tint styling. **STRICTLY NO text, NO letters, NO numbers, NO coordinate axes, NO scale bars, and NO relationship arrows.** Verify anatomy against the returned `semantic_checklist`, embed via `DrawioBuilder.add_asset_image(..., role="symbolic_illustration", provenance="generated")`, and add all labels/arrows in editable vector code.

---

## 7. Multi-Agent `/swarm` v20 4-Track & 3-Tier Verification Rubric

```markdown
### v20 Figure Verification Rubric (4 Separated Tracks · 3 Severity Tiers)
1. **Track A — Scientific Structure (`scientific_correctness` Hard Gate)**:
   - `validate_figure_spec` passes (1–3 `reader_questions` answered; 2–4 real refs & 2–3 distinct candidates for `flagship`, or 1-candidate fast-path for `auxiliary`).
   - `audit_semantic_graph(xml_source, expected_spec)` confirms 100% node coverage, directed edge polarity, fork/merge branches, and preserved `revision_constraints` (`check_revision_preservation`).
2. **Track B — Experimental Numbers & Provenance (`scientific_correctness` Hard Gate)**:
   - Zero `demo_scientific_idioms.py` synthetic data in production manuscript figures; `0` AI-generated `empirical_evidence` assets.
   - `validate_plot_data_provenance` passes (unmasks raw values when present; blocks summary-to-raw scatter/violin/paired fabrication when summary-only).
   - `audit_experimental_plot(fig, expected_data)` passes `numeric_fidelity`, `text_and_units`, and `visual_clarity`.
3. **Track C — Readability & Visual Expression (`readability_and_integrity` Hard Gate + `style_and_composition` Advisory)**:
   - Passes `audit_pdf_zero_overlap` (`--audit-overlap`), Gate 20 (`element_overlap_warning == False`), and Gate 17 (`0` severe crowded cells; `>= 5.5–5.8 pt` print floor, or `audit_mobile_and_talk_readability` for `talk`/`social_mobile`).
   - Passes the Explanatory Subtraction Test, variable-driven Crameri CVD check (`audit_colormap_cvd_and_luminance`), semantics-aware edge check (`edge_semantics`), and actual `read_file` visual inspection.
4. **Track D — Export Policy & Editable Granularity**:
   - Passes `validate_drawio` and `verify_pdf_asset_policy` under active `asset_policy` (`"hybrid_publication"` `>= 300 DPI` + vector text/axes/edges, or `"vector_only"` `0` `/Image` XObjects).
   - Honestly records `editable_granularity` (`"object_level_hybrid"` vs. `"full_vector_paths"`), `renderer="toolkit_svg"`, and `visual_review` status.
```
