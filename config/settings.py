"""
Configuration loaded from environment variables.
"""
import os
from dataclasses import dataclass, field


@dataclass
class AppConfig:
    """All application settings in one place."""
    openai_api_key: str = field(
        default_factory=lambda: os.environ.get("OPENAI_API_KEY", "")
    )
    model: str = field(
        default_factory=lambda: os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    )
    system_prompt: str = field(
        default_factory=lambda: os.environ.get(
            "SYSTEM_PROMPT",
            "You are a helpful, knowledgeable assistant. Provide clear, concise, and accurate responses."
        )
    )
    developer_prompt: str = field(
        default_factory=lambda: os.environ.get("DEVELOPER_PROMPT", "")
    )
    app_title: str = field(
        default_factory=lambda: os.environ.get("APP_TITLE", "AI Chatbot")
    )
    max_tokens: int = field(
        default_factory=lambda: int(os.environ.get("MAX_TOKENS", "2048"))
    )
    temperature: float = field(
        default_factory=lambda: float(os.environ.get("TEMPERATURE", "0.7"))
    )

    def validate(self) -> None:
        """Raise ValueError if required configuration is missing."""
        if not self.openai_api_key:
            raise ValueError(
                "OPENAI_API_KEY environment variable is not set. "
                "Please set it in your .env file or environment."
            )


def load_config() -> AppConfig:
    """Load and return application configuration."""
    config = AppConfig()
    return config
