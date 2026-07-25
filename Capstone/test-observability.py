#!/usr/bin/env python3
"""
Test script for OpenTelemetry observability setup.
Verifies all components are working correctly.
"""

import os
import sys
import time
import json
import urllib.request
import urllib.error
from datetime import datetime

# Load environment variables
if os.path.exists('.env.observability'):
    with open('.env.observability') as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                key, value = line.strip().split('=', 1)
                os.environ[key] = value

print("╔════════════════════════════════════════════════════════════════════════════════╗")
print("║       OpenTelemetry Observability Setup - Verification Test                   ║")
print("╚════════════════════════════════════════════════════════════════════════════════╝")
print()

# Test 1: Check Python packages
print("📦 Test 1: Verifying Python Dependencies...")
print("─" * 80)

dependencies = [
    "opentelemetry",
    "opentelemetry.sdk",
    "opentelemetry.exporter.otlp",
    "prometheus_client",
]

missing_deps = []
for dep in dependencies:
    try:
        __import__(dep)
        print(f"  ✅ {dep}")
    except ImportError:
        print(f"  ❌ {dep} - NOT INSTALLED")
        missing_deps.append(dep)

if missing_deps:
    print("\n⚠️  Missing dependencies. Install with:")
    print("   pip install -r requirements-observability.txt")
    print()
else:
    print("  ✅ All dependencies installed!")

print()

# Test 2: Check OpenTelemetry initialization
print("🔧 Test 2: Verifying OpenTelemetry Initialization...")
print("─" * 80)

try:
    from otel_setup import initialize_otel, get_tracer, get_meter
    print("  ✅ otel_setup.py loaded successfully")

    if os.getenv("OTEL_ENABLED", "true").lower() == "true":
        tracer = get_tracer(__name__)
        meter = get_meter(__name__)
        print("  ✅ Tracer initialized")
        print("  ✅ Meter initialized")
    else:
        print("  ℹ️  OTEL_ENABLED=false (observability disabled)")
except Exception as e:
    print(f"  ❌ Error initializing OpenTelemetry: {e}")

print()

# Test 3: Check service connectivity
print("🌐 Test 3: Verifying Service Connectivity...")
print("─" * 80)

services = {
    "OpenTelemetry Collector (gRPC)": "localhost:4317",
    "OpenTelemetry Collector (HTTP)": ("localhost", 4318),
    "Prometheus": ("localhost", 9090),
    "Grafana": ("localhost", 3000),
    "Tempo": ("localhost", 3200),
    "Loki": ("localhost", 3100),
}

for service_name, endpoint in services.items():
    try:
        if isinstance(endpoint, tuple):
            host, port = endpoint
            # HTTP check
            url = f"http://{host}:{port}/"
            if "Prometheus" in service_name:
                url = f"http://{host}:{port}/-/healthy"
            elif "Grafana" in service_name:
                url = f"http://{host}:{port}/api/health"
            elif "Tempo" in service_name:
                url = f"http://{host}:{port}/status"
            elif "Loki" in service_name:
                url = f"http://{host}:{port}/loki/api/v1/status"

            req = urllib.request.Request(url)
            response = urllib.request.urlopen(req, timeout=2)
            print(f"  ✅ {service_name}: {host}:{port}")
        else:
            print(f"  ℹ️  {service_name}: {endpoint} (gRPC - skipping HTTP check)")
    except Exception as e:
        print(f"  ❌ {service_name}: {endpoint} - {type(e).__name__}")

print()

# Test 4: Check Prometheus data
print("📊 Test 4: Verifying Prometheus Data...")
print("─" * 80)

try:
    url = "http://localhost:9090/api/v1/targets"
    req = urllib.request.Request(url)
    response = urllib.request.urlopen(req, timeout=5)
    data = json.loads(response.read().decode())

    if "data" in data:
        active_targets = sum(1 for t in data["data"].get("activeTargets", []))
        print(f"  ✅ Prometheus active targets: {active_targets}")

        # List some targets
        for target in data["data"].get("activeTargets", [])[:5]:
            labels = target.get("labels", {})
            job = labels.get("job", "unknown")
            print(f"     • {job}")
    else:
        print("  ⚠️  Could not parse Prometheus targets")
except Exception as e:
    print(f"  ❌ Could not query Prometheus: {type(e).__name__}")

print()

# Test 5: Check banking agent instrumentation
print("🏦 Test 5: Verifying Banking Agent Instrumentation...")
print("─" * 80)

try:
    from banking_agent_instrumented import (
        generate_alerts_instrumented,
        get_sample_customers_instrumented,
    )
    print("  ✅ banking_agent_instrumented.py loaded")

    # Try to generate some alerts
    print("  ⏳ Generating sample alerts (this may take a moment)...")
    customers = get_sample_customers_instrumented()
    print(f"  ✅ Loaded {len(customers)} sample customers")

    alerts = generate_alerts_instrumented(customers[0])
    print(f"  ✅ Generated {len(alerts)} alerts for {customers[0].name}")

except Exception as e:
    print(f"  ⚠️  Could not test banking agent: {e}")

print()

# Test 6: Check Grafana datasources
print("📈 Test 6: Verifying Grafana Datasources...")
print("─" * 80)

try:
    url = "http://localhost:3000/api/datasources"
    req = urllib.request.Request(url)
    req.add_header("Authorization", "Basic YWRtaW46YWRtaW4=")  # admin:admin base64
    response = urllib.request.urlopen(req, timeout=5)
    datasources = json.loads(response.read().decode())

    print(f"  ✅ Found {len(datasources)} datasources:")
    for ds in datasources:
        status = "✅" if ds.get("isDefault") else "  "
        print(f"     {status} {ds['name']} ({ds['type']})")
except Exception as e:
    print(f"  ⚠️  Could not query Grafana datasources: {type(e).__name__}")

print()

# Test 7: Check Docker containers
print("🐳 Test 7: Verifying Docker Containers...")
print("─" * 80)

try:
    import subprocess
    result = subprocess.run(
        ["docker-compose", "-f", "docker-compose.observability.yaml", "ps", "--services"],
        capture_output=True,
        text=True,
        timeout=5
    )

    if result.returncode == 0:
        services = result.stdout.strip().split('\n')
        print(f"  ✅ Docker Compose services:")
        for service in services:
            print(f"     • {service}")
    else:
        print("  ⚠️  Could not list Docker services")
except Exception as e:
    print(f"  ℹ️  Docker Compose check: {type(e).__name__}")

print()

# Summary
print("╔════════════════════════════════════════════════════════════════════════════════╗")
print("║                          Verification Complete                                ║")
print("╚════════════════════════════════════════════════════════════════════════════════╝")
print()

print("📌 Next Steps:")
print("   1. If all tests passed:")
print("      • Open http://localhost:3000 in your browser")
print("      • Login with admin/admin")
print("      • Verify Prometheus datasource is working")
print()
print("   2. If some tests failed:")
print("      • Check docker-compose.observability.yaml configuration")
print("      • Ensure Docker daemon is running")
print("      • Review service logs: docker-compose -f docker-compose.observability.yaml logs")
print()
print("   3. To start generating telemetry:")
print("      • Run your application with OTEL_ENABLED=true")
print("      • Use banking_agent_instrumented instead of banking_agent")
print("      • Metrics will appear in Prometheus and Grafana")
print()
print("📚 Documentation: See OBSERVABILITY_SETUP_GUIDE.md")
print()
