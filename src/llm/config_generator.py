#!/usr/bin/env python3
"""LLM-based vLLM configuration generator.

Uses an LLM to generate optimized vLLM serving configurations
based on hardware constraints and performance goals.
"""

import json
import sys
import yaml
from pathlib import Path
from typing import Dict, Optional
from llm.client import get_client_for_profile


class ConfigGenerator:
    """Generate vLLM configurations using LLM."""

    def __init__(self, prompt_dir: str = "prompts"):
        """Initialize config generator.

        Args:
            prompt_dir: Directory containing prompt templates
        """
        self.prompt_dir = Path(prompt_dir)
        self.generator_template = self._load_template("generator.yaml")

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
        hardware_profile: Dict,
        model_info: Dict,
        performance_goal: str = "balanced",
        iteration: int = 0,
        max_iterations: int = 5,
        previous_results: Optional[Dict] = None
    ) -> tuple:
        """Format the prompt with variables.

        Args:
            hardware_profile: Hardware detection results
            model_info: Model information
            performance_goal: Performance target (latency/throughput/balanced)
            iteration: Current iteration number
            max_iterations: Maximum iterations
            previous_results: Results from previous run (if any)

        Returns:
            Tuple of (system_prompt, user_prompt)
        """
        system_prompt = self.generator_template.get("system", "")

        # Prepare previous config YAML
        previous_config_yaml = "N/A"
        if previous_results and "config" in previous_results:
            previous_config_yaml = yaml.dump(
                previous_results["config"],
                default_flow_style=False
            )

        # Prepare previous results summary
        previous_results_summary = "N/A"
        if previous_results and "metrics" in previous_results:
            metrics = previous_results["metrics"]
            summary_parts = []
            if "latency_metrics" in metrics:
                lm = metrics["latency_metrics"]
                summary_parts.append(f"TTFT: {lm.get('ttft_avg_ms', 'N/A')}ms")
            if "throughput_metrics" in metrics:
                tm = metrics["throughput_metrics"]
                summary_parts.append(f"Throughput: {tm.get('tokens_per_second', 'N/A')} tokens/s")
            if "gpu_metrics" in metrics:
                gm = metrics["gpu_metrics"]
                summary_parts.append(f"GPU util: {gm.get('utilization_percent', 'N/A')}%")
            previous_results_summary = ", ".join(summary_parts) if summary_parts else "N/A"

        user_prompt = self.generator_template["user"].format(
            gpu_name=hardware_profile.get("gpu_name", "Unknown"),
            vram_gb=hardware_profile.get("vram_gb", 0),
            device_count=hardware_profile.get("device_count", 1),
            compute_capability=hardware_profile.get("compute_capability", "unknown"),
            model_path=model_info.get("path", "/app/models/model"),
            model_size=model_info.get("size", "unknown"),
            context_length=model_info.get("context_length", 32768),
            performance_goal=performance_goal,
            max_latency_ms=performance_goal.get("max_latency_ms", "N/A") if isinstance(performance_goal, dict) else "N/A",
            min_throughput=performance_goal.get("min_throughput", "N/A") if isinstance(performance_goal, dict) else "N/A",
            iteration=iteration,
            max_iterations=max_iterations,
            previous_config_yaml=previous_config_yaml,
            previous_results_summary=previous_results_summary
        )

        return system_prompt, user_prompt

    def generate(
        self,
        hardware_profile: Dict,
        model_info: Dict,
        performance_goal: str = "balanced",
        iteration: int = 0,
        max_iterations: int = 5,
        previous_results: Optional[Dict] = None
    ) -> Dict:
        """Generate vLLM configuration using LLM.

        Args:
            hardware_profile: Hardware detection results
            model_info: Model information (path, size, context_length)
            performance_goal: Performance target (latency/throughput/balanced) or dict
            iteration: Current iteration number
            max_iterations: Maximum iterations
            previous_results: Results from previous run (if any)

        Returns:
            Dict with generated vLLM configuration
        """
        # Format prompts
        system_prompt, user_prompt = self._format_prompt(
            hardware_profile=hardware_profile,
            model_info=model_info,
            performance_goal=performance_goal,
            iteration=iteration,
            max_iterations=max_iterations,
            previous_results=previous_results
        )

        # Get LLM client with 'generation' profile
        client = get_client_for_profile("generation")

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

            # Extract and parse YAML response
            config_yaml = response.choices[0].message.content

            # Try to extract YAML from response (in case there's extra text)
            yaml_start = config_yaml.find("```yaml")
            if yaml_start != -1:
                yaml_start = config_yaml.find("\n", yaml_start) + 1
                yaml_end = config_yaml.find("```", yaml_start)
                config_yaml = config_yaml[yaml_start:yaml_end]

            config = yaml.safe_load(config_yaml)

            return {
                "config": config,
                "raw_response": response.choices[0].message.content,
                "iteration": iteration
            }

        except Exception as e:
            return {
                "error": str(e),
                "config": None,
                "iteration": iteration
            }


def main():
    """CLI entry point for config generation."""
    import argparse

    parser = argparse.ArgumentParser(description="Generate vLLM configuration using LLM")
    parser.add_argument("--hardware", required=True, help="Hardware profile JSON file")
    parser.add_argument("--model-path", required=True, help="Model path")
    parser.add_argument("--model-size", default="unknown", help="Model size (e.g., 7B, 27B)")
    parser.add_argument("--context-length", type=int, default=32768, help="Context length")
    parser.add_argument("--goal", default="balanced", help="Performance goal")
    parser.add_argument("--iteration", type=int, default=0, help="Iteration number")
    parser.add_argument("--output", help="Output YAML file")

    args = parser.parse_args()

    # Load hardware profile
    with open(args.hardware) as f:
        hardware = json.load(f)

    # Model info
    model_info = {
        "path": args.model_path,
        "size": args.model_size,
        "context_length": args.context_length
    }

    # Generate config
    generator = ConfigGenerator()
    result = generator.generate(
        hardware_profile=hardware,
        model_info=model_info,
        performance_goal=args.goal,
        iteration=args.iteration
    )

    if "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)

    # Output
    config_yaml = yaml.dump(result["config"], default_flow_style=False)

    if args.output:
        with open(args.output, "w") as f:
            f.write(config_yaml)
        print(f"Config written to {args.output}")
    else:
        print(config_yaml)


if __name__ == "__main__":
    main()
