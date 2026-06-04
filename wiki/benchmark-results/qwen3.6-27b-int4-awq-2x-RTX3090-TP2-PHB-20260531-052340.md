---
title: "qwen3.6-27b-int4-awq on 2x-RTX3090-TP2-PHB"
benchmark_date: "2026-05-31"
model: "qwen3.6-27b-int4-awq"
gpu: "2x-RTX3090-TP2-PHB"
data_file: "../../data/results-int4-tp2-balanced.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 370.62
  - ttft_p50_ms: 69.69
  - ttft_p95_ms: 1575.93
  - total_avg_s: 8.326
  - total_p50_s: 7.912

**Throughput Metrics:**
  - e2e_toks_avg: 62.05
  - e2e_toks_p50: 64.71
  - e2e_toks_p95: 65.01
  - gen_toks_avg: 64.42

**Tokens Metrics:**
  - prompt_tokens: 40
  - completion_tokens: 512
  - total_tokens: 552

**Gpu Metrics:**
  - vram_per_gpu_gb: 22
  - vram_total_gb: 44

## Hardware

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 22 |
| vram_total_gb | 44 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 370.62 |
| ttft_p50_ms | 69.69 |
| ttft_p95_ms | 1575.93 |
| total_avg_s | 8.326 |
| total_p50_s | 7.912 |
| total_p95_s | 10.02 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 62.05 |
| e2e_toks_p50 | 64.71 |
| e2e_toks_p95 | 65.01 |
| gen_toks_avg | 64.42 |

## Tokens

| Metric | Value |
|--------|-------|
| prompt_tokens | 40 |
| completion_tokens | 512 |
| total_tokens | 552 |

## Gpu

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 22 |
| vram_total_gb | 44 |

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
```
