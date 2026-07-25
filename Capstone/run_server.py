#!/usr/bin/env python3
"""
Simple Flask web server for Smart Banking Alerts
Runs on http://localhost:8501
"""

from flask import Flask, render_template_string, request, jsonify
from banking_agent import generate_sample_customers, generate_alerts, get_alert_summary_stats
import json

app = Flask(__name__)

# Sample customers
CUSTOMERS = {cust.customer_id: cust for cust in generate_sample_customers()}

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Smart Banking Alerts</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            padding: 40px;
        }
        h1 {
            color: #333;
            margin-bottom: 10px;
            font-size: 2.5em;
        }
        .subtitle {
            color: #666;
            margin-bottom: 30px;
            font-size: 1.1em;
        }
        .controls {
            margin-bottom: 30px;
            padding: 20px;
            background: #f5f5f5;
            border-radius: 8px;
        }
        select {
            padding: 10px 15px;
            font-size: 1em;
            border: 2px solid #667eea;
            border-radius: 5px;
            cursor: pointer;
            min-width: 300px;
        }
        .content {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        .card {
            background: #f9f9f9;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 20px;
        }
        .card h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 1.2em;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }
        .info-row {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #eee;
        }
        .label { font-weight: bold; color: #555; }
        .value { color: #667eea; font-weight: 600; }
        .alerts-section {
            grid-column: 1 / -1;
        }
        .alert-group h4 {
            margin-top: 15px;
            margin-bottom: 10px;
            padding: 10px;
            border-radius: 5px;
            color: white;
        }
        .urgent-group h4 { background: #d32f2f; }
        .warning-group h4 { background: #f57c00; }
        .info-group h4 { background: #1976d2; }
        .alert-item {
            background: white;
            border-left: 4px solid;
            padding: 12px;
            margin-bottom: 8px;
            border-radius: 4px;
        }
        .urgent-item { border-left-color: #d32f2f; background: #ffebee; }
        .warning-item { border-left-color: #f57c00; background: #fff3e0; }
        .info-item { border-left-color: #1976d2; background: #e3f2fd; }
        .stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 20px;
        }
        .stat-box {
            background: white;
            border-radius: 8px;
            padding: 15px;
            text-align: center;
            border: 1px solid #e0e0e0;
        }
        .stat-number {
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }
        .stat-label {
            color: #666;
            font-size: 0.9em;
            margin-top: 5px;
        }
        .no-alerts {
            text-align: center;
            color: #999;
            padding: 20px;
            font-style: italic;
        }
        @media (max-width: 768px) {
            .content { grid-template-columns: 1fr; }
            .stats { grid-template-columns: 1fr; }
            select { min-width: 100%; }
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🏦 Smart Banking Alerts</h1>
        <p class="subtitle">Real-time Financial Notifications for Bank Customers</p>

        <div class="controls">
            <label for="customer-select">Select Customer:</label><br><br>
            <select id="customer-select" onchange="loadCustomer()">
                <option value="">-- Choose a customer --</option>
                <option value="CUST001">Raj Kumar (CUST001) - Multiple Alerts</option>
                <option value="CUST002">Priya Singh (CUST002) - Minimal Alerts</option>
                <option value="CUST003">Amit Patel (CUST003) - Critical Situation</option>
            </select>
        </div>

        <div id="result" style="display:none;">
            <div class="content">
                <div class="card">
                    <h3>👤 Customer Information</h3>
                    <div class="info-row">
                        <span class="label">Name:</span>
                        <span class="value" id="cust-name">-</span>
                    </div>
                    <div class="info-row">
                        <span class="label">Customer ID:</span>
                        <span class="value" id="cust-id">-</span>
                    </div>
                    <div class="info-row">
                        <span class="label">Current Balance:</span>
                        <span class="value" id="balance">-</span>
                    </div>
                    <div class="info-row">
                        <span class="label">Monthly EMI:</span>
                        <span class="value" id="emi">-</span>
                    </div>
                    <div class="info-row">
                        <span class="label">CC Limit:</span>
                        <span class="value" id="cc-limit">-</span>
                    </div>
                </div>

                <div class="card">
                    <h3>💳 Credit Card Status</h3>
                    <div class="info-row">
                        <span class="label">Amount Used:</span>
                        <span class="value" id="cc-used">-</span>
                    </div>
                    <div class="info-row">
                        <span class="label">Utilization:</span>
                        <span class="value" id="cc-percent">-</span>
                    </div>
                    <div style="margin-top: 15px;">
                        <div style="background: #f0f0f0; height: 20px; border-radius: 10px; overflow: hidden;">
                            <div id="cc-bar" style="height: 100%; background: #667eea; transition: width 0.3s;"></div>
                        </div>
                    </div>
                </div>

                <div class="card alerts-section">
                    <h3>🔔 Generated Alerts</h3>
                    <div class="stats" id="alert-stats"></div>
                    <div id="alerts-container"></div>
                </div>
            </div>
        </div>

        <div id="no-selection" style="text-align: center; padding: 40px; color: #999;">
            <p style="font-size: 1.2em;">👈 Select a customer to view alerts</p>
        </div>
    </div>

    <script>
        function loadCustomer() {
            const customerId = document.getElementById('customer-select').value;
            if (!customerId) {
                document.getElementById('result').style.display = 'none';
                document.getElementById('no-selection').style.display = 'block';
                return;
            }

            fetch(`/api/customer/${customerId}`)
                .then(r => r.json())
                .then(data => displayCustomer(data))
                .catch(e => alert('Error loading customer: ' + e));
        }

        function displayCustomer(data) {
            document.getElementById('cust-name').textContent = data.name;
            document.getElementById('cust-id').textContent = data.customer_id;
            document.getElementById('balance').textContent = '₹' + data.account_balance.toLocaleString();
            document.getElementById('emi').textContent = '₹' + data.monthly_emi.toLocaleString();
            document.getElementById('cc-limit').textContent = '₹' + data.credit_card_limit.toLocaleString();
            document.getElementById('cc-used').textContent = '₹' + data.credit_card_used.toLocaleString();

            const percent = (data.credit_card_used / data.credit_card_limit * 100).toFixed(1);
            document.getElementById('cc-percent').textContent = percent + '%';
            document.getElementById('cc-bar').style.width = percent + '%';

            // Display alerts
            const alerts = data.alerts;
            const stats = data.stats;

            let statsHtml = `
                <div class="stat-box">
                    <div class="stat-number" style="color: #d32f2f;">${stats.urgent}</div>
                    <div class="stat-label">Urgent</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number" style="color: #f57c00;">${stats.warning}</div>
                    <div class="stat-label">Warning</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number" style="color: #1976d2;">${stats.info}</div>
                    <div class="stat-label">Info</div>
                </div>
            `;
            document.getElementById('alert-stats').innerHTML = statsHtml;

            const urgentAlerts = alerts.filter(a => a.category === 'Urgent');
            const warningAlerts = alerts.filter(a => a.category === 'Warning');
            const infoAlerts = alerts.filter(a => a.category === 'Info');

            let alertsHtml = '';

            if (urgentAlerts.length > 0) {
                alertsHtml += '<div class="alert-group urgent-group"><h4>🔴 URGENT ALERTS</h4>';
                urgentAlerts.forEach(a => {
                    alertsHtml += `<div class="alert-item urgent-item">${a.message}</div>`;
                });
                alertsHtml += '</div>';
            }

            if (warningAlerts.length > 0) {
                alertsHtml += '<div class="alert-group warning-group"><h4>⚠️ WARNING ALERTS</h4>';
                warningAlerts.forEach(a => {
                    alertsHtml += `<div class="alert-item warning-item">${a.message}</div>`;
                });
                alertsHtml += '</div>';
            }

            if (infoAlerts.length > 0) {
                alertsHtml += '<div class="alert-group info-group"><h4>ℹ️ INFO ALERTS</h4>';
                infoAlerts.forEach(a => {
                    alertsHtml += `<div class="alert-item info-item">${a.message}</div>`;
                });
                alertsHtml += '</div>';
            }

            if (urgentAlerts.length === 0 && warningAlerts.length === 0 && infoAlerts.length === 0) {
                alertsHtml = '<div class="no-alerts">✅ No alerts for this customer</div>';
            }

            document.getElementById('alerts-container').innerHTML = alertsHtml;
            document.getElementById('result').style.display = 'block';
            document.getElementById('no-selection').style.display = 'none';
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/customer/<customer_id>')
def get_customer(customer_id):
    if customer_id not in CUSTOMERS:
        return jsonify({'error': 'Customer not found'}), 404

    customer = CUSTOMERS[customer_id]
    alerts = generate_alerts(customer)
    stats = get_alert_summary_stats(alerts)

    alert_list = [
        {
            'category': a.category,
            'message': a.message,
            'amount': a.amount
        }
        for a in alerts
    ]

    return jsonify({
        'name': customer.name,
        'customer_id': customer.customer_id,
        'account_balance': customer.account_balance,
        'monthly_emi': customer.monthly_emi,
        'credit_card_limit': customer.credit_card_limit,
        'credit_card_used': customer.credit_card_used,
        'alerts': alert_list,
        'stats': stats
    })

if __name__ == '__main__':
    print("\n" + "="*80)
    print("🚀 Smart Banking Alerts Dashboard")
    print("="*80)
    print("\n📍 Access your dashboard at: http://localhost:8501\n")
    print("Features:")
    print("  ✅ Select from 3 sample customers")
    print("  ✅ View all 7 smart alert rules")
    print("  ✅ Real-time alert generation")
    print("  ✅ Credit card monitoring")
    print("  ✅ Balance tracking\n")
    print("="*80 + "\n")

    app.run(host='0.0.0.0', port=8501, debug=False)
