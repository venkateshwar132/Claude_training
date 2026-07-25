#!/usr/bin/env python3
"""
K6 Results Viewer - Live Dashboard for K6 Test Results
"""

import streamlit as st
import json
import os
import subprocess
from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(page_title="K6 Results Viewer", layout="wide", initial_sidebar_state="expanded")

# Custom CSS
st.markdown("""
    <style>
    .metric-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .metric-value {
        font-size: 32px;
        font-weight: bold;
        margin: 10px 0;
    }
    .metric-label {
        font-size: 14px;
        opacity: 0.9;
    }
    .pass { color: #10b981; }
    .fail { color: #ef4444; }
    .warn { color: #f59e0b; }
    </style>
""", unsafe_allow_html=True)

st.title("🚀 K6 Load Test Results Viewer")
st.markdown("Real-time K6 performance testing dashboard")

# Sidebar for file selection
st.sidebar.header("📋 K6 Results Files")

# Find all K6 results files
results_dir = "/home/labuser/Capstone"
k6_files = []

for file in os.listdir(results_dir):
    if file.endswith('.json') and ('k6' in file or 'load-test' in file or 'results' in file):
        k6_files.append(file)

k6_files.sort(reverse=True)

if k6_files:
    selected_file = st.sidebar.selectbox("Select Results File:", k6_files, key="file_select")
else:
    st.error("❌ No K6 results files found. Run a test first:")
    st.code("k6 run load_test_k6.js --vus 30 --duration 60s --out json=k6_results.json")
    st.stop()

file_path = os.path.join(results_dir, selected_file)

# Load K6 results
try:
    with open(file_path, 'r') as f:
        k6_data = json.load(f)
except Exception as e:
    st.error(f"Error loading file: {e}")
    st.stop()

# Extract metrics from K6 JSON
def extract_k6_metrics(data):
    """Extract metrics from K6 JSON output"""
    metrics = {}

    if 'metrics' in data:
        m = data['metrics']

        # HTTP Request Metrics
        if 'http_req_duration' in m:
            duration = m['http_req_duration'].get('values', {})
            metrics['avg_response'] = duration.get('avg', 0)
            metrics['p95_response'] = duration.get('p(95)', 0)
            metrics['p99_response'] = duration.get('p(99)', 0)
            metrics['min_response'] = duration.get('min', 0)
            metrics['max_response'] = duration.get('max', 0)

        # Request counts
        if 'http_reqs' in m:
            reqs = m['http_reqs'].get('value', 0)
            metrics['total_requests'] = int(reqs)

        # Error rate
        if 'http_req_failed' in m:
            errors = m['http_req_failed'].get('values', {}).get('value', 0)
            metrics['error_rate'] = round(errors * 100, 3)

        # Virtual Users
        if 'vus_max' in m:
            metrics['max_vus'] = m['vus_max'].get('value', 0)

    return metrics

metrics = extract_k6_metrics(k6_data)

# Display Header Stats
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Requests",
        f"{metrics.get('total_requests', 0):,}",
        delta="✅ Completed"
    )

with col2:
    error_rate = metrics.get('error_rate', 0)
    status = "✅ PASS" if error_rate < 0.1 else "⚠️ WARN" if error_rate < 1 else "❌ FAIL"
    st.metric(
        "Error Rate",
        f"{error_rate:.3f}%",
        delta=status
    )

with col3:
    avg_response = metrics.get('avg_response', 0)
    status = "✅" if avg_response < 500 else "⚠️" if avg_response < 1000 else "❌"
    st.metric(
        "Avg Response",
        f"{avg_response:.0f}ms",
        delta=status
    )

with col4:
    p95 = metrics.get('p95_response', 0)
    status = "✅" if p95 < 500 else "⚠️" if p95 < 1000 else "❌"
    st.metric(
        "P95 Response",
        f"{p95:.0f}ms",
        delta=status
    )

st.divider()

