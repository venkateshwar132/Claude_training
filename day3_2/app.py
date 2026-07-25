#!/usr/bin/env python3
"""
Banking Customer Support AI Agent - Web Interface (Streamlit)

Run with: streamlit run app.py
"""

import os
import streamlit as st
from dotenv import load_dotenv
from anthropic import Anthropic
from banking_agent import BANKING_SYSTEM_PROMPT

# Load environment variables from .env file
load_dotenv()

st.set_page_config(
    page_title="🏦 Banking AI Agent",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Check for API key
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    st.error("❌ ANTHROPIC_API_KEY not found!")
    st.info("""
    **Setup Instructions:**

    1. Create `.env` file:
       ```bash
       cp .env.example .env
       ```

    2. Edit `.env` and add your API key:
       ```
       ANTHROPIC_API_KEY=your_actual_key_here
       ```

    3. Get your key at: https://console.anthropic.com

    4. Restart the app:
       ```bash
       streamlit run app.py
       ```
    """)
    st.stop()

# Initialize Anthropic client
client = Anthropic(api_key=api_key)

# Initialize session state for conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("🏦 CustomerBank AI Support")
    st.markdown("---")

    st.subheader("About This Agent")
    st.write(
        "I can help you with banking queries including:\n"
        "• Account balance inquiry\n"
        "• Branch timings\n"
        "• ATM locations\n"
        "• Credit card details\n"
        "• Loan products\n"
        "• Complaint registration"
    )

    st.markdown("---")

    st.subheader("Sample Customer IDs")
    st.code("""
C001 - John Smith ($5,500)
C002 - Sarah Johnson ($12,300)
C003 - Mike Davis ($45,000)
""")

    st.markdown("---")

    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Powered by Claude AI | Phase 1.0")

# Main chat interface
st.title("🏦 CustomerBank AI Support Agent")
st.markdown("*Powered by Claude AI*")

# Display chat history
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        if message["role"] == "user":
            with st.chat_message("user", avatar="👤"):
                st.write(message["content"])
        else:
            with st.chat_message("assistant", avatar="🤖"):
                st.write(message["content"])

# Input area
st.markdown("---")

# Chat input
user_input = st.chat_input("Type your banking question here...", key="chat_input")

if user_input:
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message immediately
    with st.chat_message("user", avatar="👤"):
        st.write(user_input)

    # Get response from Claude
    try:
        with st.spinner("🤔 Thinking..."):
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                system=BANKING_SYSTEM_PROMPT,
                messages=st.session_state.messages
            )

        assistant_message = response.content[0].text

        # Add assistant response to history
        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_message
        })

        # Display assistant message
        with st.chat_message("assistant", avatar="🤖"):
            st.write(assistant_message)

    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        st.info("💡 Make sure ANTHROPIC_API_KEY is set in your .env file")

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("📚 [README](README.md)")
with col2:
    st.caption("🏗️ [Architecture](CLAUDE.md)")
with col3:
    st.caption("🧪 [Test](test_agent.py)")
