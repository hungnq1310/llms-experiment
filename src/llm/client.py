"""OpenAI-compatible LLM client with YAML configuration."""

import os
import yaml
from pathlib import Path
from openai import OpenAI
from typing import Optional

DEFAULT_CONFIG_PATH = "configs/llm.yaml"
DEFAULT_PROFILE = "generation"  # Which profile to use by default


class LLMClient:
    """LLM client with YAML configuration and profile support."""

    def __init__(self, config_path: str = None, profile: str = None):
        """Initialize LLM client from YAML config.

        Args:
            config_path: Path to LLM config YAML (default: configs/llm.yaml)
            profile: Profile name to use (generation/analysis/validation)
        """
        self.config_path = Path(config_path or DEFAULT_CONFIG_PATH)
        self.profile = profile or DEFAULT_PROFILE
        self._config = self._load_config()
        self._client: Optional[OpenAI] = None

    def _load_config(self) -> dict:
        """Load LLM configuration from YAML."""
        if not self.config_path.exists():
            # Fallback to env vars for backward compatibility
            return {
                "model": os.getenv("LLM_MODEL", "<model-name>"),
                "base_url": os.getenv("LLM_BASE_URL", "http://localhost:8585/v1"),
                "api_key": os.getenv("LLM_API_KEY", "any"),
                "temperature": 0.3,
                "max_tokens": 2000
            }

        with open(self.config_path) as f:
            config = yaml.safe_load(f)

        # Get profile-specific config
        if self.profile in config:
            return config[self.profile]
        return config.get("generation", {})

    @property
    def model(self) -> str:
        """Get model name from config."""
        return self._config.get("model", "<model-name>")

    @property
    def base_url(self) -> str:
        """Get base URL from config."""
        base_url = self._config.get("base_url")
        if base_url is None:
            base_url = os.getenv("LLM_BASE_URL", "http://localhost:8585/v1")
        return base_url

    @property
    def api_key(self) -> str:
        """Get API key from config."""
        api_key = self._config.get("api_key")
        if api_key is None:
            api_key = os.getenv("LLM_API_KEY", "any")
        return api_key

    @property
    def temperature(self) -> float:
        """Get temperature from config."""
        return self._config.get("temperature", 0.3)

    @property
    def max_tokens(self) -> int:
        """Get max tokens from config."""
        return self._config.get("max_tokens", 2000)

    def get_client(self) -> OpenAI:
        """Get configured OpenAI client."""
        if self._client is None:
            self._client = OpenAI(
                base_url=self.base_url,
                api_key=self.api_key
            )
        return self._client


# Backward compatibility functions
def get_base_url():
    """Get LLM base URL from environment variable (legacy)."""
    return os.getenv("LLM_BASE_URL", "http://localhost:8585/v1")


def get_api_key():
    """Get LLM API key from environment variable (legacy)."""
    return os.getenv("LLM_API_KEY", "any")


def get_model():
    """Get configured model name from environment variable (legacy)."""
    return os.getenv("LLM_MODEL", "<model-name>")


def get_client():
    """Get configured LLM client (legacy, uses default profile)."""
    client = LLMClient()
    return client.get_client()


def get_client_for_profile(profile: str) -> LLMClient:
    """Get client with specific profile.

    Args:
        profile: Profile name (generation/analysis/validation)

    Returns:
        LLMClient instance configured with the specified profile
    """
    return LLMClient(profile=profile)
