import sqlite3 from 'sqlite3';
import { open } from 'sqlite';
import { getEmbedding } from './embeddings.js';
import { v4 as uuidv4 } from 'uuid';

let db;

export async function initializeDatabase() {
  db = await open({
    filename: './banking_rag.db',
    driver: sqlite3.Database
  });

  await db.exec(`
    CREATE TABLE IF NOT EXISTS documents (
      id TEXT PRIMARY KEY,
      filename TEXT NOT NULL,
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS chunks (
      id TEXT PRIMARY KEY,
      document_id TEXT NOT NULL,
      content TEXT NOT NULL,
      embedding TEXT NOT NULL,
      created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
      FOREIGN KEY(document_id) REFERENCES documents(id)
    );

    CREATE INDEX IF NOT EXISTS idx_document_id ON chunks(document_id);
  `);

  console.log('Database initialized');
}

export async function saveDocument(filename, chunks) {
  const docId = uuidv4();

  await db.run(
    'INSERT INTO documents (id, filename) VALUES (?, ?)',
    [docId, filename]
  );

  for (const chunk of chunks) {
    const chunkId = uuidv4();
    const embedding = await getEmbedding(chunk);

    await db.run(
      'INSERT INTO chunks (id, document_id, content, embedding) VALUES (?, ?, ?, ?)',
      [chunkId, docId, chunk, JSON.stringify(embedding)]
    );
  }

  console.log(`Saved ${chunks.length} chunks for document ${filename}`);
  return docId;
}

function cosineSimilarity(a, b) {
  const dotProduct = a.reduce((sum, val, i) => sum + val * b[i], 0);
  const magnitude_a = Math.sqrt(a.reduce((sum, val) => sum + val * val, 0));
  const magnitude_b = Math.sqrt(b.reduce((sum, val) => sum + val * val, 0));
  return dotProduct / (magnitude_a * magnitude_b);
}

export async function searchDocuments(query, topK = 10) {
  const queryEmbedding = await getEmbedding(query);

  const chunks = await db.all('SELECT c.id, c.content, c.embedding, d.filename FROM chunks c JOIN documents d ON c.document_id = d.id');

  const scored = chunks
    .map(chunk => ({
      ...chunk,
      score: cosineSimilarity(queryEmbedding, JSON.parse(chunk.embedding))
    }))
    .sort((a, b) => b.score - a.score)
    .slice(0, topK);

  return scored;
}

export async function getDocuments() {
  const documents = await db.all(
    `SELECT d.id, d.filename, COUNT(c.id) as chunk_count, d.created_at
     FROM documents d
     LEFT JOIN chunks c ON d.id = c.document_id
     GROUP BY d.id
     ORDER BY d.created_at DESC`
  );

  return documents;
}
