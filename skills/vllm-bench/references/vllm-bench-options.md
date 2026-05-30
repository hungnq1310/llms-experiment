# vLLM Benchmark Options

Complete CLI reference for `src/scripts/vllm_bench.py`

## Usage

```bash
python3 src/scripts/vllm_bench.py [OPTIONS]
```

## Options

### Server Connection
| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--server` | str | *required* | Base server URL (e.g., http://localhost:8585) |
| `--insecure` | flag | false | Skip TLS certificate verification |
| `--token` | str | "" | Bearer token for authorization |
| `--token-env` | str | "VLLM_TOKEN" | Environment variable containing token |

### Benchmark Parameters
| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `--prompt` | str | *see below* | Custom prompt to use |
| `--runs` | int | 5 | Number of benchmark iterations |
| `--max_tokens` | int | 512 | Max tokens per completion |
| `--temperature` | float | 0.2 | Sampling temperature |
| `--timeout` | float | 120.0 | HTTP timeout in seconds |
| `--stream` | flag | false | Enable streaming (measures TTFT) |
| `--model` | str | *auto* | Override model name (default: auto-detect) |

### Default Prompt
```
Explain the fundamental principles of quantum computing, including
superposition and entanglement, and discuss the primary challenges
in building a large-scale quantum computer.
```

## Metrics Collected

### Streaming Mode (--stream)
- **TTFB** (Time To First Byte): Latency to first server event
- **TTFT** (Time To First Token): Latency to first content token
- **Total Time**: End-to-end request duration
- **Speed (e2e)**: Tokens per second (end-to-end)
- **Speed (gen)**: Tokens per second (generation only)
- **Prompt Tokens**: Input token count
- **Completion Tokens**: Output token count

### Non-Streaming Mode
- **Total Time**: End-to-end request duration
- **Tokens/s**: End-to-end throughput
- **Prompt Tokens**: Input token count
- **Completion Tokens**: Output token count

### Statistics
For each metric, reports:
- **avg**: Mean across all runs
- **p50**: Median (50th percentile)
- **p95**: 95th percentile

## Output Format

```
┌──────────────────────────────────────────────┐
│ vLLM Benchmark                               │
├──────────────────────────────────────────────┤
│ Model       : llama-3-70b                         │
│ Host        : localhost:8585                 │
│ Mode        : stream (TTFT enabled)          │
│ Runs        : 10                             │
└──────────────────────────────────────────────┘
──────────────────────────────────────────────
 #  Total(s)   TTFB     TTFT   pTok  cTok  e2e(tok/s) gen(tok/s)
──────────────────────────────────────────────
 1   10.894  66.46ms  66.48ms     40   512       47.00       47.29
 ...
┌──────────────────────────────────────────────┐
│ Summary                                      │
├──────────────────────────────────────────────┤
│ Total time  : avg 11.194s | p50 11.072s...  │
│ TTFT        : avg 199.33 ms | p50 66.48 ms.. │
│ Speed(e2e)  : avg 45.82 tok/s | p50 46.23... │
└──────────────────────────────────────────────┘
```

## Examples

### Basic benchmark
```bash
python3 src/scripts/vllm_bench.py --server http://localhost:8585 --runs 10
```

### Streaming with TTFT
```bash
python3 src/scripts/vllm_bench.py --server http://localhost:8585 --stream --runs 10
```

### Custom prompt
```bash
python3 src/scripts/vllm_bench.py --server http://localhost:8585 \
  --prompt "Write a haiku about AI" --stream --runs 5
```

### Long completions
```bash
python3 src/scripts/vllm_bench.py --server http://localhost:8585 \
  --max_tokens 1024 --stream --runs 3
```

## Exit Codes

- `0` - Success
- `1` - Error (server unreachable, timeout, invalid response)

## See Also

- [metrics-format.md](metrics-format.md) - Result JSON schema
- [../driver.py](../driver.py) - Python wrapper with save/ingest
