# Benchmark Result JSON Schema

## Purpose

Define the expected JSON format for benchmark results to be ingested into the LLM wiki.
Matches output from `Metrics` class.

## Required Fields

```json
{
  "model": "string",           // Model identifier (e.g., "llama-3-70b", "mistral-7b")
  "gpu": "string",             // GPU model (e.g., "RTX3090", "H100")
  "date": "string"             // ISO date (e.g., "2026-05-27")
}
```

## Optional Fields

```json
{
  "timestamp": "string",       // ISO timestamp (auto-generated)
  "gpu_metrics": {             // GPU runtime metrics
    "utilization_percent": 85.0,
    "memory_used_mb": 10240,
    "power_draw_w": 250.5,
    "temperature_c": 72
  },
  "latency_metrics": {         // Latency and throughput metrics
    "ttft_median_ms": 45.2,
    "ttft_p95_ms": 68.0,
    "tok_s_median": 89.5,
    "requests_per_second": 12.5
  },
  "quality_metrics": {         // Quality evaluation metrics
    "mmlu": 0.72,
    "gsm8k": 0.65
  },
  "config": {                  // Configuration dump
    "tensor_parallel_size": 2,
    "quantization": "awq"
  }
}
```

## Minimum Viable Example

```json
{
  "model": "llama-3-70b",
  "gpu": "RTX3090",
  "date": "2026-05-27",
  "accuracy": 0.92
}
```

## Full Example

```json
{
  "model": "llama-3-70b-int4",
  "gpu": "2x-RTX3090",
  "date": "2026-05-27",
  "timestamp": "2026-05-27T08:43:21.920886",
  "gpu_metrics": {
    "utilization_percent": 85.0,
    "memory_used_mb": 10240,
    "power_draw_w": 250.5,
    "temperature_c": 72
  },
  "latency_metrics": {
    "ttft_median_ms": 45.2,
    "ttft_p95_ms": 68.0,
    "tok_s_median": 89.5,
    "requests_per_second": 12.5
  },
  "quality_metrics": {
    "mmlu": 0.72,
    "gsm8k": 0.65
  },
  "config": {
    "tensor_parallel_size": 2,
    "quantization": "awq",
    "gpu_memory_utilization": 0.85
  }
}
```

## Generating Results

Use the `Metrics` class:

```python
from metrics.metrics import Metrics

metrics = Metrics(model="llama-3-70b", gpu="RTX3090", date="2026-05-27")
metrics.add_group("gpu", utilization_percent=85, temperature_c=72)
metrics.add_group("latency", ttft_median_ms=45, tok_s_median=89)
metrics.add_nested("quality.mmlu", 0.72)
metrics.set_config(tensor_parallel_size=2)
metrics.save("data/result.json")
```

## Validation

```bash
python3 src/tools/validate_result.py --source data/result.json
```
