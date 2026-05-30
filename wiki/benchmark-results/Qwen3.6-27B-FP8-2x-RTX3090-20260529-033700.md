---
benchmark_date: 2026-05-28
data_file: ../outputs/exps/qwen36-2xrtx3090-20260528-030726.json
engines:
- path: /opt/miniforge3/envs/hung-py311/lib/python3.11/site-packages/quarto_cli/share/extension-subtrees/julia-engine/\_extensions/julia-engine/julia-engine.js
gpu: 2x-RTX3090
model: Qwen3.6-27B-FP8
title: Qwen3.6-27B-FP8 on 2x-RTX3090
toc-title: Table of contents
---

## TL;DR

:::: {.cell results="asis" execution_count="1"}
::: {.cell-output .cell-output-stdout}
    **Latency Metrics:**
      - total_time_avg_s: 11.268
      - total_time_p50_s: 11.053
      - total_time_p95_s: 13.434
      - ttft_avg_ms: 306.72
      - ttft_p50_ms: 95.58

    **Gpu Metrics:**
      - vram_used_gb: 22.21
      - power_draw_w: 22.15
      - temperature_c: 40
      - utilization_percent: 0.0
:::
::::

## Hardware

:::: {.cell results="asis" execution_count="2"}
::: {.cell-output .cell-output-stdout}
    **vram_used_gb:** 22.21
    **power_draw_w:** 22.15
    **temperature_c:** 40
    **utilization_percent:** 0.0
:::
::::

## Latency

:::: {.cell results="asis" execution_count="3"}
::: {.cell-output .cell-output-stdout}
    **total_time_avg_s:** 11.268
    **total_time_p50_s:** 11.053
    **total_time_p95_s:** 13.434
    **ttft_avg_ms:** 306.72
    **ttft_p50_ms:** 95.58
    **ttft_p95_ms:** 2205.68
    **e2e_speed_avg_tok_s:** 45.6
    **e2e_speed_p50:** 46.27
    **e2e_speed_p95:** 46.93
    **prompt_tokens:** 40
    **completion_tokens:** 512
:::
::::

## Gpu

:::: {.cell results="asis" execution_count="4"}
::: {.cell-output .cell-output-stdout}
    **vram_used_gb:** 22.21
    **power_draw_w:** 22.15
    **temperature_c:** 40
    **utilization_percent:** 0.0
:::
::::

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

:::: {.cell results="markdown" execution_count="5"}
::: {.cell-output .cell-output-stdout}
    ```yaml
    gpu_memory_utilization: 0.95
    max_num_seqs: 16
    tensor_parallel_size: 2
    speculative_decoding: False
    kv_cache_dtype: fp8
    enable_prefix_caching: True
    enable_chunked_prefill: True
    ```
:::
::::
