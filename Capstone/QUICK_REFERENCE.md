# Quick Reference Guide

## 🚀 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# View alert in console
python3 example_alerts.py

# Run interactive dashboard
streamlit run app.py

# Test code syntax
python3 -m py_compile banking_agent.py app.py

# Run in debug mode
streamlit run app.py --logger.level=debug
```

## 📊 Alert Categories

| Category | Icon | Color | Meaning | Action |
|----------|------|-------|---------|--------|
| Urgent | 🔴 | Red | Act immediately | Do now |
| Warning | 🟠 | Orange | Needs attention | Do soon |
| Info | 🔵 | Blue | Good to know | For reference |

## 🎯 Alert Types

| Alert | Rule | Trigger |
|-------|------|---------|
| Critical Low Balance | Rule 1 | Balance < ₹10,000 |
| Low Balance | Rule 1 | Balance < ₹20,000 |
| EMI Due Soon | Rule 2 | EMI due in ≤5 days |
| CC Bill Due | Rule 3 | CC due in ≤7 days |
| High CC Usage | Rule 4 | Usage > 75% or 85% |
| High Spending | Rule 5 | Recent spending > 50% EMI |
| Salary Alert | Rule 6 | Salary due in ≤2 days |
| Insufficient Funds | Rule 7 | Balance < 1.5× EMI |

## 🔧 Modifying Alert Thresholds

All thresholds in `banking_agent.py`:

```python
# Line ~93: Low Balance
if customer.account_balance < 20000:

# Line ~108: EMI Due
if 0 <= days_to_emi <= 5:

# Line ~128: CC Due
if 0 <= days_to_cc_due <= 7:

# Line ~149: CC Utilization
if cc_utilization > 85:  # Critical
if cc_utilization > 75:  # Warning

# Line ~159: High Spending
if total_recent_debit > customer.monthly_emi * 0.5:

# Line ~169: Salary Alert
if 0 <= days_to_salary <= 2:

# Line ~183: Insufficient Funds
if customer.account_balance < customer.monthly_emi * 1.5:
```

## 📝 Data Classes Quick Reference

### Alert
```python
Alert(
    category="Info|Warning|Urgent",
    message="Alert message text",
    amount=0.0,
    days_until=0
)
```

### CustomerAccount
```python
CustomerAccount(
    customer_id="CUST001",
    name="Name",
    account_balance=25000,
    salary_credit_date=1,      # Day of month (1-31)
    emi_due_date=10,           # Day of month (1-31)
    cc_due_date=15,            # Day of month (1-31)
    monthly_emi=5000,
    credit_card_limit=100000,
    credit_card_used=78000,
    recent_transactions=[
        {"date": "2024-12-20", "type": "debit", "amount": 1500, "description": "Restaurant"},
        {"date": "2024-12-19", "type": "credit", "amount": 45000, "description": "Salary"},
    ]
)
```

## 🔄 Common Operations

### Generate Alerts for a Customer
```python
from banking_agent import generate_sample_customers, generate_alerts

customers = generate_sample_customers()
customer = customers[0]  # First customer
alerts = generate_alerts(customer)
```

### Get Alert Summary
```python
from banking_agent import get_alert_summary_stats

summary = get_alert_summary_stats(alerts)
print(f"Total: {summary['total']}")
print(f"Urgent: {summary['urgent']}")
print(f"Warnings: {summary['warning']}")
print(f"Info: {summary['info']}")
```

### Calculate Days Until Date
```python
from banking_agent import get_days_until_date

days = get_days_until_date(10)  # Days til 10th of month
```

## 📂 File Structure

```
Capstone/
├── banking_agent.py        # Core logic & alert rules
├── app.py                  # Streamlit dashboard
├── config.py               # Configuration & thresholds
├── example_alerts.py       # Console demo
├── requirements.txt        # Dependencies
├── README.md               # Full documentation
├── BEGINNER_GUIDE.md       # Learning guide
└── QUICK_REFERENCE.md      # This file
```

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| ModuleNotFoundError | Run `pip install -r requirements.txt` |
| No alerts showing | Check thresholds match your test data |
| Wrong dates | Verify system date/time |
| Dashboard unresponsive | Restart with `Ctrl+C` then `streamlit run app.py` |
| Code won't run | Check Python version: `python3 --version` (need 3.8+) |

## 🎨 Customize Dashboard

In `app.py`:

```python
# Change page title (line ~12)
st.set_page_config(page_title="Your Title")

# Add custom CSS (line ~14)
st.markdown("""<style>/* Your CSS */</style>""")

# Modify alert display (around line ~120)
st.metric("Label", "Value")
```

## 📈 Adding New Rules

Template for adding a new alert rule in `generate_alerts()`:

```python
# RULE X: Description
# Alert trigger condition
if <condition>:
    alerts.append(Alert(
        category="Info|Warning|Urgent",
        message="Your message with data: {data}",
        amount=<numeric_value>,
        days_until=<days>
    ))
```

## 🔐 Data Fields Mapping

| Field | Type | Example | Purpose |
|-------|------|---------|---------|
| customer_id | str | "CUST001" | Unique identifier |
| name | str | "Raj Kumar" | Customer name |
| account_balance | float | 25000 | Current balance |
| salary_credit_date | int | 1 | Day of month for salary |
| emi_due_date | int | 10 | Day of month for EMI |
| cc_due_date | int | 15 | Day of month for CC bill |
| monthly_emi | float | 5000 | EMI amount |
| credit_card_limit | float | 100000 | CC credit limit |
| credit_card_used | float | 78000 | Current CC balance |
| recent_transactions | list | [...] | Transaction history |

## 💾 Saving Changes

```bash
# Save Python files automatically in most editors (Ctrl+S)
# Restart dashboard to see changes:
streamlit run app.py  # Reload from app.py
```

## 🚀 Deployment Ideas

- Deploy to Streamlit Cloud: `streamlit deploy`
- Deploy to Heroku, AWS, or Google Cloud
- Deploy as Docker container
- Create REST API with Flask/FastAPI
- Create standalone executable with PyInstaller

## 📞 Support

- **Docs**: Check README.md
- **Learning**: See BEGINNER_GUIDE.md
- **Examples**: Run example_alerts.py
- **Code**: Read comments in banking_agent.py

---

**Version**: 1.0 | **Last Updated**: 2026-07-25
