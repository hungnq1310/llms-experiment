---
name: vllm-wiki
description: |
  Query and navigate the LLM-maintained benchmark wiki. Read benchmark results,
  compare configurations, and track performance history. Use when looking up
  past experiments, comparing model configs, or verifying ingestion results.

license: MIT
compatibility: "vllm-bench >= 1.0"
metadata:
  category: documentation
  domain: software-engineering
  author: vllm-bench-team

allowed-tools: "Bash Read"
---

# vLLM Wiki Skill

Query and navigate the LLM-maintained benchmark wiki.

## When to Use

- Looking up past benchmark results
- Comparing model configurations
- Checking ingestion results
- Querying performance history

## Driver (Agent Path)

```bash
# Query by model
./skills/vllm-wiki/driver.sh --model "llama-3-70b"

# Or use grep directly
grep -r "model: llama-3-70b" wiki/benchmark-results/
```

## Wiki Structure

```
wiki/
├── index.md              # Main index with all results
├── log.md                # Changelog of updates
├── vllm-config-guide.md  # vLLM configuration reference
├── vllm-complete-config-reference.md  # Full vLLM config
└── benchmark-results/    # Individual result pages
    ├── <model>-<gpu>-<timestamp>.md
    └── ...
```

## Query Patterns

### Find all results for a model
```bash
grep -r "model: llama-3-70b" wiki/benchmark-results/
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

## Quick Start

```bash
# Read main index
cat wiki/index.md

# Find results for specific model
grep -r "llama-3-70b" wiki/benchmark-results/

# Compare throughput across configs
grep -A 5 "Tokens/sec" wiki/benchmark-results/*.md
```

## Wiki Pages

| Page | Purpose |
|------|---------|
| [index.md](../index.md) | Main index, navigation |
| [log.md](../log.md) | Changelog, history |
| [vllm-config-guide.md](../vllm-config-guide.md) | Essential vLLM configs |
| [vllm-complete-config-reference.md](../vllm-complete-config-reference.md) | Full vLLM reference |

## Gotchas

### Query Tool Not Found
**Note:** `src/tools/query.py` may not exist in all installations

**Alternative:** Use grep patterns shown above

### Empty Results
**Symptom:** No results found for query

**Fix:**
1. Check wiki has results: `ls wiki/benchmark-results/`
2. Verify model name format matches what was ingested

## Progressive Disclosure

- **Level 1**: This metadata (~150 tokens)
- **Level 2**: Full instructions above (~350 tokens)
- **Level 3**: See [`references/wiki-pattern.md`](references/wiki-pattern.md) for wiki structure and query patterns
