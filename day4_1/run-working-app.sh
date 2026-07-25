#!/bin/bash

echo "╔════════════════════════════════════════════════════════════╗"
echo "║     2slides MCP Server - Working Application Setup        ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Set the API key (in case it's needed)
export API_KEY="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"

echo "📍 Starting 2slides MCP Server with API Key..."
echo ""

# Start the MCP server in the background
cd /home/labuser/day4_1/2slides-mcp
echo "🚀 Starting MCP Server..."
node dist/server.js &
MCP_PID=$!
echo "✅ MCP Server started (PID: $MCP_PID)"
echo ""

sleep 2

echo "═════════════════════════════════════════════════════════════"
echo ""
echo "📊 Server Information:"
echo "   • Process ID: $MCP_PID"
echo "   • Status: Running"
echo "   • Protocol: MCP (Model Context Protocol)"
echo ""
echo "📚 Available Tools:"
echo "   • themes_search - Search presentation themes"
echo "   • slides_generate - Generate slides with theme"  
echo "   • slides_create_pdf_slides - Create custom slides"
echo "   • slides_create_like_this - Custom from style reference"
echo "   • slides_generate_narration - Add voice narration"
echo "   • jobs_get - Check job status"
echo ""
echo "💡 Usage:"
echo "   The MCP server is now running and ready for:"
echo "   1. Claude Desktop integration"
echo "   2. Custom MCP client applications"
echo "   3. Node.js applications via stdio"
echo ""
echo "🔗 Integration Examples:"
echo ""
echo "   Option A - Claude Desktop:"
echo "   Edit ~/.config/Claude/claude_desktop_config.json"
echo ""
echo "   Option B - Node.js Application:"
echo "   const { spawn } = require('child_process');"
echo "   const mcp = spawn('node', ['dist/server.js'], {"
echo "     env: { API_KEY: 'your_key' }"
echo "   });"
echo ""
echo "═════════════════════════════════════════════════════════════"
echo ""
echo "Press Ctrl+C to stop the server..."
echo ""

# Keep the server running
wait $MCP_PID

echo ""
echo "🛑 Server stopped"
