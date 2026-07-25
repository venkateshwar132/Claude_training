# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

```bash
# Install dependencies
pip install -r requirements.txt

# Set the API key (required)
export ANTHROPIC_API_KEY="your-key-here"

# Start the Streamlit app (opens at http://localhost:8501)
streamlit run app.py
```

## Auth Layer

Login is handled in `users.py` + the `show_login()` / `show_chat()` split in `app.py`.

- `users.py` stores a `USERS` dict of `username → SHA-256(password)`. Add users by generating a hash with `python3 -c "import hashlib; print(hashlib.sha256('pw'.encode()).hexdigest())"`.
- `app.py` checks `st.session_state.get("authenticated")` at the bottom of the script and routes to either `show_login()` or `show_chat()`. All chat state (`messages`, `chat_history`, `initialized`) is reset on login and wiped on logout via `do_logout()` which deletes every session key.
- The login form uses `st.form` so Enter submits it without a page flicker.

Demo credentials (defined in `users.py`): `alice / password123`, `bob / securepass`, `demo / demo1234`.

## Architecture

This is a 3-file application with a clear separation of concerns:

- **`knowledge_base.py`** — Static data only. Contains `BANKING_KNOWLEDGE_BASE` (a multi-section Q&A string injected verbatim into the system prompt) and `SUPPORTED_TOPICS` (a keyword list used as a soft pre-filter). No logic here.

- **`agent.py`** — All Claude API interaction. The `SYSTEM_PROMPT` is an f-string that embeds the entire `BANKING_KNOWLEDGE_BASE` at import time — meaning the knowledge base is baked into every API call as the system prompt. `get_banking_response()` takes the current user message plus the full `chat_history` list and makes a stateless API call with the complete conversation each time. `is_banking_related()` is a keyword pre-filter that is defined but not currently called in `app.py` (the AI's system prompt handles topic enforcement end-to-end).

- **`app.py`** — Streamlit UI. Maintains **two parallel lists** in `st.session_state`: `messages` (displayed in the chat UI, includes the welcome message) and `chat_history` (sent to the Claude API, excludes the welcome message). These must stay in sync — `chat_history` is appended only after a successful API response.

## Key Design Decisions

**Dual history lists:** `messages` and `chat_history` are intentionally separate. The welcome message in `messages` is never sent to the API. When modifying conversation logic, update both lists consistently (after the API call succeeds, not before).

**Knowledge base as system prompt:** `BANKING_KNOWLEDGE_BASE` is a plain string embedded directly in `SYSTEM_PROMPT`. Adding new topics means adding Q&A text to that string and optionally adding keywords to `SUPPORTED_TOPICS`. There is no retrieval or chunking — the full KB goes into every request.

**Scope enforcement is AI-side:** The system prompt instructs Claude to refuse non-banking questions. The `is_banking_related()` keyword filter exists as an optional pre-check but is not wired into the UI flow.

## Changing the Model

The model is set as `MODEL = "claude-opus-4-8"` in `agent.py`. To use a cheaper/faster model for development, change it to `"claude-haiku-4-5"`.
