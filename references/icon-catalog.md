# v11 Morandi Duotone Icon Catalog & Pictorial Composition Guide (111 Icons)

Visual specimen sheets: inspect [examples/icon_gallery.png](../examples/icon_gallery.png) (editable XML: [examples/icon_gallery.drawio](../examples/icon_gallery.drawio)), [examples/theme_gallery.png](../examples/theme_gallery.png) (6 whole-paper themes × 12 color families), and worked architecture & mechanism references [examples/ex1_llm_serving_arch.png](../examples/ex1_llm_serving_arch.png), [examples/ex2_query_format_pipeline.png](../examples/ex2_query_format_pipeline.png), [examples/ex3_multimodal_platform_arch.png](../examples/ex3_multimodal_platform_arch.png), [examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png), and [examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png).

Every icon in `scripts/icon_library.py` (`ICON_CATALOG` / `ICON_META`, `ICON_CATEGORIES`, `ICON_CATEGORY_META`) is a **32×32 pure-vector high-silhouette Morandi duotone SVG** engineered for dual-scale legibility:
- **Zero rasters / zero font drift**: `0` `<image>`, `0` `<pattern>`, `0` `<filter>`, `0` `<mask>`, and `0` `<text>` elements across all `111` icons (stress-tested across `111 × 6 themes × 12 accents = 7,992` SVGs with `0` XML/raster/palette errors; pure vector PDF output with `/Subtype /Image == 0`).
- **Dual-scale pictorial clarity**: bold balanced outer contours (`1.6–1.9 px`) paired with structured Morandi duotone tonal layers (`MID` / `LN` / `BAR` fills + crisp white negative-space cutouts + charcoal `stroke`) ensure icons stay substantial and immediately recognizable BOTH inside compact `16–22 px` cards/sequence-actors AND as **unboxed `28–44 px` pictorial tiles** (`add_icon_tile`, `add_split_stage`, `add_actor_node`).
- **Zero hardcoded hexes — atomic whole-paper theming**: every icon inherits `set_paper_theme(...)` automatically across all **6 curated whole-paper themes** (`morandi_sigmod`, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, `okabe_calm`) × **12 harmonious color families** (`blue`, `teal`, `sage`, `amber`, `coral`, `red`, `indigo`, `plum`, `cyan`, `olive`, `bronze`, `slate`) via `render_icon(name, accent=...)`, `add_icon(..., accent=...)`, `add_icon_tile(..., icon_accent=...)`, `add_icon_card(..., icon_accent=...)`, `add_actor_node(..., icon_accent=...)`, `add_titled_group(..., icon=..., icon_accent=...)`, `add_accent_callout(..., icon=..., icon_accent=...)`, and `add_sequence_diagram(actors=[(name, icon, accent), ...])`.
- **100% backward compatible**: preserves all `89` v10 icons (`57` v9 + `32` v10) and adds **`22` corpus-validated systems/DB/OS/AI icons** mined from `30` landmark OSDI/SOSP/SIGMOD/VLDB/NSDI/FAST/ASPLOS/NeurIPS papers (**`111` icons total across `9` categories**).

---

## 1. Complete 111-Icon Directory (9 Domain Categories)

### 1. Multimodal Media (9 icons)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `audio_note` | `blue` | Bold beamed eighth-note pair with specular dots | Audio / speech / music modality tile |
| `audio_wave` | `cyan` | Symmetric 7-bar acoustic waveform / spectrogram | Audio preprocessing, ASR waveform stream |
| `video_cam` | `coral` | Bold rounded video camera + trapezoidal lens | Video stream ingestion, multimodal input |
| `video_film` | `plum` | Sprocketed filmstrip frame with centered play button | Video clip decoding, frame sampling |
| `image_frame` | `amber` | Bold framed mountain peaks + sun disc | Image dataset, vision modality tile |
| `pdf_doc` | `red` | Folded-corner page with pure-vector `PDF` banner | PDF / rich document parsing, RAG corpus |
| `table_grid` | `slate` | Bold dark-header 3×3 structured grid | Structured relational data tile |
| `table_analytics` | `indigo` | Tall table frame with upper sparkline + lower grid | Lakehouse / warehouse analytics table |
| `text_corpus` | `sage` | Stacked corpus pages with highlighted token-chunk bar | Unstructured text corpus, chunked docs |

