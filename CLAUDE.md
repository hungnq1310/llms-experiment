# LLM Benchmark Wiki

Track model serving benchmarks and deployment decisions for vLLM-compatible models.

## Key Skills

| Skill | Purpose | Command |
|-------|---------|---------|
| `vllm-auto-bench` | LLM-driven auto benchmarking | `./skills/vllm-auto-bench/driver.sh --model <path>` |
| `vllm-deploy` | Deploy models with vLLM | `./skills/vllm-deploy/driver.sh --config <config.yaml>` |
| `vllm-bench` | Run performance benchmarks | `./skills/vllm-bench/driver.sh` |
| `vllm-ingest` | Ingest results to wiki | `./skills/vllm-ingest/driver.sh --source <file>` |
| `vllm-wiki` | Query benchmark wiki | `./skills/vllm-wiki/driver.sh "<query>"` |

See [skills/SKILL_REGISTRY.md](skills/SKILL_REGISTRY.md) for details.

## Key Files

| File | Purpose |
|------|---------|
| [src/llm/client.py](src/llm/client.py) | LLM client with YAML config profiles |
| [src/llm/config_generator.py](src/llm/config_generator.py) | LLM-based vLLM config generation |
| [src/llm/result_analyzer.py](src/llm/result_analyzer.py) | LLM-based result analysis |
| [src/tools/auto_bench.py](src/tools/auto_bench.py) | Auto benchmark orchestration |
| [src/tools/detect_hardware.py](src/tools/detect_hardware.py) | GPU hardware detection |
| [src/metrics/metrics.py](src/metrics/metrics.py) | Metrics class for JSON output |
| [src/tools/ingest.py](src/tools/ingest.py) | Generate .md from JSON |
| [src/tools/query.py](src/tools/query.py) | Query wiki with LLM |

## Configuration

- **LLM Config:** [configs/llm.yaml](configs/llm.yaml) - Generation/Analysis/Validation profiles
- **Prompts:** [prompts/](prompts/) - Generator, Analyzer, Validator templates
- **Examples:** [examples/config-examples.md](examples/config-examples.md) - Reference configurations

## Conventions

- **Experiments:** `outputs/exps/<name>/` with self-contained config and results
- **Wiki:** `wiki/benchmark-results/<model>-<gpu>-<timestamp>.md`
- **Timestamp:** `YYYYMMDD-HHMMSS`
