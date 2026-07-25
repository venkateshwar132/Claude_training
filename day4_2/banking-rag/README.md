# Banking RAG Chatbot

A sophisticated Retrieval-Augmented Generation (RAG) chatbot designed specifically for banking purposes. Upload banking documents (PDFs or TXT files) and ask questions about them using an AI-powered interface backed by Claude API.

## Features

- 📄 **Document Upload**: Support for PDF and TXT files with automatic text extraction
- 🔍 **Semantic Search**: Uses embeddings to find relevant document sections
- 🤖 **AI Responses**: Claude API generates contextual, accurate answers based on document content
- 💼 **Banking Focus**: Banking-specific system prompt ensuring compliance-aware responses
- 🎨 **Modern UI**: Clean, responsive interface with real-time chat
- 📊 **Document Management**: Track uploaded documents with chunk counts and timestamps

## Architecture

The application follows a classical RAG pattern:

```
User Query
    ↓
[Embeddings] → Query Vector
    ↓
[Vector Search] → Relevant Document Chunks
    ↓
[Context + Query] → Claude API
    ↓
Generated Response with Sources
```

## Tech Stack

### Backend
- **Node.js + Express**: REST API server
- **SQLite3**: Document and embedding storage
- **Xenova/Transformers**: Local embedding generation (all-MiniLM-L6-v2)
- **pdf-parse**: PDF text extraction
- **Anthropic Claude API**: Response generation

### Frontend
- **React 18**: UI framework
- **Axios**: HTTP client
- **React-Markdown**: Formatted response rendering

## Setup Instructions

### Prerequisites
- Node.js 18+ and npm
- Anthropic API key (get from https://console.anthropic.com)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
npm install
```

2. Create `.env` file from template:
```bash
cp .env.example .env
```

3. Add your Anthropic API key to `.env`:
```
ANTHROPIC_API_KEY=your_key_here
PORT=5000
```

4. Start the backend server:
```bash
npm run dev
```

The backend will run on `http://localhost:5000` and initialize the SQLite database automatically.

### Frontend Setup

1. In a new terminal, navigate to the frontend directory:
```bash
cd frontend
npm install
```

2. Start the development server:
```bash
npm start
```

The frontend will open at `http://localhost:3000`.

## Usage

1. **Upload Documents**: 
   - Click "📄 Upload Document" or drag & drop PDF/TXT files
   - The system automatically extracts text and creates embeddings

2. **Ask Questions**:
   - Type questions related to your banking documents
   - The system searches for relevant content and generates answers
   - View source documents cited in each response

3. **View Documents**:
   - Uploaded documents appear in the left sidebar
   - Shows chunk count and upload date

## API Endpoints

### `POST /api/upload`
Upload a banking document for processing.

**Request:**
- Form data with `document` field (PDF or TXT file)

**Response:**
```json
{
  "success": true,
  "message": "Document uploaded successfully",
  "documentId": "uuid",
  "chunksCount": 45
}
```

### `GET /api/documents`
Retrieve list of uploaded documents.

**Response:**
```json
[
  {
    "id": "uuid",
    "filename": "banking_terms.pdf",
    "chunk_count": 45,
    "created_at": "2024-07-11T08:58:00Z"
  }
]
```

### `POST /api/chat`
Query the RAG system.

**Request:**
```json
{
  "query": "What are the interest rates for savings accounts?"
}
```

**Response:**
```json
{
  "response": "Based on the documents...",
  "sources": ["banking_terms.pdf", "rates_2024.pdf"]
}
```

## Document Processing

- **Text Chunking**: Documents are split into 512-token chunks with 50-token overlap
- **Embeddings**: Uses Xenova's all-MiniLM-L6-v2 model (384-dimensional vectors)
- **Vector Search**: Cosine similarity ranking finds top 10 relevant chunks
- **Context Window**: Top 5 chunks passed to Claude for response generation

## Banking System Prompt

The chatbot uses a specialized banking system prompt that ensures:
- Accurate information from provided documents
- Professional compliance-aware tone
- Referral to bank staff for sensitive transactions
- Clear uncertainty communication
- Appropriate disclaimers

## Performance Considerations

- **Memory**: Embeddings model loads into GPU memory when first used
- **Processing**: PDF extraction and chunking happens server-side
- **Storage**: SQLite database stores all embeddings and chunks
- **Latency**: First query may take longer due to model loading

## Troubleshooting

### API Key Error
```
Error: ANTHROPIC_API_KEY is not set
```
Ensure your `.env` file contains a valid API key.

### Module Not Found
```
npm ERR! code MODULE_NOT_FOUND
```
Run `npm install` in both `backend` and `frontend` directories.

### Database Lock
```
Error: database is locked
```
Ensure only one backend instance is running.

### CORS Errors
Verify the frontend proxy is correctly configured to `http://localhost:5000` in `package.json`.

## Extension Ideas

- Add document deletion/management
- Stream responses for real-time output
- Support for more file types (DOCX, XLSX)
- Multi-user chat history
- Fine-tuned embeddings model
- Advanced filtering and keyword search
- Document tags and categories

## License

MIT
