---
title: "Qwen3.6-27B-FP8 (128k Context - Max VRAM) on 2x-RTX3090"
benchmark_date: "2026-06-03"
model: "Qwen3.6-27B-FP8"
gpu: "2x-RTX3090"
context_length: "128k"
data_file: "../../data/results-128k-max-vram.json"
---

## TL;DR

- **Throughput**: 11.76 tok/s (avg), 11.88 tok/s (p50)
- **TTFT**: 426.87 ms (avg), 125.61 ms (p50)
- **Context**: 128k tokens
- **VRAM Usage**: ~18.7 GB / GPU (max achievable with 128k context)
- **KV Cache**: 2.43 GB, 269,333 tokens

## Hardware

| Metric | Value |
|--------|-------|
| GPU | 2x RTX 3090 (24GB each) |
| VRAM Usage | 18.7 GB / GPU (~78%) |
| KV Cache Memory | 2.43 GB / GPU |
| Tensor Parallelism | 2 |

## Results

| Metric | Value |
|--------|-------|
| Throughput (e2e avg) | 11.76 tok/s |
| Throughput (p50) | 11.88 tok/s |
| Throughput (p95) | 12.14 tok/s |
| TTFT (avg) | 426.87 ms |
| TTFT (p50) | 125.61 ms |
| TTFT (p95) | 3125.67 ms |
| Total Time (avg) | 43.628 s |

## Configuration

| Parameter | Value |
|-----------|-------|
| max-model-len | 128000 |
| max-num-seqs | 64 |
| kv-cache-dtype | turboquant_4bit_nc |
| tensor-parallel-size | 2 |
| gpu-memory-utilization | 0.92 |
| enforce-eager | true |
| enable-chunked-prefill | true |
| enable-prefix-caching | true |

## Lessons Learned

### VRAM Limits with 128k Context

**Maximum achievable VRAM**: ~18.7 GB / GPU (78% of 24GB)

Attempts to increase VRAM usage:
- `gpu-memory-utilization=0.95` + `max-num-seqs=80` → **OOM**
- `gpu-memory-utilization=0.92` + `max-num-seqs=64` → ✓ Stable

**Root cause**: With 128k context, vLLM conservatively allocates KV cache after profiling. The model (14.73 GB) + KV cache (2.43 GB) + activation memory leaves ~6-7 GB headroom, not all usable.

### max-num-seqs Impact

| max-num-seqs | VRAM Usage | Throughput |
|--------------|------------|------------|
| 32 | 18.1 GB | 11.89 tok/s |
| 64 | 18.7 GB | 11.76 tok/s |

**Conclusion**: For single-request benchmarks, max-num-seqs has minimal impact on throughput. Higher values primarily benefit multi-request concurrency.

### Why Not 24GB?

Even with aggressive settings, 128k context cannot utilize full 24GB due to:
1. **Model size**: 14.73 GB fixed
2. **Activation memory**: Required for 128k prefill operations
3. **Fragmentation**: PyTorch memory allocation overhead
4. **Safety margin**: vLLM reserves space for peak memory during prefill

**Max safe VRAM**: ~19 GB / GPU for 128k context on this model.
