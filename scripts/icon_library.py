#!/usr/bin/env python3
"""
icon_library.py (v17) — 143 Handcrafted, Themeable, High-Silhouette Morandi Duotone
Pure-Vector SVG Icons (32x32 viewBox) across 11 Domain Categories for Top-Conference
Academic Architecture, AI Mechanism, Cognitive/Neuroscience & Systems Figures
(SIGMOD, VLDB, ICDE, OSDI, SOSP, NSDI, FAST, ISCA, ASPLOS, EuroSys, SIGCOMM,
NeurIPS, ICML, ICLR, CVPR, MLSys, and Nature/Science Communications).

v17 Upgrades (信·达·雅):
  - +12 fine-line academic-print AI Mechanism & Neuro-Cognitive icons (`V17_NEW_ICONS`,
    Category 11 `AI Mechanisms & Neuro-Cognitive`):
    `cortical_brain_lateral`, `cortical_brain_medial`, `cognitive_hierarchy`,
    `sae_dictionary`, `feature_attribution_heatmap`, `residual_skip_block`,
    `unet_skip_topology`, `contrastive_pair_matrix`, `router_gate_top_k`,
    `hallucination_probe`, `causal_intervention_clamp`, `cvd_prism_check`.

v14 Upgrades:
  - +20 stacked-layer & geometric composite scientific icons (`V14_NEW_ICONS`):
    Graph Theory / Neural Nets (`neural_net`, `gnn_graph`, `attention_matrix`,
    `transformer_stack`, `moe_experts_stack`), Compute Silicon (`gpu_chip`,
    `gpu_card_stack`, `simd_register_stack`, `mma_tile_3d`), Stacked Tensors &
    Storage (`tensor_stack`, `kv_cache_pages`, `hbm_stack`, `nvme_ssd_stack`,
    `bit_planes`, `checkpoint_delta`, `embedding_space`), and Retrieval / DB
    Internals (`vector_index`, `bplus_tree`, `page_pool`, `chained_hash_buckets`).
  - v14 Authentic Academic Print Aesthetic (Anti-Cartoon Engineering Blueprint):
    All 20 new v14 scientific icons and `make_stacked_layer_svg` use crisp
    0.80-1.05px dark-ink linework, mitered sharp/micro-chamfered corners
    (`rx=0..0.5`), and restrained white/ultra-light fills with minimal single-hue
    accent emphasis (matching published OSDI/SIGMOD/VLDB/ISCA vector schematics).
  - Generic geometric stack constructor `make_stacked_layer_svg(...)` for
    synthesizing custom 2-4 layer offset rectangular or isometric stacked icons
    in any active whole-paper theme.

Design Guarantees:
  - 100% pure-vector SVG (0 <image>, 0 <pattern>, 0 <filter>, 0 <text>, 0 raster effects)
  - Dual-scale legibility: crisp BOTH inside 16-20px labels AND as 28-48px borderless
    pictorial schematics (`add_icon_tile` / `add_split_stage` / `add_actor_node`)
  - v14 print icons: fine 0.80-1.05px dark charcoal contours + sharp engineering geometry
    (v11 icons preserved 100% intact for backwards compatibility)
  - Zero hardcoded hexes outside `PALETTE` / `ACCENT_THEMES`: inherits `set_paper_theme(...)`
    atomically across ALL 6 curated whole-paper themes × 12 harmonious color families
  - 100% backwards-compatible with all 111 v11 icon names and `build_default_icons()`
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from palette_themes import (
        ACCENT_THEMES,
        COLOR_FAMILIES,
        PALETTE,
        THEME_NAMES,
        get_active_theme,
        list_themes,
        set_paper_theme,
    )
except ImportError:
    import importlib.util as _ilu
    _pt_spec = _ilu.spec_from_file_location("palette_themes", Path(__file__).resolve().parent / "palette_themes.py")
    assert _pt_spec and _pt_spec.loader
    _pt_mod = _ilu.module_from_spec(_pt_spec)
    _pt_spec.loader.exec_module(_pt_mod)
    ACCENT_THEMES = _pt_mod.ACCENT_THEMES
    COLOR_FAMILIES = _pt_mod.COLOR_FAMILIES
    PALETTE = _pt_mod.PALETTE
    THEME_NAMES = _pt_mod.THEME_NAMES
    get_active_theme = _pt_mod.get_active_theme
    list_themes = _pt_mod.list_themes
    set_paper_theme = _pt_mod.set_paper_theme


def _wrap32(body: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" '
        'viewBox="0 0 32 32" fill="none" stroke-linecap="round" '
        f'stroke-linejoin="round">{body}</svg>'
    )


def _wrap32_print(body: str) -> str:
    """Academic-print technical schematic wrapper (sharp miters, fine ink linework)."""
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" '
        'viewBox="0 0 32 32" fill="none" stroke-linecap="butt" '
        f'stroke-linejoin="miter" stroke-miterlimit="3">{body}</svg>'
    )


# ==============================================================================
# ICON METADATA REGISTRY: name -> (category, default_accent, short_label)
# ==============================================================================

ICON_CATALOG: Dict[str, Tuple[str, str, str]] = {
    # 1. Multimodal Media (9 — NEW in v10)
    "audio_note":      ("Multimodal Media",        "blue",   "Audio / Music Track"),
    "audio_wave":      ("Multimodal Media",        "cyan",   "Waveform / Spectrogram"),
    "video_cam":       ("Multimodal Media",        "coral",  "Video Camera Stream"),
    "video_film":      ("Multimodal Media",        "plum",   "Video Clip / Filmstrip"),
    "image_frame":     ("Multimodal Media",        "amber",  "Image / Picture Frame"),
    "pdf_doc":         ("Multimodal Media",        "red",    "PDF / Rich Document"),
    "table_grid":      ("Multimodal Media",        "slate",  "Structured Data Grid"),
    "table_analytics": ("Multimodal Media",        "indigo", "Lake / Analytics Table"),
    "text_corpus":     ("Multimodal Media",        "sage",   "Text Corpus / Chunks"),

    # 2. Cloud & Container Infra (14 — 10 v10 + 4 NEW in v11)
    "container_cube":  ("Cloud & Container Infra", "teal",   "3D Container / Pod"),
    "k8s_pod":         ("Cloud & Container Infra", "blue",   "K8s Cluster Pod"),
    "cloud_upload":    ("Cloud & Container Infra", "blue",   "Cloud Object Upload"),
    "catalog_list":    ("Cloud & Container Infra", "slate",  "Metadata Catalog"),
    "db_search":       ("Cloud & Container Infra", "indigo", "DB Query / Planner"),
    "worker_pool":     ("Cloud & Container Infra", "teal",   "Replicated Worker Pool"),
    "shared_mem":      ("Cloud & Container Infra", "cyan",   "Shared Mem (/dev/shm)"),
    "gpu_card":        ("Cloud & Container Infra", "plum",   "Discrete PCIe GPU"),
    "mps_slices":      ("Cloud & Container Infra", "indigo", "GPU MPS / MIG Slices"),
    "object_bucket":   ("Cloud & Container Infra", "olive",  "Object Store Bucket"),
    "microvm_sandbox": ("Cloud & Container Infra", "amber",  "MicroVM / KVM Sandbox"),
    "raft_consensus":  ("Cloud & Container Infra", "indigo", "Raft Quorum Consensus"),
    "spot_preempt":    ("Cloud & Container Infra", "red",    "Spot Preemption Event"),
    "multi_cloud":     ("Cloud & Container Infra", "cyan",   "Multi-Cloud Federation"),

    # 3. Dataflow & Queues (9 — 8 v10 + 1 NEW in v11)
    "slot_queue":      ("Dataflow & Queues",       "amber",  "Bounded Slot Queue"),
    "ring_buffer":     ("Dataflow & Queues",       "cyan",   "Circular Ring Buffer"),
    "dataframe":       ("Dataflow & Queues",       "blue",   "Partitioned DataFrame"),
    "scheduler_dag":   ("Dataflow & Queues",       "indigo", "Operator Task DAG"),
    "batch_stack":     ("Dataflow & Queues",       "amber",  "Collated Tensor Batch"),
    "backpressure":    ("Dataflow & Queues",       "coral",  "Backpressure Signal"),
    "prefetch_pipe":   ("Dataflow & Queues",       "teal",   "Async Prefetch Pipe"),
    "shard_balance":   ("Dataflow & Queues",       "sage",   "Shard Load Balance"),
    "thread_pool":     ("Dataflow & Queues",       "blue",   "Concurrent Thread Pool"),

    # 4. Hardware & Compute (14 — 10 existing + 4 NEW in v11)
    "gpu":             ("Hardware & Compute",      "blue",   "GPU / HBM Die"),
    "gpu_cluster":     ("Hardware & Compute",      "blue",   "Multi-GPU NVLink"),
    "cpu":             ("Hardware & Compute",      "teal",   "Multi-Core CPU"),
    "cpu_ram":         ("Hardware & Compute",      "teal",   "Host CPU + DRAM"),
    "ram":             ("Hardware & Compute",      "teal",   "DRAM / HBM DIMM"),
    "tensor_core":     ("Hardware & Compute",      "blue",   "Tensor Core MMA"),
    "server_node":     ("Hardware & Compute",      "slate",  "Server Blade"),
    "cluster_nodes":   ("Hardware & Compute",      "indigo", "Distributed Cluster"),
    "network_nic":     ("Hardware & Compute",      "amber",  "RDMA / NIC"),
    "pcie_bus":        ("Hardware & Compute",      "slate",  "PCIe / DMA Bus"),
    "nvlink_fabric":   ("Hardware & Compute",      "indigo", "NVLink / RDMA Fabric"),
    "cxl_switch":      ("Hardware & Compute",      "cyan",   "CXL Memory Switch"),
    "simd_lanes":      ("Hardware & Compute",      "teal",   "SIMD Vector Lanes"),
    "os_kernel":       ("Hardware & Compute",      "slate",  "OS Kernel / Ring 0"),

    # 5. Storage & Indexes (19 — 12 existing + 7 NEW in v11)
    "database":        ("Storage & Indexes",       "blue",   "Relational DB"),
    "nvme":            ("Storage & Indexes",       "slate",  "NVMe Storage"),
    "nvme_coral":      ("Storage & Indexes",       "coral",  "Cold NVMe Tier"),
    "ssd_card":        ("Storage & Indexes",       "coral",  "M.2 NVMe SSD"),
    "cloud_store":     ("Storage & Indexes",       "blue",   "Cloud S3 / OSS"),
    "table_col":       ("Storage & Indexes",       "teal",   "Columnar Table"),
    "btree_index":     ("Storage & Indexes",       "teal",   "B+-Tree / Radix"),
    "hnsw_graph":      ("Storage & Indexes",       "indigo", "HNSW Graph Index"),
    "buffer_pool":     ("Storage & Indexes",       "amber",  "Slotted Buffer"),
    "wal_log":         ("Storage & Indexes",       "amber",  "WAL / Journal"),
    "compress_zip":    ("Storage & Indexes",       "teal",   "Compression Codec"),
    "cache_sram":      ("Storage & Indexes",       "amber",  "On-Chip SRAM"),
    "lsm_tree":        ("Storage & Indexes",       "teal",   "LSM-Tree / MergeTree"),
    "bloom_filter":    ("Storage & Indexes",       "indigo", "Bloom Filter Probes"),
    "hash_table":      ("Storage & Indexes",       "blue",   "Hash Table Buckets"),
    "page_table":      ("Storage & Indexes",       "indigo", "Virtual→Phys Page Map"),
    "key_value":       ("Storage & Indexes",       "amber",  "Key-Value Store / Pair"),
    "disk_hdd":        ("Storage & Indexes",       "bronze", "HDD Spinning Platter"),
    "checkpoint_snap": ("Storage & Indexes",       "bronze", "Checkpoint Snapshot"),

    # 6. AI & LLM Runtime (13 — 11 v10 + 2 NEW in v11)
    "transformer":     ("AI & LLM Runtime",        "indigo", "Transformer Stack"),
    "attention_head":  ("AI & LLM Runtime",        "blue",   "Attention QK^T·V"),
    "kv_cache":        ("AI & LLM Runtime",        "blue",   "Paged KV Cache"),
    "lora_adapter":    ("AI & LLM Runtime",        "amber",  "LoRA Adapter"),
    "moe_router":      ("AI & LLM Runtime",        "amber",  "MoE Expert Gate"),
    "vector_embed":    ("AI & LLM Runtime",        "indigo", "Vector Embedding"),
    "llm_prompt":      ("AI & LLM Runtime",        "teal",   "LLM Prompt / Chat"),
    "ssm_state":       ("AI & LLM Runtime",        "indigo", "SSM State Loop"),
    "quant_bits":      ("AI & LLM Runtime",        "coral",  "INT8/INT4 Quant"),
    "ai_sparkle":      ("AI & LLM Runtime",        "plum",   "AI / LLM Function"),
    "model_weights":   ("AI & LLM Runtime",        "indigo", "Neural Model Weights"),
    "token_seq":       ("AI & LLM Runtime",        "blue",   "Token Sequence (P+D)"),
    "radix_tree":      ("AI & LLM Runtime",        "sage",   "Radix / Prefix Tree"),

    # 7. Clients & Streams (7 — existing, contour-upgraded in v10)
    "user":            ("Clients & Streams",       "slate",  "User / Analyst"),
    "users_multi":     ("Clients & Streams",       "blue",   "Multi-Tenant Clients"),
    "query_sql":       ("Clients & Streams",       "blue",   "SQL / Hybrid Query"),
    "terminal":        ("Clients & Streams",       "slate",  "CLI / Runtime Shell"),
    "stream_events":   ("Clients & Streams",       "coral",  "Update / CDC Stream"),
    "queue_fifo":      ("Clients & Streams",       "amber",  "Request Batch Queue"),
    "file":            ("Clients & Streams",       "slate",  "Document / Corpus"),

    # 8. Operators & Control (14 — 11 v10 + 3 NEW in v11)
    "switch":          ("Operators & Control",     "amber",  "Adaptive Router"),
    "funnel":          ("Operators & Control",     "teal",   "Predicate Filter"),
    "merge_join":      ("Operators & Control",     "blue",   "Relational Join"),
    "scissors":        ("Operators & Control",     "red",    "Pruning / Early-Exit"),
    "gear":            ("Operators & Control",     "teal",   "Compaction / Engine"),
    "scheduler":       ("Operators & Control",     "amber",  "Warp / Task Sched."),
    "compiler_ir":     ("Operators & Control",     "indigo", "Query CBO / IR"),
    "bolt":            ("Operators & Control",     "blue",   "Fused GPU Kernel"),
    "recycle":         ("Operators & Control",     "teal",   "Refresh / Eviction"),
    "udf_code":        ("Operators & Control",     "teal",   "User-Defined Function"),
    "shuffle_mesh":    ("Operators & Control",     "coral",  "All-to-All Shuffle"),
    "live_migrate":    ("Operators & Control",     "teal",   "Live Migration Arc"),
    "fsm_automaton":   ("Operators & Control",     "plum",   "Finite State Machine"),
    "evict_trash":     ("Operators & Control",     "coral",  "Evict / Drop Reject"),

    # 9. Verify & Metrics (12 — 11 v10 + 1 NEW in v11)
    "shield":          ("Verify & Metrics",        "sage",   "Certified Safety"),
    "check_cert":      ("Verify & Metrics",        "sage",   "Formal Certificate"),
    "lock":            ("Verify & Metrics",        "teal",   "MVCC / Epoch Lock"),
    "epoch_fence":     ("Verify & Metrics",        "coral",  "Version Fence"),
    "target":          ("Verify & Metrics",        "blue",   "SLA / Objective"),
    "magnifier":       ("Verify & Metrics",        "indigo", "Property Examiner"),
    "gauge_perf":      ("Verify & Metrics",        "teal",   "Roofline / Perf"),
    "alert":           ("Verify & Metrics",        "red",    "Drift / Staleness"),
    "clock":           ("Verify & Metrics",        "slate",  "Latency / TTFT"),
    "chart_mini":      ("Verify & Metrics",        "blue",   "Telemetry / Stats"),
    "telemetry_pulse": ("Verify & Metrics",        "bronze", "Runtime Stats Monitor"),
    "profiler_trace":  ("Verify & Metrics",        "amber",  "Gantt Trace Profiler"),

    # 10. Scientific & Stacked Composites (20 NEW in v14 — Graph/NN, Silicon, Stacked Tensors/Storage, DB)
    "neural_net":           ("Scientific & Stacked Composites", "blue",   "MLP Neural Network (3-4-2)"),
    "gnn_graph":            ("Scientific & Stacked Composites", "indigo", "GNN Multi-Hop Graph"),
    "attention_matrix":     ("Scientific & Stacked Composites", "blue",   "Causal Attention Matrix"),
    "transformer_stack":    ("Scientific & Stacked Composites", "indigo", "Stacked Transformer Layers"),
    "moe_experts_stack":    ("Scientific & Stacked Composites", "amber",  "MoE Stacked Expert FFNs"),
    "gpu_chip":             ("Scientific & Stacked Composites", "blue",   "GPU Die (4x4 SM Array)"),
    "gpu_card_stack":       ("Scientific & Stacked Composites", "plum",   "Stacked PCIe GPU Cards"),
    "simd_register_stack":  ("Scientific & Stacked Composites", "teal",   "Stacked AVX-512 SIMD Lanes"),
    "mma_tile_3d":          ("Scientific & Stacked Composites", "blue",   "3D Tensor Core MMA Tile"),
    "tensor_stack":         ("Scientific & Stacked Composites", "blue",   "4-Slice Stacked 3D Tensor"),
    "kv_cache_pages":       ("Scientific & Stacked Composites", "teal",   "Stacked Paged KV Blocks"),
    "hbm_stack":            ("Scientific & Stacked Composites", "cyan",   "3D HBM Stack + TSV Vias"),
    "nvme_ssd_stack":       ("Scientific & Stacked Composites", "coral",  "Stacked NVMe Flash Array"),
    "bit_planes":           ("Scientific & Stacked Composites", "indigo", "Progressive Bit-Plane Stack"),
    "checkpoint_delta":     ("Scientific & Stacked Composites", "bronze", "Stacked Delta Checkpoints"),
    "embedding_space":      ("Scientific & Stacked Composites", "indigo", "3D Latent Embedding Space"),
    "vector_index":         ("Scientific & Stacked Composites", "blue",   "k-NN Vector Cluster Index"),
    "bplus_tree":           ("Scientific & Stacked Composites", "teal",   "B+-Tree + Leaf Chain"),
    "page_pool":            ("Scientific & Stacked Composites", "amber",  "3x3 Slotted Page Pool"),
    "chained_hash_buckets": ("Scientific & Stacked Composites", "blue",   "Chained Hash Buckets"),

    # 11. AI Mechanisms & Neuro-Cognitive (12 NEW in v17 — 信·达·雅 Fine-Line Academic Print)
    "cortical_brain_lateral":      ("AI Mechanisms & Neuro-Cognitive", "indigo", "Lateral Cortical Hemisphere"),
    "cortical_brain_medial":       ("AI Mechanisms & Neuro-Cognitive", "teal",   "Medial Cortex & Cingulate"),
    "cognitive_hierarchy":         ("AI Mechanisms & Neuro-Cognitive", "indigo", "Hierarchical Cognitive Partition"),
    "sae_dictionary":              ("AI Mechanisms & Neuro-Cognitive", "blue",   "Sparse Autoencoder Dictionary"),
    "feature_attribution_heatmap": ("AI Mechanisms & Neuro-Cognitive", "coral",  "Grad-CAM Attribution Contour"),
    "residual_skip_block":         ("AI Mechanisms & Neuro-Cognitive", "blue",   "ResNet Identity Skip + ⊕"),
    "unet_skip_topology":          ("AI Mechanisms & Neuro-Cognitive", "teal",   "U-Net Multi-Scale Skip Topology"),
    "contrastive_pair_matrix":     ("AI Mechanisms & Neuro-Cognitive", "blue",   "CLIP N×N Contrastive Matrix"),
    "router_gate_top_k":           ("AI Mechanisms & Neuro-Cognitive", "amber",  "Sparse Top-k MoE Router Fan"),
    "hallucination_probe":         ("AI Mechanisms & Neuro-Cognitive", "coral",  "Linear Probe Separation Plane"),
    "causal_intervention_clamp":   ("AI Mechanisms & Neuro-Cognitive", "plum",   "Causal Activation Clamp do(h)"),
    "cvd_prism_check":             ("AI Mechanisms & Neuro-Cognitive", "teal",   "Perceptual & CVD Ramp Prism"),
}

V14_NEW_ICONS: Tuple[str, ...] = (
    "neural_net",
    "gnn_graph",
    "attention_matrix",
    "transformer_stack",
    "moe_experts_stack",
    "gpu_chip",
    "gpu_card_stack",
    "simd_register_stack",
    "mma_tile_3d",
    "tensor_stack",
    "kv_cache_pages",
    "hbm_stack",
    "nvme_ssd_stack",
    "bit_planes",
    "checkpoint_delta",
    "embedding_space",
    "vector_index",
    "bplus_tree",
    "page_pool",
    "chained_hash_buckets",
)

V17_NEW_ICONS: Tuple[str, ...] = (
    "cortical_brain_lateral",
    "cortical_brain_medial",
    "cognitive_hierarchy",
    "sae_dictionary",
    "feature_attribution_heatmap",
    "residual_skip_block",
    "unet_skip_topology",
    "contrastive_pair_matrix",
    "router_gate_top_k",
    "hallucination_probe",
    "causal_intervention_clamp",
    "cvd_prism_check",
)

# Explicit alias for tooling expecting ICON_META
ICON_META: Dict[str, Tuple[str, str, str]] = ICON_CATALOG

ICON_CATEGORIES: List[str] = [
    "Multimodal Media",
    "Cloud & Container Infra",
    "Dataflow & Queues",
    "Hardware & Compute",
    "Storage & Indexes",
    "AI & LLM Runtime",
    "Clients & Streams",
    "Operators & Control",
    "Verify & Metrics",
    "Scientific & Stacked Composites",
    "AI Mechanisms & Neuro-Cognitive",
]

# Category display metadata: category -> (header_accent_family, representative_icon)
ICON_CATEGORY_META: Dict[str, Tuple[str, str]] = {
    "Multimodal Media":                ("coral",  "image_frame"),
    "Cloud & Container Infra":         ("cyan",   "container_cube"),
    "Dataflow & Queues":               ("amber",  "slot_queue"),
    "Hardware & Compute":              ("blue",   "gpu"),
    "Storage & Indexes":               ("teal",   "database"),
    "AI & LLM Runtime":                ("indigo", "transformer"),
    "Clients & Streams":               ("slate",  "users_multi"),
    "Operators & Control":             ("plum",   "switch"),
    "Verify & Metrics":                ("sage",   "shield"),
    "Scientific & Stacked Composites": ("blue",   "tensor_stack"),
    "AI Mechanisms & Neuro-Cognitive": ("indigo", "cortical_brain_lateral"),
}


def make_stacked_layer_svg(
    layers: int = 3,
    *,
    dx: float = 2.6,
    dy: float = -2.4,
    accent: str = "blue",
    shape: str = "rect",
    front_fill: str = "white",
    header_bar: bool = False,
    rx: float = 0.0,
    inner_svg: str = "",
    badge_svg: str = "",
    stroke_width: float = 0.95,
) -> str:
    """
    Generic pure-vector geometric stack synthesizer (32x32 viewBox, 0 rasters, 0 text).
    Generates crisp 2-4 layer offset rectangular plates (`shape="rect"`) or isometric
    thin wafers/slices (`shape="iso"`) in fine-line academic print schematic style
    (0.85-1.05px dark charcoal ink lines, sharp corners by default, restrained flat fills).

    Parameters
    ----------
    layers : int
        Number of stacked slices (clamped to 2..4).
    dx, dy : float
        Per-layer horizontal/vertical offset from front-most slice toward back layers.
    accent : str
        Any of the 12 `palette_themes` color families (`blue`, `teal`, `coral`, etc.).
    shape : str
        `"rect"` for offset plates/pages/blocks or `"iso"` for isometric thin slices.
    front_fill : str
        `"white"`, `"lt"`, `"mid"`, `"ln"`, or `"bar"` for the front/top slice fill.
    header_bar : bool
        If True (with `shape="rect"`), adds a subtle thin top band on the front plate.
    rx : float
        Corner radius for `"rect"` plates (default 0.0 for crisp technical drafting).
    inner_svg : str
        Optional pure-vector SVG markup rendered on top of the front slice.
    badge_svg : str
        Optional pure-vector SVG schematic annotation rendered last.
    stroke_width : float
        Contour stroke width in px (0.85-1.05 recommended for authentic academic print).
    """
    n = max(2, min(4, int(layers)))
    th = ACCENT_THEMES.get(accent, ACCENT_THEMES["blue"])
    S = PALETTE["stroke"]
    W = PALETTE["white"]
    LT, MID, LN, BAR = th["lt"], th["mid"], th["ln"], th["bar"]
    front_map = {"white": W, "lt": LT, "mid": MID, "ln": LN, "bar": BAR}
    f_front = front_map.get(front_fill, W)

    # Restrained back-to-front print shading (white -> ultra-light -> soft tint)
    back_fills = [W, LT, MID, LN]
    parts: List[str] = []

    if shape == "iso":
        # Vertical stack of thin isometric wafers centered around x=16
        step_y = max(3.6, min(6.0, abs(dy) if dy != 0 else 4.8))
        total_h = (n - 1) * step_y
        base_cy = 16.0 + total_h * 0.5
        rx_iso, ry_iso = 11.8, 4.6
        for i in range(n - 1, -1, -1):
            cy = base_cy - i * step_y
            if i == 0:
                fill_c = f_front
                sw_i = stroke_width + 0.08
            else:
                fill_c = back_fills[max(0, min(len(back_fills) - 1, n - 1 - i))]
                sw_i = max(0.80, stroke_width - 0.10)
            pts = (
                f"16.0,{cy - ry_iso:.2f} {16.0 + rx_iso:.2f},{cy:.2f} "
                f"16.0,{cy + ry_iso:.2f} {16.0 - rx_iso:.2f},{cy:.2f}"
            )
            parts.append(f'<polygon points="{pts}" fill="{fill_c}" stroke="{S}" stroke-width="{sw_i:.2f}"/>')
        if inner_svg:
            parts.append(inner_svg)
        if badge_svg:
            parts.append(badge_svg)
        return _wrap32_print("".join(parts))

    # Default: offset rectangular technical plates/pages/matrices (back-to-front painter's order)
    span_x = abs(dx) * (n - 1)
    span_y = abs(dy) * (n - 1)
    card_w = max(12.0, 26.4 - span_x)
    card_h = max(12.0, 26.4 - span_y)
    # Front card anchor keeps the whole stack optically centered inside [2.8 .. 29.2]
    x0 = 2.8 + (span_x if dx < 0 else 0.0)
    y0 = 2.8 + (span_y if dy < 0 else 0.0)
    rx_attr = f' rx="{rx:.2f}"' if rx > 0 else ""

    for i in range(n - 1, -1, -1):
        cx = x0 + i * dx
        cy = y0 + i * dy
        if i == 0:
            fill_c = f_front
            sw_i = stroke_width + 0.08
        else:
            fill_c = back_fills[min(len(back_fills) - 1, n - 1 - i)]
            sw_i = max(0.80, stroke_width - 0.10)
        parts.append(
            f'<rect x="{cx:.2f}" y="{cy:.2f}" width="{card_w:.2f}" height="{card_h:.2f}"'
            f'{rx_attr} fill="{fill_c}" stroke="{S}" stroke-width="{sw_i:.2f}"/>'
        )

    if header_bar:
        hb_h = min(4.2, card_h * 0.22)
        parts.append(
            f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{card_w:.2f}" height="{hb_h:.2f}"'
            f'{rx_attr} fill="{MID}" stroke="{S}" stroke-width="{stroke_width:.2f}"/>'
        )
    if inner_svg:
        parts.append(inner_svg)
    if badge_svg:
        parts.append(badge_svg)
    return _wrap32_print("".join(parts))


def list_icons(category: Optional[str] = None) -> List[str]:
    """Return icon names in registry order (optionally filtered by category)."""
    if category is None:
        return list(ICON_CATALOG.keys())
    return [k for k, (cat, _, _) in ICON_CATALOG.items() if cat == category]


def render_icon(name: str, accent: Optional[str] = None) -> str:
    """
    Render a crisp 32x32 pure-vector Morandi duotone SVG icon.
    `accent`: optional theme override from all 12 families:
      'blue', 'teal', 'sage', 'amber', 'coral', 'red',
      'indigo', 'plum', 'cyan', 'olive', 'bronze', 'slate'.
    """
    if name not in ICON_CATALOG:
        raise KeyError(f"Unknown icon '{name}'. Available ({len(ICON_CATALOG)}): {', '.join(ICON_CATALOG)}")
    _, default_acc, _ = ICON_CATALOG[name]
    th = ACCENT_THEMES.get(accent or default_acc, ACCENT_THEMES[default_acc])
    S = PALETTE["stroke"]
    W = PALETTE["white"]
    SUB = PALETTE["ink_sub"]
    LT, MID, LN, BAR, MAIN, DK = th["lt"], th["mid"], th["ln"], th["bar"], th["main"], th["dk"]
    # v12 Pure single-hue icon discipline: secondary accents follow the icon's own tonal ramp!
    AMB = DK
    AMB_MID = LT
    RED = MAIN
    RED_MID = MID

    # ==========================================================================
    # 1. MULTIMODAL MEDIA (9 NEW)
    # ==========================================================================
    if name == "audio_note":
        return _wrap32(
            # Bold slanted top beam connecting two eighth notes (Fig. 4 style)
            f'<polygon points="12.2,6.2 26.2,3.8 26.2,8.4 12.2,10.8" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            # Twin bold stems
            f'<line x1="12.5" y1="9.6" x2="12.5" y2="23.5" stroke="{S}" stroke-width="2.0"/>'
            f'<line x1="25.6" y1="7.4" x2="25.6" y2="21.4" stroke="{S}" stroke-width="2.0"/>'
            # Left & right tilted noteheads with crisp white specular dot
            f'<ellipse cx="9.1" cy="24.2" rx="4.2" ry="3.1" transform="rotate(-18 9.1 24.2)" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<circle cx="7.9" cy="23.3" r="0.85" fill="{W}" stroke="none"/>'
            f'<ellipse cx="22.2" cy="22.0" rx="4.2" ry="3.1" transform="rotate(-18 22.2 22.0)" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<circle cx="21.0" cy="21.1" r="0.85" fill="{W}" stroke="none"/>'
        )

    if name == "audio_wave":
        bars = [
            (3.8,  13.0, 6.0,  MID),
            (7.5,  9.5,  13.0, LN),
            (11.2, 5.5,  21.0, BAR),
            (14.9, 8.5,  15.0, LN),
            (18.6, 4.5,  23.0, BAR),
            (22.3, 10.0, 12.0, LN),
            (26.0, 12.5, 7.0,  MID),
        ]
        return _wrap32(
            f'<line x1="2.5" y1="16" x2="29.5" y2="16" stroke="{LN}" stroke-width="1.35"/>'
            + "".join(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="2.4" height="{h:.1f}" rx="1.2" fill="{col}" stroke="{S}" stroke-width="1.35"/>'
                for x, y, h, col in bars
            )
        )

    if name == "video_cam":
        return _wrap32(
            # Bold camcorder body + viewfinder detail + side lens trapezoid (Fig. 4 style)
            f'<rect x="3.2" y="8.2" width="18.4" height="15.6" rx="3.4" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="6.0" y="11.2" width="7.8" height="4.8" rx="1.2" fill="{LT}" stroke="{S}" stroke-width="1.2"/>'
            f'<circle cx="17.8" cy="12.6" r="1.45" fill="{W}" stroke="none"/>'
            f'<line x1="6.4" y1="19.6" x2="14.2" y2="19.6" stroke="{LT}" stroke-width="1.4"/>'
            f'<path d="M21.4 13.6L27.1 9.6a1.15 1.15 0 0 1 1.8 0.95v10.9a1.15 1.15 0 0 1-1.8 0.95l-5.7-4.0z" '
            f'fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "video_film":
        holes = "".join(
            f'<rect x="{x:.1f}" y="7.5" width="2.5" height="2.0" rx="0.4" fill="{W}" stroke="none"/>'
            f'<rect x="{x:.1f}" y="22.5" width="2.5" height="2.0" rx="0.4" fill="{W}" stroke="none"/>'
            for x in (6.2, 11.7, 17.3, 22.8)
        )
        return _wrap32(
            f'<rect x="3.5" y="5.8" width="25" height="20.4" rx="2.4" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            + holes
            + f'<rect x="4.4" y="10.8" width="23.2" height="10.4" fill="{LT}" stroke="{S}" stroke-width="1.15"/>'
            f'<polygon points="13.4,12.4 20.6,16.0 13.4,19.6" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="3.5" y="5.8" width="25" height="20.4" rx="2.4" fill="none" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "image_frame":
        return _wrap32(
            # Crisp landscape picture frame with sun + twin mountain silhouettes (Fig. 4 style)
            f'<rect x="3.5" y="5.5" width="25" height="21" rx="2.6" fill="{LT}" stroke="{S}" stroke-width="1.85"/>'
            f'<circle cx="10.2" cy="11.4" r="2.7" fill="{BAR}" stroke="{S}" stroke-width="1.4"/>'
            f'<polygon points="4.6,25.6 10.6,17.2 16.4,25.6" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<polygon points="11.4,25.6 19.6,13.6 27.4,25.6" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.5" y="5.5" width="25" height="21" rx="2.6" fill="none" stroke="{S}" stroke-width="1.85"/>'
        )

    if name == "pdf_doc":
        return _wrap32(
            # Folded-corner page with pure-vector PDF banner (0 <text> font variance)
            f'<path d="M6.8 3.5h12.2L25.5 10v18.5H6.8z" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<polygon points="19.0,3.5 19.0,10.0 25.5,10.0" fill="{MID}" stroke="{S}" stroke-width="1.45"/>'
            f'<line x1="10.0" y1="8.8" x2="15.8" y2="8.8" stroke="{DK}" stroke-width="1.4"/>'
            # Bold straddling accent PDF bar
            f'<rect x="3.8" y="12.6" width="18.6" height="7.4" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
            # Vector P, D, F strokes in white
            f'<path d="M6.9 18.2v-3.8h1.8a1.05 1.05 0 0 1 0 2.1H6.9" stroke="{W}" stroke-width="1.35"/>'
            f'<path d="M11.6 18.2v-3.8h1.3a1.9 1.9 0 0 1 0 3.8z" stroke="{W}" stroke-width="1.35"/>'
            f'<path d="M16.8 18.2v-3.8h2.5M16.8 16.3h1.9" stroke="{W}" stroke-width="1.35"/>'
            # Document body lines below banner
            f'<path d="M10.0 23.0h12.0M10.0 25.8h8.5" stroke="{DK}" stroke-width="1.45"/>'
        )

    if name == "table_grid":
        return _wrap32(
            # Bold dark-header 3x3 structured grid (Fig. 4 Structured Data style)
            f'<rect x="4.0" y="4.5" width="24" height="23" rx="2.2" fill="{W}" stroke="{S}" stroke-width="1.85"/>'
            f'<rect x="4.8" y="5.3" width="22.4" height="6.2" rx="1.0" fill="{BAR}" stroke="none"/>'
            f'<rect x="4.8" y="16.8" width="22.4" height="5.2" fill="{LT}" stroke="none"/>'
            f'<path d="M4.0 11.5h24M4.0 16.8h24M4.0 22.1h24M12.0 11.5v16M20.0 11.5v16" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="4.0" y="4.5" width="24" height="23" rx="2.2" fill="none" stroke="{S}" stroke-width="1.85"/>'
        )

    if name == "table_analytics":
        return _wrap32(
            # Warehouse / analytics table with upper sparkline plot + lower grid (Fig. 4 MaxCompute Table)
            f'<rect x="5.0" y="3.5" width="22.0" height="25.0" rx="2.5" fill="{W}" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="5.8" y="4.3" width="20.4" height="3.2" fill="{BAR}" stroke="none"/>'
            f'<rect x="7.8" y="9.2" width="16.4" height="9.4" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.3"/>'
            f'<polyline points="10.0,15.8 13.6,11.6 17.2,16.2 21.8,11.4" stroke="{DK}" stroke-width="1.6"/>'
            f'<circle cx="10.0" cy="15.8" r="1.4" fill="{W}" stroke="{S}" stroke-width="1.1"/>'
            f'<circle cx="13.6" cy="11.6" r="1.4" fill="{W}" stroke="{S}" stroke-width="1.1"/>'
            f'<circle cx="17.2" cy="16.2" r="1.4" fill="{W}" stroke="{S}" stroke-width="1.1"/>'
            f'<circle cx="21.8" cy="11.4" r="1.4" fill="{W}" stroke="{S}" stroke-width="1.1"/>'
            f'<rect x="7.8" y="20.6" width="16.4" height="5.2" rx="0.8" fill="{LT}" stroke="{S}" stroke-width="1.2"/>'
            f'<path d="M7.8 23.2h16.4M11.9 20.6v5.2M16.0 20.6v5.2M20.1 20.6v5.2" stroke="{S}" stroke-width="1.05"/>'
        )

    if name == "text_corpus":
        return _wrap32(
            # Multi-page corpus with highlighted token-chunk bar
            f'<rect x="9.0" y="3.5" width="17.5" height="22.0" rx="2.0" fill="{LT}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="5.5" y="6.2" width="18.0" height="22.2" rx="2.0" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="8.3" y="9.8" width="12.4" height="4.6" rx="1.1" fill="{BAR}" stroke="{S}" stroke-width="1.25"/>'
            f'<path d="M12.4 10.6v3.0M16.6 10.6v3.0" stroke="{W}" stroke-width="1.15"/>'
            f'<path d="M8.5 18.0h12.0M8.5 21.4h12.0M8.5 24.8h8.0" stroke="{DK}" stroke-width="1.55"/>'
        )

    # ==========================================================================
    # 2. CLOUD & CONTAINER INFRA (10 NEW)
    # ==========================================================================
    if name == "container_cube":
        return _wrap32(
            # Outer segmented hexagon cage enclosing bold isometric 3D cube (Fig. 4 Container style)
            f'<polygon points="16.0,2.8 27.4,9.4 27.4,22.6 16.0,29.2 4.6,22.6 4.6,9.4" '
            f'fill="{LT}" stroke="{S}" stroke-width="1.8" stroke-dasharray="9.4 2.8"/>'
            # Top diamond face
            f'<polygon points="16.0,8.2 22.8,12.1 16.0,16.0 9.2,12.1" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            # Left isometric face
            f'<polygon points="9.2,12.1 16.0,16.0 16.0,23.8 9.2,19.9" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            # Right shaded isometric face
            f'<polygon points="22.8,12.1 22.8,19.9 16.0,23.8 16.0,16.0" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="16.0" cy="16.0" r="1.2" fill="{W}" stroke="{S}" stroke-width="0.9"/>'
        )

    if name == "k8s_pod":
        return _wrap32(
            # Heptagonal pod enclosure with 3 linked container nodes
            f'<polygon points="16.0,3.2 25.8,8.0 28.2,18.8 21.4,27.4 10.6,27.4 3.8,18.8 6.2,8.0" '
            f'fill="{LT}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M16.0 10.5L10.6 20.2M16.0 10.5L21.4 20.2M10.6 20.2h10.8" stroke="{DK}" stroke-width="1.5"/>'
            f'<rect x="12.8" y="7.2" width="6.4" height="5.8" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="7.4" y="17.2" width="6.4" height="5.8" rx="1.3" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="18.2" y="17.2" width="6.4" height="5.8" rx="1.3" fill="{MID}" stroke="{S}" stroke-width="1.45"/>'
            f'<circle cx="16.0" cy="16.8" r="1.7" fill="{W}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "cloud_upload":
        return _wrap32(
            # Bold solid duotone cloud silhouette with crisp upward upload arrow cutout (Fig. 4 Object Store)
            f'<path d="M9.4 25.2h13.8a5.4 5.4 0 0 0 1.0-10.7A7.2 7.2 0 0 0 10.6 11.8a5.4 5.4 0 0 0-1.2 13.4z" '
            f'fill="{BAR}" stroke="{S}" stroke-width="1.8"/>'
            f'<path d="M16.0 12.6l-4.6 5.0h2.9v5.4h3.4v-5.4h2.9z" fill="{W}" stroke="{S}" stroke-width="1.25"/>'
        )

    if name == "catalog_list":
        return _wrap32(
            # Rounded folder with top tab + 3 bold metadata bullet-list rows (Fig. 4 Catalog)
            f'<path d="M5.0 6.5a2 2 0 0 1 2.0-2.0h5.8l2.5 2.8H25.0a2 2 0 0 1 2.0 2.0v16.2a2 2 0 0 1-2.0 2.0H7.0a2 2 0 0 1-2.0-2.0z" '
            f'fill="{MID}" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="7.4" y="10.0" width="17.2" height="15.0" rx="1.3" fill="{W}" stroke="none"/>'
            f'<rect x="9.4" y="11.9" width="2.4" height="2.4" rx="0.5" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            f'<rect x="9.4" y="16.2" width="2.4" height="2.4" rx="0.5" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            f'<rect x="9.4" y="20.5" width="2.4" height="2.4" rx="0.5" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            f'<path d="M14.0 13.1h8.4M14.0 17.4h8.4M14.0 21.7h6.4" stroke="{S}" stroke-width="2.0"/>'
        )

    if name == "db_search":
        return _wrap32(
            # Bold 3-tier DB cylinder + foreground magnifier with white halo cutout (Fig. 4 Query Planner)
            f'<path d="M4.5 7.5v13.5c0 2.1 3.9 3.6 8.8 3.6s8.8-1.5 8.8-3.6V7.5" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<ellipse cx="13.3" cy="7.5" rx="8.8" ry="3.3" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M4.5 12.2c0 1.9 3.9 3.3 8.8 3.3s8.8-1.4 8.8-3.3" stroke="{S}" stroke-width="1.35"/>'
            f'<path d="M4.5 16.8c0 1.9 3.9 3.3 8.8 3.3s8.8-1.4 8.8-3.3" stroke="{S}" stroke-width="1.35"/>'
            # White knockout halo behind magnifying glass so lens stays razor crisp
            f'<circle cx="20.6" cy="20.4" r="6.7" fill="{W}" stroke="none"/>'
            f'<circle cx="20.6" cy="20.4" r="5.0" fill="{LN}" stroke="{S}" stroke-width="1.85"/>'
            f'<path d="M18.4 18.8a2.8 2.8 0 0 1 2.6-1.2" stroke="{W}" stroke-width="1.3"/>'
            f'<line x1="24.3" y1="24.1" x2="28.4" y2="28.2" stroke="{S}" stroke-width="2.5"/>'
        )

    if name == "worker_pool":
        return _wrap32(
            # 3-layer offset stacked miniature worker containers (Fig. 5 style)
            f'<rect x="10.4" y="4.0" width="17.6" height="15.4" rx="2.0" fill="{LT}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="7.2" y="7.2" width="17.6" height="15.4" rx="2.0" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="4.0" y="10.4" width="17.6" height="15.6" rx="2.0" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="4.8" y="11.2" width="16.0" height="4.0" rx="1.0" fill="{BAR}" stroke="none"/>'
            f'<rect x="6.5" y="17.4" width="5.2" height="5.8" rx="0.9" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="13.8" y="17.4" width="5.2" height="5.8" rx="0.9" fill="{MID}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "shared_mem":
        return _wrap32(
            # Dual-port /dev/shm memory slab with bidirectional zero-copy arrows
            f'<path d="M10.5 4.2v7.0M8.2 6.6L10.5 4.0l2.3 2.6" stroke="{DK}" stroke-width="1.65"/>'
            f'<path d="M21.5 27.8v-7.0M19.2 25.4L21.5 28.0l2.3-2.6" stroke="{DK}" stroke-width="1.65"/>'
            f'<rect x="3.5" y="11.2" width="25.0" height="9.6" rx="2.2" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="6.0" y="13.4" width="4.4" height="5.2" rx="0.8" fill="{BAR}" stroke="{S}" stroke-width="1.1"/>'
            f'<rect x="11.5" y="13.4" width="4.4" height="5.2" rx="0.8" fill="{LN}" stroke="{S}" stroke-width="1.1"/>'
            f'<rect x="17.0" y="13.4" width="4.4" height="5.2" rx="0.8" fill="{BAR}" stroke="{S}" stroke-width="1.1"/>'
            f'<rect x="22.5" y="13.4" width="3.6" height="5.2" rx="0.8" fill="{W}" stroke="{S}" stroke-width="1.1"/>'
        )

    if name == "gpu_card":
        return _wrap32(
            # Discrete PCIe GPU accelerator card with twin fans + bracket + gold edge
            f'<path d="M4.8 4.8v22.4M2.8 4.8h2.0" stroke="{S}" stroke-width="1.9"/>'
            f'<rect x="6.0" y="7.5" width="23.0" height="14.8" rx="2.2" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            # Left fan
            f'<circle cx="12.6" cy="14.9" r="4.3" fill="{W}" stroke="{S}" stroke-width="1.45"/>'
            f'<path d="M12.6 11.2v7.4M9.4 13.0l6.4 3.8M15.8 13.0l-6.4 3.8" stroke="{DK}" stroke-width="1.1"/>'
            f'<circle cx="12.6" cy="14.9" r="1.5" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            # Right fan
            f'<circle cx="22.4" cy="14.9" r="4.3" fill="{W}" stroke="{S}" stroke-width="1.45"/>'
            f'<path d="M22.4 11.2v7.4M19.2 13.0l6.4 3.8M25.6 13.0l-6.4 3.8" stroke="{DK}" stroke-width="1.1"/>'
            f'<circle cx="22.4" cy="14.9" r="1.5" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            # Gold PCIe edge connector
            f'<rect x="9.6" y="22.3" width="13.4" height="3.4" rx="0.7" fill="{AMB_MID}" stroke="{AMB}" stroke-width="1.35"/>'
            f'<path d="M12.5 22.8v2.4M15.4 22.8v2.4M18.3 22.8v2.4M20.8 22.8v2.4" stroke="{AMB}" stroke-width="1.1"/>'
        )

    if name == "mps_slices":
        return _wrap32(
            # Single GPU die partitioned into MIG / MPS execution slices
            f'<path d="M10.5 2.8v2.7M16.0 2.8v2.7M21.5 2.8v2.7 M10.5 26.5v2.7M16.0 26.5v2.7M21.5 26.5v2.7 '
            f'M2.8 10.5h2.7M2.8 16.0h2.7M2.8 21.5h2.7 M26.5 10.5h2.7M26.5 16.0h2.7M26.5 21.5h2.7" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="5.5" y="5.5" width="21.0" height="21.0" rx="2.6" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="8.0" y="8.0" width="9.2" height="9.2" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.25"/>'
            f'<rect x="18.8" y="8.0" width="5.2" height="16.0" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.25"/>'
            f'<rect x="8.0" y="18.8" width="4.1" height="5.2" rx="0.9" fill="{MID}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="13.1" y="18.8" width="4.1" height="5.2" rx="0.9" fill="{LT}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "object_bucket":
        return _wrap32(
            # Cloud storage bucket holding layered blob/object blocks
            f'<path d="M9.8 10.4a6.2 5.4 0 0 1 12.4 0" stroke="{S}" stroke-width="1.7"/>'
            f'<polygon points="6.2,11.6 25.8,11.6 23.4,27.2 8.6,27.2" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<ellipse cx="16.0" cy="11.6" rx="9.8" ry="3.0" fill="{LT}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="10.2" y="16.4" width="5.2" height="4.4" rx="0.9" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="16.6" y="16.4" width="5.2" height="4.4" rx="0.9" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="11.8" y="21.6" width="8.4" height="3.6" rx="0.9" fill="{W}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "microvm_sandbox":
        return _wrap32(
            # Hardened double-walled MicroVM isolation cage + guest OS layer + shield badge
            f'<rect x="3.2" y="5.0" width="21.6" height="22.0" rx="3.0" fill="{MID}" stroke="{S}" stroke-width="1.8" stroke-dasharray="5.2 2.2"/>'
            f'<rect x="6.4" y="8.2" width="15.2" height="15.6" rx="2.0" fill="{W}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="8.6" y="10.6" width="10.8" height="4.6" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.15"/>'
            f'<rect x="8.6" y="17.0" width="10.8" height="4.4" rx="1.0" fill="{BAR}" stroke="{S}" stroke-width="1.15"/>'
            # Top-right hardened isolation shield badge with white knockout halo
            f'<path d="M23.5 2.4L17.6 5.0v4.4c0 3.7 2.5 6.8 5.9 7.9 3.4-1.1 5.9-4.2 5.9-7.9V5.0z" fill="{W}" stroke="none"/>'
            f'<path d="M23.5 3.6L18.8 5.7v3.6c0 3.0 2.0 5.4 4.7 6.4 2.7-1.0 4.7-3.4 4.7-6.4V5.7z" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
            f'<path d="M21.4 9.5l1.5 1.6 3.0-3.2" stroke="{W}" stroke-width="1.6"/>'
        )

    if name == "raft_consensus":
        return _wrap32(
            # 3-node Raft quorum triangle with crowned Leader + replicated log sync arcs
            f'<path d="M13.0 13.0L8.8 20.4M19.0 13.0L23.2 20.4M12.4 24.4h7.2" stroke="{DK}" stroke-width="1.65"/>'
            f'<path d="M9.6 14.8a8.8 8.8 0 0 0-1.4 4.8" stroke="{SUB}" stroke-width="1.25" stroke-dasharray="2.0 1.6"/>'
            f'<path d="M22.4 14.8a8.8 8.8 0 0 1 1.4 4.8" stroke="{SUB}" stroke-width="1.25" stroke-dasharray="2.0 1.6"/>'
            # Mini 3-peak leader crown above top node
            f'<polygon points="11.6,7.4 12.6,3.4 16.0,5.6 19.4,3.4 20.4,7.4" fill="{AMB_MID}" stroke="{S}" stroke-width="1.35"/>'
            # Leader node
            f'<rect x="11.0" y="7.4" width="10.0" height="7.4" rx="1.8" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M13.6 11.1h4.8" stroke="{W}" stroke-width="1.5"/>'
            # Left & right follower quorum nodes
            f'<rect x="3.4" y="20.4" width="9.2" height="7.4" rx="1.6" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="19.4" y="20.4" width="9.2" height="7.4" rx="1.6" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M5.8 24.1h4.4M21.8 24.1h4.4" stroke="{DK}" stroke-width="1.35"/>'
        )

    if name == "spot_preempt":
        return _wrap32(
            # Compute VM node interrupted by a crisp warning lightning preemption badge
            f'<rect x="3.5" y="5.0" width="21.0" height="17.8" rx="2.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="4.3" y="5.8" width="19.4" height="4.4" rx="1.2" fill="{LN}" stroke="none"/>'
            f'<line x1="3.5" y1="10.2" x2="24.5" y2="10.2" stroke="{S}" stroke-width="1.25"/>'
            f'<path d="M7.2 14.4h7.4M7.2 18.4h5.2" stroke="{S}" stroke-width="1.6"/>'
            # White halo + alert preemption badge with lightning bolt
            f'<circle cx="22.4" cy="21.8" r="7.4" fill="{W}" stroke="none"/>'
            f'<circle cx="22.4" cy="21.8" r="6.2" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<polygon points="23.4,17.2 19.6,22.2 22.1,22.2 21.3,26.4 25.3,21.2 22.8,21.2" fill="{W}" stroke="{S}" stroke-width="0.9"/>'
        )

    if name == "multi_cloud":
        return _wrap32(
            # Twin overlapping clouds linked by bidirectional peering arrow
            f'<path d="M13.6 15.8h10.8a3.8 3.8 0 0 0 .6-7.5A5.4 5.4 0 0 0 14.5 6.5a4.1 4.1 0 0 0-.9 9.3z" '
            f'fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M7.4 24.4h11.4a4.0 4.0 0 0 0 .7-7.9A5.6 5.6 0 0 0 8.5 14.6a4.3 4.3 0 0 0-1.1 9.8z" '
            f'fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            # Bidirectional peering link between clouds
            f'<path d="M12.4 27.6h11.6M21.8 25.4l2.4 2.2-2.4 2.2M14.6 25.4l-2.4 2.2 2.4 2.2" stroke="{DK}" stroke-width="1.6"/>'
        )

    # ==========================================================================
    # 3. DATAFLOW & QUEUES (8 NEW)
    # ==========================================================================
    if name == "slot_queue":
        return _wrap32(
            # Horizontal rounded FIFO capsule with 3 distinct square token slots (Fig. 5 style)
            f'<rect x="2.8" y="9.2" width="26.4" height="13.6" rx="3.4" fill="{W}" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="5.4" y="12.0" width="5.8" height="8.0" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="13.1" y="12.0" width="5.8" height="8.0" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="20.8" y="12.0" width="5.8" height="8.0" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.35"/>'
        )

    if name == "ring_buffer":
        return _wrap32(
            # Segmented circular ring buffer with active arc + head pointer
            f'<circle cx="16" cy="16" r="11.6" fill="{LT}" stroke="{S}" stroke-width="1.7"/>'
            # Active occupied segments (approx 210 deg arc along top-right-bottom)
            f'<path d="M16 7.35 A8.65 8.65 0 1 1 8.5 20.3" stroke="{BAR}" stroke-width="4.6" stroke-linecap="butt"/>'
            f'<circle cx="16" cy="16" r="11.6" fill="none" stroke="{S}" stroke-width="1.7"/>'
            f'<circle cx="16" cy="16" r="5.8" fill="{W}" stroke="{S}" stroke-width="1.6"/>'
            # Radial slot dividers across the ring
            f'<path d="M16 4.4v5.8M26.0 10.2l-5.0 2.9M26.0 21.8l-5.0-2.9M16 27.6v-5.8M6.0 21.8l5.0-2.9M6.0 10.2l5.0 2.9" '
            f'stroke="{S}" stroke-width="1.2"/>'
            # Head pointer arrow inside
            f'<polygon points="16,12.8 19.2,16.0 16,19.2 16,17.2 12.8,17.2 12.8,14.8 16,14.8" fill="{DK}" stroke="none"/>'
        )

    if name == "dataframe":
        return _wrap32(
            # Index column + bold header + partitioned tabular chunks
            f'<rect x="3.8" y="4.5" width="24.4" height="23.0" rx="2.3" fill="{W}" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="4.6" y="5.3" width="22.8" height="5.2" fill="{BAR}" stroke="none"/>'
            f'<rect x="4.6" y="10.5" width="5.8" height="16.2" fill="{MID}" stroke="none"/>'
            f'<rect x="10.4" y="16.0" width="17.0" height="5.4" fill="{LN}" stroke="none"/>'
            f'<path d="M3.8 10.5h24.4M3.8 16.0h24.4M3.8 21.4h24.4M10.4 5.3v22.2M19.0 10.5v17.0" stroke="{S}" stroke-width="1.3"/>'
            f'<rect x="3.8" y="4.5" width="24.4" height="23.0" rx="2.3" fill="none" stroke="{S}" stroke-width="1.8"/>'
        )

    if name == "scheduler_dag":
        return _wrap32(
            # 5-node directed acyclic operator graph (Ray Data / Fangorn)
            f'<path d="M9.0 15.0L14.0 8.5M9.0 17.0L14.0 23.5M18.2 8.2L23.0 11.0M18.2 9.4L23.2 19.6M18.2 23.5L23.0 21.2" '
            f'stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="6.5" cy="16.0" r="3.4" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="7.8" r="3.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="16.0" cy="24.2" r="3.2" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="25.5" cy="11.2" r="3.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="25.5" cy="20.8" r="3.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "batch_stack":
        return _wrap32(
            # Aligned stack of collated tensor slices entering a batch bracket
            f'<rect x="3.6" y="5.6" width="15.6" height="5.2" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.6" y="13.4" width="15.6" height="5.2" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.6" y="21.2" width="15.6" height="5.2" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<path d="M21.2 8.2h2.4v15.6h-2.4M23.6 16.0h5.0M26.2 13.4L28.8 16.0l-2.6 2.6" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "backpressure":
        return _wrap32(
            # Downstream buffer barrier reflecting a dashed reverse throttle arrow
            f'<rect x="22.8" y="5.5" width="5.4" height="21.0" rx="1.4" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            # Forward dataflow bottom arrow
            f'<path d="M4.0 21.8h15.2M16.4 19.0l3.0 2.8-3.0 2.8" stroke="{S}" stroke-width="1.8"/>'
            # Reflected dashed throttle loop back to producer
            f'<path d="M22.4 14.5C22.4 9.0 18.8 7.5 13.5 7.5H6.2" stroke="{DK}" stroke-width="1.85" stroke-dasharray="3.2 2.2"/>'
            f'<polyline points="8.8,4.8 5.6,7.5 8.8,10.2" stroke="{DK}" stroke-width="1.85"/>'
        )

    if name == "prefetch_pipe":
        return _wrap32(
            # Staggered 2-tier prefetch lanes with lookahead chevron
            f'<path d="M3.5 10.6h25M3.5 21.6h25" stroke="{LN}" stroke-width="1.35" stroke-dasharray="2.6 2.0"/>'
            f'<rect x="11.2" y="6.8" width="10.0" height="7.6" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<polyline points="23.4,7.6 26.2,10.6 23.4,13.6" stroke="{DK}" stroke-width="1.75"/>'
            f'<polyline points="26.4,7.6 29.2,10.6 26.4,13.6" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="3.8" y="17.8" width="10.4" height="7.6" rx="1.6" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M14.2 19.6l3.2-4.6" stroke="{DK}" stroke-width="1.6"/>'
            f'<polyline points="15.0,15.6 17.6,14.8 18.0,17.4" stroke="{DK}" stroke-width="1.45"/>'
        )

    if name == "shard_balance":
        return _wrap32(
            # Balanced scale with equalized partition shard blocks
            f'<path d="M16.0 6.5v19.8M10.5 26.5h11.0" stroke="{S}" stroke-width="1.85"/>'
            f'<path d="M5.2 11.2h21.6" stroke="{S}" stroke-width="1.85"/>'
            f'<circle cx="16.0" cy="11.2" r="2.2" fill="{W}" stroke="{S}" stroke-width="1.5"/>'
            # Left pan & shard blocks
            f'<line x1="7.5" y1="11.2" x2="7.5" y2="14.6" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="3.8" y="14.6" width="7.4" height="6.2" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.5"/>'
            f'<line x1="7.5" y1="14.6" x2="7.5" y2="20.8" stroke="{DK}" stroke-width="1.05"/>'
            # Right pan & shard blocks
            f'<line x1="24.5" y1="11.2" x2="24.5" y2="14.6" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="20.8" y="14.6" width="7.4" height="6.2" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
            f'<line x1="24.5" y1="14.6" x2="24.5" y2="20.8" stroke="{W}" stroke-width="1.05"/>'
        )

    if name == "thread_pool":
        return _wrap32(
            # Concurrent execution thread ribbons inside a clean pool enclosure
            f'<rect x="3.4" y="4.6" width="25.2" height="22.8" rx="3.0" fill="{LT}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M6.8 10.0q3.0-2.6 6.0 0t6.0 0h4.6" stroke="{BAR}" stroke-width="2.1"/>'
            f'<polyline points="21.6,7.8 24.4,10.0 21.6,12.2" stroke="{S}" stroke-width="1.55"/>'
            f'<path d="M6.8 16.0q3.0-2.6 6.0 0t6.0 0h4.6" stroke="{DK}" stroke-width="2.1"/>'
            f'<polyline points="21.6,13.8 24.4,16.0 21.6,18.2" stroke="{S}" stroke-width="1.55"/>'
            f'<path d="M6.8 22.0q3.0-2.6 6.0 0t6.0 0h4.6" stroke="{LN}" stroke-width="2.1"/>'
            f'<polyline points="21.6,19.8 24.4,22.0 21.6,24.2" stroke="{S}" stroke-width="1.55"/>'
        )

    # ==========================================================================
    # 4. HARDWARE & COMPUTE ACCELERATORS (10 EXISTING — UPGRADED CONTOURS)
    # ==========================================================================
    if name == "gpu":
        return _wrap32(
            f'<path d="M10 2.8v3.2M14 2.8v3.2M18 2.8v3.2M22 2.8v3.2 M10 26v3.2M14 26v3.2M18 26v3.2M22 26v3.2 '
            f'M2.8 10h3.2M2.8 14h3.2M2.8 18h3.2M2.8 22h3.2 M26 10h3.2M26 14h3.2M26 18h3.2M26 22h3.2" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="6" y="6" width="20" height="20" rx="2.8" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="8.8" y="8.8" width="14.4" height="14.4" rx="1.6" fill="{W}" stroke="{S}" stroke-width="1.15"/>'
            f'<rect x="10.6" y="10.6" width="4.6" height="4.6" rx="0.8" fill="{LN}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="16.8" y="10.6" width="4.6" height="4.6" rx="0.8" fill="{BAR}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="10.6" y="16.8" width="4.6" height="4.6" rx="0.8" fill="{BAR}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="16.8" y="16.8" width="4.6" height="4.6" rx="0.8" fill="{LN}" stroke="{S}" stroke-width="0.95"/>'
        )

    if name == "gpu_cluster":
        return _wrap32(
            f'<path d="M13 9.5h6M13 22.5h6M9.5 13v6M22.5 13v6M13 13l6 6M19 13l-6 6" stroke="{DK}" stroke-width="1.55"/>'
            + "".join(
                f'<rect x="{x}" y="{y}" width="9" height="9" rx="1.6" fill="{LN if (i%2==0) else MID}" stroke="{S}" stroke-width="1.55"/>'
                f'<rect x="{x+2.4}" y="{y+2.4}" width="4.2" height="4.2" rx="0.6" fill="{BAR if (i%2==0) else DK}"/>'
                for i, (x, y) in enumerate([(4, 4), (19, 4), (4, 19), (19, 19)])
            )
            + f'<circle cx="16" cy="16" r="2.4" fill="{W}" stroke="{S}" stroke-width="1.4"/>'
        )

    if name == "cpu":
        return _wrap32(
            f'<path d="M11 2.8v3.6M16 2.8v3.6M21 2.8v3.6 M11 25.6v3.6M16 25.6v3.6M21 25.6v3.6 '
            f'M2.8 11h3.6M2.8 16h3.6M2.8 21h3.6 M25.6 11h3.6M25.6 16h3.6M25.6 21h3.6" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="6.4" y="6.4" width="19.2" height="19.2" rx="2.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="10.4" y="10.4" width="11.2" height="11.2" rx="1.6" fill="{W}" stroke="{S}" stroke-width="1.25"/>'
            f'<rect x="12.8" y="12.8" width="6.4" height="6.4" rx="0.9" fill="{BAR}" stroke="{S}" stroke-width="1.0"/>'
            f'<circle cx="8.9" cy="8.9" r="1.0" fill="{DK}"/>'
        )

    if name == "cpu_ram":
        return _wrap32(
            f'<path d="M7.5 4.4v3.0M12.5 4.4v3.0 M7.5 21.6v3.0M12.5 21.6v3.0 M2.2 11.5h2.8M2.2 17.5h2.8" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="5" y="7.4" width="12.5" height="14.2" rx="2" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="8.2" y="10.8" width="6.1" height="7.4" rx="1.0" fill="{BAR}" stroke="{S}" stroke-width="1.1"/>'
            f'<path d="M17.5 14.5h3" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="20.5" y="4.5" width="8.5" height="21" rx="1.5" fill="{LN}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="22.6" y="7.2" width="4.3" height="3.3" rx="0.5" fill="{S}"/>'
            f'<rect x="22.6" y="12.5" width="4.3" height="3.3" rx="0.5" fill="{S}"/>'
            f'<rect x="22.6" y="17.8" width="4.3" height="3.3" rx="0.5" fill="{S}"/>'
            f'<path d="M22.2 25.5v2.6M24.8 25.5v2.6M27.3 25.5v2.6" stroke="{AMB}" stroke-width="1.65"/>'
        )

    if name == "ram":
        return _wrap32(
            f'<rect x="3" y="8" width="26" height="14" rx="2" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="3.8" y="8.8" width="24.4" height="3.2" rx="0.8" fill="{LN}" stroke="none"/>'
            f'<rect x="5.8" y="11.8" width="4.3" height="6.8" rx="0.7" fill="{DK}" stroke="{S}" stroke-width="0.7"/>'
            f'<rect x="11.8" y="11.8" width="4.3" height="6.8" rx="0.7" fill="{DK}" stroke="{S}" stroke-width="0.7"/>'
            f'<rect x="17.8" y="11.8" width="4.3" height="6.8" rx="0.7" fill="{DK}" stroke="{S}" stroke-width="0.7"/>'
            f'<rect x="23.6" y="11.8" width="3.1" height="6.8" rx="0.7" fill="{BAR}" stroke="{S}" stroke-width="0.8"/>'
            f'<path d="M6.5 22v3.5M10.2 22v3.5M13.9 22v3.5M18.1 22v3.5M21.8 22v3.5M25.5 22v3.5" stroke="{AMB}" stroke-width="1.7"/>'
        )

    if name == "tensor_core":
        cells = []
        for r in range(4):
            for c in range(4):
                x, y = 5.5 + c * 5.4, 5.5 + r * 5.4
                fill = BAR if r == c else (LN if (r + c) % 2 == 0 else LT)
                cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="4.4" height="4.4" rx="0.6" fill="{fill}" stroke="{S}" stroke-width="0.9"/>')
        return _wrap32(
            f'<rect x="3.5" y="3.5" width="25" height="25" rx="2.6" fill="{W}" stroke="{S}" stroke-width="1.65"/>'
            + "".join(cells)
        )

    if name == "server_node":
        return _wrap32(
            f'<rect x="3.8" y="4.8" width="24.4" height="9.8" rx="2.0" fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="3.8" y="17.4" width="24.4" height="9.8" rx="2.0" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M7.4 9.7h9.4M7.4 22.3h9.4" stroke="{S}" stroke-width="1.8"/>'
            f'<circle cx="21.0" cy="9.7" r="1.35" fill="{DK}" stroke="{S}" stroke-width="0.6"/>'
            f'<circle cx="24.6" cy="9.7" r="1.35" fill="{BAR}" stroke="{S}" stroke-width="0.6"/>'
            f'<circle cx="21.0" cy="22.3" r="1.35" fill="{DK}" stroke="{S}" stroke-width="0.6"/>'
            f'<circle cx="24.6" cy="22.3" r="1.35" fill="{BAR}" stroke="{S}" stroke-width="0.6"/>'
            f'<path d="M16 14.6v2.8" stroke="{S}" stroke-width="1.65"/>'
        )

    if name == "cluster_nodes":
        return _wrap32(
            f'<path d="M16 11.5L9.2 19.5M16 11.5L22.8 19.5M12.5 23.0h7" stroke="{DK}" stroke-width="1.75"/>'
            f'<rect x="11.2" y="3.8" width="9.6" height="7.8" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="3.6" y="19.4" width="9.6" height="7.8" rx="1.6" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="18.8" y="19.4" width="9.6" height="7.8" rx="1.6" fill="{LN}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="16.0" cy="7.7" r="1.3" fill="{W}"/>'
            f'<circle cx="8.4" cy="23.3" r="1.3" fill="{DK}"/>'
            f'<circle cx="23.6" cy="23.3" r="1.3" fill="{DK}"/>'
        )

    if name == "network_nic":
        return _wrap32(
            f'<path d="M5.4 4.5v23M3.2 4.5h2.2" stroke="{S}" stroke-width="1.85"/>'
            f'<rect x="6.5" y="7" width="22" height="15" rx="1.9" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="10.4" y="10.2" width="7.4" height="7.4" rx="1.1" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="20.4" y="10.2" width="5.2" height="3.2" rx="0.6" fill="{LN}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="20.4" y="15.2" width="5.2" height="3.2" rx="0.6" fill="{LN}" stroke="{S}" stroke-width="0.95"/>'
            f'<path d="M11 22v3.6h12V22" fill="{AMB_MID}" stroke="{AMB}" stroke-width="1.35"/>'
            f'<path d="M13.5 22.5v2.6M16 22.5v2.6M18.5 22.5v2.6M21 22.5v2.6" stroke="{AMB}" stroke-width="1.1"/>'
        )

    if name == "pcie_bus":
        return _wrap32(
            f'<rect x="3.5" y="6.8" width="25" height="18.4" rx="2.6" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M7.5 12.5h16.5M21.0 9.6l3.4 2.9-3.4 2.9" stroke="{DK}" stroke-width="1.75"/>'
            f'<path d="M24.5 19.5H8M11.0 16.6L7.6 19.5l3.4 2.9" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "nvlink_fabric":
        return _wrap32(
            # High-bandwidth 4-port NVLink / RDMA crossbar switch fabric
            f'<path d="M8.5 8.5L23.5 23.5M23.5 8.5L8.5 23.5" stroke="{DK}" stroke-width="2.0"/>'
            f'<rect x="3.5" y="3.5" width="7.0" height="7.0" rx="1.4" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="21.5" y="3.5" width="7.0" height="7.0" rx="1.4" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.5" y="21.5" width="7.0" height="7.0" rx="1.4" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="21.5" y="21.5" width="7.0" height="7.0" rx="1.4" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<polygon points="16.0,9.6 22.4,16.0 16.0,22.4 9.6,16.0" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="16.0" cy="16.0" r="2.2" fill="{W}" stroke="{S}" stroke-width="1.15"/>'
        )

    if name == "cxl_switch":
        return _wrap32(
            # Multi-port CXL memory-pool switch hub fanning out to 3 memory blades
            f'<path d="M11.5 4.2v6.6M20.5 4.2v6.6" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="4.0" y="10.8" width="24.0" height="7.2" rx="2.0" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="9.2" cy="14.4" r="1.4" fill="{W}"/><circle cx="16.0" cy="14.4" r="1.4" fill="{W}"/><circle cx="22.8" cy="14.4" r="1.4" fill="{W}"/>'
            f'<path d="M8.0 18.0v4.4M16.0 18.0v4.4M24.0 18.0v4.4" stroke="{DK}" stroke-width="1.7"/>'
            f'<rect x="4.2" y="22.4" width="7.0" height="5.8" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="12.5" y="22.4" width="7.0" height="5.8" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="20.8" y="22.4" width="7.0" height="5.8" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.5"/>'
        )

    if name == "simd_lanes":
        return _wrap32(
            # 4-lane horizontal SIMD vector register with parallel vertical lane arrows
            f'<rect x="3.5" y="4.5" width="25.0" height="7.6" rx="1.6" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="4.3" y="5.3" width="5.8" height="6.0" fill="{MID}" stroke="none"/>'
            f'<rect x="10.1" y="5.3" width="5.9" height="6.0" fill="{LN}" stroke="none"/>'
            f'<rect x="16.0" y="5.3" width="5.9" height="6.0" fill="{BAR}" stroke="none"/>'
            f'<rect x="21.9" y="5.3" width="5.8" height="6.0" fill="{LN}" stroke="none"/>'
            f'<path d="M10.0 4.5v7.6M16.0 4.5v7.6M22.0 4.5v7.6" stroke="{S}" stroke-width="1.25"/>'
            f'<rect x="3.5" y="4.5" width="25.0" height="7.6" rx="1.6" fill="none" stroke="{S}" stroke-width="1.75"/>'
            # 4 parallel downward SIMD operation arrows
            + "".join(
                f'<path d="M{x:.1f} 12.6v7.0M{x-1.8:.1f} 17.6L{x:.1f} 19.8l1.8-2.2" stroke="{DK}" stroke-width="1.55"/>'
                for x in (7.0, 13.0, 19.0, 25.0)
            )
            + f'<rect x="3.5" y="21.6" width="25.0" height="6.0" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M10.0 21.6v6.0M16.0 21.6v6.0M22.0 21.6v6.0" stroke="{W}" stroke-width="1.15"/>'
        )

    if name == "os_kernel":
        return _wrap32(
            # Privileged OS Kernel concentric rings + central Ring-0 core + syscall notch
            f'<circle cx="16.0" cy="16.0" r="12.2" fill="{LT}" stroke="{S}" stroke-width="1.7" stroke-dasharray="4.2 2.2"/>'
            f'<circle cx="16.0" cy="16.0" r="8.6" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<polygon points="16.0,10.2 21.0,13.1 21.0,18.9 16.0,21.8 11.0,18.9 11.0,13.1" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="16.0" r="2.0" fill="{W}" stroke="{S}" stroke-width="1.0"/>'
            f'<path d="M16.0 3.0v4.4M13.8 5.8L16.0 8.0l2.2-2.2" stroke="{DK}" stroke-width="1.6"/>'
        )

    # ==========================================================================
    # 5. STORAGE, DATABASES & INDEXES (12 EXISTING — UPGRADED CONTOURS)
    # ==========================================================================
    if name == "database":
        return _wrap32(
            f'<path d="M5.8 8.0v16.0c0 2.4 4.6 4.2 10.2 4.2S26.2 26.4 26.2 24.0V8.0" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<ellipse cx="16.0" cy="8.0" rx="10.2" ry="3.8" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M5.8 13.6c0 2.2 4.6 3.8 10.2 3.8s10.2-1.6 10.2-3.8" stroke="{S}" stroke-width="1.4"/>'
            f'<path d="M5.8 19.2c0 2.2 4.6 3.8 10.2 3.8s10.2-1.6 10.2-3.8" stroke="{S}" stroke-width="1.4"/>'
            f'<ellipse cx="13.2" cy="7.4" rx="4.2" ry="1.1" fill="{W}" fill-opacity="0.55" stroke="none"/>'
        )

    if name in ("nvme", "nvme_coral"):
        return _wrap32(
            f'<path d="M6.0 8.2v15.4c0 2.4 4.5 4.2 10.0 4.2s10.0-1.8 10.0-4.2V8.2" fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
            f'<ellipse cx="16.0" cy="8.2" rx="10.0" ry="3.8" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M6.0 13.6c0 2.1 4.5 3.6 10.0 3.6s10.0-1.5 10.0-3.6" stroke="{S}" stroke-width="1.35"/>'
            f'<path d="M6.0 19.0c0 2.1 4.5 3.6 10.0 3.6s10.0-1.5 10.0-3.6" stroke="{S}" stroke-width="1.35"/>'
            f'<circle cx="21.6" cy="22.8" r="1.7" fill="{W}" stroke="{S}" stroke-width="1.0"/>'
        )

    if name == "ssd_card":
        return _wrap32(
            f'<rect x="3.5" y="9" width="23" height="14" rx="2.1" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="6.4" y="11.8" width="6.6" height="8.4" rx="1.0" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="14.8" y="11.8" width="6.6" height="8.4" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<path d="M26.5 11.4h2.3v3.3h-2.3M26.5 17.3h2.3v3.3h-2.3" fill="{AMB_MID}" stroke="{AMB}" stroke-width="1.35"/>'
            f'<circle cx="23.8" cy="12" r="1.15" fill="{DK}"/>'
        )

    if name == "cloud_store":
        return _wrap32(
            f'<path d="M9.4 24.4h14.4a5.0 5.0 0 0 0 .9-9.9A7.0 7.0 0 0 0 11.2 12.0a5.3 5.3 0 0 0-1.8 12.4z" '
            f'fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M12.2 16.5v5.2c0 1.1 1.7 1.9 3.8 1.9s3.8-.8 3.8-1.9v-5.2" fill="{BAR}" stroke="{S}" stroke-width="1.3"/>'
            f'<ellipse cx="16.0" cy="16.5" rx="3.8" ry="1.4" fill="{W}" stroke="{S}" stroke-width="1.25"/>'
        )

    if name == "table_col":
        return _wrap32(
            f'<rect x="4" y="4.8" width="24" height="22.4" rx="2.2" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="12" y="5.6" width="8" height="20.8" fill="{LN}" stroke="none"/>'
            f'<rect x="4.8" y="5.6" width="22.4" height="5.4" fill="{BAR}" stroke="none"/>'
            f'<path d="M4 11.0h24M4 16.4h24M4 21.8h24M12 4.8v22.4M20 4.8v22.4" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="4" y="4.8" width="24" height="22.4" rx="2.2" fill="none" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "btree_index":
        return _wrap32(
            f'<path d="M13 11.5L7.5 19.5M16 11.5v8M19 11.5l5.5 8" stroke="{S}" stroke-width="1.5"/>'
            f'<path d="M11 23h2M19 23h2" stroke="{DK}" stroke-width="1.4" stroke-dasharray="1.8 1.4"/>'
            f'<rect x="10.4" y="4.4" width="11.2" height="7.2" rx="1.5" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<line x1="16" y1="4.4" x2="16" y2="11.6" stroke="{W}" stroke-width="1.15"/>'
            f'<rect x="3.4" y="19.4" width="7.6" height="7.2" rx="1.3" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="12.2" y="19.4" width="7.6" height="7.2" rx="1.3" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="21.0" y="19.4" width="7.6" height="7.2" rx="1.3" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "hnsw_graph":
        return _wrap32(
            f'<path d="M7 16L14 8M7 16L14 24M14 8L24 12M14 24L24 20M14 8v16M24 12v8" stroke="{SUB}" stroke-width="1.4"/>'
            f'<path d="M7 16Q16 2.8 24 12" stroke="{DK}" stroke-width="1.6" stroke-dasharray="2.6 2"/>'
            f'<circle cx="7" cy="16" r="3.1" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="14" cy="8" r="2.8" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="14" cy="24" r="2.8" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="24" cy="12" r="3.1" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="24" cy="20" r="2.8" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "buffer_pool":
        return _wrap32(
            f'<rect x="4" y="4.8" width="24" height="22.4" rx="2.4" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="7" y="7.8" width="8" height="7.0" rx="1.1" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="17" y="7.8" width="8" height="7.0" rx="1.1" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="7" y="17.2" width="8" height="7.0" rx="1.1" fill="{W}" stroke="{S}" stroke-width="1.1" stroke-dasharray="2.2 1.6"/>'
            f'<rect x="17" y="17.2" width="8" height="7.0" rx="1.1" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "wal_log":
        return _wrap32(
            f'<rect x="5" y="4.5" width="18" height="23" rx="2.1" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M8.5 9.5h11M8.5 14h11M8.5 18.5h8.5M8.5 23h6" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="23.4" cy="22.4" r="5.2" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M23.4 19.8v5.2M20.8 22.4h5.2" stroke="{W}" stroke-width="1.65"/>'
        )

    if name == "compress_zip":
        return _wrap32(
            f'<rect x="3.4" y="5.8" width="7.2" height="20.4" rx="1.4" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M10.6 7.8l9.4 4.6v7.2l-9.4 4.6" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="20.0" y="10.8" width="8.6" height="10.4" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M12.8 16h5.2M16.0 13.6l2.4 2.4-2.4 2.4" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "cache_sram":
        return _wrap32(
            f'<rect x="4.5" y="5.2" width="23" height="21.6" rx="2.5" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M4.5 11.4h23M16 11.4v15.4" stroke="{S}" stroke-width="1.05" stroke-opacity="0.45"/>'
            f'<polygon points="17.6,7.0 11.2,16.5 15.8,16.5 14.4,25.0 21.0,15.0 16.6,15.0" '
            f'fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "lsm_tree":
        return _wrap32(
            # 3 tiered horizontal LSM / MergeTree sorted runs (L0 -> L1 -> L2) + compaction arrows
            f'<rect x="10.4" y="4.2" width="11.2" height="5.2" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M16.0 9.6v3.0M14.2 11.2L16.0 13.0l1.8-1.8" stroke="{DK}" stroke-width="1.45"/>'
            f'<rect x="6.8" y="13.4" width="18.4" height="5.4" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.65"/>'
            f'<line x1="16.0" y1="13.4" x2="16.0" y2="18.8" stroke="{S}" stroke-width="1.15"/>'
            f'<path d="M11.5 19.0v3.0M20.5 19.0v3.0" stroke="{DK}" stroke-width="1.45"/>'
            f'<rect x="3.2" y="22.4" width="25.6" height="5.6" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M10.0 22.4v5.6M16.0 22.4v5.6M22.0 22.4v5.6" stroke="{S}" stroke-width="1.15"/>'
        )

    if name == "bloom_filter":
        return _wrap32(
            # Key probe fanning via 3 hash lines into a 6-bit Bloom filter bit-array
            f'<rect x="11.2" y="4.0" width="9.6" height="5.2" rx="1.4" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M14.0 9.4L9.2 18.6M16.0 9.4v9.2M18.0 9.4l4.8 9.2" stroke="{DK}" stroke-width="1.5"/>'
            f'<rect x="3.2" y="19.2" width="25.6" height="8.0" rx="1.6" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            # Shaded 1-bits at positions 1, 3, 4
            f'<rect x="7.5" y="20.0" width="4.2" height="6.4" fill="{BAR}" stroke="none"/>'
            f'<rect x="16.0" y="20.0" width="4.2" height="6.4" fill="{BAR}" stroke="none"/>'
            f'<rect x="20.2" y="20.0" width="4.2" height="6.4" fill="{LN}" stroke="none"/>'
            f'<path d="M7.5 19.2v8.0M11.7 19.2v8.0M16.0 19.2v8.0M20.2 19.2v8.0M24.5 19.2v8.0" stroke="{S}" stroke-width="1.15"/>'
            f'<rect x="3.2" y="19.2" width="25.6" height="8.0" rx="1.6" fill="none" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "hash_table":
        return _wrap32(
            # Vertical 4-bucket hash spine linked by horizontal pointer arrows to chained entries
            f'<rect x="4.0" y="4.4" width="7.2" height="23.2" rx="1.6" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M4.0 10.2h7.2M4.0 16.0h7.2M4.0 21.8h7.2" stroke="{W}" stroke-width="1.2"/>'
            f'<path d="M11.2 7.3h5.4M11.2 18.9h5.4M11.2 24.7h5.4" stroke="{S}" stroke-width="1.5"/>'
            f'<rect x="16.8" y="4.8" width="5.2" height="5.0" rx="1.0" fill="{MID}" stroke="{S}" stroke-width="1.45"/>'
            f'<line x1="22.0" y1="7.3" x2="23.6" y2="7.3" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="23.6" y="4.8" width="4.8" height="5.0" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="16.8" y="16.4" width="6.2" height="5.0" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="16.8" y="22.2" width="5.2" height="5.0" rx="1.0" fill="{MID}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="23.6" y="22.2" width="4.8" height="5.0" rx="1.0" fill="{W}" stroke="{S}" stroke-width="1.4"/>'
            f'<line x1="22.0" y1="24.7" x2="23.6" y2="24.7" stroke="{S}" stroke-width="1.35"/>'
        )

    if name == "page_table":
        return _wrap32(
            # Two parallel 3-slot columns (Virtual -> Physical) linked by crossing pointer arrows
            f'<rect x="3.5" y="4.8" width="8.0" height="22.4" rx="1.6" fill="{LT}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M3.5 12.2h8.0M3.5 19.7h8.0" stroke="{S}" stroke-width="1.3"/>'
            f'<rect x="20.5" y="4.8" width="8.0" height="22.4" rx="1.6" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="21.3" y="12.6" width="6.4" height="6.8" fill="{BAR}" stroke="none"/>'
            f'<rect x="21.3" y="20.1" width="6.4" height="6.3" fill="{LN}" stroke="none"/>'
            f'<path d="M20.5 12.2h8.0M20.5 19.7h8.0" stroke="{S}" stroke-width="1.3"/>'
            f'<rect x="20.5" y="4.8" width="8.0" height="22.4" rx="1.6" fill="none" stroke="{S}" stroke-width="1.7"/>'
            # Crossing virtual -> physical mapping wires
            f'<path d="M11.6 8.5L20.2 16.0M11.6 16.0L20.2 23.4M11.6 23.4L20.2 8.5" stroke="{DK}" stroke-width="1.6"/>'
        )

    if name == "key_value":
        return _wrap32(
            # Crisp key emblem linked to structured value card (K -> V)
            f'<circle cx="8.2" cy="16.0" r="4.5" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="7.6" cy="16.0" r="1.4" fill="{W}" stroke="none"/>'
            f'<path d="M12.7 16.0h5.5M15.8 16.0v2.8M18.0 13.6l2.4 2.4-2.4 2.4" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="20.6" y="7.5" width="8.2" height="17.0" rx="2.0" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="22.6" y="10.2" width="4.2" height="4.2" rx="0.8" fill="{LN}" stroke="{S}" stroke-width="1.15"/>'
            f'<path d="M22.6 17.6h4.2M22.6 21.0h4.2" stroke="{DK}" stroke-width="1.45"/>'
        )

    if name == "disk_hdd":
        return _wrap32(
            # Classic spinning magnetic platter HDD + diagonal actuator arm
            f'<rect x="4.8" y="3.6" width="22.4" height="24.8" rx="2.8" fill="{MID}" stroke="{S}" stroke-width="1.8"/>'
            f'<circle cx="16.0" cy="14.4" r="8.2" fill="{W}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="16.0" cy="14.4" r="5.0" fill="{LT}" stroke="{LN}" stroke-width="1.1"/>'
            f'<circle cx="16.0" cy="14.4" r="2.3" fill="{BAR}" stroke="{S}" stroke-width="1.35"/>'
            # Actuator read/write arm
            f'<line x1="9.6" y1="24.8" x2="17.8" y2="17.6" stroke="{S}" stroke-width="2.2"/>'
            f'<circle cx="9.6" cy="24.8" r="2.1" fill="{DK}" stroke="{S}" stroke-width="1.2"/>'
            f'<circle cx="23.4" cy="24.8" r="1.3" fill="{BAR}"/>'
        )

    if name == "checkpoint_snap":
        return _wrap32(
            # Model weight checkpoint file with 2x2 tensor block grid + save badge
            f'<path d="M5.4 3.6h12.0L23.4 9.6v17.2H5.4z" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<polygon points="17.4,3.6 17.4,9.6 23.4,9.6" fill="{MID}" stroke="{S}" stroke-width="1.45"/>'
            f'<rect x="8.2" y="11.6" width="5.4" height="5.0" rx="0.9" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="14.8" y="11.6" width="5.4" height="5.0" rx="0.9" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="8.2" y="18.0" width="5.4" height="5.0" rx="0.9" fill="{MID}" stroke="{S}" stroke-width="1.2"/>'
            # White halo + circular checkpoint save badge
            f'<circle cx="22.4" cy="22.4" r="6.8" fill="{W}" stroke="none"/>'
            f'<circle cx="22.4" cy="22.4" r="5.6" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M22.4 19.4v5.6M20.0 22.8l2.4 2.4 2.4-2.4" stroke="{W}" stroke-width="1.6"/>'
        )

    # ==========================================================================
    # 6. AI, LLM & NEURAL SYSTEMS (9 EXISTING + 2 NEW)
    # ==========================================================================
    if name == "transformer":
        return _wrap32(
            f'<path d="M8 24.5C4.2 24.5 4.2 7.5 8 7.5" stroke="{DK}" stroke-width="1.65" stroke-dasharray="2.6 1.8"/>'
            f'<rect x="9" y="4.8" width="18.6" height="6.0" rx="1.5" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="9" y="13.0" width="18.6" height="6.0" rx="1.5" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="9" y="21.2" width="18.6" height="6.0" rx="1.5" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M18.3 10.8v2.2M18.3 19.0v2.2" stroke="{S}" stroke-width="1.5"/>'
            f'<circle cx="13" cy="7.8" r="1.15" fill="{W}"/><circle cx="13" cy="16" r="1.15" fill="{DK}"/><circle cx="13" cy="24.2" r="1.15" fill="{DK}"/>'
        )

    if name == "attention_head":
        return _wrap32(
            f'<path d="M10.8 16L21.4 8.4" stroke="{S}" stroke-width="2.2"/>'
            f'<path d="M10.8 16L21.4 16" stroke="{DK}" stroke-width="1.6"/>'
            f'<path d="M10.8 16L21.4 23.6" stroke="{SUB}" stroke-width="1.25" stroke-dasharray="2.2 1.8"/>'
            f'<circle cx="7.5" cy="16" r="3.7" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="21.4" y="5.6" width="6.8" height="5.4" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="21.4" y="13.3" width="6.8" height="5.4" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="21.4" y="21.0" width="6.8" height="5.4" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "kv_cache":
        return _wrap32(
            f'<rect x="4" y="5.6" width="10.6" height="20.8" rx="1.7" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="17.4" y="5.6" width="10.6" height="20.8" rx="1.7" fill="{LT}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="5.0" y="11.4" width="8.6" height="4.2" fill="{BAR}" stroke="none"/>'
            f'<rect x="18.4" y="11.4" width="8.6" height="4.2" fill="{LN}" stroke="none"/>'
            f'<path d="M4 11.0h10.6M4 16.0h10.6M4 21.2h10.6 M17.4 11.0H28M17.4 16.0H28M17.4 21.2H28" stroke="{S}" stroke-width="1.15"/>'
        )

    if name == "lora_adapter":
        return _wrap32(
            f'<rect x="3.8" y="5.8" width="9.2" height="20.4" rx="1.6" fill="{PALETTE["slate_bg"]}" stroke="{S}" stroke-width="1.65"/>'
            f'<polygon points="16,6.2 27.8,6.2 24.2,14.5 19.6,14.5" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<polygon points="19.6,17.5 24.2,17.5 27.8,25.8 16,25.8" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="21.9" cy="16.0" r="2.1" fill="{W}" stroke="{S}" stroke-width="1.2"/>'
            f'<path d="M13.0 16h4.6" stroke="{S}" stroke-width="1.5" stroke-dasharray="2.0 1.5"/>'
        )

    if name == "moe_router":
        return _wrap32(
            f'<path d="M10.5 16L20 7.5M10.5 16h9.5M10.5 16L20 24.5" stroke="{SUB}" stroke-width="1.4"/>'
            f'<path d="M10.5 16L20 7.5" stroke="{S}" stroke-width="2.0"/>'
            f'<polygon points="3.6,16 7.4,11.2 11.2,16 7.4,20.8" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="20" y="4.5" width="8.2" height="6.2" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="20" y="12.9" width="8.2" height="6.2" rx="1.3" fill="{LT}" stroke="{S}" stroke-width="1.4" stroke-dasharray="2.2 1.6"/>'
            f'<rect x="20" y="21.3" width="8.2" height="6.2" rx="1.3" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "vector_embed":
        return _wrap32(
            f'<path d="M5 26.2V4.8M5 26.2h21.5" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M5 26.2L21.5 10.4" stroke="{DK}" stroke-width="1.85"/>'
            f'<polygon points="23.2,8.8 18.2,10.3 21.5,13.8" fill="{DK}"/>'
            f'<circle cx="12.8" cy="10.8" r="2.4" fill="{LN}" stroke="{S}" stroke-width="1.25"/>'
            f'<circle cx="22.6" cy="18.6" r="2.4" fill="{MID}" stroke="{S}" stroke-width="1.25"/>'
            f'<circle cx="16.4" cy="21.2" r="2.1" fill="{MID}" stroke="{S}" stroke-width="1.25"/>'
            f'<circle cx="24.2" cy="8.8" r="2.6" fill="{BAR}" stroke="{S}" stroke-width="1.35"/>'
        )

    if name == "llm_prompt":
        return _wrap32(
            f'<path d="M4.2 7.5A2.5 2.5 0 0 1 6.7 5h18.6a2.5 2.5 0 0 1 2.5 2.5v13A2.5 2.5 0 0 1 25.3 23H13.5L8 27.6V23H6.7a2.5 2.5 0 0 1-2.5-2.5z" '
            f'fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="8.2" y="9.0" width="6.6" height="3.6" rx="0.9" fill="{BAR}" stroke="{S}" stroke-width="1.05"/>'
            f'<rect x="16.8" y="9.0" width="7.0" height="3.6" rx="0.9" fill="{LN}" stroke="{S}" stroke-width="1.05"/>'
            f'<path d="M8.4 16.5h15.2M8.4 19.8h10.2" stroke="{S}" stroke-width="1.5"/>'
        )

    if name == "ssm_state":
        return _wrap32(
            f'<rect x="8.4" y="11" width="15.2" height="12.4" rx="2.3" fill="{LN}" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M3.2 17.2h5.2M23.6 17.2h5.2" stroke="{S}" stroke-width="1.7"/>'
            f'<path d="M21 11V7.0a2.2 2.2 0 0 0-2.2-2.2h-5.6A2.2 2.2 0 0 0 11 7.0V10" stroke="{DK}" stroke-width="1.7"/>'
            f'<polyline points="8.6,8.0 11,10.8 13.4,8.0" stroke="{DK}" stroke-width="1.65"/>'
            f'<circle cx="16" cy="17.2" r="2.4" fill="{W}" stroke="{S}" stroke-width="1.3"/>'
        )

    if name == "quant_bits":
        return _wrap32(
            f'<rect x="3.8" y="5.8" width="24.4" height="5.6" rx="1.3" fill="{PALETTE["slate_bg"]}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.8" y="13.4" width="16.2" height="5.6" rx="1.3" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.8" y="21.0" width="9.8" height="5.6" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<path d="M23.2 14.8v9.4M20.5 21.6L23.2 24.8l2.7-3.2" stroke="{DK}" stroke-width="1.75"/>'
        )

    if name == "ai_sparkle":
        return _wrap32(
            # Bold 4-point AI/LLM sparkle emblem (AI Function)
            f'<path d="M13.6 4.2C14.6 11.8 16.5 15.2 23.8 16.2C16.5 17.2 14.6 20.6 13.6 28.2'
            f'C12.6 20.6 10.7 17.2 3.4 16.2C10.7 15.2 12.6 11.8 13.6 4.2z" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<polygon points="13.6,13.6 16.2,16.2 13.6,18.8 11.0,16.2" fill="{W}" stroke="none"/>'
            f'<path d="M24.6 3.8C25.1 6.6 25.9 7.6 28.6 8.1C25.9 8.6 25.1 9.6 24.6 12.4'
            f'C24.1 9.6 23.3 8.6 20.6 8.1C23.3 7.6 24.1 6.6 24.6 3.8z" fill="{LN}" stroke="{S}" stroke-width="1.5"/>'
        )

    if name == "model_weights":
        return _wrap32(
            # 3-layer neural network / model-weight nodes
            f'<path d="M6.5 9.2L16 6.4M6.5 9.2L16 16.0M6.5 9.2L16 25.6 '
            f'M6.5 22.8L16 6.4M6.5 22.8L16 16.0M6.5 22.8L16 25.6 '
            f'M16 6.4L25.5 11.0M16 16.0L25.5 11.0M16 16.0L25.5 21.0M16 25.6L25.5 21.0" '
            f'stroke="{SUB}" stroke-width="1.35"/>'
            f'<circle cx="6.5" cy="9.2" r="3.0" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="6.5" cy="22.8" r="3.0" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="6.4" r="3.0" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="16.0" r="3.0" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="25.6" r="3.0" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="25.5" cy="11.0" r="3.0" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="25.5" cy="21.0" r="3.0" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
        )

    if name == "token_seq":
        return _wrap32(
            # Autoregressive prompt + decode token sequence with forward generation arc
            f'<path d="M18.4 10.6Q22.4 5.4 26.2 10.6" stroke="{DK}" stroke-width="1.65"/>'
            f'<polyline points="23.8,9.8 26.4,11.0 26.6,8.0" stroke="{DK}" stroke-width="1.45"/>'
            f'<rect x="3.2" y="12.2" width="5.4" height="10.4" rx="1.4" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="9.8" y="12.2" width="5.4" height="10.4" rx="1.4" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="16.4" y="12.2" width="5.4" height="10.4" rx="1.4" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="23.0" y="12.2" width="5.8" height="10.4" rx="1.4" fill="{LT}" stroke="{S}" stroke-width="1.6" stroke-dasharray="2.4 1.6"/>'
            f'<path d="M4.2 26.2h23.6" stroke="{SUB}" stroke-width="1.35"/>'
        )

    if name == "radix_tree":
        return _wrap32(
            # Asymmetric Radix / Prefix tree with shared-prefix path + cached/evicted leaf
            f'<path d="M16.0 9.4L9.2 16.4M16.0 9.4L23.2 16.4M9.2 16.4L6.2 25.0M9.2 16.4L14.8 25.0M23.2 16.4L25.6 25.0" '
            f'stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="7.0" r="3.4" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="9.2" cy="16.4" r="3.2" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="23.2" cy="16.4" r="3.0" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="6.2" cy="25.4" r="2.9" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="14.8" cy="25.4" r="2.9" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="25.6" cy="25.4" r="2.8" fill="{W}" stroke="{RED}" stroke-width="1.5" stroke-dasharray="2.0 1.4"/>'
        )

    # ==========================================================================
    # 7. CLIENTS, QUERIES & STREAMS (7 EXISTING — UPGRADED CONTOURS)
    # ==========================================================================
    if name == "user":
        return _wrap32(
            f'<circle cx="16" cy="10.2" r="5.2" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M6.2 27.0c0-5.0 4.4-8.5 9.8-8.5s9.8 3.5 9.8 8.5z" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "users_multi":
        return _wrap32(
            f'<circle cx="22.0" cy="11.2" r="3.8" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<path d="M18.2 26.0h10.0c0-3.7-2.7-6.3-6.2-6.3-1.3 0-2.5.4-3.5 1.1" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="12.2" cy="10.2" r="4.7" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M4.0 27.0c0-4.6 3.7-7.8 8.2-7.8s8.2 3.2 8.2 7.8z" fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "query_sql":
        return _wrap32(
            f'<path d="M5.5 4.2h13.0l5.2 5.2v17.4H5.5z" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<polygon points="18.5,4.2 18.5,9.4 23.7,9.4" fill="{LN}" stroke="{S}" stroke-width="1.45"/>'
            f'<path d="M9.0 12.0h8.2M9.0 16.0h5.8M9.0 20.0h4.6" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="21.0" cy="20.6" r="5.6" fill="{W}" stroke="none"/>'
            f'<circle cx="21.0" cy="20.6" r="4.4" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<line x1="24.4" y1="24.0" x2="28.2" y2="27.8" stroke="{S}" stroke-width="2.3"/>'
        )

    if name == "terminal":
        return _wrap32(
            f'<rect x="3.5" y="5.5" width="25" height="21" rx="2.6" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<rect x="4.3" y="6.3" width="23.4" height="5.0" rx="1.4" fill="{BAR}" stroke="none"/>'
            f'<line x1="3.5" y1="11.3" x2="28.5" y2="11.3" stroke="{S}" stroke-width="1.3"/>'
            f'<circle cx="7.2" cy="8.8" r="1.0" fill="{W}"/><circle cx="10.4" cy="8.8" r="1.0" fill="{LT}"/>'
            f'<polyline points="8.4,15.5 13.0,18.6 8.4,21.7" stroke="{S}" stroke-width="1.9"/>'
            f'<line x1="15.2" y1="21.7" x2="22.4" y2="21.7" stroke="{S}" stroke-width="1.9"/>'
        )

    if name == "stream_events":
        return _wrap32(
            f'<path d="M3.2 9.6h21.5M3.2 22.4h21.5" stroke="{S}" stroke-width="1.45" stroke-dasharray="2.8 2.0"/>'
            f'<rect x="4.4" y="12.2" width="5.6" height="7.6" rx="1.3" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="11.8" y="12.2" width="5.6" height="7.6" rx="1.3" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="19.2" y="12.2" width="5.6" height="7.6" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<polyline points="25.6,12.2 29.0,16.0 25.6,19.8" stroke="{S}" stroke-width="1.9"/>'
        )

    if name == "queue_fifo":
        return _wrap32(
            f'<path d="M4.6 8.2h19.4v15.6H4.6" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="6.8" y="11.0" width="4.2" height="10.0" rx="1.0" fill="{MID}" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="12.4" y="11.0" width="4.2" height="10.0" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.35"/>'
            f'<rect x="18.0" y="11.0" width="4.2" height="10.0" rx="1.0" fill="{BAR}" stroke="{S}" stroke-width="1.35"/>'
            f'<path d="M24.0 16.0h5.0M26.6 13.2L29.2 16.0l-2.6 2.8" stroke="{S}" stroke-width="1.75"/>'
        )

    if name == "file":
        return _wrap32(
            f'<path d="M6.8 3.8h11.8L25.2 10.4V28.2H6.8z" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<polygon points="18.6,3.8 18.6,10.4 25.2,10.4" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
            f'<path d="M10.4 15.0h11.2M10.4 19.2h11.2M10.4 23.4h7.4" stroke="{S}" stroke-width="1.6"/>'
        )

    # ==========================================================================
    # 8. OPERATORS, ROUTING & CONTROL (9 EXISTING + 2 NEW)
    # ==========================================================================
    if name == "switch":
        return _wrap32(
            f'<path d="M9.5 16h13" stroke="{S}" stroke-width="2.0"/>'
            f'<path d="M9.2 14.2L22.5 7.4M9.2 17.8L22.5 24.6" stroke="{SUB}" stroke-width="1.45"/>'
            f'<circle cx="6.6" cy="16" r="3.4" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="25.2" cy="7.2" r="2.9" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="25.2" cy="16" r="3.2" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="25.2" cy="24.8" r="2.9" fill="{LT}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "funnel":
        return _wrap32(
            f'<polygon points="4.2,6.0 27.8,6.0 19.2,16.8 19.2,26.2 12.8,23.2 12.8,16.8" fill="{LN}" stroke="{S}" stroke-width="1.7"/>'
            f'<ellipse cx="16.0" cy="6.0" rx="11.8" ry="2.4" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<circle cx="16.0" cy="28.4" r="1.6" fill="{DK}"/>'
        )

    if name == "merge_join":
        return _wrap32(
            f'<circle cx="16" cy="16" r="12.2" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<polygon points="9.2,9.8 16.0,16.0 9.2,22.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<polygon points="22.8,9.8 16.0,16.0 22.8,22.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "scissors":
        return _wrap32(
            f'<line x1="11.4" y1="11.2" x2="27.2" y2="23.0" stroke="{RED}" stroke-width="2.05"/>'
            f'<line x1="11.4" y1="20.8" x2="27.2" y2="9.0" stroke="{RED}" stroke-width="2.05"/>'
            f'<circle cx="8.0" cy="9.2" r="3.8" fill="{RED_MID}" stroke="{RED}" stroke-width="1.7"/>'
            f'<circle cx="8.0" cy="22.8" r="3.8" fill="{RED_MID}" stroke="{RED}" stroke-width="1.7"/>'
            f'<circle cx="17.8" cy="16.0" r="1.5" fill="{W}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "gear":
        return _wrap32(
            f'<circle cx="12.4" cy="18.2" r="7.6" fill="{BAR}" stroke="{S}" stroke-width="1.7" stroke-dasharray="3.4 1.8"/>'
            f'<circle cx="12.4" cy="18.2" r="3.0" fill="{W}" stroke="{S}" stroke-width="1.5"/>'
            f'<circle cx="22.6" cy="10.0" r="5.2" fill="{LN}" stroke="{S}" stroke-width="1.6" stroke-dasharray="2.6 1.5"/>'
            f'<circle cx="22.6" cy="10.0" r="2.0" fill="{W}" stroke="{S}" stroke-width="1.35"/>'
        )

    if name == "scheduler":
        return _wrap32(
            f'<rect x="3.8" y="4.8" width="24.4" height="22.4" rx="2.5" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<line x1="10.2" y1="4.8" x2="10.2" y2="27.2" stroke="{PALETTE["rule_dk"]}" stroke-width="1.05"/>'
            f'<line x1="18.2" y1="4.8" x2="18.2" y2="27.2" stroke="{PALETTE["rule_dk"]}" stroke-width="1.05"/>'
            f'<rect x="6.4" y="8.0" width="11.2" height="4.2" rx="1.1" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="12.0" y="14.0" width="13.6" height="4.2" rx="1.1" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="8.4" y="20.0" width="10.8" height="4.2" rx="1.1" fill="{MID}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "compiler_ir":
        return _wrap32(
            f'<path d="M16 10.6L9.4 19.6M16 10.6L22.6 19.6" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="16.0" cy="7.4" r="3.5" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="5.2" y="19.6" width="8.4" height="6.8" rx="1.5" fill="{MID}" stroke="{S}" stroke-width="1.6"/>'
            f'<rect x="18.4" y="19.6" width="8.4" height="6.8" rx="1.5" fill="{LN}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M14.2 23.0h3.6" stroke="{S}" stroke-width="1.5"/>'
        )

    if name == "bolt":
        return _wrap32(
            f'<polygon points="18.4,3.4 7.0,17.2 15.2,17.2 13.4,28.6 25.0,14.2 17.0,14.2" '
            f'fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<line x1="16.2" y1="7.8" x2="12.2" y2="14.2" stroke="{W}" stroke-width="1.35" stroke-opacity="0.75"/>'
        )

    if name == "recycle":
        return _wrap32(
            f'<path d="M25.2 14.0a9.4 9.4 0 0 0-16.8-3.4" stroke="{S}" stroke-width="1.9"/>'
            f'<polyline points="22.2,11.0 25.6,14.6 28.4,10.6" stroke="{S}" stroke-width="1.9"/>'
            f'<path d="M6.8 18.0a9.4 9.4 0 0 0 16.8 3.4" stroke="{DK}" stroke-width="1.9"/>'
            f'<polyline points="9.8,21.0 6.4,17.4 3.6,21.4" stroke="{DK}" stroke-width="1.9"/>'
            f'<circle cx="16.0" cy="16.0" r="3.3" fill="{BAR}" stroke="{S}" stroke-width="1.5"/>'
        )

    if name == "udf_code":
        return _wrap32(
            # Crisp < /> code-bracket emblem (User-Defined Function)
            f'<rect x="3.2" y="5.8" width="25.6" height="20.4" rx="3.4" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<polyline points="11.4,11.4 7.0,16.0 11.4,20.6" stroke="{S}" stroke-width="2.1"/>'
            f'<polyline points="20.6,11.4 25.0,16.0 20.6,20.6" stroke="{S}" stroke-width="2.1"/>'
            f'<line x1="17.8" y1="10.2" x2="14.2" y2="21.8" stroke="{DK}" stroke-width="2.1"/>'
        )

    if name == "shuffle_mesh":
        return _wrap32(
            # All-to-all bipartite shuffle crossbars (Spark / distributed shuffle)
            f'<path d="M8.8 7.8L23.2 7.8 M8.8 7.8L23.2 16.0 M8.8 7.8L23.2 24.2 '
            f'M8.8 16.0L23.2 7.8 M8.8 16.0L23.2 24.2 '
            f'M8.8 24.2L23.2 7.8 M8.8 24.2L23.2 16.0 M8.8 24.2L23.2 24.2" '
            f'stroke="{DK}" stroke-width="1.35"/>'
            f'<rect x="3.6" y="4.8" width="5.2" height="6.0" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.6" y="13.0" width="5.2" height="6.0" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="3.6" y="21.2" width="5.2" height="6.0" rx="1.2" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="23.2" y="4.8" width="5.2" height="6.0" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="23.2" y="13.0" width="5.2" height="6.0" rx="1.2" fill="{BAR}" stroke="{S}" stroke-width="1.55"/>'
            f'<rect x="23.2" y="21.2" width="5.2" height="6.0" rx="1.2" fill="{LN}" stroke="{S}" stroke-width="1.55"/>'
        )

    if name == "live_migrate":
        return _wrap32(
            # Twin compute nodes (faded source -> active target) joined by curved migration arc
            f'<rect x="3.5" y="14.2" width="9.8" height="12.6" rx="2.0" fill="{LT}" stroke="{S}" stroke-width="1.6" stroke-dasharray="3.0 1.8"/>'
            f'<rect x="18.7" y="14.2" width="9.8" height="12.6" rx="2.0" fill="{BAR}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M21.4 18.6h4.4M21.4 22.4h4.4" stroke="{W}" stroke-width="1.5"/>'
            f'<path d="M8.4 13.4C9.2 5.2 21.8 5.2 23.2 11.8" stroke="{DK}" stroke-width="1.95"/>'
            f'<polyline points="20.2,10.2 23.4,12.6 25.4,9.2" stroke="{DK}" stroke-width="1.8"/>'
        )

    if name == "fsm_automaton":
        return _wrap32(
            # 3-state directed FSM with concentric double-ring accept state & curved arcs
            f'<path d="M10.4 9.2Q16.0 4.8 21.4 9.2" stroke="{S}" stroke-width="1.6"/>'
            f'<polyline points="18.8,9.8 21.8,9.4 20.6,6.6" stroke="{S}" stroke-width="1.45"/>'
            f'<path d="M23.6 15.8Q22.8 22.4 18.8 24.4" stroke="{DK}" stroke-width="1.6"/>'
            f'<path d="M12.4 24.4Q8.4 22.4 7.8 15.8" stroke="{DK}" stroke-width="1.6"/>'
            f'<circle cx="7.8" cy="11.6" r="4.0" fill="{MID}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="24.2" cy="11.6" r="4.0" fill="{LN}" stroke="{S}" stroke-width="1.65"/>'
            # Concentric double-ring accepting state at bottom
            f'<circle cx="16.0" cy="24.2" r="4.6" fill="{W}" stroke="{S}" stroke-width="1.65"/>'
            f'<circle cx="16.0" cy="24.2" r="2.6" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
        )

    if name == "evict_trash":
        return _wrap32(
            # Minimalist cache eviction / admission-drop trash canister with lid & ribs
            f'<path d="M12.4 7.6V5.6a1.4 1.4 0 0 1 1.4-1.4h4.4a1.4 1.4 0 0 1 1.4 1.4v2.0" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="5.4" y="7.6" width="21.2" height="3.2" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<polygon points="7.6,10.8 24.4,10.8 22.6,27.6 9.4,27.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M12.4 14.6v9.2M16.0 14.6v9.2M19.6 14.6v9.2" stroke="{DK}" stroke-width="1.65"/>'
        )

    # ==========================================================================
    # 9. VERIFICATION, FENCING & METRICS (10 EXISTING + 1 NEW)
    # ==========================================================================
    if name == "shield":
        return _wrap32(
            f'<path d="M16 3.4L5.8 7.8v7.6c0 6.3 4.3 11.4 10.2 13.3 5.9-1.9 10.2-7.0 10.2-13.3V7.8L16 3.4z" '
            f'fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M11.0 16.2l3.4 3.5 6.8-7.0" stroke="{S}" stroke-width="2.25"/>'
        )

    if name == "check_cert":
        return _wrap32(
            f'<path d="M12.2 21.5L10.2 28.6l5.8-2.6 5.8 2.6-2.0-7.1" fill="{MID}" stroke="{S}" stroke-width="1.55"/>'
            f'<circle cx="16" cy="13.4" r="8.6" fill="{BAR}" stroke="{S}" stroke-width="1.7"/>'
            f'<circle cx="16" cy="13.4" r="6.0" fill="{W}" stroke="{S}" stroke-width="1.05" stroke-dasharray="2.0 1.5"/>'
            f'<path d="M12.6 13.6l2.3 2.4 4.6-4.8" stroke="{S}" stroke-width="2.0"/>'
        )

    if name == "lock":
        return _wrap32(
            f'<path d="M10.8 13.5V9.6a5.2 5.2 0 0 1 10.4 0v3.9" stroke="{S}" stroke-width="1.8"/>'
            f'<rect x="6.4" y="13.5" width="19.2" height="14.2" rx="2.7" fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="16.0" cy="19.6" r="2.2" fill="{S}"/>'
            f'<line x1="16.0" y1="21.6" x2="16.0" y2="24.4" stroke="{S}" stroke-width="1.9"/>'
        )

    if name == "epoch_fence":
        return _wrap32(
            f'<rect x="13.4" y="4.4" width="5.2" height="23.2" rx="1.3" fill="{BAR}" stroke="{S}" stroke-width="1.65"/>'
            f'<path d="M3.8 11.0h9.6M3.8 21.0h9.6" stroke="{DK}" stroke-width="1.75"/>'
            f'<path d="M18.6 16.0h9.6M25.2 13.0L28.2 16.0l-3.0 3.0" stroke="{S}" stroke-width="1.75"/>'
            f'<line x1="16.0" y1="7.5" x2="16.0" y2="24.5" stroke="{W}" stroke-width="1.2" stroke-dasharray="2.0 2.0"/>'
        )

    if name == "target":
        return _wrap32(
            f'<circle cx="16" cy="16" r="11.6" fill="{MID}" stroke="{S}" stroke-width="1.7"/>'
            f'<circle cx="16" cy="16" r="7.5" fill="{BAR}" stroke="{S}" stroke-width="1.4"/>'
            f'<circle cx="16" cy="16" r="3.6" fill="{W}" stroke="{S}" stroke-width="1.35"/>'
            f'<circle cx="16" cy="16" r="1.5" fill="{S}"/>'
        )

    if name == "magnifier":
        return _wrap32(
            f'<circle cx="14" cy="14" r="8.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="14" cy="14" r="5.6" fill="{W}" stroke="{S}" stroke-width="1.15"/>'
            f'<path d="M11.6 14.0l1.8 1.9 3.6-3.8" stroke="{DK}" stroke-width="1.8"/>'
            f'<line x1="20.4" y1="20.4" x2="27.8" y2="27.8" stroke="{S}" stroke-width="2.5"/>'
        )

    if name == "gauge_perf":
        return _wrap32(
            f'<path d="M4.6 22.8a11.4 11.4 0 0 1 22.8 0z" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<path d="M8.4 20.2a8.0 8.0 0 0 1 15.2 0" stroke="{BAR}" stroke-width="3.0"/>'
            f'<line x1="16.0" y1="22.2" x2="22.4" y2="14.6" stroke="{S}" stroke-width="2.0"/>'
            f'<circle cx="16.0" cy="22.2" r="2.4" fill="{BAR}" stroke="{S}" stroke-width="1.35"/>'
        )

    if name == "alert":
        return _wrap32(
            f'<path d="M16 4.0L3.4 26.2h25.2L16 4.0z" fill="{LN}" stroke="{S}" stroke-width="1.75"/>'
            f'<line x1="16.0" y1="11.8" x2="16.0" y2="19.0" stroke="{S}" stroke-width="2.3"/>'
            f'<circle cx="16.0" cy="22.6" r="1.5" fill="{S}"/>'
        )

    if name == "clock":
        return _wrap32(
            f'<circle cx="16" cy="16" r="11.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<circle cx="16" cy="16" r="8.6" fill="{W}" stroke="{S}" stroke-width="1.0"/>'
            f'<path d="M16.0 9.4V16.0l4.8 2.8" stroke="{S}" stroke-width="1.95"/>'
            f'<circle cx="16.0" cy="16.0" r="1.6" fill="{BAR}" stroke="{S}" stroke-width="0.9"/>'
        )

    if name == "chart_mini":
        return _wrap32(
            f'<path d="M4.4 26.6V5.2M4.4 26.6h23.4" stroke="{S}" stroke-width="1.65"/>'
            f'<rect x="7.4" y="18.0" width="4.4" height="8.6" rx="0.9" fill="{MID}" stroke="{S}" stroke-width="1.3"/>'
            f'<rect x="14.0" y="12.4" width="4.4" height="14.2" rx="0.9" fill="{LN}" stroke="{S}" stroke-width="1.3"/>'
            f'<rect x="20.6" y="7.2" width="4.4" height="19.4" rx="0.9" fill="{BAR}" stroke="{S}" stroke-width="1.3"/>'
        )

    if name == "telemetry_pulse":
        return _wrap32(
            # Runtime stats monitor frame with crisp heartbeat pulse
            f'<rect x="3.5" y="4.8" width="25.0" height="17.8" rx="2.6" fill="{MID}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="6.0" y="7.3" width="20.0" height="12.8" rx="1.3" fill="{W}" stroke="{S}" stroke-width="1.2"/>'
            f'<polyline points="7.5,14.4 11.2,14.4 13.2,9.8 15.8,18.2 18.2,12.2 20.2,14.4 24.5,14.4" '
            f'stroke="{DK}" stroke-width="1.9"/>'
            f'<path d="M13.2 22.6v3.8M18.8 22.6v3.8M9.8 26.6h12.4" stroke="{S}" stroke-width="1.8"/>'
        )

    if name == "profiler_trace":
        return _wrap32(
            # Staggered horizontal Gantt/trace bars + bottom-right stopwatch highlight
            f'<rect x="3.5" y="4.5" width="23.0" height="20.4" rx="2.6" fill="{W}" stroke="{S}" stroke-width="1.75"/>'
            f'<rect x="6.2" y="7.6" width="10.4" height="3.6" rx="1.0" fill="{BAR}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="11.2" y="13.2" width="12.4" height="3.6" rx="1.0" fill="{LN}" stroke="{S}" stroke-width="1.2"/>'
            f'<rect x="6.2" y="18.8" width="8.6" height="3.6" rx="1.0" fill="{MID}" stroke="{S}" stroke-width="1.2"/>'
            # White halo + mini stopwatch lens at bottom-right
            f'<circle cx="22.8" cy="22.6" r="6.8" fill="{W}" stroke="none"/>'
            f'<circle cx="22.8" cy="22.6" r="5.6" fill="{BAR}" stroke="{S}" stroke-width="1.6"/>'
            f'<path d="M22.8 19.8v3.0l2.2 1.4" stroke="{W}" stroke-width="1.55"/>'
        )

    # ==========================================================================
    # 10. SCIENTIFIC & STACKED COMPOSITES (20 NEW IN v14 — ACADEMIC PRINT STYLE)
    #     Fine 0.80-1.05px dark-ink linework, sharp mitered geometry (rx=0),
    #     predominantly white/ultra-light fills with restrained single-hue accents.
    # ==========================================================================
    if name == "neural_net":
        # Fine-line graph-theory 3-layer MLP schematic: 3 input -> 4 hidden -> 2 output
        in_ys = (7.5, 16.0, 24.5)
        hid_ys = (5.0, 12.3, 19.7, 27.0)
        out_ys = (11.2, 20.8)
        edges = []
        for y1 in in_ys:
            for y2 in hid_ys:
                edges.append(f'<line x1="6.0" y1="{y1}" x2="16.0" y2="{y2}" stroke="{SUB}" stroke-width="0.65"/>')
        for y1 in hid_ys:
            for y2 in out_ys:
                edges.append(f'<line x1="16.0" y1="{y1}" x2="26.0" y2="{y2}" stroke="{SUB}" stroke-width="0.70"/>')
        nodes = (
            "".join(f'<circle cx="6.0" cy="{y}" r="2.2" fill="{W}" stroke="{S}" stroke-width="0.95"/>' for y in in_ys)
            + "".join(f'<circle cx="16.0" cy="{y}" r="2.2" fill="{LT}" stroke="{S}" stroke-width="0.95"/>' for y in hid_ys)
            + "".join(f'<circle cx="26.0" cy="{y}" r="2.3" fill="{MID}" stroke="{S}" stroke-width="1.05"/>' for y in out_ys)
        )
        return _wrap32_print("".join(edges) + nodes)

    if name == "gnn_graph":
        # Technical graph topology with highlighted 2-hop message-passing path
        return _wrap32_print(
            # Fine background graph edges
            f'<line x1="6.0" y1="9.5" x2="17.2" y2="5.6" stroke="{SUB}" stroke-width="0.70"/>'
            f'<line x1="6.0" y1="9.5" x2="9.4" y2="24.2" stroke="{SUB}" stroke-width="0.70"/>'
            f'<line x1="17.2" y1="5.6" x2="26.0" y2="11.6" stroke="{SUB}" stroke-width="0.70"/>'
            f'<line x1="9.4" y1="24.2" x2="24.0" y2="25.8" stroke="{SUB}" stroke-width="0.70"/>'
            f'<line x1="15.8" y1="16.6" x2="24.0" y2="25.8" stroke="{SUB}" stroke-width="0.70"/>'
            f'<line x1="17.2" y1="5.6" x2="15.8" y2="16.6" stroke="{SUB}" stroke-width="0.65" stroke-dasharray="1.6 1.2"/>'
            # Highlighted 2-hop message-passing trajectory
            f'<polyline points="6.0,9.5 15.8,16.6 26.0,11.6" stroke="{DK}" stroke-width="1.35"/>'
            # Unvisited nodes (clean white hollow circles)
            f'<circle cx="17.2" cy="5.6" r="2.1" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            f'<circle cx="9.4" cy="24.2" r="2.1" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            f'<circle cx="24.0" cy="25.8" r="2.1" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            # Active path nodes (tonal progression)
            f'<circle cx="6.0" cy="9.5" r="2.5" fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            f'<circle cx="15.8" cy="16.6" r="2.6" fill="{MID}" stroke="{S}" stroke-width="1.00"/>'
            f'<circle cx="26.0" cy="11.6" r="2.7" fill="{BAR}" stroke="{S}" stroke-width="1.05"/>'
        )

    if name == "attention_matrix":
        # Crisp 4x4 causal lower-triangular attention weight matrix (zero corner radius)
        cells = []
        x0, y0, cw = 4.0, 4.0, 6.0
        fills = [
            [MID, W,   W,   W],
            [LT,  MID, W,   W],
            [LT,  LT,  MID, W],
            [W,   LT,  MID, BAR],
        ]
        for r in range(4):
            for c in range(4):
                fc = fills[r][c]
                st = S if c <= r else LN
                sw = "0.75" if c <= r else "0.55"
                cells.append(
                    f'<rect x="{x0 + c*cw:.2f}" y="{y0 + r*cw:.2f}" width="{cw:.2f}" height="{cw:.2f}" '
                    f'fill="{fc}" stroke="{st}" stroke-width="{sw}"/>'
                )
        # Masked upper-right diagonal hatch ticks + crisp outer border + causal staircase
        masks = "".join(
            f'<line x1="{x0+c*cw+1.4:.1f}" y1="{y0+r*cw+cw-1.4:.1f}" '
            f'x2="{x0+c*cw+cw-1.4:.1f}" y2="{y0+r*cw+1.4:.1f}" stroke="{LN}" stroke-width="0.55"/>'
            for r in range(4) for c in range(r + 1, 4)
        )
        frame = (
            f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{4*cw:.2f}" height="{4*cw:.2f}" '
            f'fill="none" stroke="{S}" stroke-width="1.05"/>'
            f'<polyline points="{x0+cw:.2f},{y0:.2f} {x0+cw:.2f},{y0+cw:.2f} '
            f'{x0+2*cw:.2f},{y0+cw:.2f} {x0+2*cw:.2f},{y0+2*cw:.2f} '
            f'{x0+3*cw:.2f},{y0+2*cw:.2f} {x0+3*cw:.2f},{y0+3*cw:.2f} '
            f'{x0+4*cw:.2f},{y0+3*cw:.2f}" stroke="{DK}" stroke-width="1.15"/>'
        )
        return _wrap32_print("".join(cells) + masks + frame)

    if name == "transformer_stack":
        # 3 sharp offset stacked Transformer layers with Attn/FFN sub-blocks & skip connection
        inner = (
            # Front card spans x=2.8..24.0, y=7.6..29.2
            f'<rect x="6.4" y="11.2" width="14.4" height="4.4" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="6.4" y="18.2" width="14.4" height="4.4" fill="{LT}" stroke="{S}" stroke-width="0.85"/>'
            # Vertical dataflow stem + residual bypass arrow on left
            f'<line x1="13.6" y1="8.8" x2="13.6" y2="11.2" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="13.6" y1="15.6" x2="13.6" y2="18.2" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="13.6" y1="22.6" x2="13.6" y2="27.0" stroke="{S}" stroke-width="0.80"/>'
            f'<polyline points="13.6,24.8 4.4,24.8 4.4,13.4 6.4,13.4" stroke="{DK}" stroke-width="0.95"/>'
            f'<circle cx="13.6" cy="24.8" r="1.4" fill="{W}" stroke="{S}" stroke-width="0.85"/>'
        )
        return make_stacked_layer_svg(
            layers=3, dx=2.6, dy=-2.4, accent=accent or default_acc,
            shape="rect", front_fill="white", header_bar=False, rx=0.0,
            inner_svg=inner, stroke_width=0.95,
        )

    if name == "moe_experts_stack":
        # Crisp router gating diamond fanning out to 3 sharp offset stacked expert FFNs
        return _wrap32_print(
            # Router diamond at top
            f'<polygon points="16.0,2.8 20.6,6.2 16.0,9.6 11.4,6.2" fill="{MID}" stroke="{S}" stroke-width="0.95"/>'
            # Clean orthogonal/angled routing traces (center highlighted as active top-1 expert)
            f'<polyline points="13.2,8.2 7.8,11.4 7.8,14.2" stroke="{SUB}" stroke-width="0.80"/>'
            f'<polyline points="18.8,8.2 24.2,11.4 24.2,14.2" stroke="{SUB}" stroke-width="0.80"/>'
            f'<line x1="16.0" y1="9.6" x2="16.0" y2="15.4" stroke="{DK}" stroke-width="1.20"/>'
            # Inactive side experts (white/ultra-light, sharp corners)
            f'<rect x="3.2" y="14.2" width="9.6" height="12.6" fill="{W}" stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="19.2" y="14.2" width="9.6" height="12.6" fill="{LT}" stroke="{S}" stroke-width="0.85"/>'
            # Active center expert plate (front, crisp double-band FFN interior)
            f'<rect x="10.2" y="15.4" width="11.6" height="13.8" fill="{W}" stroke="{S}" stroke-width="1.05"/>'
            f'<rect x="12.2" y="17.8" width="7.6" height="3.2" fill="{BAR}" stroke="{S}" stroke-width="0.80"/>'
            f'<rect x="12.2" y="23.0" width="7.6" height="3.6" fill="{MID}" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="16.0" y1="21.0" x2="16.0" y2="23.0" stroke="{S}" stroke-width="0.80"/>'
        )

    if name == "gpu_chip":
        # Engineering silicon die schematic: sharp QFP package + fine pins + 4x4 SM grid
        pins = []
        for pos in (8.5, 12.2, 16.0, 19.8, 23.5):
            pins.append(f'<line x1="{pos}" y1="2.4" x2="{pos}" y2="5.4" stroke="{S}" stroke-width="0.90"/>')
            pins.append(f'<line x1="{pos}" y1="26.6" x2="{pos}" y2="29.6" stroke="{S}" stroke-width="0.90"/>')
            pins.append(f'<line x1="2.4" y1="{pos}" x2="5.4" y2="{pos}" stroke="{S}" stroke-width="0.90"/>')
            pins.append(f'<line x1="26.6" y1="{pos}" x2="29.6" y2="{pos}" stroke="{S}" stroke-width="0.90"/>')
        grid = []
        gx0, gy0, step, sz = 7.8, 7.8, 4.2, 3.6
        for r in range(4):
            for c in range(4):
                is_core = (r in (1, 2) and c in (1, 2))
                fc = MID if is_core else (LT if (r + c) % 2 == 0 else W)
                grid.append(
                    f'<rect x="{gx0 + c*step:.2f}" y="{gy0 + r*step:.2f}" width="{sz:.2f}" height="{sz:.2f}" '
                    f'fill="{fc}" stroke="{S}" stroke-width="0.65"/>'
                )
        return _wrap32_print(
            "".join(pins)
            + f'<rect x="5.4" y="5.4" width="21.2" height="21.2" fill="{W}" stroke="{S}" stroke-width="1.05"/>'
            + "".join(grid)
            + f'<rect x="12.0" y="12.0" width="8.0" height="8.0" fill="none" stroke="{DK}" stroke-width="0.95"/>'
        )

    if name == "gpu_card_stack":
        # 3 crisp offset PCIe GPU accelerator blades + top NVLink bridge + schematic turbine fans
        return _wrap32_print(
            # Top NVLink interconnect bridge
            f'<rect x="13.4" y="3.0" width="9.2" height="2.4" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            # Back GPU card 2
            f'<rect x="8.6" y="5.4" width="20.2" height="13.2" fill="{W}" stroke="{S}" stroke-width="0.85"/>'
            # Mid GPU card 1
            f'<rect x="5.8" y="8.8" width="20.2" height="13.2" fill="{LT}" stroke="{S}" stroke-width="0.90"/>'
            # Front GPU card 0 (clean white PCB + shroud line + twin impeller rings)
            f'<rect x="3.0" y="12.2" width="20.4" height="13.4" fill="{W}" stroke="{S}" stroke-width="1.05"/>'
            f'<line x1="3.0" y1="14.6" x2="23.4" y2="14.6" stroke="{LN}" stroke-width="0.70"/>'
            # Left fan schematic
            f'<circle cx="8.8" cy="20.0" r="3.8" fill="{LT}" stroke="{S}" stroke-width="0.90"/>'
            f'<path d="M8.8 16.2v7.6M5.0 20.0h7.6" stroke="{SUB}" stroke-width="0.60"/>'
            f'<circle cx="8.8" cy="20.0" r="1.2" fill="{W}" stroke="{S}" stroke-width="0.80"/>'
            # Right fan schematic
            f'<circle cx="17.6" cy="20.0" r="3.8" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<path d="M17.6 16.2v7.6M13.8 20.0h7.6" stroke="{SUB}" stroke-width="0.60"/>'
            f'<circle cx="17.6" cy="20.0" r="1.2" fill="{W}" stroke="{S}" stroke-width="0.80"/>'
            # PCIe x16 edge connector strip with contact pin ticks
            f'<rect x="6.4" y="25.6" width="11.6" height="2.8" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            f'<path d="M8.4 25.6v2.8M10.4 25.6v2.8M12.4 25.6v2.8M14.4 25.6v2.8M16.4 25.6v2.8" stroke="{S}" stroke-width="0.60"/>'
        )

    if name == "simd_register_stack":
        # Stacked dual 512-bit SIMD register banks + sharp 4-lane parallel execution vectors
        return _wrap32_print(
            # Back register bank (ZMM1)
            f'<rect x="6.0" y="3.8" width="23.0" height="6.8" fill="{LT}" stroke="{S}" stroke-width="0.85"/>'
            f'<path d="M11.75 3.8v6.8M17.5 3.8v6.8M23.25 3.8v6.8" stroke="{S}" stroke-width="0.70"/>'
            # Front register bank (ZMM0) with alternating lane tint
            f'<rect x="3.0" y="11.6" width="23.0" height="7.4" fill="{W}" stroke="{S}" stroke-width="1.05"/>'
            f'<rect x="3.0" y="11.6" width="5.75" height="7.4" fill="{MID}" stroke="none"/>'
            f'<rect x="14.5" y="11.6" width="5.75" height="7.4" fill="{MID}" stroke="none"/>'
            f'<path d="M8.75 11.6v7.4M14.5 11.6v7.4M20.25 11.6v7.4" stroke="{S}" stroke-width="0.80"/>'
            f'<rect x="3.0" y="11.6" width="23.0" height="7.4" fill="none" stroke="{S}" stroke-width="1.05"/>'
            # 4 crisp downward lane arrows (thin line + sharp triangular tips)
            + "".join(
                f'<line x1="{x:.2f}" y1="20.4" x2="{x:.2f}" y2="26.4" stroke="{S}" stroke-width="0.95"/>'
                f'<polygon points="{x:.2f},28.2 {x-1.6:.2f},25.6 {x+1.6:.2f},25.6" fill="{S}"/>'
                for x in (5.88, 11.63, 17.38, 23.13)
            )
        )

    if name == "mma_tile_3d":
        # Isometric 3D Tensor Core MMA (A x B -> C) wireframe/flat-shaded technical cube
        return _wrap32_print(
            # Top face (B operand — white)
            f'<polygon points="16.0,3.4 27.6,9.6 16.0,15.8 4.4,9.6" fill="{W}" stroke="{S}" stroke-width="1.00"/>'
            # Left face (A operand — ultra-light)
            f'<polygon points="4.4,9.6 16.0,15.8 16.0,28.4 4.4,22.2" fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            # Right face (C accumulator — subtle tint)
            f'<polygon points="16.0,15.8 27.6,9.6 27.6,22.2 16.0,28.4" fill="{MID}" stroke="{S}" stroke-width="1.00"/>'
            # Fine 2x2 tile subdivisions across all 3 faces
            f'<line x1="10.2" y1="6.5" x2="21.8" y2="12.7" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="21.8" y1="6.5" x2="10.2" y2="12.7" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="4.4" y1="15.9" x2="16.0" y2="22.1" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="10.2" y1="12.7" x2="10.2" y2="25.3" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="16.0" y1="22.1" x2="27.6" y2="15.9" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="21.8" y1="12.7" x2="21.8" y2="25.3" stroke="{S}" stroke-width="0.65"/>'
        )

    if name == "tensor_stack":
        # 4 sharp isometric stacked 2D matrix slices with fine 2x2 grid on top face
        top_grid = (
            f'<line x1="10.1" y1="6.50" x2="21.9" y2="11.10" stroke="{S}" stroke-width="0.65"/>'
            f'<line x1="21.9" y1="6.50" x2="10.1" y2="11.10" stroke="{S}" stroke-width="0.65"/>'
        )
        return make_stacked_layer_svg(
            layers=4, dy=4.8, accent=accent or default_acc,
            shape="iso", front_fill="mid", inner_svg=top_grid, stroke_width=0.95,
        )

    if name == "kv_cache_pages":
        # 3 sharp offset-stacked Paged KV blocks with clean K|V split band and token slot rules
        inner = (
            # Front page spans x=2.8..24.0, y=7.6..29.2
            f'<rect x="2.8" y="7.6" width="10.6" height="4.4" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="13.4" y="7.6" width="10.6" height="4.4" fill="{LT}" stroke="{S}" stroke-width="0.90"/>'
            # Vertical K|V partition rule + horizontal token row gridlines
            f'<line x1="13.4" y1="12.0" x2="13.4" y2="29.2" stroke="{LN}" stroke-width="0.75"/>'
            f'<line x1="5.2" y1="16.2" x2="21.6" y2="16.2" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="5.2" y1="20.4" x2="21.6" y2="20.4" stroke="{SUB}" stroke-width="0.75"/>'
            f'<line x1="5.2" y1="24.6" x2="17.8" y2="24.6" stroke="{SUB}" stroke-width="0.75"/>'
        )
        return make_stacked_layer_svg(
            layers=3, dx=2.6, dy=-2.4, accent=accent or default_acc,
            shape="rect", front_fill="white", header_bar=False, rx=0.0,
            inner_svg=inner, stroke_width=0.95,
        )

    if name == "hbm_stack":
        # Vertical 3D 4-die HBM DRAM tower + base interposer + clean vertical TSV vias
        return _wrap32_print(
            # Interposer / logic base die
            f'<rect x="3.0" y="24.0" width="26.0" height="4.4" fill="{MID}" stroke="{S}" stroke-width="1.05"/>'
            # 4 stacked DRAM dies (crisp white/ultra-light engineering bands)
            f'<rect x="5.4" y="19.2" width="21.2" height="4.0" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="5.4" y="14.4" width="21.2" height="4.0" fill="{W}"  stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="5.4" y="9.6"  width="21.2" height="4.0" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="5.4" y="4.8"  width="21.2" height="4.0" fill="{W}"  stroke="{S}" stroke-width="0.95"/>'
            # Vertical Through-Silicon Via (TSV) micro-bump columns
            f'<line x1="10.4" y1="4.8" x2="10.4" y2="24.0" stroke="{DK}" stroke-width="0.90" stroke-dasharray="1.6 1.2"/>'
            f'<line x1="16.0" y1="4.8" x2="16.0" y2="24.0" stroke="{DK}" stroke-width="0.90" stroke-dasharray="1.6 1.2"/>'
            f'<line x1="21.6" y1="4.8" x2="21.6" y2="24.0" stroke="{DK}" stroke-width="0.90" stroke-dasharray="1.6 1.2"/>'
            # Solder micro-bumps along bottom edge
            + "".join(
                f'<circle cx="{bx}" cy="29.4" r="0.85" fill="{S}"/>'
                for bx in (7.0, 11.5, 16.0, 20.5, 25.0)
            )
        )

    if name == "nvme_ssd_stack":
        # 3 crisp stacked NVMe flash storage bay schematics (sharp rack chassis + NAND dies)
        return _wrap32_print(
            # Top/back bay 2
            f'<rect x="6.4" y="3.8" width="22.4" height="7.2" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            f'<line x1="9.2" y1="7.4" x2="17.8" y2="7.4" stroke="{SUB}" stroke-width="0.70"/>'
            f'<rect x="24.0" y="6.4" width="2.2" height="2.0" fill="{LT}" stroke="{S}" stroke-width="0.65"/>'
            # Mid bay 1
            f'<rect x="4.8" y="12.4" width="22.4" height="7.2" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="7.4" y="14.4" width="5.6" height="3.2" fill="{W}" stroke="{S}" stroke-width="0.70"/>'
            f'<rect x="14.2" y="14.4" width="5.6" height="3.2" fill="{W}" stroke="{S}" stroke-width="0.70"/>'
            f'<rect x="22.4" y="15.0" width="2.2" height="2.0" fill="{MID}" stroke="{S}" stroke-width="0.65"/>'
            # Front bay 0 (active)
            f'<rect x="3.2" y="21.0" width="22.4" height="7.4" fill="{MID}" stroke="{S}" stroke-width="1.05"/>'
            f'<rect x="5.8" y="23.0" width="5.6" height="3.4" fill="{W}" stroke="{S}" stroke-width="0.75"/>'
            f'<rect x="12.6" y="23.0" width="5.6" height="3.4" fill="{W}" stroke="{S}" stroke-width="0.75"/>'
            f'<rect x="20.8" y="23.7" width="2.2" height="2.0" fill="{DK}" stroke="{S}" stroke-width="0.65"/>'
        )

    if name == "bit_planes":
        # 4 parallel isometric bit-plane wafers bisected by a fine progressive truncation cut
        return _wrap32_print(
            # Cold skippable tail planes (M2, M3 — crisp dashed wireframe)
            f'<polygon points="16.0,21.2 27.8,25.2 16.0,29.2 4.2,25.2" fill="{W}" stroke="{SUB}" stroke-width="0.80" stroke-dasharray="2.0 1.4"/>'
            f'<polygon points="16.0,16.6 27.8,20.6 16.0,24.6 4.2,20.6" fill="{W}" stroke="{SUB}" stroke-width="0.80" stroke-dasharray="2.0 1.4"/>'
            # Progressive cut threshold plane
            f'<line x1="2.2" y1="17.8" x2="29.8" y2="17.8" stroke="{DK}" stroke-width="1.10" stroke-dasharray="3.0 1.8"/>'
            # Hot resident planes (E, M0..1 — solid crisp print contours)
            f'<polygon points="16.0,8.2 27.8,12.2 16.0,16.2 4.2,12.2" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<polygon points="16.0,3.2 27.8,7.2 16.0,11.2 4.2,7.2" fill="{MID}" stroke="{S}" stroke-width="1.05"/>'
        )

    if name == "checkpoint_delta":
        # 3 sharp offset stacked checkpoint snapshots + technical XOR/Delta (⊕) schematic reticle
        inner = (
            f'<rect x="5.4" y="10.8" width="13.8" height="3.0" fill="{MID}" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="5.4" y1="17.0" x2="17.2" y2="17.0" stroke="{S}" stroke-width="0.80"/>'
            f'<line x1="5.4" y1="20.6" x2="14.6" y2="20.6" stroke="{SUB}" stroke-width="0.80"/>'
            f'<line x1="5.4" y1="24.2" x2="12.6" y2="24.2" stroke="{SUB}" stroke-width="0.80"/>'
        )
        # Clean engineering XOR (⊕) reticle — zero puffy app-badge halo!
        badge = (
            f'<circle cx="24.2" cy="24.2" r="4.8" fill="{W}" stroke="{S}" stroke-width="1.00"/>'
            f'<line x1="24.2" y1="20.4" x2="24.2" y2="28.0" stroke="{DK}" stroke-width="0.95"/>'
            f'<line x1="20.4" y1="24.2" x2="28.0" y2="24.2" stroke="{DK}" stroke-width="0.95"/>'
        )
        return make_stacked_layer_svg(
            layers=3, dx=2.6, dy=-2.4, accent=accent or default_acc,
            shape="rect", front_fill="white", header_bar=False, rx=0.0,
            inner_svg=inner, badge_svg=badge, stroke_width=0.95,
        )

    if name == "embedding_space":
        # 3D isometric orthogonal axes + dashed cluster contour + query vector arrow
        return _wrap32_print(
            # 3D coordinate axes with tiny sharp arrowheads
            f'<path d="M11.6 19.8V3.8M11.6 19.8H28.4M11.6 19.8L3.8 27.6" stroke="{S}" stroke-width="0.95"/>'
            f'<polygon points="11.6,2.8 10.3,5.2 12.9,5.2" fill="{S}"/>'
            f'<polygon points="29.4,19.8 27.0,18.5 27.0,21.1" fill="{S}"/>'
            # Dashed semantic neighborhood hull
            f'<ellipse cx="22.4" cy="10.4" rx="5.4" ry="4.2" fill="{LT}" stroke="{SUB}" stroke-width="0.75" stroke-dasharray="2.0 1.4"/>'
            # Query vector ray
            f'<line x1="11.6" y1="19.8" x2="21.0" y2="11.0" stroke="{DK}" stroke-width="1.20"/>'
            f'<polygon points="22.0,10.0 19.2,10.8 21.0,12.8" fill="{DK}"/>'
            # Cluster points (crisp micro-dots)
            f'<circle cx="20.4" cy="8.4"  r="1.45" fill="{BAR}" stroke="{S}" stroke-width="0.70"/>'
            f'<circle cx="25.0" cy="10.0" r="1.45" fill="{BAR}" stroke="{S}" stroke-width="0.70"/>'
            f'<circle cx="23.2" cy="13.0" r="1.45" fill="{MID}" stroke="{S}" stroke-width="0.70"/>'
            # Far cluster points
            f'<circle cx="21.6" cy="24.8" r="1.35" fill="{W}" stroke="{S}" stroke-width="0.75"/>'
            f'<circle cx="25.8" cy="23.6" r="1.35" fill="{W}" stroke="{S}" stroke-width="0.75"/>'
        )

    if name == "vector_index":
        # Clean metric-space k-NN range schematic: dashed query ball + cross-hair query + dot samples
        return _wrap32_print(
            # Dashed k-NN search radius ball
            f'<circle cx="15.8" cy="15.8" r="9.4" fill="{LT}" stroke="{DK}" stroke-width="0.90" stroke-dasharray="2.2 1.6"/>'
            # Outer pruned points (hollow circles)
            f'<circle cx="4.8"  cy="6.6"  r="1.6" fill="{W}" stroke="{SUB}" stroke-width="0.85"/>'
            f'<circle cx="27.2" cy="7.2"  r="1.6" fill="{W}" stroke="{SUB}" stroke-width="0.85"/>'
            f'<circle cx="26.6" cy="26.0" r="1.6" fill="{W}" stroke="{SUB}" stroke-width="0.85"/>'
            f'<circle cx="5.6"  cy="26.6" r="1.6" fill="{W}" stroke="{SUB}" stroke-width="0.85"/>'
            # Nearest neighbors inside radius (filled ink/accent circles)
            f'<circle cx="11.2" cy="11.0" r="1.8" fill="{BAR}" stroke="{S}" stroke-width="0.85"/>'
            f'<circle cx="21.0" cy="12.2" r="1.8" fill="{BAR}" stroke="{S}" stroke-width="0.85"/>'
            f'<circle cx="13.2" cy="21.2" r="1.8" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            # Precision query cross-hair + diamond center
            f'<line x1="15.8" y1="11.6" x2="15.8" y2="20.0" stroke="{S}" stroke-width="0.85"/>'
            f'<line x1="11.6" y1="15.8" x2="20.0" y2="15.8" stroke="{S}" stroke-width="0.85"/>'
            f'<polygon points="15.8,13.6 18.0,15.8 15.8,18.0 13.6,15.8" fill="{DK}" stroke="{S}" stroke-width="0.80"/>'
        )

    if name == "bplus_tree":
        # Textbook balanced B+-Tree: sharp segmented nodes + orthogonal connectors + leaf sibling arrows
        return _wrap32_print(
            # Tree edges
            f'<path d="M13.6 8.4L9.4 13.8M18.4 8.4L22.6 13.8" stroke="{S}" stroke-width="0.85"/>'
            f'<path d="M7.6 18.4L6.2 23.0M11.4 18.4L16.0 23.0M22.6 18.4L25.8 23.0" stroke="{S}" stroke-width="0.85"/>'
            # Horizontal leaf sibling linked-list arrows
            f'<line x1="9.8" y1="25.7" x2="12.4" y2="25.7" stroke="{DK}" stroke-width="0.95"/>'
            f'<line x1="19.6" y1="25.7" x2="22.2" y2="25.7" stroke="{DK}" stroke-width="0.95"/>'
            # Root node (3-key box)
            f'<rect x="10.2" y="3.6" width="11.6" height="4.8" fill="{MID}" stroke="{S}" stroke-width="1.00"/>'
            f'<line x1="14.1" y1="3.6" x2="14.1" y2="8.4" stroke="{S}" stroke-width="0.70"/>'
            f'<line x1="17.9" y1="3.6" x2="17.9" y2="8.4" stroke="{S}" stroke-width="0.70"/>'
            # 2 internal nodes
            f'<rect x="4.4"  y="13.8" width="9.8" height="4.6" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<line x1="9.3" y1="13.8" x2="9.3" y2="18.4" stroke="{S}" stroke-width="0.65"/>'
            f'<rect x="17.8" y="13.8" width="9.8" height="4.6" fill="{LT}" stroke="{S}" stroke-width="0.95"/>'
            f'<line x1="22.7" y1="13.8" x2="22.7" y2="18.4" stroke="{S}" stroke-width="0.65"/>'
            # 3 leaf nodes
            f'<rect x="2.6"  y="23.0" width="7.2" height="5.4" fill="{W}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="12.4" y="23.0" width="7.2" height="5.4" fill="{W}" stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="22.2" y="23.0" width="7.2" height="5.4" fill="{W}" stroke="{S}" stroke-width="0.95"/>'
        )

    if name == "page_pool":
        # Crisp framed 3x3 slotted buffer/page pool (pinned, dirty/active, and free white slots)
        slots = []
        sx0, sy0, stp, sz = 5.4, 5.4, 7.4, 6.2
        state = [
            [MID, MID, LT],
            [LT,  BAR, W],
            [W,   LT,  W],
        ]
        for r in range(3):
            for c in range(3):
                fc = state[r][c]
                is_free = (fc == W)
                dash = ' stroke-dasharray="1.8 1.2"' if is_free else ""
                st = SUB if is_free else S
                slots.append(
                    f'<rect x="{sx0 + c*stp:.2f}" y="{sy0 + r*stp:.2f}" width="{sz:.2f}" height="{sz:.2f}" '
                    f'fill="{fc}" stroke="{st}" stroke-width="0.80"{dash}/>'
                )
        return _wrap32_print(
            f'<rect x="3.0" y="3.0" width="26.0" height="26.0" fill="{W}" stroke="{S}" stroke-width="1.05"/>'
            + "".join(slots)
        )

    if name == "chained_hash_buckets":
        # Textbook vertical 4-bucket directory array + sharp orthogonal pointer chains
        return _wrap32_print(
            # Left vertical 4-bucket directory spine
            f'<rect x="3.0" y="4.0" width="6.8" height="24.0" fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            f'<path d="M3.0 10.0h6.8M3.0 16.0h6.8M3.0 22.0h6.8" stroke="{S}" stroke-width="0.80"/>'
            # Bucket 0 -> 2-node chain
            f'<line x1="9.8" y1="7.0" x2="13.8" y2="7.0" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="13.8" y="4.6" width="5.8" height="4.8" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<line x1="19.6" y1="7.0" x2="22.8" y2="7.0" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="22.8" y="4.6" width="5.8" height="4.8" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            # Bucket 1 -> 1-node chain
            f'<line x1="9.8" y1="13.0" x2="13.8" y2="13.0" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="13.8" y="10.6" width="5.8" height="4.8" fill="{W}" stroke="{S}" stroke-width="0.90"/>'
            # Bucket 2 -> null diagonal slash
            f'<line x1="3.8" y1="21.2" x2="9.0" y2="16.8" stroke="{SUB}" stroke-width="0.75"/>'
            # Bucket 3 -> 2-node chain
            f'<line x1="9.8" y1="25.0" x2="13.8" y2="25.0" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="13.8" y="22.6" width="5.8" height="4.8" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<line x1="19.6" y1="25.0" x2="22.8" y2="25.0" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="22.8" y="22.6" width="5.8" height="4.8" fill="{LT}" stroke="{S}" stroke-width="0.90"/>'
        )

    # ==========================================================================
    # 11. AI MECHANISMS & NEURO-COGNITIVE (12 NEW IN v17 — FINE-LINE PRINT STYLE)
    #     0.85-1.05px dark-ink linework, 100% pure-vector geometry, theme-aware.
    # ==========================================================================
    if name == "cortical_brain_lateral":
        # Lateral human cerebral cortex with frontal, parietal, occipital, temporal parcels & Sylvian fissure
        return _wrap32_print(
            # Cerebellar / posterior base tuck
            f'<path d="M20.2 22.8C21.4 25.8 25.6 26.2 27.2 23.6C28.0 22.2 27.2 20.6 25.2 20.2Z" '
            f'fill="{W}" stroke="{S}" stroke-width="0.85"/>'
            f'<line x1="21.4" y1="23.4" x2="26.4" y2="22.8" stroke="{SUB}" stroke-width="0.60"/>'
            # Main lateral cortical hemisphere silhouette (base LT wash)
            f'<path d="M3.4 16.8C3.0 11.2 6.8 6.0 13.4 5.2C19.8 4.4 26.2 7.2 28.2 12.8'
            f'C29.4 16.2 28.4 20.0 25.2 21.0C22.4 21.8 20.4 21.8 18.6 23.2'
            f'C15.8 25.2 11.2 25.0 9.6 22.4C9.0 21.2 9.4 19.6 10.8 18.8'
            f'C7.2 19.4 3.8 19.2 3.4 16.8Z" fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            # Prefrontal / frontal parcel highlight (left-anterior lobe)
            f'<path d="M3.4 16.8C3.0 11.4 6.6 6.4 12.8 5.3C13.6 8.8 13.4 12.8 12.4 16.4'
            f'C9.2 18.2 4.2 19.0 3.4 16.8Z" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            # Temporal lobe parcel highlight (ventral overhang below Sylvian fissure)
            f'<path d="M10.8 18.8C13.8 17.2 17.8 16.2 21.4 16.6C21.8 18.8 20.4 21.6 18.6 23.2'
            f'C15.8 25.2 11.2 25.0 9.6 22.4C9.0 21.2 9.4 19.6 10.8 18.8Z" '
            f'fill="{BAR}" stroke="{S}" stroke-width="0.90"/>'
            # Parietal-occipital sulcus & central sulcus fine lines
            f'<path d="M15.8 5.2C16.2 9.4 15.6 13.2 14.6 16.8" stroke="{S}" stroke-width="0.85"/>'
            f'<path d="M22.8 7.2C21.8 10.8 21.6 13.8 21.4 16.6" stroke="{SUB}" stroke-width="0.75"/>'
            # Sylvian fissure (lateral sulcus) crisp dark ink crease
            f'<path d="M10.6 18.8C14.2 17.0 18.2 16.0 22.6 16.4" stroke="{DK}" stroke-width="1.00"/>'
            # Gyral micro-sulci accents
            f'<path d="M6.6 12.4C8.4 11.6 10.2 11.8 11.4 12.8" stroke="{SUB}" stroke-width="0.65"/>'
            f'<path d="M17.6 10.6C19.0 10.2 20.4 10.8 21.0 12.0" stroke="{SUB}" stroke-width="0.65"/>'
        )

    if name == "cortical_brain_medial":
        # Midsagittal / medial human cortical view with corpus callosum, cingulate band & calcarine sulcus
        return _wrap32_print(
            # Outer medial cortical mantle
            f'<path d="M3.4 17.4C3.0 10.8 7.6 5.2 15.2 4.8C22.8 4.4 28.4 8.8 28.6 15.4'
            f'C28.8 19.8 26.2 22.8 22.0 23.0C19.6 23.0 18.0 22.2 16.6 21.8'
            f'C14.2 21.2 11.8 21.4 8.2 21.2C5.0 21.0 3.6 19.6 3.4 17.4Z" '
            f'fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            # Cingulate cortex arch (functional medial rim above corpus callosum)
            f'<path d="M7.0 17.6C6.8 12.6 10.8 9.2 16.2 9.2C21.2 9.2 24.4 11.8 24.6 15.8'
            f'L21.8 16.4C21.6 13.4 19.4 11.6 16.0 11.6C12.0 11.6 9.6 13.8 9.6 17.6Z" '
            f'fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            # Corpus callosum C-arch (crisp white anatomical landmark)
            f'<path d="M9.6 17.6C9.6 13.8 12.2 11.6 16.2 11.6C19.6 11.6 21.8 13.4 21.8 16.2'
            f'C21.8 17.6 20.4 18.4 19.4 17.6C18.8 15.2 17.6 14.0 15.8 14.0'
            f'C13.4 14.0 12.0 15.4 11.8 17.8C11.0 18.4 9.6 18.4 9.6 17.6Z" '
            f'fill="{BAR}" stroke="{S}" stroke-width="0.90"/>'
            # Thalamus / brainstem descending medial stalk
            f'<path d="M14.4 17.4C16.6 17.0 18.2 18.2 18.2 20.4L17.4 27.2L14.2 27.2L14.6 20.8'
            f'C13.6 19.8 13.6 18.0 14.4 17.4Z" fill="{W}" stroke="{S}" stroke-width="0.85"/>'
            # Calcarine & parieto-occipital sulci (posterior medial cortex)
            f'<path d="M23.4 8.2L21.4 14.6M22.2 17.8L28.0 17.2" stroke="{S}" stroke-width="0.80"/>'
        )

    if name == "cognitive_hierarchy":
        # 3-level hierarchical cognitive taxonomy / functional partition tree
        return _wrap32_print(
            # Bottom functional domain grouping bracket
            f'<rect x="2.6" y="20.0" width="26.8" height="9.0" fill="{LT}" stroke="{SUB}" '
            f'stroke-width="0.75" stroke-dasharray="2.0 1.4"/>'
            # Orthogonal dendrogram connectors: root -> 2 branches -> 4 cortical/cognitive leaves
            f'<path d="M16.0 8.2V11.2M8.8 11.2H23.2M8.8 11.2V13.4M23.2 11.2V13.4" stroke="{S}" stroke-width="0.95"/>'
            f'<path d="M8.8 17.6V19.6M5.6 19.6H12.0M5.6 19.6V21.8M12.0 19.6V21.8" stroke="{S}" stroke-width="0.85"/>'
            f'<path d="M23.2 17.6V19.6M20.0 19.6H26.4M20.0 19.6V21.8M26.4 19.6V21.8" stroke="{S}" stroke-width="0.85"/>'
            # Tier 1 global executive root
            f'<rect x="10.6" y="3.4" width="10.8" height="4.8" fill="{BAR}" stroke="{S}" stroke-width="1.00"/>'
            # Tier 2 intermediate functional systems
            f'<rect x="4.4"  y="13.4" width="8.8" height="4.2" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="18.8" y="13.4" width="8.8" height="4.2" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            # Tier 3 specialized cognitive parcels
            f'<rect x="3.4"  y="21.8" width="4.6" height="5.4" fill="{BAR}" stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="9.6"  y="21.8" width="4.6" height="5.4" fill="{W}"   stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="17.8" y="21.8" width="4.6" height="5.4" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="24.0" y="21.8" width="4.6" height="5.4" fill="{W}"   stroke="{S}" stroke-width="0.85"/>'
        )

    if name == "sae_dictionary":
        # Dense activation vector h (4 slots) -> overcomplete sparse feature dictionary (7 slots, 2 active) -> h'
        dense_in = "".join(
            f'<rect x="2.8" y="{7.6 + i*4.2:.1f}" width="4.6" height="4.2" '
            f'fill="{MID if i % 2 == 0 else LT}" stroke="{S}" stroke-width="0.85"/>'
            for i in range(4)
        )
        dict_fills = (W, BAR, W, W, MID, W, W)
        sparse_mid = "".join(
            f'<rect x="13.4" y="{3.4 + j*3.6:.1f}" width="5.4" height="3.6" '
            f'fill="{dict_fills[j]}" stroke="{S}" stroke-width="{1.00 if dict_fills[j] != W else 0.75}"/>'
            for j in range(7)
        )
        dense_out = "".join(
            f'<rect x="24.6" y="{7.6 + i*4.2:.1f}" width="4.6" height="4.2" '
            f'fill="{LT if i % 2 == 1 else MID}" stroke="{S}" stroke-width="0.85"/>'
            for i in range(4)
        )
        rays = (
            # Encoder expansion projections + highlighted active sparse dictionary basis lines
            f'<line x1="7.4" y1="9.7"  x2="13.4" y2="5.2"  stroke="{SUB}" stroke-width="0.65"/>'
            f'<line x1="7.4" y1="13.9" x2="13.4" y2="8.8"  stroke="{DK}"  stroke-width="1.05"/>'
            f'<line x1="7.4" y1="18.1" x2="13.4" y2="19.6" stroke="{DK}"  stroke-width="1.00"/>'
            f'<line x1="7.4" y1="22.3" x2="13.4" y2="26.8" stroke="{SUB}" stroke-width="0.65"/>'
            f'<line x1="18.8" y1="8.8"  x2="24.6" y2="11.8" stroke="{DK}"  stroke-width="1.05"/>'
            f'<line x1="18.8" y1="19.6" x2="24.6" y2="20.2" stroke="{DK}"  stroke-width="1.00"/>'
            f'<line x1="18.8" y1="5.2"  x2="24.6" y2="9.7"  stroke="{SUB}" stroke-width="0.60" stroke-dasharray="1.5 1.2"/>'
            f'<line x1="18.8" y1="26.8" x2="24.6" y2="22.3" stroke="{SUB}" stroke-width="0.60" stroke-dasharray="1.5 1.2"/>'
        )
        return _wrap32_print(rays + dense_in + sparse_mid + dense_out)

    if name == "feature_attribution_heatmap":
        # Grad-CAM / saliency attribution iso-contour map over framed spatial grid
        return _wrap32_print(
            f'<rect x="3.4" y="3.4" width="25.2" height="25.2" fill="{W}" stroke="{S}" stroke-width="1.00"/>'
            # Fine spatial background gridlines
            f'<path d="M9.7 3.4V28.6M16.0 3.4V28.6M22.3 3.4V28.6'
            f'M3.4 9.7H28.6M3.4 16.0H28.6M3.4 22.3H28.6" stroke="{LN}" stroke-width="0.50"/>'
            # Concentric smooth iso-attribution contours (outer LT -> middle MID -> peak BAR)
            f'<ellipse cx="17.2" cy="15.2" rx="9.6" ry="8.2" transform="rotate(-18 17.2 15.2)" '
            f'fill="{LT}" stroke="{S}" stroke-width="0.80" stroke-dasharray="2.2 1.4"/>'
            f'<ellipse cx="17.6" cy="14.8" rx="6.4" ry="5.2" transform="rotate(-18 17.6 14.8)" '
            f'fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            f'<ellipse cx="18.0" cy="14.4" rx="3.3" ry="2.6" transform="rotate(-18 18.0 14.4)" '
            f'fill="{BAR}" stroke="{S}" stroke-width="0.95"/>'
            # Attribution peak crosshair ticks
            f'<path d="M18.0 10.6V12.2M18.0 16.6V18.2M13.6 14.4H15.2M20.8 14.4H22.4" stroke="{DK}" stroke-width="0.85"/>'
            # Re-stroke crisp outer frame
            f'<rect x="3.4" y="3.4" width="25.2" height="25.2" fill="none" stroke="{S}" stroke-width="1.00"/>'
        )

    if name == "residual_skip_block":
        # He et al. ResNet Fig. 2: stacked weight layers + curved identity skip arc into circular ⊕
        return _wrap32_print(
            # Main vertical stem
            f'<line x1="11.8" y1="2.6"  x2="11.8" y2="7.4"  stroke="{S}" stroke-width="0.95"/>'
            f'<line x1="11.8" y1="12.0" x2="11.8" y2="14.6" stroke="{S}" stroke-width="0.95"/>'
            f'<line x1="11.8" y1="19.2" x2="11.8" y2="21.6" stroke="{S}" stroke-width="0.95"/>'
            f'<line x1="11.8" y1="27.2" x2="11.8" y2="30.0" stroke="{S}" stroke-width="0.95"/>'
            # Weight Layer 1 & Weight Layer 2
            f'<rect x="4.0" y="7.4"  width="15.6" height="4.6" fill="{LT}"  stroke="{S}" stroke-width="0.95"/>'
            f'<rect x="4.0" y="14.6" width="15.6" height="4.6" fill="{MID}" stroke="{S}" stroke-width="0.95"/>'
            # Branch dot on input stem + smooth curved identity shortcut arc around right side
            f'<circle cx="11.8" cy="4.8" r="1.2" fill="{S}"/>'
            f'<path d="M11.8 4.8C25.6 4.8 29.2 10.2 29.2 15.2C29.2 20.4 25.0 24.4 16.6 24.4" '
            f'fill="none" stroke="{DK}" stroke-width="1.05"/>'
            f'<polygon points="15.0,24.4 17.6,23.0 17.6,25.8" fill="{DK}"/>'
            # Addition operator node (⊕)
            f'<circle cx="11.8" cy="24.4" r="2.9" fill="{W}" stroke="{S}" stroke-width="1.00"/>'
            f'<path d="M11.8 22.5V26.3M9.9 24.4H13.7" stroke="{S}" stroke-width="0.90"/>'
        )

    if name == "unet_skip_topology":
        # Ronneberger U-Net Fig. 1 multi-scale spatial-channel bars + horizontal copy-and-crop skips
        return _wrap32_print(
            # Encoder (left): tall-thin -> mid -> bottleneck
            f'<rect x="3.2"  y="4.0"  width="3.2" height="11.4" fill="{LT}"  stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="7.8"  y="12.2" width="4.2" height="8.2"  fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            # Bottleneck (bottom center): short-wide high-channel bar
            f'<rect x="12.4" y="22.8" width="7.2" height="5.2"  fill="{BAR}" stroke="{S}" stroke-width="1.00"/>'
            # Decoder (right): mid -> tall-thin
            f'<rect x="20.0" y="12.2" width="4.2" height="8.2"  fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="25.6" y="4.0"  width="3.2" height="11.4" fill="{LT}"  stroke="{S}" stroke-width="0.90"/>'
            # Downsampling & upsampling step arrows
            f'<polyline points="4.8,15.4 4.8,17.2 7.8,17.2" stroke="{S}" stroke-width="0.85"/>'
            f'<polyline points="9.9,20.4 9.9,25.4 12.4,25.4" stroke="{S}" stroke-width="0.85"/>'
            f'<polyline points="19.6,25.4 22.1,25.4 22.1,20.4" stroke="{S}" stroke-width="0.85"/>'
            f'<polyline points="24.2,17.2 27.2,17.2 27.2,15.4" stroke="{S}" stroke-width="0.85"/>'
            # Horizontal copy-and-crop skip connections across the U
            f'<line x1="6.4"  y1="8.8"  x2="24.2" y2="8.8"  stroke="{DK}" stroke-width="0.90" stroke-dasharray="2.2 1.4"/>'
            f'<polygon points="25.4,8.8 23.2,7.6 23.2,10.0" fill="{DK}"/>'
            f'<line x1="12.0" y1="15.8" x2="18.6" y2="15.8" stroke="{DK}" stroke-width="0.90" stroke-dasharray="2.2 1.4"/>'
            f'<polygon points="19.8,15.8 17.6,14.6 17.6,17.0" fill="{DK}"/>'
        )

    if name == "contrastive_pair_matrix":
        # CLIP Fig. 1: top image tokens + left text tokens + 4x4 grid with emphasized positive diagonal
        top_hdr = "".join(
            f'<rect x="{8.4 + c*5.0:.1f}" y="3.2" width="4.4" height="3.2" fill="{LT}" stroke="{S}" stroke-width="0.75"/>'
            for c in range(4)
        )
        left_hdr = "".join(
            f'<rect x="3.2" y="{8.4 + r*5.0:.1f}" width="3.2" height="4.4" fill="{LT}" stroke="{S}" stroke-width="0.75"/>'
            for r in range(4)
        )
        grid_cells = []
        for r in range(4):
            for c in range(4):
                is_diag = (r == c)
                fc = BAR if is_diag else W
                sw = "1.00" if is_diag else "0.65"
                st = DK if is_diag else SUB
                grid_cells.append(
                    f'<rect x="{8.2 + c*5.1:.2f}" y="{8.2 + r*5.1:.2f}" width="5.1" height="5.1" '
                    f'fill="{fc}" stroke="{st}" stroke-width="{sw}"/>'
                )
        return _wrap32_print(
            top_hdr + left_hdr + "".join(grid_cells)
            + f'<rect x="8.2" y="8.2" width="20.4" height="20.4" fill="none" stroke="{S}" stroke-width="0.95"/>'
        )

    if name == "router_gate_top_k":
        # NeurIPS Oral MoE: input token -> gating router -> weighted top-2 sparse beams to 4 experts
        exp_ys = (4.0, 10.6, 17.2, 23.8)
        exp_fills = (BAR, W, MID, W)
        experts_svg = "".join(
            f'<rect x="22.4" y="{ey:.1f}" width="6.6" height="4.6" '
            f'fill="{exp_fills[i]}" stroke="{S}" stroke-width="{1.00 if exp_fills[i] != W else 0.75}"/>'
            for i, ey in enumerate(exp_ys)
        )
        return _wrap32_print(
            # Inactive pruned routes (dashed thin)
            f'<line x1="15.8" y1="16.0" x2="22.4" y2="12.9" stroke="{SUB}" stroke-width="0.65" stroke-dasharray="1.8 1.4"/>'
            f'<line x1="15.8" y1="16.0" x2="22.4" y2="26.1" stroke="{SUB}" stroke-width="0.65" stroke-dasharray="1.8 1.4"/>'
            # Active top-1 (heavy) & top-2 (medium) specialized routes
            f'<line x1="15.8" y1="14.6" x2="22.4" y2="6.3"  stroke="{DK}" stroke-width="1.45"/>'
            f'<line x1="15.8" y1="17.2" x2="22.4" y2="19.5" stroke="{S}"  stroke-width="1.00"/>'
            # Input token block -> central gating router polygon
            f'<rect x="2.8" y="13.2" width="4.8" height="5.6" fill="{LT}" stroke="{S}" stroke-width="0.90"/>'
            f'<line x1="7.6" y1="16.0" x2="10.2" y2="16.0" stroke="{S}" stroke-width="0.95"/>'
            f'<polygon points="10.2,11.6 15.8,13.6 15.8,18.4 10.2,20.4" fill="{MID}" stroke="{S}" stroke-width="0.95"/>'
            + experts_svg
        )

    if name == "hallucination_probe":
        # Linear probe hyperplane separating grounded states (circles) from hallucinated activations (diamonds)
        return _wrap32_print(
            f'<rect x="3.4" y="3.4" width="25.2" height="25.2" fill="{W}" stroke="{S}" stroke-width="1.00"/>'
            # Shaded risk half-space above separating hyperplane
            f'<polygon points="3.4,3.4 28.6,3.4 28.6,19.8 6.6,3.4" fill="{LT}" stroke="none"/>'
            # Linear probe separating hyperplane + normal direction vector w
            f'<line x1="5.2" y1="4.4" x2="27.4" y2="21.0" stroke="{DK}" stroke-width="1.10" stroke-dasharray="3.0 1.8"/>'
            f'<line x1="16.3" y1="12.7" x2="20.4" y2="7.2" stroke="{DK}" stroke-width="0.95"/>'
            f'<polygon points="21.4,5.9 18.8,7.2 21.0,8.8" fill="{DK}"/>'
            # Grounded representations (lower-left clean circles)
            f'<circle cx="8.2"  cy="16.6" r="1.9" fill="{W}"   stroke="{S}" stroke-width="0.90"/>'
            f'<circle cx="13.2" cy="20.4" r="1.9" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<circle cx="8.8"  cy="23.8" r="1.9" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<circle cx="16.8" cy="24.6" r="1.9" fill="{W}"   stroke="{S}" stroke-width="0.90"/>'
            # Hallucination outlier states (upper-right emphasized diamonds)
            f'<polygon points="23.6,7.4 25.8,9.6 23.6,11.8 21.4,9.6" fill="{BAR}" stroke="{S}" stroke-width="0.90"/>'
            f'<polygon points="24.8,13.6 26.8,15.6 24.8,17.6 22.8,15.6" fill="{BAR}" stroke="{S}" stroke-width="0.90"/>'
            f'<rect x="3.4" y="3.4" width="25.2" height="25.2" fill="none" stroke="{S}" stroke-width="1.00"/>'
        )

    if name == "causal_intervention_clamp":
        # Causal intervention do(h = c): precision caliper clamp gripping internal node h, severing upstream z -> h
        return _wrap32_print(
            # Severed upstream confounding link z -x-> h
            f'<line x1="7.8" y1="20.2" x2="12.6" y2="20.2" stroke="{SUB}" stroke-width="0.85" stroke-dasharray="1.8 1.4"/>'
            f'<path d="M9.2 18.4L11.6 22.0M11.6 18.4L9.2 22.0" stroke="{DK}" stroke-width="1.00"/>'
            # Steered causal link h ---> y
            f'<line x1="19.4" y1="20.2" x2="23.2" y2="20.2" stroke="{DK}" stroke-width="1.15"/>'
            f'<polygon points="24.6,20.2 22.4,18.8 22.4,21.6" fill="{DK}"/>'
            # Upstream node z, clamped mediator node h, downstream outcome node y
            f'<circle cx="5.2"  cy="20.2" r="2.6" fill="{W}"   stroke="{SUB}" stroke-width="0.85"/>'
            f'<circle cx="16.0" cy="20.2" r="3.4" fill="{BAR}" stroke="{S}"   stroke-width="1.05"/>'
            f'<circle cx="27.0" cy="20.2" r="2.6" fill="{MID}" stroke="{S}"   stroke-width="0.95"/>'
            # Top precision clamp stem + caliper jaws locking onto h
            f'<rect x="13.4" y="3.2" width="5.2" height="3.2" fill="{MID}" stroke="{S}" stroke-width="0.90"/>'
            f'<line x1="16.0" y1="6.4" x2="16.0" y2="12.6" stroke="{S}" stroke-width="1.05"/>'
            f'<path d="M11.4 17.6V13.8L16.0 12.2L20.6 13.8V17.6" fill="none" stroke="{S}" stroke-width="1.05"/>'
            f'<line x1="10.8" y1="17.6" x2="12.4" y2="17.6" stroke="{S}" stroke-width="1.05"/>'
            f'<line x1="19.6" y1="17.6" x2="21.2" y2="17.6" stroke="{S}" stroke-width="1.05"/>'
        )

    if name == "cvd_prism_check":
        # Optical prism dispersing ray into monotonic 4-step scientific luminance/CVD colorbar + L* ramp
        return _wrap32_print(
            # Incoming white-light beam
            f'<line x1="2.4" y1="16.2" x2="8.2" y2="14.2" stroke="{S}" stroke-width="1.00"/>'
            # Optical prism triangle
            f'<polygon points="11.2,5.6 17.8,20.2 4.6,20.2" fill="{LT}" stroke="{S}" stroke-width="1.00"/>'
            f'<line x1="8.2" y1="14.2" x2="14.8" y2="13.6" stroke="{SUB}" stroke-width="0.75"/>'
            # 4-band monotonically stepped perceptual colorbar on right
            f'<line x1="14.8" y1="13.6" x2="21.2" y2="7.2"  stroke="{SUB}" stroke-width="0.75"/>'
            f'<line x1="14.8" y1="13.6" x2="21.2" y2="19.8" stroke="{SUB}" stroke-width="0.75"/>'
            f'<rect x="21.2" y="5.4"  width="7.6" height="4.0" fill="{W}"   stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="21.2" y="9.4"  width="7.6" height="4.0" fill="{LT}"  stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="21.2" y="13.4" width="7.6" height="4.0" fill="{MID}" stroke="{S}" stroke-width="0.85"/>'
            f'<rect x="21.2" y="17.4" width="7.6" height="4.0" fill="{BAR}" stroke="{S}" stroke-width="0.85"/>'
            # Bottom linear perceptual L* verification plot (strictly straight diagonal)
            f'<polyline points="4.6,23.8 4.6,28.4 28.8,28.4" fill="none" stroke="{S}" stroke-width="0.85"/>'
            f'<line x1="5.6" y1="27.8" x2="27.8" y2="24.0" stroke="{DK}" stroke-width="1.05"/>'
        )

    raise KeyError(f"Unimplemented icon '{name}'")


def build_default_icons() -> Dict[str, str]:
    """Build default SVG dict for all 143 icons using their canonical Morandi accents."""
    return {name: render_icon(name) for name in ICON_CATALOG}
