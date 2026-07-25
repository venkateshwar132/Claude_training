"""
Smart Banking Notification AI Agent
This module generates useful banking alerts for customers based on their financial data.
"""

from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import List
import random


# Data class to represent an alert
@dataclass
class Alert:
    """Represents a single banking alert with category and message."""
    category: str  # Info, Warning, or Urgent
    message: str
    amount: float = 0.0
    days_until: int = 0


# Data class for customer financial information
@dataclass
class CustomerAccount:
    """Stores customer account and transaction information."""
    customer_id: str
    name: str
    account_balance: float
    salary_credit_date: int  # Day of month
    emi_due_date: int  # Day of month
    cc_due_date: int  # Day of month
    monthly_emi: float
    credit_card_limit: float
    credit_card_used: float
    recent_transactions: List[dict]


def generate_sample_customers() -> List[CustomerAccount]:
    """
    Generate sample customer data for demonstration.

    Returns:
        List of CustomerAccount objects with realistic banking data.
    """
    customers = [
        CustomerAccount(
            customer_id="CUST001",
            name="Raj Kumar",
            account_balance=25000,
            salary_credit_date=1,
            emi_due_date=10,
            cc_due_date=15,
            monthly_emi=5000,
            credit_card_limit=100000,
            credit_card_used=78000,
            recent_transactions=[
                {"date": "2024-12-20", "type": "debit", "amount": 1500, "description": "Restaurant"},
                {"date": "2024-12-19", "type": "debit", "amount": 3200, "description": "Shopping"},
                {"date": "2024-12-18", "type": "credit", "amount": 45000, "description": "Salary"},
                {"date": "2024-12-17", "type": "debit", "amount": 2000, "description": "Movie tickets"},
            ]
        ),
        CustomerAccount(
            customer_id="CUST002",
            name="Priya Singh",
            account_balance=75000,
            salary_credit_date=5,
            emi_due_date=20,
            cc_due_date=25,
            monthly_emi=8000,
            credit_card_limit=150000,
            credit_card_used=45000,
            recent_transactions=[
                {"date": "2024-12-20", "type": "debit", "amount": 500, "description": "Groceries"},
                {"date": "2024-12-19", "type": "debit", "amount": 1200, "description": "Gas"},
                {"date": "2024-12-18", "type": "credit", "amount": 60000, "description": "Salary"},
            ]
        ),
        CustomerAccount(
            customer_id="CUST003",
            name="Amit Patel",
            account_balance=12000,
            salary_credit_date=8,
            emi_due_date=25,
            cc_due_date=20,
            monthly_emi=3500,
            credit_card_limit=80000,
            credit_card_used=72000,
            recent_transactions=[
                {"date": "2024-12-20", "type": "debit", "amount": 2500, "description": "Medical"},
                {"date": "2024-12-19", "type": "debit", "amount": 800, "description": "Travel"},
                {"date": "2024-12-18", "type": "credit", "amount": 50000, "description": "Salary"},
                {"date": "2024-12-17", "type": "debit", "amount": 1200, "description": "Utilities"},
            ]
        ),
    ]
    return customers


def get_days_until_date(target_day: int) -> int:
    """
    Calculate days remaining until the target day of the current month.
    If target day has passed, calculate until next month.

    Args:
        target_day: Day of month (1-31)

    Returns:
        Number of days until the target date
    """
    today = datetime.now()

    # Create date for target day in current month
    try:
        target_date = datetime(today.year, today.month, target_day)
    except ValueError:
        # Handle invalid dates (e.g., Feb 30)
        return 30

    # If target date has passed, use next month
    if target_date < today:
        if today.month == 12:
            target_date = datetime(today.year + 1, 1, target_day)
        else:
            target_date = datetime(today.year, today.month + 1, target_day)

    days_diff = (target_date - today).days
    return max(0, days_diff)


