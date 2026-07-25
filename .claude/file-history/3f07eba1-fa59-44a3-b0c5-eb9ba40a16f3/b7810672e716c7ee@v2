# 🏦 Banking Customer Support AI Agent

A beginner-friendly AI-powered chatbot for banking customer support, built using:
- **Python** — core programming language
- **Anthropic Claude** — AI model for answering questions
- **Streamlit** — web-based chat interface

---

## 📁 Project Structure

```
day2_3/
├── app.py              # Main Streamlit web app (UI layer)
├── agent.py            # AI agent logic (calls Claude API)
├── knowledge_base.py   # Banking FAQs and knowledge data
├── requirements.txt    # Python package dependencies
└── README.md           # This file
```

### File Responsibilities

| File | Purpose |
|------|---------|
| `knowledge_base.py` | Contains all banking FAQs. Edit this to update bank information. |
| `agent.py` | Connects to Claude API, defines the system prompt and response logic. |
| `app.py` | Runs the Streamlit chat UI — what users interact with. |

---

## 🚀 How to Run

### Step 1: Prerequisites

Make sure you have:
- Python 3.9 or higher installed
- An Anthropic API key ([get one here](https://console.anthropic.com/))

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Set Your API Key

**On Linux/Mac:**
```bash
export ANTHROPIC_API_KEY="your-api-key-here"
```

**On Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
```

**On Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY="your-api-key-here"
```

### Step 4: Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 💬 What the Chatbot Can Answer

The bot only answers questions from its built-in knowledge base:

| Topic | Example Questions |
|-------|------------------|
| 💰 Account Balance | "How do I check my balance?" |
| 🏦 Branch Timings | "What are the branch hours?" |
| 🏧 ATM Locations | "How do I find a nearby ATM?" |
| 💳 Credit Card Bills | "When is my credit card bill due?" |
| 🏠 Loan Products | "What loans does the bank offer?" |
| 📝 Complaints | "How do I register a complaint?" |
| 💸 Transfers | "What are NEFT/IMPS charges?" |

**Outside banking questions are politely refused** — e.g., "What's the weather today?" will get a polite decline and a redirect to banking topics.

---

## 🔧 How It Works (For Beginners)

```
User types a question
        ↓
Streamlit captures the input (app.py)
        ↓
Question + conversation history sent to Claude (agent.py)
        ↓
Claude reads the banking knowledge base (knowledge_base.py)
        ↓
Claude generates an answer based ONLY on the knowledge base
        ↓
Answer displayed in the chat interface (app.py)
```

### Key Concepts

**System Prompt** (`agent.py`): Instructions given to Claude that tell it to:
- Only answer banking questions
- Use only the provided knowledge base
- Refuse non-banking questions politely

**Chat History**: The full conversation is sent to Claude on every message,
so it can remember context (e.g., "What about home loans?" after asking about loans).

**Session State** (`app.py`): Streamlit's mechanism to persist data across
page reruns — used to keep the chat history alive during a session.

---

## 🛠️ Customization Guide

### Update Bank Information
Edit `knowledge_base.py`:
- Change branch timings in the `=== BRANCH TIMING ===` section
- Update interest rates in `=== LOAN PRODUCTS ===`
- Modify ATM limits in `=== ATM LOCATIONS ===`

### Add New Topics
In `knowledge_base.py`:
1. Add a new section like `=== FIXED DEPOSITS ===`
2. Add Q&A pairs in the same format
3. Add related keywords to `SUPPORTED_TOPICS` list

### Change the AI Model
In `agent.py`, change the `MODEL` variable:
```python
MODEL = "claude-haiku-4-5"    # Faster and cheaper
MODEL = "claude-opus-4-8"    # More capable (default)
```

### Customize the UI
In `app.py`:
- Change bank name in the header HTML
- Modify the sidebar contact details
- Add/remove quick topic suggestions

---

## ⚠️ Important Notes

1. **No Personal Data**: The bot cannot access real account data — it only answers general questions.
2. **API Key Security**: Never share or commit your API key to version control.
3. **Knowledge Base Accuracy**: Ensure the information in `knowledge_base.py` is accurate and up-to-date.
4. **Rate Limits**: The Anthropic API has usage limits. Check your dashboard if you hit errors.

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| `AuthenticationError` | Check that `ANTHROPIC_API_KEY` is set correctly |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| App not opening | Try `streamlit run app.py --server.port 8502` |
| Bot gives wrong answers | Review and update `knowledge_base.py` |

---

## 📚 Learning Resources

- [Anthropic Python SDK Docs](https://github.com/anthropics/anthropic-sdk-python)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Claude API Reference](https://docs.anthropic.com)
