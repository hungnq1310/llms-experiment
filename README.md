# LLM Benchmark Wiki

Track model serving benchmarks and deployment decisions for vLLM-compatible models.

## Overview

Automated benchmarking system for LLM inference performance. Uses LLM-driven config generation to automatically optimize vLLM serving parameters based on hardware detection and iterative tuning.

## Features

### Auto Benchmarking → `vllm-auto-bench`

**Problem:** Manual config tuning is time-consuming and         requires expertise.

**Solution:** LLM automatically generates, tests, and iterates on vLLM configurations.

```bash
./skills/vllm-auto-bench/driver.sh --model models/Qwen3.6-27B-FP8 --goal latency
```

**References:** [src/tools/auto_bench.py](src/tools/auto_bench.py), [src/llm/config_generator.py](src/llm/config_generator.py), [src/tools/detect_hardware.py](src/tools/detect_hardware.py)

---

### Model Deployment → `vllm-deploy`

**Problem:** Need to deploy models for benchmarking.

**Solution:** Deploy with specified config file.

```bash
./skills/vllm-deploy/driver.sh --config outputs/exps/my-run/metrics/config.yaml --model models/Qwen3.6-27B-FP8
```

**References:** [skills/vllm-deploy/driver.sh](skills/vllm-deploy/driver.sh)

---

### Performance Benchmarking → `vllm-bench`

**Problem:** Measuring real-world performance (TTFT, throughput, GPU metrics).

**Solution:** Standardized benchmark with configurable parameters.

```bash
python3 src/scripts/vllm_bench.py --server http://localhost:8585 --runs 10 --stream
```

**References:** [src/scripts/vllm_bench.py](src/scripts/vllm_bench.py), [src/metrics/metrics.py](src/metrics/metrics.py)

---

### Wiki Documentation → `vllm-ingest`

**Problem:** Benchmark results get lost, no historical comparison.

**Solution:** Auto-generate wiki pages from JSON results with indexing.

```bash
./skills/vllm-ingest/driver.sh --source outputs/exps/my-run/metrics/results.json
```

**References:** [src/tools/ingest.py](src/tools/ingest.py), [wiki/](wiki/)

---

### Wiki Query → `vllm-wiki`

**Problem:** Finding relevant benchmark results across many pages.

**Solution:** Natural language search with LLM-powered answers.

```bash
./skills/vllm-wiki/driver.sh "Which config has the lowest TTFT?"
```

**References:** [src/tools/query.py](src/tools/query.py), [wiki/index.md](wiki/index.md)

## Project Structure

```
├── configs/              # LLM configuration profiles
├── prompts/             # Prompt templates for config generation
├── examples/            # Example vLLM configurations (reference)
├── src/
│   ├── llm/            # LLM client, config generator, result analyzer
│   ├── metrics/        # Metrics class for JSON output
│   ├── scripts/       # Benchmark scripts
│   └── tools/         # Experiment creation, ingestion, queries
├── skills/            # Executable skills for each feature
├── wiki/              # Generated benchmark documentation
├── models/            # Model weights
└── outputs/exps/      # Experiment results
```

## Quick Start

```bash
# Auto-benchmark a model with LLM tuning
./skills/vllm-auto-bench/driver.sh --model models/Qwen3.6-27B-FP8
```

## Configuration

- **LLM Config:** [configs/llm.yaml](configs/llm.yaml) - Which LLM to use for config generation
- **Prompts:** [prompts/](prompts/) - Templates for config generation, analysis, validation
- **Examples:** [examples/config-examples.md](examples/config-examples.md) - Reference configurations
