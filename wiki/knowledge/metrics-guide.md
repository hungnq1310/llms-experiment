# Benchmark Metrics Guide

This guide explains how to interpret the metrics collected in benchmark results and what makes a result "good".

## Latency Metrics

### Time to First Token (TTFT)

The time from request submission to receiving the first token of the response.

**What it measures:** How quickly the model starts generating output

**Typical values:**
- Good: < 50ms for optimized single-stream setups
- Acceptable: 50-100ms
- Needs investigation: > 100ms

**What affects TTFT:**
- `max-num-seqs` - Lower values generally improve TTFT
- `enable-chunked-prefill` - Can increase TTFT slightly but improves throughput
- `max-num-batched-tokens` - Lower values can improve TTFT
- Model size and quantization
- GPU memory bandwidth

**Interpreting TTFT results:**
- Single-stream TTFT: Best for latency-critical applications
- TTFT under load: More realistic for production scenarios

### Tokens Per Second (tok/s)

The number of tokens generated per second after the first token.

**What it measures:** Generation throughput (how fast tokens are produced)

**Typical values:**
- Excellent: > 100 tok/s
- Good: 70-100 tok/s
- Acceptable: 50-70 tok/s
- Poor: < 50 tok/s

**What affects tok/s:**
- Model architecture and size
- Quantization (FP8 > INT4 > INT8 typically)
- GPU compute capability
- Memory bandwidth

### Total Request Time

Total time from request submission to completion of the entire response.

**What it measures:** End-to-end latency including both TTFT and generation time

**Interpreting:** Useful for understanding total user experience, but consider TTFT and tok/s separately for optimization.

## GPU Metrics

### GPU Utilization (%)

Percentage of GPU compute capacity being used.

**Typical values:**
- Good single-stream: 40-60% (acceptable, not all workload can saturate GPU)
- Good batched: 80-95%
- Underutilized: < 40% (may indicate bottleneck elsewhere)

**What affects utilization:**
- Request batching
- Context length
- Memory bandwidth limits
- Model size relative to GPU

### GPU Memory Used (MB)

Amount of GPU VRAM consumed by the model and KV cache.

**Typical ranges:**
- FP8 27B model on 2x3090: ~16-18GB base + KV cache
- INT4 27B model on 2x3090: ~10-12GB base + KV cache

**What affects memory usage:**
- Model size and quantization
- `max-model-len` (max context length)
- `max-num-seqs` (concurrent requests)
- KV cache dtype (fp8 > turboquant > auto)

**Interpreting:** Check if you're near GPU memory limits. If close to max, consider reducing `max-model-len` or `max-num-seqs`.

### GPU Temperature (°C)

Operating temperature of the GPU.

**Typical values:**
- Good: < 75°C
- Warm: 75-80°C
- Hot: > 80°C (may throttle)

**Interpreting:** High temps may indicate thermal throttling which affects performance consistency.

### GPU Power Draw (W)

Power consumption of the GPU.

**Typical values:**
- RTX 3090: 250-350W under load
- A100: 250-400W under load

**Interpreting:** Lower power with same performance indicates better efficiency. Can be used to compare quantization methods.

## Quality Metrics

### MMLU Score

Performance on Massive Multitask Language Understanding benchmark.

**Typical ranges:**
- FP16/FP8: Close to base model score
- INT4: May drop 1-3%
- AWQ/GPTQ: May drop 2-5%

**Interpreting:** Consider quality vs. speed trade-offs. Small drops (<2%) are often acceptable for 2-3x speed improvements.

### GSM8K Score

Performance on grade school math benchmark.

**Typical ranges:** Similar to MMLU

**Interpreting:** Math reasoning can be more sensitive to quantization than general knowledge.

## What Makes a Result "Good"?

A "good" result depends on your use case:

### For Latency-Critical Applications
- TTFT: < 50ms
- Total time: Minimized
- Accept lower utilization/throughput

### For Throughput-Critical Applications
- Tokens/sec: Maximized
- GPU utilization: > 80%
- Accept higher TTFT

### For Balanced Workloads
- TTFT: 50-100ms
- Tokens/sec: > 70
- GPU utilization: 60-80%
- Quality drop: < 2%

## Comparing Results

When comparing benchmark results:

1. **Same hardware, different configs:** Direct comparison valid
2. **Different hardware:** Focus on efficiency metrics (tokens/sec/W)
3. **Different models:** Compare quality-normalized throughput
4. **Different quantization:** Consider quality trade-offs

## Common Issues

**Low utilization despite many requests:**
- Check if CPU-bound (preprocessing bottleneck)
- Check network I/O
- Reduce `max-num-batched-tokens` if memory bandwidth limited

**High TTFT:**
- Check `max-num-seqs` (lower = better TTFT)
- Disable `enable-chunked-prefill`
- Check GPU memory bandwidth

**Inconsistent results between runs:**
- Check GPU thermal throttling
- Verify stable CPU frequency
- Check for background processes
