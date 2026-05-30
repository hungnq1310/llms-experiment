---
title: "Qwen3.6-27B-FP8 on 2x-RTX3090"
benchmark_date: "2026-05-28"
model: "Qwen3.6-27B-FP8"
gpu: "2x-RTX3090"
data_file: "../outputs/exps/qwen36-2xrtx3090-20260528-032447.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 562.42
  - ttft_p50_ms: 70.83
  - ttft_p95_ms: 4977.98
  - total_avg_s: 11.529
  - total_p50_s: 11.028

**Gpu Metrics:**
  - vram_used_gb: 23.15
  - power_draw_w: 24.12
  - temperature_c: 45

## Hardware

| Metric | Value |
|--------|-------|
| vram_used_gb | 23.15 |
| power_draw_w | 24.12 |
| temperature_c | 45 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 562.42 |
| ttft_p50_ms | 70.83 |
| ttft_p95_ms | 4977.98 |
| total_avg_s | 11.529 |
| total_p50_s | 11.028 |
| total_p95_s | 16.243 |
| throughput_e2e_tok_s | 45.02 |
| throughput_generation_tok_s | 47.04 |

## Gpu

| Metric | Value |
|--------|-------|
| vram_used_gb | 23.15 |
| power_draw_w | 24.12 |
| temperature_c | 45 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
tensor_parallel_size: 2
gpu_memory_utilization: 0.95
max_num_seqs: 64
max_num_batched_tokens: 8192
kv_cache_dtype: fp8
enable_prefix_caching: True
enable_chunked_prefill: True
```
