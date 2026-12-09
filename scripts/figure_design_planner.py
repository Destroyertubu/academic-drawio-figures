#!/usr/bin/env python3
"""
figure_design_planner.py (v20) — 100% Python-Stdlib Paper-to-Figure IR Validator,
4-Way Semantic Asset Router, Disciplined Isolated-AI-Asset Prompt Builder, and
Constraint-Preserving Revision Checker (`PaperBanana-Interact`) for `academic-drawio-figures`.

Zero third-party dependencies (100% Python standard library). Supports both JSON
and indentation-based simple YAML/JSON specification files.

Public Python API:
  - `load_spec_file(path_or_text) -> dict`
  - `parse_simple_yaml_or_json(text) -> Any`
  - `validate_figure_spec(spec: dict) -> dict`
  - `route_entity_asset(entity: dict, domain: str = "cs_ai", image_gen_available: bool = False) -> dict`
  - `plan_figure_assets(spec_or_entities, domain: str = "cs_ai", image_gen_available: bool = False) -> dict`
  - `build_isolated_ai_asset_prompt(object_def: str, key_structures: list[str], view_angle: str = "front-isometric", stroke_and_palette: str = "clean scientific line-and-tint", background: str = "transparent") -> str`
  - `check_revision_preservation(prev_spec: dict, next_spec: dict) -> dict`

CLI Usage:
  python3 scripts/figure_design_planner.py validate-spec spec.yaml
  python3 scripts/figure_design_planner.py route-assets spec.json --domain cs_ai
  python3 scripts/figure_design_planner.py ai-prompt --object "Cryo-EM sample holder" --structures "copper grid,cryo tip"
  python3 scripts/figure_design_planner.py check-revision turn1_spec.json turn2_spec.json
"""

from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import re
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple, Union


# ==============================================================================
# CONSTANTS & CANONICAL VOCABULARIES
# ==============================================================================

VALID_ASSET_POLICIES: Tuple[str, ...] = ("hybrid_publication", "vector_only")
VALID_COMPLEXITIES: Tuple[str, ...] = ("flagship", "standard", "auxiliary")
VALID_MEDIA: Tuple[str, ...] = ("paper", "talk", "poster", "social_mobile")
VALID_SEMANTIC_CATEGORIES: Tuple[str, ...] = (
    "exact_mechanism",
    "empirical_evidence",
    "symbolic_illustration",
    "uncertain_or_missing",
)

REFERENCE_FIGURE_REQUIRED_KEYS: Tuple[str, ...] = (
    "source",
    "reading_path",
    "area_allocation",
    "borrowable_encoding",
    "non_transferable_content",
)

RAW_DISTRIBUTION_PLOT_KINDS = {
    "scatter",
    "jitter",
    "strip",
    "swarm",
    "beeswarm",
    "violin",
    "raincloud",
    "paired_trajectory",
    "paired_lines",
    "raw_points",
}

COSMETIC_ONLY_TOKENS = {
    "color", "colors", "colour", "palette", "theme", "skin", "tint", "shade",
    "dark", "light", "blue", "red", "green", "teal", "amber", "coral", "orange",
    "purple", "violet", "slate", "grey", "gray", "morandi", "nordic", "nature",
    "pastel", "monochrome", "warm", "cool", "vibrant", "muted", "variant",
    "style", "font", "typeface", "scheme", "preset", "a", "b", "c", "1", "2", "3",
}

COSMETIC_CANDIDATE_KEYS = {
    "id", "name", "title", "label", "theme", "palette", "color", "colors",
    "color_scheme", "preset", "accent", "accent_color", "background", "bg",
    "font", "font_family",
}

VISUAL_OR_LAYOUT_ENTITY_KEYS = {
    "asset", "asset_id", "asset_uri", "asset_path", "asset_source", "asset_format",
    "icon", "icon_id", "icon_source", "icon_set", "icon_uri",
    "image", "image_uri", "image_path", "uri", "path",
    "x", "y", "w", "h", "width", "height", "x_in", "y_in", "w_in", "h_in",
    "panel", "panel_id", "slot", "position", "order", "z_index",
    "color", "fill", "stroke", "style", "theme", "layout", "visual_style",
}

GENERATED_PROVENANCE_TOKENS = {"generated", "ai_generated", "synthetic", "fabricated", "hallucinated"}


# ==============================================================================
# PURE-STDLIB JSON + SIMPLE YAML PARSER
# ==============================================================================


def _strip_yaml_comment(line: str) -> str:
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(line):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or line[idx - 1].isspace():
                return line[:idx].rstrip()
    return line.rstrip()


def _split_top_level(text: str, sep: str = ",") -> List[str]:
    parts: List[str] = []
    buf: List[str] = []
    depth_sq = 0
    depth_cu = 0
    in_single = False
    in_double = False
    escaped = False
    for ch in text:
        if escaped:
            buf.append(ch)
            escaped = False
            continue
        if ch == "\\" and in_double:
            buf.append(ch)
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
            buf.append(ch)
            continue
        if ch == '"' and not in_single:
            in_double = not in_single
            buf.append(ch)
            continue
        if not in_single and not in_double:
            if ch == "[":
                depth_sq += 1
            elif ch == "]":
                depth_sq = max(0, depth_sq - 1)
            elif ch == "{":
                depth_cu += 1
            elif ch == "}":
                depth_cu = max(0, depth_cu - 1)
            elif ch == sep and depth_sq == 0 and depth_cu == 0:
                parts.append("".join(buf).strip())
                buf = []
                continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail or parts:
        parts.append(tail)
    return parts


def _find_unquoted_colon(text: str) -> int:
    in_single = False
    in_double = False
    depth_sq = 0
    depth_cu = 0
    escaped = False
    for idx, ch in enumerate(text):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif not in_single and not in_double:
            if ch == "[":
                depth_sq += 1
            elif ch == "]":
                depth_sq = max(0, depth_sq - 1)
            elif ch == "{":
                depth_cu += 1
            elif ch == "}":
                depth_cu = max(0, depth_cu - 1)
            elif ch == ":" and depth_sq == 0 and depth_cu == 0:
                if idx + 1 == len(text) or text[idx + 1].isspace():
                    return idx
    return -1


def _parse_yaml_scalar(val: str) -> Any:
    s = val.strip()
    if s == "":
        return ""
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        if not inner:
            return []
        return [_parse_yaml_scalar(item) for item in _split_top_level(inner, ",") if item != ""]
    if s.startswith("{") and s.endswith("}"):
        inner = s[1:-1].strip()
        if not inner:
            return {}
        out_d: Dict[str, Any] = {}
        for item in _split_top_level(inner, ","):
            if not item:
                continue
            c_idx = _find_unquoted_colon(item)
            if c_idx < 0:
                raise ValueError(f"Malformed inline YAML mapping entry: {item!r}")
            k = _parse_yaml_scalar(item[:c_idx])
            v = _parse_yaml_scalar(item[c_idx + 1 :])
            out_d[str(k)] = v
        return out_d
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        if s.startswith('"'):
            try:
                return json.loads(s)
            except Exception:
                return s[1:-1]
        return s[1:-1].replace("''", "'")
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low in ("null", "none", "~"):
        return None
    if re.fullmatch(r"[+-]?\d+", s):
        try:
            return int(s)
        except ValueError:
            pass
    if re.fullmatch(r"[+-]?(?:\d+\.\d*|\.\d+)(?:[eE][+-]?\d+)?", s):
        try:
            return float(s)
        except ValueError:
            pass
    return s


