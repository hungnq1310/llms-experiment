# vLLM Complete Configuration Reference

Tất cả các tùy chọn cấu hình vLLM.

## Tổng quan

vLLM có 3 cấp độ cấu hình (ưu tiên từ cao đến thấp):
1. **Request parameters** - API request parameters
2. **Engine arguments** - CLI arguments
3. **Environment variables** - Environment variables

---

## 1. Engine Arguments (CLI)

**Tổng cộng: ~200+ arguments**

### 1.1 Model Configuration

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--model` | str | Required | Model path or HuggingFace model ID |
| `--served-model-name` | str/list | None | Custom model name for API response |
| `--tokenizer` | str | None | Custom tokenizer path |
| `--tokenizer-mode` | str | auto | Tokenizer mode: auto, mistral |
| `--tokenizer-revision` | str | None | Tokenizer revision |
| `--trust-remote-code` | bool | False | Trust remote code from model |
| `--dtype` | str | auto | Model data type: auto, half, bfloat16, float32 |
| `--max-model-len` | int | auto | Maximum model length |
| `--revision` | str | None | Model revision |
| `--code-revision` | str | None | Code revision |
| `--hf-config-path` | str | None | HuggingFace config path |
| `--hf-overrides` | dict | None | Override config.json values |
| `--hf-token` | str | None | HuggingFace authentication token |
| `--config-format` | str | None | Config format: hf, mistral, deepseek |
| `--runner` | str | auto | Model runner: auto, generate, pooling, draft |
| `--convert` | str | auto | Convert checkpoint format |
| `--model-impl` | str | None | Model implementation override |
| `--seed` | int | 0 | Random seed |
| `--override-generation-config` | dict | None | Override generation config |
| `--generation-config` | str | None | Generation config file |
| `--pooler-config` | dict | None | Pooler configuration |
| `--enable-sleep-mode` | bool | False | Enable sleep mode |
| `--enable-cumem-allocator` | bool | False | Enable CUmem allocator |
| `--override-attention-dtype` | str | None | Override attention dtype |
| `--logits-processors` | list | None | Custom logits processors |
| `--skip-tokenizer-init` | bool | False | Skip tokenizer initialization |
| `--enable-prompt-embeds` | bool | False | Enable prompt embeddings |
| `--io-processor-plugin` | str | None | I/O processor plugin |
| `--renderer-num-workers` | int | 1 | Renderer number of workers |

### 1.2 Quantization

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--quantization` | str | None | Quantization: awq, gptq, fp8, fp8_per_tensor, fp8_per_block, mxfp8, bitsandbytes |
| `--quantization-config` | dict | None | Advanced quantization config |
| `--allow-deprecated-quantization` | bool | False | Allow deprecated quantization |

### 1.3 Cache & Memory

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--gpu-memory-utilization` | float | 0.92 | GPU memory fraction (0-1) |
| `--kv-cache-dtype` | str | auto | KV cache dtype: auto, fp8, fp8_e5m2, bfloat16, float16, turboquant_k8v4, turboquant_4bit_nc, nvfp4 |
| `--kv-cache-memory-bytes` | int | None | Exact KV cache size in bytes |
| `--block-size` | int | 16 | PagedAttention block size |
| `--enable-prefix-caching` | bool | auto | Enable prefix caching |
| `--prefix-caching-hash-algo` | str | sha256 | Hash algo: sha256, sha256_cbor, xxhash, xxhash_cbor |
| `--calculate-kv-scales` | bool | False | Calculate KV scales for FP8 |
| `--kv-cache-dtype-skip-layers` | list | [] | Layers to skip KV quantization |
| `--kv-sharing-fast-prefill` | bool | False | Enable KV sharing fast prefill |
| `--kv-offloading-size` | float | None | KV offload buffer size (GiB) |
| `--kv-offloading-backend` | str | native | KV offload backend: native, lmcache |
| `--num-gpu-blocks-override` | int | None | Override number of GPU blocks |

### 1.4 Scheduler Configuration

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--max-num-seqs` | int | 256/1024 | Maximum concurrent sequences |
| `--max-num-batched-tokens` | int | 2048/8192 | Maximum tokens per iteration |
| `--enable-chunked-prefill` | bool | auto | Enable chunked prefill |
| `--max-num-partial-prefills` | int | 1 | Max partial prefills per iteration |
| `--max-long-partial-prefills` | int | 1 | Max long partial prefills |
| `--long-prefill-token-threshold` | int | 0 | Long prefill token threshold |
| `--scheduling-policy` | str | fcfs | Scheduling policy: fcfs, priority |
| `--scheduler-cls` | str | None | Custom scheduler class |
| `--scheduler-reserve-full-isl` | bool | True | Reserve full input sequence length |
| `--disable-hybrid-kv-cache-manager` | bool | None | Disable hybrid KV cache manager |
| `--async-scheduling` | bool | None | Enable async scheduling |
| `--stream-interval` | int | 1 | Streaming interval (tokens) |
| `--disable-chunked-mm-input` | bool | False | Disable chunked multimodal input |

