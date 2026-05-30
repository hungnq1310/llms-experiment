---
name: vllm-auto-bench
category: testing
description: LLM-driven automated vLLM benchmark tuning with iterative optimization
inputs:
  - model_path
  - performance_goal
outputs:
  - optimized_config
  - benchmark_results
---

# vLLM Auto Benchmarking

LLM-driven automated benchmark tuning for vLLM models.

## What It Does

1. Detects GPU hardware (VRAM, device count, capabilities)
2. Uses LLM to generate optimized vLLM configurations
3. Deploys model with generated config
4. Runs performance benchmarks (TTFT, throughput, GPU metrics)
5. Analyzes results and suggests improvements
6. Repeats until converged or max iterations reached

## Usage

```bash
# Basic usage
./driver.sh --model models/Qwen3.6-27B-FP8

# Latency optimization
./driver.sh --model models/Qwen3.6-27B-FP8 --goal latency --max-iterations 3

# Throughput optimization
./driver.sh --model models/llama-3-70b --goal throughput --convergence 0.03
```

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--model` | required | Model path |
| `--goal` | balanced | Performance goal (latency/throughput/balanced) |
| `--max-iterations` | 5 | Maximum tuning iterations |
| `--convergence` | 0.05 | Convergence threshold |
| `--name` | auto | Experiment name |

## Output

Results saved to `outputs/exps/<experiment-name>/`:
- `metrics/config.yaml` - Generated vLLM config
- `metrics/results.json` - All benchmark results
- `hardware.json` - Hardware detection results

## Configuration

Edit [configs/llm.yaml](../../configs/llm.yaml) to configure which LLM to use for config generation.

Edit [prompts/](../../prompts/) to customize generation and analysis prompts.
