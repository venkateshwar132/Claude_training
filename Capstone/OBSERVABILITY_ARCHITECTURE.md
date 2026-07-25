# 🏗️ Observability Architecture

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     BANKING NOTIFICATION AGENT                              │
│                     (Python + Streamlit)                                    │
│                                                                              │
│  ┌────────────────────────────────────────────────────────────┐             │
│  │  Application Code                                          │             │
│  ├─ app.py (Streamlit Dashboard)                             │             │
│  ├─ banking_agent.py (Alert Rules)                          │             │
│  ├─ banking_agent_instrumented.py (Traces & Metrics)        │             │
│  └─ deployment_server.py (API Server)                       │             │
│                          │                                    │             │
│                          ▼                                    │             │
│  ┌────────────────────────────────────────────────────────────┐             │
│  │  OpenTelemetry SDK (otel_setup.py)                        │             │
│  ├─ TracerProvider (Distributed Tracing)                     │             │
│  ├─ MeterProvider (Metrics Collection)                       │             │
│  ├─ Auto-instrumentation (Flask, requests, SQLAlchemy)       │             │
│  └─ OTLP gRPC Exporter → localhost:4317                      │             │
│                                                              │             │
└──────────────────────────────────────────────────────────────────────────────┘
                          │
                   Traces & Metrics
                    (OTLP Protocol)
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                     OBSERVABILITY BACKEND (Docker)                          │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────┐               │
│  │  OpenTelemetry Collector (Port 4317/4318)               │               │
│  ├─ Receivers:  OTLP gRPC, HTTP, Prometheus               │               │
│  ├─ Processors: Batch, Memory Limiter, Attributes          │               │
│  └─ Exporters:  Prometheus, Tempo, Jaeger, Logs            │               │
│                    │           │          │       │                       │
│                    ▼           ▼          ▼       ▼                       │
│         ┌──────────┴──────┬────────┬──────┴──┬────────┐                   │
│         │                 │        │         │        │                   │
│         ▼                 ▼        ▼         ▼        ▼                   │
│    ┌─────────┐       ┌────────┐  ┌──────┐  ┌──────┐ ┌─────┐             │
│    │Prometheus│       │ Tempo  │  │Jaeger│  │ Loki │ │ Logs│             │
│    │(Metrics) │       │(Traces)│  │ UI   │  │(Logs)│ │     │             │
│    └────┬────┘       └───┬────┘  └──┬───┘  └──┬───┘ └─────┘             │
│         │                │          │        │                            │
└─────────┼────────────────┼──────────┼────────┼────────────────────────────┘
          │                │          │        │
          └────────────────┼──────────┼────────┘
                           │          │
                   Data Sources  for Grafana
                           │          │
                           ▼          ▼
            ┌──────────────────────────────────┐
            │  GRAFANA (Port 3000)             │
            │  • admin / admin                 │
            ├─ Prometheus Data Source          │
            ├─ Tempo Data Source               │
            ├─ Loki Data Source                │
            ├─ Pre-built Dashboards            │
            └─ Alert Configuration             │
```

---

## Data Flow Diagram

```
┌─────────────┐
│ Application │ Generate Alerts, Handle Requests
└──────┬──────┘
       │
       │ Span "generate_alerts"
       │ Trace ID: abc123
       │ Attributes: customer_id, balance, etc.
       │
       ▼
┌──────────────────────────────┐
│ OpenTelemetry SDK            │
│ ├─ Create Span               │
│ ├─ Measure Duration          │
│ ├─ Emit Metrics              │
│ ├─ Capture Exceptions        │
│ └─ Batch & Export            │
└──────────┬───────────────────┘
           │
           │ OTLP Protocol (gRPC)
           │ Endpoint: localhost:4317
           │
           ▼
┌──────────────────────────────┐
│ OpenTelemetry Collector      │
│ ├─ Receive Data              │
│ ├─ Process & Enrich          │
│ ├─ Batch for Efficiency      │
│ └─ Route to Backends         │
└──────────┬────────────────────┘
           │
    ┌──────┼──────┬──────┐
    │      │      │      │
    ▼      ▼      ▼      ▼
  PROM   TEMPO  JAEGER  LOKI
  (Metrics) (Traces) (Traces) (Logs)
    │      │      │      │
    └──────┼──────┼──────┘
           │      │
           ▼      ▼
      ┌─────────────────┐
      │    Grafana      │
      │  Dashboards &   │
      │   Alerts        │
      └─────────────────┘
