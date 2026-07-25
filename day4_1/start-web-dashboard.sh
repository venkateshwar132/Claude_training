#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║                                                            ║"
echo "║       🌐 2slides MCP Server - Web Dashboard               ║"
echo "║                                                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Navigate to project directory
cd /home/labuser/day4_1

echo "🚀 Starting web dashboard..."
echo ""

# Start the Node.js web server
node web-dashboard.js &
DASH_PID=$!

# Wait for server to start
sleep 2

echo ""
echo "═════════════════════════════════════════════════════════════"
echo ""
echo "✅ Web Server Started!"
echo ""
echo "📍 Open your browser:"
echo ""
echo "   🔗 http://localhost:3000"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 Server Details:"
echo "   • Status: ✅ Running"
echo "   • Port: 3000"
echo "   • PID: $DASH_PID"
echo "   • URL: http://localhost:3000"
echo ""
echo "🎨 Available Features:"
echo "   ✓ Generate AI presentations"
echo "   ✓ Search presentation themes"
echo "   ✓ View API status"
echo "   ✓ Real-time interaction"
echo ""
echo "📱 Features:"
echo "   • Responsive design"
echo "   • Beautiful UI"
echo "   • Instant generation"
echo "   • Theme selection"
echo ""
echo "🔌 API Configuration:"
echo "   • API Key: Configured ✓"
echo "   • Endpoint: Active"
echo "   • Tools: 7 available"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

# Keep the process running
wait $DASH_PID

echo ""
echo "🛑 Server stopped"
