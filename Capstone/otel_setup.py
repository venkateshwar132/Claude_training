"""
OpenTelemetry SDK initialization for Smart Banking Notification AI Agent.
Configures global TracerProvider and MeterProvider for comprehensive observability.
"""

import os
from opentelemetry import trace, metrics
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.sdk.resources import SERVICE_NAME, Resource
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.pymongo import PyMongoInstrumentor
from opentelemetry.instrumentation.redis import RedisInstrumentor


def initialize_otel():
    """Initialize OpenTelemetry with OTLP exporters for traces and metrics."""

    # Get configuration from environment or use defaults
    otel_endpoint = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "localhost:4317")
    service_name = os.getenv("OTEL_SERVICE_NAME", "banking-notification-agent")
    environment = os.getenv("OTEL_ENVIRONMENT", "development")

    # Create resource with service metadata
    resource = Resource.create({
        SERVICE_NAME: service_name,
        "environment": environment,
        "version": "1.0.0",
        "team": "Finance & Technology",
    })

    # Configure OTLP trace exporter
    trace_exporter = OTLPSpanExporter(
        endpoint=otel_endpoint,
        insecure=True,  # Set to False for production with proper certificates
    )

    # Create and set TracerProvider with batch processor
    trace_provider = TracerProvider(resource=resource)
    trace_provider.add_span_processor(
        BatchSpanProcessor(trace_exporter, max_queue_size=2048, max_export_batch_size=512)
    )
    trace.set_tracer_provider(trace_provider)

    # Configure OTLP metric exporter
    metric_reader = PeriodicExportingMetricReader(
        OTLPMetricExporter(
            endpoint=otel_endpoint,
            insecure=True,
        ),
        interval_millis=10000,  # Export metrics every 10 seconds
    )

    # Create and set MeterProvider
    meter_provider = MeterProvider(resource=resource, metric_readers=[metric_reader])
    metrics.set_meter_provider(meter_provider)

    # Enable automatic instrumentation for Python web frameworks and libraries
    _enable_auto_instrumentation()

    return trace_provider, meter_provider


def _enable_auto_instrumentation():
    """Enable automatic instrumentation for common libraries."""
    try:
        # Instrument Flask if available
        FlaskInstrumentor().instrument()
    except Exception:
        pass

    try:
        # Instrument HTTP requests
        RequestsInstrumentor().instrument()
    except Exception:
        pass

    try:
        # Instrument SQLAlchemy (for Phase 2 database support)
        SQLAlchemyInstrumentor().instrument()
    except Exception:
        pass

    try:
        # Instrument PyMongo (for MongoDB support if needed)
        PyMongoInstrumentor().instrument()
    except Exception:
        pass

    try:
        # Instrument Redis (for caching support)
        RedisInstrumentor().instrument()
    except Exception:
        pass


def get_tracer(name: str):
    """Get a named tracer for manual instrumentation."""
    return trace.get_tracer(name)


def get_meter(name: str):
    """Get a named meter for custom metrics."""
    return metrics.get_meter(name)


# Initialize on module import if enabled
if os.getenv("OTEL_ENABLED", "true").lower() == "true":
    try:
        initialize_otel()
    except Exception as e:
        print(f"Warning: Failed to initialize OpenTelemetry: {e}")
        print("Continuing without observability...")
