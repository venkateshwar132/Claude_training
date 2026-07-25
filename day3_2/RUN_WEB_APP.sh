#!/bin/bash
# Deploy Banking AI Agent Web Interface

echo "🚀 Starting Banking AI Agent Web Interface..."
echo ""
echo "Step 1: Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1

echo "✅ Dependencies installed"
echo ""
echo "Step 2: Starting Streamlit app..."
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🌐 Web Interface Ready!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📍 LOCAL URL: http://localhost:8501"
echo "🔗 Network URL: http://<your-ip>:8501"
echo ""
echo "Press CTRL+C to stop the server"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

streamlit run app.py
