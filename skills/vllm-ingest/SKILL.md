---
name: vllm-ingest
description: |
  Ingest benchmark JSON results into LLM-maintained wiki for tracking.
  Validates results, creates wiki pages, and updates indices. Use after
  running benchmarks to document performance metrics and configurations.

license: MIT
compatibility: "vllm-bench >= 1.0"
metadata:
  category: documentation
  domain: software-engineering
  author: vllm-bench-team

allowed-tools: "Bash Read"
---

# vLLM Ingest Skill

Ingest benchmark JSON results into the LLM-maintained wiki for tracking.

## When to Use

- After running benchmarks with vllm-bench
- After collecting metrics from experiments
- To document performance changes
- To update wiki with new results

## Driver (Agent Path)

```bash
# Ingest result file
./skills/vllm-ingest/driver.sh --source outputs/exps/llama-3-70b-2x-RTX3090-20260528.json

# Or with full path
./skills/vllm-ingest/driver.sh --source outputs/exps/my-exp/metrics/results.json
```

**Creates/Updates:**
1. `wiki/benchmark-results/<model>-<gpu>-<timestamp>.md` - Result page
2. `wiki/index.md` - Adds to benchmark results list
3. `wiki/log.md` - Adds to changelog

## Workflow

### 1. Validate result (optional)
```bash
python3 src/tools/validate_result.py --source outputs/exps/<timestamp>.json
```

### 2. Ingest to wiki
```bash
./skills/vllm-ingest/driver.sh --source outputs/exps/<timestamp>.json
```

### 3. Verify in wiki
```bash
# Check index
cat wiki/index.md

# Read result page
cat wiki/benchmark-results/<model>-<gpu>-<timestamp>.md
```

## Result Schema Requirements

JSON must match schema:

```json
{
  "model": "string (required)",
  "gpu": "string (required)",
  "date": "string (required, YYYY-MM-DD)",
  "latency_metrics": { ... },
  "throughput_metrics": { ... },
  "gpu_metrics": { ... },
  "config": { ... }
}
```

See [`references/ingest-schema.md`](references/ingest-schema.md) for full schema.

## Quick Start

```bash
# Run benchmark (auto-saves to outputs/exps/)
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10

# Ingest results
./skills/vllm-ingest/driver.sh --source outputs/exps/latest.json

# Or with auto-ingest
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10 --ingest
```

## Gotchas

### Validation Errors
**Error:** `ValidationError: Missing required field`

**Cause:** JSON missing `model`, `gpu`, or `date` fields

**Fix:** Add required fields to JSON:
```json
{
  "model": "llama-3-70b",
  "gpu": "2x-RTX3090",
  "date": "2026-05-28"
}
```

### File Not Found
**Error:** `FileNotFoundError`

**Fix:** Verify path is relative to project root:
```bash
# Correct
./skills/vllm-ingest/driver.sh --source outputs/exps/result.json

# Incorrect (absolute path from wrong location)
./skills/vllm-ingest/driver.sh --source /root/qwen3/outputs/exps/result.json
```

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `ValidationError` | Missing required fields | Add `model`, `gpu`, `date` |
| `FileNotFoundError` | Wrong path | Check path from project root |
| `ValueError` | Invalid JSON | Validate JSON syntax |

## Progressive Disclosure

- **Level 1**: This metadata (~150 tokens)
- **Level 2**: Full instructions above (~400 tokens)
- **Level 3**: See [`references/ingest-schema.md`](references/ingest-schema.md) for result schema and wiki structure
