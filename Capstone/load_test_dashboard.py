"""
Load Test Results Dashboard Visualization
Displays load test metrics in Streamlit dashboard
"""

import streamlit as st
import json
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import os

st.set_page_config(page_title="Load Test Dashboard", layout="wide")

def load_results(filename='load-test-results.json'):
    """Load test results from JSON file"""
    if not os.path.exists(filename):
        return None
    with open(filename, 'r') as f:
        return json.load(f)

def create_response_time_chart(response_times):
    """Create response time distribution chart"""
    data = []
    for endpoint, stats in response_times.items():
        data.append({
            'Endpoint': endpoint,
            'Min': stats['min'],
            'Mean': stats['mean'],
            'P95': stats['p95'],
            'P99': stats['p99'],
            'Max': stats['max']
        })

    df = pd.DataFrame(data)

    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=df['Endpoint'],
        y=df['Min'],
        name='Min',
        marker_color='lightgreen'
    ))

    fig.add_trace(go.Bar(
        x=df['Endpoint'],
        y=df['Mean'],
        name='Mean',
        marker_color='skyblue'
    ))

    fig.add_trace(go.Bar(
        x=df['Endpoint'],
        y=df['P95'],
        name='P95',
        marker_color='orange'
    ))

    fig.add_trace(go.Bar(
        x=df['Endpoint'],
        y=df['P99'],
        name='P99',
        marker_color='red'
    ))

    fig.update_layout(
        title='Response Times by Endpoint (ms)',
        barmode='group',
        hovermode='x unified',
        height=400,
        template='plotly_white'
    )

    return fig

def create_throughput_chart(summary):
    """Create throughput visualization"""
    throughput = summary['throughput']

    fig = go.Figure(data=[
        go.Bar(
            x=['Dashboard Loads', 'Alerts Generated', 'Overall RPS'],
            y=[
                throughput['dashboard_loads_per_sec'],
                throughput['alerts_per_sec'],
                throughput['requests_per_second']
            ],
            marker_color=['#1f77b4', '#ff7f0e', '#2ca02c'],
            text=[
                f"{throughput['dashboard_loads_per_sec']:.2f}",
                f"{throughput['alerts_per_sec']:.2f}",
                f"{throughput['requests_per_second']:.2f}"
            ],
            textposition='auto'
        )
    ])

    fig.update_layout(
        title='Throughput (Requests per Second)',
        yaxis_title='Requests/Second',
        height=400,
        template='plotly_white'
    )

    return fig

