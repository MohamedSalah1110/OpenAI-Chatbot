"""
Unit tests for chat message building and role validation.
Run with:  python -m pytest tests/ -v
"""
import pytest
from domain.roles import MessageRole
from services.chat_service import build_messages
from config.settings import AppConfig


# ---------------------------------------------------------------------------
# Role validation tests
# ---------------------------------------------------------------------------

class TestMessageRole:
    def test_valid_roles(self):
        assert MessageRole.is_valid("system")
        assert MessageRole.is_valid("user")
        assert MessageRole.is_valid("assistant")
        assert MessageRole.is_valid("developer")

    def test_invalid_role(self):
        assert not MessageRole.is_valid("admin")
        assert not MessageRole.is_valid("")
        assert not MessageRole.is_valid("SYSTEM")  # case-sensitive

    def test_enum_values(self):
        assert MessageRole.SYSTEM.value == "system"
        assert MessageRole.USER.value == "user"
        assert MessageRole.ASSISTANT.value == "assistant"
        assert MessageRole.DEVELOPER.value == "developer"

    def test_str_behaviour(self):
        # MessageRole inherits from str, so it can be used directly as a string
        assert MessageRole.USER == "user"


# ---------------------------------------------------------------------------
# Message building tests
# ---------------------------------------------------------------------------

def _make_config(**overrides) -> AppConfig:
    """Return an AppConfig with a dummy key and optional overrides."""
    cfg = AppConfig(openai_api_key="test-key")
    for k, v in overrides.items():
        object.__setattr__(cfg, k, v)
    return cfg


class TestBuildMessages:
    def test_basic_user_message(self):
        config = _make_config(system_prompt="", developer_prompt="")
        msgs = build_messages([], "Hello", config)
        assert msgs == [{"role": "user", "content": "Hello"}]

    def test_system_prompt_prepended(self):
        config = _make_config(system_prompt="Be concise.", developer_prompt="")
        msgs = build_messages([], "Hi", config)
        assert msgs[0] == {"role": "system", "content": "Be concise."}
        assert msgs[-1] == {"role": "user", "content": "Hi"}

    def test_developer_prompt_first(self):
        config = _make_config(system_prompt="Sys.", developer_prompt="Dev instructions.")
        msgs = build_messages([], "Q", config)
        assert msgs[0]["role"] == "developer"
        assert msgs[1]["role"] == "system"
        assert msgs[-1]["role"] == "user"

    def test_history_included(self):
        history = [
            {"role": "user", "content": "first question"},
            {"role": "assistant", "content": "first answer"},
        ]
        config = _make_config(system_prompt="", developer_prompt="")
        msgs = build_messages(history, "second question", config)
        assert msgs[0]["content"] == "first question"
        assert msgs[1]["content"] == "first answer"
        assert msgs[2]["content"] == "second question"

    def test_empty_prompts_excluded(self):
        config = _make_config(system_prompt="", developer_prompt="")
        msgs = build_messages([], "test", config)
        roles = [m["role"] for m in msgs]
        assert "system" not in roles
        assert "developer" not in roles

    def test_history_not_mutated(self):
        history = [{"role": "user", "content": "old"}]
        config = _make_config(system_prompt="", developer_prompt="")
        original_len = len(history)
        build_messages(history, "new", config)
        assert len(history) == original_len


# ---------------------------------------------------------------------------
# Config validation tests
# ---------------------------------------------------------------------------

class TestAppConfig:
    def test_missing_api_key_raises(self):
        config = AppConfig(openai_api_key="")
        with pytest.raises(ValueError, match="OPENAI_API_KEY"):
            config.validate()

    def test_valid_config_passes(self):
        config = AppConfig(openai_api_key="sk-test")
        config.validate()  # should not raise

    def test_defaults(self):
        config = AppConfig(openai_api_key="sk-test")
        assert config.model == "gpt-4o-mini"
        assert config.temperature == 0.7
        assert config.max_tokens == 2048
