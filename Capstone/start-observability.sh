#!/bin/bash

# Start full-stack observability setup for Banking Notification Agent
# This script starts all observability backends using Docker Compose

set -e

echo "═══════════════════════════════════════════════════════════════════════════════"
echo "🚀 Starting Smart Banking Notification Agent - Full Stack Observability"
echo "═══════════════════════════════════════════════════════════════════════════════"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create directory for Grafana dashboards if it doesn't exist
if [ ! -d "grafana-dashboards" ]; then
    echo "📁 Creating grafana-dashboards directory..."
    mkdir -p grafana-dashboards
fi

# Start observability stack
echo "🔧 Starting observability infrastructure..."
docker-compose -f docker-compose.observability.yaml up -d

if [ $? -eq 0 ]; then
    echo "✅ Observability stack started successfully!"
    echo ""
else
    echo "❌ Failed to start observability stack"
    exit 1
fi

# Wait for services to be healthy
echo ""
echo "⏳ Waiting for services to be ready..."
sleep 5

# Check Prometheus
echo ""
echo "🔍 Checking Prometheus..."
if curl -s http://localhost:9090/-/healthy > /dev/null 2>&1; then
    echo "✅ Prometheus is healthy at http://localhost:9090"
else
    echo "⚠️  Prometheus may still be starting..."
fi

# Check Grafana
echo ""
echo "🔍 Checking Grafana..."
if curl -s http://localhost:3000/api/health > /dev/null 2>&1; then
    echo "✅ Grafana is healthy at http://localhost:3000"
    echo "   📊 Login with admin/admin"
else
    echo "⚠️  Grafana may still be starting..."
fi

# Check Tempo
echo ""
echo "🔍 Checking Tempo..."
if curl -s http://localhost:3200/status > /dev/null 2>&1; then
    echo "✅ Tempo is healthy at http://localhost:3200"
else
    echo "⚠️  Tempo may still be starting..."
fi

# Check Loki
echo ""
echo "🔍 Checking Loki..."
if curl -s http://localhost:3100/loki/api/v1/status > /dev/null 2>&1; then
    echo "✅ Loki is healthy at http://localhost:3100"
else
    echo "⚠️  Loki may still be starting..."
fi

# Information about the setup
echo ""
echo "═══════════════════════════════════════════════════════════════════════════════"
echo "📊 Observability Stack Status"
echo "═══════════════════════════════════════════════════════════════════════════════"
echo ""
echo "Service Components:"
echo "  • OpenTelemetry Collector: localhost:4317 (gRPC), 4318 (HTTP)"
echo "  • Prometheus: http://localhost:9090"
echo "  • Grafana: http://localhost:3000 (admin/admin)"
echo "  • Tempo (Traces): http://localhost:3200"
echo "  • Loki (Logs): http://localhost:3100"
echo "  • Minio (S3 Storage): http://localhost:9000"
echo ""
echo "Next Steps:"
echo "  1. Install Python dependencies:"
echo "     pip install -r requirements-observability.txt"
echo ""
echo "  2. Configure environment variables (optional):"
echo "     export OTEL_ENABLED=true"
echo "     export OTEL_EXPORTER_OTLP_ENDPOINT=localhost:4317"
echo "     export OTEL_SERVICE_NAME=banking-notification-agent"
echo ""
echo "  3. Start the application with observability:"
echo "     python3 app.py"
echo ""
echo "  4. Access Grafana dashboard:"
echo "     http://localhost:3000"
echo "     • Prometheus should be available as a data source"
echo "     • Import banking-alerts-overview dashboard"
echo ""
echo "═══════════════════════════════════════════════════════════════════════════════"
echo ""

# Display running containers
echo "Running containers:"
docker-compose -f docker-compose.observability.yaml ps

echo ""
echo "✅ Setup complete! Start generating telemetry by running your application."
