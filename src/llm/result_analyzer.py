#!/usr/bin/env python3
"""LLM-based vLLM result analyzer.

Uses an LLM to analyze benchmark results and suggest
configuration improvements.
"""

import json
import sys
import yaml
from pathlib import Path
from typing import Dict, Optional
from llm.client import get_client_for_profile


class ResultAnalyzer:
    """Analyze vLLM benchmark results using LLM."""

    def __init__(self, prompt_dir: str = "prompts"):
        """Initialize result analyzer.

        Args:
            prompt_dir: Directory containing prompt templates
        """
        self.prompt_dir = Path(prompt_dir)
        self.analyzer_template = self._load_template("analyzer.yaml")

    def _load_template(self, name: str) -> Dict:
        """Load prompt template from YAML file.

        Args:
            name: Name of the template file

        Returns:
            Dict with system and user prompts
        """
        template_path = self.prompt_dir / name
        if not template_path.exists():
            raise FileNotFoundError(f"Template not found: {template_path}")

        with open(template_path) as f:
            return yaml.safe_load(f)

    def _format_prompt(
        self,
        results: Dict,
        config: Dict,
        hardware: Dict,
        previous: Optional[Dict] = None
    ) -> tuple:
        """Format the prompt with variables.

        Args:
            results: Current benchmark results
            config: vLLM configuration used
            hardware: Hardware profile
            previous: Previous run results (if any)

        Returns:
            Tuple of (system_prompt, user_prompt)
        """
        system_prompt = self.analyzer_template.get("system", "")

        # Hardware summary
        hardware_summary = (
            f"GPU: {hardware.get('gpu_name', 'Unknown')}, "
            f"VRAM: {hardware.get('vram_gb', 0)}GB, "
            f"Devices: {hardware.get('device_count', 1)}"
        )

        # Config YAML
        config_yaml = yaml.dump(config, default_flow_style=False)

        # Results summary
        results_summary = []
        if "latency_metrics" in results:
            lm = results["latency_metrics"]
            results_summary.append(
                f"TTFT avg/p50/p95: {lm.get('ttft_avg_ms', 'N/A')}/"
                f"{lm.get('ttft_p50_ms', 'N/A')}/"
                f"{lm.get('ttft_p95_ms', 'N/A')} ms"
            )
        if "throughput_metrics" in results:
            tm = results["throughput_metrics"]
            results_summary.append(
                f"Throughput: {tm.get('tokens_per_second', 'N/A')} tokens/s"
            )
        if "gpu_metrics" in results:
            gm = results["gpu_metrics"]
            results_summary.append(
                f"GPU: {gm.get('utilization_percent', 'N/A')}% util, "
                f"{gm.get('memory_used_gb', 'N/A')}GB / "
                f"{gm.get('memory_total_gb', 'N/A')}GB VRAM"
            )
        results_summary_str = "\n".join(results_summary) if results_summary else "No metrics"

        # Extract metrics for formatting
        ttft_metrics = "N/A"
        throughput_metrics = "N/A"
        gpu_utilization = "N/A"
        gpu_memory_used = "N/A"
        gpu_memory_total = "N/A"
        errors = "None"

        if "latency_metrics" in results:
            lm = results["latency_metrics"]
            ttft_metrics = (
                f"avg={lm.get('ttft_avg_ms', 'N/A')}ms, "
                f"p50={lm.get('ttft_p50_ms', 'N/A')}ms, "
                f"p95={lm.get('ttft_p95_ms', 'N/A')}ms"
            )

        if "throughput_metrics" in results:
            tm = results["throughput_metrics"]
            throughput_metrics = f"{tm.get('tokens_per_second', 'N/A')} tokens/s"

        if "gpu_metrics" in results:
            gm = results["gpu_metrics"]
            gpu_utilization = str(gm.get('utilization_percent', 'N/A'))
            gpu_memory_used = str(gm.get('memory_used_gb', 'N/A'))
            gpu_memory_total = str(gm.get('memory_total_gb', 'N/A'))

        if "errors" in results and results["errors"]:
            errors = ", ".join(results["errors"])

        # Previous comparison
        previous_comparison = "N/A"
        if previous and "metrics" in previous:
            prev_metrics = previous["metrics"]
            comparison = []

            if "latency_metrics" in results and "latency_metrics" in prev_metrics:
                curr_ttft = results["latency_metrics"].get("ttft_avg_ms")
                prev_ttft = prev_metrics["latency_metrics"].get("ttft_avg_ms")
                if curr_ttft and prev_ttft:
                    diff = curr_ttft - prev_ttft
                    comparison.append(f"TTFT: {diff:+.1f}ms")

            if "throughput_metrics" in results and "throughput_metrics" in prev_metrics:
                curr_tps = results["throughput_metrics"].get("tokens_per_second")
                prev_tps = prev_metrics["throughput_metrics"].get("tokens_per_second")
                if curr_tps and prev_tps:
                    diff = curr_tps - prev_tps
                    comparison.append(f"Throughput: {diff:+.1f} tokens/s")

            previous_comparison = ", ".join(comparison) if comparison else "N/A"

        user_prompt = self.analyzer_template["user"].format(
            hardware_summary=hardware_summary,
            config_yaml=config_yaml,
            results_summary=results_summary_str,
            ttft_metrics=ttft_metrics,
            throughput_metrics=throughput_metrics,
            gpu_utilization=gpu_utilization,
            gpu_memory_used=gpu_memory_used,
            gpu_memory_total=gpu_memory_total,
            errors=errors,
            previous_comparison=previous_comparison
        )

        return system_prompt, user_prompt

    def analyze(
        self,
        results: Dict,
        config: Dict,
        hardware: Dict,
        previous: Optional[Dict] = None
    ) -> Dict:
        """Analyze benchmark results using LLM.

        Args:
            results: Current benchmark results
            config: vLLM configuration used
            hardware: Hardware profile
            previous: Previous run results (if any)

        Returns:
            Dict with analysis, suggestions, and next_config_focus
        """
        # Format prompts
        system_prompt, user_prompt = self._format_prompt(
            results=results,
            config=config,
            hardware=hardware,
            previous=previous
        )

        # Get LLM client with 'analysis' profile
        client = get_client_for_profile("analysis")

        try:
            # Call LLM
            response = client.get_client().chat.completions.create(
                model=client.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=client.temperature,
                max_tokens=client.max_tokens
            )

            # Parse JSON response
            response_text = response.choices[0].message.content

            # Try to extract JSON from response
            json_start = response_text.find("{")
            json_end = response_text.rfind("}") + 1
            if json_start != -1 and json_end > json_start:
                response_text = response_text[json_start:json_end]

            analysis = json.loads(response_text)

            return {
                "analysis": analysis.get("analysis", ""),
                "suggestions": analysis.get("suggestions", []),
                "focus": analysis.get("focus", "balanced"),
                "confidence": analysis.get("confidence", "medium"),
                "raw_response": response.choices[0].message.content
            }

        except Exception as e:
            return {
                "error": str(e),
                "analysis": "",
                "suggestions": [],
                "focus": "balanced",
                "confidence": "low"
            }


