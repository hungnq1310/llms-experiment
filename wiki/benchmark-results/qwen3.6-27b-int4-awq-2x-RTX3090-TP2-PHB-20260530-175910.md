---
title: "qwen3.6-27b-int4-awq on 2x-RTX3090-TP2-PHB"
benchmark_date: "2026-05-30"
model: "qwen3.6-27b-int4-awq"
gpu: "2x-RTX3090-TP2-PHB"
data_file: "../../data/results-tp2-ingest.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 204.42
  - ttft_p50_ms: 68.97
  - ttft_p95_ms: 1422.62
  - total_avg_s: 8.145
  - total_p50_s: 7.968

**Throughput Metrics:**
  - e2e_toks_avg: 63.08
  - e2e_toks_p50: 63.93
  - e2e_toks_p95: 64.9
  - gen_toks_avg: 64.5

**Tokens Metrics:**
  - prompt_tokens: 40
  - completion_tokens: 512
  - total_tokens: 552

**Gpu Metrics:**
  - vram_per_gpu_gb: 23
  - vram_total_gb: 48

## Hardware

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 23 |
| vram_total_gb | 48 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 204.42 |
| ttft_p50_ms | 68.97 |
| ttft_p95_ms | 1422.62 |
| total_avg_s | 8.145 |
| total_p50_s | 7.968 |
| total_p95_s | 9.669 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 63.08 |
| e2e_toks_p50 | 63.93 |
| e2e_toks_p95 | 64.9 |
| gen_toks_avg | 64.5 |

## Tokens

| Metric | Value |
|--------|-------|
| prompt_tokens | 40 |
| completion_tokens | 512 |
| total_tokens | 552 |

## Gpu

| Metric | Value |
|--------|-------|
| vram_per_gpu_gb | 23 |
| vram_total_gb | 48 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
tensor_parallel_size: 2
gpu_memory_utilization: 0.95
max_num_seqs: 64
max_num_batched_tokens: 8192
max_model_len: 32768
enable_chunked_prefill: True
enable_prefix_caching: True
```
