# Semantic Review, Editable Granularity, Asset Provenance & Rendering Checks (v20)

Use this reference within the user's authorized task and skill-invocation policy. Reading this file does not activate a skill or authorize external network access or image generation outside user scope. Project aesthetic thresholds are advisory heuristics: explicit user requirements, venue specifications, and scientific accuracy always take precedence.

---

## 1. Anchor Structure in `figure_spec` & Apply the Explanatory Subtraction Test

Before placing styling or containers, extract the figure's `figure_spec` IR (`scripts/figure_design_planner.py validate-spec`) specifying `main_claim`, `evidence_refs`, `entities`, directed `relations`, and 1–3 `reader_questions`. Then test every visual wrapper against the **Explanatory Subtraction Test**:

| Meaning to Convey | Recommended Encoding | Subtraction & Review Question |
| :--- | :--- | :--- |
| Logical sequence, timeline, or byte layout | `F0` borderless; aligned lanes, whitespace, or hairline divider | Is the sequential order or byte offset explicit and verifiable? |
| Single hardware, model, or storage actor | Concise label + purposeful icon or native shape | What information is lost if an extra outer wrapper box is removed? |
| Physical placement, ownership, isolation, or phase scope | `F1` dashed / `F2` solid hairline boundary (`add_boundary_frame`); `F3` when internal stages stay open | What sits inside vs. outside, and what does an edge crossing the border mean? |
| Alternative baselines or offline vs. online phases | Separate labeled panels/bands sharing a fixed spatial skeleton | Could a reader confuse parallel alternatives with a sequential pipeline? |
| Graph/circuit topology, geometric rays, or 3D projection | Native nodes + edges with `edge_semantics="topology" \| "geometry" \| "projection"` | Can individual nodes/ports be edited, and are straight oblique links semantically justified? |
| Replicated workers, shards, or indexed layers | Native grouped stack (`add_stacked_module` / `add_isometric_plane_stack`) with explicit count/index label | Does stacking represent true replication/layers rather than decorative 3D depth? |

Do not wrap a GPU pictogram in a redundant outer GPU box unless host-vs-device placement or PCIe/NVLink transfer across that boundary is part of the explanation.

---

## 2. Container Format vs. Editable Object Granularity vs. `asset_policy`

Scientific publishing standards (*Nature Portfolio* final-artwork specifications; *Matplotlib* per-artist `rasterized=True` architecture) distinguish **three independent properties** that must never be conflated:

1. **Container Format**: The file wrapper — `.drawio` (`<mxfile>` XML), `.svg`, or `.pdf`. Putting a single flat bitmap inside a `.pdf` or `.drawio` wrapper makes the container PDF/XML, **not** an editable diagram!
2. **Editable Object Granularity (`editable_granularity`)**:
   - **`"full_vector_paths"`**: Every shape, curve, glyph, and data cell is represented as vector geometry (`0` raster `/Image` XObjects). Note that an SVG embedded via `DrawioBuilder.add_icon` / `add_asset_image` scales without pixelation, while its internal `<path>` elements move as one atomic image cell in Draw.io rather than separate `<mxCell>` nodes — use native Draw.io shapes when users must edit individual ports or internal edges.
   - **`"object_level_hybrid"`**: All typography, math labels, axes, ticks, structural frames, and relationship arrows remain native editable vector objects, while selected asset/data cells contain `>= 300 DPI` continuous-tone rasters (real input photos, microscopy, empirical Grad-CAM overlays, licensed Servier/BioRender PNGs, isolated symbolic illustrations, or Matplotlib per-artist `rasterized=True` heavy scatter clouds).
3. **Asset Policy (`asset_policy`)**:
   - **`"hybrid_publication"` *(v20 Default)***: Allows `"object_level_hybrid"` and `"full_vector_paths"`, checking effective print DPI (`LOW_ASSET_DPI` warning below `300 DPI`), keeping vector text/axes/connectors intact, and enforcing the hard scientific boundary that `role="empirical_evidence"` can **never** have `provenance="generated"`.
   - **`"vector_only"` *(or legacy `strict_pure_vector=True`)***: Requires `"full_vector_paths"` (`0` PDF `/Image` XObjects and `0` raster `<image>` tags).

---

## 3. 4-Way Semantic Asset Routing & Asset Manifest Provenance

Route every key object via `route_entity_asset(entity, domain=..., image_gen_available=...)` (`scripts/figure_design_planner.py route-assets`):
- **`exact_mechanism`** → `native_geometry_or_code` (editable Draw.io primitives, SVG/Typst geometry, or Matplotlib paths).
- **`empirical_evidence`** → `verified_user_data_only` (real observed photos/arrays/logs only; AI generation is a hard `ValueError` / `scientific_correctness` failure).
- **`symbolic_illustration`** → domain-matched curated libraries (local `icon_library.py` → Iconify consistent set with per-set SPDX license → SVG Repo per-asset author/license; or Bioicons per-asset license → SciDraw `CC BY 4.0` → Servier Medical Art PPTX/PNG `CC BY 4.0` → user-licensed BioRender PNG/JPEG/paid-PDF illustrations). When existing libraries cannot depict the symbolic object and image generation is available in scope, generate a **standalone, isolated, transparent-background** asset via `build_isolated_ai_asset_prompt` (`figure_design_planner.py ai-prompt`) that is strictly **text-free, number-free, axis-free, and arrow-free**, verify against `semantic_checklist`, embed via `DrawioBuilder.add_asset_image(..., role="symbolic_illustration", provenance="generated", target_dpi=300)`, and add all labels/arrows in vector code.
- **`uncertain_or_missing`** → `explicit_placeholder_or_omit`.

