# 🔍 Full-Stack Observability Setup Guide

**Smart Banking Notification AI Agent**  
**Complete OpenTelemetry + Grafana Implementation**

---

## 📋 Overview

This guide walks you through setting up, configuring, and verifying a complete observability stack for the Smart Banking Notification Agent using:

- **OpenTelemetry (OTEL)**: Distributed tracing, metrics, and logs collection
- **OpenTelemetry Collector**: Central data receiver, processor, and exporter
- **Prometheus**: Metrics storage and querying
- **Grafana**: Visualization and dashboarding (port 3000)
- **Tempo**: Distributed traces backend
- **Loki**: Log aggregation
- **Docker Compose**: Infrastructure orchestration

---

## 🚀 Quick Start (5 minutes)

### 1.1 Prerequisites

```bash
# Check Docker installation
docker --version
# Expected: Docker version 20.10+

# Check Docker Compose
docker-compose --version
# Expected: Docker Compose version 1.29+

# Check Python
python3 --version
# Expected: Python 3.8+
```

### 1.2 Install OpenTelemetry Dependencies

```bash
# Install OpenTelemetry packages
pip install -r requirements-observability.txt

# Verify installation
python3 -c "import opentelemetry; print('✅ OpenTelemetry installed')"
```

### 1.3 Start Observability Stack

```bash
# Make startup script executable
chmod +x start-observability.sh

# Start all services
./start-observability.sh

# Or manually:
docker-compose -f docker-compose.observability.yaml up -d

# Verify containers are running
docker-compose -f docker-compose.observability.yaml ps
```

### 1.4 Access Grafana Dashboard

```
URL: http://localhost:3000
Username: admin
Password: admin
```

---

## ⚙️ Configuration Details

### 2.1 OpenTelemetry SDK Setup (`otel_setup.py`)

The `otel_setup.py` file initializes the OpenTelemetry SDK:

```python
from otel_setup import initialize_otel, get_tracer, get_meter

# Automatically initializes when imported if OTEL_ENABLED=true
tracer = get_tracer(__name__)
meter = get_meter(__name__)
```

**Configuration Options (via environment variables):**

```bash
# Enable/disable OpenTelemetry
export OTEL_ENABLED=true

# Collector endpoint (gRPC)
export OTEL_EXPORTER_OTLP_ENDPOINT=localhost:4317

# Service name
export OTEL_SERVICE_NAME=banking-notification-agent

# Environment
export OTEL_ENVIRONMENT=development
```

### 2.2 OpenTelemetry Collector (`otel-collector-config.yaml`)

The collector receives, processes, and exports telemetry:

**Receivers:**
- OTLP gRPC (port 4317)
- OTLP HTTP (port 4318)
- Prometheus scraping

**Processors:**
- Batch processing for efficiency
- Memory limits to prevent OOM
- Custom attributes injection
- Resource detection

**Exporters:**
- Prometheus metrics (port 8888)
- Tempo traces (gRPC)
- Jaeger traces (alternative)
- Logs to stdout

### 2.3 Infrastructure Services

| Service | Port | Purpose | URL |
|---------|------|---------|-----|
| **OpenTelemetry Collector** | 4317, 4318 | Receives telemetry data | grpc://localhost:4317 |
| **Prometheus** | 9090 | Metrics storage | http://localhost:9090 |
| **Grafana** | 3000 | Dashboards | http://localhost:3000 |
| **Tempo** | 3200 | Traces storage | http://localhost:3200 |
| **Loki** | 3100 | Logs aggregation | http://localhost:3100 |
| **Minio** | 9000 | S3-compatible storage | http://localhost:9000 |

---

## 🔧 Instrumentation

### 3.1 Using Instrumented Banking Agent

The `banking_agent_instrumented.py` module wraps the core banking agent with observability:

```python
from banking_agent_instrumented import (
    generate_alerts_instrumented,
    get_sample_customers_instrumented,
    generate_dashboard_data_instrumented,
)

# Generate alerts with automatic tracing and metrics
alerts = generate_alerts_instrumented(customer)

# This will automatically:
# - Create a span in Tempo
# - Record metrics in Prometheus
# - Track attributes (customer_id, balance, etc.)
# - Measure latency
# - Capture errors
```

### 3.2 Custom Metrics Emitted

**Counters:**
- `banking_alerts_generated_total`: Total alerts generated
- `banking_alerts_by_category_total`: Alerts by category (Info, Warning, Urgent)
- `banking_alerts_by_rule_total`: Alerts by rule (Rule 1-7)

**Histograms:**
- `banking_alert_generation_duration_seconds`: Generation latency (p50, p95, p99)

**Gauges:**
- `banking_customers_monitored`: Active customers being monitored

### 3.3 Spans Generated

