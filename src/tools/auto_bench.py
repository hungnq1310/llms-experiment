#!/usr/bin/env python3
"""Automated vLLM benchmarking with iterative tuning.

Orchestrates the full pipeline:
1. Hardware detection
2. LLM-based config generation
3. Deployment
4. Benchmark execution
5. Result analysis
6. Iterative improvement

Usage:
    python3 auto_bench.py --model /app/models/Qwen3.6-27B-FP8 --max-iterations 3
"""

import argparse
import json
import os
import subprocess
import sys
import time
import yaml
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from llm.client import LLMClient
from llm.config_generator import ConfigGenerator
from llm.result_analyzer import ResultAnalyzer
from tools.detect_hardware import detect_hardware


class AutoBench:
    """Automated vLLM benchmarking with iterative tuning."""

    def __init__(
        self,
        model_path: str,
        max_iterations: int = 5,
        convergence_threshold: float = 0.05,
        performance_goal: str = "balanced",
        experiment_name: Optional[str] = None
    ):
        """Initialize auto benchmark.

        Args:
            model_path: Path to model weights
            max_iterations: Maximum tuning iterations
            convergence_threshold: Stop if improvement < threshold (as fraction)
            performance_goal: Performance target (latency/throughput/balanced)
            experiment_name: Name for this experiment (auto-generated if None)
        """
        self.model_path = model_path
        self.max_iterations = max_iterations
        self.convergence_threshold = convergence_threshold
        self.performance_goal = performance_goal
        self.experiment_name = experiment_name or f"auto-{datetime.now().strftime('%Y%m%d-%H%M%S')}"

        # Initialize components
        self.hardware = detect_hardware()
        self.config_generator = ConfigGenerator()
        self.result_analyzer = ResultAnalyzer()

        # Track results
        self.iteration_results: List[Dict] = []
        self.best_result: Optional[Dict] = None

        # Experiment directory
        self.experiment_dir = Path(f"outputs/exps/{self.experiment_name}")
        self._setup_experiment_dir()

    def _setup_experiment_dir(self):
        """Create experiment directory structure."""
        self.experiment_dir.mkdir(parents=True, exist_ok=True)
        (self.experiment_dir / "data").mkdir(exist_ok=True)
        (self.experiment_dir / "metrics").mkdir(exist_ok=True)

        # Save hardware profile
        with open(self.experiment_dir / "hardware.json", "w") as f:
            json.dump(self.hardware, f, indent=2)

    def _generate_config(self, iteration: int) -> Dict:
        """Generate configuration using LLM.

        Args:
            iteration: Current iteration number

        Returns:
            Generated configuration
        """
        print(f"\n{'='*60}")
        print(f"Iteration {iteration + 1}/{self.max_iterations}: Generating config")
        print(f"{'='*60}")

        # Get previous results for context
        previous_results = None
        if iteration > 0 and self.iteration_results:
            previous_results = self.iteration_results[-1]

        # Model info
        model_info = {
            "path": self.model_path,
            "size": self._extract_model_size(),
            "context_length": 32768  # Default, could be auto-detected
        }

        # Generate config
        result = self.config_generator.generate(
            hardware_profile=self.hardware,
            model_info=model_info,
            performance_goal=self.performance_goal,
            iteration=iteration,
            max_iterations=self.max_iterations,
            previous_results=previous_results
        )

        if "error" in result:
            print(f"Error generating config: {result['error']}")
            return None

        config = result["config"]
        print(f"Generated config:")
        print(yaml.dump(config, default_flow_style=False))

        # Save config
        config_path = self.experiment_dir / "metrics" / "config.yaml"
        with open(config_path, "w") as f:
            yaml.dump(config, f)

        return config

    def _extract_model_size(self) -> str:
        """Extract model size from model path."""
        # Try to extract from path (e.g., "Qwen3.6-27B" -> "27B")
        path_parts = Path(self.model_path).parts
        for part in reversed(path_parts):
            if "B" in part and any(c.isdigit() for c in part):
                # Extract size (e.g., "27B" from "Qwen3.6-27B-FP8")
                import re
                match = re.search(r'(\d+(?:\.\d+)?)B', part)
                if match:
                    return match.group(1) + "B"
        return "unknown"

    def _deploy_model(self, config: Dict) -> bool:
        """Deploy model with given configuration.

        Args:
            config: vLLM configuration

        Returns:
            True if deployment successful
        """
        print("\nDeploying model...")

        # Save config to docker-compose
        # For now, use existing vllm-deploy skill
        try:
            # Update docker-compose.yaml with config
            result = subprocess.run(
                ["./skills/vllm-deploy/driver.sh",
                 "--config", f"{self.experiment_dir}/metrics/config.yaml",
                 "--model", self.model_path],
                capture_output=True,
                text=True,
                timeout=300  # 5 minutes
            )

            if result.returncode != 0:
                print(f"Deployment failed: {result.stderr}")
                return False

            print("Deployment successful")
            return True

        except subprocess.TimeoutExpired:
            print("Deployment timed out")
            return False
        except Exception as e:
            print(f"Deployment error: {e}")
            return False

    def _run_benchmark(self) -> Optional[Dict]:
        """Run benchmark and collect results.

        Returns:
            Benchmark results or None if failed
        """
        print("\nRunning benchmark...")

        try:
            # Run vllm_bench.py
            result = subprocess.run(
                ["python3", "src/scripts/vllm_bench.py",
                 "--server", "http://localhost:8585",
                 "--runs", "10",
                 "--stream"],
                capture_output=True,
                text=True,
                timeout=600  # 10 minutes
            )

            if result.returncode != 0:
                print(f"Benchmark failed: {result.stderr}")
                return None

            # Parse results
            # The script outputs JSON to stdout
            results = json.loads(result.stdout)

            print(f"Benchmark completed:")
            print(f"  TTFT avg: {results.get('latency_metrics', {}).get('ttft_avg_ms', 'N/A')}ms")
            print(f"  Throughput: {results.get('throughput_metrics', {}).get('tokens_per_second', 'N/A')} tokens/s")

            return results

        except subprocess.TimeoutExpired:
            print("Benchmark timed out")
            return None
        except json.JSONDecodeError as e:
            print(f"Failed to parse benchmark results: {e}")
            return None
        except Exception as e:
            print(f"Benchmark error: {e}")
            return None

    def _analyze_results(self, results: Dict, config: Dict) -> Dict:
        """Analyze results using LLM.

        Args:
            results: Benchmark results
            config: Configuration used

        Returns:
            Analysis with suggestions
        """
        print("\nAnalyzing results...")

        # Get previous results for comparison
        previous = self.iteration_results[-1] if self.iteration_results else None

        analysis = self.result_analyzer.analyze(
            results=results,
            config=config,
            hardware=self.hardware,
            previous=previous
        )

        if "error" in analysis:
            print(f"Analysis failed: {analysis['error']}")
            return {}

        print(f"Analysis:")
        print(f"  Focus: {analysis.get('focus', 'N/A')}")
        print(f"  Confidence: {analysis.get('confidence', 'N/A')}")
        print(f"  Suggestions: {', '.join(analysis.get('suggestions', []))}")

        return analysis

    def _check_convergence(self) -> bool:
        """Check if results have converged.

        Returns:
            True if converged (should stop iterating)
        """
        if len(self.iteration_results) < 2:
            return False

        # Compare last two results
        prev = self.iteration_results[-2]
        curr = self.iteration_results[-1]

        # Get primary metric based on goal
        if self.performance_goal == "latency":
            # Lower TTFT is better
            prev_metric = prev.get("metrics", {}).get("latency_metrics", {}).get("ttft_avg_ms")
            curr_metric = curr.get("metrics", {}).get("latency_metrics", {}).get("ttft_avg_ms")
            if prev_metric and curr_metric:
                improvement = (prev_metric - curr_metric) / prev_metric
                return abs(improvement) < self.convergence_threshold

        elif self.performance_goal == "throughput":
            # Higher throughput is better
            prev_metric = prev.get("metrics", {}).get("throughput_metrics", {}).get("tokens_per_second")
            curr_metric = curr.get("metrics", {}).get("throughput_metrics", {}).get("tokens_per_second")
            if prev_metric and curr_metric:
                improvement = (curr_metric - prev_metric) / prev_metric
                return abs(improvement) < self.convergence_threshold

        else:  # balanced
            # Check both
            prev_ttft = prev.get("metrics", {}).get("latency_metrics", {}).get("ttft_avg_ms")
            curr_ttft = curr.get("metrics", {}).get("latency_metrics", {}).get("ttft_avg_ms")
            prev_tps = prev.get("metrics", {}).get("throughput_metrics", {}).get("tokens_per_second")
            curr_tps = curr.get("metrics", {}).get("throughput_metrics", {}).get("tokens_per_second")

            if prev_ttft and curr_ttft and prev_tps and curr_tps:
                ttft_improvement = (prev_ttft - curr_ttft) / prev_ttft
                tps_improvement = (curr_tps - prev_tps) / prev_tps
                return abs(ttft_improvement) < self.convergence_threshold and abs(tps_improvement) < self.convergence_threshold

        return False

    def _update_best_result(self, results: Dict, config: Dict):
        """Update best result if current is better."""
        if not self.best_result:
            self.best_result = {"results": results, "config": config}
            return

        # Compare based on goal
        if self.performance_goal == "latency":
            curr_ttft = results.get("latency_metrics", {}).get("ttft_avg_ms")
            best_ttft = self.best_result["results"].get("latency_metrics", {}).get("ttft_avg_ms")
            if curr_ttft and best_ttft and curr_ttft < best_ttft:
                self.best_result = {"results": results, "config": config}

        elif self.performance_goal == "throughput":
            curr_tps = results.get("throughput_metrics", {}).get("tokens_per_second")
            best_tps = self.best_result["results"].get("throughput_metrics", {}).get("tokens_per_second")
            if curr_tps and best_tps and curr_tps > best_tps:
                self.best_result = {"results": results, "config": config}

        else:  # balanced
            curr_ttft = results.get("latency_metrics", {}).get("ttft_avg_ms")
            best_ttft = self.best_result["results"].get("latency_metrics", {}).get("ttft_avg_ms")
            curr_tps = results.get("throughput_metrics", {}).get("tokens_per_second")
            best_tps = self.best_result["results"].get("throughput_metrics", {}).get("tokens_per_second")

            if curr_ttft and curr_tps and best_ttft and best_tps:
                # Combined score: lower TTFT and higher TPS is better
                curr_score = curr_tps / curr_ttft
                best_score = best_tps / best_ttft
                if curr_score > best_score:
                    self.best_result = {"results": results, "config": config}

    def run(self) -> Dict:
        """Run full automated benchmark pipeline.

        Returns:
            Best result with configuration
        """
        print(f"\nStarting AutoBench: {self.experiment_name}")
        print(f"Model: {self.model_path}")
        print(f"Hardware: {self.hardware.get('gpu_name', 'Unknown')} - {self.hardware.get('vram_gb', 0)}GB")
        print(f"Goal: {self.performance_goal}")
        print(f"Max iterations: {self.max_iterations}")
        print(f"Experiment dir: {self.experiment_dir}")

        for iteration in range(self.max_iterations):
            # Generate config
            config = self._generate_config(iteration)
            if not config:
                print("Failed to generate config, stopping")
                break

            # Deploy
            if not self._deploy_model(config):
                print("Failed to deploy, stopping")
                break

            # Benchmark
            results = self._run_benchmark()
            if not results:
                print("Benchmark failed, trying next iteration")
                continue

            # Analyze
            analysis = self._analyze_results(results, config)

            # Store results
            self.iteration_results.append({
                "iteration": iteration,
                "config": config,
                "metrics": results,
                "analysis": analysis,
                "timestamp": datetime.now().isoformat()
            })

            # Update best
            self._update_best_result(results, config)

            # Check convergence
            if self._check_convergence():
                print(f"\nConverged after {iteration + 1} iterations")
                break

            # Small delay between iterations
            if iteration < self.max_iterations - 1:
                print("\nWaiting 5 seconds before next iteration...")
                time.sleep(5)

        # Save all results
        self._save_results()

        return self.best_result

    def _save_results(self):
        """Save all results to file."""
        results_file = self.experiment_dir / "metrics" / "results.json"

        output = {
            "experiment_name": self.experiment_name,
            "model": self.model_path,
            "hardware": self.hardware,
            "performance_goal": self.performance_goal,
            "iterations": self.iteration_results,
            "best_result": self.best_result,
            "timestamp": datetime.now().isoformat()
        }

        with open(results_file, "w") as f:
            json.dump(output, f, indent=2)

        print(f"\nResults saved to {results_file}")


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Automated vLLM benchmarking with iterative tuning"
    )
    parser.add_argument("--model", required=True, help="Model path")
    parser.add_argument("--max-iterations", type=int, default=5, help="Maximum iterations")
    parser.add_argument("--convergence", type=float, default=0.05, help="Convergence threshold")
    parser.add_argument("--goal", default="balanced", choices=["latency", "throughput", "balanced"],
                        help="Performance goal")
    parser.add_argument("--name", help="Experiment name")

    args = parser.parse_args()

    # Run auto bench
    auto_bench = AutoBench(
        model_path=args.model,
        max_iterations=args.max_iterations,
        convergence_threshold=args.convergence,
        performance_goal=args.goal,
        experiment_name=args.name
    )

    best_result = auto_bench.run()

    if best_result:
        print(f"\n{'='*60}")
        print("AutoBench completed successfully!")
        print(f"{'='*60}")
        print(f"Best config saved to: {auto_bench.experiment_dir}/metrics/config.yaml")
        print(f"All results: {auto_bench.experiment_dir}/metrics/results.json")
    else:
        print("\nAutoBench failed")
        sys.exit(1)


if __name__ == "__main__":
    main()