### 1.5 Parallelism

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--tensor-parallel-size`, `-tp` | int | 1 | Tensor parallelism degree |
| `--pipeline-parallel-size`, `-pp` | int | 1 | Pipeline parallelism degree |
| `--data-parallel-size`, `-dp` | int | 1 | Data parallelism degree |
| `--data-parallel-size-local`, `-dpl` | int | None | Local data parallelism degree |
| `--data-parallel-rank`, `-dpn` | int | None | Data parallel rank |
| `--data-parallel-start-rank`, `-dpr` | int | None | Data parallel start rank |
| `--data-parallel-address`, `-dpa` | str | None | Data parallel address |
| `--data-parallel-rpc-port`, `-dpp` | int | None | Data parallel RPC port |
| `--data-parallel-backend`, `-dpb` | str | mp | Data parallel backend: mp, ray |
| `--data-parallel-external-lb`, `-dpe` | bool | False | External load balancer mode |
| `--data-parallel-hybrid-lb`, `-dph` | bool | False | Hybrid load balancer mode |
| `--data-parallel-multi-port-external-lb` | bool | False | Multi-port external LB |
| `--distributed-executor-backend` | str | None | Distributed backend: ray, mp, uni, external_launcher |
| `--master-addr` | str | localhost | Master address |
| `--master-port` | int | 29500 | Master port |
| `--nnodes`, `-n` | int | 1 | Number of nodes |
| `--node-rank`, `-r` | int | 0 | Node rank |
| `--distributed-timeout-seconds` | int | None | Distributed timeout |
| `--cpu-distributed-timeout-seconds` | int | None | CPU distributed timeout |
| `--prefill-context-parallel-size`, `-pcp` | int | 1 | Prefill context parallelism |
| `--decode-context-parallel-size`, `-dcp` | int | 1 | Decode context parallelism |
| `--dcp-comm-backend` | str | ag_rs | DCP communication backend |
| `--dcp-kv-cache-interleave-size` | int | None | DCP KV cache interleave size |
| `--cp-kv-cache-interleave-size` | int | None | CP KV cache interleave size |
| `--disable-custom-all-reduce` | bool | False | Disable custom all-reduce |
| `--enable-expert-parallel`, `-ep` | bool | False | Enable expert parallelism |
| `--enable-ep-weight-filter` | bool | False | Enable EP weight filter |
| `--enable-eplb` | bool | False | Enable expert parallel load balancing |
| `--eplb-config` | dict | None | EPLB configuration |
| `--expert-placement-strategy` | str | linear | Expert placement: linear, round_robin |
| `--enable-dbo` | bool | False | Enable dual batch overlap |
| `--ubatch-size` | int | 0 | Micro batch size |
| `--dbo-decode-token-threshold` | int | None | DBO decode threshold |
| `--dbo-prefill-token-threshold` | int | None | DBO prefill threshold |
| `--disable-nccl-for-dp-synchronization` | bool | None | Disable NCCL for DP sync |
| `--max-parallel-loading-workers` | int | None | Max parallel loading workers |
| `--worker-cls` | str | None | Custom worker class |
| `--worker-extension-cls` | str | None | Worker extension class |

### 1.6 NUMA & CPU Binding

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--numa-bind` | bool | False | Enable NUMA binding |
| `--numa-bind-nodes` | list[int] | None | NUMA node mapping |
| `--numa-bind-cpus` | list[str] | None | CPU pinning per GPU |

