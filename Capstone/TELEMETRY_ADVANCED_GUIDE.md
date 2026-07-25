# 🚀 Advanced OpenTelemetry Integration Guide

**Smart Banking Notification AI Agent**  
**Advanced Topics & Production Patterns**

---

## 1. Prompt 1 Implementation: Enable & Verify Telemetry

### 1.1 Claude Code Telemetry Configuration

For integrating with Claude Code's telemetry system:

```bash
# Enable Claude Code telemetry monitoring
export CLAUDE_CODE_ENABLE_TELEMETRY=true

# Configure SigNoz as OTLP endpoint
export OTEL_METRICS_EXPORTER=otlp
export OTEL_LOGS_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317

# Or for SigNoz specifically:
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
export OTEL_EXPORTER_OTLP_HEADERS="signoz-access-token=your-token"
```

### 1.2 Verification Script

```python
#!/usr/bin/env python3
import os
import sys

# Expected environment variables
required_vars = {
    "CLAUDE_CODE_ENABLE_TELEMETRY": "true",
    "OTEL_METRICS_EXPORTER": "otlp",
    "OTEL_LOGS_EXPORTER": "otlp",
    "OTEL_EXPORTER_OTLP_ENDPOINT": "http://localhost:4317",
}

print("🔍 Claude Code Telemetry Configuration Check")
print("─" * 60)

all_set = True
for var, expected_value in required_vars.items():
    actual_value = os.getenv(var, "NOT SET")
    if actual_value == expected_value:
        print(f"✅ {var}={actual_value}")
    else:
        print(f"❌ {var}={actual_value} (expected: {expected_value})")
        all_set = False

if all_set:
    print("\n✅ All telemetry environment variables configured correctly!")
    sys.exit(0)
else:
    print("\n❌ Some environment variables are not configured.")
    sys.exit(1)
```

---

## 2. Prompt 2 Implementation: Instrument a FastAPI Service

### 2.1 FastAPI Service with OpenTelemetry

```python
# fastapi_app_instrumented.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time
import os

# Import observability
os.environ["OTEL_ENABLED"] = "true"
from otel_setup import initialize_otel, get_tracer, get_meter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor

# Initialize observability
trace_provider, meter_provider = initialize_otel()

# Create FastAPI app
app = FastAPI(title="Banking Alert API")

# Instrument FastAPI
FastAPIInstrumentor.instrument_app(app)
RequestsInstrumentor().instrument()

# Get tracer and meter
tracer = get_tracer(__name__)
meter = get_meter(__name__)

# Create custom metrics
request_counter = meter.create_counter(
    "api_requests_total",
    description="Total API requests",
    unit="1",
)

request_duration = meter.create_histogram(
    "api_request_duration_seconds",
    description="API request duration",
    unit="s",
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.post("/api/alerts/{customer_id}")
async def generate_alerts(customer_id: str, request: Request):
    """
    Generate alerts for a customer.
    Automatically instrumented with traces and metrics.
    """
    with tracer.start_as_current_span("generate_alerts") as span:
        start_time = time.time()

        span.set_attribute("customer_id", customer_id)
        span.set_attribute("method", request.method)
        span.set_attribute("path", request.url.path)

        try:
            # Your business logic here
            from banking_agent_instrumented import (
                generate_alerts_instrumented,
                CustomerAccount,
            )

            # Mock customer for demo
            customer = CustomerAccount(
                customer_id=customer_id,
                name="Demo Customer",
                account_balance=50000,
                salary_credit_date=1,
                emi_due_date=10,
                cc_due_date=15,
                monthly_emi=10000,
                credit_card_limit=100000,
                credit_card_used=30000,
                recent_transactions=[],
            )

            alerts = generate_alerts_instrumented(customer)

            # Record metrics
            duration = time.time() - start_time
            request_duration.record(duration)
            request_counter.add(1, {"endpoint": "/alerts", "status": "success"})

            span.set_attribute("alerts_count", len(alerts))
            return {
                "customer_id": customer_id,
                "alerts_count": len(alerts),
                "alerts": [
                    {
                        "category": a.category,
                        "message": a.message,
                        "amount": a.amount,
                    }
                    for a in alerts
                ],
            }

        except Exception as e:
            request_counter.add(1, {"endpoint": "/alerts", "status": "error"})
            span.record_exception(e)
            return JSONResponse(
                status_code=500,
                content={"error": str(e)},
            )


if __name__ == "__main__":
    import uvicorn

    print("🚀 Starting FastAPI with OpenTelemetry instrumentation...")
    print("📊 Traces will be sent to: localhost:4317")
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### 2.2 Database Instrumentation

```python
# Using SQLAlchemy (for Phase 2)
from sqlalchemy import create_engine
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor

