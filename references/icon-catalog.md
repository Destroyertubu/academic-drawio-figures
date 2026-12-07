# v17 Academic Print & Morandi Duotone Icon Catalog (143 Icons, 11 Categories)

Visual specimen sheets:
- **v17 Fine-Line AI Mechanism & Neuro-Cognitive Icons (`12` NEW in Category 11)**: extends the v14 academic-print icon style (`0.85–1.05 px` dark charcoal ink, `0` `<text>`/`<image>`/`<filter>`, atomic whole-paper theming) to cortical brain alignment, cognitive hierarchies, sparse autoencoders, Grad-CAM attribution, ResNet/U-Net/CLIP/MoE topologies, linear hallucination probes, causal clamps, and Crameri CVD verification ([examples/v17_neurocogmap_cognitive_composite.png](../examples/v17_neurocogmap_cognitive_composite.png), [examples/v17_classic_ai_and_moe_da.png](../examples/v17_classic_ai_and_moe_da.png)).
- **v14 Fine-Line Academic Print Showcases**: inspect [examples/v14_icon_gallery.png](../examples/v14_icon_gallery.png) (editable XML: [examples/v14_icon_gallery.drawio](../examples/v14_icon_gallery.drawio)) showcasing all **20 v14 stacked & geometric scientific icons** + live `make_stacked_layer_svg()` variants, and [examples/v14_borderless_showcase.png](../examples/v14_borderless_showcase.png) ([.drawio](../examples/v14_borderless_showcase.drawio)) demonstrating the borderless + stacked + anti-cartoon OSDI/SIGMOD/VLDB academic print style (**18/18 Draw.io gates PASS, `cartoon_score=0`, `pdf_images=0`**).
- **Full v11–v12 Catalog & Reference Examples**: inspect [examples/icon_gallery.png](../examples/icon_gallery.png) ([.drawio](../examples/icon_gallery.drawio)), [examples/theme_gallery.png](../examples/theme_gallery.png) (6 whole-paper themes × 12 color families), and worked architecture & mechanism references [examples/ex1_llm_serving_arch.png](../examples/ex1_llm_serving_arch.png), [examples/ex2_query_format_pipeline.png](../examples/ex2_query_format_pipeline.png), [examples/ex3_multimodal_platform_arch.png](../examples/ex3_multimodal_platform_arch.png), [examples/ex4_protocol_and_memory_map.png](../examples/ex4_protocol_and_memory_map.png), and [examples/ex5_timeline_and_code_dag.png](../examples/ex5_timeline_and_code_dag.png).

Every icon in `scripts/icon_library.py` (`ICON_CATALOG` / `ICON_META`, `V14_NEW_ICONS`, `V17_NEW_ICONS`, `ICON_CATEGORIES`, `ICON_CATEGORY_META`) is a **32×32 pure-vector SVG** engineered for publication-grade academic print clarity:
- **Zero rasters / zero font drift**: `0` `<image>`, `0` `<pattern>`, `0` `<filter>`, `0` `<mask>`, and `0` `<text>` elements across all `143` icons (stress-tested across `143 × 6 themes × 12 accents = 10,296` SVGs with `0` XML/raster/palette errors; pure vector PDF output with `/Subtype /Image == 0`).
- **v14–v17 Authentic Academic Print Style (Categories 10–11 & `make_stacked_layer_svg`)**: calibrated against accepted OSDI 2025/2026, SIGMOD, VLDB, ICDE, NeurIPS, ICML, and Nature Communications figures (`references/anti-cartoon-aesthetic-calibration.md`). Uses crisp **`0.80–1.05 px` dark charcoal ink linework**, sharp mitered geometry (`rx=0`, butt caps), and predominantly white/ultra-light fills (`W` / `LT`) with restrained single-hue semantic highlights — completely eliminating puffy rounded clipart / SaaS-app aesthetics.
- **Zero hardcoded hexes — atomic whole-paper theming**: every icon inherits `set_paper_theme(...)` automatically across all **6 curated whole-paper themes** (`morandi_sigmod`, `nordic_slate`, `editorial_nature`, `botanical_earth`, `mineral_vermeer`, `okabe_calm`) × **12 harmonious color families** (`blue`, `teal`, `sage`, `amber`, `coral`, `red`, `indigo`, `plum`, `cyan`, `olive`, `bronze`, `slate`) via `render_icon(name, accent=...)`, `add_icon(...)`, `add_icon_tile(...)`, `add_stacked_module(..., icon=...)`, `add_actor_node(...)`, and `add_sequence_diagram(...)`.
- **100% backward compatible**: preserves all `111` v11 icons across Categories 1–9 and all `20` v14 stacked scientific icons in Category 10, adding **`12` brand-new v17 AI Mechanism & Neuro-Cognitive icons** in Category 11 (**`143` icons total across `11` categories**), plus the parametric **`make_stacked_layer_svg(...)`** synthesizer and zero-dependency **`scripts/fetch_iconify_svg.py`** open-source fetcher.

