# MCP Integration Examples

**Practical examples for using the banking agent MCP server with different clients.**

---

## 1. Python Script Integration

### Basic Usage

```python
from mcp_client import MCPClient

# Initialize client
client = MCPClient()

# Get alerts for Raj Kumar
alerts = client.call_tool("get_customer_alerts", customer_id="CUST001")

if alerts.get("success"):
    data = alerts["data"]
    print(f"Customer: {data['customer_name']}")
    print(f"Total alerts: {data['total_alerts']}")
    
    for alert in data["alerts"]:
        print(f"  [{alert['category']}] {alert['message']}")
```

### Check System Health

```python
from mcp_client import MCPClient

client = MCPClient()

# Check if system is healthy
status = client.call_tool("get_system_status")
data = status["data"]

if "APPROVED" in data["release_status"]:
    print("✅ System is production-ready!")
else:
    print("⚠️ System needs review")

# Check metrics
metrics = client.call_tool("get_metrics")
for key, value in metrics["data"].items():
    if "status" in key:
        print(f"  {key}: {value}")
```

### Build a Report

```python
from mcp_client import MCPClient
import json

client = MCPClient()

# Gather comprehensive report
report = {
    "customers": client.call_tool("get_customer_list")["data"],
    "alert_stats": client.call_tool("get_alert_stats")["data"],
    "system_status": client.call_tool("get_system_status")["data"],
    "metrics": client.call_tool("get_metrics")["data"],
    "rules": client.call_tool("get_alert_rules")["data"]
}

# Save report
with open("system_report.json", "w") as f:
    json.dump(report, f, indent=2)

print("✅ Report saved to system_report.json")
```

---

## 2. Claude IDE Integration

### Step 1: Configure Settings

Edit `~/.claude/settings.json`:

```json
{
  "mcpServers": [
    {
      "name": "banking-agent-orchestrator",
      "command": "python3",
      "args": ["/home/labuser/Capstone/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/home/labuser/Capstone"
      }
    }
  ]
}
```

### Step 2: Restart Claude IDE

Close and reopen Claude IDE. The MCP server will auto-start.

### Step 3: Use in Chat

**Example conversation:**

```
You: "What alerts does Raj Kumar have?"

Claude: I'll check the banking system for Raj Kumar's alerts.
[Claude uses get_customer_alerts(customer_id="CUST001")]

Result: Raj Kumar has 6 alerts:
- 🟠 High credit card usage: 78.0% of limit
- 🔵 High spending detected: ₹6,700 in recent transactions
...
```

**More examples:**

```
You: "Show me which customer has the most urgent alerts"
Claude: [Uses get_customer_alerts() for all, analyzes results]

You: "What are our system health metrics?"
Claude: [Calls get_metrics(), returns performance stats]

You: "List all alert rules and their triggers"
Claude: [Calls get_alert_rules(), displays all 7 rules]

You: "Is the system ready for production?"
Claude: [Calls get_system_status(), checks release_status]
```

---

## 3. VS Code Copilot Integration

### Step 1: Install MCP Extension

In VS Code, install the "Model Context Protocol" extension.

### Step 2: Configure `.vscode/settings.json`

```json
{
  "mcp.servers": {
    "banking-agent-orchestrator": {
      "command": "python3",
      "args": ["/home/labuser/Capstone/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/home/labuser/Capstone"
      },
      "cwd": "/home/labuser/Capstone"
    }
  }
}
```

### Step 3: Use in Copilot Chat

Open VS Code's Chat view (Cmd+I or Ctrl+I):

```
@banking-agent-orchestrator What's the status of our alerts?
→ Copilot calls get_system_status() and summarizes

@banking-agent-orchestrator Show me Amit Patel's financial metrics
→ Copilot calls get_customer_alerts(customer_id="CUST003")

I want to validate the alert rules before deployment
@banking-agent-orchestrator List all rules with their impacts
→ Copilot calls get_alert_rules() for reference
```

---

## 4. Web Dashboard (Node.js/Frontend)

### Connect to MCP Server

