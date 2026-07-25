# Smart Banking Notification AI Agent

A Python-based intelligent banking alert system that generates timely and relevant notifications for bank customers. The system uses rule-based logic to analyze customer financial data and create actionable alerts categorized by urgency.

## Features

### 🎯 Core Features
- **Smart Alert Generation**: Rule-based system to create contextual banking alerts
- **Multi-Level Categorization**: Alerts categorized as Info, Warning, or Urgent
- **Interactive Dashboard**: Real-time visualization using Streamlit
- **Sample Customer Data**: Pre-loaded with 3 sample customers for demo purposes
- **Multiple Alert Types**:
  - Low balance alerting
  - EMI payment reminders
  - Credit card bill reminders
  - High spending alerts
  - Salary credit notifications
  - Credit card utilization warnings

### 📊 Dashboard Components
- **Alert Summary**: Quick overview of urgent, warning, and info alerts
- **Account Information**: Current balance, EMI amounts, and credit utilization
- **Important Dates**: Countdown to salary, EMI, and credit card payment dates
- **Recent Transactions**: Table showing transaction history
- **Credit Card Utilization**: Visual progress bar showing card usage

## Project Structure

```
.
├── banking_agent.py           # Core alert generation logic
├── app.py                    # Streamlit dashboard application
├── mcp_server.py             # MCP server for orchestration
├── mcp_tools.py              # 6 MCP tools (read-only)
├── mcp_adapters.py           # Domain model adapters
├── mcp_client.py             # Test client for MCP server
├── requirements.txt          # Python dependencies
├── requirements-mcp.txt      # MCP server dependencies
├── MCP_SERVER_GUIDE.md       # MCP server documentation
├── MCP_TOOLS_REFERENCE.md    # Complete API reference
└── README.md                # This file
```

## 🚀 NEW: MCP Server (Model Context Protocol)

**Quick Start:**
```bash
# Install MCP dependencies
pip install -r requirements-mcp.txt

# Run MCP server in one terminal
python3 mcp_server.py

# Test tools in another terminal
python3 mcp_client.py list
python3 mcp_client.py get_customer_list
python3 mcp_client.py get_customer_alerts --customer_id CUST001
```

**What's an MCP Server?**
A standardized protocol (MCP) that exposes your banking alert system to Claude IDE, VS Code, Python scripts, and other tools. Think of it as a universal API interface.

**6 Available Tools:**
1. `get_customer_alerts` — Retrieve alerts for a customer
2. `get_alert_stats` — Get alert summary statistics
3. `get_customer_list` — List all customers with balances
4. `get_alert_rules` — Display all 7 alert rules
5. `get_system_status` — Check orchestration health
6. `get_metrics` — Get performance metrics

**Documentation:**
- **[MCP_SERVER_GUIDE.md](MCP_SERVER_GUIDE.md)** — Setup, running, integrating with Claude IDE
- **[MCP_TOOLS_REFERENCE.md](MCP_TOOLS_REFERENCE.md)** — Complete API reference for all tools

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Navigate to Project Directory
```bash
cd /path/to/Capstone
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## How It Works

### 1. Sample Customer Data (`banking_agent.py`)
The system includes 3 sample customers with realistic banking scenarios:
- **Raj Kumar**: Lower balance, multiple upcoming payments
- **Priya Singh**: Moderate spending, better balance management
- **Amit Patel**: Very low balance, high credit card usage

Each customer has:
- Account balance
- Monthly EMI amount and due date
- Credit card limit and current usage
- Salary credit date
- Recent transaction history

### 2. Rule-Based Alert Generation

The system implements 7 key rules:

| Rule | Trigger | Alert Type |
|------|---------|-----------|
| **Low Balance** | Balance < ₹10,000 | Urgent; ₹10k-₹20k = Warning |
| **EMI Reminder** | EMI due within 5 days | Warning; Due today = Urgent |
| **CC Bill Reminder** | CC due within 7 days | Warning; Due today = Urgent |
| **High CC Usage** | Usage > 85% limit | Urgent; 75-85% = Warning |
| **High Spending** | Recent debits > 50% EMI | Info |
| **Salary Alert** | Salary due within 2 days | Info |
| **Insufficient Funds** | Balance < 1.5× EMI | Warning |

### 3. Alert Categories

- **🔴 Urgent** (Red): Requires immediate action
  - Critical low balance
  - Payment due today
  - Very high credit card usage

- **🟠 Warning** (Orange): Requires attention
  - Low balance approaching critical
  - Payment due soon
  - High credit card usage

- **🔵 Info** (Blue): Informational notifications
  - Salary credit expected
  - High spending detected

## Code Structure

### `banking_agent.py`

#### Key Classes

**`Alert`** - Data class representing a single alert
```python
@dataclass
class Alert:
    category: str  # "Info", "Warning", or "Urgent"
    message: str   # Alert message for display
    amount: float  # Relevant monetary amount
    days_until: int  # Days until event (if applicable)
```

**`CustomerAccount`** - Data class for customer financial data
```python
@dataclass
class CustomerAccount:
    customer_id: str
    name: str
    account_balance: float
    salary_credit_date: int  # Day of month (1-31)
    emi_due_date: int
    cc_due_date: int
    monthly_emi: float
    credit_card_limit: float
    credit_card_used: float
    recent_transactions: List[dict]
