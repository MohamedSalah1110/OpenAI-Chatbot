"""
Chat service: builds messages and calls the OpenAI API.
"""
from typing import List, Dict, Any

from openai import OpenAI

from config import AppConfig
from domain import MessageRole


def build_messages(
    history: List[Dict[str, str]],
    user_input: str,
    config: AppConfig,
) -> List[Dict[str, str]]:
    """
    Build the messages list to send to the OpenAI API.

    Order:
      1. Developer prompt (if set) — instructs the model before anything else.
      2. System prompt (if set) — sets the assistant persona/context.
      3. Conversation history — previous turns.
      4. New user message.
    """
    messages: List[Dict[str, str]] = []

    if config.developer_prompt:
        messages.append(
            {"role": MessageRole.DEVELOPER.value, "content": config.developer_prompt}
        )

    if config.system_prompt:
        messages.append(
            {"role": MessageRole.SYSTEM.value, "content": config.system_prompt}
        )

    messages.extend(history)

    messages.append(
        {"role": MessageRole.USER.value, "content": user_input}
    )

    return messages


def get_chat_response(
    history: List[Dict[str, str]],
    user_input: str,
    config: AppConfig,
) -> str:
    """
    Send messages to the OpenAI Chat Completions API and return the reply text.
    Raises an exception on API error.
    """
    client = OpenAI(api_key=config.openai_api_key)

    messages = build_messages(history, user_input, config)

    response = client.chat.completions.create(
        model=config.model,
        messages=messages,  # type: ignore[arg-type]
        max_tokens=config.max_tokens,
        temperature=config.temperature,
    )

    return response.choices[0].message.content or ""