**Trace Name:** `generate_alerts`
**Attributes:**
- `customer.id`: Customer identifier
- `customer.name`: Customer name
- `account_balance`: Account balance
- `alerts_count`: Number of alerts generated
- `generation_time_ms`: Generation time in milliseconds

---

## 📊 Grafana Setup

### 4.1 First-Time Login

1. Navigate to http://localhost:3000
2. Login with:
   - **Username:** `admin`
   - **Password:** `admin`
3. Change password (recommended)

### 4.2 Data Sources

Pre-configured datasources:

- **Prometheus**: Metrics storage (http://prometheus:9090)
- **Tempo**: Traces (http://tempo:3200)
- **Loki**: Logs (http://loki:3100)
- **Jaeger**: Alternative traces viewer

To verify datasources:
1. Go to **Configuration** → **Data Sources**
2. Each should show a green checkmark and "Data source is working"

### 4.3 Dashboards

#### Banking Alerts Overview Dashboard

Located at: `grafana-dashboards/banking-alerts-overview.json`

**Pre-built visualizations:**
1. **Alert Generation Rate**: Alerts per minute over time
2. **Alert Distribution**: Pie chart of alerts by category
3. **Alert Latency**: P95 generation time
4. **Rules Summary**: Table of alerts by rule
5. **Active Customers**: Stat panel showing monitored customers
6. **System Uptime**: Application uptime gauge

**Import Dashboard:**
```
1. Go to Grafana home
2. Click "+" → "Import"
3. Upload: grafana-dashboards/banking-alerts-overview.json
4. Select Prometheus datasource
5. Click "Import"
```

### 4.4 Creating Custom Queries

**Example 1: Alert Rate by Category**
```promql
sum(rate(banking_alerts_by_category_total[5m])) by (category)
```

**Example 2: P95 Alert Generation Latency**
```promql
histogram_quantile(0.95, rate(banking_alert_generation_duration_seconds_bucket[5m]))
```

**Example 3: Total Alerts in Last Hour**
```promql
sum(increase(banking_alerts_generated_total[1h]))
```

---

## ✅ Verification Steps

### 5.1 Terminal Verification (2 minutes)

```bash
# Step 1: Verify containers are running
docker-compose -f docker-compose.observability.yaml ps
# Expected: All containers should show "Up" status

# Step 2: Check Prometheus scraping
curl -s http://localhost:9090/api/v1/targets | python3 -m json.tool | head -50

# Step 3: Check collector health
curl -s http://localhost:4317 2>&1 | head -5
# Expected: Some gRPC protocol output (normal for gRPC endpoint)

# Step 4: Verify metrics available
curl -s "http://localhost:9090/api/v1/query?query=up" | python3 -m json.tool
```

### 5.2 Grafana Verification (3 minutes)

**Test 1: Datasource Connection**
1. Go to http://localhost:3000 → Configuration → Data Sources
2. Click each datasource and verify green checkmark
3. Expected: All show "Data source is working"

**Test 2: Prometheus Query**
1. Go to http://localhost:9090 → Graph
2. In query field, type: `up`
3. Expected: Shows scrape targets with value 1

**Test 3: Trace Search (Tempo)**
1. Go to Grafana → Explore → Select Tempo
2. Search for any trace
3. Expected: Any of your application traces appear

**Test 4: Log Search (Loki)**
1. Go to Grafana → Explore → Select Loki
2. Enter query: `{job="otel-collector"}`
3. Expected: Collector logs appear

### 5.3 Application Verification

```bash
# Set environment variables
export OTEL_ENABLED=true
export OTEL_EXPORTER_OTLP_ENDPOINT=localhost:4317
export OTEL_SERVICE_NAME=banking-notification-agent

# Start the application
python3 app.py

# Generate some alerts (in browser or via Python)
python3 -c "
from banking_agent_instrumented import generate_dashboard_data_instrumented
data = generate_dashboard_data_instrumented()
print(f'Generated dashboard with {len(data[\"customers\"])} customers')
"

# In another terminal, verify metrics:
curl -s http://localhost:9090/api/v1/query?query=banking_alerts_generated_total | python3 -m json.tool
# Expected: Shows count > 0
```

---

## 🔍 Monitoring & Troubleshooting

### 6.1 Common Issues

**Issue 1: "Cannot connect to collector"**
```
Cause: Collector not running or endpoint incorrect
Fix: Check docker-compose is running
    docker-compose -f docker-compose.observability.yaml ps
    Should show otel-collector with status "Up"
```

**Issue 2: "No data in Prometheus"**
```
Cause: Collector exporter not configured correctly
Fix: Check otel-collector-config.yaml exporters section
    Verify Prometheus endpoint: prometheus:8888
    Check docker network: docker network ls | grep observability
```

**Issue 3: "Grafana datasource not working"**
```
Cause: Service not accessible from Grafana container
Fix: Ensure services on same network (observability)
    docker-compose -f docker-compose.observability.yaml logs grafana
```

**Issue 4: "High memory usage in collector"**
```
Cause: Memory limits exceeded
Fix: Adjust memory_limiter in otel-collector-config.yaml
    Reduce limit_mib from 512 to 256
    Reduce batch_size from 1024 to 512
```

### 6.2 Debug Mode

Enable debug logging:

```bash
# Set collector to debug level
docker-compose -f docker-compose.observability.yaml exec otel-collector \
  /otelcontribcol --config=/etc/otel-collector-config.yaml --set=service.telemetry.logs.level=debug

# View detailed logs
docker-compose -f docker-compose.observability.yaml logs -f otel-collector
```

### 6.3 Performance Tuning

| Setting | Purpose | Adjustment |
|---------|---------|-------------|
| `batch_size` | Telemetry batch | Increase for high volume |
| `timeout` | Export frequency | Decrease for lower latency |
| `memory_limits` | OOM prevention | Adjust based on load |
| `spike_limit` | Temporary peaks | Set to ~25% of limit |

---

## 🛑 Cleanup

### 7.1 Stop Services

```bash
# Stop all services (keep volumes)
docker-compose -f docker-compose.observability.yaml down

# Stop and remove volumes
docker-compose -f docker-compose.observability.yaml down -v

# Remove specific container
docker-compose -f docker-compose.observability.yaml down -f
```

### 7.2 Clean Data

```bash
# Clear Prometheus data
docker volume rm capstone_prometheus_data

# Clear Grafana data
docker volume rm capstone_grafana_data

# Clear all observability volumes
docker volume ls | grep -i observability | awk '{print $2}' | xargs docker volume rm
```

---

## 📚 Advanced Topics

### 8.1 Tempo Trace Search

In Grafana:
1. Go to **Explore** → Select **Tempo**
2. Use Tag search:
   - `service.name = "banking-notification-agent"`
   - `http.status_code = 200`
   - `customer.id = "CUST001"`

### 8.2 Loki Log Queries

```promql
# Logs from specific service
{job="banking-agent"}

# Urgent alerts only
{job="banking-agent"} | grep "Urgent"

# Error logs
{job="banking-agent"} | regex `(?i)error|exception`

# Correlation with trace
{job="banking-agent"} | json | trace_id="abc123"
```

### 8.3 Custom Alerts (Prometheus)

Create alert rule in `prometheus-config.yaml`:

```yaml
groups:
  - name: banking_alerts
    rules:
      - alert: HighAlertLatency
        expr: histogram_quantile(0.95, rate(banking_alert_generation_duration_seconds_bucket[5m])) > 0.5
        for: 5m
        annotations:
          summary: "Alert generation latency too high"
```

### 8.4 Exporters Configuration

To export to external backends:

**ClickHouse:**
```yaml
exporters:
  clickhouse:
    endpoint: "http://clickhouse:9000"
```

**Datadog:**
```yaml
exporters:
  datadog:
    api:
      key: "${DD_API_KEY}"
```

---

## 📞 Support & Documentation

| Topic | Resource |
|-------|----------|
| OpenTelemetry Docs | https://opentelemetry.io/docs/ |
| Prometheus Queries | https://prometheus.io/docs/prometheus/latest/querying/basics/ |
| Grafana Dashboard | https://grafana.com/docs/grafana/latest/dashboards/ |
| Tempo Traces | https://grafana.com/docs/tempo/latest/ |
| Loki Logs | https://grafana.com/docs/loki/latest/ |
| Docker Compose | https://docs.docker.com/compose/ |

---

## ✅ Success Criteria

You've successfully set up observability when:

- ✅ All 7 containers are running and healthy
- ✅ Grafana accessible at http://localhost:3000 (admin/admin)
- ✅ Prometheus shows targets at http://localhost:9090/targets
- ✅ Banking alerts dashboard loads with visualizations
- ✅ Traces appear in Tempo after running the application
- ✅ Logs appear in Loki
- ✅ Custom metrics (banking_alerts_generated_total) are recorded
- ✅ Alert latency P95 < 1 second

---

## 🎯 Next Steps

1. **Application Integration:**
   - Update `app.py` to import `otel_setup`
   - Use `banking_agent_instrumented` instead of `banking_agent`

2. **Custom Dashboards:**
   - Create business-specific dashboards
   - Set up SLO tracking
   - Configure alert thresholds

3. **Production Readiness:**
   - Use secure TLS certificates
   - Implement authentication (basicauth)
   - Set up persistent storage
   - Configure backup strategy

4. **Phase 2 Enhancements:**
   - Add custom metrics for business KPIs
   - Implement distributed tracing across microservices
   - Set up centralized logging with structured format

---

**Document Version:** 1.0  
**Created:** 2026-07-25  
**Last Updated:** 2026-07-25  
**Status:** ✅ Complete & Ready for Use

🚀 **You're now ready to monitor your Banking Notification Agent in production!**
