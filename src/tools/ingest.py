#!/usr/bin/env python3
"""Ingest a benchmark result into the LLM wiki."""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path


WIKI_ROOT = Path("wiki")


def validate_result(data):
    """Validate benchmark result has required fields.

    Returns:
        tuple: (is_valid, errors)
    """
    errors = []

    # Required fields
    required_fields = ["model", "gpu", "date"]
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")

    # Check metrics is a dict if present
    if "metrics" in data and not isinstance(data["metrics"], dict):
        errors.append("'metrics' must be a dict")

    return len(errors) == 0, errors


def get_wiki_root():
    """Get wiki root directory."""
    return WIKI_ROOT


def load_source_data(source_file):
    """Load benchmark data from JSON file."""
    with open(source_file) as f:
        return json.load(f)


def format_metric_value(value):
    """Format a metric value for markdown display."""
    if isinstance(value, dict):
        # Handle nested dicts - show key details
        if "value" in value:
            return str(value["value"])
        elif "avg" in value:
            return f"avg: {value['avg']}"
        else:
            return str(value)
    return str(value)


def generate_markdown_content(data, source_file):
    """Generate markdown content from benchmark data.

    Creates standard markdown without Quarto code chunks.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Extract metadata
    model = data.get("model", "unknown")
    gpu = data.get("gpu", "unknown")
    benchmark_date = data.get("date", timestamp)

    # Detect metric groups
    metric_groups = [k for k in data.keys() if k.endswith("_metrics")]

    # Build markdown sections
    sections = []

    # TL;DR section - show top metrics from each group
    sections.append("## TL;DR\n")
    for group in metric_groups:
        if group in data:
            group_data = data[group]
            if isinstance(group_data, dict):
                sections.append(f"**{group.replace('_', ' ').title()}:**")
                for key, value in list(group_data.items())[:5]:  # Show first 5
                    sections.append(f"  - {key}: {format_metric_value(value)}")
                sections.append("")

    # Hardware section (from gpu_metrics or legacy hardware)
    sections.append("## Hardware\n")
    gpu_data = data.get("gpu_metrics", data.get("hardware", {}))
    if isinstance(gpu_data, dict):
        # Handle nested structure (runtime vs hardware)
        if "runtime" in gpu_data:
            runtime = gpu_data["runtime"]
            sections.append("| Metric | Value |")
            sections.append("|--------|-------|")
            for key, value in runtime.items():
                sections.append(f"| {key} | {format_metric_value(value)} |")
        else:
            # Flat structure
            sections.append("| Metric | Value |")
            sections.append("|--------|-------|")
            for key, value in gpu_data.items():
                sections.append(f"| {key} | {format_metric_value(value)} |")
        sections.append("")

    # Dynamic metric sections
    for group in metric_groups:
        group_name = group.replace("_metrics", "").replace("_", " ").title()
        sections.append(f"## {group_name}\n")
        group_data = data.get(group, {})

        if isinstance(group_data, dict):
            sections.append("| Metric | Value |")
            sections.append("|--------|-------|")
            for key, value in group_data.items():
                if isinstance(value, (int, float, str, bool)):
                    sections.append(f"| {key} | {format_metric_value(value)} |")
                elif isinstance(value, dict):
                    # For nested dicts (like quality metrics with value/details)
                    if "value" in value:
                        sections.append(f"| {key} | {format_metric_value(value)} |")
                    else:
                        sections.append(f"| {key} | *nested data* |")
            sections.append("")

    # Lessons Learned section
    sections.append("## Lessons Learned\n")
    sections.append("<!-- Manual: add insights, observations, and discoveries here -->\n")

    # Configuration section
    sections.append("## Configuration\n")
    config = data.get("config", {})
    if config:
        sections.append("```yaml")
        for key, value in config.items():
            sections.append(f"{key}: {value}")
        sections.append("```")
    else:
        sections.append("No configuration data available.")

    # Combine header and sections
    md_content = f"""---
title: "{model} on {gpu}"
benchmark_date: "{benchmark_date}"
model: "{model}"
gpu: "{gpu}"
data_file: "../../data/{Path(source_file).name}"
---

{chr(10).join(sections)}
"""

    return md_content


def generate_qmd_skeleton(data, source_file, output_path):
    """Generate .md file from benchmark data.

    This creates standard markdown files that render directly on GitHub/VSCode.
    """
    md_content = generate_markdown_content(data, source_file)

    with open(output_path, "w") as f:
        f.write(md_content)

    return output_path


def update_index(data, md_file):
    """Update wiki/index.md with new entry."""
    wiki_root = get_wiki_root()
    index_file = wiki_root / "index.md"

    with open(index_file) as f:
        index_content = f.read()

    # Create new entry
    model = data.get("model", "unknown")
    gpu = data.get("gpu", "unknown")
    date = datetime.now().strftime("%Y-%m-%d")
    relative_link = md_file.relative_to(wiki_root)

    new_entry = f"- [{model} on {gpu} ({date})]({relative_link})\n"

    # Add to Benchmark Results section
    if "## Benchmark Results" in index_content:
        # Insert after the section header
        parts = index_content.split("## Benchmark Results")
        index_content = parts[0] + "## Benchmark Results\n" + new_entry + parts[1]
    else:
        # Append to file
        index_content += f"\n## Benchmark Results\n{new_entry}"

    with open(index_file, "w") as f:
        f.write(index_content)

    return index_file


def update_log(operation, title, details=""):
    """Update wiki/log.md with new entry."""
    wiki_root = get_wiki_root()
    log_file = wiki_root / "log.md"
    timestamp = datetime.now().strftime("[%Y-%m-%d]")

    new_entry = f"\n## {timestamp} {operation} | {title}\n"
    if details:
        new_entry += f"{details}\n"

    with open(log_file, "a") as f:
        f.write(new_entry)

    return log_file


def ingest(source_file):
    """Ingest source JSON file into wiki."""
    source_path = Path(source_file)
    if not source_path.exists():
        print(f"Error: Source file not found: {source_file}")
        return 1

    # Load data
    print(f"Loading: {source_file}")
    data = load_source_data(source_file)

    # Validate schema
    is_valid, errors = validate_result(data)
    if not is_valid:
        print("✗ Validation failed:")
        for error in errors:
            print(f"  - {error}")
        print("\nRequired format: see specs/result-schema-spec.md")
        print(f"Or run: python3 src/tools/validate_result.py --source {source_file}")
        return 1

    # Generate output filename (.md)
    model = data.get("model", "unknown").replace("/", "-")
    gpu = data.get("gpu", "unknown").replace("/", "-")
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    md_filename = f"{model}-{gpu}-{timestamp}.md"

    # Generate .md
    wiki_root = get_wiki_root()
    output_path = wiki_root / "benchmark-results" / md_filename
    print(f"Generating: {output_path}")
    output_path.parent.mkdir(exist_ok=True)
    generate_qmd_skeleton(data, source_file, output_path)

    # Update index
    print("Updating index...")
    update_index(data, output_path)

    # Update log
    print("Updating log...")
    update_log("ingest", f"{model} on {gpu}", f"Source: {source_file}")

    print(f"\nIngest complete!")
    print(f"  - Report: {output_path}")
    print(f"  - Report renders directly on GitHub/VSCode (no Quarto render needed)")

    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingest benchmark result into LLM wiki")
    parser.add_argument("--source", required=True, help="Path to source JSON file")
    args = parser.parse_args()

    sys.exit(ingest(args.source))
