# Reusable Prompt Templates for Academic Figures & Experimental Plots (v15 — Authentic Academic Print, Single-Story Cognitive Budget, Fine-Grained 4-Tier Typography, Borderless Framing & 18-Gate Pure-Vector Standard)

Copy and adapt these prompts when instructing an agent (single-agent or `/swarm`) to start from **Prose-to-Figure Archetype Selection (`U1–U10`) + Single-Story Scope + Multi-Engine Routing**, build **non-cartoon, borderless-by-default, uncluttered** native Draw.io diagrams using **v15 primitives (`62` `add_*` helpers + `get_academic_print_style()` + `recommend_typography()` + `recommended_box_size()` + `estimate_text_box_fit()`)** and **3-Tier pure-vector icons (`131` local + `fetch_iconify_svg.py` + `add_stacked_module`)**, lock one whole-paper color theme across all Draw.io diagrams and Matplotlib plots, and enforce **`18/18` Draw.io audit gates + `audit_figure_density` + `audit_paper_color_harmony`** with `0` raster `/Image` XObjects.

---

## 1. Architecture & Explanatory Mechanism Diagram Prompt (v15 — Single-Story, 4-Tier Typography, Anti-Crowding, Borderless Academic Print)

### 中文版
> 请激活 `academic-drawio-figures` skill (v15)，根据我给出的论文正文段落与核心机制，绘制**顶会印刷质感、无卡通感、单图单主线、零撑框、默认无框（Borderless-by-Default）**的可编辑原生 Draw.io 图（`.drawio` XML + 2× 预览 PNG 视觉把关，确认无误后再导出 100% 纯矢量 PDF；先参考 `references/top-venue-composition-and-typography-study.md`、`references/anti-cartoon-aesthetic-calibration.md`、`examples/v14_borderless_showcase.png`、`examples/v14_icon_gallery.png`、`references/icon-sources-and-tool-comparison.md` 与 `references/prose-to-figure-playbook.md`）：
> 0. **第 0 步——单图单主线（Law 16）、图型选择（`U1–U10`）与引擎路由**：
>    - 先锁定本图只回答**一个核心机理问题**，**严禁把 §6 实验加速比/吞吐结果卡片（如 `GB/s`、`QPS`、`NIAH`、`ΔPPL`、`vs cuBLAS`）塞进设计图！**（仅保留 `128B`、`32 lanes`、`1024-elem` 等结构不变量）；双栏架构图目标 `60–120` 词（上限 `<= 180` 词、`<= 10.5 w/in²`、`<= 16` 主模块、`0%` 三行卡片），单栏 `<= 95` 词 / `<= 8` 主模块；若内容超出预算，立刻拆分为两张专注小图！（Gate 18 `information_overload_warning == False`）
>    - 按 `U1–U10` 选定图型并确认最优引擎（`12–30+` 复杂拓扑优先 `D2 --layout=tala`，代码维护密集网格可用 `HTML/CSS Grid → PDF`，数学/形式树可用 `Typst + CeTZ/Fletcher`，定量图表一律 `exp_plot_toolkit.py`）。
> 1. **精细四级印刷字号 + 以字定框（Law 17 — 彻底杜绝文字撑到框边！）**：
>    - 调用 `TY = recommend_typography(canvas_w, slot)` 严格落实 **4 级印刷字号（`T1 7.8pt / T2 7.0pt / T3 6.3pt / T4 5.8pt`，子图标题 `6.8pt`，档差 `>= 1.2pt`，离散档位 `<= 4`）**——双栏 `880px→7.0in` 对应 **`13.5 / 12.0 / 11.0 / 10.0 px`**，单栏 `440px→3.33in` 对应 **`14.5 / 13.0 / 11.5 / 10.5 px`**；
>    - 每个部件严控字数与行数：区标题 `1` 行（`2–4` 词）、主模块框 **`1–2` 行（严禁 `>= 3` 行！`2–5` 词，“粗体名词 + 浅灰机制短标签”）**、微槽位 `1` 行（`1–2` 词）、边标注 `1` 行（`1–3` 词配白底光晕）；
>    - **画框前一律调用 `recommended_box_size(text, font_size, bold=, icon_w=, compact=)` 与 `estimate_text_box_fit(...)`**：主模块锁定 `h_fill <= 0.72`、`v_fill <= 0.70`、`h_pad >= 10px`、`v_pad >= 7px`（`12/11px` 两行卡高度须 **`>= 38–42px`**，严禁 `27px` 压扁！），微槽位 `h_fill <= 0.78`、`v_fill <= 0.75`（Gate 17 `text_crowding_warning == False`，`0` 处撑框！）。
> 2. **默认无框（Law 13）+ 黄金呼吸密度（Law 12）+ 防卡通印刷质感（Law 15）**：
>    - 用 `AP = get_academic_print_style("steel_coral")` + `add_borderless_zone` + `add_clean_section_header(rule="bottom")` + `add_divider_line` + 锐角 `add_stacked_module` 组织层次，区间留 `18–28 px` 开放白廊，将前景覆盖率控制在 **Goldilocks 舒适区 `0.42–0.76`**（既不空洞 `< 0.38`，更不塞成 `> 0.88` 窒息文字墙！）；
>    - 0 彩色圆角 SaaS 顶栏、`rounded=0`（软节点 `arcSize <= 4`）、`0.85 px` `#1F2937` 墨线、`#111111` 常规体正文、`end_size = 4.5` 紧凑箭头、0 卡通 Unicode（`★✓✗⚡`）（Gate 15 `border_spam_warning == False`、`depth <= 2`；Gate 16 `cartoon_look_warning == False`、`cartoon_score == 0`）。
> 3. **三层纯矢量图标（Law 14）+ FastLanes 具象追踪（Law 11）+ 18 项门禁终检**：
>    - 图标遵循 Tier 1 本地 `131` 枚（优先 Category 10 细线科研/堆叠图标）→ Tier 2 `scripts/fetch_iconify_svg.py --role ink --stroke-width 1.15 --drawio-style` → Tier 3 `add_stacked_module` / `make_stacked_layer_svg`；存储格式/硬件图严格配齐精确位/字节标尺、具象索引网格、单元素端到端高亮追踪与显式偏移虚线箭头；
>    - 锁定全篇唯一 `set_paper_theme("<theme>")` + 单图 `<= 2` 色相；`(a)/(b)/(c)` 居中置于子图**正下方**；全部通过 `drawio_toolkit.py` **18/18 项门禁**（含 Gate 14–18 全部 `False`）、`exp_plot_toolkit.py --audit-density`（`PASS`）及 **`0` 光栅 `/Image`** 校验。

