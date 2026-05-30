---
name: vllm-deploy
description: |
  Deploy LLM models using vLLM with Docker Compose. Supports any model (Qwen,
  Llama, Mistral, etc.) with config files and health verification.
  Use when starting model serving, changing configuration, or benchmark experiments.

license: MIT
compatibility: "vllm-bench >= 1.0"
metadata:
  category: ci-cd
  domain: devops
  author: vllm-bench-team

allowed-tools: "Bash Read"
---

# vLLM Deploy Skill

Deploy LLM models using vLLM inference server with Docker Compose.

## When to Use

- Setting up a new model serving instance
- Changing model configuration (tensor parallel, quantization)
- Starting benchmark environment
- Production deployment

## Driver (Agent Path)

The deployment driver handles the complete workflow:

```bash
# Using specific config file
./skills/vllm-deploy/driver.sh --config configs/throughput-optimized.yaml

# With custom model path
./skills/vllm-deploy/driver.sh --config outputs/exps/my-run/metrics/config.yaml --model models/llama-3-70b

# Custom port
./skills/vllm-deploy/driver.sh --config configs/throughput-optimized.yaml --port 8585
```

**Driver does:**
1. Updates `docker-compose.yaml` with selected config and model path
2. Stops existing container
3. Starts new container
4. Waits for server to be ready (polls `/v1/models`)
5. Verifies health and shows model info

## Model Directory Structure

Models should be organized under `models/`:

```
models/
├── qwen/
│   ├── Qwen3.6-27B-FP8
│   └── qwen36-int4-awq
├── llama/
│   ├── llama-3-70b
│   └── llama-3-8b
└── mistral/
    └── mistral-7b
```

## Configuration

Key settings in config files:

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `model` | str | - | Path to model weights |
| `tensor-parallel-size` | int | 1 | Number of GPUs for TP |
| `gpu-memory-utilization` | float | 0.92 | Fraction of GPU memory |
| `kv-cache-dtype` | str | auto | KV cache data type |
| `max-num-seqs` | int | 256 | Max concurrent sequences |
| `max-num-batched-tokens` | int | 8192 | Max tokens per iteration |

See [`references/vllm-config.md`](references/vllm-config.md) for all options.

## Gotchas

### CUDA Out of Memory
**Error:** `RuntimeError: CUDA out of memory occurred when warming up sampler`

**Cause:** `max_num_seqs` too high for available VRAM

**Fix:**
```yaml
max-num-seqs: 32  # Reduce from 64/128
gpu-memory-utilization: 0.90  # Reduce from 0.95
```

### Compilation Delays
**Symptom:** Server takes 60+ seconds to start with `optimization-level: 2` or `3`

**Cause:** torch.compile is optimizing kernels (normal on first startup)

**Workaround:** Use `optimization-level: 1` for faster startup, or accept delay for better performance.

### FP8 Scaling Warnings
**Warning:** `Using uncalibrated q_scale 1.0 with fp8 attention`

**Cause:** FP8 checkpoint lacks calibration scales

**Fix:** Add `--calculate-kv-scales` to command, or calibrate with llm-compressor

### RTX 3090 FP8 Warning
**Warning:** `Your GPU does not have native support for FP8 computation`

**Cause:** RTX 30xx lacks native FP8, using Marlin kernel fallback

**Impact:** Slight performance degradation for compute-heavy workloads

## Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| Server not ready after 300s | Compilation timeout or OOM | Check logs: `docker compose logs` |
| "Connection refused" | Container not started | Run: `docker compose ps` |
| "404 Not Found" on /v1/models | Wrong port or path | Verify port mapping in docker-compose.yaml |
| Model loading failed | Incorrect model path | Check `--model` path exists |

## Verification

After deployment, verify:

```bash
# Check container status
docker compose ps

# Check logs
docker compose logs --tail=50

# Verify model endpoint
curl http://localhost:8585/v1/models | python3 -m json.tool

# Test inference (replace <model-name> with actual model)
curl http://localhost:8585/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"<model-name>","messages":[{"role":"user","content":"test"}],"max_tokens":10}'
```

## Progressive Disclosure

- **Level 1**: This metadata (~150 tokens)
- **Level 2**: Full instructions above (~600 tokens)
- **Level 3**: See [`references/vllm-config.md`](references/vllm-config.md) for complete vLLM configuration reference