### 1.7 Compilation & Optimization

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--enforce-eager` | bool | False | Disable CUDA graphs |
| `--cudagraph-capture-sizes` | list[int] | None | CUDA graph capture sizes |
| `--max-cudagraph-capture-size` | int | None | Max CUDA graph capture size |
| `--compilation-config`, `-cc` | dict | None | Compilation config |
| `--optimization-level` | str | auto | Optimization level: auto, O0, O1, O2, O3 |
| `--performance-mode` | str | auto | Performance mode: auto, latency, throughput |

### 1.8 MoE (Mixture of Experts)

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--moe-backend` | str | auto | MoE backend: auto, torch, fuse-native, fuse_marlin |
| `--linear-backend` | str | auto | Linear backend: auto, torch, fuse-marlin |
| `--all2all-backend` | str | allgather_reducescatter | All2All backend |
| `--enable-elastic-ep` | bool | False | Enable elastic EP |

### 1.9 LoRA (Low-Rank Adaptation)

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--enable-lora` | bool | False | Enable LoRA |
| `--max-loras` | int | 4 | Maximum LoRA adapters |
| `--max-lora-rank` | int | 8 | Maximum LoRA rank |
| `--lora-dtype` | dtype | None | LoRA dtype |
| `--max-cpu-loras` | int | None | Max CPU LoRA adapters |
| `--fully-sharded-loras` | bool | False | Fully sharded LoRA |
| `--lora-target-modules` | list | None | LoRA target modules |
| `--enable-tower-connector-lora` | bool | False | Enable tower connector LoRA |
| `--specialize-active-lora` | bool | False | Specialize active LoRA |
| `--enable-mixed-moe-lora-format` | bool | False | Enable mixed MoE LoRA |
| `--default-mm-loras` | dict | None | Default multimodal LoRA |

### 1.10 Multimodal

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--limit-mm-per-prompt` | dict | None | Limit multimodal items per prompt |
| `--mm-processor-kwargs` | dict | None | Multimodal processor kwargs |
| `--mm-processor-cache-gb` | float | 4 | Multimodal processor cache (GiB) |
| `--mm-processor-cache-type` | str | None | Cache type: lru, shm |
| `--mm-shm-cache-max-object-size-mb` | int | None | SHM cache max object size |
| `--mm-encoder-only` | bool | False | Encoder only mode |
| `--mm-encoder-tp-mode` | str | None | Encoder TP mode: linear, data |
| `--mm-encoder-attn-backend` | str | None | Encoder attention backend |
| `--mm-encoder-attn-dtype` | str | None | Encoder attention dtype |
| `--mm-tensor-ipc` | str | None | Multimodal tensor IPC |
| `--interleave-mm-strings` | bool | False | Interleave multimodal strings |
| `--video-pruning-rate` | float | None | Video pruning rate |
| `--language-model-only` | bool | False | Language model only |
| `--enable-mm-embeds` | bool | False | Enable multimodal embeddings |
| `--media-io-kwargs` | dict | None | Media I/O kwargs |
| `--skip-mm-profiling` | bool | False | Skip multimodal profiling |

### 1.11 Speculative Decoding

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--speculative-config`, `-sc` | dict | None | Speculative decoding config |
| `--spec-method` | str | None | Speculative method |
| `--spec-model` | str | None | Speculative draft model |
| `--spec-tokens` | int | None | Number of speculative tokens |

### 1.12 Attention Configuration

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--attention-backend` | str | auto | Attention backend |
| `--attention-config`, `-ac` | dict | None | Attention config |
| `--disable-sliding-window` | bool | False | Disable sliding window |
| `--disable-cascade-attn` | bool | False | Disable cascade attention |

### 1.13 Kernel & Operations

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--kernel-config` | dict | None | Kernel config |
| `--ir-op-priority` | dict | None | IR operation priority |
| `--enable-flashinfer-autotune` | bool | None | Enable FlashInfer autotune |

### 1.14 Mamba Configuration

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--mamba-backend` | str | TRITON | Mamba backend: TRITON, CUDA |
| `--enable-mamba-cache-stochastic-rounding` | bool | False | Enable stochastic rounding |
| `--mamba-cache-philox-rounds` | int | None | Stochastic rounding rounds |
| `--mamba-cache-dtype` | str | auto | Mamba cache dtype |
| `--mamba-ssm-cache-dtype` | str | auto | Mamba SSM cache dtype |
| `--mamba-cache-mode` | str | none | Mamba cache mode: all, align, none |
| `--mamba-block-size` | int | None | Mamba block size |

