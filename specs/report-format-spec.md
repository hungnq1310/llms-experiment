# Report Format Specification (.md)

## Purpose

Markdown (`.md`) files blend narrative content with data visualization.

**Features:**
1. Auto-generated data sections from benchmark JSON
2. Manual narrative sections (insights, observations)
3. Standard markdown format for compatibility

## File Structure

**Location:** `wiki/benchmark-results/<model>-<gpu>-<timestamp>.md`

**Example:** `llama-3-70b-int4-RTX3090-20260527-143022.md`

## Frontmatter

```yaml
---
title: "Llama-3-70b int4 on RTX3090"
benchmark_date: "2026-05-27"
model: "llama-3-70b-int4"
gpu: "RTX3090"
source: "outputs/exps/my-run/metrics/results.json"
---
```

## Sections

### TL;DR
Quick summary with key metrics from each group (gpu, latency, quality).

### Hardware
GPU and system specs from `gpu_metrics` group.

### Gpu Metrics / Latency / Quality
Dynamic sections for each metric group present in the JSON.

### Lessons Learned
Manual section for insights and observations.

### Configuration
Full config dump for reproducibility.

## Viewing

```bash
# View in markdown viewer
cat wiki/benchmark-results/file.md

# Convert with pandoc (optional)
pandoc wiki/benchmark-results/file.md -o file.html
pandoc wiki/benchmark-results/file.md -o file.pdf
```

## Best Practices

1. Keep data separate — JSON in `outputs/exps/<name>/metrics/`, wiki generated from it
2. Use markdown tables for metrics — Easy to read and parse
3. Write narrative for insights — Human observations add value
4. Include config — Full reproducibility requires exact settings