### English Version
> Activate `academic-drawio-figures` (v15) to design **authentic top-venue academic-print, single-story, zero-crowding, borderless-by-default** Draw.io diagrams directly from my manuscript prose (inspect `references/top-venue-composition-and-typography-study.md`, `references/anti-cartoon-aesthetic-calibration.md`, `examples/v14_borderless_showcase.png`, `examples/v14_icon_gallery.png`, `references/icon-sources-and-tool-comparison.md`, and `references/prose-to-figure-playbook.md` first; output editable `.drawio` XML + 2× Retina `preview_*.png` first, and export 100% pure-vector PDFs only after visual sign-off):
> 0. **Step 0 — Single-Story Scope (Law 16), Archetype (`U1–U10`) & Engine Routing**:
>    - Lock **ONE core structural thesis** per figure. **NEVER embed §6 evaluation result cards (`GB/s`, `QPS`, `NIAH`, `ΔPPL`, `vs cuBLAS`) in §3–§5 design figures** (keep mechanism invariants only). Stay inside empirical cognitive budgets — 2-col Arch: `60–120` target words (`<= 180` cap, `<= 10.5 w/in²`, `<= 16` primary modules, `0%` `>= 3`-line cards, `0` eval hits); 1-col Arch: `<= 95` words, `<= 8` primary; split mega-figures cleanly (`information_overload_warning == False`).
>    - Match `U1–U10` and verify Draw.io v15 vs. `D2 --layout=tala` / `HTML-CSS→PDF` / `Typst-CeTZ` / `exp_plot_toolkit.py`.
> 1. **Fine-Grained 4-Tier Printed Typography & Text-Driven Box Sizing (Law 17 — Zero Border Scraping!)**:
>    - Call `TY = recommend_typography(canvas_w, slot)` for **4-tier printed scale (`7.8 / 7.0 / 6.3 / 5.8 pt`, subcaption `6.8 pt`, spread `>= 1.2 pt`, `<= 4` tiers)** — e.g., `13.5 / 12.0 / 11.0 / 10.0 px` on `880 px → 7.0 in`, or `14.5 / 13.0 / 11.5 / 10.5 px` on `440 px → 3.33 in`.
>    - Enforce per-component budgets (`1`-line headers `2–4` words; `1–2`-line primary cards `2–5` words, hard cap `2` lines; `1`-line micro-slots `1–2` words; `1`-line edge labels `1–3` words). Size EVERY box bottom-up via **`recommended_box_size(...)`** and **`estimate_text_box_fit(...)`**: primary `h_fill <= 0.72, v_fill <= 0.70, h_pad >= 10 px, v_pad >= 7 px` (`>= 38–42 px` tall for 2-line cards); compact micro-slots `h_fill <= 0.78, v_fill <= 0.75` (`text_crowding_warning == False`, `0` severe cells).
> 2. **Borderless-by-Default (Law 13), Goldilocks Density (Law 12) & Anti-Cartoon Print (Law 15)**:
>    - Build with `AP = get_academic_print_style("steel_coral")` + `add_borderless_zone` + `add_clean_section_header(rule="bottom")` + `add_divider_line` + sharp `add_stacked_module`, leaving `18–28 px` open corridors in the **Goldilocks foreground band `0.42–0.76`**. Zero colored SaaS header bars, `rounded=0` (`arcSize <= 4` max), `0.85 px` `#1F2937` strokes, `#111111` Regular ink, `end_size=4.5`, zero cute Unicode (`★✓✗⚡`) (`border_spam_warning == False`, `cartoon_look_warning == False`, `cartoon_score == 0`).
> 3. **3-Tier Pure-Vector Icons (Law 14), FastLanes Traceability (Law 11) & 18-Gate Audit**:
>    - Source icons via Tier 1 local `131` (`icon_library.py`, Category 10 fine-line) → Tier 2 `scripts/fetch_iconify_svg.py --role ink --stroke-width 1.15 --drawio-style` → Tier 3 `add_stacked_module` / `make_stacked_layer_svg`. Include struct-verified bit/byte rulers & index grids for `U3`/`U6` figures. Lock ONE `set_paper_theme(...)` with `<= 2` hues, bottom-centered `(a)/(b)` subcaptions, **18/18 Draw.io gates PASS**, `exp_plot_toolkit.py --audit-density` PASS, and **`0` `/Image` XObjects**.

