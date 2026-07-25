# Beginner's Guide to Smart Banking Notification AI Agent

Welcome! This guide will help you understand and use the Smart Banking Notification system, even if you're new to Python and software development.

## 🎯 What is This Project?

This project creates an **intelligent banking alert system** that monitors customer finances and generates timely notifications (alerts). Think of it as a personal financial assistant that watches your account and alerts you about important things like:

- "Your balance is too low!"
- "EMI payment is due in 3 days"
- "Your credit card bill is due today"
- "You've been spending a lot"

## 📁 Project Files Explained

Let's break down each file in simple terms:

### 1. **banking_agent.py** - The Brain 🧠
This is where all the decision-making happens. It contains:

- **`Alert`** - A simple template for any alert (like a form)
- **`CustomerAccount`** - A template storing all customer financial info
- **`generate_sample_customers()`** - Creates fake customers for testing
- **`generate_alerts()`** - The magic function that looks at customer data and creates alerts

**Simple analogy**: If banking_agent.py were a doctor:
- `CustomerAccount` = medical records
- `generate_alerts()` = diagnosis based on symptoms

### 2. **app.py** - The Face 👤
This creates the interactive dashboard you see in your browser using Streamlit. It's like the user interface of a mobile app.

**What it does**:
- Shows customer information in a nice layout
- Displays alerts with color coding
- Lets you switch between customers
- Shows charts and metrics

### 3. **config.py** - The Settings 🎛️
Contains all the numbers (called "thresholds") that control when alerts trigger.

**Example**:
```python
LOW_BALANCE_WARNING_THRESHOLD = 20000  # Alert if balance < ₹20,000
```

Change this number and the alert behavior changes instantly!

### 4. **example_alerts.py** - The Demo 📺
A standalone script that shows alert generation without the GUI. Run it to see output in your terminal.

### 5. **requirements.txt** - The Recipe 📝
Lists all Python libraries (packages) needed to run the project.

### 6. **README.md** - The Manual 📖
Complete documentation (you might be reading it already!)

## 🚀 Quick Start (3 Steps)

### Step 1: Installation
```bash
# Navigate to project folder
cd /path/to/Capstone

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Run the Example (Optional)
See the alert logic in action:
```bash
python3 example_alerts.py
```

### Step 3: Run the Dashboard
```bash
streamlit run app.py
```

Your browser will open at `http://localhost:8501` with the interactive dashboard!

## 💡 Understanding the Code

### The Alert System

The system uses **"IF-THEN" rules**. Here's a simple example:

```python
# RULE: Low Balance Alert
IF customer.account_balance < 20000:
    THEN create a "Warning" alert
```

In actual Python code:
```python
if customer.account_balance < 20000:
    alerts.append(Alert(
        category="Warning",
        message=f"Low balance: ₹{customer.account_balance}"
    ))
```

### All 7 Rules Explained

| Rule # | English | Code Location |
|--------|---------|---------------|
| 1 | If balance is very low → Urgent | Line ~90 in banking_agent.py |
| 2 | If EMI due soon → Warning | Line ~108 in banking_agent.py |
| 3 | If CC bill due soon → Warning | Line ~128 in banking_agent.py |
| 4 | If CC usage too high → Urgent/Warning | Line ~147 in banking_agent.py |
| 5 | If spending too high → Info | Line ~159 in banking_agent.py |
| 6 | If salary coming → Info | Line ~169 in banking_agent.py |
| 7 | If insufficient funds for EMI → Warning | Line ~180 in banking_agent.py |

### How Dataclasses Work

A dataclass is like a form with fields:

```python
@dataclass
class CustomerAccount:
    customer_id: str           # Field 1: customer ID (text)
    name: str                  # Field 2: customer name (text)
    account_balance: float     # Field 3: balance (number)
    # ... more fields
```

Creating a customer is like filling out the form:

```python
customer = CustomerAccount(
    customer_id="CUST001",
    name="Raj Kumar",
    account_balance=25000,
    # ... more fields
)
```

Then you can access the information:
```python
print(customer.account_balance)  # Output: 25000
```

## ✏️ Making Changes - Examples

### Example 1: Change Low Balance Threshold

Want to alert when balance is below ₹15,000 instead of ₹20,000?

**File**: `banking_agent.py`
**Find**: Line ~93 (search for "LOW_BALANCE_WARNING_THRESHOLD")
**Change**:
```python
if customer.account_balance < 15000:  # Changed from 20000
```

### Example 2: Add a New Customer

**File**: `banking_agent.py`
**Find**: `generate_sample_customers()` function
**Add** at the end of the customer list:

