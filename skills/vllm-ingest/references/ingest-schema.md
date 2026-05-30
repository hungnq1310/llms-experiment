# Result Ingestion Schema

Schema and validation for benchmark results to be ingested into the wiki.

## Prerequisites

Results must be valid JSON matching the schema in [bench/references/metrics-format.md](../../../bench/references/metrics-format.md).

## Validation

Before ingesting, validate results:

```bash
python3 src/tools/validate_result.py --source outputs/exps/<timestamp>.json
```

## Ingestion Process

```bash
python3 src/tools/ingest.py --source outputs/exps/<timestamp>.json
```

This creates:
1. `wiki/benchmark-results/<model>-<gpu>-<timestamp>.md` - Result page
2. Updates `wiki/index.md` - Adds to benchmark results list
3. Updates `wiki/log.md` - Adds to changelog

## Result Schema (Required Fields)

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

## Generated Wiki Page Format

```markdown
---
model: llama-3-70b-int4
gpu: 2x-RTX3090
date: 2026-05-28
---

# llama-3-70b-int4 on 2x-RTX3090

## Configuration

...

## Latency Metrics

...

## Throughput Metrics

...
```

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| `ValidationError` | Missing required fields | Add `model`, `gpu`, `date` |
| `FileNotFoundError` | Source file not found | Check path is correct |
| `ValueError` | Invalid JSON format | Validate JSON syntax |

## Usage Examples

### Ingest single result
```bash
python3 src/tools/ingest.py --source outputs/exps/llama-3-70b-int4-2x-RTX3090-20260528.json
```

### Using the driver
```bash
./skills/ingest/driver.sh --source outputs/exps/result.json
```

### Ingest after benchmark
```bash
# Run benchmark
python3 src/scripts/vllm_bench.py --server http://localhost:8585 --stream --runs 10

# Results are auto-saved by bench driver, then ingest
python3 src/tools/ingest.py --source outputs/exps/latest.json
```

## Wiki Structure

After ingestion, files are organized as:

```
wiki/
├── index.md              # Main index (auto-updated)
├── log.md                # Changelog (auto-updated)
└── benchmark-results/    # Individual result pages
    ├── llama-3-70b-int4-2x-RTX3090-20260528-030742.md
    └── ...
```
