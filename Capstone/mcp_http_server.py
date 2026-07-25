#!/usr/bin/env python3
"""
MCP HTTP Server Wrapper - REST API for MCP tools
Exposes MCP tools as HTTP endpoints with a web dashboard.

Usage:
    python3 mcp_http_server.py

Access:
    Browser: http://localhost:5000
    API: http://localhost:5000/api/alerts
"""

from flask import Flask, jsonify, request, render_template_string
from mcp_tools import execute_tool
import json
from datetime import datetime

app = Flask(__name__)

# HTML Dashboard Template
DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Banking Alert System - MCP Dashboard</title>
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
        }
        header {
            background: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        header h1 {
            color: #667eea;
            margin-bottom: 10px;
        }
        header p {
            color: #666;
            font-size: 14px;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0,0,0,0.2);
        }
        .card h3 {
            color: #667eea;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .card-content {
            display: none;
            margin-top: 15px;
            padding-top: 15px;
            border-top: 2px solid #f0f0f0;
        }
        .card.active .card-content {
            display: block;
        }
        .card.active h3::after {
            content: " ▼";
        }
        .alert-item {
            padding: 10px;
            margin: 8px 0;
            border-left: 4px solid #ddd;
            border-radius: 4px;
            font-size: 13px;
        }
        .alert-Urgent {
            background: #ffebee;
            border-left-color: #d32f2f;
        }
        .alert-Warning {
            background: #fff3e0;
            border-left-color: #f57c00;
        }
        .alert-Info {
            background: #e3f2fd;
            border-left-color: #1976d2;
        }
        .stat {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid #f0f0f0;
        }
        .stat:last-child {
            border-bottom: none;
        }
        .stat-label {
            color: #666;
            font-weight: 600;
        }
        .stat-value {
            color: #667eea;
            font-weight: bold;
        }
        .loading {
            text-align: center;
            color: #999;
            font-size: 14px;
        }
        .error {
            background: #ffebee;
            border: 1px solid #ef5350;
            padding: 10px;
            border-radius: 4px;
            color: #c62828;
            margin-top: 10px;
        }
        .api-docs {
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin-top: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        .api-docs h2 {
            color: #667eea;
            margin-bottom: 15px;
        }
        .api-endpoint {
            background: #f5f5f5;
            padding: 10px;
            margin: 10px 0;
            border-radius: 4px;
            font-family: monospace;
            font-size: 12px;
        }
        .badge {
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 12px;
            margin-right: 5px;
        }
        .badge.get { background: #4CAF50; }
        .badge.post { background: #2196F3; }
        footer {
            text-align: center;
            color: white;
            margin-top: 40px;
            font-size: 12px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🏦 Smart Banking Alert System</h1>
            <p>MCP Server Dashboard | Model Context Protocol</p>
            <p style="margin-top: 5px; font-size: 12px; color: #999;">Status: ✅ Running | Protocol: JSON-RPC 2.0 | Endpoint: localhost:5000</p>
        </header>

        <div class="grid">
            <!-- Customers Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>👥 Customers</h3>
                <div class="card-content">
                    <div id="customers-content" class="loading">Loading...</div>
                </div>
            </div>

            <!-- Alerts Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>🔔 All Alerts</h3>
                <div class="card-content">
                    <div id="alerts-content" class="loading">Loading...</div>
                </div>
            </div>

            <!-- Statistics Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>📊 Statistics</h3>
                <div class="card-content">
                    <div id="stats-content" class="loading">Loading...</div>
                </div>
            </div>

            <!-- Rules Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>⚙️ Alert Rules</h3>
                <div class="card-content">
                    <div id="rules-content" class="loading">Loading...</div>
                </div>
            </div>

            <!-- System Status Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>🎯 System Status</h3>
                <div class="card-content">
                    <div id="status-content" class="loading">Loading...</div>
                </div>
            </div>

            <!-- Metrics Card -->
            <div class="card" onclick="this.classList.toggle('active')">
                <h3>📈 Performance Metrics</h3>
                <div class="card-content">
                    <div id="metrics-content" class="loading">Loading...</div>
                </div>
            </div>
        </div>

        <!-- API Documentation -->
        <div class="api-docs">
            <h2>📚 API Endpoints</h2>
            <p>All endpoints return JSON. Use these to build integrations:</p>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/customers</strong> — List all customers
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/alerts</strong> — Get all alerts
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/alerts/&lt;customer_id&gt;</strong> — Get alerts for a customer
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/stats</strong> — Alert statistics
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/rules</strong> — All alert rules
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/status</strong> — System status
            </div>

            <div class="api-endpoint">
                <span class="badge get">GET</span>
                <strong>/api/metrics</strong> — Performance metrics
            </div>

            <h2 style="margin-top: 20px;">💡 Try These Links</h2>
            <div class="api-endpoint">
                <a href="/api/customers" target="_blank">GET /api/customers</a>
            </div>
            <div class="api-endpoint">
                <a href="/api/alerts/CUST001" target="_blank">GET /api/alerts/CUST001</a>
            </div>
            <div class="api-endpoint">
                <a href="/api/rules" target="_blank">GET /api/rules</a>
            </div>
        </div>

        <footer>
            <p>🚀 Smart Banking Notification AI Agent | MCP Server v1.0.0</p>
            <p>Documentation: See MCP_SERVER_GUIDE.md | API Reference: See MCP_TOOLS_REFERENCE.md</p>
        </footer>
    </div>

    <script>
        async function loadData() {
            // Load customers
            try {
                const custResp = await fetch('/api/customers');
                const custData = await custResp.json();
                document.getElementById('customers-content').innerHTML =
                    custData.data.customers.map(c => `
                        <div class="stat">
                            <span class="stat-label">${c.name}</span>
                            <span class="stat-value">₹${c.account_balance.toLocaleString()}</span>
                        </div>
                    `).join('');
            } catch (e) {
                document.getElementById('customers-content').innerHTML = '<div class="error">Error loading customers</div>';
            }

            // Load alerts
            try {
                const alertResp = await fetch('/api/alerts');
                const alertData = await alertResp.json();
                let alertsHtml = '';
                for (const customer of alertData.data.customers) {
                    alertsHtml += `<strong>${customer.customer_name}</strong><br>`;
                    for (const alert of customer.alerts) {
                        alertsHtml += `<div class="alert-item alert-${alert.category}">${alert.category}: ${alert.message}</div>`;
                    }
                }
                document.getElementById('alerts-content').innerHTML = alertsHtml || '<div class="loading">No alerts</div>';
            } catch (e) {
                document.getElementById('alerts-content').innerHTML = '<div class="error">Error loading alerts</div>';
            }

            // Load stats
            try {
                const statsResp = await fetch('/api/stats');
                const statsData = await statsResp.json();
                const s = statsData.data.stats;
                document.getElementById('stats-content').innerHTML = `
                    <div class="stat">
                        <span class="stat-label">Total Alerts</span>
                        <span class="stat-value">${s.total}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">🔴 Urgent</span>
                        <span class="stat-value">${s.urgent}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">🟠 Warnings</span>
                        <span class="stat-value">${s.warning}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">🔵 Info</span>
                        <span class="stat-value">${s.info}</span>
                    </div>
                `;
            } catch (e) {
                document.getElementById('stats-content').innerHTML = '<div class="error">Error loading stats</div>';
            }

            // Load rules
            try {
                const rulesResp = await fetch('/api/rules');
                const rulesData = await rulesResp.json();
                document.getElementById('rules-content').innerHTML =
                    rulesData.data.rules.slice(0, 3).map(r => `
                        <div class="stat">
                            <span class="stat-label">Rule ${r.rule_id}: ${r.name}</span>
                            <span class="stat-value">...</span>
                        </div>
                    `).join('') + '<p style="font-size: 12px; color: #999; margin-top: 10px;">+ See full rules at /api/rules</p>';
            } catch (e) {
                document.getElementById('rules-content').innerHTML = '<div class="error">Error loading rules</div>';
            }

            // Load status
            try {
                const statusResp = await fetch('/api/status');
                const statusData = await statusResp.json();
                const s = statusData.data;
                document.getElementById('status-content').innerHTML = `
                    <div class="stat">
                        <span class="stat-label">Agents</span>
                        <span class="stat-value">${s.agents_active}/${s.agents_total}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Skills Ready</span>
                        <span class="stat-value">${s.skills_ready}/${s.skills_total}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Tests Passing</span>
                        <span class="stat-value">${s.integration_tests}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Release</span>
                        <span class="stat-value">${s.release_status}</span>
                    </div>
                `;
            } catch (e) {
                document.getElementById('status-content').innerHTML = '<div class="error">Error loading status</div>';
            }

            // Load metrics
            try {
                const metricsResp = await fetch('/api/metrics');
                const metricsData = await metricsResp.json();
                const m = metricsData.data;
                document.getElementById('metrics-content').innerHTML = `
                    <div class="stat">
                        <span class="stat-label">Alert Gen</span>
                        <span class="stat-value">${m.alert_generation_ms}ms ${m.alert_generation_status}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Page Load</span>
                        <span class="stat-value">${m.page_load_ms}ms ${m.page_load_status}</span>
                    </div>
                    <div class="stat">
                        <span class="stat-label">Data Valid</span>
                        <span class="stat-value">${m.data_validation_pct}% ${m.data_validation_status}</span>
                    </div>
                `;
            } catch (e) {
                document.getElementById('metrics-content').innerHTML = '<div class="error">Error loading metrics</div>';
            }
        }

        // Load data on page load
        window.addEventListener('load', loadData);

        // Refresh every 30 seconds
        setInterval(loadData, 30000);
    </script>
</body>
</html>
"""


@app.route('/')
def dashboard():
    """Serve the web dashboard."""
    return render_template_string(DASHBOARD_HTML)


@app.route('/api/customers', methods=['GET'])
def api_customers():
    """Get all customers."""
    result = execute_tool('get_customer_list', {})
    return jsonify(result)


@app.route('/api/alerts', methods=['GET'])
def api_alerts():
    """Get all alerts or alerts for a specific customer."""
    customer_id = request.args.get('customer_id', '')
    result = execute_tool('get_customer_alerts', {'customer_id': customer_id} if customer_id else {})
    return jsonify(result)


@app.route('/api/alerts/<customer_id>', methods=['GET'])
def api_alerts_customer(customer_id):
    """Get alerts for a specific customer."""
    result = execute_tool('get_customer_alerts', {'customer_id': customer_id})
    return jsonify(result)


@app.route('/api/stats', methods=['GET'])
def api_stats():
    """Get alert statistics."""
    customer_id = request.args.get('customer_id', '')
    result = execute_tool('get_alert_stats', {'customer_id': customer_id} if customer_id else {})
    return jsonify(result)


@app.route('/api/rules', methods=['GET'])
def api_rules():
    """Get all alert rules."""
    result = execute_tool('get_alert_rules', {})
    return jsonify(result)


@app.route('/api/status', methods=['GET'])
def api_status():
    """Get system status."""
    result = execute_tool('get_system_status', {})
    return jsonify(result)


@app.route('/api/metrics', methods=['GET'])
def api_metrics():
    """Get performance metrics."""
    result = execute_tool('get_metrics', {})
    return jsonify(result)


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat() + 'Z',
        'version': '1.0.0'
    })


if __name__ == '__main__':
    print("=" * 80)
    print("🚀 MCP HTTP Server Starting")
    print("=" * 80)
    print()
    print("📍 Browser Dashboard: http://localhost:5000")
    print()
    print("🔗 API Endpoints:")
    print("   GET http://localhost:5000/api/customers")
    print("   GET http://localhost:5000/api/alerts")
    print("   GET http://localhost:5000/api/alerts/CUST001")
    print("   GET http://localhost:5000/api/stats")
    print("   GET http://localhost:5000/api/rules")
    print("   GET http://localhost:5000/api/status")
    print("   GET http://localhost:5000/api/metrics")
    print()
    print("✅ Server running on http://localhost:5000")
    print("   Press CTRL+C to stop")
    print()
    print("=" * 80)

    app.run(host='0.0.0.0', port=5000, debug=False)
