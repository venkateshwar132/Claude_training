#!/bin/bash
set -e

echo "╔════════════════════════════════════════════════════════════╗"
echo "║      2slides MCP Server - Local Setup Script              ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check Node.js
echo "✓ Checking Node.js version..."
NODE_VERSION=$(node -v)
echo "  $NODE_VERSION"

if ! command -v node &> /dev/null; then
    echo "✗ Node.js not found. Please install Node.js 18+"
    exit 1
fi

# Check npm
echo "✓ Checking npm version..."
NPM_VERSION=$(npm -v)
echo "  $NPM_VERSION"

# Navigate to MCP directory
echo ""
echo "📦 Setting up 2slides MCP server..."
cd 2slides-mcp

# Install dependencies
if [ ! -d "node_modules" ]; then
    echo "  Installing dependencies..."
    npm install
    echo "  ✓ Dependencies installed"
else
    echo "  ✓ Dependencies already installed"
fi

# Build the project
echo ""
echo "🔨 Building MCP server..."
if npm run build; then
    echo "  ✓ Build successful"
else
    echo "  ✗ Build failed"
    exit 1
fi

# Verify dist directory
if [ -f "dist/server.js" ]; then
    echo "  ✓ dist/server.js exists"
else
    echo "  ✗ dist/server.js not found"
    exit 1
fi

# Go back
cd ..

# Check environment setup
echo ""
echo "🔑 Checking API key configuration..."
if [ -z "$API_KEY" ]; then
    echo "  ⚠ API_KEY not in environment"
    if [ -f ".env" ]; then
        echo "  ℹ Using .env file for API_KEY"
        source .env
    fi
fi

if [ -z "$API_KEY" ] || [ "$API_KEY" = "demo_key_for_testing" ]; then
    echo "  ⚠ Warning: API_KEY is not configured for production"
    echo "  ℹ Get your key from: https://2slides.com/api"
else
    echo "  ✓ API_KEY is configured"
fi

# Check test app
echo ""
echo "📋 Checking test application..."
if [ -f "test-app.js" ]; then
    echo "  ✓ test-app.js found"
else
    echo "  ✗ test-app.js not found"
fi

# Summary
echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                  Setup Complete! ✓                        ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo ""
echo "1. Run the test application:"
echo "   $ node test-app.js"
echo ""
echo "2. Or start the MCP server directly:"
echo "   $ cd 2slides-mcp && npm start"
echo ""
echo "3. Integrate with Claude Desktop:"
echo "   Edit ~/.config/Claude/claude_desktop_config.json"
echo "   Add the 2slides server with your API_KEY"
echo ""
echo "📚 For detailed instructions, see DEPLOYMENT_GUIDE.md"
echo ""