### 2. Cloud & Container Infra (14 icons — 10 existing + 4 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `container_cube` | `teal` | Segmented outer hexagon framing isometric 3D cube | CPU / GPU container pod, isolated runtime |
| `k8s_pod` | `blue` | Heptagonal pod enclosure with 3 linked containers | Kubernetes cluster, orchestrated pod pool |
| `cloud_upload` | `blue` | Bold duotone cloud with white cutout upload arrow | Object store (S3 / OSS), cloud ingestion |
| `catalog_list` | `slate` | Folder silhouette with 3 bold bullet-bar rows | Metadata catalog, schema / table registry |
| `db_search` | `indigo` | Bold 3-tier DB cylinder + foreground magnifier | Query planner, catalog lookup, DB optimizer |
| `worker_pool` | `teal` | 3-layer offset stacked miniature worker containers | Replicated worker pool, autoscaling group |
| `shared_mem` | `cyan` | Dual-port memory slab with zero-copy arrows | Host shared memory (`/dev/shm`), Plasma store |
| `gpu_card` | `plum` | Discrete PCIe GPU board with twin fans & gold edge | Physical GPU card, inference accelerator |
| `mps_slices` | `indigo` | GPU die partitioned into asymmetric MIG/MPS slices | Spatial GPU sharing, MPS/MIG partitioning |
| `object_bucket` | `olive` | Cloud storage bucket holding layered blob blocks | Bucket storage, multimodal blob repository |
| `microvm_sandbox` *(NEW v11)* | `amber` | Hardened double-framed VM box with guest layer & shield badge | Firecracker / KVM MicroVM isolation, serverless sandbox |
| `raft_consensus` *(NEW v11)* | `indigo` | 3-node quorum triangle with elevated Leader badge & sync arcs | Raft / Paxos consensus, TiKV / Keeper quorum |
| `spot_preempt` *(NEW v11)* | `red` | Compute VM card stamped with bold preemption warning badge | Spot instance preemption, node eviction hazard |
| `multi_cloud` *(NEW v11)* | `cyan` | Twin overlapping clouds joined by inter-cloud peering arrow | Sky computing, multi-cloud federation / brokering |

### 3. Dataflow & Queues (9 icons — 8 existing + 1 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `slot_queue` | `amber` | Horizontal rounded FIFO capsule with 3 token slots | Bounded record/batch queue, streaming buffer |
| `ring_buffer` | `cyan` | Segmented circular ring with occupied arc & pointer | Lock-free ring buffer, circular tensor/KLog queue |
| `dataframe` | `blue` | Bold header + index gutter + partitioned chunk band | Pandas / Ray / distributed DataFrame API |
| `scheduler_dag` | `indigo` | 5-node directed acyclic operator graph | Task DAG scheduler, execution plan graph |
| `batch_stack` | `amber` | Aligned stack of 3 tensor slices + collation bracket | Dynamic micro-batching, tensor collation |
| `backpressure` | `coral` | Downstream barrier reflecting dashed throttle arrow | Backpressure control, producer rate limiting |
| `prefetch_pipe` | `teal` | Staggered 2-tier prefetch lanes with `>>` chevron | Async I/O prefetching, pipelined overlap |
| `shard_balance` | `sage` | Fulcrum balance scale with equalized shard blocks | Dynamic load balancing, partition skew relief |
| `thread_pool` *(NEW v11)* | `blue` | Framed lane housing 3 parallel wavy concurrent threads | In-process worker threads, parallel vectorized executors |

### 4. Hardware & Compute (14 icons — 10 existing + 4 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `gpu` | `blue` | 2×2 Tensor/SM silicon die + external pins | GPU hardware rail, CUDA execution plane |
| `gpu_cluster` | `blue` | 4-GPU NVLink interconnected fabric | Multi-GPU distributed cluster, HBM rail |
| `cpu` | `teal` | Multi-core socket with bold die & corner pin | Host CPU execution, scalar engine |
| `cpu_ram` | `teal` | CPU socket linked to vertical DRAM DIMM | Host CPU+DRAM tier rail |
| `ram` | `teal` | Horizontal DRAM/HBM DIMM with gold contacts | Host pinned memory, checkpoint buffer |
| `tensor_core` | `blue` | 4×4 MMA matrix tile with active diagonal | Matrix multiply kernel, FP8/INT4 GEMM |
| `server_node` | `slate` | 2U rack blade chassis with status LEDs | Physical host tier rail, compute node |
| `cluster_nodes` | `indigo` | 3-node distributed mesh cluster | Sharded DB, disaggregated serving pool |
| `network_nic` | `amber` | RDMA/NIC PCB card with bracket & gold edge | RDMA transport, PCIe/InfiniBand NIC |
| `pcie_bus` | `slate` | Bidirectional high-speed DMA bus tracks | PCIe H2D/D2H streaming link |
| `nvlink_fabric` *(NEW v11)* | `indigo` | Central crossbar switch with 4 diagonal bidirectional links | NVLink / NVSwitch / InfiniBand RDMA fabric |
| `cxl_switch` *(NEW v11)* | `cyan` | Multi-port CXL memory switch die with balanced bus pins | CXL memory pooling switch, EMC hardware interconnect |
| `simd_lanes` *(NEW v11)* | `teal` | 4-lane horizontal vector register bar with parallel SIMD arrows | AVX-512 / NEON SIMD vectorized execution lanes |
| `os_kernel` *(NEW v11)* | `slate` | Concentric privilege-ring core emblem (`Ring 0`) | OS kernel, kernel-bypass boundary, `ksched` |