def parse_simple_yaml_or_json(text: str) -> Any:
    """
    Parse JSON or simple indentation-based YAML into standard Python dicts/lists/scalars
    using 100% Python stdlib.
    """
    stripped = text.strip()
    if not stripped:
        raise ValueError("Empty specification content.")
    try:
        return json.loads(stripped)
    except Exception:
        pass

    raw_lines = text.splitlines()
    lines: List[Tuple[int, str]] = []
    i = 0
    while i < len(raw_lines):
        raw = raw_lines[i]
        cleaned = _strip_yaml_comment(raw)
        s = cleaned.strip()
        if not s or s in ("---", "..."):
            i += 1
            continue
        indent = len(cleaned) - len(cleaned.lstrip(" "))
        lines.append((indent, s))
        i += 1

    if not lines:
        return {}

    def _parse_block(idx: int, min_indent: int) -> Tuple[Any, int]:
        if idx >= len(lines):
            return None, idx
        cur_indent, cur_text = lines[idx]
        if cur_indent < min_indent:
            return None, idx

        is_seq = cur_text == "-" or cur_text.startswith("- ")
        if is_seq:
            arr: List[Any] = []
            while idx < len(lines):
                ind, txt = lines[idx]
                if ind != cur_indent or not (txt == "-" or txt.startswith("- ")):
                    break
                rest = txt[1:].strip() if txt != "-" else ""
                idx += 1
                if not rest:
                    val, idx = _parse_block(idx, cur_indent + 1)
                    arr.append(val)
                else:
                    c_pos = _find_unquoted_colon(rest)
                    if c_pos >= 0:
                        k = str(_parse_yaml_scalar(rest[:c_pos]))
                        v_str = rest[c_pos + 1 :].strip()
                        item_dict: Dict[str, Any] = {}
                        if v_str in ("|", "|-", ">", ">-"):
                            blk_lines: List[str] = []
                            while idx < len(lines) and lines[idx][0] > cur_indent:
                                blk_lines.append(lines[idx][1])
                                idx += 1
                            joiner = "\n" if v_str.startswith("|") else " "
                            item_dict[k] = joiner.join(blk_lines)
                        elif v_str == "":
                            sub_val, idx = _parse_block(idx, cur_indent + 1)
                            item_dict[k] = sub_val if sub_val is not None else {}
                        else:
                            item_dict[k] = _parse_yaml_scalar(v_str)
                        if idx < len(lines) and lines[idx][0] > cur_indent:
                            more_map, idx = _parse_block(idx, lines[idx][0])
                            if isinstance(more_map, dict):
                                item_dict.update(more_map)
                        arr.append(item_dict)
                    else:
                        arr.append(_parse_yaml_scalar(rest))
            return arr, idx

        mapping: Dict[str, Any] = {}
        while idx < len(lines):
            ind, txt = lines[idx]
            if ind < cur_indent:
                break
            if ind > cur_indent:
                raise ValueError(f"Unexpected YAML indentation at line: {txt!r}")
            if txt == "-" or txt.startswith("- "):
                break
            c_pos = _find_unquoted_colon(txt)
            if c_pos < 0:
                raise ValueError(f"Expected 'key: value' mapping entry, found: {txt!r}")
            key = str(_parse_yaml_scalar(txt[:c_pos]))
            val_str = txt[c_pos + 1 :].strip()
            idx += 1
            if val_str in ("|", "|-", ">", ">-"):
                blk_lines = []
                while idx < len(lines) and lines[idx][0] > cur_indent:
                    blk_lines.append(lines[idx][1])
                    idx += 1
                joiner = "\n" if val_str.startswith("|") else " "
                mapping[key] = joiner.join(blk_lines)
            elif val_str == "":
                sub_val, idx = _parse_block(idx, cur_indent + 1)
                mapping[key] = sub_val if sub_val is not None else {}
            else:
                mapping[key] = _parse_yaml_scalar(val_str)
        return mapping, idx

    parsed, _ = _parse_block(0, lines[0][0])
    return parsed


def load_spec_file(path_or_text: Union[Path, str]) -> Dict[str, Any]:
    """Load a Figure IR or entity specification from a `.json`/`.yaml`/`.yml` path or raw string."""
    if isinstance(path_or_text, Path):
        raw = path_or_text.read_text(encoding="utf-8")
    else:
        s = str(path_or_text)
        p = Path(s)
        if "\n" not in s and not s.lstrip().startswith(("{", "[")) and p.exists():
            raw = p.read_text(encoding="utf-8")
        else:
            raw = s
    data = parse_simple_yaml_or_json(raw)
    if not isinstance(data, dict):
        raise ValueError(f"Expected top-level mapping/object in specification, got {type(data).__name__}.")
    return data


# ==============================================================================
# 1. FIGURE IR VALIDATOR (`validate_figure_spec`)
# ==============================================================================


def _is_cosmetic_only_logic(logic_str: str) -> bool:
    words = [w for w in re.split(r"[^a-z0-9]+", logic_str.lower()) if w]
    if not words:
        return True
    non_cosmetic = [w for w in words if w not in COSMETIC_ONLY_TOKENS]
    return len(non_cosmetic) == 0


def _strip_cosmetic_words(text: str) -> str:
    words = [w for w in re.split(r"[^a-z0-9]+", text.lower()) if w and w not in COSMETIC_ONLY_TOKENS]
    return " ".join(words)


def _normalize_semantic_category(raw_cat: Optional[str]) -> Optional[str]:
    if not raw_cat:
        return None
    key = str(raw_cat).strip().lower().replace("-", "_").replace(" ", "_")
    aliases = {
        "exact_mechanism": "exact_mechanism",
        "mechanism": "exact_mechanism",
        "structural_mechanism": "exact_mechanism",
        "native_geometry": "exact_mechanism",
        "math": "exact_mechanism",
        "topology": "exact_mechanism",
        "empirical_evidence": "empirical_evidence",
        "empirical": "empirical_evidence",
        "observed_data": "empirical_evidence",
        "experimental_data": "empirical_evidence",
        "evidence": "empirical_evidence",
        "symbolic_illustration": "symbolic_illustration",
        "symbolic": "symbolic_illustration",
        "illustration": "symbolic_illustration",
        "domain_object": "symbolic_illustration",
        "hardware_icon": "symbolic_illustration",
        "icon": "symbolic_illustration",
        "uncertain_or_missing": "uncertain_or_missing",
        "uncertain": "uncertain_or_missing",
        "missing": "uncertain_or_missing",
        "unknown": "uncertain_or_missing",
        "placeholder": "uncertain_or_missing",
        "tbd": "uncertain_or_missing",
    }
    return aliases.get(key)


