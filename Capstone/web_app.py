"""
Simple Flask-based web dashboard for Smart Banking Notification AI Agent
Displays alerts and customer information in HTML format.
"""

from flask import Flask, render_template_string, request
from banking_agent import (
    generate_sample_customers,
    generate_alerts,
    get_alert_summary_stats,
    get_days_until_date
)
from datetime import datetime

app = Flask(__name__)

# HTML Template for the dashboard
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Banking Alerts</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }

        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }

        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }

        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }

        .content {
            padding: 40px;
        }

        .controls {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 30px;
            display: flex;
            justify-content: center;
            gap: 10px;
            flex-wrap: wrap;
        }

        .controls button {
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 1em;
            transition: all 0.3s;
        }

        .controls button.active {
            background: #667eea;
            color: white;
            font-weight: bold;
        }

        .controls button:not(.active) {
            background: white;
            border: 2px solid #667eea;
            color: #667eea;
        }

        .controls button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }

        .metrics {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }

        .metric-card h3 {
            font-size: 0.9em;
            opacity: 0.9;
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .metric-card .value {
            font-size: 2.5em;
            font-weight: bold;
        }

        .section {
            margin-bottom: 40px;
        }

        .section h2 {
            color: #333;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 3px solid #667eea;
            font-size: 1.8em;
        }

        .alert-card {
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 15px;
            border-left: 5px solid;
            background: #f9f9f9;
        }

        .alert-urgent {
            border-left-color: #d32f2f;
            background: #ffebee;
        }

        .alert-warning {
            border-left-color: #f57c00;
            background: #fff3e0;
        }

        .alert-info {
            border-left-color: #1976d2;
            background: #e3f2fd;
        }

        .alert-badge {
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-weight: bold;
            margin-bottom: 10px;
            font-size: 0.9em;
        }

        .alert-urgent .alert-badge {
            background: #d32f2f;
            color: white;
        }

        .alert-warning .alert-badge {
            background: #f57c00;
            color: white;
        }

        .alert-info .alert-badge {
            background: #1976d2;
            color: white;
        }

        .alert-message {
            color: #333;
            font-size: 1em;
            line-height: 1.6;
        }

        .info-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 30px;
        }

        .info-item {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
        }

        .info-item h4 {
            color: #667eea;
            font-size: 0.9em;
            text-transform: uppercase;
            margin-bottom: 10px;
            letter-spacing: 1px;
        }

        .info-item .value {
            font-size: 1.8em;
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }

        .info-item .delta {
            color: #666;
            font-size: 0.9em;
        }

        .transactions-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }

        .transactions-table th {
            background: #667eea;
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: bold;
        }

        .transactions-table td {
            padding: 12px 15px;
            border-bottom: 1px solid #eee;
        }

        .transactions-table tr:hover {
            background: #f8f9fa;
        }

        .transactions-table .debit {
            color: #d32f2f;
            font-weight: bold;
        }

        .transactions-table .credit {
            color: #388e3c;
            font-weight: bold;
        }

        .footer {
            text-align: center;
            padding: 20px;
            background: #f8f9fa;
            color: #666;
            font-size: 0.9em;
        }

        .success-message {
            background: #c8e6c9;
            color: #2e7d32;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            font-size: 1.1em;
            margin-bottom: 20px;
        }

        .progress-bar {
            width: 100%;
            height: 30px;
            background: #eee;
            border-radius: 15px;
            overflow: hidden;
            margin-top: 10px;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏦 Smart Banking Notification AI Agent</h1>
            <p>Your Personal Financial Alert Dashboard</p>
        </div>

        <div class="content">
            <!-- Customer Selection -->
            <div class="controls">
                {% for i, customer in enumerate(customers) %}
                    <button class="{% if i == selected_idx %}active{% endif %}"
                            onclick="location.href='/?customer={{ i }}'">
                        {{ customer.name }}
                    </button>
                {% endfor %}
            </div>

            <!-- Alert Summary -->
            <div class="metrics">
                <div class="metric-card">
                    <h3>🚨 Urgent Alerts</h3>
                    <div class="value">{{ alert_summary['urgent'] }}</div>
                </div>
                <div class="metric-card">
                    <h3>⚠️ Warnings</h3>
                    <div class="value">{{ alert_summary['warning'] }}</div>
                </div>
                <div class="metric-card">
                    <h3>ℹ️ Info</h3>
                    <div class="value">{{ alert_summary['info'] }}</div>
                </div>
            </div>

            <!-- Account Information -->
            <div class="section">
                <h2>💰 Account Information</h2>
                <div class="info-grid">
                    <div class="info-item">
                        <h4>Account Balance</h4>
                        <div class="value">₹{{ "{:,.0f}".format(customer.account_balance) }}</div>
                    </div>
                    <div class="info-item">
                        <h4>Monthly EMI</h4>
                        <div class="value">₹{{ "{:,.0f}".format(customer.monthly_emi) }}</div>
                    </div>
                    <div class="info-item">
                        <h4>Credit Limit</h4>
                        <div class="value">₹{{ "{:,.0f}".format(customer.credit_card_limit) }}</div>
                    </div>
                </div>
            </div>

            <!-- Banking Alerts -->
            <div class="section">
                <h2>🔔 Banking Alerts</h2>
                {% if alerts|length == 0 %}
                    <div class="success-message">✅ No alerts! Your finances look good.</div>
                {% else %}
                    {% for alert in alerts %}
                        <div class="alert-card alert-{{ alert.category.lower() }}">
                            <div class="alert-badge">{{ alert.category }}</div>
                            <div class="alert-message">{{ alert.message }}</div>
                        </div>
                    {% endfor %}
                {% endif %}
            </div>

            <!-- Important Dates -->
            <div class="section">
                <h2>📅 Important Dates</h2>
                <div class="info-grid">
                    <div class="info-item">
                        <h4>Salary Due</h4>
                        <div class="value">{{ customer.salary_credit_date }}th</div>
                        <div class="delta">In {{ salary_days }} days</div>
                    </div>
                    <div class="info-item">
                        <h4>EMI Due</h4>
                        <div class="value">{{ customer.emi_due_date }}th</div>
                        <div class="delta">In {{ emi_days }} days</div>
                    </div>
                    <div class="info-item">
                        <h4>CC Payment Due</h4>
                        <div class="value">{{ customer.cc_due_date }}th</div>
                        <div class="delta">In {{ cc_days }} days</div>
                    </div>
                    <div class="info-item">
                        <h4>Today</h4>
                        <div class="value">{{ today_date }}</div>
                        <div class="delta">{{ today_day }}</div>
                    </div>
                </div>
            </div>

            <!-- Credit Card Utilization -->
            <div class="section">
                <h2>📈 Credit Card Utilization</h2>
                <div class="info-grid">
                    <div class="info-item">
                        <h4>Used</h4>
                        <div class="value">₹{{ "{:,.0f}".format(customer.credit_card_used) }}</div>
                    </div>
                    <div class="info-item">
                        <h4>Available</h4>
                        <div class="value">₹{{ "{:,.0f}".format(customer.credit_card_limit - customer.credit_card_used) }}</div>
                    </div>
                    <div class="info-item">
                        <h4>Utilization</h4>
                        <div class="value">{{ "{:.1f}".format(cc_utilization) }}%</div>
                    </div>
                </div>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: {{ min(cc_utilization, 100) }}%">
                        {{ "{:.1f}".format(cc_utilization) }}%
                    </div>
                </div>
            </div>

            <!-- Recent Transactions -->
            <div class="section">
                <h2>📊 Recent Transactions</h2>
                <table class="transactions-table">
                    <tr>
                        <th>Date</th>
                        <th>Description</th>
                        <th>Type</th>
                        <th>Amount</th>
                    </tr>
                    {% for txn in customer.recent_transactions %}
                        <tr>
                            <td>{{ txn['date'] }}</td>
                            <td>{{ txn['description'] }}</td>
                            <td><span class="{{ txn['type'] }}">{{ txn['type'].upper() }}</span></td>
                            <td>₹{{ "{:,.0f}".format(txn['amount']) }}</td>
                        </tr>
                    {% endfor %}
                </table>
            </div>
        </div>

        <div class="footer">
            <p>Last updated: {{ last_updated }} | Smart Banking Notification AI Agent v1.0</p>
        </div>
    </div>
</body>
</html>
"""


@app.route('/')
def index():
    # Get customer index from query parameter (default to 0)
    customer_idx = int(request.args.get('customer', 0))

    # Generate all customers
    customers = generate_sample_customers()
    current_customer = customers[customer_idx]

    # Generate alerts
    alerts = generate_alerts(current_customer)

    # Sort alerts by priority
    category_priority = {"Urgent": 0, "Warning": 1, "Info": 2}
    alerts_sorted = sorted(alerts, key=lambda x: category_priority.get(x.category, 3))

    # Calculate statistics
    alert_summary = get_alert_summary_stats(alerts)
    salary_days = get_days_until_date(current_customer.salary_credit_date)
    emi_days = get_days_until_date(current_customer.emi_due_date)
    cc_days = get_days_until_date(current_customer.cc_due_date)
    cc_utilization = (current_customer.credit_card_used / current_customer.credit_card_limit) * 100

    # Current date
    now = datetime.now()
    today_date = now.strftime("%d-%m-%Y")
    today_day = now.strftime("%A")
    last_updated = now.strftime("%Y-%m-%d %H:%M:%S")

    # Render template
    return render_template_string(
        HTML_TEMPLATE,
        customers=customers,
        selected_idx=customer_idx,
        customer=current_customer,
        alerts=alerts_sorted,
        alert_summary=alert_summary,
        salary_days=salary_days,
        emi_days=emi_days,
        cc_days=cc_days,
        cc_utilization=min(cc_utilization, 100),
        today_date=today_date,
        today_day=today_day,
        last_updated=last_updated,
        enumerate=enumerate,
        min=min
    )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
