#!/usr/bin/env python3
"""Example: Using Metrics class for benchmark results."""
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from metrics.metrics import Metrics


def main():
    """Demonstrate Metrics usage patterns."""

    # Example 1: Simple flat metrics
    print("=== Example 1: Simple flat metrics ===")
    metrics1 = Metrics(
        model="qwen3.6-int4-awq",
        gpu="RTX3090",
        date="2026-05-27"
    )
    metrics1.add("accuracy", 0.95)
    metrics1.add("latency_ms", 45.2)
    metrics1.add("throughput", 100)

    print(metrics1.to_dict())
    print()

    # Example 2: Grouped metrics
    print("=== Example 2: Grouped metrics ===")
    metrics2 = Metrics(
        model="qwen3.6-int4-awq",
        gpu="RTX3090",
        date="2026-05-27"
    )

    # Add GPU metrics as a group
    metrics2.add_group("gpu",
        utilization_percent=85.0,
        memory_used_mb=10240,
        power_draw_w=250.5,
        temperature_c=72
    )

    # Add latency metrics
    metrics2.add_group("latency",
        ttft_median_ms=45.2,
        ttft_p95_ms=68.0,
        tok_s_median=89.5,
        requests_per_second=12.5
    )

    # Add config
    metrics2.set_config(
        tensor_parallel_size=2,
        quantization="awq",
        gpu_memory_utilization=0.85
    )

    print(metrics2.to_dict())
    print()

    # Example 3: Nested quality metrics
    print("=== Example 3: Nested quality metrics ===")
    metrics3 = Metrics(
        model="qwen3.6-fp8",
        gpu="RTX4090",
        date="2026-05-27"
    )

    # Add nested quality metrics
    metrics3.add_nested("quality.mmlu", 0.72)
    metrics3.add_nested("quality.mmlu.details.by_subject.math", 0.68)
    metrics3.add_nested("quality.mmlu.details.by_subject.history", 0.75)

    metrics3.add_nested("quality.gsm8k", 0.65)
    metrics3.add_nested("quality.humaneval", 0.42)

    print(metrics3.to_dict())
    print()

    # Example 4: Load from existing dict
    print("=== Example 4: From dict ===")
    existing_data = {
        "model": "qwen3.6-int8-awq",
        "gpu": "RTX3090",
        "date": "2026-05-27",
        "accuracy": 0.92,
        "latency_metrics": {
            "ttft_median_ms": 38.5,
            "tok_s_median": 95.2
        },
        "config": {
            "tensor_parallel_size": 2
        }
    }

    metrics4 = Metrics.from_dict(existing_data)
    print(metrics4.to_dict())
    print()

    # Example 5: Save to file
    print("=== Example 5: Save to file ===")
    metrics5 = Metrics(
        model="qwen3.6-int4-awq",
        gpu="RTX3090",
        date="2026-05-27"
    )

    # Add all metric types
    metrics5.add_group("gpu",
        utilization_percent=82.0,
        temperature_c=70
    )
    metrics5.add_group("latency",
        ttft_median_ms=42.0,
        tok_s_median=92.5
    )
    metrics5.add_nested("quality.mmlu", 0.74)
    metrics5.add_nested("quality.gsm8k", 0.67)

    # Save
    output_path = "reports/data/example-benchmark.json"
    metrics5.save(output_path)
    print(f"Saved! Run: python3 src/tools/validate_result.py --source {output_path}")


if __name__ == "__main__":
    main()
