# Quick Start Guide

Get the Banking RAG Chatbot running in 5 minutes!

## 1. Prerequisites

Ensure you have:
- **Node.js 18+** installed (check with `node -v`)
- **npm** (comes with Node.js)
- **Anthropic API key** from https://console.anthropic.com

## 2. Setup Backend

```bash
cd backend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Edit .env and add your API key
# On macOS/Linux:
# nano .env
# On Windows:
# notepad .env
```

Add your API key to `.env`:
```
ANTHROPIC_API_KEY=sk-ant-...your-key-here...
PORT=5000
```

## 3. Setup Frontend

Open a **new terminal** and run:

```bash
cd frontend

# Install dependencies
npm install
```

## 4. Start the Application

**Terminal 1 - Backend:**
```bash
cd backend
npm run dev
```

You should see:
```
Banking RAG backend running on port 5000
Database initialized
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

The app will automatically open at `http://localhost:3000`

## 5. Test It Out

1. **Upload a Document**:
   - Click "📄 Upload Document" in the sidebar
   - Select the sample document: `sample_documents/banking_guide.txt`
   - Wait for "Upload successful" message

2. **Ask a Question**:
   - Type in the chat box: "What are the current interest rates?"
   - Press Enter or click the send button
   - Watch as the bot retrieves relevant information and generates an answer

## 6. Try These Sample Queries

- "What fees do checking accounts have?"
- "How do I report fraud?"
- "What is the interest rate for a 30-year mortgage?"
- "Tell me about the different types of savings accounts"
- "What are the requirements for personal loans?"

## Troubleshooting

### "ANTHROPIC_API_KEY is not set"
1. Check that `.env` file exists in `backend/` directory
2. Verify the key is correctly pasted without extra spaces
3. Make sure you're running `npm run dev` from `backend/` directory

### "Cannot GET /api/documents"
- Ensure backend is running on `http://localhost:5000`
- Check that Node.js server didn't crash (look at terminal output)

### Page won't load
- Make sure frontend is running on `http://localhost:3000`
- Check for CORS errors in browser console (F12)
- Verify both backend and frontend are running

### Slow response time
- First query loads the AI embeddings model (~500MB)
- Subsequent queries are much faster
- Give it time on first use

## Project Structure

```
banking-rag/
├── backend/                 # Express server
│   ├── server.js           # Main API server
│   ├── db.js               # SQLite database operations
│   ├── ragService.js       # Claude API integration
│   ├── embeddings.js       # Text embedding generation
│   ├── documentProcessor.js # PDF/TXT parsing
│   └── package.json        # Dependencies
│
├── frontend/               # React application
│   ├── src/
│   │   ├── App.jsx        # Main component
│   │   ├── index.js       # Entry point
│   │   └── components/    # React components
│   │       ├── ChatInterface.jsx
│   │       ├── DocumentUpload.jsx
│   │       └── DocumentList.jsx
│   └── package.json
│
├── sample_documents/       # Example documents
│   └── banking_guide.txt
│
├── README.md              # Full documentation
└── QUICKSTART.md          # This file
```

## Next Steps

After confirming it works:

1. **Upload Your Own Documents**:
   - Place your banking documents in `sample_documents/`
   - Upload via the web interface

2. **Customize**:
   - Edit the banking system prompt in `backend/ragService.js`
   - Modify UI colors and styling in `frontend/src/App.css`
   - Add more document types in `backend/documentProcessor.js`

3. **Deploy**:
   - Use Docker: `docker-compose up -d`
   - Deploy backend to Heroku/Railway/Fly.io
   - Deploy frontend to Vercel/Netlify

4. **Optimize**:
   - Add response caching
   - Implement user authentication
   - Add document management features
   - Support more file formats

## Getting Help

- Check `README.md` for detailed documentation
- Review API endpoints in `README.md`
- Check browser console (F12) for errors
- Look at terminal output for server logs

Enjoy your Banking RAG Chatbot! 🏦
