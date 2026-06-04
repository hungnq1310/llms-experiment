---
title: "Qwen3.6-27B-FP8 (128k Context) on 2x-RTX3090"
benchmark_date: "2026-06-03"
model: "Qwen3.6-27B-FP8"
gpu: "2x-RTX3090"
context_length: "128k"
data_file: "../../data/results-128k-turbo.json"
---

## TL;DR

- **Throughput**: 11.89 tok/s (avg), 11.98 tok/s (p50)
- **TTFT**: 433.15 ms (avg), 125.98 ms (p50)
- **Context**: 128k tokens
- **KV Cache**: turboquant_4bit_nc

## Hardware

| Metric | Value |
|--------|-------|
| GPU | 2x RTX 3090 (24GB each) |
| VRAM Usage | ~18.1 GB / GPU |
| Tensor Parallelism | 2 |

## Results

| Metric | Value |
|--------|-------|
| Throughput (e2e avg) | 11.89 tok/s |
| Throughput (p50) | 11.98 tok/s |
| Throughput (p95) | 12.26 tok/s |
| TTFT (avg) | 433.15 ms |
| TTFT (p50) | 125.98 ms |
| TTFT (p95) | 3177.12 ms |
| Total Time (avg) | 43.131 s |

## Configuration

| Parameter | Value |
|-----------|-------|
| max-model-len | 128000 |
| max-num-seqs | 32 |
| kv-cache-dtype | turboquant_4bit_nc |
| tensor-parallel-size | 2 |
| gpu-memory-utilization | 0.9 |
| enforce-eager | true |
| enable-chunked-prefill | true |
| enable-prefix-caching | true |
| max-num-batched-tokens | 32768 |

## Lessons Learned

### 128k Context Impact

**Trade-offs** when increasing context from 16k → 128k:

| Context | Throughput | Notes |
|---------|------------|-------|
| 16k | 45.79 tok/s | CUDA graph enabled, max-num-seqs=64 |
| 128k | 11.89 tok/s | Enforce-eager, max-num-seqs=32 |

**~74% throughput reduction** due to:
1. **enforce-eager mode** - Required for long context, disables CUDA graphs
2. **max-num-seqs=32** - Reduced to fit KV cache in VRAM
3. **Memory bandwidth** - Longer KV cache requires more memory access

### VRAM Management

With 128k context on 2x RTX 3090:
- Model (FP8): ~14.73 GB
- Working VRAM: ~18.1 GB / GPU
- Headroom: ~6 GB / GPU for KV cache

**Tuning tips**:
- Lower `max-num-seqs` if OOM
- Keep `enable-chunked-prefill` for long inputs
- `turboquant_4bit_nc` essential for memory efficiency