def main():
    """CLI entry point for result analysis."""
    import argparse

    parser = argparse.ArgumentParser(description="Analyze vLLM benchmark results using LLM")
    parser.add_argument("--results", required=True, help="Results JSON file")
    parser.add_argument("--config", required=True, help="Config YAML file used for benchmark")
    parser.add_argument("--hardware", required=True, help="Hardware profile JSON file")
    parser.add_argument("--previous", help="Previous results JSON file (for comparison)")
    parser.add_argument("--output", help="Output JSON file")

    args = parser.parse_args()

    # Load data
    with open(args.results) as f:
        results = json.load(f)

    with open(args.config) as f:
        config = yaml.safe_load(f)

    with open(args.hardware) as f:
        hardware = json.load(f)

    previous = None
    if args.previous:
        with open(args.previous) as f:
            previous = json.load(f)

    # Analyze
    analyzer = ResultAnalyzer()
    analysis = analyzer.analyze(
        results=results,
        config=config,
        hardware=hardware,
        previous=previous
    )

    if "error" in analysis:
        print(f"Error: {analysis['error']}", file=sys.stderr)
        sys.exit(1)

    # Output
    analysis_json = json.dumps(analysis, indent=2)

    if args.output:
        with open(args.output, "w") as f:
            f.write(analysis_json)
        print(f"Analysis written to {args.output}")
    else:
        print(analysis_json)


if __name__ == "__main__":
    main()
