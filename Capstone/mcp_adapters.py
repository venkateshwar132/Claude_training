"""
MCP Adapters: Bridge between banking_agent domain and MCP protocol.
Converts domain dataclasses to Pydantic models for JSON serialization.
"""

from typing import List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from banking_agent import Alert, CustomerAccount


# Pydantic models for MCP compatibility
class AlertModel(BaseModel):
    """MCP-compatible Alert model."""
    category: str = Field(description="Alert severity: Urgent, Warning, or Info")
    message: str = Field(description="Alert message")
    amount: float = Field(default=0.0, description="Amount involved (optional)")
    days_until: int = Field(default=0, description="Days until event (optional)")

    class Config:
        json_schema_extra = {
            "example": {
                "category": "Urgent",
                "message": "🚨 Critical low balance: ₹12,000",
                "amount": 12000.0,
                "days_until": 0
            }
        }


class CustomerModel(BaseModel):
    """MCP-compatible Customer model."""
    customer_id: str = Field(description="Unique customer identifier")
    name: str = Field(description="Customer name")
    account_balance: float = Field(description="Current account balance in ₹")
    salary_credit_date: int = Field(description="Day of month salary is credited (1-31)")
    emi_due_date: int = Field(description="Day of month EMI is due (1-31)")
    cc_due_date: int = Field(description="Day of month credit card bill is due (1-31)")
    monthly_emi: float = Field(description="Monthly EMI amount in ₹")
    credit_card_limit: float = Field(description="Credit card limit in ₹")
    credit_card_used: float = Field(description="Credit card amount used in ₹")
    recent_transactions: List[Dict[str, Any]] = Field(description="List of recent transactions")

    class Config:
        json_schema_extra = {
            "example": {
                "customer_id": "CUST001",
                "name": "Raj Kumar",
                "account_balance": 25000.0,
                "salary_credit_date": 1,
                "emi_due_date": 10,
                "cc_due_date": 15,
                "monthly_emi": 5000.0,
                "credit_card_limit": 100000.0,
                "credit_card_used": 78000.0,
                "recent_transactions": [
                    {"date": "2024-12-20", "type": "debit", "amount": 1500, "description": "Restaurant"}
                ]
            }
        }


class AlertStatsModel(BaseModel):
    """MCP-compatible alert statistics model."""
    total: int = Field(description="Total number of alerts")
    urgent: int = Field(description="Count of urgent alerts")
    warning: int = Field(description="Count of warning alerts")
    info: int = Field(description="Count of info alerts")

    class Config:
        json_schema_extra = {
            "example": {
                "total": 6,
                "urgent": 2,
                "warning": 3,
                "info": 1
            }
        }


class AlertRuleModel(BaseModel):
    """MCP-compatible alert rule model."""
    rule_id: int = Field(description="Rule number (1-7)")
    name: str = Field(description="Rule name")
    trigger: str = Field(description="Trigger condition")
    urgent_threshold: str = Field(description="Urgent alert threshold")
    warning_threshold: str = Field(description="Warning alert threshold")
    impact: str = Field(description="Business impact")

    class Config:
        json_schema_extra = {
            "example": {
                "rule_id": 1,
                "name": "Low Balance Monitoring",
                "trigger": "Balance < threshold",
                "urgent_threshold": "< ₹10,000",
                "warning_threshold": "< ₹20,000",
                "impact": "Prevents overdrafts, reduces penalties"
            }
        }


class SystemStatusModel(BaseModel):
    """MCP-compatible system status model."""
    agents_total: int = Field(description="Total agents configured")
    agents_active: int = Field(description="Currently active agents")
    skills_total: int = Field(description="Total custom skills")
    skills_ready: int = Field(description="Ready MVP skills")
    hooks_total: int = Field(description="Total git hooks")
    integration_tests: int = Field(description="Integration test count")
    release_status: str = Field(description="Release readiness status")
    timestamp: str = Field(description="Status check timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "agents_total": 11,
                "agents_active": 3,
                "skills_total": 10,
                "skills_ready": 5,
                "hooks_total": 6,
                "integration_tests": 45,
                "release_status": "✅ APPROVED FOR DEPLOYMENT",
                "timestamp": "2026-07-25T12:00:00Z"
            }
        }


