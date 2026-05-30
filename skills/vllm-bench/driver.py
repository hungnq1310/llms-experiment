#!/usr/bin/env python3
"""vLLM Benchmark Driver

Runs benchmarks and saves results to reports/data/ with timestamp.
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Default values
DEFAULT_SERVER = "http://localhost:8585"
DEFAULT_RUNS = 10
DEFAULT_MAX_TOKENS = 512
DEFAULT_TEMPERATURE = 0.2
DEFAULT_TIMEOUT = 120.0
REPORTS_DIR = Path("reports/data")


def run_benchmark(
    server: str,
    runs: int,
    max_tokens: int,
    temperature: float,
    timeout: float,
    stream: bool,
    model: str = None,
    prompt: str = None,
) -> dict:
    """Run vLLM benchmark and parse results.

    Returns:
        dict with benchmark metrics
    """
    cmd = [
        sys.executable or "python3",
        "src/scripts/vllm_bench.py",
        "--server", server,
        "--runs", str(runs),
        "--max_tokens", str(max_tokens),
        "--temperature", str(temperature),
        "--timeout", str(timeout),
    ]

    if stream:
        cmd.append("--stream")

    if model:
        cmd.extend(["--model", model])

    if prompt:
        cmd.extend(["--prompt", prompt])

    print(f"Running: {' '.join(cmd)}")

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=timeout + 60,  # Extra buffer
    )

    if result.returncode != 0:
        print(f"STDOUT:\n{result.stdout}")
        print(f"STDERR:\n{result.stderr}")
        raise RuntimeError(f"Benchmark failed with exit code {result.returncode}")

    # Parse output for metrics (simplified - in real case would parse more carefully)
    output = result.stdout

    # Extract metrics from output (look for summary section)
    metrics = {
        "server": server,
        "runs": runs,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "stream": stream,
        "timestamp": datetime.now().isoformat(),
        "raw_output": output,
    }

    # Try to extract speed metrics from output
    import re

    # Look for "Speed(e2e): avg X tok/s"
    speed_match = re.search(r'Speed\(e2e\)\s*:\s*avg\s+(\d+\.?\d*)\s*tok/s', output)
    if speed_match:
        metrics["avg_tokens_per_second"] = float(speed_match.group(1))

    # Look for TTFT
    ttft_match = re.search(r'TTFT\s*:\s*avg\s+(\d+\.?\d*)\s+ms', output)
    if ttft_match:
        metrics["avg_ttft_ms"] = float(ttft_match.group(1))

    return metrics


def save_results(metrics: dict, output_dir: Path = None) -> Path:
    """Save benchmark results to JSON file.

    Returns:
        Path to saved file
    """
    if output_dir is None:
        output_dir = REPORTS_DIR

    output_dir.mkdir(parents=True, exist_ok=True)

    # Create filename with timestamp and key metrics
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    model_name = metrics.get("model", "unknown").replace("/", "-")
    filename = f"{model_name}-bench-{timestamp}.json"

    output_path = output_dir / filename

    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"\n✓ Results saved to: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Run vLLM benchmark and save results",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "--server",
        default=DEFAULT_SERVER,
        help="vLLM server URL",
    )

    parser.add_argument(
        "--runs",
        type=int,
        default=DEFAULT_RUNS,
        help="Number of benchmark runs",
    )

    parser.add_argument(
        "--max-tokens",
        type=int,
        default=DEFAULT_MAX_TOKENS,
        help="Max tokens per completion",
    )

    parser.add_argument(
        "--temperature",
        type=float,
        default=DEFAULT_TEMPERATURE,
        help="Sampling temperature",
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        help="HTTP timeout in seconds",
    )

    parser.add_argument(
        "--stream",
        action="store_true",
        default=True,
        help="Use streaming mode (measures TTFT)",
    )

    parser.add_argument(
        "--no-stream",
        action="store_false",
        dest="stream",
        help="Disable streaming mode",
    )

    parser.add_argument(
        "--model",
        help="Override model name (default: auto-detect from /v1/models)",
    )

    parser.add_argument(
        "--prompt",
        help='Custom prompt (default: built-in prompt about quantum computing)',
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output directory (default: reports/data/)",
    )

    parser.add_argument(
        "--ingest",
        action="store_true",
        help="Auto-ingest results to wiki after benchmark",
    )

    args = parser.parse_args()

    # Run benchmark
    try:
        metrics = run_benchmark(
            server=args.server,
            runs=args.runs,
            max_tokens=args.max_tokens,
            temperature=args.temperature,
            timeout=args.timeout,
            stream=args.stream,
            model=args.model,
            prompt=args.prompt,
        )
    except subprocess.TimeoutExpired:
        print(f"✗ Benchmark timed out after {args.timeout}s")
        sys.exit(1)
    except RuntimeError as e:
        print(f"✗ Benchmark failed: {e}")
        sys.exit(1)

    # Save results
    output_path = save_results(metrics, args.output)

    # Print summary
    print("\n=== Benchmark Summary ===")
    if "avg_tokens_per_second" in metrics:
        print(f"Average speed: {metrics['avg_tokens_per_second']:.2f} tok/s")
    if "avg_ttft_ms" in metrics:
        print(f"Average TTFT: {metrics['avg_ttft_ms']:.2f} ms")

    # Auto-ingest if requested
    if args.ingest:
        print("\nIngesting results to wiki...")
        try:
            subprocess.run(
                [sys.executable or "python3", "src/tools/ingest.py",
                 "--source", str(output_path)],
                check=True,
            )
            print("✓ Results ingested to wiki")
        except subprocess.CalledProcessError as e:
            print(f"⚠ Ingest failed: {e}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
