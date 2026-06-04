---
title: "qwen3.6-27B-fp8 on 2x-RTX3090-TP2-PHB"
benchmark_date: "2026-05-31"
model: "qwen3.6-27B-fp8"
gpu: "2x-RTX3090-TP2-PHB"
data_file: "../../data/results-fp8-tp2-balanced.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 205.27
  - ttft_p50_ms: 69.03
  - ttft_p95_ms: 1421.57
  - total_avg_s: 11.193
  - total_p50_s: 11.048

**Throughput Metrics:**
  - e2e_toks_avg: 45.82
  - e2e_toks_p50: 46.25
  - e2e_toks_p95: 46.9
  - gen_toks_avg: 46.37

**Tokens Metrics:**
  - prompt_tokens: 40
  - completion_tokens: 512
  - total_tokens: 552

**Gpu Metrics:**
  - vram_per_gpu_gb: 14.61
  - vram_total_gb: 29.22

## Hardware

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 14.61 |
| vram_total_gb | 29.22 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 205.27 |
| ttft_p50_ms | 69.03 |
| ttft_p95_ms | 1421.57 |
| total_avg_s | 11.193 |
| total_p50_s | 11.048 |
| total_p95_s | 12.68 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 45.82 |
| e2e_toks_p50 | 46.25 |
| e2e_toks_p95 | 46.9 |
| gen_toks_avg | 46.37 |

## Tokens

| Metric | Value |
|--------|-------|
| prompt_tokens | 40 |
| completion_tokens | 512 |
| total_tokens | 552 |

## Gpu

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 14.61 |
| vram_total_gb | 29.22 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
tensor_parallel_size: 2
gpu_memory_utilization: 0.9
max_num_seqs: 64
max_num_batched_tokens: 8192
max_model_len: 16384
enable_chunked_prefill: True
enable_prefix_caching: True
disable_custom_all_reduce: True
quantization: fp8
```
