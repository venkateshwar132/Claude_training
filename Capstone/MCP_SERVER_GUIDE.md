# MCP Server Guide: Banking Agent Orchestrator

**Quick Start:** MCP (Model Context Protocol) server for smart banking notification AI agent. Exposes alert engine and orchestration state as standardized tools.

---

## What is MCP?

**Model Context Protocol** is a standardized protocol for connecting Claude (and other AI systems) to external tools and data sources. Think of it as a universal API interface that lets Claude IDE, VS Code extensions, and Python scripts interact with your banking application programmatically.

Learn more: https://mcpservers.org/

---

## Installation

### Prerequisites
- Python 3.8+
- `pip` package manager
- This Capstone project with all files

### Step 1: Install Dependencies

```bash
cd /home/labuser/Capstone
pip install -r requirements-mcp.txt
```

**What gets installed:**
- `mcp` — MCP protocol library
- `pydantic` — Data validation and JSON schemas
- `streamlit` — (already in project)

### Step 2: Verify Installation

```bash
python3 -c "import mcp; print('✅ MCP installed correctly')"
```

---

## Running the Server

### Option 1: Direct Execution

```bash
cd /home/labuser/Capstone
python3 mcp_server.py
```

**Expected output (on stderr):**
```
2026-07-25 12:00:00 - root - INFO - Starting MCP server: banking-agent-orchestrator
2026-07-25 12:00:00 - root - INFO - Listening for JSON-RPC 2.0 messages on stdin...
```

The server waits for JSON-RPC 2.0 messages on stdin. Ctrl+C to stop.

### Option 2: Background Mode

```bash
cd /home/labuser/Capstone
nohup python3 mcp_server.py > server.log 2>&1 &
echo $! > server.pid
```

Check status:
```bash
tail -f server.log
```

Stop:
```bash
kill $(cat server.pid)
```

### Option 3: Docker (Optional)

```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements-mcp.txt .
RUN pip install -r requirements-mcp.txt
COPY mcp_server.py mcp_tools.py mcp_adapters.py banking_agent.py ./
ENTRYPOINT ["python3", "mcp_server.py"]
```

---

## Testing the Server

### Test 1: List Available Tools

```bash
python3 mcp_client.py list
```

**Expected output:**
```
Available tools:
================================================================================

📋 get_customer_alerts
   Description: Get banking alerts for a specific customer or all customers...
   Schema: {...}

📋 get_alert_stats
   Description: Get alert statistics (summary counts)...
   ...
```

### Test 2: Get All Customer Alerts

```bash
python3 mcp_client.py get_customer_alerts
```

**Expected output:**
```json
{
  "success": true,
  "data": {
    "customers": [
      {
        "customer_id": "CUST001",
        "customer_name": "Raj Kumar",
        "alerts": [
          {
            "category": "Urgent",
            "message": "🚨 Critical low balance: ₹25,000",
            ...
          }
        ],
        "alert_count": 6
      },
      ...
    ],
    "total_customers": 3
  }
}
```

### Test 3: Get Alerts for Specific Customer

```bash
python3 mcp_client.py get_customer_alerts --customer_id CUST001
```

### Test 4: Get Alert Statistics

```bash
python3 mcp_client.py get_alert_stats
```

### Test 5: Get All Rules

```bash
python3 mcp_client.py get_alert_rules
```

### Test 6: Get System Status

```bash
python3 mcp_client.py get_system_status
```

### Test 7: Get Performance Metrics

```bash
python3 mcp_client.py get_metrics
```

---

## Integration with Claude IDE

### Setup in Claude IDE Settings

Add to `~/.claude/settings.json`:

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

### Using in Claude IDE

Once configured, Claude will automatically discover the 6 tools:

1. **`get_customer_alerts`** — Retrieve alerts for a customer
2. **`get_alert_stats`** — Get alert summary statistics
3. **`get_customer_list`** — List all customers
4. **`get_alert_rules`** — Display alert rules
5. **`get_system_status`** — Check system health
6. **`get_metrics`** — Get performance metrics

You can now:
- Ask Claude: "What alerts does Raj Kumar have?"
- Claude uses `get_customer_alerts(customer_id="CUST001")`
- Returns structured alert data
- Claude can analyze and summarize results

---

## Integration with VS Code

### Step 1: Install MCP Extension

In VS Code, install the MCP extension for your editor.

### Step 2: Configure in `.vscode/settings.json`

```json
{
  "mcp.servers": {
    "banking-agent-orchestrator": {
      "command": "python3",
      "args": ["/home/labuser/Capstone/mcp_server.py"],
      "env": {
        "PYTHONPATH": "/home/labuser/Capstone"
      }
    }
  }
}
```

### Step 3: Use in Copilot Chat

In VS Code's Copilot Chat, reference the tools:
- Type: `@banking-agent-orchestrator` to enable the context
- Ask: "What's the system status?"
- Copilot will call `get_system_status()` automatically

---

## Python Client Integration

### Basic Usage

```python
from mcp_client import MCPClient

client = MCPClient()

# Get alerts for a specific customer
alerts = client.call_tool("get_customer_alerts", customer_id="CUST001")
print(alerts)

# Get system status
status = client.call_tool("get_system_status")
print(f"System release status: {status['result']['data']['release_status']}")
```

### List All Tools

```python
tools = client.list_tools()
for tool in tools['tools']:
    print(f"- {tool['name']}: {tool['description']}")
```

### Error Handling

```python
result = client.call_tool("get_customer_alerts", customer_id="INVALID")

if result.get("error"):
    print(f"Error: {result['error']}")
elif result.get("data"):
    print(f"Success: {result['data']}")
```

