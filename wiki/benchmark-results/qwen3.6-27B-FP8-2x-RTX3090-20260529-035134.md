---
title: "qwen3.6-27B-FP8 on 2x-RTX3090"
benchmark_date: "2026-05-28"
model: "qwen3.6-27B-FP8"
gpu: "2x-RTX3090"
data_file: "../outputs/exps/qwen36-2xrtx3090-20260528-100435.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_ms: avg: 86.76
  - total_time_s: avg: 11.052

**Throughput Metrics:**
  - tokens_per_second: avg: 46.33
  - generation_tokens_per_second: avg: 46.6

**Gpu Metrics:**
  - vram_gb: 18.35
  - temperature_c: 70
  - power_w: 350

## Hardware

| Metric | Value |
|--------|-------|
| vram_gb | 18.35 |
| temperature_c | 70 |
| power_w | 350 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_ms | *nested data* |
| total_time_s | *nested data* |

## Throughput

| Metric | Value |
|--------|-------|
| tokens_per_second | *nested data* |
| generation_tokens_per_second | *nested data* |

## Gpu

| Metric | Value |
|--------|-------|
| vram_gb | 18.35 |
| temperature_c | 70 |
| power_w | 350 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
tensor_parallel_size: 2
gpu_memory_utilization: 0.95
kv_cache_dtype: fp8
max_num_seqs: 64
max_num_batched_tokens: 32768
max_model_len: 32768
enable_chunked_prefill: False
enable_prefix_caching: True
optimization_level: 2
```