### 5. Storage & Indexes (19 icons — 12 existing + 7 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `database` | `blue` | 3-platter relational DB cylinder with sheen | Relational store, SQL catalog |
| `nvme` | `slate` | High-density storage drum + active LED | NVMe storage tier, local persistence |
| `nvme_coral` | `coral` | Terracotta-tinted cold NVMe drum | Cold storage tier (backward-compatible) |
| `ssd_card` | `coral` | M.2 NVMe SSD stick with NAND packages | Flash SSD tier, tiered offload |
| `cloud_store` | `blue` | Cloud silhouette containing storage bucket | S3/OSS cold object store, remote WAL |
| `table_col` | `teal` | Columnar table with highlighted active column | Columnar storage (`O4`), Parquet/ORC |
| `btree_index` | `teal` | Balanced B+-tree with dashed leaf links | B+-tree / ordered index |
| `hnsw_graph` | `indigo` | Proximity graph with long-range skip arc | HNSW / DiskANN vector graph index |
| `buffer_pool` | `amber` | 2×2 slotted page pool (hot vs. evicted) | Buffer manager, page cache pool |
| `wal_log` | `amber` | Append-only log sheet with `+` append badge | Write-ahead log, MVCC journal |
| `compress_zip` | `teal` | Wide tape funneling into compact block | Lossless/lossy compression codec |
| `cache_sram` | `amber` | Fast SRAM tile overlaid with speed bolt | On-chip L1/L2/SRAM tile cache |
| `lsm_tree` *(NEW v11)* | `teal` | 3 widening tiered sorted-run bars (`L0→L1→L2`) + compaction arrows | LSM-tree / RocksDB / ClickHouse MergeTree storage |
| `bloom_filter` *(NEW v11)* | `indigo` | Bit-array bar with converging hash-probe arrows hitting `1` bits | Bloom filter admission / point-lookup accelerator |
| `hash_table` *(NEW v11)* | `blue` | Vertical bucket array with hash-key arrow into chained slots | Hash index, partitioned parallel hash join table |
| `page_table` *(NEW v11)* | `indigo` | Parallel virtual & physical 3-slot columns with crossing pointers | Virtual→physical page table, block-table indirection |
| `key_value` *(NEW v11)* | `amber` | Paired key-tag pointing directly to value-block (`K → V`) | Key-value store, KV cache pair, TiKV / CacheLib item |
| `disk_hdd` *(NEW v11)* | `bronze` | Hard-disk enclosure with spinning platter & actuator arm | HDD fleet, cold disk-resident storage vs. SSD/NVMe |
| `checkpoint_snap` *(NEW v11)* | `bronze` | Folded-corner snapshot card with tensor grid & save badge | LLM weight checkpoint, incremental state snapshot |

### 6. AI & LLM Runtime (13 icons — 11 existing + 2 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `transformer` | `indigo` | 3 stacked layers with residual skip arc | LLM decoder/encoder backbone |
| `attention_head` | `blue` | Query dot fanning weighted beams to K/V bars | FlashAttention, sparse attention kernel |
| `kv_cache` | `blue` | Dual K/V paged slabs with active page slot | Paged KV cache, GPU KV pool |
| `lora_adapter` | `amber` | Frozen `W` beside low-rank `A·B` hourglass | LoRA delta updates, multi-LoRA serving |
| `moe_router` | `amber` | Gating diamond routing to top-k experts | Sparse MoE routing, expert dispatch |
| `vector_embed` | `indigo` | Coordinate axes with vector dots + query ray | Embedding lookup, semantic search query |
| `llm_prompt` | `teal` | Chat bubble with structured token blocks | Natural-language prompt, RAG input |
| `ssm_state` | `indigo` | State block with recurrent top feedback loop | Mamba / Gated-DeltaNet SSM state |
| `quant_bits` | `coral` | Descending width bars (`FP16 → INT8 → INT4`) | Quantization, bit-progressive wire format |
| `ai_sparkle` | `plum` | Bold 4-point primary + mini AI sparkle stars | AI Function, LLM operator, semantic UDF |
| `model_weights` | `indigo` | 3-layer (2-3-2) neural network weight graph | Pretrained foundation model, inference weights |
| `token_seq` *(NEW v11)* | `blue` | Horizontal strip of shaded prompt + light decode tokens & arrow | Autoregressive token sequence (`Prefill + Decode`) |
| `radix_tree` *(NEW v11)* | `sage` | Asymmetric prefix tree with highlighted active hit branch | RadixAttention / KV prefix sharing trie |

