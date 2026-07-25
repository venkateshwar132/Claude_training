import express from 'express';
import fileUpload from 'express-fileupload';
import cors from 'cors';
import dotenv from 'dotenv';
import { initializeDatabase, saveDocument, searchDocuments, getDocuments } from './db.js';
import { processDocument } from './documentProcessor.js';
import { generateResponse } from './ragService.js';

dotenv.config();

const app = express();
const PORT = process.env.PORT || 5000;

app.use(cors());
app.use(express.json({ limit: '50mb' }));
app.use(express.urlencoded({ limit: '50mb' }));
app.use(fileUpload({ limits: { fileSize: 50 * 1024 * 1024 } }));

await initializeDatabase();

app.get('/', (req, res) => {
  res.json({
    status: 'ok',
    message: 'Banking RAG Chatbot API',
    version: '1.0.0',
    endpoints: {
      health: 'GET /',
      upload: 'POST /api/upload',
      chat: 'POST /api/chat',
      documents: 'GET /api/documents'
    }
  });
});

app.get('/health', (req, res) => {
  res.json({ status: 'ok', message: 'Backend is running' });
});

app.post('/api/upload', async (req, res) => {
  try {
    if (!req.files || Object.keys(req.files).length === 0) {
      return res.status(400).json({ error: 'No file uploaded' });
    }

    const file = req.files.document;
    const filename = file.name;

    if (!filename.endsWith('.pdf') && !filename.endsWith('.txt')) {
      return res.status(400).json({ error: 'Only PDF and TXT files are supported' });
    }

    console.log(`Processing document: ${filename}`);
    const chunks = await processDocument(file.data, filename);

    const docId = await saveDocument(filename, chunks);

    res.json({
      success: true,
      message: `Document "${filename}" uploaded and processed successfully`,
      documentId: docId,
      chunksCount: chunks.length
    });
  } catch (error) {
    console.error('Upload error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.get('/api/documents', async (req, res) => {
  try {
    const documents = await getDocuments();
    res.json(documents);
  } catch (error) {
    console.error('Error fetching documents:', error);
    res.status(500).json({ error: error.message });
  }
});

app.post('/api/chat', async (req, res) => {
  try {
    const { query } = req.body;

    if (!query || query.trim().length === 0) {
      return res.status(400).json({ error: 'Query cannot be empty' });
    }

    const relevantDocs = await searchDocuments(query);

    if (relevantDocs.length === 0) {
      return res.json({
        response: "I don't have any documents in my knowledge base yet. Please upload banking documents first.",
        sources: []
      });
    }

    const context = relevantDocs
      .slice(0, 5)
      .map(doc => `[From ${doc.filename}] ${doc.content}`)
      .join('\n\n');

    const response = await generateResponse(query, context);

    res.json({
      response,
      sources: [...new Set(relevantDocs.slice(0, 5).map(d => d.filename))]
    });
  } catch (error) {
    console.error('Chat error:', error);
    res.status(500).json({ error: error.message });
  }
});

app.listen(PORT, () => {
  console.log(`Banking RAG backend running on port ${PORT}`);
});
