# vLLM Configuration Guide for Experiments

Reference: vLLM v0.7.x documentation

## Table of Contents

1. [Optimization Levels](#1-optimization-levels)
2. [Quantization](#2-quantization)
3. [Memory & Cache](#3-memory--cache)
4. [Scheduler Configuration](#4-scheduler-configuration)
5. [Parallelism Strategies](#5-parallelism-strategies)
6. [Performance Tuning](#6-performance-tuning)
7. [Serving Configuration](#7-serving-configuration)

---

## 1. Optimization Levels

vLLM provides 4 optimization levels that trade startup time for performance:

| Level | Description | Use Case |
|-------|-------------|----------|
| `-O0` | No optimizations | Fastest startup, lowest performance |
| `-O1` | Fast optimization (simple compilation, PIECEWISE cudagraphs) | Quick testing |
| `-O2` | Default (additional compilation, FULL_AND_PIECEWISE cudagraphs) | Production |
| `-O3` | Aggressive (may include experimental optimizations) | Maximum performance |

**Usage:**
```bash
vllm serve model-name -O2
```

---

## 2. Quantization

### 2.1 Online Quantization (Weight Quantization)

Quantize BF16/FP16 models at load time without pre-quantized checkpoints.

| Scheme | Weight | Activation | GPU Requirement | Quality |
|--------|--------|------------|-----------------|---------|
| `fp8_per_tensor` | fp8_e4m3, per-tensor | fp8_e4m3, per-tensor | Ada+ (RTX 40xx, H100) | Good |
| `fp8_per_block` | fp8_e4m3, 128x128 block | fp8_e4m3, 1x128 block | Ada+ | Better |
| `mxfp8` | fp8_e4m3, 1x32 block | fp8_e4m3, 1x32 block | Blackwell (SM 100) | Best |
| `int8_per_channel_weight_only` | int8, per-channel | N/A | All GPUs | MoE only |

```bash
# Basic usage
vllm serve model-name --quantization fp8_per_tensor

# Advanced config
vllm serve model-name --quantization fp8_per_tensor \
  --quantization-config '{"linear":{"weight":"fp8_per_block_static"}}'
```

### 2.2 Pre-Quantized Checkpoints

| Format | Method | GPU Support | Memory Reduction |
|--------|--------|-------------|------------------|
| AWQ | 4-bit weight-only | Turing+, Intel | ~4x |
| GPTQ | 4-bit weight-only | All GPUs | ~4x |
| GGUF | Various | All GPUs | 2-8x |
| bitsandbytes | NF4/INT8 | CUDA | ~4x |

```bash
vllm serve model-name-awq --quantization awq
vllm serve model-name-gptq --quantization gptq
vllm serve model-name.gguf --quantization gguf
```

### 2.3 KV Cache Quantization

| KV Cache Dtype | Description | GPU Support | Memory Reduction |
|----------------|-------------|-------------|------------------|
| `auto` | Model default | All | 0% |
| `fp8` / `fp8_e4m3` | Standard FP8 | CUDA 11.8+, ROCm | ~50% |
| `fp8_e5m2` | Alternative FP8 | CUDA 11.8+ | ~50% |
| `turboquant_k8v4` | 8-bit key, 4-bit value | CUDA | ~65% |
| `turboquant_4bit_nc` | 4-bit non-compressed | CUDA | ~75% |
| `turboquant_k3v4_nc` | 3-bit key, 4-bit value | CUDA | ~70% |
| `int8_per_token_head` | INT8 per token/head | CUDA | ~50% |
| `nvfp4` | NVIDIA FP4 | Blackwell+ | ~75% |

**Calibration Methods:**

| Method | Description | Quality |
|--------|-------------|---------|
| No calibration | All scales = 1.0 | Lowest |
| `--calculate-kv-scales` | Auto-calibrate on warmup | Medium |
| llm-compressor | Calibrate with dataset | Highest |

```bash
# Basic FP8 KV cache
vllm serve model-name --kv-cache-dtype fp8

# With auto-calibration
vllm serve model-name --kv-cache-dtype fp8 --calculate-kv-scales

# TurboQuant for maximum compression
vllm serve model-name --kv-cache-dtype turboquant_k8v4
```

---

## 3. Memory & Cache

### 3.1 GPU Memory Configuration

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--gpu-memory-utilization` | float | 0.92 | Fraction of GPU memory (0-1) |
| `--kv-cache-memory-bytes` | int | None | Exact KV cache size in bytes |
| `--block-size` | int | 16 | PagedAttention block size |

### 3.2 Prefix Caching

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--enable-prefix-caching` | bool | auto | Cache common prompt prefixes |
| `--prefix-caching-hash-algo` | str | "sha256" | Hash algorithm for cache keys |

**Hash Algorithm Options:**
- `sha256` - Default, cryptographically secure
- `sha256_cbor` - Cross-language compatible
- `xxhash` - Faster, non-cryptographic
- `xxhash_cbor` - Fast + cross-language

### 3.3 KV Offloading

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--kv-offloading-size` | float | None | KV cache offload buffer size (GiB) |
| `--kv-offloading-backend` | str | "native" | "native" or "lmcache" |

---

## 4. Scheduler Configuration

### 4.1 Throughput Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--max-num-seqs` | int | 256/1024 | Max concurrent sequences |
| `--max-num-batched-tokens` | int | 2048/8192 | Max tokens per iteration |
| `--enable-chunked-prefill` | bool | True | Split long prompts across iterations |
| `--max-num-partial-prefills` | int | 1 | Max partial prefills per iteration |

**Tuning Guidelines:**
- **Smaller `max_num_batched_tokens`** (e.g., 2048) = Better ITL
- **Larger `max_num_batched_tokens`** (e.g., 16384) = Better TTFT
- For optimal throughput: `> 8192` especially for smaller models

### 4.2 Scheduling Policy

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--scheduling-policy` | str | "fcfs" | "fcfs" or "priority" |
| `--async-scheduling` | bool | auto | Reduce GPU idle gaps |
| `--stream-interval` | int | 1 | Tokens per streaming update |

---

## 5. Parallelism Strategies

### 5.1 Tensor Parallelism (TP)

Shard model parameters across GPUs.

```bash
vllm serve model-name --tensor-parallel-size 2
```

**When to use:**
- Model too large for single GPU
- Need more KV cache space for throughput

### 5.2 Pipeline Parallelism (PP)

Distribute model layers across GPUs.

```bash
vllm serve model-name --pipeline-parallel-size 2
```

**When to use:**
- Maxed out TP but need more distribution
- Deep and narrow models

### 5.3 Expert Parallelism (EP)

For MoE models (DeepSeekV3, Qwen3MoE, Llama-4).

```bash
vllm serve moe-model --enable-expert-parallel
```

### 5.4 Data Parallelism (DP)

Replicate model across GPU sets for throughput scaling.

```bash
vllm serve model-name --data-parallel-size 2
```

### 5.5 NUMA Binding

For multi-socket GPU servers.

```bash
# Auto-detect NUMA nodes
vllm serve model-name --tensor-parallel-size 4 --numa-bind

# Explicit mapping
vllm serve model-name --tensor-parallel-size 4 \
  --numa-bind --numa-bind-nodes 0 0 1 1
```

---

## 6. Performance Tuning

### 6.1 CUDA Graphs

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--cudagraph-capture-sizes` | list[int] | None | Capture sizes for CUDA graphs |
| `--max-cudagraph-capture-size` | int | None | Maximum capture size |
| `--enforce-eager` | bool | False | Disable CUDA graphs |

**Note:** CUDA graphs improve throughput by 10-30% but use extra memory.

### 6.2 Preemption Handling

If you see preemption warnings, try:
1. Increase `gpu_memory_utilization`
2. Decrease `max_num_seqs` or `max_num_batched_tokens`
3. Increase `tensor_parallel_size`
4. Increase `pipeline_parallel_size`

### 6.3 CPU Resources

**Minimum CPU Requirements:**
```
Physical cores = 2 + N (where N = number of GPUs)
```

For data parallel:
```
Physical cores = A + DP + N + (1 if DP > 1 else 0)
```
where A = API server count, DP = data parallel size

### 6.4 Attention Backend Selection

Automatically selected, but can be manually specified via `--attention-config`.

### 6.5 Multi-Modal Optimization

```bash
# Processor cache size
vllm serve model-name --mm-processor-cache-gb 8

# Shared memory cache for TP > 1
vllm serve model-name --tensor-parallel-size 2 \
  --mm-processor-cache-type shm --mm-processor-cache-gb 8

# Disable cache
vllm serve model-name --mm-processor-cache-gb 0
```

---

## 7. Serving Configuration

### 7.1 Server Settings

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--host` | str | None | Server host |
| `--port` | int | 8000 | Server port |
| `--uvicorn-log-level` | str | "info" | Log level |

### 7.2 Tool Calling

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--enable-auto-tool-choice` | bool | False | Enable auto tool selection |
| `--tool-call-parser` | str | None | Parser: "hermes", "mistral", etc. |

### 7.3 Observability

```bash
--enable-mfu-metrics \
--kv-cache-metrics \
--enable-layerwise-nvtx-tracing \
--otlp-traces-endpoint http://localhost:4317
```

---

## 8. Hardware-Specific Defaults

| GPU Memory | Default max_num_batched_tokens | Default max_num_seqs |
|------------|-------------------------------|----------------------|
| >= 70 GiB (H100, MI300x) | 16384 | 1024 |
| < 70 GiB (A100, 3090, 4090) | 8192 | 256 |

**Note:** A100 uses lower defaults to avoid throughput regression.

---

## 9. Experimentation Strategy

1. **Baseline**: Run with defaults, measure TTFT, throughput, GPU utilization
2. **Batch sweep**: Vary `max_num_seqs` (16, 32, 64, 128, 256)
3. **Chunked prefill**: Test on/off with long prompts
4. **KV cache dtype**: Compare fp8, turboquant_k8v4 vs auto
5. **Prefix caching**: Enable for repeated prompts
6. **Optimization level**: Compare -O1, -O2, -O3

---

## 10. Quick Reference

### Common Command-Line Options

```bash
# View all options
vllm serve --help

# Optimization level
vllm serve model-name -O2

# Quantization
vllm serve model-name --quantization fp8_per_tensor --kv-cache-dtype fp8

# Performance mode
vllm serve model-name --performance-mode throughput

# Config file
vllm serve model-name --config config.yaml
```

### Environment Variables

```bash
# Fast tokens backend
VLLM_USE_FASTOKENS=1 vllm serve model-name

# CPU backend KV cache
VLLM_CPU_KVCACHE_SPACE=8G vllm serve model-name

# Multi-processing method
VLLM_WORKER_MULTIPROC_METHOD=spawn vllm serve model-name
```
