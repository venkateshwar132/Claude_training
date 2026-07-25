# app.py
# Banking customer support chatbot — professional UI with auth gate.
# To run: streamlit run app.py

import streamlit as st
from agent import get_banking_response, format_welcome_message
from users import verify_password

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Our Bank · Customer Support",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Design tokens & global CSS ────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── Root / globals ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.main .block-container {
    padding-top: 0 !important;
    padding-bottom: 2rem;
    max-width: 860px;
}

/* ── Hide default Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── App background ── */
.stApp { background: #f0f4f8; }

/* ═══════════════════════════════════
   LOGIN PAGE
═══════════════════════════════════ */
.login-page {
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: linear-gradient(145deg, #0f2744 0%, #1a4a8a 60%, #1e6fbd 100%);
    padding: 2rem;
}
.login-logo {
    font-size: 3.5rem;
    margin-bottom: 0.25rem;
    text-align: center;
}
.login-brand {
    font-size: 2rem;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.5px;
    text-align: center;
    margin-bottom: 0.25rem;
}
.login-tagline {
    font-size: 0.95rem;
    color: #a8c8f0;
    text-align: center;
    margin-bottom: 2rem;
}
.login-card {
    background: #ffffff;
    border-radius: 16px;
    padding: 2.5rem 2.5rem 2rem;
    width: 100%;
    max-width: 420px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}
.login-card-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #0f2744;
    margin-bottom: 0.25rem;
}
.login-card-sub {
    font-size: 0.85rem;
    color: #64748b;
    margin-bottom: 1.5rem;
}
.login-footer {
    margin-top: 1.5rem;
    font-size: 0.78rem;
    color: #94a3b8;
    text-align: center;
}

/* ═══════════════════════════════════
   SIDEBAR
═══════════════════════════════════ */
[data-testid="stSidebar"] {
    background: #0f2744 !important;
}
[data-testid="stSidebar"] * { color: #e2eaf4 !important; }
[data-testid="stSidebar"] .sidebar-brand {
    font-size: 1.4rem;
    font-weight: 700;
    color: #ffffff !important;
    letter-spacing: -0.3px;
}
[data-testid="stSidebar"] .sidebar-user {
    background: rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    font-size: 0.9rem;
    font-weight: 500;
}
[data-testid="stSidebar"] .sidebar-section-title {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: #7aa3d0 !important;
    margin: 1.25rem 0 0.5rem;
}
[data-testid="stSidebar"] .topic-pill {
    background: rgba(255,255,255,0.07);
    border-radius: 8px;
    padding: 0.5rem 0.75rem;
    margin-bottom: 0.35rem;
    font-size: 0.85rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.12) !important;
    margin: 1rem 0;
}
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.09) !important;
    color: #e2eaf4 !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 8px !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    height: 2.4rem !important;
    transition: background 0.2s;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255,255,255,0.18) !important;
}
.logout-btn > button {
    background: rgba(239,68,68,0.18) !important;
    border-color: rgba(239,68,68,0.35) !important;
    color: #fca5a5 !important;
}

/* ═══════════════════════════════════
   CHAT PAGE — TOP BAR
═══════════════════════════════════ */
.topbar {
    background: linear-gradient(90deg, #0f2744 0%, #1a4a8a 100%);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 1.25rem;
    box-shadow: 0 4px 16px rgba(15,39,68,0.2);
}
.topbar-left { display: flex; align-items: center; gap: 0.75rem; }
.topbar-icon { font-size: 2rem; }
.topbar-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #ffffff;
    line-height: 1.2;
}
.topbar-sub { font-size: 0.8rem; color: #93c5fd; }
.status-badge {
    background: rgba(34,197,94,0.2);
    border: 1px solid rgba(34,197,94,0.4);
    color: #86efac;
    border-radius: 20px;
    padding: 0.3rem 0.75rem;
    font-size: 0.78rem;
    font-weight: 600;
    display: flex;
    align-items: center;
    gap: 0.35rem;
}

/* ═══════════════════════════════════
   QUICK-ACTION CHIPS
═══════════════════════════════════ */
.chips-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 1rem;
}
.chip {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 20px;
    padding: 0.35rem 0.85rem;
    font-size: 0.8rem;
    font-weight: 500;
    color: #1a4a8a;
    cursor: pointer;
    transition: all 0.15s;
    white-space: nowrap;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}
.chip:hover {
    background: #1a4a8a;
    color: #ffffff;
    border-color: #1a4a8a;
}

