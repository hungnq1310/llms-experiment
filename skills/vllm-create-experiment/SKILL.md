---
name: vllm-create-experiment
description: |
  Create experiment folder structure for LLM quality evaluation. Generates
  standardized directories with data/, metrics/, docker-compose.yaml, and README.md.
  Each experiment is self-contained with its own Docker configuration.

license: MIT
compatibility: "vllm-bench >= 1.0"
metadata:
  category: testing
  domain: software-engineering
  author: vllm-bench-team

allowed-tools: "Bash Read"
---

# vLLM Create Experiment Skill

Create structured, self-contained experiment folders for tracking LLM quality evaluations.

## When to Use

- Starting a new model evaluation
- Testing different prompt strategies
- Comparing quantization methods
- A/B testing model configurations

## Driver (Agent Path)

```bash
# Create experiment
./skills/vllm-create-experiment/driver.sh llama3-fp8-rtx3090-001

# With data copy
./skills/vllm-create-experiment/driver.sh my-exp --data data/prompts.json
```

**Creates:**
```
outputs/exps/<name>/
├── data/                  # Input prompts, test cases
├── metrics/
│   ├── config.yaml        # vLLM serving configuration
│   └── results.json       # Output (create with Metrics class)
├── docker-compose.yaml    # Per-experiment Docker setup
└── README.md              # Experiment description and usage
```

## Workflow

1. **Create experiment:**
   ```bash
   ./skills/vllm-create-experiment/driver.sh llama3-fp8-rtx3090-001
   ```

2. **Configure serving:**
   Edit `outputs/exps/<name>/metrics/config.yaml` with your model path and parameters

3. **Start the server:**
   ```bash
   cd outputs/exps/<name>/
   docker-compose up -d
   ```

4. **Run evaluation:**
   Execute model with test prompts

5. **Save results:**
   Use `Metrics` class to save to `metrics/results.json`

6. **Ingest to wiki:**
   ```bash
   cp outputs/exps/<name>/metrics/results.json data/
   python3 src/tools/ingest.py --source data/results.json
   ```

7. **Stop the server:**
   ```bash
   docker-compose down
   ```

## Naming Convention

```
<model>-<config>-<gpu>-<sequence>
```

Examples:
- `llama3-fp8-rtx3090-001`
- `mistral-int4-awq-2x3090-001`
- `llama-3-70b-int4-rtx3090-001`

## Quick Start

```bash
# Create experiment
./skills/vllm-create-experiment/driver.sh llama3-fp8-rtx3090-001

# Edit config with your model path
vim outputs/exps/llama3-fp8-rtx3090-001/metrics/config.yaml

# Start server
cd outputs/exps/llama3-fp8-rtx3090-001/
docker-compose up -d

# Run evaluation (your workflow)
# ...

# Save results with Metrics class
# See: src/metrics/metrics.py

# Stop server when done
docker-compose down
```

## Progressive Disclosure

- **Level 1**: This metadata (~150 tokens)
- **Level 2**: Full instructions above (~400 tokens)
- **Level 3**: See [`references/experiment-spec.md`](references/experiment-spec.md) for detailed structure