---

## 1. Complete 143-Icon Directory (11 Domain Categories)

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

### 10. Scientific & Stacked Composites (20 NEW in v14 — Fine-Line Academic Print Style)
> All 20 icons below are rendered with `_wrap32_print` (`0.80–1.05 px` dark charcoal ink, sharp `rx=0` geometry, mitered corners, restrained white/ultra-light fills) and verified visually in [examples/v14_icon_gallery.png](../examples/v14_icon_gallery.png).

| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `neural_net` *(NEW v14)* | `blue` | Fine-line 3-layer MLP graph topology (`3 → 4 → 2` nodes) | Neural network model, MLP / inference query actor |
| `gnn_graph` *(NEW v14)* | `indigo` | Technical node-edge graph with highlighted 2-hop path | Graph neural network (GNN), message-passing propagation |
| `attention_matrix` *(NEW v14)* | `blue` | Crisp 4×4 causal lower-triangular matrix + hatched mask | Causal self-attention, FlashAttention, sparse mask kernel |
| `transformer_stack` *(NEW v14)* | `indigo` | 3 sharp offset stacked Transformer layers + residual bypass | Multi-layer LLM decoder/encoder stack (`L0..L31`) |
| `moe_experts_stack` *(NEW v14)* | `amber` | Top router diamond fanning to 3 offset stacked expert FFNs | Mixture-of-Experts (MoE) routing & sparse expert pool |
| `gpu_chip` *(NEW v14)* | `blue` | Fine-pin QFP silicon die with crisp 4×4 SM/Core array | Streaming Multiprocessor (SM) array, GPU die schematic |
| `gpu_card_stack` *(NEW v14)* | `plum` | 3 offset PCIe GPU blades + top NVLink bridge + twin impellers | Multi-GPU node, NVLink-connected PCIe accelerator stack |
| `simd_register_stack` *(NEW v14)* | `teal` | Stacked dual 512-bit SIMD register banks + 4 downward lanes | AVX-512 / SVE vectorized SIMD register file & execution |
| `mma_tile_3d` *(NEW v14)* | `blue` | Isometric 3D `A × B → C` cube with 2×2 tile subdivisions | Tensor Core MMA (`16×16` / `wgmma`) hardware tile |
| `tensor_stack` *(NEW v14)* | `blue` | 4 crisp isometric stacked 2D matrix slices + top 2×2 grid | High-rank 3D/4D tensor, batched KV/weight tensor cube |
| `kv_cache_pages` *(NEW v14)* | `teal` | 3 sharp offset paged blocks with `K|V` split band & slot rules | PagedAttention KV cache pages, HBM resident KV slabs |
| `hbm_stack` *(NEW v14)* | `cyan` | Vertical 4-die 3D HBM tower + logic base + TSV micro-vias | HBM3e 3D memory stack, on-package high-bandwidth tier |
| `nvme_ssd_stack` *(NEW v14)* | `coral` | 3 stacked NVMe drive bays with sharp NAND packages & status | PCIe Gen5 NVMe SSD array, tiered flash storage backend |
| `bit_planes` *(NEW v14)* | `indigo` | 4 isometric bit-plane wafers bisected by dashed progressive cut | Progressive bit-plane float storage (`E+M0..1` vs. `M2..3`) |
| `checkpoint_delta` *(NEW v14)* | `bronze` | 3 offset snapshot plates + clean engineering XOR (`⊕`) reticle | Incremental / delta model checkpoints, XOR state snapshots |
| `embedding_space` *(NEW v14)* | `indigo` | 3D isometric coordinate axes + dashed cluster hull + query ray | High-dimensional latent embedding space, semantic projection |
| `vector_index` *(NEW v14)* | `blue` | Dashed k-NN search radius ball + precision cross-hair + dots | Vector database index (IVF/HNSW/DiskANN), metric k-NN search |
| `bplus_tree` *(NEW v14)* | `teal` | Textbook sharp B+-tree (`1 → 2 → 3`) with horizontal leaf chain | Ordered B+-tree index, sharded page directory map |
| `page_pool` *(NEW v14)* | `amber` | Framed 3×3 slotted buffer pool (pinned, active, dashed free) | Slotted page pool, CXL/DRAM pinned frame allocator |
| `chained_hash_buckets` *(NEW v14)* | `blue` | Vertical 4-bucket directory spine + sharp overflow chains | Chained hash index, bucketed KV directory table |

