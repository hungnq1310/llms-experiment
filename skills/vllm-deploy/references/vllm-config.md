# vLLM Configuration Options

Key vLLM configuration options for LLM deployment experiments.

## Quick Reference

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--tensor-parallel-size` | int | 1 | Number of GPUs for tensor parallelism |
| `--gpu-memory-utilization` | float | 0.92 | Fraction of GPU memory to use (0-1) |
| `--kv-cache-dtype` | str | auto | KV cache data type (fp8, turboquant_k8v4, etc.) |
| `--max-num-seqs` | int | 256/1024 | Max concurrent sequences |
| `--max-num-batched-tokens` | int | 8192/16384 | Max tokens per iteration |
| `--enable-chunked-prefill` | bool | true | Split long prompts across iterations |
| `--enable-prefix-caching` | bool | auto | Cache common prompt prefixes |
| `--optimization-level` | int | 2 | Optimization level (0-3) |

## Quantization Options

### Online Quantization (Weights)
- `fp8_per_tensor` - FP8 per-tensor (Ada+ GPUs)
- `fp8_per_block` - FP8 per-block (better quality)
- `mxfp8` - MXFP8 (Blackwell GPUs)

### Pre-Quantized Checkpoints
- `awq` - 4-bit AWQ format
- `gptq` - 4-bit GPTQ format
- `gguf` - GGUF format
- `bitsandbytes` - NF4/INT8 format

### KV Cache Quantization
| KV Cache Dtype | GPU Support | Memory Reduction |
|----------------|-------------|------------------|
| `fp8` / `fp8_e4m3` | CUDA 11.8+ | ~50% |
| `turboquant_k8v4` | CUDA | ~65% |
| `turboquant_4bit_nc` | CUDA | ~75% |
| `nvfp4` | Blackwell+ | ~75% |

## Performance Tuning

### Optimization Levels
| Level | Description | Use Case |
|-------|-------------|----------|
| `-O0` | No optimizations | Fastest startup |
| `-O1` | Fast optimization | Quick testing |
| `-O2` | Default (recommended) | Production |
| `-O3` | Aggressive | Maximum performance |

### Scheduler Tuning
- **Smaller `max-num-batched-tokens`** (e.g., 2048) → Better ITL
- **Larger `max-num-batched-tokens`** (e.g., 16384) → Better TTFT
- For optimal throughput: `> 8192`

### Hardware-Specific Defaults
| GPU Memory | Default max_num_batched_tokens | Default max_num_seqs |
|------------|-------------------------------|----------------------|
| >= 70 GiB (H100, MI300x) | 16384 | 1024 |
| < 70 GiB (A100, 3090, 4090) | 8192 | 256 |

## Common Issues

### CUDA Out of Memory
```
RuntimeError: CUDA out of memory occurred when warming up sampler
```
**Fix:** Lower `max_num_seqs` or `gpu_memory_utilization`

### Compilation Delays
With `optimization-level: 2` or higher, torch.compile may take 30-60 seconds.
This is normal for first startup.

### FP8 Scaling Warnings
```
Using uncalibrated q_scale 1.0 with fp8 attention
```
**Fix:** Use `--calculate-kv-scales` or calibrate with llm-compressor

## Full Documentation

See [wiki/vllm-config-guide.md](../../../../wiki/vllm-config-guide.md) for complete reference.