```javascript
// backend/server.js
const { spawn } = require('child_process');
const express = require('express');
const app = express();

// Start MCP server as subprocess
const mcpServer = spawn('python3', [
  '/home/labuser/Capstone/mcp_server.py'
]);

// Wrapper that talks to MCP server
async function callMCPTool(toolName, args) {
  return new Promise((resolve, reject) => {
    const request = JSON.stringify({
      jsonrpc: "2.0",
      method: "tools/call",
      params: { name: toolName, arguments: args },
      id: 1
    });

    mcpServer.stdin.write(request + '\n');
    
    const listener = (data) => {
      const response = JSON.parse(data.toString());
      mcpServer.stdout.removeListener('data', listener);
      resolve(response.result);
    };
    
    mcpServer.stdout.once('data', listener);
    setTimeout(() => reject(new Error('Timeout')), 5000);
  });
}

// Express endpoints
app.get('/api/customers', async (req, res) => {
  const result = await callMCPTool('get_customer_list', {});
  res.json(result.data);
});

app.get('/api/alerts/:customerId', async (req, res) => {
  const result = await callMCPTool('get_customer_alerts', {
    customer_id: req.params.customerId
  });
  res.json(result.data);
});

app.listen(3000);
```

### Frontend Usage

```javascript
// frontend/main.js
async function displayAlerts() {
  const response = await fetch('/api/alerts/CUST001');
  const data = await response.json();
  
  const alertsHtml = data.alerts.map(alert => `
    <div class="alert alert-${alert.category.toLowerCase()}">
      <strong>${alert.category}</strong>: ${alert.message}
    </div>
  `).join('');
  
  document.getElementById('alerts').innerHTML = alertsHtml;
}

displayAlerts();
```

---

## 5. Testing & CI/CD

### Automated Testing

```python
# tests/test_mcp_tools.py
import pytest
from mcp_client import MCPClient

@pytest.fixture
def client():
    return MCPClient()

def test_get_customer_list(client):
    result = client.call_tool("get_customer_list")
    assert result["success"] == True
    assert len(result["data"]["customers"]) == 3

def test_get_customer_alerts(client):
    result = client.call_tool("get_customer_alerts", customer_id="CUST001")
    assert result["success"] == True
    assert "alerts" in result["data"]

def test_invalid_customer(client):
    result = client.call_tool("get_customer_alerts", customer_id="INVALID")
    assert result["success"] == False
    assert "error" in result

def test_get_alert_rules(client):
    result = client.call_tool("get_alert_rules")
    assert result["success"] == True
    assert len(result["data"]["rules"]) == 7

def test_get_system_status(client):
    result = client.call_tool("get_system_status")
    assert result["success"] == True
    assert "APPROVED" in result["data"]["release_status"]

def test_get_metrics(client):
    result = client.call_tool("get_metrics")
    assert result["success"] == True
    assert "PASS" in result["data"]["alert_generation_status"]
```

**Run tests:**
```bash
pytest tests/test_mcp_tools.py -v
```

### CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/mcp-tests.yml
name: MCP Server Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: pip install -r requirements-mcp.txt pytest
      
      - name: Run MCP tests
        run: |
          python3 mcp_server.py &
          sleep 1
          pytest tests/test_mcp_tools.py -v
```

---

## 6. Alerting & Monitoring

### Monitor System in Real-Time

```python
# monitor.py
import time
from mcp_client import MCPClient

client = MCPClient()

while True:
    # Check metrics every 60 seconds
    metrics = client.call_tool("get_metrics")["data"]
    status = client.call_tool("get_system_status")["data"]
    
    print(f"[{time.strftime('%H:%M:%S')}]")
    print(f"  Alert Gen: {metrics['alert_generation_ms']}ms")
    print(f"  System: {status['release_status']}")
    
    # Alert if something degrades
    if metrics['alert_generation_ms'] > 400:
        print("  ⚠️ WARNING: Alert generation slowing down!")
    
    if "FAILED" in status['release_status']:
        print("  🚨 CRITICAL: System status degraded!")
    
    time.sleep(60)
```

**Run:**
```bash
python3 monitor.py
```

---

## 7. Data Export

### Export Data for Analytics

```python
# export_data.py
from mcp_client import MCPClient
import csv
from datetime import datetime

client = MCPClient()

