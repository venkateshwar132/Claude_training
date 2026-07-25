import pdf from 'pdf-parse';

const CHUNK_SIZE = 512;
const CHUNK_OVERLAP = 50;

function splitIntoChunks(text, size = CHUNK_SIZE, overlap = CHUNK_OVERLAP) {
  const chunks = [];
  const sentences = text.match(/[^.!?]+[.!?]+/g) || [text];

  let currentChunk = '';

  for (const sentence of sentences) {
    if ((currentChunk + sentence).length > size) {
      if (currentChunk.length > 0) {
        chunks.push(currentChunk.trim());

        const overlapStart = Math.max(0, currentChunk.length - overlap);
        currentChunk = currentChunk.substring(overlapStart) + sentence;
      } else {
        chunks.push(sentence.trim());
        currentChunk = '';
      }
    } else {
      currentChunk += sentence;
    }
  }

  if (currentChunk.length > 0) {
    chunks.push(currentChunk.trim());
  }

  return chunks;
}

export async function processDocument(fileBuffer, filename) {
  let text = '';

  if (filename.endsWith('.pdf')) {
    try {
      const pdfData = await pdf(fileBuffer);
      text = pdfData.text;
    } catch (error) {
      throw new Error(`Failed to parse PDF: ${error.message}`);
    }
  } else if (filename.endsWith('.txt')) {
    text = fileBuffer.toString('utf-8');
  } else {
    throw new Error('Unsupported file format');
  }

  if (!text || text.trim().length === 0) {
    throw new Error('Document is empty');
  }

  const chunks = splitIntoChunks(text);

  if (chunks.length === 0) {
    throw new Error('Failed to create text chunks from document');
  }

  return chunks;
}
