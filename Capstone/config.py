"""
Configuration file for Smart Banking Notification AI Agent.
Centralize all alert thresholds and constants here for easy customization.
"""

# ALERT THRESHOLDS
# Modify these values to change alert behavior

# Low Balance Thresholds (in Rupees)
LOW_BALANCE_WARNING_THRESHOLD = 20000  # Show warning if balance below this
LOW_BALANCE_CRITICAL_THRESHOLD = 10000  # Show urgent if balance below this

# EMI Reminder Threshold (in days)
EMI_REMINDER_DAYS = 5  # Alert if EMI due within X days

# Credit Card Bill Reminder Threshold (in days)
CC_REMINDER_DAYS = 7  # Alert if CC bill due within X days

# Credit Card Utilization Thresholds (as percentage)
CC_UTILIZATION_WARNING = 75  # Show warning if usage above this %
CC_UTILIZATION_CRITICAL = 85  # Show urgent if usage above this %

# High Spending Threshold
# Alert if recent spending exceeds this % of monthly EMI
HIGH_SPENDING_PERCENTAGE = 50

# Salary Alert Threshold (in days)
# Show positive alert if salary due within X days
SALARY_ALERT_DAYS = 2

# Insufficient Funds Multiplier
# Alert if balance is less than EMI * this multiplier
EMI_MULTIPLIER = 1.5

# DISPLAY SETTINGS
# Customize alert appearance

# Alert Category Colors (used in dashboard)
ALERT_COLORS = {
    "Urgent": "#ffebee",  # Light red background
    "Warning": "#fff3e0",  # Light orange background
    "Info": "#e3f2fd"  # Light blue background
}

# Alert Icons
ALERT_ICONS = {
    "Urgent": "🔴",
    "Warning": "🟠",
    "Info": "🔵"
}

# Alert Messages (templates - can be customized)
ALERT_MESSAGES = {
    "low_balance_critical": "🚨 Critical low balance: ₹{amount:,.0f}. Please ensure sufficient funds.",
    "low_balance_warning": "⚠️ Low account balance: ₹{amount:,.0f}",
    "emi_due_today": "🚨 EMI payment due TODAY! Amount: ₹{amount:,.0f}",
    "emi_due_soon": "⏰ EMI due in {days} day(s). Amount: ₹{amount:,.0f}",
    "cc_due_today": "🚨 Credit card payment due TODAY! Amount: ₹{amount:,.0f}",
    "cc_due_soon": "⏰ Credit card bill due in {days} day(s). Outstanding: ₹{amount:,.0f}",
    "cc_usage_critical": "🚨 Very high credit card usage: {percentage:.1f}% of limit",
    "cc_usage_warning": "⚠️ High credit card usage: {percentage:.1f}% of limit",
    "high_spending": "ℹ️ High spending detected: ₹{amount:,.0f} in recent transactions",
    "salary_alert": "✅ Salary expected in {days} day(s)",
    "insufficient_funds": "⚠️ Heads up: Balance may not cover EMI. Required: ₹{required:,.0f}, Available: ₹{available:,.0f}",
}

# STREAMLIT DASHBOARD SETTINGS
STREAMLIT_CONFIG = {
    "page_title": "Smart Banking Alerts",
    "page_icon": "🏦",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

# Sample data configuration
SAMPLE_CUSTOMERS_COUNT = 3  # Number of sample customers to generate

# Transaction display settings
RECENT_TRANSACTIONS_COUNT = 4  # Number of recent transactions to show


# Helper function to get all thresholds
def get_thresholds():
    """Return all alert thresholds as a dictionary."""
    return {
        "low_balance_warning": LOW_BALANCE_WARNING_THRESHOLD,
        "low_balance_critical": LOW_BALANCE_CRITICAL_THRESHOLD,
        "emi_reminder_days": EMI_REMINDER_DAYS,
        "cc_reminder_days": CC_REMINDER_DAYS,
        "cc_utilization_warning": CC_UTILIZATION_WARNING,
        "cc_utilization_critical": CC_UTILIZATION_CRITICAL,
        "high_spending_percentage": HIGH_SPENDING_PERCENTAGE,
        "salary_alert_days": SALARY_ALERT_DAYS,
        "emi_multiplier": EMI_MULTIPLIER,
    }


# Example usage:
# from config import LOW_BALANCE_WARNING_THRESHOLD
# if customer.account_balance < LOW_BALANCE_WARNING_THRESHOLD:
#     # Generate alert
#     pass