```

---

## Component Interaction Matrix

```
┌──────────────────┬──────────┬──────────┬──────────┬──────────┐
│ Component        │ Producer │ Consumer │ Protocol │ Port     │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Application      │ Spans    │ None     │ OTLP     │ 4317     │
│                  │ Metrics  │          │ gRPC     │ (out)    │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Collector        │ Metrics  │ Spans    │ HTTP     │ 4318     │
│                  │ Logs     │ Metrics  │ REST     │ 8888     │
│                  │          │ Logs     │ Prometheus│          │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Prometheus       │ Metrics  │ Collector│ HTTP     │ 9090     │
│                  │ Queries  │ Grafana  │ REST     │          │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Tempo            │ Traces   │ Collector│ gRPC     │ 3200     │
│                  │ Queries  │ Grafana  │ REST     │ 14250    │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Loki             │ Logs     │ Collector│ HTTP     │ 3100     │
│                  │ Queries  │ Grafana  │ REST     │          │
├──────────────────┼──────────┼──────────┼──────────┼──────────┤
│ Grafana          │ HTML/JS  │ Prom     │ HTTP     │ 3000     │
│                  │ Alerts   │ Tempo    │ REST     │          │
│                  │          │ Loki     │ WebSocket│          │
└──────────────────┴──────────┴──────────┴──────────┴──────────┘
```

---

## Metrics Pipeline

```
Application
    │
    ├─ Counter:    banking_alerts_generated_total += 1
    │
    ├─ Counter:    banking_alerts_by_category_total[category] += 1
    │
    ├─ Histogram:  banking_alert_generation_duration_seconds += 0.245
    │
    └─ Gauge:      banking_customers_monitored = 3
           │
           ▼
    OpenTelemetry SDK
           │
           ├─ Batch in 10s windows
           ├─ Add attributes (service, version, env)
           └─ Export to Collector
           │
           ▼
    OpenTelemetry Collector
           │
           ├─ Receive via OTLP
           ├─ Process (batch, enrich)
           └─ Export to Prometheus
           │
           ▼
    Prometheus
           │
           ├─ Store in TSDB
           ├─ Calculate quantiles (p50, p95, p99)
           └─ Expose via /metrics
           │
           ▼
    Grafana
           │
           └─ Query & Visualize
               ├─ Graphs
               ├─ Stat panels
               ├─ Pie charts
               └─ Tables
```

---

## Trace Example

```
Trace ID: 4bf92f3577b34da6a3ce929d0e0e4736

Span: generate_alerts
├─ Start Time: 2026-07-25T12:00:00.000Z
├─ Duration: 245ms
├─ Status: OK
│
├─ Attributes:
│  ├─ service.name: banking-notification-agent
│  ├─ span.kind: internal
│  ├─ customer.id: CUST001
│  ├─ customer.name: Raj Kumar
│  ├─ account_balance: 25000
│  └─ alerts_count: 6
│
├─ Events:
│  ├─ Alert Generated (Rule 1, Low Balance)
│  ├─ Alert Generated (Rule 2, EMI Reminder)
│  └─ Alert Generated (Rule 6, CC Utilization)
│
└─ Child Spans: (if any)
   └─ None in this example
```

---

## Deployment Topology

### Development (Current)

```
┌─ Docker Network (observability) ─┐
│                                   │
│  ┌─ Container: otel-collector ─┐  │
│  │  Ports: 4317, 4318, 8888    │  │
│  └──────────────────────────────┘  │
│  ┌─ Container: prometheus ────────┐ │
│  │  Port: 9090                    │ │
│  └────────────────────────────────┘ │
│  ┌─ Container: grafana ──────────┐  │
│  │  Port: 3000                   │  │
│  └───────────────────────────────┘  │
│  ┌─ Container: tempo ────────────┐  │
│  │  Ports: 3200, 14250, 9411    │  │
│  └───────────────────────────────┘  │
│  ┌─ Container: loki ────────────┐   │
│  │  Port: 3100                  │   │
│  └──────────────────────────────┘   │
│  ┌─ Container: minio ───────────┐   │
│  │  Ports: 9000, 9001          │   │
│  └──────────────────────────────┘   │
│                                   │
└───────────────────────────────────┘
        ▲
        │ Host Access
        │ http://localhost:*
        │
