# Benchmark Metrics Format

JSON schema for vLLM benchmark results.

## Schema

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "type": "object",
  "properties": {
    "model": { "type": "string" },
    "gpu": { "type": "string" },
    "date": { "type": "string", "format": "date" },
    "latency_metrics": {
      "type": "object",
      "properties": {
        "ttft_ms": {
          "type": "object",
          "properties": {
            "avg": { "type": "number" },
            "p50": { "type": "number" },
            "p95": { "type": "number" }
          }
        },
        "total_time_s": {
          "type": "object",
          "properties": {
            "avg": { "type": "number" },
            "p50": { "type": "number" },
            "p95": { "type": "number" }
          }
        }
      }
    },
    "throughput_metrics": {
      "type": "object",
      "properties": {
        "tokens_per_second": {
          "type": "object",
          "properties": {
            "avg": { "type": "number" },
            "p50": { "type": "number" },
            "p95": { "type": "number" }
          }
        }
      }
    },
    "gpu_metrics": {
      "type": "object",
      "properties": {
        "vram_gb": { "type": "number" },
        "temperature_c": { "type": "number" },
        "power_w": { "type": "number" }
      }
    },
    "config": { "type": "object" }
  },
  "required": ["model", "gpu", "date"]
}
```

## Example

```json
{
  "model": "llama-3-70b-int4",
  "gpu": "2x-RTX3090",
  "date": "2026-05-28",
  "latency_metrics": {
    "ttft_ms": {
      "avg": 199.33,
      "p50": 66.48,
      "p95": 1389.86
    },
    "total_time_s": {
      "avg": 11.194,
      "p50": 11.072,
      "p95": 12.635
    }
  },
  "throughput_metrics": {
    "tokens_per_second": {
      "avg": 45.82,
      "p50": 46.23,
      "p95": 47.00
    }
  },
  "gpu_metrics": {
    "vram_gb": 21.5,
    "temperature_c": 72,
    "power_w": 320
  },
  "config": {
    "tensor_parallel_size": 2,
    "gpu_memory_utilization": 0.95,
    "kv_cache_dtype": "fp8",
    "max_num_seqs": 64,
    "max_num_batched_tokens": 16384,
    "enable_chunked_prefill": false,
    "optimization_level": 2
  }
}
```

## File Naming Convention

```
outputs/exps/<model>-<gpu>-<timestamp>.json
```

Example: `llama-3-70b-int4-2x-RTX3090-20260528-030742.json`

## Metrics Class

Use the `Metrics` class from `src/metrics/metrics.py` to create valid results:

```python
from src.metrics.metrics import Metrics

metrics = Metrics(
    model="llama-3-70b-int4",
    gpu="2x-RTX3090",
    date="2026-05-28"
)

metrics.add_latency("ttft_ms", 199.33, "avg")
metrics.add_latency("ttft_ms", 66.48, "p50")
metrics.add_throughput("tokens_per_second", 45.82, "avg")

metrics.save("outputs/exps/result.json")
```