def validate_figure_spec(spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate the v20 minimal Figure IR:
      - `id`, `main_claim`, `evidence_refs`, `medium`, `target_size`
      - `asset_policy` in `{"hybrid_publication", "vector_only"}`
      - `complexity` in `{"flagship", "standard", "auxiliary"}`
      - `reader_questions`: 1–3 concrete reader questions
      - `reference_figures`: 2–4 studied real reference figures with `source`,
        `reading_path`, `area_allocation`, `borrowable_encoding`, and
        `non_transferable_content` (required when `complexity == "flagship"`)
      - `candidates`: 2–3 structurally distinct composition candidates differing in
        `organization_logic` required when `complexity == "flagship"`, while
        `complexity == "auxiliary"` takes the 1-candidate fast-path; rejects
        candidates that only differ in color/theme
      - `entities`, `relations`, `assets` manifest, `data` provenance, `revision_constraints`.
    """
    if not isinstance(spec, dict):
        raise TypeError(f"`spec` must be a dict, got {type(spec).__name__}.")

    errors: List[str] = []
    warnings: List[str] = []
    normalized = copy.deepcopy(spec)

    # 1. Core claim & evidence grounding
    fig_id = str(spec.get("id", "") or "").strip()
    if not fig_id:
        errors.append("MISSING_ID: `id` must be a non-empty string.")

    main_claim = str(spec.get("main_claim", "") or "").strip()
    if not main_claim:
        errors.append("MISSING_MAIN_CLAIM: `main_claim` must state the scientific takeaway.")

    ev_refs = spec.get("evidence_refs")
    if not isinstance(ev_refs, list) or len(ev_refs) == 0:
        errors.append("MISSING_EVIDENCE_REFS: `evidence_refs` must be a non-empty list of paper/code/data references.")
    else:
        for idx, ref in enumerate(ev_refs):
            if isinstance(ref, str) and not ref.strip():
                errors.append(f"EMPTY_EVIDENCE_REF[{idx}]: evidence reference string cannot be empty.")
            elif not isinstance(ref, (str, dict)) or (isinstance(ref, dict) and not ref):
                errors.append(f"INVALID_EVIDENCE_REF[{idx}]: expected non-empty string or dict.")

    # 2. Medium, target_size, asset_policy, complexity
    if "medium" not in spec or spec.get("medium") is None:
        normalized["medium"] = "paper"
        warnings.append("DEFAULTED_MEDIUM: `medium` omitted; defaulted to 'paper'.")
    else:
        med = str(spec.get("medium", "")).strip().lower()
        if med not in VALID_MEDIA:
            errors.append(f"INVALID_MEDIUM: {spec.get('medium')!r} not in {VALID_MEDIA}.")
        else:
            normalized["medium"] = med

    if "target_size" not in spec or spec.get("target_size") is None:
        normalized["target_size"] = "double_column"
        warnings.append("DEFAULTED_TARGET_SIZE: `target_size` omitted; defaulted to 'double_column'.")
    else:
        ts = spec.get("target_size")
        if isinstance(ts, str):
            if not ts.strip():
                errors.append("INVALID_TARGET_SIZE: `target_size` string cannot be empty.")
        elif isinstance(ts, dict):
            if not ts:
                errors.append("INVALID_TARGET_SIZE: `target_size` dict cannot be empty.")
            for dim_k in ("width_in", "height_in", "width_pt", "height_pt", "width_mm"):
                if dim_k in ts:
                    try:
                        if float(ts[dim_k]) <= 0:
                            errors.append(f"INVALID_TARGET_SIZE: `{dim_k}` must be > 0.")
                    except (TypeError, ValueError):
                        errors.append(f"INVALID_TARGET_SIZE: `{dim_k}` must be numeric.")
        else:
            errors.append("INVALID_TARGET_SIZE: `target_size` must be a non-empty string or dict.")

    raw_policy = spec.get("asset_policy", "hybrid_publication")
    asset_policy = str(raw_policy or "").strip().lower()
    if asset_policy not in VALID_ASSET_POLICIES:
        errors.append(f"INVALID_ASSET_POLICY: {raw_policy!r} not in {VALID_ASSET_POLICIES}.")
        asset_policy = "hybrid_publication"
    normalized["asset_policy"] = asset_policy

    raw_comp = spec.get("complexity")
    complexity = str(raw_comp or "").strip().lower()
    if complexity not in VALID_COMPLEXITIES:
        errors.append(f"INVALID_COMPLEXITY: {raw_comp!r} not in {VALID_COMPLEXITIES}.")

    # 3. Reader questions (1-3 items)
    rqs = spec.get("reader_questions")
    if not isinstance(rqs, list) or not (1 <= len(rqs) <= 3):
        cnt = len(rqs) if isinstance(rqs, list) else 0
        errors.append(f"INVALID_READER_QUESTIONS_COUNT: expected 1..3 reader questions, got {cnt}.")
    else:
        for idx, q in enumerate(rqs):
            if not isinstance(q, str) or not q.strip():
                errors.append(f"EMPTY_READER_QUESTION[{idx}]: reader question must be a non-empty string.")

    # 4. Reference figures (2-4 required when complexity == "flagship")
    ref_figs = spec.get("reference_figures")
    if ref_figs is None:
        ref_figs_list: List[Any] = []
    elif isinstance(ref_figs, list):
        ref_figs_list = ref_figs
    else:
        errors.append("INVALID_REFERENCE_FIGURES: `reference_figures` must be a list of dicts.")
        ref_figs_list = []

    if complexity == "flagship":
        if not (2 <= len(ref_figs_list) <= 4):
            errors.append(
                f"FLAGSHIP_REFERENCE_FIGURES_REQUIRED: `complexity='flagship'` requires 2..4 studied real "
                f"reference figures, got {len(ref_figs_list)}."
            )

    for idx, rf in enumerate(ref_figs_list):
        if not isinstance(rf, dict):
            errors.append(f"INVALID_REFERENCE_FIGURE[{idx}]: must be a dict.")
            continue
        for req_k in REFERENCE_FIGURE_REQUIRED_KEYS:
            val = rf.get(req_k)
            if val is None or (isinstance(val, str) and not val.strip()) or (isinstance(val, (list, dict)) and not val):
                errors.append(
                    f"MISSING_REFERENCE_FIGURE_FIELD[{idx}]: `{req_k}` is required on studied reference figures."
                )

    # 5. Composition candidates (flagship: 2-3 distinct organization_logic; auxiliary: 1-candidate fast-path)
    cands = spec.get("candidates")
    cands_list: List[Any] = cands if isinstance(cands, list) else []
    if not isinstance(cands, list) or len(cands_list) == 0:
        errors.append("MISSING_CANDIDATES: `candidates` must be a non-empty list.")
    else:
        if complexity == "flagship" and not (2 <= len(cands_list) <= 3):
            errors.append(
                f"FLAGSHIP_CANDIDATE_COUNT: `complexity='flagship'` requires 2..3 structurally distinct "
                f"candidates, got {len(cands_list)}."
            )
        elif complexity in ("standard", "auxiliary") and not (1 <= len(cands_list) <= 3):
            errors.append(
                f"CANDIDATE_COUNT_OUT_OF_RANGE: expected 1..3 candidates for `{complexity}`, got {len(cands_list)}."
            )
        elif complexity == "standard" and len(cands_list) == 1:
            warnings.append("SINGLE_STANDARD_CANDIDATE: consider comparing 2 structural layouts for standard figures.")

        seen_logics: Dict[str, int] = {}
        structural_fingerprints: List[Tuple[int, Dict[str, Any], str]] = []
        for idx, cand in enumerate(cands_list):
            if not isinstance(cand, dict):
                errors.append(f"INVALID_CANDIDATE[{idx}]: candidate must be a dict.")
                continue
            org = str(cand.get("organization_logic", "") or "").strip()
            if not org:
                errors.append(f"MISSING_ORGANIZATION_LOGIC[{idx}]: candidate must declare `organization_logic`.")
                continue
            if _is_cosmetic_only_logic(org):
                errors.append(
                    f"COSMETIC_ONLY_CANDIDATE[{idx}]: `organization_logic={org!r}` varies only by color/theme/style "
                    "rather than structural information organization."
                )
            norm_org = re.sub(r"[^a-z0-9]+", "_", org.lower()).strip("_")
            if norm_org in seen_logics:
                errors.append(
                    f"DUPLICATE_CANDIDATE_ORGANIZATION_LOGIC: candidates [{seen_logics[norm_org]}] and [{idx}] "
                    f"share identical `organization_logic={org!r}`."
                )
            else:
                seen_logics[norm_org] = idx

            struct_part = {
                k: v
                for k, v in cand.items()
                if k not in COSMETIC_CANDIDATE_KEYS and k != "organization_logic"
            }
            desc_text = " ".join(
                str(cand.get(k, "")) for k in ("summary", "description", "layout", "reading_path") if cand.get(k)
            )
            structural_fingerprints.append((idx, struct_part, _strip_cosmetic_words(desc_text)))

        if len(structural_fingerprints) >= 2:
            for i_a in range(len(structural_fingerprints)):
                for i_b in range(i_a + 1, len(structural_fingerprints)):
                    idx_a, sp_a, txt_a = structural_fingerprints[i_a]
                    idx_b, sp_b, txt_b = structural_fingerprints[i_b]
                    cand_a, cand_b = cands_list[idx_a], cands_list[idx_b]
                    has_cosmetic_diff = any(
                        cand_a.get(ck) != cand_b.get(ck)
                        for ck in ("theme", "palette", "color", "colors", "color_scheme", "preset")
                    )
                    if sp_a and sp_a == sp_b and has_cosmetic_diff:
                        errors.append(
                            f"COSMETIC_THEME_ONLY_CANDIDATES: candidates [{idx_a}] and [{idx_b}] have identical "
                            "structural layout and differ only in color/theme."
                        )
                    elif txt_a and txt_a == txt_b and has_cosmetic_diff:
                        errors.append(
                            f"COSMETIC_DESCRIPTION_ONLY_CANDIDATES: candidates [{idx_a}] and [{idx_b}] differ only "
                            "in color/theme terms."
                        )

    # 6. Entities & concrete representation guard
    entities = spec.get("entities")
    entity_ids: set[str] = set()
    mech_reps: List[str] = []
    if not isinstance(entities, list) or len(entities) == 0:
        errors.append("MISSING_ENTITIES: `entities` must be a non-empty list of entity dicts.")
        entities_list: List[Any] = []
    else:
        entities_list = entities
        for idx, ent in enumerate(entities_list):
            if not isinstance(ent, dict):
                errors.append(f"INVALID_ENTITY[{idx}]: entity must be a dict.")
                continue
            eid = str(ent.get("id") or ent.get("name") or "").strip()
            if not eid:
                errors.append(f"MISSING_ENTITY_ID[{idx}]: entity must define non-empty `id` (or `name`).")
            elif eid in entity_ids:
                errors.append(f"DUPLICATE_ENTITY_ID: duplicate entity id {eid!r}.")
            else:
                entity_ids.add(eid)

            raw_cat = ent.get("category") or ent.get("semantic_category") or ent.get("role") or ent.get("asset_role")
            if raw_cat is not None:
                cat = _normalize_semantic_category(str(raw_cat))
                if cat is None:
                    errors.append(
                        f"INVALID_ENTITY_CATEGORY[{eid or idx}]: {raw_cat!r} does not map to {VALID_SEMANTIC_CATEGORIES}."
                    )
            else:
                cat = _infer_entity_category(ent)

            prov = str(ent.get("provenance", "") or "").strip().lower()
            if cat == "empirical_evidence" and prov in GENERATED_PROVENANCE_TOKENS:
                errors.append(
                    f"FORBIDDEN_GENERATED_EMPIRICAL_ENTITY[{eid or idx}]: empirical evidence entity cannot have "
                    f"provenance={prov!r}."
                )
            rep = str(ent.get("representation", "") or "").strip().lower()
            if cat == "exact_mechanism" and rep:
                mech_reps.append(rep)

        if mech_reps and all(r in ("generic_box", "uniform_box", "uniform_generic_box") for r in mech_reps):
            errors.append(
                "UNIFORM_GENERIC_BOX_MECHANISM: exact_mechanism entities use only uniform generic boxes; "
                "encode concrete pages/slots/tensors/traces instead."
            )

    # 7. Directed relations
    relations = spec.get("relations", [])
    if relations is None:
        relations_list: List[Any] = []
    elif not isinstance(relations, list):
        errors.append("INVALID_RELATIONS: `relations` must be a list of directed relation dicts.")
        relations_list = []
    else:
        relations_list = relations
        for idx, rel in enumerate(relations_list):
            if not isinstance(rel, dict):
                errors.append(f"INVALID_RELATION[{idx}]: relation must be a dict.")
                continue
            src = str(rel.get("source") or rel.get("src") or rel.get("from") or "").strip()
            dst = str(rel.get("target") or rel.get("dst") or rel.get("to") or "").strip()
            if not src or not dst:
                errors.append(f"INCOMPLETE_RELATION[{idx}]: relation must specify `source` and `target`.")
                continue
            if entity_ids:
                if src not in entity_ids:
                    errors.append(f"DANGLING_RELATION_SOURCE[{idx}]: source {src!r} not found in `entities`.")
                if dst not in entity_ids:
                    errors.append(f"DANGLING_RELATION_TARGET[{idx}]: target {dst!r} not found in `entities`.")

    # 8. Asset manifest checks
    assets = spec.get("assets", [])
    if assets is not None and not isinstance(assets, list):
        errors.append("INVALID_ASSETS_MANIFEST: `assets` must be a list of asset manifest dicts.")
        assets_list: List[Any] = []
    else:
        assets_list = list(assets or [])
        for idx, asset in enumerate(assets_list):
            if not isinstance(asset, dict):
                errors.append(f"INVALID_ASSET_ENTRY[{idx}]: asset entry must be a dict.")
                continue
            aid = str(asset.get("id") or asset.get("entity_id") or f"asset_{idx}")
            role = _normalize_semantic_category(asset.get("role") or asset.get("category"))
            prov = str(asset.get("provenance", "") or "").strip().lower()
            fmt = str(asset.get("format") or asset.get("asset_format") or "").strip().lower().lstrip(".")
            uri = str(asset.get("path") or asset.get("uri") or "").strip().lower()
            src_lib = str(asset.get("source", "") or "").strip().lower()
            lic = str(asset.get("license", "") or "").strip()

            if not fmt and uri:
                for ext in ("png", "jpg", "jpeg", "webp", "bmp", "svg", "pdf"):
                    if uri.endswith(f".{ext}") or uri.startswith(f"data:image/{ext}"):
                        fmt = ext
                        break

            if role == "empirical_evidence" and prov in GENERATED_PROVENANCE_TOKENS:
                errors.append(
                    f"FORBIDDEN_GENERATED_EMPIRICAL_ASSET[{aid}]: empirical evidence assets must NEVER be AI-generated."
                )
            if asset_policy == "vector_only" and fmt in ("png", "jpg", "jpeg", "webp", "bmp", "raster"):
                errors.append(
                    f"RASTER_ASSET_FORBIDDEN_BY_VECTOR_ONLY[{aid}]: format={fmt!r} violates asset_policy='vector_only'."
                )
            if "servier" in src_lib and fmt == "svg":
                errors.append(
                    f"SERVIER_FORMAT_MISMATCH[{aid}]: Servier Medical Art provides PPTX and PNG (no official SVG)."
                )
            if any(k in src_lib for k in ("svgrepo", "svg_repo", "bioicons")) and not lic:
                warnings.append(
                    f"MISSING_PER_ASSET_LICENSE[{aid}]: {src_lib!r} requires recording per-asset license metadata."
                )

    # 9. Data provenance & Weissgerber summary-only honesty guard
    data_field = spec.get("data")
    data_entries: List[Dict[str, Any]] = []
    if isinstance(data_field, dict) and data_field:
        data_entries = [data_field]
    elif isinstance(data_field, list):
        for idx, d_item in enumerate(data_field):
            if isinstance(d_item, dict):
                data_entries.append(d_item)
            else:
                errors.append(f"INVALID_DATA_ENTRY[{idx}]: expected dict.")
    elif data_field is not None and not isinstance(data_field, dict):
        errors.append("INVALID_DATA_FIELD: `data` must be a dict or list of dicts.")

    for idx, d_ent in enumerate(data_entries):
        prov = str(d_ent.get("provenance", "") or "").strip().lower()
        is_demo = bool(d_ent.get("is_demo", False))
        if prov in GENERATED_PROVENANCE_TOKENS and not is_demo:
            errors.append(
                f"FORBIDDEN_GENERATED_EMPIRICAL_DATA[{idx}]: production figure data cannot use provenance={prov!r}."
            )
        summary_only = bool(d_ent.get("summary_only", False)) or (
            any(k in d_ent for k in ("mean", "means", "std", "ci", "sem"))
            and not any(k in d_ent for k in ("raw_values", "samples", "observations", "coords", "points"))
        )
        plot_kind = str(d_ent.get("plot_kind", "") or "").strip().lower()
        if summary_only and plot_kind in RAW_DISTRIBUTION_PLOT_KINDS:
            errors.append(
                f"SUMMARY_ONLY_RAW_PLOT_VIOLATION[{idx}]: summary-only data cannot fabricate `{plot_kind}` "
                "(Weissgerber statistical honesty rule)."
            )

    # 10. Revision constraints schema sanity
    rev = spec.get("revision_constraints")
    if rev is not None and not isinstance(rev, dict):
        errors.append("INVALID_REVISION_CONSTRAINTS: `revision_constraints` must be a dict when provided.")

    valid = len(errors) == 0
    fast_path = (complexity == "auxiliary") and (len(cands_list) == 1)
    normalized["complexity"] = complexity
    return {
        "valid": valid,
        "passed": valid,
        "errors": errors,
        "warnings": warnings,
        "complexity": complexity,
        "asset_policy": asset_policy,
        "fast_path": fast_path,
        "candidate_count": len(cands_list),
        "reference_figure_count": len(ref_figs_list),
        "entity_count": len(entity_ids),
        "relation_count": len(relations_list),
        "normalized_spec": normalized,
    }


# ==============================================================================
# 2. FOUR-WAY SEMANTIC ASSET ROUTER (`route_entity_asset`)
# ==============================================================================

_EMPIRICAL_KEYWORDS = {
    "gradcam", "grad_cam", "saliency", "attribution_map", "microscopy", "histology",
    "radiograph", "mri", "fmri", "ct_scan", "real_input", "input_image", "sample_photo",
    "observed", "empirical", "training_curve", "loss_curve", "pareto_curve", "benchmark_curve",
    "spectrogram", "confusion_matrix", "tsne_plot", "umap_plot", "experimental_trace",
}

_MECHANISM_KEYWORDS = {
    "kv", "kv_cache", "page", "pages", "page_table", "slot", "slots", "index", "indices",
    "offset", "pointer", "tensor", "tensors", "matrix", "mask", "attention", "logit", "logits",
    "softmax", "weight", "weights", "gradient", "token", "tokens", "embedding", "vector",
    "bitfield", "register", "memory_map", "ring_buffer", "queue", "tree", "dag", "graph",
    "topology", "router", "routing", "gate", "gating", "expert", "experts", "projection",
    "geometry", "manifold", "equation", "operator", "kernel", "encoder", "decoder",
    "residual", "skip", "stride", "pooling", "state_machine", "timeline", "schedule",
}

_SYMBOLIC_KEYWORDS = {
    "gpu", "gpus", "cpu", "cpus", "tpu", "npu", "nic", "nvme", "ssd", "hdd", "disk",
    "server", "rack", "host_machine", "laptop", "phone", "mobile", "client", "user",
    "clinician", "human", "person", "sensor", "camera", "microphone", "lidar", "robot",
    "drone", "vehicle", "document", "doc", "pdf_doc", "folder", "cloud",
    "organ", "brain_organ", "heart", "lung", "liver", "cell_icon", "mouse", "rat",
    "zebrafish", "pipette", "syringe", "beaker", "flask", "microscope", "centrifuge",
    "scanner", "apparatus", "antibody", "receptor",
}

_UNCERTAIN_KEYWORDS = {"uncertain", "missing", "unknown", "tbd", "unverified", "unspecified", "omitted"}


def _infer_entity_category(entity: Dict[str, Any]) -> str:
    if entity.get("missing") is True or entity.get("uncertain") is True:
        return "uncertain_or_missing"

    for key in ("category", "semantic_category", "role", "asset_role", "semantic_type", "asset_class"):
        mapped = _normalize_semantic_category(entity.get(key))
        if mapped:
            return mapped

    for key in ("kind", "type"):
        mapped = _normalize_semantic_category(entity.get(key))
        if mapped:
            return mapped

    blob = " ".join(
        str(entity.get(k, "") or "")
        for k in ("id", "name", "label", "kind", "type", "description")
    ).lower()
    tokens = set(re.findall(r"[a-z0-9]+", blob))
    joined = "_".join(re.findall(r"[a-z0-9]+", blob))

    if tokens & _UNCERTAIN_KEYWORDS:
        return "uncertain_or_missing"
    if (tokens & _EMPIRICAL_KEYWORDS) or any(ek in joined for ek in ("grad_cam", "gradcam", "real_photo", "microscopy")):
        return "empirical_evidence"

    mech_hits = len(tokens & _MECHANISM_KEYWORDS)
    sym_hits = len(tokens & _SYMBOLIC_KEYWORDS)
    if mech_hits > 0 and mech_hits >= sym_hits:
        return "exact_mechanism"
    if sym_hits > 0:
        return "symbolic_illustration"
    return "exact_mechanism"


def _normalize_domain(domain: str) -> str:
    d = (domain or "cs_ai").strip().lower().replace("-", "_").replace("/", "_")
    if d in ("bio_med", "biomed", "bio", "med", "biology", "medicine", "medical", "life_science", "clinical"):
        return "bio_med"
    if d in ("neuro", "neuroscience", "cognitive", "brain", "fmri"):
        return "neuro"
    return "cs_ai"


def _symbolic_retrieval_chain(norm_domain: str) -> List[Dict[str, str]]:
    if norm_domain in ("bio_med", "neuro"):
        return [
            {
                "source": "bioicons",
                "name": "Bioicons",
                "format": "svg",
                "license_rule": "Verify per-asset license individually (CC0, CC BY 4.0, or CC BY-SA).",
            },
            {
                "source": "scidraw",
                "name": "SciDraw",
                "format": "svg",
                "license_rule": "CC BY 4.0 — record creator attribution in asset manifest.",
            },
            {
                "source": "servier_medical_art",
                "name": "Servier Medical Art",
                "format": "pptx_or_png",
                "license_rule": "CC BY 4.0 — provides PPTX and high-res PNG (no official SVG); embed under hybrid_publication.",
            },
            {
                "source": "biorender",
                "name": "BioRender (Authorized User Export)",
                "format": "png_jpeg_or_paid_pdf",
                "license_rule": "Requires user's authorized publication license; illustrations export as PNG/JPEG/paid-PDF (distinct from BioRender Graphing).",
            },
        ]
    return [
        {
            "source": "iconify",
            "name": "Iconify",
            "format": "svg",
            "license_rule": "Keep one consistent icon family (stroke weight & corner style) and verify per-set license.",
        },
        {
            "source": "svgrepo",
            "name": "SVG Repo",
            "format": "svg",
            "license_rule": "Verify per-asset author and license individually (never assume blanket CC0).",
        },
    ]


def route_entity_asset(
    entity: Dict[str, Any],
    domain: str = "cs_ai",
    image_gen_available: bool = False,
) -> Dict[str, Any]:
    """
    4-Way Semantic Asset Router for every entity in a scientific figure:
      1. `exact_mechanism` -> `native_geometry_or_code`
      2. `empirical_evidence` -> `verified_user_data_only` (strictly forbids AI generation!)
      3. `symbolic_illustration` -> domain-matched curated retrieval chain (`cs_ai`: Iconify -> SVG Repo;
         `bio_med`/`neuro`: Bioicons -> SciDraw -> Servier PPTX/PNG -> authorized BioRender), with fallback
         to `generate_isolated_ai_asset` (`image_gen_available=True`) or `local_icon_or_geometric_fallback`.
      4. `uncertain_or_missing` -> `explicit_placeholder_or_omit`.
    """
    if not isinstance(entity, dict):
        raise TypeError(f"`entity` must be a dict, got {type(entity).__name__}.")

    eid = str(entity.get("id") or entity.get("name") or entity.get("label") or "unnamed_entity").strip()
    label = str(entity.get("label") or entity.get("name") or eid).strip()
    norm_domain = _normalize_domain(domain)

    raw_cat = entity.get("category") or entity.get("semantic_category") or entity.get("role") or entity.get("asset_role")
    if raw_cat is not None:
        cat = _normalize_semantic_category(str(raw_cat))
        if cat is None:
            raise ValueError(
                f"Unknown entity semantic category {raw_cat!r}; expected one of {VALID_SEMANTIC_CATEGORIES}."
            )
    else:
        cat = _infer_entity_category(entity)

    prov = str(entity.get("provenance", "") or "").strip().lower()
    if cat == "empirical_evidence" and (
        prov in GENERATED_PROVENANCE_TOKENS or entity.get("allow_ai_generation") is True
    ):
        raise ValueError(
            f"Entity {eid!r} (`empirical_evidence`) strictly forbids AI/synthetic generation (`provenance={prov!r}`)."
        )

    manifest_fields = ["id", "role", "source", "author", "license", "provenance", "format", "editable_granularity"]

    if cat == "exact_mechanism":
        low_blob = f"{eid} {label}".lower()
        if any(k in low_blob for k in ("kv", "page", "slot", "index", "indices", "offset", "cache", "memory")):
            rec_rep = "slotted_memory_cells_and_directed_index_trace"
        elif any(k in low_blob for k in ("tensor", "matrix", "mask", "attention")):
            rec_rep = "dimensioned_grid_or_layered_tensor_planes"
        elif any(k in low_blob for k in ("router", "moe", "expert", "gate", "top_k", "topk")):
            rec_rep = "weighted_fork_and_active_vs_inactive_lanes"
        else:
            rec_rep = "precise_vector_primitives_and_explicit_relations"
        return {
            "entity_id": eid,
            "label": label,
            "semantic_category": "exact_mechanism",
            "domain": norm_domain,
            "route": "native_geometry_or_code",
            "ai_generation_allowed": False,
            "retrieval_priority": [],
            "fallback_route": None,
            "recommended_representation": rec_rep,
            "manifest_required_fields": manifest_fields,
        }

    if cat == "empirical_evidence":
        return {
            "entity_id": eid,
            "label": label,
            "semantic_category": "empirical_evidence",
            "domain": norm_domain,
            "route": "verified_user_data_only",
            "ai_generation_allowed": False,
            "forbid_ai_generation": True,
            "retrieval_priority": [],
            "fallback_route": "explicit_data_required_blocker",
            "recommended_representation": "authentic_observed_image_or_verified_numerical_plot",
            "manifest_required_fields": manifest_fields,
        }

    if cat == "uncertain_or_missing":
        return {
            "entity_id": eid,
            "label": label,
            "semantic_category": "uncertain_or_missing",
            "domain": norm_domain,
            "route": "explicit_placeholder_or_omit",
            "ai_generation_allowed": False,
            "retrieval_priority": [],
            "fallback_route": None,
            "recommended_representation": "dashed_abstract_placeholder_with_explicit_note_or_omit",
            "manifest_required_fields": manifest_fields,
        }

    # `symbolic_illustration`
    chain = _symbolic_retrieval_chain(norm_domain)
    fallback = "generate_isolated_ai_asset" if image_gen_available else "local_icon_or_geometric_fallback"
    no_library_match = (
        entity.get("library_match_found") is False
        or entity.get("existing_icons_insufficient") is True
        or entity.get("custom_bespoke_needed") is True
        or str(entity.get("retrieval_status", "")).strip().lower() in ("not_found", "insufficient", "exhausted", "none")
    )
    active_route = fallback if no_library_match else "curated_symbolic_retrieval"
    result: Dict[str, Any] = {
        "entity_id": eid,
        "label": label,
        "semantic_category": "symbolic_illustration",
        "domain": norm_domain,
        "route": active_route,
        "primary_source": chain[0]["source"],
        "retrieval_priority": chain,
        "fallback_route": fallback,
        "ai_generation_allowed": bool(image_gen_available),
        "recommended_representation": "consistent_symbolic_icon_with_code_rendered_label",
        "manifest_required_fields": manifest_fields,
    }
    if active_route == "generate_isolated_ai_asset":
        structs = entity.get("key_structures")
        key_structs = [str(s) for s in structs] if isinstance(structs, list) and structs else [label]
        prompt_obj = build_isolated_ai_asset_prompt(label, key_structs)
        result["ai_asset_prompt"] = str(prompt_obj)
        result["semantic_checklist"] = list(prompt_obj.semantic_checklist)
    return result


def plan_figure_assets(
    spec_or_entities: Union[Dict[str, Any], Sequence[Dict[str, Any]]],
    domain: str = "cs_ai",
    image_gen_available: bool = False,
) -> Dict[str, Any]:
    """Batch-route all entities in a Figure IR dict or entity list."""
    if isinstance(spec_or_entities, dict):
        if "entities" in spec_or_entities and isinstance(spec_or_entities["entities"], list):
            entities = spec_or_entities["entities"]
        else:
            entities = [spec_or_entities]
    else:
        entities = list(spec_or_entities)

    routes = [route_entity_asset(ent, domain=domain, image_gen_available=image_gen_available) for ent in entities]
    counts: Dict[str, int] = {cat: 0 for cat in VALID_SEMANTIC_CATEGORIES}
    for r in routes:
        counts[r["semantic_category"]] = counts.get(r["semantic_category"], 0) + 1
    return {
        "domain": _normalize_domain(domain),
        "image_gen_available": bool(image_gen_available),
        "entity_count": len(routes),
        "summary_by_category": counts,
        "routes": routes,
    }


# ==============================================================================
# 3. DISCIPLINED ISOLATED AI ASSET PROMPT (`build_isolated_ai_asset_prompt`)
# ==============================================================================


class IsolatedAssetPrompt(str):
    """
    A `str` subclass representing a disciplined isolated-object AI generation prompt,
    carrying `.semantic_checklist`, `.forbidden_elements`, `.prompt_only`, and `.to_dict()`.
    """

    semantic_checklist: List[str]
    forbidden_elements: List[str]
    prompt_only: str

    def __new__(
        cls,
        full_text: str,
        *,
        prompt_only: str,
        semantic_checklist: List[str],
        forbidden_elements: List[str],
    ) -> "IsolatedAssetPrompt":
        obj = super().__new__(cls, full_text)
        obj.prompt_only = prompt_only
        obj.semantic_checklist = semantic_checklist
        obj.forbidden_elements = forbidden_elements
        return obj

    def to_dict(self) -> Dict[str, Any]:
        return {
            "prompt": self.prompt_only,
            "full_prompt_with_checklist": str(self),
            "semantic_checklist": list(self.semantic_checklist),
            "forbidden_elements": list(self.forbidden_elements),
        }


_FORBIDDEN_EMPIRICAL_PROMPT_PATTERNS = (
    r"\bgrad[-_ ]?cam\b",
    r"\bsaliency\s+map\b",
    r"\bloss\s+curve\b",
    r"\btraining\s+curve\b",
    r"\broc\s+curve\b",
    r"\bscatter\s+plot\b",
    r"\bviolin\s+plot\b",
    r"\bconfusion\s+matrix\b",
    r"\bfmri\s+activation\b",
    r"\bt[-_ ]?sne\b",
)


def build_isolated_ai_asset_prompt(
    object_def: str,
    key_structures: List[str],
    view_angle: str = "front-isometric",
    stroke_and_palette: str = "clean scientific line-and-tint",
    background: str = "transparent",
) -> IsolatedAssetPrompt:
    """
    Build a disciplined isolated-asset generation prompt that strictly forbids any
    text, letters, numbers, axes, or relationship arrows, paired with a post-generation
    `semantic_checklist`.
    """
    obj_clean = str(object_def or "").strip()
    if not obj_clean:
        raise ValueError("`object_def` must be a non-empty description of a single symbolic object.")
    for pat in _FORBIDDEN_EMPIRICAL_PROMPT_PATTERNS:
        if re.search(pat, obj_clean, flags=re.IGNORECASE):
            raise ValueError(
                f"Cannot build AI generation prompt for empirical data/plot {obj_clean!r}; "
                "empirical evidence must come from verified user data only."
            )

    structures = [str(s).strip() for s in (key_structures or []) if str(s).strip()]
    if not structures:
        structures = [obj_clean]
    struct_bullet = ", ".join(structures)
    angle_clean = str(view_angle or "front-isometric").strip()
    style_clean = str(stroke_and_palette or "clean scientific line-and-tint").strip()
    bg_clean = str(background or "transparent").strip()

    forbidden = [
        "NO text, letters, words, labels, acronyms, or typography of any kind",
        "NO numbers, digits, units, equations, or mathematical symbols",
        "NO coordinate axes, tick marks, gridlines, legends, or chart frames",
        "NO external relationship arrows, connector wires, callout lines, or flowchart boxes",
        "NO watermarks, drop shadows, cluttered background scenery, or multi-object collage",
    ]

    prompt_core = (
        f"Isolated single scientific symbolic illustration of: {obj_clean}. "
        f"Required visible structural features: {struct_bullet}. "
        f"Camera / projection: {angle_clean}, centered with clean outer margin for cropping. "
        f"Visual style: {style_clean}, uniform crisp contour strokes, restrained academic print tones, "
        f"high contrast at print scale, {bg_clean} background. "
        "STRICT NEGATIVE CONSTRAINTS: Do NOT render any text, letters, numbers, captions, "
        "axes, tick marks, or relationship arrows anywhere in the image; all labels and arrows "
        "will be added programmatically in vector code after asset verification."
    )

    checklist = [
        f"Single isolated object `{obj_clean}` is depicted cleanly without extra scene clutter.",
        f"All required structures are anatomically/mechanically recognizable: {struct_bullet}.",
        "Zero text, letters, numbers, watermarks, or garbled glyph artifacts appear anywhere.",
        "Zero embedded axes, tick marks, legends, or external relationship arrows appear.",
        f"Background is clean `{bg_clean}` (or cleanly keyed) and stroke weight remains legible at print column width.",
    ]

    checklist_block = "\n".join(f"  - [ ] {item}" for item in checklist)
    full_output = f"{prompt_core}\n\nPost-Generation Semantic Checklist:\n{checklist_block}"
    return IsolatedAssetPrompt(
        full_output,
        prompt_only=prompt_core,
        semantic_checklist=checklist,
        forbidden_elements=forbidden,
    )


# ==============================================================================
# 4. CONSTRAINT-PRESERVING REVISION CHECKER (`check_revision_preservation`)
# ==============================================================================


def _index_entities(spec: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    out: Dict[str, Dict[str, Any]] = {}
    for ent in spec.get("entities", []) or []:
        if isinstance(ent, dict):
            eid = str(ent.get("id") or ent.get("name") or "").strip()
            if eid:
                out[eid] = ent
    return out


def _extract_relations(spec: Dict[str, Any]) -> List[Tuple[str, str, Dict[str, Any]]]:
    rels: List[Tuple[str, str, Dict[str, Any]]] = []
    for rel in spec.get("relations", []) or []:
        if isinstance(rel, dict):
            u = str(rel.get("source") or rel.get("src") or rel.get("from") or "").strip()
            v = str(rel.get("target") or rel.get("dst") or rel.get("to") or "").strip()
            if u and v:
                rels.append((u, v, rel))
    return rels


def _collect_all_text(obj: Any) -> str:
    chunks: List[str] = []
    if isinstance(obj, str):
        chunks.append(obj)
    elif isinstance(obj, dict):
        for v in obj.values():
            chunks.append(_collect_all_text(v))
    elif isinstance(obj, list):
        for item in obj:
            chunks.append(_collect_all_text(item))
    return " ".join(c for c in chunks if c)


def check_revision_preservation(prev_spec: Dict[str, Any], next_spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    PaperBanana-Interact multi-turn revision check between `prev_spec` (Turn t) and
    `next_spec` (Turn t+1):
      - Permits local visual/layout/icon-asset edits (e.g. swapping a symbolic icon URI
        or switching panel composition layout).
      - Detects dropped or semantically mutated preserved entities.
      - Detects missing or reversed preserved directed relations (`u -> v` dropped or flipped to `v -> u`).
      - Detects changed empirical data provenance, units, or values.
      - Detects violated items in `revision_constraints.preserve`.
    """
    if not isinstance(prev_spec, dict) or not isinstance(next_spec, dict):
        raise TypeError("Both `prev_spec` and `next_spec` must be dicts.")

    prev_rc = prev_spec.get("revision_constraints") if isinstance(prev_spec.get("revision_constraints"), dict) else {}
    next_rc = next_spec.get("revision_constraints") if isinstance(next_spec.get("revision_constraints"), dict) else {}

    allow_drop_entities = {
        str(x).strip()
        for x in (list(prev_rc.get("allow_drop_entities", []) or []) + list(next_rc.get("allow_drop_entities", []) or []))
    }
    allow_modify_entities = {
        str(x).strip()
        for x in (list(prev_rc.get("allow_modify_entities", []) or []) + list(next_rc.get("allow_modify_entities", []) or []))
    }
    allow_drop_relations_raw = list(prev_rc.get("allow_drop_relations", []) or []) + list(
        next_rc.get("allow_drop_relations", []) or []
    )
    allow_drop_relations: set[Tuple[str, str]] = set()
    for item in allow_drop_relations_raw:
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            allow_drop_relations.add((str(item[0]).strip(), str(item[1]).strip()))
        elif isinstance(item, dict):
            u = str(item.get("source") or item.get("src") or "").strip()
            v = str(item.get("target") or item.get("dst") or "").strip()
            if u and v:
                allow_drop_relations.add((u, v))
        elif isinstance(item, str) and "->" in item:
            u, v = item.split("->", 1)
            allow_drop_relations.add((u.strip(), v.strip()))

    allow_data_update = bool(next_rc.get("allow_data_update", False) or prev_rc.get("allow_data_update", False))

    prev_ents = _index_entities(prev_spec)
    next_ents = _index_entities(next_spec)

    dropped_entities: List[str] = []
    mutated_entities: List[Dict[str, Any]] = []
    visual_edits: List[Dict[str, Any]] = []

    for eid, p_ent in prev_ents.items():
        if eid in allow_drop_entities:
            continue
        if eid not in next_ents:
            dropped_entities.append(eid)
            continue
        n_ent = next_ents[eid]

        # Record benign visual/icon/layout swaps
        for vk in sorted(VISUAL_OR_LAYOUT_ENTITY_KEYS):
            if vk in p_ent or vk in n_ent:
                if p_ent.get(vk) != n_ent.get(vk):
                    visual_edits.append({"entity_id": eid, "field": vk, "before": p_ent.get(vk), "after": n_ent.get(vk)})

        if eid in allow_modify_entities:
            continue

        # Check core semantic identity fields on preserved entities
        p_cat = _normalize_semantic_category(p_ent.get("category") or p_ent.get("role")) or _infer_entity_category(p_ent)
        n_cat = _normalize_semantic_category(n_ent.get("category") or n_ent.get("role")) or _infer_entity_category(n_ent)
        if p_cat != n_cat:
            mutated_entities.append({"entity_id": eid, "field": "semantic_category", "before": p_cat, "after": n_cat})

        for sem_key in ("label", "formula", "shape", "dimensions", "tensor_shape", "value", "units"):
            if sem_key in p_ent and p_ent.get(sem_key) is not None:
                if n_ent.get(sem_key) != p_ent.get(sem_key):
                    mutated_entities.append(
                        {"entity_id": eid, "field": sem_key, "before": p_ent.get(sem_key), "after": n_ent.get(sem_key)}
                    )

        p_prov = str(p_ent.get("provenance", "") or "").strip().lower()
        n_prov = str(n_ent.get("provenance", "") or "").strip().lower()
        if p_cat == "empirical_evidence" and ((p_prov and n_prov != p_prov) or n_prov in GENERATED_PROVENANCE_TOKENS):
            mutated_entities.append({"entity_id": eid, "field": "provenance", "before": p_prov, "after": n_prov})

    # 2. Directed relations preservation (missing or reversed arrows)
    prev_rels = _extract_relations(prev_spec)
    next_rels = _extract_relations(next_spec)
    next_rel_map: Dict[Tuple[str, str], List[Dict[str, Any]]] = {}
    for u, v, r_obj in next_rels:
        next_rel_map.setdefault((u, v), []).append(r_obj)

    missing_relations: List[Dict[str, str]] = []
    reversed_relations: List[Dict[str, Any]] = []

    for u, v, p_rel in prev_rels:
        if (u, v) in allow_drop_relations:
            continue
        if (u, v) in next_rel_map:
            p_lbl = str(p_rel.get("label", "") or "").strip()
            if p_lbl:
                n_lbls = {str(nr.get("label", "") or "").strip() for nr in next_rel_map[(u, v)]}
                if any(nl for nl in n_lbls) and p_lbl not in n_lbls:
                    mutated_entities.append(
                        {"relation": f"{u}->{v}", "field": "label", "before": p_lbl, "after": sorted(n_lbls)}
                    )
            continue
        if (v, u) in next_rel_map and (v, u) not in {(x, y) for x, y, _ in prev_rels}:
            reversed_relations.append({"source": u, "target": v, "reversed_to": f"{v}->{u}"})
        elif (v, u) in next_rel_map:
            # Either dropped (u, v) or reversed into duplicate (v, u)
            prev_vu_count = sum(1 for x, y, _ in prev_rels if (x, y) == (v, u))
            if len(next_rel_map[(v, u)]) > prev_vu_count:
                reversed_relations.append({"source": u, "target": v, "reversed_to": f"{v}->{u}"})
            else:
                missing_relations.append({"source": u, "target": v})
        else:
            missing_relations.append({"source": u, "target": v})

    # 3. Data provenance & empirical asset provenance preservation
    data_provenance_changes: List[Dict[str, Any]] = []
    prev_data = prev_spec.get("data")
    next_data = next_spec.get("data")
    if prev_data:
        if not next_data:
            if not allow_data_update:
                data_provenance_changes.append({"reason": "dropped_data_block", "before": prev_data, "after": next_data})
        elif isinstance(prev_data, dict) and isinstance(next_data, dict):
            n_prov = str(next_data.get("provenance", "") or "").strip().lower()
            if n_prov in GENERATED_PROVENANCE_TOKENS and not bool(next_data.get("is_demo", False)):
                data_provenance_changes.append(
                    {"reason": "empirical_data_degraded_to_generated", "before": prev_data.get("provenance"), "after": n_prov}
                )
            if not allow_data_update:
                for dk in ("provenance", "source", "source_ref", "dataset", "dataset_id", "sha256", "units", "raw_values", "values", "mean", "means"):
                    if dk in prev_data and prev_data.get(dk) != next_data.get(dk):
                        data_provenance_changes.append(
                            {"field": f"data.{dk}", "before": prev_data.get(dk), "after": next_data.get(dk)}
                        )
        elif prev_data != next_data and not allow_data_update:
            data_provenance_changes.append({"field": "data", "before": prev_data, "after": next_data})

    # Also check empirical_evidence entries inside `assets` manifest
    prev_emp_assets = {
        str(a.get("id") or a.get("entity_id")): a
        for a in (prev_spec.get("assets") or [])
        if isinstance(a, dict)
        and _normalize_semantic_category(a.get("role") or a.get("category")) == "empirical_evidence"
    }
    next_all_assets = {
        str(a.get("id") or a.get("entity_id")): a
        for a in (next_spec.get("assets") or [])
        if isinstance(a, dict)
    }
    for aid, p_ast in prev_emp_assets.items():
        if aid not in next_all_assets:
            if not allow_data_update:
                data_provenance_changes.append({"field": f"assets[{aid}]", "reason": "dropped_empirical_asset"})
        else:
            n_ast = next_all_assets[aid]
            n_aprov = str(n_ast.get("provenance", "") or "").strip().lower()
            p_aprov = str(p_ast.get("provenance", "") or "").strip().lower()
            if n_aprov in GENERATED_PROVENANCE_TOKENS or (not allow_data_update and p_aprov != n_aprov):
                data_provenance_changes.append(
                    {"field": f"assets[{aid}].provenance", "before": p_aprov, "after": n_aprov}
                )
            if not allow_data_update and "source" in p_ast and p_ast.get("source") != n_ast.get("source"):
                data_provenance_changes.append(
                    {"field": f"assets[{aid}].source", "before": p_ast.get("source"), "after": n_ast.get("source")}
                )

    # 4. Explicit `revision_constraints.preserve` items
    preserve_items: List[Any] = []
    for rc in (prev_rc, next_rc):
        p_list = rc.get("preserve")
        if isinstance(p_list, list):
            preserve_items.extend(p_list)
        for ek in rc.get("preserve_entities", []) or []:
            preserve_items.append(f"entity:{ek}")
        for rk in rc.get("preserve_relations", []) or []:
            if isinstance(rk, (list, tuple)) and len(rk) >= 2:
                preserve_items.append(f"relation:{rk[0]}->{rk[1]}")
            elif isinstance(rk, dict):
                preserve_items.append({"type": "relation", **rk})
            else:
                preserve_items.append(f"relation:{rk}")

    violated_preserve: List[Dict[str, Any]] = []
    prev_text_blob = _collect_all_text(prev_spec)
    next_text_blob = _collect_all_text(next_spec)

    for item in preserve_items:
        if isinstance(item, str):
            token = item.strip()
            if not token:
                continue
            if token.startswith("entity:"):
                eid = token.split(":", 1)[1].strip()
                if eid not in next_ents or any(m.get("entity_id") == eid for m in mutated_entities):
                    violated_preserve.append({"constraint": token, "reason": "preserved_entity_missing_or_mutated"})
            elif token.startswith("relation:") or "->" in token:
                rel_body = token.split(":", 1)[1].strip() if token.startswith("relation:") else token
                if "->" in rel_body:
                    u_s, v_s = [p.strip() for p in rel_body.split("->", 1)]
                    if (u_s, v_s) not in next_rel_map:
                        violated_preserve.append({"constraint": token, "reason": "preserved_relation_missing_or_reversed"})
            elif token.startswith(("term:", "terminology:")):
                phrase = token.split(":", 1)[1].strip()
                if phrase and (phrase in prev_text_blob or True) and phrase not in next_text_blob:
                    violated_preserve.append({"constraint": token, "reason": f"terminology_{phrase!r}_missing"})
            elif token in prev_spec:
                if prev_spec.get(token) != next_spec.get(token):
                    violated_preserve.append(
                        {
                            "constraint": token,
                            "reason": "preserved_spec_field_changed",
                            "before": prev_spec.get(token),
                            "after": next_spec.get(token),
                        }
                    )
            else:
                # Plain phrase / entity id / claim substring check
                if token in prev_ents:
                    if token not in next_ents:
                        violated_preserve.append({"constraint": token, "reason": "preserved_entity_dropped"})
                elif token in prev_text_blob and token not in next_text_blob:
                    violated_preserve.append({"constraint": token, "reason": "preserved_text_token_dropped"})
        elif isinstance(item, dict):
            ctype = str(item.get("type", "") or "").strip().lower()
            if ctype == "entity" or ("id" in item and "source" not in item and "field" not in item):
                eid = str(item.get("id", "")).strip()
                if eid and eid not in next_ents:
                    violated_preserve.append({"constraint": item, "reason": "preserved_entity_dropped"})
            elif ctype == "relation" or ("source" in item and "target" in item):
                u_s = str(item.get("source", "")).strip()
                v_s = str(item.get("target", "")).strip()
                if (u_s, v_s) not in next_rel_map:
                    violated_preserve.append({"constraint": item, "reason": "preserved_relation_missing_or_reversed"})
            elif "field" in item:
                fld = str(item["field"]).strip()
                expected_val = item["value"] if "value" in item else prev_spec.get(fld)
                if next_spec.get(fld) != expected_val:
                    violated_preserve.append(
                        {"constraint": item, "reason": "preserved_field_mismatch", "actual": next_spec.get(fld)}
                    )

    # Track layout/composition updates explicitly as allowed edits
    for lk in ("selected_candidate", "layout", "organization_logic", "target_size", "theme", "palette"):
        if prev_spec.get(lk) != next_spec.get(lk):
            visual_edits.append({"spec_field": lk, "before": prev_spec.get(lk), "after": next_spec.get(lk)})

    violations: List[str] = []
    if dropped_entities:
        violations.append(f"DROPPED_ENTITIES({','.join(dropped_entities)})")
    if mutated_entities:
        violations.append(f"MUTATED_ENTITIES({len(mutated_entities)})")
    if missing_relations:
        violations.append(f"MISSING_RELATIONS({len(missing_relations)})")
    if reversed_relations:
        violations.append(f"REVERSED_RELATIONS({len(reversed_relations)})")
    if data_provenance_changes:
        violations.append(f"DATA_PROVENANCE_CHANGES({len(data_provenance_changes)})")
    if violated_preserve:
        violations.append(f"VIOLATED_PRESERVE_CONSTRAINTS({len(violated_preserve)})")

    passed = len(violations) == 0
    return {
        "passed": passed,
        "preserved": passed,
        "dropped_entities": dropped_entities,
        "mutated_entities": mutated_entities,
        "missing_relations": missing_relations,
        "reversed_relations": reversed_relations,
        "data_provenance_changes": data_provenance_changes,
        "violated_preserve_constraints": violated_preserve,
        "allowed_visual_or_layout_edits": visual_edits,
        "violations": violations,
    }


# ==============================================================================
# CLI ENTRYPOINT (`validate-spec`, `route-assets`, `ai-prompt`, `check-revision`)
# ==============================================================================


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="figure_design_planner.py (v20) — Stdlib Figure IR Validator, 4-Way Asset Router, Isolated AI Prompt Builder & Revision Preservation Checker"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate-spec", help="Validate a v20 Figure IR specification (.json or .yaml)")
    p_val.add_argument("spec", help="Path to JSON or YAML Figure IR specification")

    p_rte = sub.add_parser("route-assets", help="Run 4-way semantic asset routing on a Figure IR spec or entity JSON/YAML")
    p_rte.add_argument("spec", help="Path to Figure IR spec or single-entity JSON/YAML (or inline JSON)")
    p_rte.add_argument("--domain", default="cs_ai", help="Scientific domain (`cs_ai`, `bio_med`, `neuro`)")
    p_rte.add_argument(
        "--image-gen-available",
        action="store_true",
        help="Enable `generate_isolated_ai_asset` fallback when curated symbolic libraries lack a match",
    )

    p_aip = sub.add_parser("ai-prompt", help="Build a disciplined text-free/axis-free/arrow-free isolated AI asset prompt")
    p_aip.add_argument("--object", required=True, dest="object_def", help="Single isolated symbolic object definition")
    p_aip.add_argument(
        "--structures",
        default="",
        help="Comma-separated list of key visible structures required on the object",
    )
    p_aip.add_argument("--view-angle", default="front-isometric", help="Camera / projection angle")
    p_aip.add_argument("--style", default="clean scientific line-and-tint", dest="stroke_and_palette", help="Stroke and palette discipline")
    p_aip.add_argument("--background", default="transparent", help="Background requirement (default: transparent)")
    p_aip.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON object with prompt and semantic_checklist")

    p_rev = sub.add_parser("check-revision", help="Verify PaperBanana-Interact constraint preservation across revision turns")
    p_rev.add_argument("prev_spec", help="Previous turn Figure IR (.json or .yaml)")
    p_rev.add_argument("next_spec", help="Next turn Figure IR (.json or .yaml)")

    args = parser.parse_args(argv)

    if args.cmd == "validate-spec":
        spec = load_spec_file(args.spec)
        rep = validate_figure_spec(spec)
        out = {k: v for k, v in rep.items() if k != "normalized_spec"}
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if rep["valid"] else 1

    if args.cmd == "route-assets":
        data = load_spec_file(args.spec)
        if "entities" in data and isinstance(data["entities"], list):
            rep = plan_figure_assets(data, domain=args.domain, image_gen_available=args.image_gen_available)
        else:
            rep = route_entity_asset(data, domain=args.domain, image_gen_available=args.image_gen_available)
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "ai-prompt":
        structs = [s.strip() for s in args.structures.split(",") if s.strip()] if args.structures else []
        prompt_res = build_isolated_ai_asset_prompt(
            args.object_def,
            structs,
            view_angle=args.view_angle,
            stroke_and_palette=args.stroke_and_palette,
            background=args.background,
        )
        if args.as_json:
            print(json.dumps(prompt_res.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(str(prompt_res))
        return 0

    if args.cmd == "check-revision":
        prev_s = load_spec_file(args.prev_spec)
        next_s = load_spec_file(args.next_spec)
        rep = check_revision_preservation(prev_s, next_s)
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0 if rep["passed"] else 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