# Detailed Metrics
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Response Time Analysis")

    response_data = {
        'Min': metrics.get('min_response', 0),
        'Mean': metrics.get('avg_response', 0),
        'P95': metrics.get('p95_response', 0),
        'P99': metrics.get('p99_response', 0),
        'Max': metrics.get('max_response', 0)
    }

    fig = go.Figure(data=[
        go.Bar(
            x=list(response_data.keys()),
            y=list(response_data.values()),
            marker=dict(
                color=['green', 'blue', 'orange', 'red', 'darkred'],
                line=dict(color='white', width=2)
            ),
            text=[f"{v:.0f}ms" for v in response_data.values()],
            textposition='auto'
        )
    ])

    fig.update_layout(
        title="Response Time Metrics",
        xaxis_title="Metric",
        yaxis_title="Time (ms)",
        height=400,
        template="plotly_white"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("📈 Test Summary")

    summary_data = {
        'Total Requests': metrics.get('total_requests', 0),
        'Error Rate (%)': round(metrics.get('error_rate', 0), 3),
        'Max VUs': int(metrics.get('max_vus', 0)),
        'Avg Response (ms)': round(metrics.get('avg_response', 0), 2),
        'P95 Response (ms)': round(metrics.get('p95_response', 0), 2),
        'P99 Response (ms)': round(metrics.get('p99_response', 0), 2),
        'Min Response (ms)': round(metrics.get('min_response', 0), 2),
        'Max Response (ms)': round(metrics.get('max_response', 0), 2),
    }

    summary_df = pd.DataFrame(list(summary_data.items()), columns=['Metric', 'Value'])
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

st.divider()

# Performance Validation
st.subheader("✅ Performance Validation")

col1, col2, col3 = st.columns(3)

with col1:
    p95 = metrics.get('p95_response', 0)
    target = 500
    passed = p95 < target

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=p95,
        title={'text': "P95 Response (< 500ms)"},
        gauge={
            'axis': {'range': [0, 1000]},
            'bar': {'color': "green" if passed else "red"},
            'steps': [
                {'range': [0, 500], 'color': "lightgreen"},
                {'range': [500, 1000], 'color': "lightyellow"},
                {'range': [1000, 2000], 'color': "lightcoral"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': target
            }
        }
    ))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    error_rate = metrics.get('error_rate', 0)
    target = 0.1
    passed = error_rate < target

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=error_rate,
        title={'text': "Error Rate (< 0.1%)"},
        gauge={
            'axis': {'range': [0, 1]},
            'bar': {'color': "green" if passed else "red"},
            'steps': [
                {'range': [0, 0.1], 'color': "lightgreen"},
                {'range': [0.1, 0.5], 'color': "lightyellow"},
                {'range': [0.5, 1], 'color': "lightcoral"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': target
            }
        }
    ))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

with col3:
    avg_response = metrics.get('avg_response', 0)
    target = 500
    passed = avg_response < target

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=avg_response,
        title={'text': "Avg Response (< 500ms)"},
        gauge={
            'axis': {'range': [0, 1000]},
            'bar': {'color': "green" if passed else "red"},
            'steps': [
                {'range': [0, 500], 'color': "lightgreen"},
                {'range': [500, 1000], 'color': "lightyellow"},
                {'range': [1000, 2000], 'color': "lightcoral"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': target
            }
        }
    ))
    fig.update_layout(height=350)
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Run New Test
st.subheader("🚀 Run New K6 Test")

col1, col2 = st.columns(2)

with col1:
    vus = st.slider("Virtual Users (VUs):", 1, 200, 30, step=10)

with col2:
    duration = st.slider("Duration (seconds):", 10, 600, 60, step=10)

if st.button("▶️ Run K6 Test", key="run_test"):
    with st.spinner("🧪 Running K6 test..."):
        cmd = [
            "k6", "run", "load_test_k6.js",
            "--vus", str(vus),
            "--duration", f"{duration}s",
            "--out", "json=k6_results.json"
        ]

        try:
            os.chdir("/home/labuser/Capstone")
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=duration+30)

            # Display output
            st.code(result.stdout, language="bash")

            if result.returncode == 0:
                st.success("✅ Test completed successfully!")
                st.rerun()
            else:
                st.error(f"❌ Test failed: {result.stderr}")
        except subprocess.TimeoutExpired:
            st.error("⏱️ Test timed out")
        except Exception as e:
            st.error(f"Error: {e}")

st.divider()

# Raw JSON
with st.expander("📋 Raw K6 JSON Data"):
    st.json(k6_data)

# Footer
st.divider()
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🔄 Refresh Results"):
        st.rerun()

with col2:
    st.markdown(f"**File:** {selected_file}")

with col3:
    st.markdown(f"**Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Links
st.info("""
    📍 **Other Dashboards:**
    - [Banking Dashboard](http://localhost:8501)
    - [K6 Dashboard](http://localhost:5000)
    - [Python Load Test Dashboard](http://localhost:8502)
""")