### 1.15 Observability & Profiling

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--enable-mfu-metrics` | bool | False | Enable MFU metrics |
| `--kv-cache-metrics` | bool | False | Enable KV cache metrics |
| `--kv-cache-metrics-sample` | float | None | KV cache metrics sample rate |
| `--cudagraph-metrics` | bool | False | Enable CUDA graph metrics |
| `--enable-layerwise-nvtx-tracing` | bool | False | Enable NVTX tracing |
| `--enable-logging-iteration-details` | bool | False | Enable iteration logging |
| `--otlp-traces-endpoint` | str | None | OTLP traces endpoint |
| `--collect-detailed-traces` | list | None | Detailed trace modules |
| `--show-hidden-metrics-for-version` | str | None | Show hidden metrics |

### 1.16 Model Loading

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--load-format` | str | auto | Load format: auto, pt, safetensors, npc, shardless, tensorizer, gguf, bitsandbytes |
| `--download-dir` | str | None | Download directory |
| `--safetensors-load-strategy` | str | auto | SafeTensors strategy: auto, fast, mostly_fast |
| `--safetensors-prefetch-num-threads` | int | None | Prefetch threads |
| `--safetensors-prefetch-block-size` | int | None | Prefetch block size |
| `--model-loader-extra-config` | dict | None | Extra loader config |
| `--ignore-patterns` | list | None | Ignore patterns |
| `--use-tqdm-on-load` | bool | True | Show progress on load |
| `--pt-load-map-location` | str/dict | None | PyTorch load map location |

### 1.17 Advanced Configuration

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--additional-config` | dict | None | Additional config |
| `--structured-outputs-config` | dict | None | Structured outputs config |
| `--reasoning-config` | dict | None | Reasoning config |
| `--reasoning-parser` | str | None | Reasoning parser |
| `--reasoning-parser-plugin` | str | None | Reasoning parser plugin |
| `--profiler-config` | dict | None | Profiler config |
| `--weight-transfer-config` | dict | None | Weight transfer config |
| `--kv-transfer-config` | dict | None | KV transfer config |
| `--kv-events-config` | dict | None | KV events config |
| `--ec-transfer-config` | dict | None | EC transfer config |
| `--disable-log-stats` | bool | False | Disable logging stats |
| `--aggregate-engine-logging` | bool | False | Aggregate engine logging |
| `--fail-on-environ-validation` | bool | False | Fail on env validation |
| `--shutdown-timeout` | int | 0 | Shutdown timeout (seconds) |
| `--gdn-prefill-backend` | str | None | GDN prefill backend |

---

## 2. Serve Arguments (OpenAI API)

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--config` | str | None | Config YAML file |
| `--headless` | bool | False | Headless mode |
| `--grpc` | bool | False | Launch gRPC server |
| `--api-server-count`, `-asc` | int | None | Number of API servers |
| `--host` | str | None | Server host |
| `--port` | int | 8000 | Server port |
| `--uvicorn-log-level` | str | info | Log level |
| `--disable-uvicorn-access-log` | bool | False | Disable access log |
| `--disable-access-log-for-endpoints` | str | None | Endpoints to exclude from log |
| `--allow-credentials` | bool | False | Allow credentials |
| `--allowed-origins` | list[str] | [*] | Allowed origins |
| `--allowed-methods` | list[str] | [*] | Allowed methods |
| `--allowed-headers` | list[str] | [*] | Allowed headers |
| `--api-key` | list[str] | None | API keys |
| `--ssl-keyfile` | str | None | SSL key file |
| `--ssl-certfile` | str | None | SSL cert file |
| `--ssl-ca-certs` | str | None | SSL CA certs |
| `--enable-ssl-refresh` | bool | False | Refresh SSL context |
| `--ssl-cert-reqs` | int | 0 | SSL cert requirements |
| `--ssl-ciphers` | str | None | SSL ciphers |
| `--root-path` | str | None | Root path |
| `--middleware` | list[str] | [] | ASGI middleware |
| `--enable-request-id-headers` | bool | False | Add X-Request-ID header |
| `--disable-fastapi-docs` | bool | False | Disable OpenAPI docs |
| `--h11-max-incomplete-event-size` | int | 4194304 | Max incomplete event size |
| `--h11-max-header-count` | int | 256 | Max header count |
| `--enable-offline-docs` | bool | False | Enable offline docs |
| `--enable-flash-late-interaction` | bool | True | Enable flash late interaction |