---

## Available Tools Reference

### 1. `get_customer_alerts`

Get banking alerts for a customer.

**Parameters:**
- `customer_id` (optional): "CUST001", "CUST002", "CUST003"

**Returns:** Alerts with category, message, amount, days_until

**Example:**
```bash
python3 mcp_client.py get_customer_alerts --customer_id CUST001
```

---

### 2. `get_alert_stats`

Get alert statistics (summary counts).

**Parameters:**
- `customer_id` (optional): For specific customer or aggregate

**Returns:** Total, urgent, warning, info counts

**Example:**
```bash
python3 mcp_client.py get_alert_stats
```

---

### 3. `get_customer_list`

List all sample customers.

**Parameters:** None

**Returns:** Customer IDs, names, account balances, EMI amounts, CC limits

**Example:**
```bash
python3 mcp_client.py get_customer_list
```

---

### 4. `get_alert_rules`

Display all 7 alert rules.

**Parameters:** None

**Returns:** Rule ID, name, trigger, thresholds, impact

**Example:**
```bash
python3 mcp_client.py get_alert_rules
```

---

### 5. `get_system_status`

Get orchestration system status.

**Parameters:** None

**Returns:** Agent count, skill count, hooks, test counts, release status

**Example:**
```bash
python3 mcp_client.py get_system_status
```

---

### 6. `get_metrics`

Get performance metrics vs targets.

**Parameters:** None

**Returns:** Alert generation time, page load, data validation with pass/fail status

**Example:**
```bash
python3 mcp_client.py get_metrics
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'mcp'"

**Solution:**
```bash
pip install -r requirements-mcp.txt
```

### Issue: Server starts but no output

**Solution:** Output goes to stderr. Check:
```bash
python3 mcp_server.py 2>&1 | head -20
```

### Issue: Client connection refused

**Solution:** Ensure server is running in another terminal:
```bash
# Terminal 1:
python3 mcp_server.py

# Terminal 2:
python3 mcp_client.py list
```

### Issue: Tool returns error "Customer not found"

**Solution:** Use valid customer IDs: CUST001, CUST002, CUST003

**Check available customers:**
```bash
python3 mcp_client.py get_customer_list
```

### Issue: JSON parsing error in client

**Solution:** Ensure the server is not outputting logs to stdout. Logs should only go to stderr.

---

## Architecture

```
┌──────────────────────────┐
│  Claude IDE / VS Code    │
│  Python Scripts          │
│  Web Clients             │
└────────────┬─────────────┘
             │ (stdio)
             ↓
┌──────────────────────────────────────────────┐
│         MCP Server (mcp_server.py)           │
│  ├─ tools/list (lists all 6 tools)          │
│  ├─ tools/call (executes tool)              │
│  └─ JSON-RPC 2.0 message handling           │
└────────────┬─────────────────────────────────┘
             │
             ↓
┌──────────────────────────────────────────────┐
│  Tool Handlers (mcp_tools.py)                │
│  ├─ get_customer_alerts()                    │
│  ├─ get_alert_stats()                        │
│  ├─ get_customer_list()                      │
│  ├─ get_alert_rules()                        │
│  ├─ get_system_status()                      │
│  └─ get_metrics()                            │
└────────────┬─────────────────────────────────┘
             │
             ↓
┌──────────────────────────────────────────────┐
│  Adapters (mcp_adapters.py)                  │
│  Convert domain → Pydantic models            │
└────────────┬─────────────────────────────────┘
             │
             ↓
┌──────────────────────────────────────────────┐
│  Domain Logic (banking_agent.py)             │
│  ├─ generate_alerts()                        │
│  ├─ generate_sample_customers()              │
│  ├─ Alert, CustomerAccount dataclasses      │
│  └─ 7 alert rules                            │
└──────────────────────────────────────────────┘
```

---

## Performance

**Benchmarks (local test):**
- Server startup: ~500ms
- Tool call latency: 50-200ms
- All 6 tools: < 1s total
- Memory usage: ~80-120 MB

---

## Security Considerations

**Current Implementation (Read-Only MVP):**
- ✅ All tools are read-only (no modifications)
- ✅ Sample data only (no production customer PII)
- ✅ No authentication (local only)

**For Production (Phase 2+):**
- Add API key/token authentication
- Implement user-based access control
- Add request rate limiting
- Use TLS for transport security
- Audit logging for all tool calls
- Mask sensitive data in responses

---

## Next Steps

1. **Test locally:**
   ```bash
   python3 mcp_server.py &
   python3 mcp_client.py list
   ```

2. **Integrate with Claude IDE:**
   - Add to `~/.claude/settings.json`
   - Restart Claude IDE
   - Use in chat

3. **Extend for Phase 2:**
   - Add write operations (set thresholds, configure alerts)
   - Add agent lifecycle control
   - Add database persistence

4. **Reuse for other projects:**
   - Copy `mcp_server.py`, `mcp_tools.py`, `mcp_adapters.py` pattern
   - Update domain logic (banking_agent.py equivalent)
   - Register for your domain (payments, claims, etc.)

---

## Resources

- **MCP Repository:** https://github.com/modelcontextprotocol/specification
- **MCP Servers Registry:** https://mcpservers.org/
- **Pydantic Docs:** https://docs.pydantic.dev/
- **JSON-RPC 2.0 Spec:** https://www.jsonrpc.org/specification

---

**Last Updated:** 2026-07-25  
**Version:** 1.0.0  
**Status:** ✅ Ready for local use

Questions? Check the troubleshooting section or review the code comments in `mcp_server.py`.
