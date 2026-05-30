---
title: "qwen36-int4-awq on RTX3090x2-TensorParallel"
benchmark_date: "2026-05-27"
model: "qwen36-int4-awq"
gpu: "RTX3090x2-TensorParallel"
data_file: "../outputs/exps/qwen36-rtx3090-20260527-173313.json"
---

## TL;DR

**Latency Metrics:**
  - ttft_avg_ms: 117.13
  - ttft_p50_ms: 104.02
  - ttft_p95_ms: 279.97
  - total_avg_s: 6.949
  - total_p50_s: 6.936

**Throughput Metrics:**
  - e2e_toks_avg: 73.7
  - e2e_toks_p50: 73.05
  - e2e_toks_p95: 75.84
  - gen_toks_avg: 74.92

**Tokens Metrics:**
  - prompt_tokens: 40
  - completion_tokens: 512
  - total_tokens: 552

**Gpu Metrics:**
  - utilization_percent: 0.0
  - power_draw_w: 22.0
  - temperature_c: 38
  - vram_used_gb: 19.0
  - vram_total_gb: 24.0

## Hardware

| Metric | Value |
|--------|-------|
| utilization_percent | 0.0 |
| power_draw_w | 22.0 |
| temperature_c | 38 |
| vram_used_gb | 19.0 |
| vram_total_gb | 24.0 |

## Latency

| Metric | Value |
|--------|-------|
| ttft_avg_ms | 117.13 |
| ttft_p50_ms | 104.02 |
| ttft_p95_ms | 279.97 |
| total_avg_s | 6.949 |
| total_p50_s | 6.936 |
| total_p95_s | 7.163 |

## Throughput

| Metric | Value |
|--------|-------|
| e2e_toks_avg | 73.7 |
| e2e_toks_p50 | 73.05 |
| e2e_toks_p95 | 75.84 |
| gen_toks_avg | 74.92 |

## Tokens

| Metric | Value |
|--------|-------|
| prompt_tokens | 40 |
| completion_tokens | 512 |
| total_tokens | 552 |

## Gpu

| Metric | Value |
|--------|-------|
| utilization_percent | 0.0 |
| power_draw_w | 22.0 |
| temperature_c | 38 |
| vram_used_gb | 19.0 |
| vram_total_gb | 24.0 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

```yaml
runs: 10
max_tokens: 512
temperature: 0.2
stream: True
server: localhost:8585
deployment: vllm-standalone
```
