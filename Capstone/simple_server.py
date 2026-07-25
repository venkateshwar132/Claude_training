#!/usr/bin/env python3
"""Enhanced HTTP server with Dashboard and Charts for Banking Agent"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from banking_agent import generate_sample_customers, generate_alerts

class DashboardHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            # Generate data
            customers = generate_sample_customers()
            all_alerts = []
            customer_alerts = {}
            counts = {'urgent': 0, 'warning': 0, 'info': 0}
            
            for c in customers:
                customer_alerts[c.name] = 0
                alerts = generate_alerts(c)
                for a in alerts:
                    if a:
                        alert_data = {
                            'customer': c.name,
                            'category': a.category,
                            'message': a.message,
                            'amount': a.amount,
                            'days_until': a.days_until
                        }
                        all_alerts.append(alert_data)
                        customer_alerts[c.name] += 1
                        category_key = a.category.lower()
                        if category_key in counts:
                            counts[category_key] += 1
            
            total = len(all_alerts)
            
            # Prepare chart data
            alert_labels = list(customer_alerts.keys())
            alert_values = list(customer_alerts.values())
            
            html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Smart Banking Alerts Dashboard</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ 
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        .container {{ max-width: 1400px; margin: 0 auto; }}
        .header {{
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }}
        .header h1 {{ color: #667eea; margin-bottom: 10px; font-size: 2.5em; }}
        .header p {{ color: #666; font-size: 1.1em; }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.3s ease;
        }}
        .stat-card:hover {{ transform: translateY(-5px); }}
        .stat-value {{
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }}
        .stat-label {{ color: #666; font-size: 0.95em; text-transform: uppercase; letter-spacing: 1px; }}
        
        .stat-total .stat-value {{ color: #667eea; }}
        .stat-urgent .stat-value {{ color: #ef4444; }}
        .stat-warning .stat-value {{ color: #f97316; }}
        .stat-info .stat-value {{ color: #3b82f6; }}
        
        .charts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .chart-container {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .chart-title {{
            font-size: 1.3em;
            color: #333;
            margin-bottom: 20px;
            font-weight: 600;
        }}
        
        .alerts-section {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        .alerts-title {{
            font-size: 1.5em;
            color: #333;
            margin-bottom: 20px;
            font-weight: 600;
        }}
        .alerts-container {{
            max-height: 500px;
            overflow-y: auto;
        }}
        .alert {{
            padding: 15px;
            margin: 10px 0;
            border-left: 5px solid #999;
            background: #f9f9f9;
            border-radius: 6px;
            transition: all 0.3s ease;
        }}
        .alert:hover {{ box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .alert.urgent {{ border-left-color: #ef4444; background: #fee2e2; }}
        .alert.warning {{ border-left-color: #f97316; background: #ffedd5; }}
        .alert.info {{ border-left-color: #3b82f6; background: #eff6ff; }}
        
        .alert-customer {{
            font-weight: bold;
            color: #333;
            font-size: 1.05em;
        }}
        .alert-message {{
            margin-top: 8px;
            color: #555;
            font-size: 0.95em;
        }}
        
        .footer {{
            text-align: center;
            margin-top: 40px;
            color: white;
            font-size: 0.9em;
        }}
        .api-link {{
            text-align: center;
            margin-top: 20px;
        }}
        .api-link a {{
            background: white;
            color: #667eea;
            padding: 10px 20px;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 600;
            display: inline-block;
            transition: all 0.3s ease;
        }}
        .api-link a:hover {{
            transform: scale(1.05);
            box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🏦 Smart Banking Notification AI Agent</h1>
            <p>Real-time intelligent banking alerts dashboard | {len(customers)} customers monitored</p>
        </div>
        
        <!-- Stats Grid -->
        <div class="stats-grid">
            <div class="stat-card stat-total">
                <div class="stat-label">Total Alerts</div>
                <div class="stat-value">{total}</div>
                <p style="color: #999; font-size: 0.85em;">Active notifications</p>
            </div>
            <div class="stat-card stat-urgent">
                <div class="stat-label">Urgent</div>
                <div class="stat-value">{counts['urgent']}</div>
                <p style="color: #999; font-size: 0.85em;">High priority</p>
            </div>
            <div class="stat-card stat-warning">
                <div class="stat-label">Warnings</div>
                <div class="stat-value">{counts['warning']}</div>
                <p style="color: #999; font-size: 0.85em;">Medium priority</p>
            </div>
            <div class="stat-card stat-info">
                <div class="stat-label">Info</div>
                <div class="stat-value">{counts['info']}</div>
                <p style="color: #999; font-size: 0.85em;">Low priority</p>
            </div>
        </div>
        
        <!-- Charts Grid -->
        <div class="charts-grid">
            <!-- Category Distribution Pie Chart -->
            <div class="chart-container">
                <div class="chart-title">📊 Alert Distribution by Category</div>
                <canvas id="categoryChart"></canvas>
            </div>
            
            <!-- Customer Alerts Bar Chart -->
            <div class="chart-container">
                <div class="chart-title">👥 Alerts by Customer</div>
                <canvas id="customerChart"></canvas>
            </div>
        </div>
        
        <!-- Alerts Section -->
        <div class="alerts-section">
            <div class="alerts-title">🔔 Current Active Alerts</div>
            <div class="alerts-container">
                {chr(10).join([f'<div class="alert {a["category"].lower()}"><span class="alert-customer">👤 {a["customer"]}</span><span class="alert-message">{a["message"]}</span></div>' for a in all_alerts]) if all_alerts else '<p style="color: #999; text-align: center; padding: 20px;">No alerts at this time ✓</p>'}
            </div>
        </div>
        
        <!-- API Link -->
        <div class="api-link">
            <a href="/api/alerts">📡 View JSON API</a>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <p>Smart Banking Notification System v2.0 | Enhanced Dashboard with Real-time Visualizations</p>
        </div>
    </div>
    
    <script>
        // Category Distribution Chart
        const categoryCtx = document.getElementById('categoryChart').getContext('2d');
        new Chart(categoryCtx, {{
            type: 'doughnut',
            data: {{
                labels: ['Urgent', 'Warnings', 'Info'],
                datasets: [{{
                    data: [{counts['urgent']}, {counts['warning']}, {counts['info']}],
                    backgroundColor: ['#ef4444', '#f97316', '#3b82f6'],
                    borderColor: ['#dc2626', '#ea580c', '#2563eb'],
                    borderWidth: 2
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{
                    legend: {{
                        position: 'bottom',
                        labels: {{ padding: 15, font: {{ size: 12 }} }}
                    }}
                }}
            }}
        }});
        
        // Customer Alerts Bar Chart
        const customerCtx = document.getElementById('customerChart').getContext('2d');
        new Chart(customerCtx, {{
            type: 'bar',
            data: {{
                labels: {json.dumps(alert_labels)},
                datasets: [{{
                    label: 'Number of Alerts',
                    data: {json.dumps(alert_values)},
                    backgroundColor: '#667eea',
                    borderColor: '#5568d3',
                    borderWidth: 2,
                    borderRadius: 6,
                    hoverBackgroundColor: '#764ba2'
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: true,
                plugins: {{
                    legend: {{
                        display: false
                    }}
                }},
                scales: {{
                    y: {{
                        beginAtZero: true,
                        ticks: {{ stepSize: 1 }},
                        grid: {{ color: 'rgba(0,0,0,0.05)' }}
                    }},
                    x: {{
                        grid: {{ display: false }}
                    }}
                }}
            }}
        }});
    </script>
</body>
</html>
            """
            self.wfile.write(html.encode())
            
        elif self.path == '/api/alerts':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            
            customers = generate_sample_customers()
            all_alerts = []
            for c in customers:
                alerts = generate_alerts(c)
                for a in alerts:
                    if a:
                        all_alerts.append({
                            'customer': c.name,
                            'category': a.category,
                            'message': a.message,
                            'amount': a.amount,
                            'days_until': a.days_until
                        })
            
            self.wfile.write(json.dumps({'alerts': all_alerts, 'total': len(all_alerts)}, indent=2).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        pass  # Suppress logging

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8501), DashboardHandler)
    print('✓ Enhanced Dashboard running at http://localhost:8501')
    print('✓ With interactive charts and visualizations')
    print('✓ API: http://localhost:8501/api/alerts')
    server.serve_forever()
