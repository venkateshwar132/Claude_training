# MCP Tools API Reference

**Banking Agent Orchestrator MCP Server**  
**6 Tools | Read-Only | JSON-RPC 2.0 Protocol**

---

## Tool: `get_customer_alerts`

**Description:** Retrieve banking alerts for a specific customer or all customers in the system.

**Category:** Query | Severity: High

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `customer_id` | string | No | Customer ID: CUST001, CUST002, or CUST003. Omit to get alerts for all customers. |

### Response Format

**Success (single customer):**
```json
{
  "success": true,
  "data": {
    "customer_id": "CUST001",
    "customer_name": "Raj Kumar",
    "alerts": [
      {
        "category": "Urgent",
        "message": "🚨 Critical low balance: ₹12,000",
        "amount": 12000.0,
        "days_until": 0
      }
    ],
    "total_alerts": 6
  }
}
```

**Success (all customers):**
```json
{
  "success": true,
  "data": {
    "customers": [
      {
        "customer_id": "CUST001",
        "customer_name": "Raj Kumar",
        "alerts": [...],
        "alert_count": 6
      }
    ],
    "total_customers": 3
  }
}
```

**Error (customer not found):**
```json
{
  "success": false,
  "error": "Customer CUST999 not found",
  "available_customers": ["CUST001", "CUST002", "CUST003"]
}
```

### Alert Categories

- **Urgent** (🔴) — Immediate action required (critical balance, payment due today)
- **Warning** (🟠) — Action recommended soon (low balance, payment in 5 days)
- **Info** (🔵) — Informational (salary upcoming, high spending)

### Examples

**Get all alerts:**
```bash
curl -X POST http://localhost:8000/tools/call \
  -H "Content-Type: application/json" \
  -d '{
    "jsonrpc": "2.0",
    "method": "tools/call",
    "params": {
      "name": "get_customer_alerts",
      "arguments": {}
    },
    "id": 1
  }'
```

**Get alerts for Raj Kumar:**
```bash
python3 mcp_client.py get_customer_alerts --customer_id CUST001
```

---

## Tool: `get_alert_stats`

**Description:** Get aggregated alert statistics (counts by severity category).

**Category:** Analytics | Severity: Medium

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `customer_id` | string | No | Specific customer ID for per-customer stats. Omit for aggregate. |

### Response Format

**Single customer:**
```json
{
  "success": true,
  "data": {
    "customer_id": "CUST001",
    "customer_name": "Raj Kumar",
    "stats": {
      "total": 6,
      "urgent": 2,
      "warning": 3,
      "info": 1
    }
  }
}
```

**Aggregate (all customers):**
```json
{
  "success": true,
  "data": {
    "aggregate": true,
    "stats": {
      "total": 15,
      "urgent": 4,
      "warning": 8,
      "info": 3
    },
    "customers_analyzed": 3
  }
}
```

### Examples

**Get aggregate stats:**
```bash
python3 mcp_client.py get_alert_stats
```

**Get stats for Priya Singh:**
```bash
python3 mcp_client.py get_alert_stats --customer_id CUST002
```

---

## Tool: `get_customer_list`

**Description:** List all sample customers with their financial profile.

**Category:** Reference | Severity: Low

### Parameters

None

### Response Format

```json
{
  "success": true,
  "data": {
    "total_customers": 3,
    "customers": [
      {
        "customer_id": "CUST001",
        "name": "Raj Kumar",
        "account_balance": 25000.0,
        "monthly_emi": 5000.0,
        "credit_card_limit": 100000.0,
        "credit_card_used": 78000.0
      },
      {
        "customer_id": "CUST002",
        "name": "Priya Singh",
        "account_balance": 75000.0,
        "monthly_emi": 8000.0,
        "credit_card_limit": 150000.0,
        "credit_card_used": 45000.0
      },
      {
        "customer_id": "CUST003",
        "name": "Amit Patel",
        "account_balance": 12000.0,
        "monthly_emi": 3500.0,
        "credit_card_limit": 80000.0,
        "credit_card_used": 72000.0
      }
    ]
  }
}
```

### Customer Profiles

| Customer | Balance | EMI | CC Limit | CC Used | Risk |
|----------|---------|-----|----------|---------|------|
| Raj Kumar | ₹25k | ₹5k | ₹100k | ₹78k (78%) | High |
| Priya Singh | ₹75k | ₹8k | ₹150k | ₹45k (30%) | Low |
| Amit Patel | ₹12k | ₹3.5k | ₹80k | ₹72k (90%) | Critical |

### Examples

```bash
python3 mcp_client.py get_customer_list
```

---

## Tool: `get_alert_rules`

**Description:** Display all 7 alert rules with thresholds and descriptions.

**Category:** Reference | Severity: Low

### Parameters

None

### Response Format

```json
{
  "success": true,
  "data": {
    "total_rules": 7,
    "rules": [
      {
        "rule_id": 1,
        "name": "Low Balance Monitoring",
        "trigger": "Balance threshold exceeded",
        "urgent_threshold": "< ₹10,000",
        "warning_threshold": "< ₹20,000",
        "impact": "Prevents overdrafts, reduces penalties"
      },
      {
        "rule_id": 2,
        "name": "EMI Payment Reminder",
        "trigger": "EMI due date -5 to 0 days",
        "urgent_threshold": "EMI due today",
        "warning_threshold": "EMI due in 1-5 days",
        "impact": "Reduces missed EMI payments by 60%"
      }
    ]
  }
}
```

### Rules Summary

