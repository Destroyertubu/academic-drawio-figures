# Semantic review, editable symbols, and rendering checks

Use this reference only within the user's authorized task and skill-invocation policy. It does not activate a skill or authorize network access. Preserve the existing U1–U10 workflow, F0–F3 framing choices, and local icon library. Numerical style targets are project heuristics: user constraints, publication format, and accurate semantics take precedence. They are not conference requirements or evidence of acceptance probability.

## Decide what the figure says before adding decoration

State the question the figure answers, its reading order, and what each arrow and boundary means. Keep alternatives visibly distinct from sequential stages. A boundary must identify what it contains/excludes and what crossing it means; nesting for decoration adds no such information.

| Meaning to convey | Starting layout | Review question |
| :--- | :--- | :--- |
| Logical sequence, timeline, or byte layout | F0; aligned elements, whitespace, or a divider | Is the order meaningful and labeled? |
| One GPU, graph, model, or storage component | Short label plus useful icon/native symbol | Does an extra frame convey anything beyond the component itself? |
| Physical placement, ownership, isolation, or execution scope | F1/F2 named domain; F3 when internal stages stay open | What is inside/outside, and what does an edge crossing mean? |
| Alternative methods or offline/online phases | Separate labeled panels or bands | Could a reader mistake the alternatives for a pipeline? |
| Graph/network topology or data fields that matter | Native nodes/edges or a small grid | Can the relevant parts be edited and connected individually? |
| Replicated workers or layers | A few grouped layers with count/role label | Is the stack a collection, rather than an unsupported execution order? |

Do not add an outer GPU box solely because a GPU pictogram is present. Retain a meaningful GPU/host boundary when placement or transfer is part of the explanation. A small edit should preserve unrelated coordinates, sizes, IDs, connectors, and label positions; change the local geometry needed for the request, then inspect adjacent elements.

### Optional v16 framing comparison

[build_semantic_framing_example.py](../examples/build_semantic_framing_example.py) reuses the existing v16 showcase and removes only the fill/stroke from seven operation components. Device boundaries, buffers, maps, queues, labels, geometry, and edges are retained. From the skill directory:

```bash
python3 examples/build_semantic_framing_example.py --output path/to/semantic_example.drawio
```

This is a manually reviewable style comparison, not evidence that every audit gate passes or a benchmark of generated figures. Its `whitespace_bloat_warning` can reflect lower estimated occupancy after removing operation boxes. Inspect the actual result and document the decision; do not restore decorative frames merely to clear that warning.

## Select a symbol and record its provenance

Use an icon only if it improves recognition, with a short label. Reuse a suitable local icon, or compose a few native circles, lines, rectangles, grid cells, or storage/device shapes. Native composition may precede optional online searching and is not restricted to stacks. Group parts that should move together without hiding the editable mechanism.

An SVG embedded as an image cell is scalable and replaceable; its internal paths are not separate native draw.io cells. Use native shapes when editing individual nodes, ports, or fields matters. Use stacks for actual layers/replicas, not as a universal symbol for unfamiliar concepts.

For an external asset, retain a record such as this (illustrative fields; verify the selected asset and revision):

```text
Asset: generic CPU symbol
Source: official collection URL / asset identifier
Revision: tag, commit, or retrieval date
License: exact identifier + retained LICENSE/NOTICE path
Changes: recolored stroke; no change to represented meaning
Local file: assets/icons/cpu.svg
Representation: embedded SVG image; internal paths not native cells
```

Check the actual upstream asset license, attribution, and notices; a collection name or SVG sanitizer is not a license check. For example, Lucide's license includes ISC and MIT notices for Feather-derived assets. Reading this workflow does not itself authorize fetching assets, installing tools, or uploading private manuscript text/images. Prefer generic search terms when online acquisition is already in scope.

## Separate export from review

The repository's `export_drawio` uses a custom SVG-subset renderer and Chromium, not draw.io Desktop. It validates structure and runs the existing 18 project audit checks. Default `strict_quality=False` records heuristic warnings without blocking export; `strict_quality=True` / CLI `--strict-quality` blocks on those warnings when requested. Do not alter the scientific meaning just to eliminate a heuristic warning.

The toolkit supports filled `block`, `classic`, `oval`, and `diamond` markers, plus `open` and `none`. Hollow closed markers are explicitly rejected because the shaft may show through; use native draw.io Desktop export for that unsupported case rather than assuming arbitrary fill settings are supported.

Record the returned fields independently:

- `renderer="toolkit_svg"`: identifies the renderer.
- `quality_warnings`: existing audit warnings requiring review.
- `quality_status="warnings_require_review"` or `"no_heuristic_warnings"`: neither certifies visual or semantic quality.
- `density_audit="not_run"`: run the density audit separately if needed.
- `visual_review="not_run"`: actually view the output before reporting a visual review.

CLI `EXPORTED`, a tight crop, one PDF page, and zero raster `/Image` objects are export/format evidence. They do not prove readability, correct mechanism semantics, or fidelity to native draw.io. View the final PDF/PNG at intended print size, checking labels, overlaps, connectors, boundary crossings, and the caption. Record the result separately rather than treating unperformed checks as passed.

## Native open, save, and export check

When native editing/rendering fidelity is required, use an available official draw.io Desktop version on a copy of the `.drawio` source:

1. Open the source and inspect all pages, fonts, symbols, text padding, and connectors. Record the application version and unsupported/differing features.
2. Move a grouped composite and edit a label; save, close, and reopen. Confirm native parts remain editable, move together, and keep the intended connection anchors. Keep the original deliverable geometry unless the requested change requires otherwise.
3. Export the reopened file with Desktop's native exporter to the required formats. Its CLI can perform native exports after checking that version's help/options. Inspect these outputs as well as the toolkit render; one cannot substitute for the other.
4. Check icon-bearing cards for text overlap: toolkit-only padding properties may differ from native `spacingLeft` / `spacingTop`. Check stacked modules for real group membership, relative coordinates, and preserved front-face connection anchors. These are checks to perform, not claims that every helper already passes.

Deliver the editable source, requested exports, asset/license notes where relevant, and a concise validation record naming the renderer and checks actually performed. Mark unavailable or unperformed checks explicitly. Native CLI export alone does not verify a GUI edit/save/reopen round trip, and a successful example is not a statistical quality or stability evaluation.
