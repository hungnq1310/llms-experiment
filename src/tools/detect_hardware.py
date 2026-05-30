#!/usr/bin/env python3
"""Hardware detection for vLLM benchmarking.

Detects GPU information including:
- GPU name and model
- VRAM per GPU and total
- Number of available GPUs
- Compute capability
- Driver version
"""

import json
import subprocess
import sys
from typing import Dict, List, Optional


def run_nvidia_smi() -> str:
    """Run nvidia-smi and return output."""
    try:
        result = subprocess.run(
            ["nvidia-smi", "--query-gpu=all", "--format=csv,noheader"],
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Error running nvidia-smi: {e}", file=sys.stderr)
        return ""


def parse_nvidia_smi(output: str) -> List[Dict]:
    """Parse nvidia-smi CSV output into structured data.

    Expected columns (varies by driver version):
    - name
    - pci.bus_id
    - driver_version
    - uuid
    - vram_total
    - vram_free
    - vram_used
    - utilization.gpu
    - utilization.memory
    - temperature.gpu
    - power.draw
    - clocks.current.graphics
    - clocks.current.sm
    """
    if not output:
        return []

    gpus = []
    for line in output.strip().split("\n"):
        if not line:
            continue

        # Parse CSV - handle quoted fields
        parts = [p.strip().strip('"') for p in line.split(",")]

        if len(parts) < 2:
            continue

        gpu_data = {
            "name": parts[0] if len(parts) > 0 else "Unknown",
            "pci_bus_id": parts[1] if len(parts) > 1 else "",
            "driver_version": None,
            "uuid": None,
            "vram_total_mb": None,
            "vram_free_mb": None,
            "vram_used_mb": None,
            "utilization_gpu": None,
            "utilization_memory": None,
            "temperature_gpu": None,
            "power_draw_w": None,
        }

        # Try to identify columns by content (flexible parsing)
        for i, part in enumerate(parts):
            part_lower = part.lower()

            # VRAM detection (e.g., "24576 MiB")
            if "mib" in part_lower or " mb" in part_lower:
                vram_mb = int("".join(filter(str.isdigit, part)))
                if gpu_data["vram_total_mb"] is None:
                    gpu_data["vram_total_mb"] = vram_mb
                elif gpu_data["vram_free_mb"] is None:
                    gpu_data["vram_free_mb"] = vram_mb
                elif gpu_data["vram_used_mb"] is None:
                    gpu_data["vram_used_mb"] = vram_mb

            # Utilization (e.g., "45 %")
            elif "%" in part:
                util = int("".join(filter(str.isdigit, part)))
                if gpu_data["utilization_gpu"] is None:
                    gpu_data["utilization_gpu"] = util
                elif gpu_data["utilization_memory"] is None:
                    gpu_data["utilization_memory"] = util

            # Temperature (e.g., "65 C")
            elif part.endswith("C") or "c" in part_lower:
                temp = int("".join(filter(str.isdigit, part)))
                if gpu_data["temperature_gpu"] is None:
                    gpu_data["temperature_gpu"] = temp

            # Power (e.g., "250 W")
            elif "w" in part_lower:
                power = int("".join(filter(str.isdigit, part)))
                if gpu_data["power_draw_w"] is None:
                    gpu_data["power_draw_w"] = power

            # Driver version (e.g., "535.104.05")
            elif "." in part and len(part.split(".")) >= 2:
                if gpu_data["driver_version"] is None:
                    gpu_data["driver_version"] = part

        gpus.append(gpu_data)

    return gpus


def get_compute_capability() -> Optional[str]:
    """Get GPU compute capability using cuda or deviceQuery."""
    try:
        # Try using deviceQuery if available
        result = subprocess.run(
            ["deviceQuery"],
            capture_output=True,
            text=True,
            check=False
        )
        if "CUDA Capability" in result.stdout:
            for line in result.stdout.split("\n"):
                if "CUDA Capability" in line:
                    # Extract version (e.g., "8.6")
                    import re
                    match = re.search(r"(\d+\.\d+)", line)
                    if match:
                        return match.group(1)
    except FileNotFoundError:
        pass

    # Fallback: common compute capabilities by GPU model
    return None


def detect_hardware() -> Dict:
    """Detect hardware profile for vLLM configuration.

    Returns:
        Dict with hardware information including:
        - gpu_name: Name of the GPU model
        - vram_gb: Total VRAM in GB
        - device_count: Number of GPUs
        - compute_capability: GPU compute capability (if available)
        - driver_version: NVIDIA driver version
    """
    nvidia_output = run_nvidia_smi()
    gpus = parse_nvidia_smi(nvidia_output)

    if not gpus:
        return {
            "error": "No GPUs detected or nvidia-smi not available",
            "gpu_name": "Unknown",
            "vram_gb": 0,
            "device_count": 0,
        }

    # Use first GPU as reference
    primary_gpu = gpus[0]

    # Calculate total VRAM
    total_vram_mb = sum(g["vram_total_mb"] or 0 for g in gpus)

    # Get GPU model name (clean it up)
    gpu_name = primary_gpu["name"]
    # Remove extra spaces and common suffixes
    gpu_name = " ".join(gpu_name.split())
    gpu_name = gpu_name.replace("NVIDIA ", "").replace(" ", "-")

    return {
        "gpu_name": gpu_name,
        "vram_gb": total_vram_mb // 1024 if total_vram_mb else 0,
        "vram_per_gpu_gb": primary_gpu["vram_total_mb"] // 1024 if primary_gpu["vram_total_mb"] else 0,
        "device_count": len(gpus),
        "compute_capability": get_compute_capability(),
        "driver_version": primary_gpu.get("driver_version"),
        "gpus": gpus,
    }


def main():
    """Main entry point for CLI usage."""
    hardware = detect_hardware()

    if "error" in hardware:
        print(f"Error: {hardware['error']}", file=sys.stderr)
        sys.exit(1)

    # Output as JSON
    print(json.dumps(hardware, indent=2))


if __name__ == "__main__":
    main()