### 11. AI Mechanisms & Neuro-Cognitive (12 NEW in v17 — `信·达·雅` Fine-Line Academic Print Style)
> All 12 icons below are rendered with `_wrap32_print` (`0.85–1.05 px` dark charcoal ink, `0` `<text>`/`<image>`/`<filter>`, sharp scientific contours, restrained single-hue semantic fills) for NeurIPS/ICML/ICLR/CVPR and Nature/Science Communications AI & cognitive-neuroscience schematics.

| Icon Name | Default Accent | Visual Motif | Recommended Use |
| :--- | :--- | :--- | :--- |
| `cortical_brain_lateral` *(NEW v17)* | `indigo` | Lateral human cerebral cortex with frontal, parietal, temporal parcels & Sylvian fissure | Human brain alignment, cortical encoding/decoding, NeuroCogMap lateral parcels |
| `cortical_brain_medial` *(NEW v17)* | `teal` | Midsagittal medial hemisphere with corpus callosum C-arch, cingulate band & calcarine sulcus | Medial cortical / limbic / cingulate functional mapping (`NeuroCogMap Fig. 5`) |
| `cognitive_hierarchy` *(NEW v17)* | `indigo` | 3-tier orthogonal cognitive taxonomy dendrogram over dashed functional domain bracket | Hierarchical cognitive partitioning, functional ontology & cluster trees |
| `sae_dictionary` *(NEW v17)* | `blue` | Dense hidden vector fanning into overcomplete sparse dictionary (`2/7` active monosemantic slots) | Sparse Autoencoder (SAE), mechanistic dictionary learning, monosemantic features |
| `feature_attribution_heatmap` *(NEW v17)* | `coral` | Framed spatial grid with concentric iso-attribution contours & peak reticle | Grad-CAM, saliency / integrated-gradients attribution, receptive-field localization |
| `residual_skip_block` *(NEW v17)* | `blue` | Two stacked weight layers bypassed by smooth curved identity shortcut into `⊕` | ResNet residual block (`He et al. Fig. 2`), skip-connection backbone motif |
| `unet_skip_topology` *(NEW v17)* | `teal` | Symmetric U-shaped multi-scale volume bars linked by horizontal dashed copy-and-crop skips | U-Net encoder-decoder contraction/expansion & multi-scale skip architectures |
| `contrastive_pair_matrix` *(NEW v17)* | `blue` | Top/left modality token headers framing `4×4` inner-product grid with emphasized diagonal | CLIP contrastive pre-training (`I_i · T_j`), cross-modal similarity alignment |
| `router_gate_top_k` *(NEW v17)* | `amber` | Token block -> gating router -> weighted top-2 beams + pruned dashed idle expert traces | Sparse MoE top-k gating, expert specialization vs. routing collapse (`NeurIPS Oral MoE`) |
| `hallucination_probe` *(NEW v17)* | `coral` | Linear probe hyperplane + normal vector separating grounded states from hallucination outliers | Linear probe diagnostics, representation truthfulness & hallucination detection (`信`) |
| `causal_intervention_clamp` *(NEW v17)* | `plum` | Precision caliper clamp locking mediator `h` (`do(h)`), severing upstream `z -×-> h` | Causal activation patching, `do(h)` clamping, mechanistic steering verification (`信`) |
| `cvd_prism_check` *(NEW v17)* | `teal` | Optical prism dispersing ray into monotonic 4-step luminance colorbar + linear `L*` ramp | Crameri perceptual uniformity & Deuteranopia/Protanopia/Grayscale CVD audit (`雅`) |

---

## 2. Three-Tier Scientific Icon Sourcing Workflow (v14)

