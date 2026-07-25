#!/bin/bash

# Banking RAG Chatbot Setup Script

echo "🏦 Banking RAG Chatbot - Setup"
echo "======================================"

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Node.js installation
if ! command -v node &> /dev/null; then
    echo -e "${YELLOW}Node.js is not installed. Please install Node.js 18+${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Node.js found$(node -v)${NC}"

# Backend setup
echo -e "\n${BLUE}Setting up backend...${NC}"
cd backend

if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo -e "${YELLOW}⚠ Please edit backend/.env and add your ANTHROPIC_API_KEY${NC}"
fi

echo "Installing backend dependencies..."
npm install

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Backend setup complete${NC}"
else
    echo -e "${YELLOW}✗ Backend setup failed${NC}"
    exit 1
fi

# Frontend setup
echo -e "\n${BLUE}Setting up frontend...${NC}"
cd ../frontend

echo "Installing frontend dependencies..."
npm install

if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Frontend setup complete${NC}"
else
    echo -e "${YELLOW}✗ Frontend setup failed${NC}"
    exit 1
fi

# Summary
echo -e "\n${GREEN}======================================"
echo "Setup complete! 🎉"
echo "=====================================${NC}"
echo ""
echo "To start the application:"
echo ""
echo "1. Backend (in banking-rag/backend):"
echo -e "   ${BLUE}npm run dev${NC}"
echo ""
echo "2. Frontend (in banking-rag/frontend):"
echo -e "   ${BLUE}npm start${NC}"
echo ""
echo "Frontend will be available at: http://localhost:3000"
echo "Backend API will be available at: http://localhost:5000"
echo ""
echo -e "${YELLOW}Important: Make sure to set ANTHROPIC_API_KEY in backend/.env${NC}"