/* ═══════════════════════════════════
   CHAT BUBBLES
═══════════════════════════════════ */
[data-testid="stChatMessage"] {
    background: transparent !important;
    padding: 0.25rem 0 !important;
}
/* User bubble */
[data-testid="stChatMessage"][data-testid*="user"],
.stChatMessage:has([data-testid="stChatMessageContent"]) {
    border-radius: 12px;
}

/* ═══════════════════════════════════
   CHAT INPUT
═══════════════════════════════════ */
[data-testid="stChatInput"] {
    border-radius: 12px !important;
    border: 1.5px solid #cbd5e1 !important;
    background: #ffffff !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #1a4a8a !important;
    box-shadow: 0 0 0 3px rgba(26,74,138,0.12) !important;
}

/* ═══════════════════════════════════
   INFO / METRIC CARDS
═══════════════════════════════════ */
.info-card {
    background: #ffffff;
    border-radius: 12px;
    padding: 1rem 1.25rem;
    border-left: 4px solid #1a4a8a;
    margin-bottom: 0.75rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.info-card-title {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    color: #64748b;
    margin-bottom: 0.25rem;
}
.info-card-value { font-size: 0.9rem; font-weight: 600; color: #0f2744; }

/* ═══════════════════════════════════
   DIVIDER / FOOTER
═══════════════════════════════════ */
.chat-footer {
    text-align: center;
    font-size: 0.75rem;
    color: #94a3b8;
    padding: 0.75rem 0 0;
    border-top: 1px solid #e2e8f0;
    margin-top: 0.5rem;
}

/* ═══════════════════════════════════
   FORM INPUTS
═══════════════════════════════════ */
.stTextInput > div > div > input {
    border-radius: 8px !important;
    border: 1.5px solid #cbd5e1 !important;
    font-size: 0.9rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: #1a4a8a !important;
    box-shadow: 0 0 0 3px rgba(26,74,138,0.1) !important;
}
.stFormSubmitButton > button {
    background: linear-gradient(135deg, #1a4a8a, #1e6fbd) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    height: 2.8rem !important;
    letter-spacing: 0.3px !important;
    box-shadow: 0 4px 12px rgba(26,74,138,0.3) !important;
    transition: opacity 0.2s !important;
}
.stFormSubmitButton > button:hover { opacity: 0.9 !important; }
</style>
""", unsafe_allow_html=True)

# ── Session-state keys ────────────────────────────────────────────────────────
# authenticated, username, messages, chat_history, initialized

# ── Auth helpers ──────────────────────────────────────────────────────────────

def do_login(username: str, password: str) -> bool:
    if verify_password(username, password):
        st.session_state.authenticated = True
        st.session_state.username = username.strip().lower()
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.session_state.initialized = False
        return True
    return False


def do_logout():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


# ══════════════════════════════════════════════════════════════════════════════
# LOGIN PAGE
# ══════════════════════════════════════════════════════════════════════════════

def show_login():
    # Centre the form using columns
    _, col, _ = st.columns([1, 1.6, 1])
    with col:
        st.markdown('<div class="login-logo">🏦</div>', unsafe_allow_html=True)
        st.markdown('<div class="login-brand">Our Bank</div>', unsafe_allow_html=True)
        st.markdown('<div class="login-tagline">Customer Support Portal</div>', unsafe_allow_html=True)

        st.markdown('<div class="login-card">', unsafe_allow_html=True)
        st.markdown('<div class="login-card-title">Welcome back</div>', unsafe_allow_html=True)
        st.markdown('<div class="login-card-sub">Sign in to access AI-powered support</div>', unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Sign In →", use_container_width=True)

        if submitted:
            if not username or not password:
                st.error("Please enter both username and password.")
            elif do_login(username, password):
                st.rerun()
            else:
                st.error("Invalid username or password. Please try again.")

        st.markdown('<div class="login-footer">🔒 Secured by 256-bit encryption</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Demo credentials
    _, col2, _ = st.columns([1, 1.6, 1])
    with col2:
        with st.expander("Demo credentials"):
            st.markdown("""
| Username | Password |
|----------|----------|
| `alice` | `password123` |
| `bob` | `securepass` |
| `demo` | `demo1234` |
""")


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════

def render_sidebar():
    with st.sidebar:
        # Brand
        st.markdown('<div class="sidebar-brand">🏦 Our Bank</div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="sidebar-user">👤 &nbsp; <span style="font-weight:600">'
            f'{st.session_state.username.title()}</span></div>',
            unsafe_allow_html=True,
        )
        st.markdown("<hr>", unsafe_allow_html=True)

        # Quick topics
        st.markdown('<div class="sidebar-section-title">Quick Topics</div>', unsafe_allow_html=True)
        topics = [
            ("💰", "Account Balance"),
            ("🏦", "Branch Timings"),
            ("🏧", "ATM Locator"),
            ("💳", "Credit Card Bill"),
            ("🏠", "Loan Products"),
            ("📝", "File Complaint"),
            ("💸", "Fund Transfer"),
            ("📄", "KYC / Documents"),
        ]
        for icon, label in topics:
            st.markdown(
                f'<div class="topic-pill">{icon}&nbsp; {label}</div>',
                unsafe_allow_html=True,
            )

        st.markdown("<hr>", unsafe_allow_html=True)

        # Contact cards
        st.markdown('<div class="sidebar-section-title">Contact</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="info-card" style="border-left-color:#3b82f6">'
            '<div class="info-card-title">Customer Care</div>'
            '<div class="info-card-value">📞 1800-XXX-XXXX</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="info-card" style="border-left-color:#8b5cf6">'
            '<div class="info-card-title">Credit Cards</div>'
            '<div class="info-card-value">📞 1800-YYY-YYYY</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="info-card" style="border-left-color:#10b981">'
            '<div class="info-card-title">Email Support</div>'
            '<div class="info-card-value">✉️ support@ourbank.com</div>'
            '</div>',
            unsafe_allow_html=True,
        )

        st.markdown("<hr>", unsafe_allow_html=True)

        # Action buttons
        if st.button("🗑️  Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.chat_history = []
            st.session_state.initialized = False
            st.rerun()
        st.markdown('<div class="logout-btn">', unsafe_allow_html=True)
        if st.button("🚪  Logout", use_container_width=True):
            do_logout()
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<hr>", unsafe_allow_html=True)
        st.caption("⚠️ This assistant answers banking questions only.")


# ══════════════════════════════════════════════════════════════════════════════
# CHAT PAGE
# ══════════════════════════════════════════════════════════════════════════════

QUICK_PROMPTS = [
    "💰 Check balance",
    "🏦 Branch hours",
    "🏧 Find ATM",
    "💳 Card bill due",
    "🏠 Loan rates",
    "📝 File complaint",
]


def show_chat():
    render_sidebar()

    # ── Top bar ──
    st.markdown(f"""
    <div class="topbar">
        <div class="topbar-left">
            <span class="topbar-icon">🏦</span>
            <div>
                <div class="topbar-title">Our Bank Support</div>
                <div class="topbar-sub">AI-Powered Customer Assistance</div>
            </div>
        </div>
        <div class="status-badge">● Online</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Quick-action chips (rendered as static labels; user can copy to input) ──
    st.markdown('<div class="chips-row">' +
        "".join(f'<span class="chip">{p}</span>' for p in QUICK_PROMPTS) +
        '</div>', unsafe_allow_html=True)

    # Chat history divider
    st.markdown("---")

    # ── Initialise state ──
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if not st.session_state.get("initialized"):
        st.session_state.initialized = True
        st.session_state.messages.append({
            "role": "assistant",
            "content": format_welcome_message(),
        })

    # ── Render messages ──
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"],
                             avatar="🏦" if msg["role"] == "assistant" else "👤"):
            st.markdown(msg["content"])

    # ── Input ──
    if user_input := st.chat_input("Type your banking question here..."):
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("assistant", avatar="🏦"):
            with st.spinner(""):
                try:
                    response = get_banking_response(
                        user_message=user_input,
                        chat_history=st.session_state.chat_history,
                    )
                    st.markdown(response)
                    st.session_state.chat_history.append({"role": "user",      "content": user_input})
                    st.session_state.chat_history.append({"role": "assistant", "content": response})
                    st.session_state.messages.append(    {"role": "assistant", "content": response})
                except Exception as e:
                    err = f"⚠️ Something went wrong. Please try again or call **1800-XXX-XXXX**.\n\n`{e}`"
                    st.error(err)
                    st.session_state.messages.append({"role": "assistant", "content": err})

    # ── Footer ──
    st.markdown(
        '<div class="chat-footer">'
        '🔒 Secure & Confidential &nbsp;|&nbsp; Our Bank © 2024 &nbsp;|&nbsp; '
        'General information only — not financial advice'
        '</div>',
        unsafe_allow_html=True,
    )


# ── Route ─────────────────────────────────────────────────────────────────────
if not st.session_state.get("authenticated"):
    show_login()
else:
    show_chat()