### 2.1 Tool Calling

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--enable-auto-tool-choice` | bool | False | Enable auto tool choice |
| `--tool-call-parser` | str | None | Tool parser: hermes, mistral, pythonic, etc. |
| `--tool-parser-plugin` | str | "" | Tool parser plugin |
| `--tool-server` | str | None | Tool server address |
| `--exclude-tools-when-tool-choice-none` | bool | False | Exclude tools when tool_choice=none |

### 2.2 Logging & Observability

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--log-config-file` | str | None | Logging config file |
| `--max-log-len` | int | None | Max log length |
| `--enable-prompt-tokens-details` | bool | False | Enable prompt tokens details |
| `--enable-server-load-tracking` | bool | False | Enable load tracking |
| `--enable-force-include-usage` | bool | False | Force include usage |
| `--enable-tokenizer-info-endpoint` | bool | False | Enable tokenizer info |
| `--enable-log-requests` | bool | False | Enable request logging |
| `--enable-log-outputs` | bool | False | Enable output logging |
| `--enable-log-deltas` | bool | True | Enable delta logging |
| `--log-error-stack` | bool | False | Log error stack |

### 2.3 Chat Template

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--chat-template` | str | None | Chat template file or string |
| `--chat-template-content-format` | str | auto | Content format: auto, string, openai |
| `--trust-request-chat-template` | bool | False | Trust request chat template |
| `--default-chat-template-kwargs` | dict | None | Default template kwargs |
| `--response-role` | str | assistant | Response role |
| `--return-tokens-as-token-ids` | bool | False | Return tokens as IDs |

### 2.4 Tokens Mode

| Argument | Type | Default | Description |
|----------|------|---------|-------------|
| `--tokens-only` | bool | False | Tokens only mode |
| `--fingerprint-mode` | str | full | Fingerprint mode: full, hash, custom, none |
| `--fingerprint-value` | str | None | Custom fingerprint value |

---

## 3. Environment Variables

**Tổng cộng: ~200+ environment variables**

### 3.1 Installation & Build

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_TARGET_DEVICE` | cuda | Target device: cuda, rocm, cpu |
| `VLLM_MAIN_CUDA_VERSION` | 13.0 | CUDA version |
| `VLLM_PRECOMPILED_WHEEL_LOCATION` | None | Precompiled wheel location |
| `VLLM_USE_PRECOMPILED` | auto | Use precompiled wheels |

### 3.2 Performance

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_USE_RUST_FRONTEND` | 0 | Use Rust frontend |
| `VLLM_RUST_FRONTEND_PATH` | auto | Rust frontend path |
| `VLLM_USE_FASTOKENS` | 0 | Use fastokens backend |
| `VLLM_USE_DEEP_GEMM` | 0 | Use DeepSpeed GEMM |
| `VLLM_MOE_USE_DEEP_GEMM` | 0 | Use DeepSpeed GEMM for MoE |
| `VLLM_USE_TRITON_AWQ` | 0 | Use Triton AWQ |
| `VLLM_USE_FBGEMM` | 0 | Use FBGEMM |
| `VLLM_FLOAT32_MATMUL_PRECISION` | highest | Float32 matmul precision |
| `VLLM_ATTENTION_BACKEND` | auto | Attention backend |
| `VLLM_CPU_OMP_THREADS_BIND` | auto | CPU OMP threads binding |

### 3.3 Memory

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_CPU_KVCACHE_SPACE` | 4G | CPU KV cache space |
| `VLLM_USE_SIMPLE_KV_OFFLOAD` | 0 | Use simple KV offload |
| `VLLM_WEIGHT_OFFLOADING_DISABLE_PIN_MEMORY` | 0 | Disable pin memory for weight offloading |
| `VLLM_WEIGHT_OFFLOADING_DISABLE_UVA` | 0 | Disable UVA for weight offloading |