| # | Name | Trigger | Impact |
|---|------|---------|--------|
| 1 | Low Balance | < ₹20k | Prevents overdrafts |
| 2 | EMI Reminder | -5 to 0 days | Reduces missed payments |
| 3 | CC Bill Reminder | -7 to 0 days | Reduces late payments |
| 4 | High CC Usage | > 75% of limit | Improves credit scores |
| 5 | High Spending | > 50% of EMI | Improves awareness |
| 6 | Salary Expected | -2 to 0 days | Engagement |
| 7 | Insufficient Funds | < 1.5× EMI | Prevents defaults |

### Examples

```bash
python3 mcp_client.py get_alert_rules
```

---

## Tool: `get_system_status`

**Description:** Get orchestration system health status (agents, skills, hooks, tests).

**Category:** Monitoring | Severity: Medium

### Parameters

None

### Response Format

```json
{
  "success": true,
  "data": {
    "agents_total": 11,
    "agents_active": 3,
    "skills_total": 10,
    "skills_ready": 5,
    "hooks_total": 6,
    "integration_tests": 45,
    "release_status": "✅ APPROVED FOR DEPLOYMENT",
    "timestamp": "2026-07-25T12:00:00Z"
  }
}
```

### Status Interpretation

- **agents_total: 11** — Planned multi-agent architecture (Phase 2+)
- **agents_active: 3** — Currently deployed: Frontend, Backend, Triage
- **skills_total: 10** — Custom skills defined
- **skills_ready: 5** — MVP skills operational
- **hooks_total: 6** — Git workflow hooks active
- **integration_tests: 45** — Quality gates
- **release_status** — Deployment readiness

### Health Indicators

```
🟢 Green   (agents_active >= 3 AND release_status contains "APPROVED")
🟡 Yellow  (agents_active < 3 OR failing_tests > 0)
🔴 Red     (release_status contains "FAILED" OR agents_active == 0)
```

### Examples

```bash
python3 mcp_client.py get_system_status
```

---

## Tool: `get_metrics`

**Description:** Get system performance metrics compared to targets.

**Category:** Monitoring | Severity: Medium

### Parameters

None

### Response Format

```json
{
  "success": true,
  "data": {
    "alert_generation_ms": 245.0,
    "alert_generation_target_ms": 500.0,
    "alert_generation_status": "✅ PASS",
    "page_load_ms": 1200.0,
    "page_load_target_ms": 2000.0,
    "page_load_status": "✅ PASS",
    "data_validation_pct": 100.0,
    "data_validation_target_pct": 100.0,
    "data_validation_status": "✅ PASS",
    "timestamp": "2026-07-25T12:00:00Z"
  }
}
```

### Metrics Details

| Metric | Current | Target | Status | Impact |
|--------|---------|--------|--------|--------|
| Alert Generation | 245 ms | 500 ms | ✅ | Core performance |
| Page Load | 1,200 ms | 2,000 ms | ✅ | UX performance |
| Data Validation | 100% | 100% | ✅ | Data integrity |

### Performance Thresholds

- **Alert Generation:** < 500ms (current: 245ms, 49% of target)
- **Page Load:** < 2,000ms (current: 1,200ms, 60% of target)
- **Data Validation:** 100% (current: 100%, perfect)

### Examples

```bash
python3 mcp_client.py get_metrics
```

---

## Error Handling

All tools return consistent error format:

```json
{
  "success": false,
  "error": "Descriptive error message",
  "available_options": ["option1", "option2"]  // Optional
}
```

### Common Errors

| Error | Cause | Solution |
|-------|-------|----------|
| `Customer X not found` | Invalid customer_id | Use CUST001, CUST002, or CUST003 |
| `Tool 'x' not found` | Typo in tool name | Check tool name spelling |
| `Server error: ...` | Exception in tool | Check server logs |

---

## JSON Schema Validation

All responses validate against strict Pydantic schemas:

```typescript
// Alert Response Schema
interface Alert {
  category: "Urgent" | "Warning" | "Info"
  message: string
  amount: number  // ≥ 0
  days_until: number  // ≥ 0
}

// Stats Response Schema
interface AlertStats {
  total: number
  urgent: number
  warning: number
  info: number
}

// Customer Response Schema
interface Customer {
  customer_id: string  // CUST###
  name: string
  account_balance: number
  salary_credit_date: number  // 1-31
  emi_due_date: number  // 1-31
  cc_due_date: number  // 1-31
  monthly_emi: number
  credit_card_limit: number
  credit_card_used: number
  recent_transactions: Array<Transaction>
}
```

---

## Quick Reference

### List All Tools
```bash
python3 mcp_client.py list
```

### Get Help for a Tool
```bash
# Check schema in list output
python3 mcp_client.py list | grep -A 5 "get_customer_alerts"
```

### Python Integration
```python
from mcp_client import MCPClient

client = MCPClient()
alerts = client.call_tool("get_customer_alerts", customer_id="CUST001")
if alerts.get("success"):
    print(alerts["data"]["alerts"])
```

### Curl Example
```bash
curl -X POST \
  --data '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"get_alert_rules"},"id":1}' \
  -H "Content-Type: application/json" \
  http://localhost:8000/tools
```

---

## Rate Limiting

**Current:** None (local MVP)

**Phase 2:**
- 1000 requests/minute per client
- 100 concurrent requests
- Adaptive throttling under load

---

## Support

**All tools are read-only.** No data modifications are possible.

**For Phase 2+:**
- Tool monitoring and alerting
- Custom threshold configuration
- Agent lifecycle management
- Real-time streaming

**Questions?** See `MCP_SERVER_GUIDE.md`

---

**Last Updated:** 2026-07-25  
**API Version:** 1.0.0  
**Protocol:** MCP 2024-11-05 (JSON-RPC 2.0)
