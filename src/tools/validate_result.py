#!/usr/bin/env python3
"""Validate benchmark result JSON against required schema."""
import argparse
import json
import sys
from pathlib import Path


def validate_result(data):
    """Validate benchmark result data.

    Returns:
        tuple: (is_valid, errors)
    """
    errors = []

    # Required fields
    required_fields = ["model", "gpu", "date"]
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
        elif not isinstance(data[field], str):
            errors.append(f"Field '{field}' must be a string")

    # Validate metric groups (any *_metrics key)
    for key in data:
        if key.endswith("_metrics"):
            if not isinstance(data[key], dict):
                errors.append(f"'{key}' must be a dict")

    # Validate config if present
    if "config" in data and not isinstance(data["config"], dict):
        errors.append("'config' must be a dict")

    return len(errors) == 0, errors


def main():
    parser = argparse.ArgumentParser(description="Validate benchmark result JSON")
    parser.add_argument("--source", required=True, help="Path to JSON file")
    args = parser.parse_args()

    source_path = Path(args.source)
    if not source_path.exists():
        print(f"✗ File not found: {args.source}")
        return 1

    # Load and validate
    with open(source_path) as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"✗ Invalid JSON: {e}")
            return 1

    is_valid, errors = validate_result(data)

    if is_valid:
        print("✓ JSON is valid")
        print(f"  model: {data.get('model')}")
        print(f"  gpu: {data.get('gpu')}")
        print(f"  date: {data.get('date')}")

        # Show metric groups
        groups = [k for k in data.keys() if k.endswith("_metrics")]
        if groups:
            print(f"  metric groups: {', '.join(groups)}")

        return 0
    else:
        print("✗ Validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
