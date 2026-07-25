# Banking RAG Chatbot - Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    User Browser                              │
│                  React Frontend                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Chat Interface    │  Document Manager              │   │
│  │  - Messages        │  - Upload UI                   │   │
│  │  - Input           │  - Document List              │   │
│  │  - Real-time UI    │  - Chunk Preview              │   │
│  └──────────────────────────────────────────────────────┘   │
└────────────────┬────────────────────────────────────────────┘
                 │ REST API (Axios)
                 │ HTTP/CORS
┌────────────────▼────────────────────────────────────────────┐
│           Express.js Backend Server                          │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐   │
│  │           API Layer (Routes)                         │   │
│  │  • POST /api/upload       - Document upload         │   │
│  │  • POST /api/chat         - Query RAG system        │   │
│  │  • GET /api/documents     - List documents          │   │
│  └──────────────────────────────────────────────────────┘   │
│                        │                                     │
│  ┌─────────────────────┼──────────────────────────────┐    │
│  │                     │                               │    │
│  ▼                     ▼                               ▼    │
│  Document          RAG Service               Embeddings    │
│  Processor         (Claude API)              Generator     │
│  ┌───────────┐    ┌──────────────┐        ┌──────────┐   │
│  │ PDF Parse │    │ System Prompt│        │Xenova   │   │
│  │ Text Ext. │    │ Context Gen. │        │Trans.   │   │
│  │ Chunking  │    │ API Call     │        │MiniLM   │   │
│  └───────/───┘    └──────────────┘        └──────────┘   │
│       │                 │                        │         │
│       └─────────────────┼────────────────────────┘         │
│                         │                                   │
│  ┌──────────────────────▼──────────────────────────────┐  │
│  │           Database Layer (SQLite)                   │  │
│  │  ┌─────────────────────────────────────────────┐    │  │
│  │  │ Documents Table     │ Chunks Table          │    │  │
│  │  │ • id (UUID)         │ • id (UUID)           │    │  │
│  │  │ • filename          │ • document_id (FK)    │    │  │
│  │  │ • created_at        │ • content (text)      │    │  │
│  │  │                     │ • embedding (vector)   │    │  │
│  │  │                     │ • created_at          │    │  │
│  │  └─────────────────────────────────────────────┘    │  │
│  │                                                      │  │
│  │  Vector Search: Cosine Similarity Ranking         │  │
│  │  - Query embedding generated                      │  │
│  │  - Top 10 chunks retrieved by similarity         │  │
│  │  - Top 5 passed to Claude for context            │  │
│  └──────────────────────────────────────────────────┘  │
│                         │                               │
└─────────────────────────┼───────────────────────────────┘
                          │
                          │ SQLite File
                          ▼
                  banking_rag.db
```

## Data Flow: Document Upload

```
1. User uploads PDF/TXT file
   │
2. Browser validates file type
   └─► POST /api/upload
       │
3. Backend receives file
   │
4. Document Processor
   ├─► Extract text (PDF parsing / plain text)
   ├─► Split into chunks (512 tokens, 50-token overlap)
   └─► Clean & normalize text
       │
5. For each chunk:
   ├─► Generate embedding (Xenova all-MiniLM-L6-v2)
   ├─► Normalize vector (384-dim)
   └─► Store in SQLite
       │
6. Save document metadata
   └─► Return success response
       │
7. Update document list in UI
```

## Data Flow: Query Processing

```
1. User enters query in chat
   │
2. Browser validates input
   └─► POST /api/chat { query }
       │
3. Backend receives query
   │
4. Generate query embedding
   ├─► tokenize query
   ├─► Pass through embedding model
   └─► Get 384-dimensional vector
       │
5. Vector Search
   ├─► Load all chunk embeddings from DB
   ├─► Compute cosine similarity for each
   ├─► Sort by similarity score
   └─► Select top 10 matches
       │
6. Prepare context
   ├─► Take top 5 retrieved chunks
   ├─► Add document filenames
   └─► Format as context string
       │
7. Generate response via Claude
   ├─► System prompt (banking-focused)
   ├─► User query
   ├─► Retrieved context
   └─► Get response from API
       │
8. Format response
   ├─► Extract text from API response
   ├─► Identify source documents
   └─► Return to frontend
       │
9. Display in chat interface
   ├─► Show AI response with markdown
   ├─► List source documents
   └─► Update chat history
