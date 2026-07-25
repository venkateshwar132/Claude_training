# Getting Started - Step by Step

## Prerequisites Checklist

Before you begin, ensure you have:

- [ ] Node.js 18 or higher installed
  - Check with: `node -v`
  - Download from: https://nodejs.org
  
- [ ] npm installed (comes with Node.js)
  - Check with: `npm -v`
  
- [ ] Anthropic API key
  - Get from: https://console.anthropic.com
  - Looks like: `sk-ant-[long alphanumeric string]`
  
- [ ] A text editor or IDE
  - VS Code, Sublime, etc.
  
- [ ] Terminal/Command Prompt
  - PowerShell on Windows
  - Terminal on macOS/Linux

---

## Installation Steps

### Step 1: Backend Setup (5 minutes)

```bash
# Navigate to backend directory
cd banking-rag/backend

# Install all dependencies
npm install

# Copy environment template
cp .env.example .env

# Open .env file and add your API key
# nano .env        (macOS/Linux)
# notepad .env     (Windows)

# Add this line to .env:
# ANTHROPIC_API_KEY=sk-ant-your-actual-key-here

# Verify it works - check for any errors
npm run dev
```

**Expected Output:**
```
Banking RAG backend running on port 5000
Database initialized
Listening on http://localhost:5000
```

If you see errors about ANTHROPIC_API_KEY, go back and check your `.env` file.

**Leave this terminal running!**

---

### Step 2: Frontend Setup (5 minutes)

Open a **NEW terminal window** and run:

```bash
# Navigate to frontend directory
cd banking-rag/frontend

# Install all dependencies
npm install

# Start the development server
npm start
```

**Expected Output:**
```
Compiled successfully!
You can now view the app in the browser.
Open http://localhost:3000 to view it
```

The app should automatically open in your browser at `http://localhost:3000`

---

## First Run Checklist

You should now see:

- [ ] Banking RAG Chatbot header (blue with 🏦)
- [ ] Left sidebar with "Document Management"
- [ ] Upload button ("📄 Upload Document")
- [ ] Empty documents list
- [ ] Chat interface on the right
- [ ] Empty messages area with greeting
- [ ] Message input box at the bottom

---

## Test It Out (2 minutes)

### Upload Sample Document

1. **Click "📄 Upload Document"** in the left sidebar
2. **Choose file**: `sample_documents/banking_guide.txt`
3. **Wait for success message** (should see ✓)
4. **See document in list**: Check left sidebar

### Ask a Question

1. **Click in the message input** (bottom of chat)
2. **Type a question**: "What are the savings account interest rates?"
3. **Press Enter** or click the send button (➤)
4. **Watch the magic happen**:
   - Spinner appears while processing
   - AI response generated
   - Sources cited below the message

### Try These Questions

After uploading the sample, try asking:

- "What fees do checking accounts have?"
- "How do I report fraud?"
- "Tell me about the different types of accounts"
- "What is the 30-year mortgage rate?"
- "What are the overdraft protection options?"

You should get answers from the document with sources listed!

---

## Configuration (Optional)

### Customize the Banking Prompt

Edit the system prompt to change AI behavior:

1. Open `backend/ragService.js`
2. Find `BANKING_SYSTEM_PROMPT` variable
3. Modify the text to change how the AI responds
4. Save and restart backend server

### Adjust UI Colors

Edit `frontend/src/App.css` to customize colors:

- Header gradient: Look for `#1e3c72` and `#2a5298` (blue tones)
- Button colors: Search for background-color in CSS files
- Component styles: Each component has its own CSS file

### Change Response Model

Edit `backend/ragService.js` to use a different Claude model:

```javascript
// Line ~32, change 'model' to:
model: 'claude-opus-4-8',    // Current
model: 'claude-sonnet-5',     // Faster, cheaper
model: 'claude-haiku-4-5',    // Fastest, cheapest
```

Common Models:
- `claude-opus-4-8` - Most capable, slower, more expensive
- `claude-sonnet-5` - Balanced (recommended)
- `claude-haiku-4-5` - Fast, cheap (not ideal for RAG)

---

## Troubleshooting

### Problem: "ANTHROPIC_API_KEY is not set"

**Solution:**
1. Check `.env` file exists in `backend/` folder
2. Open it and verify your key is there
3. Make sure there are no extra spaces or quotes
4. Restart backend server after saving

