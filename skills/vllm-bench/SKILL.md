---
name: vllm-bench
description: |
  Run vLLM benchmarks for any LLM model (Qwen, Llama, Mistral, etc.), measure
  latency/throughput/GPU metrics. Supports streaming mode (TTFT), custom prompts,
  and automatic result saving. Use for performance testing, config comparison.

license: MIT
compatibility: "vllm-bench >= 1.0"
metadata:
  category: testing
  domain: software-engineering
  author: vllm-bench-team

allowed-tools: "Bash Read"
---

# vLLM Benchmark Skill

Run performance benchmarks on vLLM-served LLM models and collect metrics.

## When to Use

- Before deploying a new model configuration
- After changing vLLM settings (tensor parallel, batch size, etc.)
- When comparing GPU configurations
- For performance regression testing

## Driver (Agent Path)

The benchmark driver handles execution and result collection:

```bash
# Basic benchmark
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10

# With auto-ingest to wiki
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10 --ingest

# Custom prompt
./skills/vllm-bench/driver.py --server http://localhost:8585 --prompt "Write a haiku" --stream

# Long completions
./skills/vllm-bench/driver.py --server http://localhost:8585 --max-tokens 1024 --runs 3
```

**Results saved to:** `outputs/exps/<model>-bench-<timestamp>.json`

## Workflow

### 1. Verify server is running
```bash
curl http://localhost:8585/v1/models
```

### 2. Run benchmark
```bash
# Use driver
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10

# Or use script directly
python3 src/scripts/vllm_bench.py --server http://localhost:8585 --stream --runs 10
```

### 3. Collect GPU metrics (optional)
```bash
python3 src/scripts/collect_gpu.py
```

### 4. Save with Metrics class
```python
from src.metrics.metrics import Metrics

metrics = Metrics(model="llama-3-70b", gpu="2x-RTX3090", date="2026-05-28")
# ... add metrics ...
metrics.save("outputs/exps/result.json")
```

### 5. Ingest to wiki
```bash
python3 src/tools/ingest.py --source outputs/exps/result.json
```

## Metrics Collected

### Latency Metrics
| Metric | Description |
|--------|-------------|
| TTFT (avg/p50/p95) | Time To First Token - streaming only |
| Total time (avg/p50/p95) | End-to-end request duration |

### Throughput Metrics
| Metric | Description |
|--------|-------------|
| tokens/s (e2e) | Tokens per second including TTFT |
| tokens/s (gen) | Tokens per second excluding TTFT |

### GPU Metrics
| Metric | Description |
|--------|-------------|
| VRAM usage | GPU memory consumption |
| Temperature | GPU temperature |
| Power draw | GPU power consumption |

### Token Metrics
| Metric | Description |
|--------|-------------|
| Prompt tokens | Input token count |
| Completion tokens | Output token count |

See [`references/metrics-format.md`](references/metrics-format.md) for JSON schema.

## Gotchas

### First Run Slow
**Symptom:** First benchmark run takes 2-3x longer than subsequent runs

**Cause:** CUDA graphs compilation and kernel caching

**Workaround:** Run a warmup benchmark first, or use `--runs 10` for stable averages

### Server Not Ready
**Error:** `Error connecting to server` or `Connection refused`

**Fix:**
```bash
# Check server status
curl http://localhost:8585/v1/models

# If not running, deploy first
./skills/vllm-deploy/driver.sh --config configs/my-config.yaml
```

### Timeout Errors
**Error:** `HTTP timeout` or `ReadTimeout`

**Cause:** Server overloaded or `max_tokens` too high

**Fix:**
```bash
# Increase timeout
./skills/vllm-bench/driver.py --server http://localhost:8585 --timeout 180

# Or reduce max_tokens
./skills/vllm-bench/driver.py --server http://localhost:8585 --max-tokens 256
```

### Inconsistent Results
**Symptom:** Large variance between runs (e.g., 30 tok/s to 50 tok/s)

**Causes:**
- GPU thermal throttling
- Background processes
- Network latency (for remote servers)

**Fix:**
- Run more iterations: `--runs 20`
- Check GPU temps: `nvidia-smi`
- Close background apps

## Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `Connection refused` | Server not running | Deploy with vllm-deploy skill |
| `404 Not Found` | Wrong URL or port | Verify `--server` URL |
| `ReadTimeout` | Request too slow | Increase `--timeout` |
| `JSON decode error` | Invalid response | Check server logs |
| `No models listed` | Server error | Check `docker compose logs` |

## Quick Start

```bash
# Deploy model (if not running)
./skills/vllm-deploy/driver.sh --config configs/my-config.yaml --model models/llama-3-70b

# Run benchmark
./skills/vllm-bench/driver.py --server http://localhost:8585 --stream --runs 10

# Ingest results
./skills/vllm-ingest/driver.sh --source outputs/exps/latest.json
```

## Progressive Disclosure

- **Level 1**: This metadata (~150 tokens)
- **Level 2**: Full instructions above (~500 tokens)
- **Level 3**: See [`references/vllm-bench-options.md`](references/vllm-bench-options.md) for all CLI options