┌───────┴──────────────────────────────┐
│ Developer Workstation                │
├─ Browser (Grafana)                  │
├─ Python App (OTEL SDK)              │
└──────────────────────────────────────┘
```

### Production (Future - Kubernetes)

```
┌─ Kubernetes Cluster ──────────────────────────────┐
│                                                   │
│  ┌─ Namespace: observability ──────────────────┐ │
│  │                                              │ │
│  │  ┌─ DaemonSet: otel-collector ─────────┐   │ │
│  │  │ (one per node)                      │   │ │
│  │  └───────────────────────────────────┘   │ │
│  │  ┌─ StatefulSet: prometheus ────────┐     │ │
│  │  │ (persistent PVC)                  │     │ │
│  │  └──────────────────────────────────┘     │ │
│  │  ┌─ StatefulSet: tempo ────────────┐      │ │
│  │  │ (using S3/Minio backend)        │      │ │
│  │  └──────────────────────────────────┘      │ │
│  │  ┌─ StatefulSet: loki ────────────┐       │ │
│  │  │ (using S3/Minio backend)        │       │ │
│  │  └──────────────────────────────────┘      │ │
│  │  ┌─ Deployment: grafana ──────────┐        │ │
│  │  │ (with LoadBalancer)             │        │ │
│  │  └───────────────────────────────┘         │ │
│  │                                              │ │
│  └──────────────────────────────────────────────┘ │
│  ┌─ Namespace: banking-agent ───────────────────┐ │
│  │                                               │ │
│  │  ┌─ Deployment: banking-agent ────────────┐ │ │
│  │  │ (multiple replicas)                   │  │ │
│  │  │ env:                                   │  │ │
│  │  │  OTEL_ENABLED: true                   │  │ │
│  │  │  OTEL_EXPORTER_OTLP_ENDPOINT:         │  │ │
│  │  │    otel-collector.observability:4317  │  │ │
│  │  └────────────────────────────────────────┘ │ │
│  │                                               │ │
│  └────────────────────────────────────────────────┘ │
│                                                   │
└───────────────────────────────────────────────────┘
        ▲
        │ External Access
        │ http://grafana.company.com
        │
┌───────┴──────────────────────────┐
│ Internet                         │
├─ Users, Dashboards              │
└──────────────────────────────────┘
```

---

## Scaling Considerations

```
Low Volume (< 1k events/sec)
├─ Single Collector pod
├─ Prometheus with 30GB storage
├─ Loki with local storage
└─ No additional configuration needed

Medium Volume (1k - 100k events/sec)
├─ 3-5 Collector pods (DaemonSet)
├─ Prometheus with remote storage
├─ Loki with S3 backend
├─ Enable batching (batch_size: 2048)
└─ Tune memory limits

High Volume (> 100k events/sec)
├─ 10+ Collector pods (DaemonSet)
├─ Prometheus sharding (remote storage)
├─ Tempo with S3 backend
├─ Loki with S3, Cassandra, or Elasticsearch backend
├─ Message queue (Kafka) for buffering
└─ Dedicated observability team
```

---

## Security Architecture

```
┌─────────────────────────────────────────────┐
│ TLS/mTLS Layer (Production)                │
├─────────────────────────────────────────────┤
│ App → Collector: TLS + Client Cert          │
│ Collector → Backends: TLS                   │
└────────────┬────────────────────────────────┘
             │
┌────────────▼────────────────────────────────┐
│ Authentication Layer                        │
├─────────────────────────────────────────────┤
│ Grafana: OIDC / LDAP / Local Auth           │
│ Prometheus: Reverse Proxy (Nginx + Auth)    │
│ Tempo: API Key (via reverse proxy)          │
└────────────┬────────────────────────────────┘
             │
┌────────────▼────────────────────────────────┐
│ Authorization/RBAC                          │
├─────────────────────────────────────────────┤
│ Grafana: Teams & Roles                      │
│ Prometheus: Label-based access control      │
│ Tempo: Query filtering by trace attributes  │
└─────────────────────────────────────────────┘
```

---

**Diagram Version:** 1.0  
**Created:** 2026-07-25  
**Status:** ✅ Complete
