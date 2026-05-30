# vLLM Benchmark Skills Registry

Skills for running benchmarks, managing experiments, and maintaining the wiki.

## Available Skills

| Skill | Category | Purpose |
|-------|----------|---------|
| [vllm-auto-bench](vllm-auto-bench/) | testing | LLM-driven automated benchmark tuning |
| [vllm-bench](vllm-bench/) | testing | Run vLLM performance benchmarks |
| [vllm-deploy](vllm-deploy/) | ci-cd | Deploy models with vLLM |
| [vllm-ingest](vllm-ingest/) | documentation | Ingest results to wiki |
| [vllm-create-experiment](vllm-create-experiment/) | testing | Create experiment folders |
| [vllm-wiki](vllm-wiki/) | documentation | Query benchmark wiki |

## Model Support

Skills support any LLM model compatible with vLLM:
- **Qwen** (qwen, qwen2, qwen2.5, qwen3)
- **Llama** (llama, llama-2, llama-3, llama-3.1)
- **Mistral** (mistral, mixtral)
- **Others** (any vLLM-compatible model)

Models should be organized under `models/`:
```
models/
├── qwen/
├── llama/
├── mistral/
└── ...
```

## Usage

Skills follow LLM Council format with progressive disclosure:

1. **Level 1** (~150 tokens): YAML frontmatter metadata
2. **Level 2** (~500 tokens): Full SKILL.md instructions
3. **Level 3** (variable): Additional resources in `references/`

Each skill directory contains:
- `SKILL.md` - Main instructions with YAML frontmatter
- `driver.sh` or `driver.py` - Executable driver script
- `references/` - Additional documentation
