---
title: "qwen3.6-27B-fp8-turbo on 2x-RTX3090-TP2-PHB"
benchmark_date: "2026-06-01"
model: "qwen3.6-27B-fp8-turbo"
gpu: "2x-RTX3090-TP2-PHB"
data_file: "../../data/results-fp8-tp2-turbo.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 197.12
  - ttft_p50_ms: 66.76
  - ttft_p95_ms: 1364.53
  - total_avg_s: 11.187
  - total_p50_s: 11.043

**Throughput Metrics:**
  - e2e_toks_avg: 45.84
  - e2e_toks_p50: 46.24
  - e2e_toks_p95: 46.89
  - gen_toks_avg: 46.59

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
| ttft_avg_ms | 197.12 |
| ttft_p50_ms | 66.76 |
| ttft_p95_ms | 1364.53 |
| total_avg_s | 11.187 |
| total_p50_s | 11.043 |
| total_p95_s | 12.624 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 45.84 |
| e2e_toks_p50 | 46.24 |
| e2e_toks_p95 | 46.89 |
| gen_toks_avg | 46.59 |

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
quantization: fp8
```