---

## 2. Whole-Paper Experimental Plot Unification & Anti-Whitespace Audit Prompt (v15 — Matplotlib)

> 请激活 `academic-drawio-figures` skill (v15) 的全篇统一色系与高信息密度实验图规范（`scripts/palette_themes.py` + `scripts/exp_plot_toolkit.py` + `references/exp-plot-standards.md` + `references/color-themes.md`）：
> 1. **与架构图/机制图共享同一主题（零色系割裂 / 零饱和度断层）**：在所有实验绘图脚本顶部显式调用与 Draw.io 图**完全相同的 `set_paper_theme("<theme>")`**，直接使用派生自同一 6 级色阶的 `EXP_PALETTE`（柱面用柔和 `bar` 色，细曲线用深一档 `*_line` 色，多系列比较从 12 色族 `get_series_cycle(n)` 取色），**严禁刺眼霓虹色或跨图色盘割裂**。
> 2. **全篇锁定的方法–颜色注册表 + 四通道突出重点**：基线固定用中性 `slate`（`baseline_dark`/`baseline_mid`），失效/退化基线用低饱和 `red`/`coral`（`alert_primary`/`alert_secondary`），本文方法固定用 `blue`/`teal`（`ours_primary`/`ours_secondary`，绝不跨图变色，绝不用红色画本文方法）；结合实线加粗 `lw=2.0` + 最高 `zorder` + 无边框加速比标注与 `↑ better` 方向提示。
> 3. **紧致布局、底部子图标题与像素密度门禁**：双栏多子图高度压紧至 **`2.0–2.45 in`**（告别 `3.0 in` 空洞高图），调用 `apply_tight_academic_layout(...)` 与 `tighten_ylim(...)`（上留白锁定在峰值的 `1.12–1.20×`），**严禁把 `(a)/(b)/(c)` 放在子图顶部**（统一底部居中，`top_subcaption_warning == False`），严禁不对称多行子图图例（统一单行顶部共享图例或嵌入空白象限）；全部通过 `save_and_audit_exp_pdf` 的 `0` 光栅校验、`exp_plot_toolkit.py --audit-density`（`PASS`）以及 `audit_paper_color_harmony(...)` 全篇和谐度审计（`contrast_shock_warning == False`、`0` 霓虹异常点）。