### 3.4 Multi-Modal

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_MEDIA_CACHE` | None | Media cache directory |
| `VLLM_MEDIA_CACHE_MAX_SIZE_MB` | None | Max media cache size |
| `VLLM_MEDIA_CACHE_TTL_HOURS` | None | Media cache TTL |
| `VLLM_MEDIA_CONNECTOR` | None | Media connector |
| `VLLM_MEDIA_LOADING_THREAD_COUNT` | 8 | Media loading threads |
| `VLLM_IMAGE_FETCH_TIMEOUT` | 5 | Image fetch timeout (seconds) |
| `VLLM_VIDEO_FETCH_TIMEOUT` | 30 | Video fetch timeout (seconds) |
| `VLLM_AUDIO_FETCH_TIMEOUT` | 30 | Audio fetch timeout (seconds) |
| `VLLM_MAX_AUDIO_CLIP_FILESIZE_MB` | 500 | Max audio clip size |
| `VLLM_VIDEO_LOADER_BACKEND` | None | Video loader backend |

### 3.5 Logging

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_LOGGING_LEVEL` | INFO | Logging level |
| `VLLM_LOGGING_CONFIG_PATH` | None | Logging config path |
| `VLLM_CONFIGURE_LOGGING` | 1 | Configure logging |
| `VLLM_LOGGING_COLOR` | 1 | Colored logging |
| `VLLM_LOGGING_PREFIX` | None | Logging prefix |
| `VLLM_LOGGING_STREAM` | None | Logging stream |
| `VLLM_DISABLE_LOG_LOGO` | 0 | Disable log logo |
| `VLLM_LOG_MODEL_INSPECTION` | 0 | Log model inspection |
| `VLLM_LOG_STATS_INTERVAL` | None | Log stats interval |
| `VLLM_LOG_BATCHSIZE_INTERVAL` | None | Log batch size interval |
| `VLLM_TRACE_FUNCTION` | None | Trace function |

### 3.6 Debugging

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_DEBUG_DUMP_PATH` | None | Debug dump path |
| `VLLM_DEBUG_WORKSPACE` | None | Debug workspace |
| `VLLM_DEBUG_MFU_METRICS` | 0 | Debug MFU metrics |
| `VLLM_DEBUG_LOG_API_SERVER_RESPONSE` | 0 | Log API responses |
| `VLLM_SERVER_DEV_MODE` | 0 | Server dev mode |
| `VLLM_PATTERN_MATCH_DEBUG` | 0 | Pattern match debug |
| `VLLM_ENABLE_CUDAGRAPH_GC` | 0 | Enable CUDA graph GC |
| `VLLM_GC_DEBUG` | 0 | GC debug |

### 3.7 Networking

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_HOST_IP` | 127.0.0.1 | Internal host IP |
| `VLLM_PORT` | None | Internal port |
| `VLLM_LOOPBACK_IP` | 127.0.0.1 | Loopback IP |
| `VLLM_RPC_BASE_PATH` | None | RPC base path |
| `VLLM_RPC_TIMEOUT` | None | RPC timeout |

### 3.8 Distributed

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_DP_MASTER_IP` | 127.0.0.1 | DP master IP |
| `VLLM_DP_MASTER_PORT` | 29500 | DP master port |
| `VLLM_DP_RANK` | 0 | DP rank |
| `VLLM_DP_SIZE` | 1 | DP size |
| `VLLM_DP_RANK_LOCAL` | None | DP local rank |
| `VLLM_WORKER_MULTIPROC_METHOD` | fork | Worker multiprocessing method |

### 3.9 Ray

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_RAY_BUNDLE_INDICES` | None | Ray bundle indices |
| `VLLM_RAY_DP_PACK_STRATEGY` | span | Ray DP pack strategy |
| `VLLM_RAY_EXTRA_ENV_VARS_TO_COPY` | None | Extra env vars to copy |
| `VLLM_RAY_PER_WORKER_GPUS` | None | GPUs per worker |
| `VLLM_USE_RAY_COMPILED_DAG_CHANNEL_TYPE` | None | Ray DAG channel type |
| `VLLM_USE_RAY_COMPILED_DAG_OVERLAP_COMM` | None | Overlap communication |
| `VLLM_USE_RAY_WRAPPED_PP_COMM` | None | Wrapped PP comm |

