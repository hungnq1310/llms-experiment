#!/usr/bin/env python3
"""Create experiment folder structure."""
import argparse
import shutil
from datetime import datetime
from pathlib import Path


def create_experiment(name: str, data_dir: str = None):
    """Create experiment folder structure.

    Args:
        name: Experiment name
        data_dir: Optional data directory to copy
    """
    base_dir = Path("outputs/exps") / name
    base_dir.mkdir(parents=True, exist_ok=True)

    # Create subfolders
    (base_dir / "data").mkdir(exist_ok=True)
    (base_dir / "metrics").mkdir(exist_ok=True)

    # Create default vLLM serving config
    serving_config = """# vLLM serving configuration for this experiment
# Adjust these parameters based on your hardware and goals

model: /app/models/<model-name>  # e.g., Qwen3.6-27B-FP8, llama-3-70b-FP8
tensor-parallel-size: 2
gpu-memory-utilization: 0.92
kv-cache-dtype: fp8
max-num-seqs: 64
max-num-batched-tokens: 8192
max-model-len: 32768
enable-chunked-prefill: true
enable-prefix-caching: true
optimization-level: 2
"""
    (base_dir / "metrics" / "config.yaml").write_text(serving_config)
    print("✓ Created metrics/config.yaml")

    # Copy data if provided
    if data_dir:
        data_src = Path(data_dir)
        if data_src.exists():
            if data_src.is_dir():
                shutil.copytree(data_src, base_dir / "data", dirs_exist_ok=True)
            else:
                shutil.copy2(data_src, base_dir / "data" / data_src.name)
            print(f"✓ Copied data from {data_dir}")

    # Create per-experiment docker-compose.yaml
    docker_compose = f"""services:
  {name}-api:
    image: vllm/vllm-openai:latest
    runtime: nvidia
    ports:
      - "8585:9000"
    volumes:
      - ./models:/app/models
      - ./metrics/config.yaml:/app/config.yaml
    ipc: host
    command: >
      --config /app/config.yaml
      --port 9000
      --trust-remote-code
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              device_ids: ['0', '1']
              capabilities: [gpu]
"""
    (base_dir / "docker-compose.yaml").write_text(docker_compose)
    print("✓ Created docker-compose.yaml")

    # Create README
    readme = f"""# Experiment: {name}

Created: {datetime.now().strftime("%Y-%m-%d %H:%M")}

## Structure

- `data/` - Input data for evaluation
- `metrics/` - Configuration and results
- `docker-compose.yaml` - Per-experiment Docker setup

## Usage

```bash
# From experiment directory:
cd outputs/exps/{name}

# 1. Adjust the serving config
# Edit metrics/config.yaml with your model path and parameters

# 2. Start the server
docker-compose up -d

# 3. Run your evaluation
# Save results to metrics/results.json using Metrics class

# 4. Stop the server when done
docker-compose down
```

## Ingest to Wiki

To ingest results to the wiki:

```bash
# Copy results to data folder
cp outputs/exps/{name}/metrics/results.json data/

# Ingest to wiki
python3 src/tools/ingest.py --source data/results.json
```
"""
    (base_dir / "README.md").write_text(readme)
    print("✓ Created README.md")

    print(f"\n✓ Experiment created: {base_dir}")
    print(f"  Next:")
    print(f"    1. Edit {base_dir}/metrics/config.yaml with your settings")
    print(f"    2. Run docker-compose up -d to start the server")
    print(f"    3. Save results to {base_dir}/metrics/results.json")


def main():
    parser = argparse.ArgumentParser(description="Create experiment folder")
    parser.add_argument("name", help="Experiment name (e.g., qwen3-int4-rtx3090-001)")
    parser.add_argument("--data", help="Optional data file or directory to copy")
    args = parser.parse_args()

    create_experiment(args.name, args.data)


if __name__ == "__main__":
    main()