---

## 3. Multi-Agent `/swarm` Visual Gate & Whole-Paper Harmony Rubric (v15 — 18-Gate Standard)

```markdown
### Strict v15 Single-Story, 4-Tier Typography, Anti-Crowding, Academic Print, Borderless, Harmony & Pure-Vector Audit Gate
1. **Single-Story Scope & Anti-Information-Overload (`Gate 18: information_overload_warning == False`)**: One clear thesis per figure (`<= 180` visible words / `<= 10.5 w/in²` / `<= 16` primary boxes for 2-col arch; `<= 95` / `<= 8` for 1-col; `<= 360` / `<= 15.0 w/in²` for auto-detected bit-grids); `<= 12%` (ideal `0%`) `>= 3`-line cards; **`<= 1` (ideal `0`) §6 eval-metric hits** (`GB/s`, `QPS`, `NIAH`, `ΔPPL`, `cuBLAS`).
2. **Fine-Grained 4-Tier Typography & Zero Text Crowding (`Gate 17: text_crowding_warning == False`)**: Every bordered/filled leaf box (including `role="decor"`) sized via `recommended_box_size()` / `estimate_text_box_fit()` — **`0` severe border-scraping cells** (`h_fill <= 0.85, v_fill_wrap <= 0.82, v_pad >= 2px, h_pad >= 4px`; ideal `<= 0.72/0.70`, `>= 38–42px` tall for 2-line cards); distinct 4-tier printed scale (`7.8 / 7.0 / 6.3 / 5.8 pt`, spread `>= 1.2 pt`, `<= 4–5` discrete tiers, floor `>= 5.5 pt`).
3. **Authentic Academic Print / Anti-Cartoon Gate (`Gate 16: cartoon_look_warning == False`, `cartoon_score == 0`)**: Built with `get_academic_print_style()` — `0` colored SaaS header bars (`add_clean_section_header`), sharp `rounded=0` (`arcSize <= 4` max), hairline `0.85 px` `#1F2937` strokes (`<= 30%` chromatic), pure `#111111` Regular body text (`<= 35%` bold headings), compact `end_size=4.5` arrowheads, and `0` cute Unicode (`★✓✗⚡`).
4. **Borderless-by-Default & Goldilocks Breathing Density (`Gate 15: border_spam_warning == False`, `Gate 14: whitespace_bloat_warning == False`)**: Logical grouping uses `add_borderless_zone`, `add_clean_section_header`, and `add_divider_line` (`max_border_nesting_depth <= 2`, target `0–1`); foreground lands in **Goldilocks `0.42–0.76`** (open `18–28 px` white corridors, neither hollow `< 0.38` nor suffocating `> 0.86`); `exp_plot_toolkit.py --audit-density` PASS.
5. **Prose-to-Figure Archetype Match, FastLanes Traceability & 3-Tier Icons**: Matched to `U1–U10` (or routed cleanly to D2+TALA / HTML-CSS→PDF / Typst-CeTZ / Matplotlib); struct-verified bit/byte rulers & index grids for `U3`/`U6`; fine-line Tier 1 (`131` icons) / Tier 2 (`fetch_iconify_svg.py`) / Tier 3 (`add_stacked_module`, `make_stacked_layer_svg`).
6. **Whole-Paper Theme Lock, Strict `<= 2` Hues & 18-Gate 0-Raster Sign-Off**: Same `set_paper_theme("<theme>")` across Draw.io & Matplotlib (`audit_paper_color_harmony` PASS, `contrast_shock_warning == False`), bottom-centered `(a)/(b)/(c)` subcaptions, `validate_drawio() == []`, **all `18/18` Draw.io gates `False`**, and strictly **`0` `/Image` XObjects** (`fitz` + raw bytes) across all figures and compiled PDFs.
```
