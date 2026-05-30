# Qwen3.6-27B-FP8 on 2x-RTX3090


## TL;DR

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

## Hardware

    | Metric | Value |
    |--------|-------|
    | vram_used_gb | 22.21 |
    | power_draw_w | 22.15 |
    | temperature_c | 40 |
    | utilization_percent | 0.0 |

## Latency

    | Metric | Value |
    |--------|-------|
    | total_time_avg_s | 11.268 |
    | total_time_p50_s | 11.053 |
    | total_time_p95_s | 13.434 |
    | ttft_avg_ms | 306.72 |
    | ttft_p50_ms | 95.58 |
    | ttft_p95_ms | 2205.68 |
    | e2e_speed_avg_tok_s | 45.6 |
    | e2e_speed_p50 | 46.27 |
    | e2e_speed_p95 | 46.93 |
    | prompt_tokens | 40 |
    | completion_tokens | 512 |

## Gpu

    | Metric | Value |
    |--------|-------|
    | vram_used_gb | 22.21 |
    | power_draw_w | 22.15 |
    | temperature_c | 40 |
    | utilization_percent | 0.0 |

## Lessons Learned

<!-- Manual: add insights, observations, and discoveries here -->

## Configuration

    ```yaml
    gpu_memory_utilization: 0.95
    max_num_seqs: 16
    tensor_parallel_size: 2
    speculative_decoding: False
    kv_cache_dtype: fp8
    enable_prefix_caching: True
    enable_chunked_prefill: True
    ```