### 3.10 ROCm (AMD GPU)

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_ROCM_USE_AITER` | 0 | Use AITER |
| `VLLM_ROCM_USE_AITER_MHA` | 0 | Use AITER MHA |
| `VLLM_ROCM_USE_AITER_MOE` | 0 | Use AITER MoE |
| `VLLM_ROCM_USE_AITER_TRITON_GEMM` | 0 | Use AITER Triton GEMM |
| `VLLM_ROCM_QUICK_REDUCE_MAX_SIZE_BYTES_MB` | 2 | Quick reduce max size |
| `VLLM_ROCM_MOE_PADDING` | 1 | MoE padding |

### 3.11 Compile & Cache

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_USE_AOT_COMPILE` | 0 | Use AOT compilation |
| `VLLM_USE_STANDALONE_COMPILE` | 0 | Use standalone compile |
| `VLLM_USE_MEGA_AOT_ARTIFACT` | 0 | Use mega AOT artifact |
| `VLLM_COMPILE_CACHE_SAVE_FORMAT` | None | Compile cache format |
| `VLLM_DISABLE_COMPILE_CACHE` | 0 | Disable compile cache |
| `VLLM_TUNED_CONFIG_FOLDER` | None | Tuned config folder |

### 3.12 Usage & Telemetry

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_NO_USAGE_STATS` | 0 | Disable usage stats |
| `VLLM_DO_NOT_TRACK` | 0 | Do not track |
| `VLLM_USAGE_SOURCE` | None | Usage source |
| `VLLM_USAGE_STATS_SERVER` | None | Usage stats server |
| `VLLM_API_KEY` | None | API key |

### 3.13 Advanced

| Variable | Default | Description |
|----------|---------|-------------|
| `VLLM_ALLOW_INSECURE_SERIALIZATION` | 0 | Allow insecure serialization |
| `VLLM_ALLOW_LONG_MAX_MODEL_LEN` | 0 | Allow long max model len |
| `VLLM_ALLOW_RUNTIME_LORA_UPDATING` | 0 | Allow runtime LoRA updates |
| `VLLM_ALLREDUCE_USE_FLASHINFER` | 0 | Use FlashInfer allreduce |
| `VLLM_ALLREDUCE_USE_SYMM_MEM` | 0 | Use symmetric memory allreduce |
| `VLLM_BATCH_INVARIANT` | 0 | Batch invariant mode |
| `VLLM_CACHE_ROOT` | None | Cache root directory |
| `VLLM_CONFIG_ROOT` | None | Config root directory |
| `VLLM_CUSTOM_SCOPES_FOR_PROFILING` | None | Custom profiling scopes |
| `VLLM_NVTX_SCOPES_FOR_PROFILING` | None | NVTX profiling scopes |
| `VLLM_DISABLED_KERNELS` | None | Disabled kernels |
| `VLLM_DISABLE_PYNCCL` | 0 | Disable PyNCCL |
| `VLLM_DISABLE_REQUEST_ID_RANDOMIZATION` | 0 | Disable random request IDs |
| `VLLM_ENABLE_CUDA_COMPATIBILITY` | 0 | Enable CUDA compatibility |
| `VLLM_ENABLE_PREGRAD_PASSES` | 0 | Enable pregrad passes |
| `VLLM_ENABLE_RESPONSES_API_STORE` | 0 | Enable responses API store |
| `VLLM_ENFORCE_STRICT_TOOL_CALLING` | 0 | Enforce strict tool calling |
| `VLLM_ENGINE_ITERATION_TIMEOUT_S` | None | Engine iteration timeout |
| `VLLM_ENGINE_READY_TIMEOUT_S` | None | Engine ready timeout |
| `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS` | None | Execute model timeout |
| `VLLM_FORCE_AOT_LOAD` | 0 | Force AOT load |
| `VLLM_KEEP_ALIVE_ON_ENGINE_DEATH` | 0 | Keep alive on engine death |
| `VLLM_MAX_N_SEQUENCES` | None | Max sequences |
| `VLLM_MLA_DISABLE` | 0 | Disable MLA |
| `VLLM_MODEL_REDIRECT_PATH` | None | Model redirect path |
| `VLLM_MQ_MAX_CHUNK_BYTES_MB` | 64 | Max chunk bytes |
| `VLLM_NCCL_INCLUDE_PATH` | None | NCCL include path |
| `VLLM_NCCL_SO_PATH` | None | NCCL library path |
| `VLLM_NO_USAGE_STATS` | 0 | No usage stats |
| `VLLM_OBJECT_STORAGE_SHM_BUFFER` | None | Object storage SHM buffer |
| `VLLM_PLUGINS` | None | Plugins to load |
| `VLLM_PP_LAYER_PARTITION` | None | PP layer partition |
| `VLLM_PROCESS_NAME_PREFIX` | None | Process name prefix |
| `VLLM_RANDOMIZE_DP_DUMMY_INPUTS` | 0 | Randomize DP dummy inputs |
| `VLLM_RINGBUFFER_WARNING_INTERVAL` | 60 | Ringbuffer warning interval |
| `VLLM_SKIP_MODEL_NAME_VALIDATION` | 0 | Skip model name validation |
| `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB` | 256 | Sparse indexer max logits |
| `VLLM_SYSTEM_START_DATE` | None | System start date |
| `VLLM_TEST_FORCE_LOAD_FORMAT` | None | Force load format |
| `VLLM_TOOL_JSON_ERROR_AUTOMATIC_RETRY` | 0 | Tool JSON error retry |
| `VLLM_TOOL_PARSE_REGEX_TIMEOUT_SECONDS` | 0.5 | Tool parse timeout |
| `VLLM_USE_BREAKABLE_CUDAGRAPH` | 0 | Use breakable CUDA graph |
| `VLLM_USE_BYTECODE_HOOK` | 0 | Use bytecode hook |
| `VLLM_USE_EXPERIMENTAL_PARSER_CONTEXT` | 0 | Use experimental parser |
| `VLLM_USE_FLASHINFER_SAMPLER` | 0 | Use FlashInfer sampler |
| `VLLM_USE_FUSED_MOE_GROUPED_TOPK` | 0 | Use fused MoE grouped topk |
| `VLLM_USE_LAYERNAME` | 0 | Use layer names |
| `VLLM_USE_MODELSCOPE` | 0 | Use ModelScope |
| `VLLM_USE_NCCL_SYMM_MEM` | 0 | Use NCCL symmetric memory |
| `VLLM_USE_OINK_OPS` | 0 | Use OINK ops |
| `VLLM_USE_SPINLOOP_EXT` | 0 | Use spinloop extension |
| `VLLM_VIDEO_PRUNING_RATE` | None | Video pruning rate |
| `VLLM_WORKER_MULTIPROC_METHOD` | fork | Worker multiproc method |
| `VLLM_XGRAMMAR_CACHE_MB` | 1000 | XGrammar cache size |
| `VLLM_XLA_CACHE_PATH` | None | XLA cache path |

---

## 4. Usage Examples

### 4.1 Basic Serve

```bash
vllm serve meta-llama/Llama-3.1-8B-Instruct \
  --port 8000 \
  --tensor-parallel-size 2
```

### 4.2 With Quantization

```bash
vllm serve meta-llama/Llama-3.1-8B-Instruct \
  --quantization fp8_per_tensor \
  --kv-cache-dtype fp8
```

### 4.3 With Config File

```yaml
# config.yaml
model: meta-llama/Llama-3.1-8B-Instruct
tensor-parallel-size: 2
quantization: fp8_per_tensor
kv-cache-dtype: fp8
max-num-seqs: 128
max-num-batched-tokens: 8192
```

```bash
vllm serve --config config.yaml
```

### 4.4 With Environment Variables

```bash
VLLM_USE_FASTOKENS=1 \
VLLM_LOGGING_LEVEL=DEBUG \
vllm serve meta-llama/Llama-3.1-8B-Instruct
```
