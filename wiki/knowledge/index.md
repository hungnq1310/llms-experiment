# Knowledge Base - Benchmark Interpretation Context

This folder provides context for interpreting benchmark results in the LLM wiki. These documents help understand what the metrics mean and how different configurations affect performance.

> **Note:** This is NOT general project documentation. For project docs, see the main `docs/` folder and `README.md` in the project root.

## vLLM Parameters

Documents explaining vLLM parameters that affect benchmark results:

- **[Config Guide](vllm-params/config-guide.md)** - Essential configuration options that impact benchmark performance
- **[Complete Reference](vllm-params/complete-reference.md)** - Full list of 200+ vLLM CLI arguments and environment variables

## Metrics Interpretation

- **[Metrics Guide](metrics-guide.md)** - How to interpret benchmark metrics like TTFT, tokens/sec, GPU utilization, and what makes a result "good"

## Using This Context

When analyzing benchmark results:
1. Read the result file in `../benchmark-results/`
2. Reference this knowledge base to understand the configuration context
3. Use the Metrics Guide to compare results across different configurations

## For LLM Context

This folder is designed to provide LLMs with contextual information when:
- Analyzing benchmark results
- Comparing performance across configurations
- Understanding why certain parameters affect results
- Recommending configuration optimizations