```python
CustomerAccount(
    customer_id="CUST004",
    name="Your Name",
    account_balance=50000,
    salary_credit_date=10,
    emi_due_date=15,
    cc_due_date=20,
    monthly_emi=5000,
    credit_card_limit=100000,
    credit_card_used=30000,
    recent_transactions=[
        {"date": "2024-12-20", "type": "debit", "amount": 1000, "description": "Shopping"},
        {"date": "2024-12-18", "type": "credit", "amount": 45000, "description": "Salary"},
    ]
)
```

### Example 3: Create a New Alert Rule

**File**: `banking_agent.py`
**Find**: `generate_alerts()` function
**Add** at the end (before `return alerts`):

```python
# RULE 8: Loan EMI Alert
if customer.loan_emi > 0:
    days_to_loan = get_days_until_date(customer.loan_due_date)
    if 0 <= days_to_loan <= 3:
        alerts.append(Alert(
            category="Warning",
            message=f"Loan EMI due in {days_to_loan} day(s)",
            amount=customer.loan_emi
        ))
```

Note: You'd need to add `loan_emi` and `loan_due_date` fields to `CustomerAccount` first!

## 🐛 Debugging Tips

### Problem: "ModuleNotFoundError: No module named 'streamlit'"
**Solution**: Run `pip install -r requirements.txt`

### Problem: Alert thresholds seem wrong
**Solution**: Check `banking_agent.py` around line 90-180 for the rules

### Problem: Dashboard doesn't update
**Solution**: Python cached old code. Solution: 
- Stop Streamlit (Ctrl+C)
- Run `python3 -m py_compile banking_agent.py app.py`
- Retry: `streamlit run app.py`

### Problem: Wrong dates showing
**Solution**: Check your system date/time is correct

## 📚 Key Concepts

### Data Types
```python
str          # Text: "Raj Kumar"
int          # Whole number: 25000
float        # Decimal: 78.5
bool         # True or False
list         # Collection: [1, 2, 3]
dict         # Key-value pairs: {"name": "Raj", "age": 30}
```

### Functions
A function is a reusable block of code:

```python
def greet(name):
    return f"Hello, {name}!"

greet("Raj")  # Output: "Hello, Raj!"
```

### Loops
Process multiple items:

```python
customers = [customer1, customer2, customer3]
for customer in customers:
    print(customer.name)  # Print each customer name
```

### Conditionals
Make decisions:

```python
if balance < 10000:
    print("Alert: Low balance!")
elif balance < 20000:
    print("Warning: Balance getting low")
else:
    print("Balance is healthy")
```

## 🎓 Learning Path

1. **Start**: Run `python3 example_alerts.py` to see output
2. **Explore**: Read `banking_agent.py` and understand the rules
3. **Try**: Change a threshold in `config.py` and re-run
4. **Modify**: Add a new customer or rule
5. **Build**: Create your own alert logic for a new scenario

## 📖 Resources for Learning

- **Python Basics**: https://www.python.org/about/gettingstarted/
- **Streamlit Docs**: https://docs.streamlit.io/
- **Dataclasses**: https://docs.python.org/3/library/dataclasses.html
- **Banking Concepts**: https://www.investopedia.com/

## ❓ Common Questions

**Q: Why use dataclasses?**
A: They're a clean way to organize related data. Like a filing system for information.

**Q: What's a threshold?**
A: A "trigger point" - a number at which an alert fires. (e.g., balance < 10,000)

**Q: Can I use real bank data?**
A: Currently, it uses sample data. To use real data, you'd need to:
1. Connect to a banking API
2. Replace `generate_sample_customers()` with API calls
3. Update the data fetching code

**Q: How do I add SMS/Email alerts?**
A: You'd need to integrate with a service like Twilio (SMS) or SendGrid (Email).

**Q: Is my data secure?**
A: This is demo code with sample data. For real data, add security features like:
- Encryption
- Authentication
- Database protection

## 🎯 Project Ideas (Extensions)

1. **Budget Tracker**: Track monthly spending categories
2. **Investment Alerts**: Notify on stock price changes
3. **Bill Organizer**: Centralize all recurring bills
4. **Savings Goals**: Track progress toward savings targets
5. **Debt Payoff**: Calculate payoff strategies
6. **Insurance Alerts**: Remind about policy renewals

## 🤝 Getting Help

1. **Read the README.md** - Full documentation
2. **Check code comments** - Explanations in the code itself
3. **Review examples** - `example_alerts.py` shows usage
4. **Google the error** - Most Python errors have solutions online

## 🎉 You're Ready!

You now understand the system. Try:
1. Running the app: `streamlit run app.py`
2. Modifying a threshold
3. Adding a new customer
4. Creating a new rule

Happy coding! 🚀

---

**Remember**: This is learning code. Experiment, break things, and rebuild! That's how programming is learned. 💪
