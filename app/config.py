import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    api_base_url: str
    model: str
    mock: bool
    temperature: float
    max_tokens: int


def _to_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def load_settings() -> Settings:
    """Load configuration from environment variables and .env."""
    load_dotenv()

    return Settings(
        api_key=os.getenv("MIMO_API_KEY", ""),
        api_base_url=os.getenv("MIMO_API_BASE_URL", "https://api.example.com/v1").rstrip("/"),
        model=os.getenv("MIMO_MODEL", "mimo-v2.5"),
        mock=_to_bool(os.getenv("MIMO_MOCK", "true")),
        temperature=float(os.getenv("MIMO_TEMPERATURE", "0.4")),
        max_tokens=int(os.getenv("MIMO_MAX_TOKENS", "2048")),
    )
