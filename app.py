"""
Main Streamlit application entry point.
Run with:  streamlit run app.py
"""
import sys
import os

# Allow imports from project root regardless of working directory
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st
from dotenv import load_dotenv

from config import load_config
from domain import MessageRole
from services import get_chat_response

# ── Load .env if present ──────────────────────────────────────────────────────
load_dotenv()

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@300;400;500&display=swap');

    /* ── Global reset & background ── */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #0b0c0f !important;
        color: #e8e4dc !important;
    }
    [data-testid="stApp"] {
        background-color: #0b0c0f !important;
    }
    [data-testid="stHeader"] { background: transparent !important; }
    [data-testid="stToolbar"] { display: none !important; }

    /* ── Main container ── */
    .main .block-container {
        max-width: 760px;
        padding: 3rem 2rem 6rem 2rem;
        margin: 0 auto;
    }

    /* ── Header ── */
    .chat-header {
        text-align: center;
        padding: 2.5rem 0 2rem 0;
        border-bottom: 1px solid #1e2029;
        margin-bottom: 2.5rem;
    }
    .chat-header h1 {
        font-family: 'DM Serif Display', serif;
        font-size: 2.6rem;
        font-weight: 400;
        color: #f0ebe0;
        letter-spacing: -0.02em;
        margin: 0;
        line-height: 1;
    }
    .chat-header h1 span {
        font-style: italic;
        color: #c9a96e;
    }
    .chat-header p {
        font-family: 'DM Mono', monospace;
        font-size: 0.72rem;
        font-weight: 300;
        color: #4a4f5e;
        letter-spacing: 0.18em;
        text-transform: uppercase;
        margin: 0.8rem 0 0 0;
    }

    /* ── Message bubbles ── */
    .msg-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.6rem;
        align-items: flex-start;
    }
    .msg-row.user-row { flex-direction: row-reverse; }

    .msg-avatar {
        width: 32px;
        height: 32px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-family: 'DM Serif Display', serif;
        font-size: 0.75rem;
        flex-shrink: 0;
        margin-top: 2px;
    }
    .avatar-user {
        background: linear-gradient(135deg, #c9a96e, #a07840);
        color: #0b0c0f;
    }
    .avatar-ai {
        background: #1a1d27;
        border: 1px solid #2a2d3a;
        color: #c9a96e;
    }

    .msg-bubble {
        max-width: 82%;
        padding: 0.9rem 1.2rem;
        border-radius: 16px;
        font-family: 'DM Mono', monospace;
        font-size: 0.875rem;
        font-weight: 300;
        line-height: 1.65;
        word-wrap: break-word;
    }
    .bubble-user {
        background: #1a1d27;
        border: 1px solid #252836;
        color: #ddd8cc;
        border-radius: 16px 4px 16px 16px;
    }
    .bubble-ai {
        background: #13141a;
        border: 1px solid #1e2029;
        color: #e8e4dc;
        border-radius: 4px 16px 16px 16px;
    }

    /* ── Thinking indicator ── */
    .thinking-row {
        display: flex;
        gap: 1rem;
        margin-bottom: 1.6rem;
        align-items: center;
    }
    .thinking-dots {
        display: flex;
        gap: 4px;
        padding: 0.9rem 1.2rem;
        background: #13141a;
        border: 1px solid #1e2029;
        border-radius: 4px 16px 16px 16px;
    }
    .thinking-dots span {
        width: 6px;
        height: 6px;
        background: #c9a96e;
        border-radius: 50%;
        animation: pulse 1.2s infinite ease-in-out;
    }
    .thinking-dots span:nth-child(2) { animation-delay: 0.2s; }
    .thinking-dots span:nth-child(3) { animation-delay: 0.4s; }
    @keyframes pulse {
        0%, 80%, 100% { opacity: 0.25; transform: scale(0.85); }
        40%            { opacity: 1;    transform: scale(1);    }
    }

    /* ── Empty state ── */
    .empty-state {
        text-align: center;
        padding: 4rem 0;
        opacity: 0.4;
    }
    .empty-state .icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }
    .empty-state p {
        font-family: 'DM Mono', monospace;
        font-size: 0.78rem;
        font-weight: 300;
        letter-spacing: 0.1em;
        color: #4a4f5e;
    }

    /* ── Error banner ── */
    .error-banner {
        background: #1a0e0e;
        border: 1px solid #4a1c1c;
        border-radius: 10px;
        padding: 1rem 1.2rem;
        color: #e07070;
        font-family: 'DM Mono', monospace;
        font-size: 0.8rem;
        margin-bottom: 1rem;
    }

    /* ── Input area ── */
    [data-testid="stChatInput"] {
        background: #13141a !important;
        border: 1px solid #252836 !important;
        border-radius: 14px !important;
        font-family: 'DM Mono', monospace !important;
        font-size: 0.875rem !important;
        color: #e8e4dc !important;
    }
    [data-testid="stChatInput"]:focus-within {
        border-color: #c9a96e !important;
        box-shadow: 0 0 0 3px rgba(201, 169, 110, 0.08) !important;
    }
    [data-testid="stChatInput"] textarea {
        background: transparent !important;
        color: #e8e4dc !important;
        font-family: 'DM Mono', monospace !important;
    }
    [data-testid="stChatInput"] button {
        color: #c9a96e !important;
    }

    /* ── Clear button ── */
    .stButton button {
        background: transparent !important;
        border: 1px solid #252836 !important;
        color: #4a4f5e !important;
        font-family: 'DM Mono', monospace !important;
        font-size: 0.72rem !important;
        font-weight: 400 !important;
        letter-spacing: 0.12em !important;
        text-transform: uppercase !important;
        border-radius: 8px !important;
        padding: 0.35rem 1rem !important;
        transition: all 0.2s ease !important;
    }
    .stButton button:hover {
        border-color: #c9a96e !important;
        color: #c9a96e !important;
        background: rgba(201, 169, 110, 0.05) !important;
    }

    /* ── Model badge ── */
    .model-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: #13141a;
        border: 1px solid #1e2029;
        border-radius: 20px;
        padding: 0.25rem 0.75rem;
        font-family: 'DM Mono', monospace;
        font-size: 0.65rem;
        font-weight: 300;
        color: #4a4f5e;
        letter-spacing: 0.1em;
        margin-bottom: 0.5rem;
    }
    .model-badge .dot {
        width: 5px;
        height: 5px;
        background: #3a8a5a;
        border-radius: 50%;
        animation: blink 2s infinite;
    }
    @keyframes blink {
        0%, 100% { opacity: 1; }
        50%       { opacity: 0.3; }
    }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 4px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #252836; border-radius: 2px; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #0e0f14 !important;
        border-right: 1px solid #1a1d27 !important;
    }
    [data-testid="stSidebar"] * { color: #8a8f9e !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Load config ───────────────────────────────────────────────────────────────
try:
    config = load_config()
    config.validate()
    config_error = None
except ValueError as exc:
    config_error = str(exc)
    config = None

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="chat-header">
        <h1>AI <span>Chat</span></h1>
        <p>Powered by OpenAI · GPT-4o-mini</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar settings ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙ Settings")
    st.markdown("---")

    if config:
        st.markdown(f"**Model:** `{config.model}`")
        st.markdown(f"**Temperature:** `{config.temperature}`")
        st.markdown(f"**Max tokens:** `{config.max_tokens}`")

        if config.system_prompt:
            with st.expander("System Prompt"):
                st.text(config.system_prompt)

    st.markdown("---")
    st.markdown(
        "<p style='font-size:0.7rem;color:#4a4f5e;font-family:monospace;'>OpenAI Chatbot Platform<br>v1.0.0</p>",
        unsafe_allow_html=True,
    )

# ── Config error guard ────────────────────────────────────────────────────────
if config_error:
    st.markdown(
        f'<div class="error-banner">⚠ Configuration error: {config_error}</div>',
        unsafe_allow_html=True,
    )
    st.stop()

# ── Top bar: model badge + clear button ───────────────────────────────────────
col_badge, col_spacer, col_clear = st.columns([3, 5, 2])
with col_badge:
    st.markdown(
        f'<div class="model-badge"><span class="dot"></span>{config.model}</div>',
        unsafe_allow_html=True,
    )
with col_clear:
    if st.button("Clear", key="clear_btn"):
        st.session_state.messages = []
        st.rerun()

# ── Chat history ──────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown(
        """
        <div class="empty-state">
            <div class="icon">✦</div>
            <p>Begin a conversation below.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    for msg in st.session_state.messages:
        role = msg["role"]
        content = msg["content"]

        if role == MessageRole.USER.value:
            st.markdown(
                f"""
                <div class="msg-row user-row">
                    <div class="msg-avatar avatar-user">You</div>
                    <div class="msg-bubble bubble-user">{content}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        elif role == MessageRole.ASSISTANT.value:
            # Escape HTML in assistant reply to prevent injection
            import html as _html
            safe_content = _html.escape(content).replace("\n", "<br>")
            st.markdown(
                f"""
                <div class="msg-row">
                    <div class="msg-avatar avatar-ai">AI</div>
                    <div class="msg-bubble bubble-ai">{safe_content}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ── Chat input ────────────────────────────────────────────────────────────────
user_input = st.chat_input("Ask me anything…")

if user_input and user_input.strip():
    # Add user message to history
    st.session_state.messages.append(
        {"role": MessageRole.USER.value, "content": user_input.strip()}
    )

    # Show thinking indicator while fetching
    thinking_placeholder = st.empty()
    thinking_placeholder.markdown(
        """
        <div class="thinking-row">
            <div class="msg-avatar avatar-ai">AI</div>
            <div class="thinking-dots">
                <span></span><span></span><span></span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Build history WITHOUT the just-added user message (service adds it)
    history = st.session_state.messages[:-1]

    try:
        reply = get_chat_response(history, user_input.strip(), config)
    except Exception as exc:
        reply = None
        error_msg = str(exc)

    thinking_placeholder.empty()

    if reply is not None:
        st.session_state.messages.append(
            {"role": MessageRole.ASSISTANT.value, "content": reply}
        )
    else:
        st.markdown(
            f'<div class="error-banner">⚠ API error: {error_msg}</div>',
            unsafe_allow_html=True,
        )

    st.rerun()