Use an icon only when it improves recognition, paired with a short label. The three routes are options: native geometric composition may precede online acquisition. Follow the user's network scope and record external source/license details; these choices do not guarantee rendering fidelity. See [semantic review and rendering](semantic-review-and-rendering.md) and `references/icon-sources-and-tool-comparison.md`.

1. **Tier 1 — Local Built-In Library (Default, Zero Network)**: Pick from the **`143` icons in `scripts/icon_library.py`**. Prefer **Category 10 (`V14_NEW_ICONS`)** and **Category 11 (`V17_NEW_ICONS`)** for new OSDI/SIGMOD/VLDB/MLSys/NeurIPS/Nature architecture & cognitive figures — they natively match `get_academic_print_style()` (`0.85–1.05 px` dark charcoal ink, `rx=0`).
2. **Tier 2 — Optional Open-Source SVG Acquisition (`scripts/fetch_iconify_svg.py`)**: If no suitable local icon or simple native composition exists, search/fetch within the user's scope and retain source/license records. The following commands are examples, not automatic actions; private manuscript upload is unnecessary:
   ```bash
   # Search fine-line engineering collections (defaults to carbon,ph,lucide,tabler)
   python3 scripts/fetch_iconify_svg.py --search "cpu" --prefix carbon,ph,lucide,tabler,mdi --limit 8

   # Fetch, sanitize (<script>/<image>/on* stripped), thin stroke to 1.15px, recolor to paper theme,
   # and emit a ready-to-paste Draw.io style string (`data:image/svg+xml,<base64>`)
   python3 scripts/fetch_iconify_svg.py --fetch lucide:cpu --theme morandi_sigmod --role primary --drawio-style
   python3 scripts/fetch_iconify_svg.py --fetch carbon:machine-learning-model --theme morandi_sigmod --role ink --out ml.svg
   python3 scripts/fetch_iconify_svg.py --fetch tabler:database --theme okabe_calm --role secondary --stroke-width 1.15
   ```
   - **Zero external dependencies**: pure Python 3 stdlib (`urllib`, `json`, `xml.etree.ElementTree`, `base64`).
   - **Offline-resilient**: if offline or blocked, exits with code `2` and prints keyword-matched local `icon_library.py` alternatives + `make_stacked_layer_svg` guidance.
   - **Pass directly into `DrawioBuilder`**: `resolve_icon_svg(...)` accepts the raw sanitized SVG string returned by `fetch_iconify_svg(...)` directly as `icon=<svg_str>` on `add_icon`, `add_icon_tile`, and `add_stacked_module`!
3. **Tier 3 — Local Native Composition and Stack Synthesis**: May precede Tier 2. Build a small graph/network from nodes and edges, vector data from a grid, or a device/storage symbol from a few native shapes; group parts that must move together. Use `add_stacked_module(...)` for layers or replicas. `make_stacked_layer_svg(layers=2..4, shape="rect"|"iso", ...)` remains an SVG alternative (see Section 4), not the only fallback. A stack does not imply execution order.

An SVG embedded with `add_icon` is a scalable image cell whose internal paths are not separately editable native draw.io cells. Choose native geometry when individual elements must be edited or connected.

---

## 3. Small Inline vs. Large Borderless Pictorial Icon Guide (Anti-Box-itis & Anti-Cartoon)

Choose the **exact sizing tier and wrapper style** by semantic role (preferring v14 borderless/sharp print containers over rounded dashboard cards):