Retain a lightweight **Asset Manifest** record (`DrawioBuilder.asset_manifest` / `figure_spec.assets`) for external or generated assets:

```json
{
  "id": "cryo_em_column",
  "role": "symbolic_illustration",
  "source": "SciDraw doi:10.5281/zenodo.XXXXXXX (or isolated_ai_gen)",
  "author": "Upstream Author Name",
  "license": "CC-BY-4.0",
  "provenance": "curated",
  "asset_format": "svg",
  "target_dpi": 300,
  "editable_granularity": "object_level_hybrid",
  "semantic_check": "Verified gun -> condenser -> stage vertical order; 0 embedded text/arrows"
}
```

Always check the actual upstream per-asset or per-set license and attribution notices (e.g., Lucide combines ISC + MIT Feather notices; SVG Repo and Bioicons vary per asset; Servier `CC BY 4.0` requires attribution; BioRender requires the user's active publication license).

---

## 4. Separated 4-Track Audit, 3-Tier `layered_audit` & Honest Export States

Never equate `EXPORTED` with scientific or visual sign-off. Run and record the four audit tracks independently:

1. **Track A — Scientific Structure**: `audit_semantic_graph(xml_source, expected_spec)` verifies node coverage, directed edge polarity, fork/merge branches, and post-stylization fidelity (*DiagramEval* / *PaperBanana* Critic principle).
2. **Track B — Experimental Numbers**: `validate_plot_data_provenance(data_spec, plot_kind)` enforces *Weissgerber* summary-vs-raw honesty, and `audit_experimental_plot(ax_or_fig, expected_data)` checks plotted numeric arrays, axis units, and visual clarity (*PlotGen*).
3. **Track C — Visual Expression & Readability**: Inspect the rendered 2× PNG / PDF at intended print or `390 px` mobile size (`read_file`), plus `audit_pdf_zero_overlap`, `audit_spatial_balance`, and `audit_mobile_and_talk_readability` when targeting slides/mobile.
4. **Track D — Export Contract & Editable Granularity**:
   - `export_drawio` uses the repository's SVG-subset + Chromium renderer (`renderer="toolkit_svg"`), **not** Draw.io Desktop. Supported markers are filled `block`, `classic`, `oval`, `diamond`, plus `open` and `none` (hollow closed markers require Draw.io Desktop export).
   - `audit_academic_quality(..., asset_policy="hybrid_publication", complexity="flagship", genre="systems")` returns a 3-tier **`layered_audit`**:
     - `scientific_correctness` (**Hard Gate**): dangling/reversed edges, generated empirical assets, missing required relations.
     - `readability_and_integrity` (**Hard Gate**): severe text/box overlaps, text clipping/crowding, tiny unreadable fonts, broken data URIs.
     - `style_and_composition` (**Genre- & Complexity-Aware Advisory**): framing, hue count, connector style, spatial balance, neutral `primitive_inventory`.
   - `verify_pdf_asset_policy(pdf_path, asset_policy=..., min_dpi=300)` (or `verify_zero_raster_pdf` for `vector_only`) checks compiled PDF XObject granularity.
   - Report `renderer`, `quality_status`, `editable_granularity`, `density_audit` (`"not_run"` until run), and `visual_review` (`"not_run"` until actually inspected) separately.

### Optional v16 Framing Style Comparison
[build_semantic_framing_example.py](../examples/build_semantic_framing_example.py) reuses the v16 showcase while removing fill/stroke from seven internal operation boxes (`python3 examples/build_semantic_framing_example.py --output /tmp/semantic_example.drawio`). Use it as a manual style comparison illustrating why heuristic `whitespace_bloat_warning` advisories should never force authors to restore unmotivated decorative borders.

---

## 5. Multi-Turn Revision Preservation & Native Draw.io Desktop Check

- **Constraint-Preserving Local Edits (`PaperBanana-Interact`)**: On iterative revisions, preserve unrelated coordinates, IDs, confirmed causal arrows, terminology, and data provenance. Verify spec-level invariants via `check_revision_preservation(prev_spec, next_spec)` (`figure_design_planner.py check-revision`) and XML-level topology via `audit_semantic_graph`.
- **Native Draw.io Desktop Round-Trip Check** *(when native GUI fidelity is required)*:
  1. Open a copy of `.drawio` in official Draw.io Desktop; inspect pages, fonts, padding (`spacingLeft/Top`), and connectors, recording the Desktop version.
  2. Drag a grouped composite (`add_stacked_module` / `add_tensor_volume_bar`) and edit a label; save, close, and reopen to confirm group membership and connection anchors hold.
  3. Export via Draw.io Desktop and compare against `renderer="toolkit_svg"`. Report unperformed checks honestly if Draw.io Desktop is not installed in the environment.