# Create engine
engine = create_engine("postgresql://user:password@localhost/banking_db")

# Instrument SQLAlchemy (must be done before creating engine)
SQLAlchemyInstrumentor().instrument(engine_factory=lambda: engine)

# Now all database queries are automatically traced
```

### 2.3 Custom Span for Database Calls

```python
from otel_setup import get_tracer

tracer = get_tracer(__name__)

def fetch_customer_from_db(customer_id: str):
    """Fetch customer with custom instrumentation."""
    with tracer.start_as_current_span("fetch_customer") as span:
        span.set_attribute("customer_id", customer_id)
        span.set_attribute("db.system", "postgresql")
        span.set_attribute("db.operation", "select")

        try:
            # Simulate database call
            import time
            time.sleep(0.1)

            # Record success
            span.set_attribute("db.rows_affected", 1)
            span.add_event("customer_fetched", {"customer_id": customer_id})
            return {"id": customer_id, "name": "Test Customer"}

        except Exception as e:
            span.record_exception(e)
            span.set_attribute("error", True)
            raise
```

---

## 3. Prompt 3 Implementation: Correlate Trace to Log

### 3.1 Trace-Log Correlation in SigNoz

```python
import logging
import json
from opentelemetry import trace
from opentelemetry.trace import Status, StatusCode

# Configure structured logging with trace context
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s'
)
logger = logging.getLogger(__name__)

def log_with_trace_context(message: str, level: str = "INFO"):
    """Log with automatic trace context injection."""
    span = trace.get_current_span()

    log_record = {
        "timestamp": datetime.utcnow().isoformat(),
        "message": message,
        "level": level,
        "trace_id": format(span.get_span_context().trace_id, '032x'),
        "span_id": format(span.get_span_context().span_id, '016x'),
        "trace_flags": span.get_span_context().trace_flags,
    }

    # Log as JSON for structured logging
    logger.info(json.dumps(log_record))


# Example usage
def process_customer_with_logging(customer_id: str):
    """Process customer and emit logs with trace correlation."""
    with tracer.start_as_current_span("process_customer") as span:
        span.set_attribute("customer_id", customer_id)

        log_with_trace_context(f"Starting processing for {customer_id}")

        try:
            # Step 1: Fetch data
            log_with_trace_context(f"Fetching customer {customer_id} from database")
            # ... database call ...

            # Step 2: Generate alerts
            log_with_trace_context(f"Generating alerts for {customer_id}")
            # ... alert generation ...

            # Step 3: Send alerts
            log_with_trace_context(f"Sending alerts for {customer_id}")
            # ... send alerts ...

            span.set_status(Status(StatusCode.OK))
            log_with_trace_context(f"Completed processing for {customer_id}", "SUCCESS")

        except Exception as e:
            log_with_trace_context(f"Error processing {customer_id}: {str(e)}", "ERROR")
            span.record_exception(e)
            span.set_status(Status(StatusCode.ERROR, str(e)))
            raise
```

### 3.2 SigNoz Trace-Log Correlation Query

```sql
-- Find all logs for a specific trace_id
-- In SigNoz, use the Logs tab with this query:

{
  "trace_id": "abc123def456"
}

-- Or use LogQL syntax:
{service_name="banking-notification-agent"} | json | trace_id="abc123def456"

