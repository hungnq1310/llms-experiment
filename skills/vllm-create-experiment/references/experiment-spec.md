# Experiment Structure Specification

Defines the folder structure and files for LLM benchmark experiments.

## Directory Structure

```
outputs/exps/<experiment-name>/
├── data/                  # Input prompts, test cases
│   ├── prompts.json       # Optional: structured prompts
│   └── test_cases.txt     # Optional: plain text test cases
├── metrics/
│   ├── config.yaml        # Metrics configuration
│   └── results.json       # Output (create with Metrics class)
└── README.md              # Experiment description
```

## File Formats

### metrics/config.yaml

Defines which metrics to collect:

```yaml
# Metrics configuration for this experiment

metrics:
  - name: exact_match
    threshold: 0.9

  - name: rouge_l
    max_n: 4
```

### metrics/results.json

Benchmark results in Metrics format (see [bench/references/metrics-format.md](../../../bench/references/metrics-format.md)).

### README.md Template

```markdown
# Experiment: <name>

Created: YYYY-MM-DD HH:MM

## Purpose
[Describe what this experiment tests]

## Structure
- `data/` - Input data for evaluation
- `metrics/` - Configuration and results

## Usage
```bash
# Run your evaluation
# Save results to metrics/results.json using Metrics class

# Ingest to wiki
cp metrics/results.json ../../../outputs/exps/
python3 ../../../src/tools/ingest.py --source ../../../outputs/exps/results.json
```

## Results
[Document findings here]
```

## Naming Convention

Experiment names should follow:
```
<model>-<config>-<gpu>-<sequence>
```

Examples:
- `llama3-int4-awq-rtx3090-001`
- `llama-3-70b-fp8-2xh100-001`
- `mistral-7b-gptq-rtx4090-001`

## Creating Experiments

### Using the driver
```bash
./skills/create-experiment/driver.sh my-experiment
./skills/create-experiment/driver.sh my-experiment --data data/prompts.json
```

### Using the Python script
```bash
python3 src/tools/create_exp.py my-experiment
python3 src/tools/create_exp.py my-experiment --data data/prompts.json
```

## Integration with Wiki

To ingest experiment results to the wiki:

1. Save results to `metrics/results.json` using the `Metrics` class
2. Copy to `outputs/exps/` with proper naming:
   ```bash
   cp metrics/results.json outputs/exps/<model>-<gpu>-$(date +%Y%m%d-%H%M%S).json
   ```
3. Run ingest:
   ```bash
   python3 src/tools/ingest.py --source outputs/exps/<file>.json
   ```

The wiki entry will be created at:
```
wiki/benchmark-results/<model>-<gpu>-<timestamp>.md
```
