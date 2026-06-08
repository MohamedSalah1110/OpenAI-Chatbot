<div align="center">

<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?style=for-the-badge&logo=openai&logoColor=white"/>
<img src="https://img.shields.io/badge/Tests-13%20Passing-2ea44f?style=for-the-badge&logo=pytest&logoColor=white"/>

<br/>

# 🤖 OpenAI Chatbot Platform

### A clean, structured chatbot built with Python, Streamlit & the OpenAI Chat Completions API

</div>

---

## 🎓 About This Project

This project was built as part of the **Vibe Coding** Course at the **Information Technology Institute (ITI)** — Intake 46, Telco-Cloud Professional Training Program, Ismailia branch.

**Vibe coding** is a development philosophy focused on moving quickly from idea to working software while still keeping the codebase clean, understandable, and ready to grow. The goal isn't to over-engineer from day one — it's to ship something real, structured, and extendable without getting lost in planning.

This chatbot puts that philosophy into practice:

- The app went from zero to a fully working browser-based AI chatbot in one session
- Code is split into clear layers (UI / domain / config / service) instead of one big script
- It's easy to test, easy to configure, and easy to build on top of

> Built at ITI as a hands-on demonstration that good structure and speed are not opposites.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 Chat Interface | Streamlit-powered browser UI with a dark, minimal design |
| 🧠 OpenAI Integration | Full conversation history sent to the Chat Completions API each turn |
| 🔐 Env-based Config | API key and all settings loaded from `.env` — nothing hardcoded |
| 🗂️ Domain Model | `MessageRole` enum for type-safe role management |
| 🏗️ Layered Structure | UI, domain, config, and service layers are fully separated |
| 🧪 Unit Tests | 13 tests covering roles, message building, and config validation |
| 🧹 Clear Chat | Reset conversation history instantly with one button |
| 🛠️ System & Dev Prompts | Configurable assistant persona and developer-level instructions |

---

## 📁 Project Structure

```
chatbot_platform/
├── app.py                  ← Streamlit UI entry point
├── .env                    ← Your secrets (never commit this)
├── .env.example            ← Safe template for Git
├── requirements.txt
├── pyproject.toml          ← pytest configuration
├── README.md
│
├── config/
│   ├── __init__.py
│   └── settings.py         ← AppConfig dataclass, loaded from env vars
│
├── domain/
│   ├── __init__.py
│   └── roles.py            ← MessageRole enum (system/user/assistant/developer)
│
├── services/
│   ├── __init__.py
│   └── chat_service.py     ← build_messages() + get_chat_response()
│
└── tests/
    ├── __init__.py
    └── test_chat.py        ← Unit tests for all layers
```

---

## 🚀 Quick Start

### 1. Clone and enter the project

```bash
git clone <your-repo-url>
cd chatbot_platform
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Copy `.env.example` to `.env` and fill in your key:

```env
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4o-mini          # or gpt-4o, gpt-3.5-turbo, etc.
SYSTEM_PROMPT=You are a helpful assistant.
TEMPERATURE=0.7
MAX_TOKENS=2048
```

### 5. Run the app

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

---

## 🧪 Run Tests

```bash
python -m pytest tests/ -v
```

Expected output:

```
tests/test_chat.py::TestMessageRole::test_valid_roles         PASSED
tests/test_chat.py::TestMessageRole::test_invalid_role        PASSED
tests/test_chat.py::TestMessageRole::test_enum_values         PASSED
tests/test_chat.py::TestMessageRole::test_str_behaviour       PASSED
tests/test_chat.py::TestBuildMessages::test_basic_user_message PASSED
...
13 passed in 0.57s
```

---

## ⚙️ Configuration Reference

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | *(required)* | Your OpenAI API key |
| `OPENAI_MODEL` | `gpt-4o-mini` | Model to use for completions |
| `SYSTEM_PROMPT` | *(helpful assistant)* | Sets the assistant's persona |
| `DEVELOPER_PROMPT` | *(empty)* | Injected before the system prompt |
| `TEMPERATURE` | `0.7` | Sampling temperature (0.0 – 2.0) |
| `MAX_TOKENS` | `2048` | Maximum tokens in the response |
| `APP_TITLE` | `AI Chatbot` | Browser tab title |

---

## 🔮 Extending the Platform

Some ideas for future features:

- **Streaming responses** — use `stream=True` for token-by-token output
- **Multiple model providers** — swap OpenAI for Anthropic, Cohere, Gemini, etc.
- **Chat history persistence** — save conversations to SQLite or a database
- **Authentication** — add a login page with `streamlit-authenticator`
- **Tool calling** — enable function calling / tool use via the API
- **Deployment** — containerise with Docker and deploy to Cloud Run or Fly.io

---

<div align="center">

Made with ❤️ during the **Vibe Coding** Course · **ITI Intake 46** · Ismailia, Egypt

</div>