class MetricsModel(BaseModel):
    """MCP-compatible performance metrics model."""
    alert_generation_ms: float = Field(description="Alert generation latency in milliseconds")
    alert_generation_target_ms: float = Field(description="Performance target in ms")
    alert_generation_status: str = Field(description="PASS/FAIL status")
    page_load_ms: float = Field(description="Dashboard page load time in ms")
    page_load_target_ms: float = Field(description="Performance target in ms")
    page_load_status: str = Field(description="PASS/FAIL status")
    data_validation_pct: float = Field(description="Data validation success percentage")
    data_validation_target_pct: float = Field(description="Validation target percentage")
    data_validation_status: str = Field(description="PASS/FAIL status")
    timestamp: str = Field(description="Metrics timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "alert_generation_ms": 245,
                "alert_generation_target_ms": 500,
                "alert_generation_status": "✅ PASS",
                "page_load_ms": 1200,
                "page_load_target_ms": 2000,
                "page_load_status": "✅ PASS",
                "data_validation_pct": 100.0,
                "data_validation_target_pct": 100.0,
                "data_validation_status": "✅ PASS",
                "timestamp": "2026-07-25T12:00:00Z"
            }
        }


# Conversion functions
def alert_to_model(alert: Alert) -> AlertModel:
    """Convert banking_agent Alert to MCP AlertModel."""
    return AlertModel(
        category=alert.category,
        message=alert.message,
        amount=alert.amount,
        days_until=alert.days_until
    )


def customer_to_model(customer: CustomerAccount) -> CustomerModel:
    """Convert banking_agent CustomerAccount to MCP CustomerModel."""
    return CustomerModel(
        customer_id=customer.customer_id,
        name=customer.name,
        account_balance=customer.account_balance,
        salary_credit_date=customer.salary_credit_date,
        emi_due_date=customer.emi_due_date,
        cc_due_date=customer.cc_due_date,
        monthly_emi=customer.monthly_emi,
        credit_card_limit=customer.credit_card_limit,
        credit_card_used=customer.credit_card_used,
        recent_transactions=customer.recent_transactions
    )


def get_alert_rules() -> List[AlertRuleModel]:
    """Get all 7 alert rules as MCP models."""
    return [
        AlertRuleModel(
            rule_id=1,
            name="Low Balance Monitoring",
            trigger="Balance threshold exceeded",
            urgent_threshold="< ₹10,000",
            warning_threshold="< ₹20,000",
            impact="Prevents overdrafts, reduces penalties"
        ),
        AlertRuleModel(
            rule_id=2,
            name="EMI Payment Reminder",
            trigger="EMI due date -5 to 0 days",
            urgent_threshold="EMI due today",
            warning_threshold="EMI due in 1-5 days",
            impact="Reduces missed EMI payments by 60%"
        ),
        AlertRuleModel(
            rule_id=3,
            name="Credit Card Bill Reminder",
            trigger="CC due date -7 to 0 days",
            urgent_threshold="Payment due today",
            warning_threshold="Payment due in 1-7 days",
            impact="Reduces late CC payments"
        ),
        AlertRuleModel(
            rule_id=4,
            name="High Credit Card Utilization",
            trigger="CC usage percentage threshold",
            urgent_threshold="> 85% of limit",
            warning_threshold="> 75% of limit",
            impact="Reduces debt accumulation, improves credit scores"
        ),
        AlertRuleModel(
            rule_id=5,
            name="High Spending Alert",
            trigger="Recent spending > 50% of monthly EMI",
            urgent_threshold="N/A",
            warning_threshold="> 50% of EMI",
            impact="Improves financial awareness & discipline"
        ),
        AlertRuleModel(
            rule_id=6,
            name="Salary Credit Notification",
            trigger="Salary expected date -2 days",
            urgent_threshold="N/A",
            warning_threshold="Within 2 days",
            impact="Improves customer engagement, positive reinforcement"
        ),
        AlertRuleModel(
            rule_id=7,
            name="Insufficient Funds Warning",
            trigger="Balance < 1.5× monthly EMI",
            urgent_threshold="Balance critical",
            warning_threshold="Balance < 1.5× EMI",
            impact="Prevents cascading defaults"
        ),
    ]