### 7. Clients & Streams (7 icons)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `user` | `slate` | Minimalist analyst silhouette | Single user / client actor |
| `users_multi` | `blue` | Multi-tenant user pair | Concurrent clients / multi-tenant traffic |
| `query_sql` | `blue` | Query sheet with foreground search lens | SQL / hybrid neuro-symbolic query |
| `terminal` | `slate` | Console window with `>_` prompt | CLI, SDK, runtime driver |
| `stream_events` | `coral` | Sliding-window packets moving right | Online CDC, update/mutation stream |
| `queue_fifo` | `amber` | Bounded FIFO slots + dequeue arrow | Request batch queue, scheduler buffer |
| `file` | `slate` | Folded-corner document with text lines | Raw corpus, manifest, schema file |

### 8. Operators & Control (14 icons — 11 existing + 3 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `switch` | `amber` | 1-to-3 multiplexer with active center path | Adaptive router, workload dispatcher |
| `funnel` | `teal` | Predicate filter funnel with filtered output | Selection pushdown, bitmap filter |
| `merge_join` | `blue` | Relational bowtie join (`⋈`) medallion | Join operator, stream merge |
| `scissors` | `red` | Precision pruning scissors | Early-exit cut, page/token pruning |
| `gear` | `teal` | Twin meshing mechanical gears | Background compaction, runtime engine |
| `scheduler` | `amber` | 3-lane Gantt timeline grid | Warp scheduler, batching engine |
| `compiler_ir` | `indigo` | Query plan tree / AST nodes | Cost-based optimizer (CBO), IR rewriter |
| `bolt` | `blue` | Crisp lightning bolt with highlight | Fused CUDA/Triton fast-path kernel |
| `recycle` | `teal` | Dual refresh cycle arrows | Incremental refresh, GC, recycle loop |
| `udf_code` | `teal` | Rounded badge with bold `< />` code brackets | Python / C++ UDF, user code operator |
| `shuffle_mesh` | `coral` | 3×3 all-to-all bipartite shuffle crossbars | Distributed data shuffle, repartition stage |
| `live_migrate` *(NEW v11)* | `teal` | Twin server/GPU slots linked by bold overhead migration arc | Live request/KV/VM migration across nodes |
| `fsm_automaton` *(NEW v11)* | `plum` | Directed state circles with concentric accept ring & transitions | Constrained-decoding FSM, lifecycle state machine |
| `evict_trash` *(NEW v11)* | `coral` | Minimalist lidded trash-bin pictogram | Cache admission rejection, LRU drop / eviction |

### 9. Verify & Metrics (12 icons — 11 existing + 1 NEW in v11)
| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `shield` | `sage` | Security/safety shield with checkmark | Certified safety, invariant guard |
| `check_cert` | `sage` | Formal certificate rosette seal | Mathematical proof, error-bound certificate |
| `lock` | `teal` | Padlock with keyhole | MVCC snapshot lock, epoch guard |
| `epoch_fence` | `coral` | Vertical barrier wall with release/acquire arrows | Memory fence, version fencing, DAG barrier |
| `target` | `blue` | Concentric bullseye | Accuracy SLA, latency/roofline target |
| `magnifier` | `indigo` | Inspection lens with verified check | Automated property examiner, profiler |
| `gauge_perf` | `teal` | Half-circle speedometer dial | Roofline throughput, SLA dashboard |
| `alert` | `red` | Caution triangle with exclamation | Drift warning, staleness, OOM hazard |
| `clock` | `slate` | Clean analog clock dial | Latency, TTFT, temporal window |
| `chart_mini` | `blue` | 3-bar ascending histogram | Telemetry, distribution statistics |
| `telemetry_pulse` | `bronze` | Monitor bezel with live ECG heartbeat pulse | Runtime statistics, telemetry feedback loop |
| `profiler_trace` *(NEW v11)* | `amber` | Framed staggered horizontal Gantt trace bars + highlight | Execution trace profiler, latency/straggler analysis |