```

#### Key Functions

**`generate_sample_customers()`**
- Creates 3 sample customer accounts with diverse financial scenarios

**`generate_alerts(customer: CustomerAccount) -> List[Alert]`**
- Implements all 7 rules to generate contextual alerts
- Returns sorted list of alerts by priority

**`get_days_until_date(target_day: int) -> int`**
- Calculates days from today to target day of month
- Handles month boundaries automatically

**`get_alert_summary_stats(alerts: List[Alert]) -> dict`**
- Returns count of alerts by category

### `app.py`

Streamlit dashboard with:
- **Customer Selection**: Dropdown to switch between customers
- **Alert Display**: Color-coded cards for each alert
- **Account Overview**: Key metrics at a glance
- **Transaction History**: Recent transactions in table format
- **Visualizations**: Progress bars and metrics

## Usage Examples

### Adding a New Customer

Edit `banking_agent.py` and add to the `generate_sample_customers()` function:

```python
CustomerAccount(
    customer_id="CUST004",
    name="New Customer",
    account_balance=50000,
    salary_credit_date=1,
    emi_due_date=10,
    cc_due_date=15,
    monthly_emi=5000,
    credit_card_limit=100000,
    credit_card_used=50000,
    recent_transactions=[
        {"date": "2024-12-20", "type": "debit", "amount": 1500, "description": "Shopping"},
        {"date": "2024-12-19", "type": "credit", "amount": 45000, "description": "Salary"},
    ]
)
```

### Modifying Alert Thresholds

Edit the thresholds in `generate_alerts()` function:

```python
# Example: Change low balance alert threshold from ₹20,000 to ₹30,000
if customer.account_balance < 30000:  # Changed from 20000
    ...
```

### Adding a New Alert Rule

In the `generate_alerts()` function, add a new rule section:

```python
# RULE 8: Fixed Deposit Maturity Alert
if customer.fd_maturity_date and get_days_until_date(customer.fd_maturity_date) <= 3:
    alerts.append(Alert(
        category="Info",
        message=f"Your Fixed Deposit matures in {get_days_until_date(customer.fd_maturity_date)} day(s)",
        days_until=get_days_until_date(customer.fd_maturity_date)
    ))
```

## Customization Guide

### Change Alert Thresholds
All numeric thresholds are in `banking_agent.py` in the `generate_alerts()` function. Search for comments like `# Alert if` to find all threshold values.

### Add New Alert Types
1. Add required fields to `CustomerAccount` dataclass
2. Create new rule in `generate_alerts()` function
3. Test with sample data

### Customize Dashboard
Edit `app.py` to:
- Change colors (CSS section at top)
- Add new metrics or visualizations
- Modify layout and sections

### Modify Sample Data
Edit `generate_sample_customers()` in `banking_agent.py` to create different scenarios.

## Real-World Integration Points

This system can be extended to integrate with:
- **Banking APIs**: Fetch real customer data instead of samples
- **Database**: Store alerts and historical data
- **Email/SMS**: Send alerts to customers
- **ML Models**: Predict spending patterns and anomalies
- **Notification Services**: Push notifications to mobile apps

## Example Alert Messages

```
🚨 Urgent Alert: Critical low balance: ₹9,500. Please ensure sufficient funds.
⏰ Warning: EMI due in 3 day(s). Amount: ₹5,000
⚠️ High credit card usage: 82.5% of limit
✅ Salary expected in 1 day(s)
ℹ️ High spending detected: ₹4,700 in recent transactions
```

## Troubleshooting

### Issue: `ModuleNotFoundError` when running the app
**Solution**: Ensure virtual environment is activated and all dependencies are installed
```bash
pip install -r requirements.txt
```

### Issue: Streamlit not opening in browser
**Solution**: Manually navigate to `http://localhost:8501` after running the app

### Issue: Alert dates are not showing correctly
**Solution**: Verify system date and time are set correctly on your machine

## Performance Notes

- Current implementation supports unlimited customers
- Sample data generation is instantaneous
- Alert generation for each customer takes < 1ms
- Dashboard updates in real-time as customer selection changes

## Future Enhancements

1. **Machine Learning**: Predict spending patterns and anomalies
2. **Recurring Alerts**: Smart scheduling to avoid duplicate notifications
3. **Customizable Rules**: User-defined alert thresholds
4. **Historical Analysis**: Track alert trends over time
5. **Multi-Account Support**: Alerts for multiple accounts per customer
6. **API Integration**: Connect to real banking systems
7. **Mobile App**: Native mobile notifications
8. **Predictive Analytics**: Forecast cash flow and alert proactively

## Learning Resources

### For Beginners
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Python Dataclasses](https://docs.python.org/3/library/dataclasses.html)
- [Banking Concepts](https://www.investopedia.com/financial-edge/)

### Key Concepts Used
- **Rule-Based Systems**: Implementing conditional logic for decision making
- **Data Classes**: Organizing structured data in Python
- **UI Development**: Building dashboards with Streamlit
- **Date Arithmetic**: Working with dates and time calculations

## License

This project is open source and available for educational purposes.

## Support

For questions or issues:
1. Check the Troubleshooting section
2. Review code comments marked with `# Comment for beginners`
3. Examine the banking_agent.py for alert rule implementations

## Contributors

Created as a Learning Project - Smart Banking Notification AI Agent

---

**Ready to run?** Just execute `streamlit run app.py` and start exploring! 🚀