def create_performance_gauge(value, target, title):
    """Create performance gauge chart"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        title={'text': title},
        delta={'reference': target},
        gauge={
            'axis': {'range': [0, target * 1.5]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, target * 0.5], 'color': "lightgreen"},
                {'range': [target * 0.5, target], 'color': "yellow"},
                {'range': [target, target * 1.5], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': target
            }
        }
    ))

    fig.update_layout(height=350)
    return fig

def create_status_table(response_times):
    """Create endpoint status table"""
    data = []
    for endpoint, stats in response_times.items():
        status = "✅ PASS" if stats['p95'] < 500 else "⚠️ WARN" if stats['p95'] < 1000 else "❌ FAIL"
        data.append({
            'Endpoint': endpoint.replace('_', ' ').title(),
            'Min (ms)': stats['min'],
            'Mean (ms)': stats['mean'],
            'P95 (ms)': stats['p95'],
            'P99 (ms)': stats['p99'],
            'Max (ms)': stats['max'],
            'Count': stats['count'],
            'Status': status
        })

    return pd.DataFrame(data)

def main():
    st.title("🚀 Load Test Results Dashboard")

    # Load results
    results = load_results()

    if results is None:
        st.warning("⚠️ No load test results found. Run load test first:")
        st.code("python load_test_runner.py --users 50 --duration 120")
        return

    summary = results['summary']
    response_times = results['response_times']
    errors = results['errors']

    # Header
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Requests",
            f"{summary['total_requests']:,}",
            f"+{summary['throughput']['requests_per_second']:.1f} RPS"
        )

    with col2:
        error_rate = (summary['total_errors'] / max(summary['total_requests'], 1)) * 100
        st.metric(
            "Error Rate",
            f"{error_rate:.2f}%",
            f"{summary['total_errors']} errors"
        )

    with col3:
        st.metric(
            "Test Duration",
            f"{summary['total_duration_seconds']:.1f}s",
            f"{summary['num_users']} users"
        )

    with col4:
        avg_response = response_times['alert_generation']['mean']
        st.metric(
            "Avg Response Time",
            f"{avg_response:.0f}ms",
            "Alert Generation"
        )

    st.divider()

    # Response Times
    st.subheader("📊 Response Time Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(create_response_time_chart(response_times), use_container_width=True)

    with col2:
        st.plotly_chart(create_throughput_chart(summary), use_container_width=True)

    st.divider()

    # Performance Gauges
    st.subheader("🎯 Performance Against Targets")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.plotly_chart(
            create_performance_gauge(
                response_times['alert_generation']['p95'],
                500,
                "Alert Generation P95"
            ),
            use_container_width=True
        )

    with col2:
        st.plotly_chart(
            create_performance_gauge(
                summary['throughput']['requests_per_second'],
                100,
                "Throughput (RPS)"
            ),
            use_container_width=True
        )

    with col3:
        st.plotly_chart(
            create_performance_gauge(
                100 - error_rate,
                95,
                "Success Rate %"
            ),
            use_container_width=True
        )

    st.divider()

    # Endpoint Status
    st.subheader("📈 Endpoint Status")
    st.dataframe(create_status_table(response_times), use_container_width=True)

    st.divider()

    # Detailed Metrics
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("⏱️ Response Time Percentiles")
        for endpoint, stats in response_times.items():
            with st.expander(f"📍 {endpoint.replace('_', ' ').title()}"):
                col1, col2, col3 = st.columns(3)
                col1.metric("P50 (Median)", f"{stats['median']:.0f} ms")
                col2.metric("P95", f"{stats['p95']:.0f} ms", stats['status'])
                col3.metric("P99", f"{stats['p99']:.0f} ms")

    with col2:
        st.subheader("🔢 Load Test Configuration")
        col1, col2, col3 = st.columns(3)
        col1.metric("Users", summary['num_users'])
        col2.metric("Duration", f"{summary['total_duration_seconds']:.0f}s")
        col3.metric("Total RPS", f"{summary['throughput']['requests_per_second']:.2f}")

    st.divider()

    # Test Execution Info
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("ℹ️ Test Information")
        st.write(f"**Test Timestamp:** {summary['timestamp']}")
        st.write(f"**Test Duration:** {summary['total_duration_seconds']:.2f} seconds")
        st.write(f"**Concurrent Users:** {summary['num_users']}")

    with col2:
        st.subheader("✅ Performance Summary")
        passed = sum(1 for v in response_times.values() if v['p95'] < 500)
        total = len(response_times)
        st.write(f"**Endpoints Passed:** {passed}/{total} (P95 < 500ms)")
        st.write(f"**Success Rate:** {(100 - error_rate):.2f}%")
        st.write(f"**Recommendations:** Monitor high P99 values")

    # Raw JSON (expandable)
    with st.expander("📋 Raw Results JSON"):
        st.json(results)

    # Footer
    st.divider()
    st.info(
        "💡 **Interpretation Guide:**\n"
        "- **P95:** 95% of requests complete within this time\n"
        "- **P99:** 99% of requests complete within this time\n"
        "- **RPS:** Requests per second (throughput)\n"
        "- **Target:** P95 < 500ms for alert generation, P95 < 2s for dashboard"
    )

if __name__ == '__main__':
    main()