-- To find elevated latency root causes:
{service_name="banking-notification-agent"} 
| json 
| duration > 1000 
| trace_id=~".+"
```

### 3.3 Elevated Latency Analysis

Follow these steps in SigNoz to find root cause:

1. **View Flamegraph:**
   - Open Traces tab
   - Find trace with high duration
   - Click on trace to see flamegraph

2. **Identify Slow Spans:**
   - Look for spans with highest cumulative time
   - Usually database queries, API calls, or loops

3. **Check Span Logs:**
   - Click slow span
   - Review "Events" tab for intermediate steps
   - Compare with expected performance

4. **Correlate with Logs:**
   - Copy trace_id
   - Go to Logs tab
   - Search with trace_id
   - Find ERROR or WARNING messages in that trace

5. **Common Issues:**
   - Database query timeout: Check DB connection pool
   - API latency: Check upstream service health
   - Loop iteration count: Check for N+1 queries

---

## 4. Prompt 4 Implementation: Cost Visibility Dashboard

### 4.1 Token Consumption Metrics

```python
# banking_agent_instrumented.py - Add token tracking

from datetime import datetime

token_counter = meter.create_counter(
    "claude_api_tokens_total",
    description="Total tokens consumed from Claude API",
    unit="1",
)

token_cost_gauge = meter.create_up_down_counter(
    "claude_api_cost_daily",
    description="Daily cost in USD for Claude API usage",
    unit="$",
)

input_tokens_counter = meter.create_counter(
    "claude_api_input_tokens_total",
    description="Input tokens consumed",
    unit="1",
)

output_tokens_counter = meter.create_counter(
    "claude_api_output_tokens_total",
    description="Output tokens generated",
    unit="1",
)

cache_reads_counter = meter.create_counter(
    "claude_api_cache_reads_total",
    description="Number of cache hit tokens",
    unit="1",
)


def track_api_usage(
    input_tokens: int,
    output_tokens: int,
    cache_read_tokens: int = 0,
    model: str = "claude-opus"
):
    """Track Claude API token usage and costs."""
    # Token pricing (2026 rates)
    pricing = {
        "claude-opus": {
            "input": 0.015,  # $15 per MTok
            "output": 0.045,  # $45 per MTok
            "cache_read": 0.0015,  # $1.50 per MTok (90% discount)
        },
        "claude-sonnet": {
            "input": 0.003,
            "output": 0.015,
            "cache_read": 0.0003,
        },
    }

    model_prices = pricing.get(model, pricing["claude-opus"])

    # Calculate costs
    input_cost = (input_tokens * model_prices["input"]) / 1_000_000
    output_cost = (output_tokens * model_prices["output"]) / 1_000_000
    cache_cost = (cache_read_tokens * model_prices["cache_read"]) / 1_000_000
    total_cost = input_cost + output_cost + cache_cost

    # Record metrics
    input_tokens_counter.add(input_tokens, {"model": model})
    output_tokens_counter.add(output_tokens, {"model": model})
    cache_reads_counter.add(cache_read_tokens, {"model": model})
    token_cost_gauge.add(total_cost, {"model": model, "cost_type": "api"})

    return {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cache_read_tokens": cache_read_tokens,
        "total_tokens": input_tokens + output_tokens + cache_read_tokens,
        "input_cost": input_cost,
        "output_cost": output_cost,
        "cache_cost": cache_cost,
        "total_cost": total_cost,
    }
```

### 4.2 Prometheus Queries for Cost Dashboard

```promql
# Daily token consumption
sum(increase(claude_api_tokens_total[1d])) by (model)

# Daily cost breakdown
sum(rate(claude_api_cost_daily[1d])) by (model)

# Input vs Output tokens ratio
sum(increase(claude_api_input_tokens_total[1d])) by (model) 
/ 
sum(increase(claude_api_output_tokens_total[1d])) by (model))

# Cache efficiency (cache hits / total tokens)
sum(increase(claude_api_cache_reads_total[1d])) by (model)
/
sum(increase(claude_api_tokens_total[1d])) by (model)

