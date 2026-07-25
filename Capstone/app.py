"""
Streamlit Dashboard for Smart Banking Notification AI Agent
Displays banking alerts and financial information in an interactive dashboard.
"""

import streamlit as st
from datetime import datetime
from banking_agent import (
    generate_sample_customers,
    generate_alerts,
    get_alert_summary_stats,
    get_days_until_date
)


# Configure Streamlit page settings
st.set_page_config(
    page_title="Smart Banking Alerts",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS for better styling
st.markdown("""
    <style>
    .metric-box {
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .urgent-alert {
        background-color: #ffebee;
        border-left: 4px solid #d32f2f;
    }
    .warning-alert {
        background-color: #fff3e0;
        border-left: 4px solid #f57c00;
    }
    .info-alert {
        background-color: #e3f2fd;
        border-left: 4px solid #1976d2;
    }
    </style>
    """, unsafe_allow_html=True)

# Page title
st.title("🏦 Smart Banking Notification AI Agent")
st.markdown("---")

# Initialize session state to store selected customer
if "selected_customer_idx" not in st.session_state:
    st.session_state.selected_customer_idx = 0


def color_category(category: str) -> str:
    """Return color badge HTML for alert category."""
    colors = {
        "Urgent": "🔴",
        "Warning": "🟠",
        "Info": "🔵"
    }
    return colors.get(category, "")


def display_alert_card(alert, idx: int):
    """Display a single alert as a formatted card."""
    # Determine alert styling based on category
    if alert.category == "Urgent":
        css_class = "urgent-alert"
    elif alert.category == "Warning":
        css_class = "warning-alert"
    else:
        css_class = "info-alert"

    # Create alert card with HTML
    alert_html = f"""
    <div class="metric-box {css_class}">
        <div style="font-size: 16px; font-weight: bold; margin-bottom: 8px;">
            {color_category(alert.category)} {alert.category}
        </div>
        <div style="font-size: 14px; margin-bottom: 8px;">
            {alert.message}
        </div>
    </div>
    """
    st.markdown(alert_html, unsafe_allow_html=True)


# Sidebar for customer selection
st.sidebar.header("👤 Select Customer")

# Load sample customers
customers = generate_sample_customers()
customer_names = [f"{c.name} ({c.customer_id})" for c in customers]

# Customer selector dropdown
selected_customer = st.sidebar.selectbox(
    "Choose a customer:",
    range(len(customers)),
    format_func=lambda x: customer_names[x]
)
st.session_state.selected_customer_idx = selected_customer

# Get selected customer and generate alerts
current_customer = customers[selected_customer]
alerts = generate_alerts(current_customer)
alert_summary = get_alert_summary_stats(alerts)

# Sort alerts by category priority (Urgent → Warning → Info)
category_priority = {"Urgent": 0, "Warning": 1, "Info": 2}
alerts_sorted = sorted(alerts, key=lambda x: category_priority.get(x.category, 3))

# Main content area
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "🚨 Urgent Alerts",
        alert_summary["urgent"],
        delta=None if alert_summary["urgent"] == 0 else "Action needed"
    )

with col2:
    st.metric(
        "⚠️ Warnings",
        alert_summary["warning"]
    )

with col3:
    st.metric(
        "ℹ️ Info",
        alert_summary["info"]
    )

st.markdown("---")

# Customer Information Section
st.header("💰 Account Information")

# Create three columns for account details
info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.metric(
        "Account Balance",
        f"₹{current_customer.account_balance:,.0f}"
    )

with info_col2:
    st.metric(
        "EMI Amount",
        f"₹{current_customer.monthly_emi:,.0f}"
    )

with info_col3:
    st.metric(
        "Credit Limit Used",
        f"{(current_customer.credit_card_used / current_customer.credit_card_limit) * 100:.1f}%"
    )

st.markdown("---")

# Alerts Section
st.header("🔔 Banking Alerts")

if len(alerts_sorted) == 0:
    st.success("✅ No alerts! Your finances look good.")
else:
    for idx, alert in enumerate(alerts_sorted, 1):
        display_alert_card(alert, idx)

st.markdown("---")

# Important Dates Section
st.header("📅 Important Dates")

dates_col1, dates_col2, dates_col3, dates_col4 = st.columns(4)

with dates_col1:
    salary_days = get_days_until_date(current_customer.salary_credit_date)
    st.metric(
        "Salary Due",
        f"{current_customer.salary_credit_date}th",
        delta=f"{salary_days} days"
    )

with dates_col2:
    emi_days = get_days_until_date(current_customer.emi_due_date)
    st.metric(
        "EMI Due",
        f"{current_customer.emi_due_date}th",
        delta=f"{emi_days} days"
    )

with dates_col3:
    cc_days = get_days_until_date(current_customer.cc_due_date)
    st.metric(
        "CC Payment Due",
        f"{current_customer.cc_due_date}th",
        delta=f"{cc_days} days"
    )

with dates_col4:
    current_date = datetime.now()
    st.metric(
        "Today",
        current_date.strftime("%d-%m-%Y"),
        delta=current_date.strftime("%A")
    )

st.markdown("---")

# Recent Transactions Section
st.header("📊 Recent Transactions")

# Display transactions as a simple table
st.write("| Date | Type | Description | Amount |")
st.write("|------|------|-------------|--------|")
for txn in current_customer.recent_transactions:
    txn_type = txn["type"].capitalize()
    amount = f"₹{txn['amount']:,.0f}"
    st.write(f"| {txn['date']} | {txn_type} | {txn['description']} | {amount} |")

st.markdown("---")

# Credit Card Utilization Chart
st.header("📈 Credit Card Utilization")

cc_col1, cc_col2 = st.columns([2, 1])

with cc_col1:
    # Create a progress bar visualization
    utilization_pct = (current_customer.credit_card_used / current_customer.credit_card_limit) * 100

    # Create columns to show used vs available
    util_col1, util_col2 = st.columns([utilization_pct/100, (100-utilization_pct)/100])

    with util_col1:
        st.metric("", f"Used: ₹{current_customer.credit_card_used:,.0f}")
    with util_col2:
        st.metric("", f"Available: ₹{current_customer.credit_card_limit - current_customer.credit_card_used:,.0f}")

    # Show utilization percentage
    st.progress(min(utilization_pct / 100, 1.0))

with cc_col2:
    utilization_color = "🔴" if utilization_pct > 85 else "🟠" if utilization_pct > 75 else "🟢"
    st.metric(
        "Utilization",
        f"{utilization_pct:.1f}%",
        delta=utilization_color
    )

st.markdown("---")

# Footer with information
st.markdown("""
<div style='text-align: center; color: gray; margin-top: 20px;'>
    <p>Last updated: {} | Smart Banking Notification AI Agent</p>
</div>
""".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S")), unsafe_allow_html=True)