---

## 2. Small Inline vs. Large Borderless Pictorial Icon Guide (Breaking "Box-itis"!)

Choose the **exact sizing tier and wrapper style** by semantic role:

| Visual Tier | Icon Size | Primitive | Wrapper Chrome | Best Semantic Roles |
| :--- | :--- | :--- | :--- | :--- |
| **1. Large Borderless Pictorial Tile** | **`28–44 px`** | `add_icon_tile(...)`, `add_actor_node(...)` | **None** (`fill="none", stroke="none"`) inside an open `add_split_stage(...)` | Multimodal data (`audio_note`, `image_frame`, `video_cam`, `table_grid`), storage/catalog backends (`table_analytics`, `cloud_upload`, `catalog_list`, `lsm_tree`), query planner anchor (`db_search`), external users/sources |
| **2. Tinted Portrait Container Slot** | **`30–36 px`** | `add_icon_tile(..., fill=P["teal_lt"], stroke=P["teal_dk"])` | Soft vertical tint, **NO inner grey icon-well** | Replicated compute pods (`container_cube`, `microvm_sandbox` inside `add_stacked_container`), hardware rail tiers (`add_hardware_rail`) |
| **3. Multi-Icon Modality Strip** | **`24–28 px`** | `add_icon_tile(..., icons=[("audio_note","blue"), ("image_frame","amber"), ("video_cam","coral")])` | Optional light rounded group pill, **NO per-icon sub-boxes** | Heterogeneous multimodal inputs (`Multimodal Data`), multi-codec/multi-format bundles |
| **4. Compact Inline Module / Lifeline Actor** | **`16–22 px`** | `add_icon_card(...)`, `add_accent_callout(...)`, `add_sequence_diagram(actors=...)` | Clean card + left duotone well or sequence header pill | Distinct compute engines (`add_icon_card <= 50%` of actors) and RPC protocol actors (`switch`, `scheduler`, `server_node`, `gpu_card` in [`ex4(a)`](../examples/ex4_protocol_and_memory_map.png)) |
| **5. Header-Band Emblem** | **`14–16 px`** | `add_titled_group(..., icon=...)` | Inline left header badge | Explicit swimlanes or paired `(a)/(b)` panel headers (`live_migrate`, `page_table`, `radix_tree`) |

### Four Rules of Thumb for High-Craft Iconography
1. **Default to Borderless Pictorial Tiles for Data, Storage & Infrastructure**: Inside an `add_split_stage(...)` with a dashed internal divider, 3 borderless `32 px` tiles communicate tiers twice as fast and with half the visual noise of 3 nested boxes.
2. **Never Substitute Wrong Metaphors**: Use the exact domain pictogram — e.g., `lsm_tree` (NOT `btree_index`) for LSM/MergeTree, `radix_tree` for prefix tries, `bloom_filter` (NOT `funnel`) for Bloom probes, `page_table` for V→P mappings, `evict_trash` (NOT `recycle`) for admission/eviction drops, `microvm_sandbox` for KVM/MicroVMs, `simd_lanes` (NOT `tensor_core`) for 1D SIMD vectors, `cxl_switch`/`nvlink_fabric` for hardware interconnects.
3. **Never Float Orphan Micro-Icons Above Boxes**: Either anchor an icon cleanly inside a component (`add_icon_card`, `add_titled_group`, `add_sequence_diagram`) OR let a bold `28–44 px` pictorial tile stand cleanly on its own (`add_icon_tile`, `add_actor_node`).
4. **Sync Accents Across the Whole Paper (`6 Themes × 12 Families`)**: Pass `icon_accent="blue"|"teal"|"sage"|"amber"|"coral"|"red"|"indigo"|"plum"|"cyan"|"olive"|"bronze"|"slate"` so every icon shifts atomically with `set_paper_theme(...)` and harmonizes seamlessly with both your Draw.io stage fills and your Matplotlib experimental plots.

---

## 3. Programmatic API Reference (`scripts/icon_library.py`)

```python
from icon_library import (
    ICON_CATALOG,        # Dict[str, Tuple[category, default_accent, short_label]] (111 icons)
    ICON_META,           # Alias for ICON_CATALOG
    ICON_CATEGORIES,     # List[str] of all 9 categories in gallery display order
    ICON_CATEGORY_META,  # Dict[str, Tuple[header_accent, representative_icon]]
    list_icons,          # list_icons(category=None) -> List[str]
    render_icon,         # render_icon(name, accent=None) -> pure-vector 32x32 SVG string
    build_default_icons, # Dict[str, str] for all 111 icons in active paper theme
)
```
