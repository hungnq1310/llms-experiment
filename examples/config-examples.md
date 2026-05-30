# Example vLLM Configurations

Reference configurations for vLLM serving. Used as context for LLM config generator.

## Latency-Optimized Configuration

```yaml
model: models/Qwen3.6-27B-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.85
kv-cache-dtype: fp8
max-num-seqs: 16
max-num-batched-tokens: 2048
max-model-len: 32768
enable-chunked-prefill: false
enable-prefix-caching: true
dtype: auto
```

**Characteristics:** Lower max-num-seqs, smaller batch tokens, chunked-prefill disabled. Minimizes TTFT for single requests.

## Balanced Configuration

```yaml
model: models/Qwen3.6-27B-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.92
kv-cache-dtype: fp8
max-num-seqs: 64
max-num-batched-tokens: 8192
max-model-len: 32768
enable-chunked-prefill: true
enable-prefix-caching: true
dtype: auto
optimization-level: 2
```

**Characteristics:** Medium settings with prefix caching enabled. Balance between latency and throughput.

## Throughput-Optimized Configuration

```yaml
model: models/Qwen3.6-27B-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.95
kv-cache-dtype: fp8
max-num-seqs: 256
max-num-batched-tokens: 16384
max-model-len: 32768
enable-chunked-prefill: true
enable-prefix-caching: true
dtype: auto
optimization-level: 3
max-num-of-token-batched-rqs: null
```

**Characteristics:** Higher max-num-seqs, larger batch tokens, optimization-level=3. Maximizes tokens/second under load.

## Memory-Constrained Configuration (24GB VRAM)

```yaml
model: models/llama-3-70b
tensor-parallel-size: 2
gpu-memory-utilization: 0.90
kv-cache-dtype: turboquant_k8v4
max-num-seqs: 32
max-num-batched-tokens: 4096
max-model-len: 8192
enable-chunked-prefill: true
enable-prefix-caching: false
quantization: awq
dtype: auto
```

**Characteristics:** Tight memory limits, lower batch sizes, turboquant KV cache + AWQ quantization for memory reduction.

## RAG-Optimized Configuration

```yaml
model: models/Qwen3.6-27B-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.92
kv-cache-dtype: fp8
max-num-seqs: 128
max-num-batched-tokens: 8192
max-model-len: 32768
enable-chunked-prefill: true
enable-prefix-caching: true
prefix-cache-config:
  capacity: 256
  eviction-policy: lru
dtype: auto
```

**Characteristics:** Larger max-num-seqs, prefix caching with LRU eviction. Optimized for repeated prompts.

## Long-Context Configuration

```yaml
model: models/Qwen3.6-27B-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.90
kv-cache-dtype: fp8
max-num-seqs: 32
max-num-batched-tokens: 16384
max-model-len: 128000
enable-chunked-prefill: true
enable-prefix-caching: false
dtype: auto
long-context-config:
  long-context-factors: "A100,80GB:1.0,H100,80GB:1.0"
```

**Characteristics:** Large max-model-len, chunked-prefill enabled. Handles 32k+ token contexts.

## Parameter Reference

| Parameter | Description | Typical Range |
|-----------|-------------|---------------|
| `tensor-parallel-size` | GPUs for tensor parallelism | 1, 2, 4, 8 |
| `gpu-memory-utilization` | Fraction of GPU memory (0-1) | 0.85 - 0.95 |
| `kv-cache-dtype` | KV cache data type | auto, fp8, turboquant_k8v4 |
| `max-num-seqs` | Max concurrent sequences | 16 - 256 |
| `max-num-batched-tokens` | Max tokens per batch | 2048 - 16384 |
| `max-model-len` | Maximum context length | 4096 - 128000 |
| `enable-chunked-prefill` | Split long prompts | true/false |
| `enable-prefix-caching` | Cache prompt prefixes | true/false |
| `quantization` | Weight quantization | awq, gptq, fp8 |
| `dtype` | Model data type | auto, half, bfloat16 |