| Visual Tier | Icon Size | Primitive | Wrapper Chrome | Best Semantic Roles |
| :--- | :--- | :--- | :--- | :--- |
| **1. Large Borderless Pictorial Tile** | **`26–36 px`** | `add_icon_tile(...)`, `add_actor_node(...)` | **None** (`fill="none", stroke="none"`) inside `add_borderless_zone(...)` | Query/workload actors (`neural_net`, `embedding_space`), silicon schematics (`gpu_chip`, `mma_tile_3d`), progressive memory metaphors (`bit_planes`, `tensor_stack`) |
| **2. Sharp Stacked Module Icon** | **`20–22 px`** | `add_stacked_module(..., icon=..., arc_size=0, stroke_width=0.85)` | Crisp `0.85 px` offset stacked plates (`layers=2..4`), **NO colored dashboard banner** | Multi-layer Transformers (`transformer_stack`), MoE experts (`moe_experts_stack`), paged KV slabs (`kv_cache_pages`), NVMe arrays (`nvme_ssd_stack`), B+-tree directories (`bplus_tree`) |
| **3. Multi-Icon Hardware / Modality Pair** | **`24–28 px`** | `add_icon_tile(..., icons=[("gpu_chip","blue"), ("mma_tile_3d","blue")])` | Borderless pair, **NO per-icon sub-boxes** | Paired silicon units (`SM + Tensor MMA`), heterogeneous multimodal inputs |
| **4. Compact Inline Print Card / Lifeline** | **`18–22 px`** | Sharp `rounded=0` print card (`0.85 px` charcoal stroke), `add_sequence_diagram(actors=...)` | Pure white or ultra-light tint, **NO grey rounded icon-well** | Distinct operators (`attention_matrix`, `vector_index`, `page_pool`, `checkpoint_delta`) and RPC lifelines |
| **5. Clean Section Header (NO Header Icon)** | **`0 px` (Text Only)** | `add_clean_section_header(..., rule="bottom", rule_width=0.85)` | Pure typographic heading + thin hairline rule | Top-level stage/zone headers — **NEVER use rounded colored SaaS banners with header icons** (flagged by Gate 16 `cartoon_look_warning`!) |

### Four Rules of Thumb for High-Craft Academic Print Iconography
1. **Default to Fine-Line Ink + Borderless Zones**: Pair Category 10 fine-line icons (`0.80–1.05 px` ink) with `add_borderless_zone(..., arc_size=0)` and `add_divider_line(...)` — eliminating both box-in-box clutter (Gate 15) and cartoonish rounded sticker styling (Gate 16).
2. **Never Substitute Wrong Metaphors**: Use exact domain schematics — `neural_net` / `gnn_graph` for graph topologies, `attention_matrix` for causal matrices, `bit_planes` for progressive float layouts, `hbm_stack` for 3D DRAM + TSVs, `bplus_tree` vs. `lsm_tree` vs. `chained_hash_buckets` vs. `vector_index` for exact index structures.
3. **Never Float Orphan Micro-Icons or Use Puffy Emoji Badges**: Anchor icons cleanly inside sharp modules (`add_stacked_module`, print card) or let `26–36 px` borderless schematics stand cleanly with a Regular-weight caption; never draw `★`, `✓`, `✗`, `⚡`, or puffy colored circular stickers.
4. **Sync Accents Strictly (`<= 2` Hues per Diagram)**: Use `get_academic_print_style("steel_coral")` (or `"teal_amber"`, `"mono_blue"`) so icons, zones, and Matplotlib plots share one unified `palette_themes.py` theme with `100%` harmony match and `0` contrast shock.

---

## 4. Programmatic API Reference (`icon_library.py` & `fetch_iconify_svg.py`)

```python
from icon_library import (
    ICON_CATALOG,           # Dict[str, Tuple[category, default_accent, short_label]] (143 icons)
    ICON_META,              # Alias for ICON_CATALOG
    V14_NEW_ICONS,          # Tuple of 20 v14 fine-line academic-print scientific icon names
    V17_NEW_ICONS,          # Tuple of 12 v17 fine-line AI mechanism & neuro-cognitive icon names
    ICON_CATEGORIES,        # List[str] of all 11 categories in gallery display order
    ICON_CATEGORY_META,     # Dict[str, Tuple[header_accent, representative_icon]]
    list_icons,             # list_icons(category=None) -> List[str]
    render_icon,            # render_icon(name, accent=None) -> pure-vector 32x32 SVG string
    make_stacked_layer_svg, # Parametric 2-4 layer offset rect/iso pure-vector stack synthesizer
    build_default_icons,    # Dict[str, str] for all 143 icons in active paper theme
)

from fetch_iconify_svg import (
    search_iconify,           # search_iconify("cpu", prefixes=("carbon","ph","lucide","tabler")) -> List[str]
    fetch_iconify_svg,        # fetch_iconify_svg("lucide:cpu", theme="morandi_sigmod", role="ink") -> pure-vector SVG
    sanitize_and_recolor_svg, # Strip unsafe/raster tags, recolor hex, normalize stroke_width=1.15
    svg_to_drawio_style,      # Emit Draw.io `shape=image;...;image=data:image/svg+xml,<base64>;`
    suggest_local_icons,      # Keyword-matched offline fallback suggestions from ICON_CATALOG
)
```
