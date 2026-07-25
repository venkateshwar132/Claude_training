#!/usr/bin/env python3
"""
K6 Results Web Server
Serves K6 test results with a web UI
"""

from flask import Flask, render_template_string, jsonify, request
import json
import os
import subprocess
from datetime import datetime
import time

app = Flask(__name__)

# Store test results
test_results = {}
test_history = []

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>K6 Load Test Dashboard</title>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: #333;
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 1400px;
            margin: 0 auto;
        }
        header {
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        h1 {
            color: #667eea;
            margin-bottom: 10px;
        }
        .status-badge {
            display: inline-block;
            padding: 8px 16px;
            background: #10b981;
            color: white;
            border-radius: 20px;
            font-weight: bold;
            font-size: 12px;
            margin-top: 10px;
        }
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .metric-card {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-left: 4px solid #667eea;
        }
        .metric-value {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
            margin: 10px 0;
        }
        .metric-label {
            color: #666;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .metric-unit {
            color: #999;
            font-size: 14px;
            margin-left: 5px;
        }
        .charts-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        .chart-container {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .chart-container h3 {
            margin-bottom: 15px;
            color: #333;
            font-size: 18px;
        }
        .controls {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        .control-group {
            margin-bottom: 15px;
        }
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: bold;
            color: #333;
        }
        input, select {
            width: 100%;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 5px;
            font-size: 14px;
        }
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-weight: bold;
            font-size: 14px;
            margin-top: 10px;
        }
        button:hover {
            opacity: 0.9;
        }
        .history {
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .history-item {
            padding: 15px;
            border-bottom: 1px solid #eee;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .history-item:last-child {
            border-bottom: none;
        }
        .history-info {
            flex: 1;
        }
        .history-time {
            color: #999;
            font-size: 12px;
        }
        .history-status {
            padding: 5px 10px;
            background: #10b981;
            color: white;
            border-radius: 5px;
            font-size: 12px;
            font-weight: bold;
        }
        .no-data {
            text-align: center;
            padding: 40px;
            color: #999;
        }
        .status-pass { color: #10b981; }
        .status-warn { color: #f59e0b; }
        .status-fail { color: #ef4444; }
        footer {
            text-align: center;
            color: white;
            margin-top: 40px;
            padding: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🚀 K6 Load Test Dashboard</h1>
            <p>Real-time load testing and performance monitoring</p>
            <div class="status-badge">✅ READY TO RUN</div>
        </header>

        <div class="controls">
            <h2>Quick Start K6 Tests</h2>
            <div class="control-group">
                <label for="test-type">Test Scenario:</label>
                <select id="test-type" onchange="updateCommand()">
                    <option value="light">Light Load (10 VUs, 30s)</option>
                    <option value="normal" selected>Normal Load (50 VUs, 120s)</option>
                    <option value="peak">Peak Load (100 VUs, 300s)</option>
                    <option value="stress">Stress Load (200 VUs, 180s)</option>
                </select>
            </div>
            <div class="control-group">
                <label>Command to Run:</label>
                <div style="background: #f5f5f5; padding: 15px; border-radius: 5px; font-family: monospace; word-break: break-all;" id="command-display">
                    k6 run load_test_k6.js
                </div>
            </div>
            <button onclick="copyCommand()">📋 Copy Command</button>
            <button onclick="runTestInBackground()" style="background: #10b981; margin-left: 10px;">▶️ Run Test</button>
        </div>

        <div class="metrics-grid" id="metrics">
            <div class="no-data">No test data yet. Run a K6 test to see results.</div>
        </div>

        <div class="charts-grid" id="charts"></div>

        <div class="history">
            <h2>📋 Test History</h2>
            <div id="history-list" class="no-data">No test history yet.</div>
        </div>

        <footer>
            <p>K6 Load Testing Dashboard | Smart Banking Agent Performance Testing</p>
            <p style="font-size: 12px; margin-top: 10px;">
                <a href="http://localhost:8501" style="color: white; text-decoration: none;">← Back to Dashboard</a> |
                <a href="http://localhost:8502" style="color: white; text-decoration: none;">Python Load Test Dashboard →</a>
            </p>
        </footer>
    </div>

    <script>
        const commands = {
            light: 'k6 run load_test_k6.js --vus 10 --duration 30s',
            normal: 'k6 run load_test_k6.js --vus 50 --duration 120s',
            peak: 'k6 run load_test_k6.js --vus 100 --duration 300s',
            stress: 'k6 run load_test_k6.js --vus 200 --duration 180s'
        };

        function updateCommand() {
            const testType = document.getElementById('test-type').value;
            document.getElementById('command-display').textContent = commands[testType];
        }

        function copyCommand() {
            const command = document.getElementById('command-display').textContent;
            navigator.clipboard.writeText(command).then(() => {
                alert('Command copied to clipboard!');
            });
        }

        function runTestInBackground() {
            const testType = document.getElementById('test-type').value;
            const command = commands[testType];

            fetch('/api/run-test', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({command: command})
            }).then(r => r.json()).then(data => {
                alert('Test started! Check back in a moment for results.');
                setTimeout(loadResults, 2000);
            });
        }

        function loadResults() {
            fetch('/api/results').then(r => r.json()).then(data => {
                if (data.latest) {
                    displayMetrics(data.latest);
                    displayCharts(data.latest);
                }
                if (data.history) {
                    displayHistory(data.history);
                }
            });
        }

        function displayMetrics(data) {
            const metrics = document.getElementById('metrics');
            const m = data.metrics;

            metrics.innerHTML = `
                <div class="metric-card">
                    <div class="metric-label">Total Requests</div>
                    <div class="metric-value">${(m.total_requests || 0).toLocaleString()}</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Error Rate</div>
                    <div class="metric-value ${m.error_rate < 0.1 ? 'status-pass' : 'status-fail'}">${(m.error_rate || 0).toFixed(2)}%</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">P95 Response Time</div>
                    <div class="metric-value">${(m.p95 || 0).toFixed(0)}<span class="metric-unit">ms</span></div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Throughput (RPS)</div>
                    <div class="metric-value">${(m.rps || 0).toFixed(1)}<span class="metric-unit">req/s</span></div>
                </div>
            `;
        }

        function displayCharts(data) {
            // Charts would be populated here with Plotly
            document.getElementById('charts').innerHTML = '<div class="no-data">Charts loading...</div>';
        }

        function displayHistory(history) {
            const list = document.getElementById('history-list');
            if (history.length === 0) {
                list.innerHTML = '<div class="no-data">No test history yet.</div>';
                return;
            }

            list.innerHTML = history.slice(-5).reverse().map(h => `
                <div class="history-item">
                    <div class="history-info">
                        <strong>${h.timestamp}</strong>
                        <div class="history-time">${h.vus} VUs | ${h.duration} | ${h.requests} requests</div>
                    </div>
                    <div class="history-status">${h.status}</div>
                </div>
            `).join('');
        }

        // Load results every 5 seconds
        loadResults();
        setInterval(loadResults, 5000);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/results')
def get_results():
    """Get test results"""
    results_file = 'load-test-results.json'
    latest = None

    if os.path.exists(results_file):
        try:
            with open(results_file, 'r') as f:
                latest = json.load(f)
        except:
            pass

    return jsonify({
        'latest': latest,
        'history': test_history[-20:] if test_history else []
    })

@app.route('/api/run-test', methods=['POST'])
def run_test():
    """Run a K6 test"""
    data = request.json
    command = data.get('command', 'k6 run load_test_k6.js')

    # Run test in background
    try:
        process = subprocess.Popen(
            command.split(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        # Record in history
        test_history.append({
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'command': command,
            'status': 'Running',
            'vus': '50',
            'duration': '120s',
            'requests': 'pending'
        })

        return jsonify({'status': 'started', 'message': 'Test started'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/api/commands')
def get_commands():
    """Get available test commands"""
    return jsonify({
        'commands': {
            'light': 'k6 run load_test_k6.js --vus 10 --duration 30s',
            'normal': 'k6 run load_test_k6.js --vus 50 --duration 120s',
            'peak': 'k6 run load_test_k6.js --vus 100 --duration 300s',
            'stress': 'k6 run load_test_k6.js --vus 200 --duration 180s'
        }
    })

@app.route('/api/health')
def health():
    """Health check"""
    return jsonify({'status': 'ok', 'k6_version': 'v1.1.0'})

if __name__ == '__main__':
    print("🚀 K6 Dashboard Server starting...")
    print("📊 Access at: http://localhost:5000")
    print("💡 TIP: Run tests from terminal while dashboard monitors results")
    app.run(debug=False, host='0.0.0.0', port=5000)