def generate_alerts(customer: CustomerAccount) -> List[Alert]:
    """
    Generate banking alerts based on customer's financial data.
    Implements rule-based logic to create relevant alerts.

    Args:
        customer: CustomerAccount object with financial information

    Returns:
        List of Alert objects categorized by severity
    """
    alerts = []

    # RULE 1: Low balance alert
    # Alert if balance is less than 20,000
    if customer.account_balance < 20000:
        if customer.account_balance < 10000:
            # Critical low balance
            alerts.append(Alert(
                category="Urgent",
                message=f"🚨 Critical low balance: ₹{customer.account_balance:,.0f}. "
                       f"Please ensure sufficient funds.",
                amount=customer.account_balance
            ))
        else:
            # Warning level low balance
            alerts.append(Alert(
                category="Warning",
                message=f"⚠️ Low account balance: ₹{customer.account_balance:,.0f}",
                amount=customer.account_balance
            ))

    # RULE 2: EMI reminder
    # Alert 5 days before EMI due date
    days_to_emi = get_days_until_date(customer.emi_due_date)
    if 0 <= days_to_emi <= 5:
        if days_to_emi == 0:
            alerts.append(Alert(
                category="Urgent",
                message=f"🚨 EMI payment due TODAY! Amount: ₹{customer.monthly_emi:,.0f}",
                amount=customer.monthly_emi,
                days_until=days_to_emi
            ))
        else:
            alerts.append(Alert(
                category="Warning",
                message=f"⏰ EMI due in {days_to_emi} day(s). Amount: ₹{customer.monthly_emi:,.0f}",
                amount=customer.monthly_emi,
                days_until=days_to_emi
            ))

    # RULE 3: Credit card bill reminder
    # Alert 7 days before credit card due date
    days_to_cc_due = get_days_until_date(customer.cc_due_date)
    if 0 <= days_to_cc_due <= 7:
        if days_to_cc_due == 0:
            alerts.append(Alert(
                category="Urgent",
                message=f"🚨 Credit card payment due TODAY! Amount: ₹{customer.credit_card_used:,.0f}",
                amount=customer.credit_card_used,
                days_until=days_to_cc_due
            ))
        else:
            alerts.append(Alert(
                category="Warning",
                message=f"⏰ Credit card bill due in {days_to_cc_due} day(s). "
                       f"Outstanding: ₹{customer.credit_card_used:,.0f}",
                amount=customer.credit_card_used,
                days_until=days_to_cc_due
            ))

    # RULE 4: High credit card utilization
    # Alert if credit card usage is more than 75%
    cc_utilization = (customer.credit_card_used / customer.credit_card_limit) * 100
    if cc_utilization > 85:
        alerts.append(Alert(
            category="Urgent",
            message=f"🚨 Very high credit card usage: {cc_utilization:.1f}% of limit",
            amount=customer.credit_card_used
        ))
    elif cc_utilization > 75:
        alerts.append(Alert(
            category="Warning",
            message=f"⚠️ High credit card usage: {cc_utilization:.1f}% of limit",
            amount=customer.credit_card_used
        ))

    # RULE 5: High spending alert
    # Alert if spending in last 3 transactions exceeds 50% of monthly emi
    total_recent_debit = sum(t["amount"] for t in customer.recent_transactions
                            if t["type"] == "debit")
    if total_recent_debit > customer.monthly_emi * 0.5:
        alerts.append(Alert(
            category="Info",
            message=f"ℹ️ High spending detected: ₹{total_recent_debit:,.0f} in recent transactions",
            amount=total_recent_debit
        ))

    # RULE 6: Salary credit reminder
    # Positive alert when salary is due soon
    days_to_salary = get_days_until_date(customer.salary_credit_date)
    if 0 <= days_to_salary <= 2:
        alerts.append(Alert(
            category="Info",
            message=f"✅ Salary expected in {days_to_salary} day(s)",
            days_until=days_to_salary
        ))

    # RULE 7: Sufficient funds for upcoming obligations
    # Check if balance is enough for EMI
    if customer.account_balance < customer.monthly_emi * 1.5:
        alerts.append(Alert(
            category="Warning",
            message=f"⚠️ Heads up: Balance may not cover EMI. "
                   f"Required: ₹{customer.monthly_emi:,.0f}, Available: ₹{customer.account_balance:,.0f}",
            amount=customer.monthly_emi
        ))

    return alerts


def get_alert_summary_stats(alerts: List[Alert]) -> dict:
    """
    Calculate summary statistics for alerts.

    Args:
        alerts: List of Alert objects

    Returns:
        Dictionary containing alert counts by category
    """
    summary = {
        "total": len(alerts),
        "urgent": sum(1 for a in alerts if a.category == "Urgent"),
        "warning": sum(1 for a in alerts if a.category == "Warning"),
        "info": sum(1 for a in alerts if a.category == "Info")
    }
    return summary
