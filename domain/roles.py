"""
Domain model for supported OpenAI chat message roles.
"""
from enum import Enum


class MessageRole(str, Enum):
    """Supported roles in the OpenAI Chat Completions API."""
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    DEVELOPER = "developer"

    @classmethod
    def is_valid(cls, role: str) -> bool:
        """Check if a role string is a valid MessageRole."""
        return role in {r.value for r in cls}
