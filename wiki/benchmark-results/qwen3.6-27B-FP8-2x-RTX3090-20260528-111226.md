---
benchmark_date: 2026-05-28
data_file: ../outputs/exps/qwen36-2xrtx3090-memory-constrained-20260528-110033.json
engines:
- path: /opt/miniforge3/envs/hung-py311/lib/python3.11/site-packages/quarto_cli/share/extension-subtrees/julia-engine/\_extensions/julia-engine/julia-engine.js
gpu: 2x-RTX3090
model: qwen3.6-27B-FP8
title: qwen3.6-27B-FP8 on 2x-RTX3090
toc-title: Table of contents
---

## TL;DR

:::: {.cell results="asis" execution_count="1"}
::: {.cell-output .cell-output-stdout}
    **Latency Metrics:**
      - ttft_ms: {'avg': 199.26, 'p50': 169.37099999999998, 'p95': 219.186}
      - total_time_s: {'avg': 11.22, 'p50': 11.24, 'p95': 11.3}

    **Throughput Metrics:**
      - tokens_per_second: {'avg': 45.75, 'p50': 45.2925, 'p95': 46.2075}

    **Gpu Metrics:**
      - vram_gb: 18.0
      - temperature_c: 68
      - power_w: 340
:::
::::

## Hardware

:::: {.cell results="asis" execution_count="2"}
::: {.cell-output .cell-output-stdout}
    | Metric | Value |
    |--------|-------|
    | vram_gb | 18.0 |
    | temperature_c | 68 |
    | power_w | 340 |
:::
::::

## Latency

:::: {.cell results="asis" execution_count="3"}
::: {.cell-output .cell-output-stdout}
    | Metric | Value |
    |--------|-------|
    | ttft_ms | *nested data* |
    | total_time_s | *nested data* |
:::
::::

## Throughput

:::: {.cell results="asis" execution_count="4"}
::: {.cell-output .cell-output-stdout}
    | Metric | Value |
    |--------|-------|
    | tokens_per_second | *nested data* |
:::
::::

## Gpu

:::: {.cell results="asis" execution_count="5"}
::: {.cell-output .cell-output-stdout}
    | Metric | Value |
    |--------|-------|
    | vram_gb | 18.0 |
    | temperature_c | 68 |
    | power_w | 340 |
:::
::::

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

:::: {.cell results="asis" execution_count="6"}
::: {.cell-output .cell-output-stdout}
    ```yaml
    tensor_parallel_size: 2
    gpu_memory_utilization: 0.85
    kv_cache_dtype: fp8
    max_num_seqs: 32
    max_num_batched_tokens: 4096
    max_model_len: 16384
    enable_chunked_prefill: True
    enable_prefix_caching: True
    optimization_level: 2
    ```
:::
::::
