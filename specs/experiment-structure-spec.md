# LLM Quality Metrics Experiment Structure

## Purpose

Self-contained experiment folder for LLM quality evaluation.

## Structure

```
outputs/exps/<experiment-name>/
├── data/                  # Input data
│   ├── prompts.json       # Test prompts
│   └── references.json    # Reference answers (optional)
├── metrics/
│   ├── config.yaml        # Metrics configuration
│   └── results.json       # Metrics output
└── README.md
```

## Naming Convention

`<model>-<gpu>-<timestamp>` or descriptive:

```
outputs/exps/llama3-int4-rtx3090-001/
outputs/exps/mmlu-eval-batch-20260527/
```

## Folder Contents

### data/

Input data for quality evaluation.

```json
// prompts.json
[
  {"id": 1, "prompt": "What is 2+2?"},
  {"id": 2, "prompt": "Explain quantum computing"}
]
```

### metrics/

**config.yaml** - Metrics to evaluate:

```yaml
metrics:
  - name: exact_match
    threshold: 0.9

  - name: rouge_l
    max_n: 4
```

**results.json** - Output from `Metrics` class:

```json
{
  "model": "llama-3-70b",
  "gpu": "RTX3090",
  "date": "2026-05-27",
  "quality_metrics": {
    "exact_match": 0.85,
    "rouge_l": 0.72
  }
}
```

## Workflow

```bash
# 1. Create experiment
python3 src/tools/create_exp.py my-exp --data data/prompts.json

# 2. Run evaluation, save results
# Use Metrics class in your script

# 3. Ingest to wiki
python3 src/tools/ingest.py --source outputs/exps/my-exp/metrics/results.json
```

## Tool

```bash
python3 src/tools/create_exp.py <name> [--data <path>]
```