**Example correct `.env`:**
```
ANTHROPIC_API_KEY=sk-ant-abc123def456ghi789
PORT=5000
```

### Problem: Page shows "Cannot GET /api/documents"

**Solution:**
1. Check backend terminal - is it still running?
2. Verify it shows "running on port 5000"
3. If crashed, rerun: `npm run dev`
4. Refresh browser (Ctrl+R or Cmd+R)

### Problem: "Cannot find module" or npm errors

**Solution:**
```bash
# In backend or frontend folder, run:
rm -rf node_modules
npm install

# Then restart the server
npm run dev    # backend
npm start      # frontend
```

### Problem: Upload button does nothing

**Solution:**
1. Check browser console for errors (F12)
2. Check backend terminal for error messages
3. Verify file is .txt or .pdf
4. Try a smaller file first

### Problem: Slow first query

**This is normal!** The embedding model loads into memory (~500MB) on first use.
- First query: 3-5 seconds
- Subsequent queries: 1-2 seconds
- Give it time!

### Problem: Still not working?

**Debug steps:**
1. Both terminals showing no errors? Check terminal output
2. Browser console showing red errors? Check frontend
3. Backend terminal showing red errors? Check backend
4. Still stuck? Restart both servers completely

---

## Next Steps

### ✅ After It Works

1. **Upload your own documents**
   - Place banking docs in `sample_documents/`
   - Upload via the UI
   - Test queries

2. **Customize for your needs**
   - Modify banking prompt
   - Adjust UI colors
   - Add your company branding

3. **Share with others**
   - Deploy using Docker: `docker-compose up`
   - Share deployment link
   - Add user authentication

4. **Enhance capabilities**
   - Add more document types
   - Implement conversation memory
   - Add document management features

---

## Useful Commands

```bash
# Backend
cd backend
npm install        # Install dependencies
npm run dev        # Run with auto-reload
npm start          # Run normally
npm test           # Run tests (if added)

# Frontend
cd frontend
npm install        # Install dependencies
npm start          # Run development server
npm run build      # Create production build
npm test           # Run tests

# Docker (if installed)
docker-compose up  # Start all containers
docker-compose down # Stop containers
```

---

## File Locations Reference

| What | Location |
|------|----------|
| Backend server | `backend/server.js` |
| API routes | `backend/server.js` |
| Database | `backend/banking_rag.db` |
| Banking prompt | `backend/ragService.js` |
| React app | `frontend/src/App.jsx` |
| Chat component | `frontend/src/components/ChatInterface.jsx` |
| Upload component | `frontend/src/components/DocumentUpload.jsx` |
| Environment vars | `backend/.env` |
| Sample document | `sample_documents/banking_guide.txt` |

---

## Documentation Files

- **README.md** - Full documentation and API reference
- **QUICKSTART.md** - Quick 5-minute guide
- **ARCHITECTURE.md** - Technical architecture and data flows
- **PROJECT_SUMMARY.md** - High-level project overview
- **GETTING_STARTED.md** - This file!

---

## Important Notes

⚠️ **Before Production:**
- [ ] Replace `.env` with secure secret management
- [ ] Add user authentication
- [ ] Enable HTTPS/TLS
- [ ] Set up audit logging
- [ ] Review security guidelines in README.md
- [ ] Test thoroughly with your banking documents

⚠️ **Keep Secure:**
- Never commit `.env` file
- Never expose API key
- Use HTTPS in production
- Use environment variables for secrets

---

## Support Resources

- 🔍 Check error messages in terminal
- 📖 Read README.md for detailed docs
- 🏗️ See ARCHITECTURE.md for how it works
- 💬 Check browser console (F12) for frontend issues
- 📝 Review code comments for implementation details

---

## Success Indicators

When everything is working correctly:

✅ Backend terminal shows "running on port 5000"
✅ Frontend terminal shows "compiled successfully"
✅ Browser opens to http://localhost:3000
✅ Can upload documents without errors
✅ Can ask questions and get responses
✅ Responses include source documents
✅ No red errors in browser console
✅ No red errors in terminal

---

## You're Ready! 🎉

You now have a fully functional Banking RAG Chatbot!

Next: Upload your banking documents and start asking questions.

Questions? Check the troubleshooting section above or review the documentation files.

Happy chatting! 🏦
