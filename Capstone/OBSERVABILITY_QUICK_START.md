# ⚡ Observability Quick Start (5 Minutes)

## Step 1: Check Prerequisites (30 seconds)
```bash
docker --version              # Should be 20.10+
docker-compose --version      # Should be 1.29+
python3 --version             # Should be 3.8+
```

## Step 2: Install Dependencies (1 minute)
```bash
pip install -r requirements-observability.txt
```

## Step 3: Start Stack (1 minute)
```bash
./start-observability.sh
# Or: docker-compose -f docker-compose.observability.yaml up -d
```

## Step 4: Verify (1 minute)
```bash
python3 test-observability.py
```

## Step 5: Access Grafana (30 seconds)
```
http://localhost:3000
Username: admin
Password: admin
```

✅ **Done! You have a fully operational observability stack.**

---

## Key URLs

| Service | URL |
|---------|-----|
| **Grafana** | http://localhost:3000 (admin/admin) |
| **Prometheus** | http://localhost:9090 |
| **Tempo** | http://localhost:3200 |
| **Loki** | http://localhost:3100 |
| **Collector** | localhost:4317 (gRPC) |

---

## Generate Sample Telemetry

```bash
# Option 1: Direct Python
python3 -c "
from banking_agent_instrumented import generate_dashboard_data_instrumented
data = generate_dashboard_data_instrumented()
print(f'✅ Generated telemetry for {len(data[\"customers\"])} customers')
"

# Option 2: With environment setup
export OTEL_ENABLED=true
export OTEL_EXPORTER_OTLP_ENDPOINT=localhost:4317
python3 app.py
```

---

## View Metrics

**In Grafana:**
1. Go to **Dashboards** → **Banking Alerts Overview**
2. Select time range (e.g., last 5 minutes)
3. View real-time alert metrics

**In Prometheus:**
1. Go to http://localhost:9090
2. Search for `banking_alerts_generated_total`
3. See current metric value

---

## Stop Services

```bash
# Stop all containers
docker-compose -f docker-compose.observability.yaml down

# Stop and remove data
docker-compose -f docker-compose.observability.yaml down -v
```

---

## Troubleshooting (2 minutes)

### "Cannot connect to Grafana"
```bash
docker-compose -f docker-compose.observability.yaml ps
# Check if all containers show "Up" status
```

### "No metrics in Prometheus"
```bash
docker-compose -f docker-compose.observability.yaml logs otel-collector
# Look for export errors
```

### "High memory usage"
```bash
docker stats
# If collector > 500MB, restart it:
docker-compose -f docker-compose.observability.yaml restart otel-collector
```

---

## Common Queries

### Alert Rate
```promql
rate(banking_alerts_generated_total[1m])
```

### P95 Latency
```promql
histogram_quantile(0.95, rate(banking_alert_generation_duration_seconds_bucket[5m]))
```

### Alerts by Category
```promql
sum(increase(banking_alerts_by_category_total[1h])) by (category)
```

---

📚 **Full docs:** See `OBSERVABILITY_SETUP_GUIDE.md`

✅ **All 4 steps complete. You're ready to go!**
