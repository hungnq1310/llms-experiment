#!/usr/bin/env python3
"""Collect GPU runtime metrics using nvidia-smi."""

import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def get_gpu_info() -> dict:
    """Get GPU information from nvidia-smi.

    Returns:
        Dictionary with GPU metrics
    """
    queries = [
        "name",
        "memory.total",
        "memory.used",
        "utilization.gpu",
        "power.draw",
        "temperature.gpu",
        "driver_version"
    ]

    cmd = [
        "nvidia-smi",
        "--query-gpu=" + ",".join(queries),
        "--format=csv,noheader,nounits"
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error running nvidia-smi: {result.stderr}", file=sys.stderr)
        sys.exit(1)

    values = result.stdout.strip().split(", ")

    return {
        "name": values[0],
        "memory_total_mb": int(values[1]),
        "memory_used_mb": int(values[2]),
        "utilization_percent": float(values[3]),
        "power_draw_w": float(values[4]),
        "temperature_c": int(values[5]),
        "driver": values[6]
    }


def main():
    """Main entry point."""
    info = get_gpu_info()

    data = {
        "timestamp": datetime.now().isoformat(),
        "hardware": {
            "name": info["name"],
            "vram_gb": round(info["memory_total_mb"] / 1024, 2),
            "driver": info["driver"]
        },
        "runtime": {
            "utilization_percent": info["utilization_percent"],
            "power_draw_w": info["power_draw_w"],
            "temperature_c": info["temperature_c"],
            "vram_used_gb": round(info["memory_used_mb"] / 1024, 2)
        }
    }

    output_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("gpu-metrics.json")

    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)

    print(f"✓ GPU metrics saved to: {output_path}")


if __name__ == "__main__":
    main()