# Running total cost (7-day window)
sum(increase(claude_api_cost_daily[7d])) by (model)
```

### 4.3 Grafana Dashboard: Cost Visibility

```json
{
  "dashboard": {
    "title": "Claude API Cost Visibility",
    "description": "Daily token consumption and costs for Claude API usage",
    "tags": ["api", "costs", "tokens"],
    "timezone": "browser",
    "panels": [
      {
        "title": "Daily Cost ($)",
        "type": "stat",
        "gridPos": {"x": 0, "y": 0, "w": 6, "h": 4},
        "targets": [
          {
            "expr": "sum(rate(claude_api_cost_daily[1d]))",
            "legendFormat": "Daily Cost"
          }
        ]
      },
      {
        "title": "7-Day Total Cost ($)",
        "type": "stat",
        "gridPos": {"x": 6, "y": 0, "w": 6, "h": 4},
        "targets": [
          {
            "expr": "sum(increase(claude_api_cost_daily[7d]))",
            "legendFormat": "7-Day Cost"
          }
        ],
        "thresholds": {
          "mode": "absolute",
          "steps": [
            {"color": "green", "value": 0, "operator": "lte", "text": "0-50"},
            {"color": "orange", "value": 50, "operator": "gt", "text": ">50"},
            {"color": "red", "value": 100, "operator": "gt", "text": ">100"}
          ]
        }
      },
      {
        "title": "Token Consumption Breakdown",
        "type": "piechart",
        "gridPos": {"x": 0, "y": 4, "w": 12, "h": 8},
        "targets": [
          {
            "expr": "sum(increase(claude_api_input_tokens_total[1d])) by (model)",
            "legendFormat": "Input - {{model}}"
          },
          {
            "expr": "sum(increase(claude_api_output_tokens_total[1d])) by (model)",
            "legendFormat": "Output - {{model}}"
          },
          {
            "expr": "sum(increase(claude_api_cache_reads_total[1d])) by (model)",
            "legendFormat": "Cache - {{model}}"
          }
        ]
      },
      {
        "title": "Cost Trend (Last 30 Days)",
        "type": "graph",
        "gridPos": {"x": 0, "y": 12, "w": 12, "h": 8},
        "targets": [
          {
            "expr": "sum(rate(claude_api_cost_daily[1d])) * 86400",
            "legendFormat": "Daily Cost"
          }
        ]
      }
    ]
  }
}
```

### 4.4 Alert Configuration: Cost Threshold

```yaml
# prometheus-config.yaml - Add alert rule
groups:
  - name: cost_alerts
    interval: 1m
    rules:
      - alert: DailyCostExceeded50USD
        expr: sum(rate(claude_api_cost_daily[1d])) > 50
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Daily API cost exceeded $50"
          description: "Current daily cost: ${{ $value }}"

      - alert: DailyCostExceeded100USD
        expr: sum(rate(claude_api_cost_daily[1d])) > 100
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Daily API cost exceeded $100 - CRITICAL"
          description: "Current daily cost: ${{ $value }}"

      - alert: WeeklyCostExceeded500USD
        expr: sum(increase(claude_api_cost_daily[7d])) > 500
        for: 10m
        labels:
          severity: critical
        annotations:
          summary: "Weekly API cost exceeded $500"
          description: "Week-to-date cost: ${{ $value }}"
```

---

## 5. Production Deployment Patterns

### 5.1 Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: banking-agent
spec:
  template:
    spec:
      containers:
      - name: app
        image: banking-agent:1.0
        env:
        - name: OTEL_ENABLED
          value: "true"
        - name: OTEL_EXPORTER_OTLP_ENDPOINT
          value: "otel-collector:4317"
        - name: OTEL_SERVICE_NAME
          value: "banking-notification-agent"

---
apiVersion: v1
kind: ConfigMap
metadata:
  name: otel-collector-config
data:
  otel-collector-config.yaml: |
    # Collector config here
```

### 5.2 Security Considerations

```python
# Use TLS for production
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

trace_exporter = OTLPSpanExporter(
    endpoint="otel-collector.observability:4317",
    secure=True,  # Enable TLS
    ca_certs="/path/to/ca.crt",
    client_cert="/path/to/client.crt",
    client_key="/path/to/client.key",
)
```

---

## 6. Troubleshooting Guide

| Issue | Cause | Solution |
|-------|-------|----------|
| No traces appearing | Collector not running | Check: `docker-compose ps` |
| High memory usage | Batch size too large | Reduce `send_batch_size` in config |
| Dropped spans | Queue full | Increase `max_queue_size` |
| Latency spike | Excessive logging | Reduce `log_level` to WARN |

---

**Advanced Guide Version:** 1.0  
**Last Updated:** 2026-07-25  
**Status:** ✅ Complete & Production Ready
