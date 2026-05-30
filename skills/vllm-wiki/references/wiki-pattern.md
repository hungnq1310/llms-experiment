# Wiki Structure and Query Patterns

How the LLM-maintained benchmark wiki is organized and queried.

## Wiki Structure

```
wiki/
├── index.md              # Main index with all results
├── log.md                # Changelog of updates
├── vllm-config-guide.md  # vLLM configuration reference
├── vllm-complete-config-reference.md  # Full vLLM config
└── benchmark-results/    # Individual benchmark result pages
    ├── <model>-<gpu>-<timestamp>.md
    └── ...
```

## Index Format (wiki/index.md)

```markdown
# LLM Benchmark Wiki Index

## Benchmark Results
- [llama-3-70b-int4 on 2x-RTX3090 (2026-05-28)](benchmark-results/...)
- [qwen3.6-27b-fp8 on H100 (2026-05-27)](benchmark-results/...)

## Decisions
<!-- Auto-populated by ingest -->

## Knowledge
- [vLLM Configuration Guide](vllm-config-guide.md)
- [vLLM Complete Config Reference](vllm-complete-config-reference.md)

## Entities
<!-- Models, GPUs, configs -->
```

## Query Patterns

### Find all results for a model
```bash
grep -r "model: llama-3-70b-int4" wiki/benchmark-results/
```

### Find all results for a GPU
```bash
grep -r "gpu: 2x-RTX3090" wiki/benchmark-results/
```

### Compare configurations
```bash
# Find results with specific config
grep -r "max_num_seqs: 128" wiki/benchmark-results/
```

### Read latest result
```bash
ls -t wiki/benchmark-results/*.md | head -1 | xargs cat
```

## Result Page Format

Each result page (`benchmark-results/*.md`) has:

```markdown
---
model: llama-3-70b-int4
gpu: 2x-RTX3090
date: 2026-05-28
---

# llama-3-70b-int4 on 2x-RTX3090

**Date:** 2026-05-28
**Model:** llama-3-70b-int4
**GPU:** 2x-RTX3090

## Configuration

| Parameter | Value |
|-----------|-------|
| tensor_parallel_size | 2 |
| gpu_memory_utilization | 0.95 |
| ... | ... |

## Latency Metrics

| Metric | Avg | P50 | P95 |
|--------|-----|-----|-----|
| TTFT (ms) | 199.33 | 66.48 | 1389.86 |
| ... | ... | ... | ... |

## Throughput Metrics

| Metric | Avg | P50 | P95 |
|--------|-----|-----|-----|
| Tokens/sec | 45.82 | 46.23 | 47.00 |
| ... | ... | ... | ... |

## GPU Metrics

| Metric | Value |
|--------|-------|
| VRAM (GB) | 21.5 |
| ... | ... |
```

## Using the Query Tool

```bash
python3 src/tools/query.py --model "llama-3-70b-int4"
python3 src/tools/query.py --gpu "2x-RTX3090"
python3 src/tools/query.py --date "2026-05-28"
```

Or using the driver:
```bash
./skills/vllm-wiki/driver.sh --model "llama-3-70b-int4"
```

## Wiki Pages

| Page | Purpose |
|------|---------|
| [index.md](../index.md) | Main index, navigation |
| [log.md](../log.md) | Changelog, history |
| [vllm-config-guide.md](../vllm-config-guide.md) | Essential vLLM configs |
| [vllm-complete-config-reference.md](../vllm-complete-config-reference.md) | Full vLLM reference |
