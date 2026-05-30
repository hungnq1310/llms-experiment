# vLLM Auto Benchmarking Skill

LLM-driven automated vLLM benchmark configuration and tuning.

## Overview

This skill automates the entire vLLM benchmark workflow:
1. **Hardware Detection** - Auto-detects GPU, VRAM, and system capabilities
2. **Config Generation** - Uses LLM to generate optimized vLLM configurations
3. **Deployment** - Deploys model with generated config
4. **Benchmarking** - Runs performance tests
5. **Analysis** - Analyzes results and suggests improvements
6. **Iteration** - Repeats until converged or max iterations reached

## Usage

```bash
# Basic usage
./skills/vllm-auto-bench/driver.sh --model models/Qwen3.6-27B-FP8

# With custom options
./skills/vllm-auto-bench/driver.sh \
  --model models/llama-3-70b \
  --goal latency \
  --max-iterations 3 \
  --convergence 0.03

# Named experiment
./skills/vllm-auto-bench/driver.sh \
  --model models/Qwen3.6-27B-FP8 \
  --name my-experiment
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--model PATH` | Model path (required) | - |
| `--max-iterations N` | Maximum tuning iterations | 5 |
| `--convergence FLOAT` | Convergence threshold | 0.05 |
| `--goal GOAL` | Performance goal | balanced |
| `--name NAME` | Experiment name | auto-generated |

### Performance Goals

- **latency** - Minimize TTFT (time to first token)
- **throughput** - Maximize tokens/second
- **balanced** - Balance latency and throughput

## Output Structure

Results are saved to `outputs/exps/<experiment-name>/`:

```
outputs/exps/auto-20250129-123456/
├── data/                      # Input prompts (for future use)
├── metrics/
│   ├── config.yaml            # Generated vLLM config
│   └── results.json           # All benchmark results
├── hardware.json              # Hardware detection results
└── README.md                  # Experiment summary
```

## Configuration

### LLM Configuration

Edit `configs/llm.yaml` to configure which LLM to use for config generation:

```yaml
generation:
  model: "claude-sonnet-4-6"  # or local endpoint
  temperature: 0.3
  max_tokens: 2000
```

### Prompt Templates

Edit prompts in `prompts/` directory:
- `generator.yaml` - Config generation prompt
- `analyzer.yaml` - Result analysis prompt
- `validator.yaml` - Config validation prompt

## Examples

See `examples/config-examples.md` for example vLLM configurations.

## Integration

### Ingest Results to Wiki

After benchmark completes:

```bash
./skills/vllm-ingest/driver.sh \
  --source outputs/exps/<experiment-name>/metrics/results.json
```

## Requirements

- Python 3.8+
- nvidia-smi (for GPU detection)
- Docker (for vLLM deployment)
- Required packages: `pyyaml`, `openai`
