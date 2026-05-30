"""Simple metrics container - any metric, flexible structure."""
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Optional
from datetime import datetime


@dataclass
class Metrics:
    """Simple metrics container.

    Usage:
        metrics = Metrics(model="qwen3.6-int4", gpu="RTX3090")
        metrics.add("accuracy", 0.95)
        metrics.add("latency_ms", 45.2)

        # Add grouped metrics
        metrics.add_group("gpu", utilization_percent=85, temperature_c=72)

        # Add nested
        metrics.add_nested("quality.mmlu", 0.72)
        metrics.add_nested("quality.gsm8k", 0.65)

        metrics.save("data/result.json")
    """

    # Required metadata
    model: str
    gpu: str
    date: str

    # Optional timestamp
    timestamp: Optional[str] = None

    # All metrics stored here
    _data: Dict[str, Any] = field(default_factory=dict)

    # Config info
    config: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.now().isoformat()

    def add(self, name: str, value: Any) -> None:
        """Add a flat metric.

        Args:
            name: Metric name
            value: Metric value (number, string, dict, etc.)
        """
        self._data[name] = value

    def add_group(self, group_name: str, **kwargs) -> None:
        """Add multiple metrics as a group.

        Args:
            group_name: Name of the group
            **kwargs: Metric key-value pairs

        Example:
            metrics.add_group("gpu", utilization_percent=85, temperature_c=72)
            # Result: {"gpu_metrics": {"utilization_percent": 85, "temperature_c": 72}}
        """
        if group_name not in self._data:
            self._data[f"{group_name}_metrics"] = {}
        elif not isinstance(self._data[f"{group_name}_metrics"], dict):
            self._data[f"{group_name}_metrics"] = {}
        self._data[f"{group_name}_metrics"].update(kwargs)

    def add_nested(self, path: str, value: Any) -> None:
        """Add a nested metric using dot notation.

        Args:
            path: Dot-separated path (e.g., "quality.mmlu")
            value: Metric value

        Example:
            metrics.add_nested("quality.mmlu", 0.72)
            metrics.add_nested("quality.gsm8k", 0.65)
            # Result: {"quality_metrics": {"mmlu": 0.72, "gsm8k": 0.65}}
        """
        parts = path.split(".")
        group_name = parts[0]

        # Create group if not exists
        group_key = f"{group_name}_metrics"
        if group_key not in self._data:
            self._data[group_key] = {}

        # Navigate to nested location
        current = self._data[group_key]
        for part in parts[1:-1]:
            if part not in current:
                current[part] = {}
            elif not isinstance(current[part], dict):
                # Convert non-dict to dict if needed
                current[part] = {"_value": current[part]}
            current = current[part]

        # Set value
        current[parts[-1]] = value

    def get(self, path: str, default: Any = None) -> Any:
        """Get a metric value by path.

        Args:
            path: Metric name or dot-separated path
            default: Default value if not found

        Example:
            metrics.get("accuracy")
            metrics.get("quality.mmlu")
        """
        if "." in path:
            parts = path.split(".")
            group_key = f"{parts[0]}_metrics"
            if group_key not in self._data:
                return default

            current = self._data[group_key]
            for part in parts[1:]:
                if isinstance(current, dict) and part in current:
                    current = current[part]
                else:
                    return default
            return current
        else:
            return self._data.get(path, default)

    def set_config(self, **kwargs) -> None:
        """Set configuration parameters."""
        self.config.update(kwargs)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        result = {
            "model": self.model,
            "gpu": self.gpu,
            "date": self.date
        }

        if self.timestamp:
            result["timestamp"] = self.timestamp

        # Add all metric groups
        result.update(self._data)

        # Add config if present
        if self.config:
            result["config"] = self.config

        return result

    def save(self, path: str) -> None:
        """Save to JSON file.

        Args:
            path: Output file path
        """
        output_path = Path(path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with open(output_path, "w") as f:
            json.dump(self.to_dict(), f, indent=2)

        print(f"✓ Metrics saved to: {output_path}")

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Metrics":
        """Create Metrics from dictionary.

        Args:
            data: Dictionary with model, gpu, date and optional metrics

        Example:
            data = {
                "model": "qwen3.6-int4",
                "gpu": "RTX3090",
                "date": "2026-05-27",
                "accuracy": 0.95,
                "quality_metrics": {"mmlu": 0.72}
            }
            metrics = Metrics.from_dict(data)
        """
        # Extract required fields
        model = data.get("model", "unknown")
        gpu = data.get("gpu", "unknown")
        date = data.get("date", datetime.now().strftime("%Y-%m-%d"))

        # Create instance
        metrics = cls(model=model, gpu=gpu, date=date)

        # Set timestamp if present
        if "timestamp" in data:
            metrics.timestamp = data["timestamp"]

        # Extract config
        if "config" in data:
            metrics.config = data["config"]

        # Add all other fields as metrics
        excluded = {"model", "gpu", "date", "timestamp", "config"}
        for key, value in data.items():
            if key not in excluded:
                # If it's already a metric group (ends with _metrics)
                if key.endswith("_metrics"):
                    group_name = key[:-8]  # Remove "_metrics" suffix
                    metrics._data[key] = value
                else:
                    metrics.add(key, value)

        return metrics

    def __repr__(self) -> str:
        """String representation."""
        metric_count = sum(len(v) if isinstance(v, dict) else 1 for v in self._data.values())
        return f"Metrics(model={self.model}, gpu={self.gpu}, {metric_count} metrics)"
