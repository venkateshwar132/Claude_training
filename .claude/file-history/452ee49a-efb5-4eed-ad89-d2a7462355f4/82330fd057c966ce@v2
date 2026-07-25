import { pipeline, env } from '@xenova/transformers';

env.allowLocalModels = false;
env.allowRemoteModels = true;

let embedder;

async function initializeEmbedder() {
  if (!embedder) {
    console.log('Loading embeddings model...');
    embedder = await pipeline('feature-extraction', 'Xenova/all-MiniLM-L6-v2');
    console.log('Embeddings model loaded');
  }
}

export async function getEmbedding(text) {
  await initializeEmbedder();

  const cleanText = text.replace(/\s+/g, ' ').trim().substring(0, 512);

  const result = await embedder(cleanText, {
    pooling: 'mean',
    normalize: true
  });

  return Array.from(result.data);
}