# Get all customers and alerts
customers = client.call_tool("get_customer_list")["data"]["customers"]
all_alerts = client.call_tool("get_customer_alerts")["data"]["customers"]

# Export to CSV
with open(f"alerts_{datetime.now():%Y%m%d}.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Customer ID", "Name", "Alert Category", "Message", "Amount"])
    
    for customer_data in all_alerts:
        for alert in customer_data["alerts"]:
            writer.writerow([
                customer_data["customer_id"],
                customer_data["customer_name"],
                alert["category"],
                alert["message"],
                alert["amount"]
            ])

print("✅ Data exported to CSV")
```

---

## 8. Slack Integration

### Post Alerts to Slack

```python
# slack_notifier.py
from mcp_client import MCPClient
import requests
import os

SLACK_WEBHOOK = os.environ.get("SLACK_WEBHOOK_URL")
client = MCPClient()

def send_to_slack(message):
    requests.post(SLACK_WEBHOOK, json={"text": message})

def check_alerts():
    alerts = client.call_tool("get_customer_alerts")["data"]["customers"]
    
    urgent_count = 0
    for customer in alerts:
        for alert in customer["alerts"]:
            if alert["category"] == "Urgent":
                urgent_count += 1
                message = f"🚨 *{customer['customer_name']}*: {alert['message']}"
                send_to_slack(message)
    
    if urgent_count > 0:
        summary = f"Total urgent alerts: {urgent_count}"
        send_to_slack(summary)

# Run every 30 minutes
if __name__ == "__main__":
    check_alerts()
```

**Setup as cron job:**
```bash
*/30 * * * * python3 /path/to/slack_notifier.py
```

---

## 9. Email Reports

### Daily Alert Summary

```python
# email_report.py
from mcp_client import MCPClient
import smtplib
from email.mime.text import MIMEText
from datetime import datetime

client = MCPClient()

def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(os.environ["EMAIL"], os.environ["PASSWORD"])
        server.sendmail(os.environ["EMAIL"], "admin@bank.com", msg.as_string())

def generate_report():
    stats = client.call_tool("get_alert_stats")["data"]["stats"]
    metrics = client.call_tool("get_metrics")["data"]
    
    body = f"""
Banking Alert System Daily Report
{datetime.now():%Y-%m-%d}

Alerts Generated:
  Total: {stats['total']}
  Urgent: {stats['urgent']}
  Warnings: {stats['warning']}
  Info: {stats['info']}

System Metrics:
  Alert Generation: {metrics['alert_generation_ms']}ms
  Status: {metrics['alert_generation_status']}
"""
    
    send_email("Daily Alert Report", body)

if __name__ == "__main__":
    generate_report()
```

---

## 10. Mobile App (React Native)

### Connect Mobile App to MCP Server

```javascript
// App.js
import React, { useState, useEffect } from 'react';
import { View, Text, FlatList } from 'react-native';

const App = () => {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAlerts();
  }, []);

  const fetchAlerts = async () => {
    try {
      const response = await fetch('http://api.example.com/alerts/CUST001');
      const data = await response.json();
      setAlerts(data.alerts);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  const renderAlert = ({ item }) => (
    <View style={styles.alertCard}>
      <Text style={styles.category}>{item.category}</Text>
      <Text style={styles.message}>{item.message}</Text>
    </View>
  );

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Banking Alerts</Text>
      {loading ? (
        <Text>Loading...</Text>
      ) : (
        <FlatList
          data={alerts}
          renderItem={renderAlert}
          keyExtractor={(_, i) => i.toString()}
        />
      )}
    </View>
  );
};

export default App;
```

---

## Quick Start Comparison

| Use Case | Example | Latency |
|----------|---------|---------|
| Python script | Direct client | < 100ms |
| Claude IDE | Chat integration | < 500ms |
| Web app | Express wrapper | < 200ms |
| Slack | Webhook + polling | 30s+ |
| Email | Cron job | 1h+ |
| Mobile | HTTP API | < 1s |

---

## Resources

- **MCP Spec:** https://github.com/modelcontextprotocol/specification
- **Pydantic:** https://docs.pydantic.dev/
- **JSON-RPC:** https://www.jsonrpc.org/

---

**Last Updated:** 2026-07-25  
**Status:** Ready for integration
