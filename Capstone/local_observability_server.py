#!/usr/bin/env python3
"""
Standalone Local Observability Server - No Docker Required
Runs Grafana-like dashboard, metrics collection, traces, and logs locally
"""

import json
import os
import sys
import time
import threading
import sqlite3
from datetime import datetime, timedelta
from collections import defaultdict
from typing import Dict, List, Any

try:
    from flask import Flask, render_template_string, jsonify, request
except ImportError:
    print("Installing Flask...")
    os.system("pip install flask -q")
    from flask import Flask, render_template_string, jsonify, request


# ============================================================================
# METRICS STORAGE (In-Memory + SQLite)
# ============================================================================

class MetricsStore:
    def __init__(self, db_path="observability.db"):
        self.db_path = db_path
        self.in_memory_metrics = defaultdict(list)
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME,
                metric_name TEXT,
                value REAL,
                tags TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS traces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trace_id TEXT UNIQUE,
                span_name TEXT,
                start_time DATETIME,
                duration_ms REAL,
                status TEXT,
                attributes TEXT
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp DATETIME,
                level TEXT,
                message TEXT,
                trace_id TEXT
            )
        """)
        conn.commit()
        conn.close()

    def record_metric(self, metric_name: str, value: float, tags: Dict = None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO metrics (timestamp, metric_name, value, tags) VALUES (?, ?, ?, ?)",
            (datetime.now(), metric_name, value, json.dumps(tags or {}))
        )
        conn.commit()
        conn.close()

    def record_trace(self, trace_id: str, span_name: str, duration_ms: float,
                     status: str = "OK", attributes: Dict = None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO traces (trace_id, span_name, start_time, duration_ms, status, attributes) VALUES (?, ?, ?, ?, ?, ?)",
            (trace_id, span_name, datetime.now(), duration_ms, status, json.dumps(attributes or {}))
        )
        conn.commit()
        conn.close()

    def record_log(self, level: str, message: str, trace_id: str = None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO logs (timestamp, level, message, trace_id) VALUES (?, ?, ?, ?)",
            (datetime.now(), level, message, trace_id)
        )
        conn.commit()
        conn.close()

    def get_metrics(self, metric_name: str, hours: int = 1) -> List[Dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cutoff_time = datetime.now() - timedelta(hours=hours)
        cursor.execute(
            "SELECT timestamp, value, tags FROM metrics WHERE metric_name = ? AND timestamp > ? ORDER BY timestamp DESC LIMIT 1000",
            (metric_name, cutoff_time)
        )
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "timestamp": row[0],
                "value": row[1],
                "tags": json.loads(row[2]) if row[2] else {}
            }
            for row in rows
        ]

    def get_traces(self, limit: int = 100) -> List[Dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT trace_id, span_name, start_time, duration_ms, status, attributes FROM traces ORDER BY start_time DESC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "trace_id": row[0],
                "span_name": row[1],
                "start_time": row[2],
                "duration_ms": row[3],
                "status": row[4],
                "attributes": json.loads(row[5]) if row[5] else {}
            }
            for row in rows
        ]

    def get_logs(self, limit: int = 100) -> List[Dict]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT timestamp, level, message, trace_id FROM logs ORDER BY timestamp DESC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "timestamp": row[0],
                "level": row[1],
                "message": row[2],
                "trace_id": row[3]
            }
            for row in rows
        ]

    def get_summary(self) -> Dict:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Get metric counts
        cursor.execute("SELECT COUNT(*) FROM metrics")
        metric_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM traces")
        trace_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM logs")
        log_count = cursor.fetchone()[0]

        # Get latest metrics
        cursor.execute("SELECT metric_name, value FROM metrics ORDER BY timestamp DESC LIMIT 5")
        latest_metrics = cursor.fetchall()

        conn.close()

        return {
            "metric_count": metric_count,
            "trace_count": trace_count,
            "log_count": log_count,
            "latest_metrics": dict(latest_metrics)
        }


# ============================================================================
# BANKING AGENT INTEGRATION
# ============================================================================

def generate_sample_telemetry(metrics_store: MetricsStore):
    """Generate sample telemetry data from banking agent"""
    from banking_agent_instrumented import generate_dashboard_data_instrumented

    print("📊 Generating sample telemetry...")
    try:
        start = time.time()
        data = generate_dashboard_data_instrumented()
        duration = (time.time() - start) * 1000

        # Record metrics
        total_alerts = sum(len(alerts) for alerts in data["alerts_by_customer"].values())
        metrics_store.record_metric("banking_alerts_generated_total", total_alerts)
        metrics_store.record_metric("banking_alert_generation_duration_seconds", duration / 1000)
        metrics_store.record_metric("banking_customers_monitored", len(data["customers"]))

        # Record trace
        import uuid
        trace_id = str(uuid.uuid4())
        metrics_store.record_trace(
            trace_id,
            "generate_dashboard_data",
            duration,
            "OK",
            {"customers": len(data["customers"]), "alerts": total_alerts}
        )

        # Record log
        metrics_store.record_log("INFO", f"Generated {total_alerts} alerts for {len(data['customers'])} customers", trace_id)

        print(f"✅ Generated {total_alerts} alerts in {duration:.0f}ms")
        return True
    except Exception as e:
        metrics_store.record_log("ERROR", str(e))
        print(f"❌ Error: {e}")
        return False


# ============================================================================
# FLASK WEB SERVER
# ============================================================================

def create_app(metrics_store: MetricsStore):
    app = Flask(__name__)

    # HTML Templates
    DASHBOARD_TEMPLATE = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Banking Alerts Dashboard</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: #f5f5f5; }
            .header { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; }
            .container { max-width: 1400px; margin: 0 auto; padding: 20px; }
            .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px; margin-bottom: 30px; }
            .card { background: white; border-radius: 8px; padding: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
            .stat-value { font-size: 2.5em; font-weight: bold; color: #667eea; margin: 10px 0; }
            .stat-label { color: #666; font-size: 0.9em; }
            h2 { margin: 20px 0 10px 0; color: #333; }
            .table { width: 100%; border-collapse: collapse; margin-top: 10px; }
            .table th, .table td { padding: 10px; text-align: left; border-bottom: 1px solid #eee; }
            .table th { background: #f9f9f9; font-weight: 600; }
            .badge { display: inline-block; padding: 4px 8px; border-radius: 4px; font-size: 0.8em; }
            .badge-ok { background: #d4edda; color: #155724; }
            .badge-error { background: #f8d7da; color: #721c24; }
            .badge-info { background: #d1ecf1; color: #0c5460; }
            .refresh { text-align: right; margin: 20px 0; }
            button { background: #667eea; color: white; border: none; padding: 10px 20px; border-radius: 4px; cursor: pointer; }
            button:hover { background: #5568d3; }
            .nav { background: white; padding: 15px; margin-bottom: 20px; border-radius: 8px; }
            .nav a { margin-right: 20px; color: #667eea; text-decoration: none; }
            .nav a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🏦 Banking Alerts Dashboard - Local Observability</h1>
            <p>No Docker Required • Pure Python • Local SQLite</p>
        </div>

        <div class="container">
            <div class="nav">
                <a href="/">📊 Dashboard</a>
                <a href="/traces">🔍 Traces</a>
                <a href="/logs">📝 Logs</a>
                <a href="/api/generate">🔄 Generate Sample Data</a>
            </div>

            <div class="refresh">
                <button onclick="location.reload()">🔄 Refresh</button>
            </div>

            <div class="grid">
                <div class="card">
                    <div class="stat-label">Total Alerts</div>
                    <div class="stat-value" id="total-alerts">0</div>
                </div>
                <div class="card">
                    <div class="stat-label">Customers Monitored</div>
                    <div class="stat-value" id="customers">0</div>
                </div>
                <div class="card">
                    <div class="stat-label">Avg Latency (ms)</div>
                    <div class="stat-value" id="latency">0</div>
                </div>
                <div class="card">
                    <div class="stat-label">Total Traces</div>
                    <div class="stat-value" id="traces">0</div>
                </div>
            </div>

            <div class="card">
                <h2>📈 Recent Metrics</h2>
                <table class="table">
                    <thead>
                        <tr>
                            <th>Metric</th>
                            <th>Value</th>
                            <th>Timestamp</th>
                        </tr>
                    </thead>
                    <tbody id="metrics-table">
                        <tr><td colspan="3">Loading...</td></tr>
                    </tbody>
                </table>
            </div>

            <div class="card">
                <h2>🔍 Recent Traces</h2>
                <table class="table">
                    <thead>
                        <tr>
                            <th>Trace ID</th>
                            <th>Span</th>
                            <th>Duration (ms)</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody id="traces-table">
                        <tr><td colspan="4">Loading...</td></tr>
                    </tbody>
                </table>
            </div>

            <div class="card">
                <h2>📝 Recent Logs</h2>
                <table class="table">
                    <thead>
                        <tr>
                            <th>Level</th>
                            <th>Message</th>
                            <th>Timestamp</th>
                        </tr>
                    </thead>
                    <tbody id="logs-table">
                        <tr><td colspan="3">Loading...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

        <script>
            function updateDashboard() {
                fetch('/api/summary')
                    .then(r => r.json())
                    .then(data => {
                        document.getElementById('total-alerts').textContent = data.metric_count;
                        document.getElementById('customers').textContent = data.latest_metrics.banking_customers_monitored || 0;
                        document.getElementById('latency').textContent = (data.latest_metrics.banking_alert_generation_duration_seconds * 1000 || 0).toFixed(0);
                        document.getElementById('traces').textContent = data.trace_count;
                    });

                fetch('/api/metrics')
                    .then(r => r.json())
                    .then(data => {
                        let html = '';
                        data.forEach(m => {
                            html += `<tr><td>${m.name}</td><td>${m.value.toFixed(2)}</td><td>${new Date(m.timestamp).toLocaleString()}</td></tr>`;
                        });
                        document.getElementById('metrics-table').innerHTML = html || '<tr><td colspan="3">No data</td></tr>';
                    });

                fetch('/api/traces')
                    .then(r => r.json())
                    .then(data => {
                        let html = '';
                        data.forEach(t => {
                            html += `<tr><td>${t.trace_id.substring(0, 8)}</td><td>${t.span_name}</td><td>${t.duration_ms.toFixed(0)}</td><td><span class="badge badge-${t.status.toLowerCase()}">${t.status}</span></td></tr>`;
                        });
                        document.getElementById('traces-table').innerHTML = html || '<tr><td colspan="4">No data</td></tr>';
                    });

                fetch('/api/logs')
                    .then(r => r.json())
                    .then(data => {
                        let html = '';
                        data.forEach(l => {
                            let badgeClass = l.level === 'ERROR' ? 'badge-error' : l.level === 'INFO' ? 'badge-info' : 'badge-ok';
                            html += `<tr><td><span class="badge ${badgeClass}">${l.level}</span></td><td>${l.message}</td><td>${new Date(l.timestamp).toLocaleString()}</td></tr>`;
                        });
                        document.getElementById('logs-table').innerHTML = html || '<tr><td colspan="3">No data</td></tr>';
                    });
            }

            updateDashboard();
            setInterval(updateDashboard, 5000);
        </script>
    </body>
    </html>
    """

    # Routes
    @app.route("/")
    def dashboard():
        return render_template_string(DASHBOARD_TEMPLATE)

    @app.route("/api/summary")
    def api_summary():
        summary = metrics_store.get_summary()
        return jsonify(summary)

    @app.route("/api/metrics")
    def api_metrics():
        metrics = []
        for metric_name in ["banking_alerts_generated_total", "banking_alert_generation_duration_seconds", "banking_customers_monitored"]:
            data = metrics_store.get_metrics(metric_name, hours=24)
            if data:
                metrics.append({
                    "name": metric_name,
                    "value": data[0]["value"],
                    "timestamp": data[0]["timestamp"]
                })
        return jsonify(metrics)

    @app.route("/api/traces")
    def api_traces():
        traces = metrics_store.get_traces(limit=20)
        return jsonify(traces)

    @app.route("/api/logs")
    def api_logs():
        logs = metrics_store.get_logs(limit=20)
        return jsonify(logs)

    @app.route("/api/generate")
    def api_generate():
        success = generate_sample_telemetry(metrics_store)
        return jsonify({"success": success, "message": "Sample telemetry generated"})

    @app.route("/traces")
    def traces_page():
        traces = metrics_store.get_traces(limit=100)
        traces_html = "<br>".join([f"<div style='padding:10px; background:#f9f9f9; margin:5px 0;'><strong>{t['trace_id'][:8]}</strong> - {t['span_name']} ({t['duration_ms']:.0f}ms)</div>" for t in traces])
        return f"""
        <!DOCTYPE html>
        <html>
        <head><title>Traces</title><style>body{{ font-family: system-ui; padding: 20px; }}</style></head>
        <body>
            <h1>🔍 Distributed Traces</h1>
            <a href="/">← Back to Dashboard</a>
            <div style="margin-top:20px;">
                {traces_html or "No traces yet"}
            </div>
        </body>
        </html>
        """

    @app.route("/logs")
    def logs_page():
        logs = metrics_store.get_logs(limit=100)
        logs_html = "<br>".join([f"<div style='padding:10px; background:#f9f9f9; margin:5px 0;'><span style='color:red;'>[{l['level']}]</span> {l['message']}</div>" for l in logs])
        return f"""
        <!DOCTYPE html>
        <html>
        <head><title>Logs</title><style>body{{ font-family: system-ui; padding: 20px; }}</style></head>
        <body>
            <h1>📝 Logs</h1>
            <a href="/">← Back to Dashboard</a>
            <div style="margin-top:20px;">
                {logs_html or "No logs yet"}
            </div>
        </body>
        </html>
        """

    return app


# ============================================================================
# MAIN
# ============================================================================

def main():
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║   Local Observability Server - No Docker Required             ║")
    print("║   Smart Banking Notification Agent Dashboard                  ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    print()

    # Initialize metrics store
    metrics_store = MetricsStore()

    # Create Flask app
    app = create_app(metrics_store)

    print("✅ Server initialized")
    print()
    print("🌐 Access Dashboard:")
    print("   👉 http://localhost:5000")
    print()
    print("📊 Available Endpoints:")
    print("   / ...................... Main dashboard")
    print("   /traces ................ Traces viewer")
    print("   /logs .................. Logs viewer")
    print("   /api/summary ........... JSON summary")
    print("   /api/metrics ........... JSON metrics")
    print("   /api/traces ............ JSON traces")
    print("   /api/logs .............. JSON logs")
    print("   /api/generate .......... Generate sample data")
    print()
    print("📝 Database: observability.db")
    print()
    print("Press Ctrl+C to stop")
    print()

    # Run server
    try:
        app.run(host="0.0.0.0", port=5000, debug=False)
    except KeyboardInterrupt:
        print("\n✋ Server stopped")
        sys.exit(0)


if __name__ == "__main__":
    main()