```

## Component Responsibilities

### Backend Components

#### `server.js`
- Express application setup
- Route handlers for API endpoints
- Error handling and middleware

#### `db.js`
- SQLite connection and initialization
- Document storage and retrieval
- Vector search implementation (cosine similarity)
- Database schema management

#### `embeddings.js`
- Lazy-load Xenova transformer model
- Generate embedding vectors for text
- Handle text normalization

#### `documentProcessor.js`
- PDF text extraction via pdf-parse
- TXT file reading
- Intelligent text chunking with overlap
- Text cleaning

#### `ragService.js`
- Banking system prompt definition
- Claude API integration
- Context formatting
- Response generation

### Frontend Components

#### `App.jsx`
- Main application layout
- State management
- Sidebar and chat section layout
- Success/error message handling

#### `ChatInterface.jsx`
- Message display and history
- User input form
- Real-time message streaming UI
- Source document display

#### `DocumentUpload.jsx`
- File input handling
- Drag-and-drop support
- Upload button and feedback

#### `DocumentList.jsx`
- List of uploaded documents
- Metadata display (chunks, dates)
- Empty state handling

## Technology Stack Details

### Embedding Model
- **Xenova/all-MiniLM-L6-v2**
- 384-dimensional vectors
- Runs locally (no external API calls)
- Good balance of speed and quality

### Vector Similarity
- **Cosine Similarity** metric
- Normalized dot product
- Range: -1 to 1 (higher = more similar)

### Text Chunking Strategy
- **Chunk size**: 512 tokens
- **Overlap**: 50 tokens
- **Method**: Sentence-aware splitting
- **Purpose**: Maintain context while managing complexity

### Banking System Prompt
Ensures:
- Compliance-aware responses
- Professional tone
- Uncertainty acknowledgment
- Referral to human staff for sensitive ops
- Citation of sources

## Scalability Considerations

### Current Limitations
- Single-user, single-server deployment
- In-memory embeddings model
- SQLite for single concurrent access
- No distributed search

### Future Improvements
1. **Multi-user**: Add authentication and user management
2. **Scaling**: Replace SQLite with PostgreSQL + pgvector
3. **Performance**:
   - Document caching
   - Response caching
   - Background processing for indexing
4. **Infrastructure**:
   - Distributed vector search (Pinecone, Weaviate)
   - CDN for frontend
   - API rate limiting
5. **Features**:
   - Conversation history per user
   - Document management/tagging
   - Advanced filtering
   - Streaming responses

## Security Considerations

### Current Safeguards
- API key stored in `.env` (not committed)
- CORS configured for same-origin requests
- File type validation
- Input sanitization
- No user authentication (local dev only)

### Production Recommendations
1. **Authentication**: Implement JWT or OAuth2
2. **Authorization**: Role-based access control
3. **Encryption**: TLS/SSL for data in transit
4. **Secrets**: Use environment-specific secret management
5. **Validation**: Comprehensive input validation
6. **Logging**: Audit logging for compliance
7. **Rate Limiting**: Prevent abuse

## Performance Metrics

### Typical Latencies
- Document upload (small PDF): 2-5 seconds
- File parsing: 1-2 seconds
- Chunk generation: 100ms per chunk
- Embedding generation: 50-100ms per chunk
- First embedding model load: 3-5 seconds
- Vector search: 50-100ms
- API call to Claude: 1-3 seconds
- **Total query latency**: 2-4 seconds (after first query)

### Resource Usage
- **Memory**: 500MB + model (~512MB on first query)
- **Disk**: Database grows with documents (5KB per chunk typical)
- **CPU**: Moderate (spikes during embeddings)

## Database Schema

```sql
CREATE TABLE documents (
  id TEXT PRIMARY KEY,
  filename TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chunks (
  id TEXT PRIMARY KEY,
  document_id TEXT NOT NULL FOREIGN KEY,
  content TEXT NOT NULL,
  embedding TEXT NOT NULL (JSON array),
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_document_id ON chunks(document_id);
```

## Error Handling Strategy

1. **File Upload Errors**
   - Invalid file type → HTTP 400
   - Empty document → HTTP 400
   - Parse failure → HTTP 500

2. **API Errors**
   - Missing API key → HTTP 500
   - Invalid query → HTTP 400
   - API rate limit → HTTP 429

3. **Database Errors**
   - Connection failure → Retry logic
   - Lock contention → Queue mechanism

4. **User-Facing**
   - Show friendly error messages
   - Log detailed errors server-side
   - Suggest recovery actions
