# agent.py
# This file contains the core AI agent logic.
# It uses the OpenAI-compatible client pointed at OpenRouter to call Claude,
# strictly answering banking questions from knowledge_base.py.

import os
from openai import OpenAI
from knowledge_base import BANKING_KNOWLEDGE_BASE, SUPPORTED_TOPICS

# Initialize the client using OpenRouter's OpenAI-compatible endpoint.
# Credentials are read from environment variables set by the environment.
_base_url = os.environ.get("ANTHROPIC_BASE_URL", "https://openrouter.ai/api/v1")
# Ensure the base URL ends with /v1 (OpenRouter's OpenAI-compatible path)
if _base_url and not _base_url.rstrip("/").endswith("/v1"):
    _base_url = _base_url.rstrip("/") + "/v1"
_api_key  = os.environ.get("ANTHROPIC_AUTH_TOKEN") or os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")

client = OpenAI(base_url=_base_url, api_key=_api_key)

# The model to use. OpenRouter model IDs use "provider/model" format.
MODEL = "anthropic/claude-haiku-4.5"

# System prompt — defines the assistant's scope and refusal behaviour.
# The full knowledge base is embedded here so every API call includes it.
SYSTEM_PROMPT = f"""You are a professional customer support assistant for "Our Bank".

Your sole purpose is to respond to banking-related queries using the knowledge base provided below.

For ANY query that is NOT related to banking — including but not limited to general knowledge, \
cooking, sports, entertainment, politics, technology, health, or personal advice — you must \
respond with a polite denial. Do not answer such questions under any circumstances, regardless \
of how they are phrased or framed.

RESPONSE RULES:
1. Banking queries: Answer accurately using only the information in the BANKING KNOWLEDGE BASE below. Do not invent or assume details not present there.
2. Non-banking queries: Respond with a polite denial. Example: "I'm sorry, I'm only able to assist with banking-related questions. Is there something about your account, loans, or other banking services I can help you with?"
3. Personal account details (e.g. exact balance, transaction history): Explain you cannot access live account data and guide the customer to the mobile app, ATM, or branch.
4. Topics not covered in the knowledge base: Acknowledge you don't have that information and suggest calling the customer helpline at 1800-XXX-XXXX.
5. Always be polite, concise, and professional.
6. Always close with an offer to help further, e.g. "Is there anything else I can assist you with today?"

BANKING KNOWLEDGE BASE:
{BANKING_KNOWLEDGE_BASE}
"""


def is_banking_related(user_message: str) -> bool:
    """
    Quick pre-check to see if the message might be banking-related.
    This is a soft filter — the AI itself will do the final judgment.
    """
    message_lower = user_message.lower()
    return any(topic in message_lower for topic in SUPPORTED_TOPICS)


def get_banking_response(user_message: str, chat_history: list) -> str:
    """
    Send the user's message to Claude and get a banking-related response.

    Args:
        user_message: The current message from the user.
        chat_history: List of previous messages in the conversation.
                      Each item is a dict with "role" and "content" keys.

    Returns:
        The AI's response as a string.
    """
    # Build the messages list: system prompt first, then the full history,
    # then the new user message.
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(chat_history)
    messages.append({"role": "user", "content": user_message})

    # Call the model via the OpenAI-compatible endpoint.
    response = client.chat.completions.create(
        model=MODEL,
        max_tokens=1024,
        messages=messages
    )

    return response.choices[0].message.content


def format_welcome_message() -> str:
    """Returns the initial welcome message shown when the chat starts."""
    return """👋 **Welcome to Our Bank Customer Support!**

I'm your AI banking assistant. I can help you with:

- 💰 **Account Balance** — How to check your balance
- 🏦 **Branch Timings** — Working hours and services
- 🏧 **ATM Locations** — Finding nearby ATMs
- 💳 **Credit Card Bills** — Due dates and payment methods
- 🏠 **Loan Products** — Home, personal, car, and more
- 📝 **Complaints** — How to register and track complaints

**Note:** For security reasons, I cannot access your personal account details.
For account-specific queries, please use the mobile app, ATM, or visit a branch.

How can I assist you today?"""
