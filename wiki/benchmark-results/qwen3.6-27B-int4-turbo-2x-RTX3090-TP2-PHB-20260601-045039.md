---
title: "qwen3.6-27B-int4-turbo on 2x-RTX3090-TP2-PHB"
benchmark_date: "2026-06-01"
model: "qwen3.6-27B-int4-turbo"
gpu: "2x-RTX3090-TP2-PHB"
data_file: "../../data/results-int4-tp2-turbo.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 202.96
  - ttft_p50_ms: 70.23
  - ttft_p95_ms: 1390.87
  - total_avg_s: 8.172
  - total_p50_s: 8.03

**Throughput Metrics:**
  - e2e_toks_avg: 62.85
  - e2e_toks_p50: 63.55
  - e2e_toks_p95: 64.82
  - gen_toks_avg: 63.89

**Tokens Metrics:**
  - prompt_tokens: 40
  - completion_tokens: 512
  - total_tokens: 552

**Gpu Metrics:**
  - vram_per_gpu_gb: None
  - vram_total_gb: None

## Hardware

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | None |
| vram_total_gb | None |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 202.96 |
| ttft_p50_ms | 70.23 |
| ttft_p95_ms | 1390.87 |
| total_avg_s | 8.172 |
| total_p50_s | 8.03 |
| total_p95_s | 9.637 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 62.85 |
| e2e_toks_p50 | 63.55 |
| e2e_toks_p95 | 64.82 |
| gen_toks_avg | 63.89 |

## Tokens

| Metric | Value |
|--------|-------|
| prompt_tokens | 40 |
| completion_tokens | 512 |
| total_tokens | 552 |

## Gpu

| Metric | Value |
|--------|-------|

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
tensor_parallel_size: 2
gpu_memory_utilization: 0.88
max_num_seqs: 128
max_num_batched_tokens: 16384
max_model_len: 16384
enable_chunked_prefill: True
enable_prefix_caching: True
disable_custom_all_reduce: True
quantization: compressed-tensors
```
