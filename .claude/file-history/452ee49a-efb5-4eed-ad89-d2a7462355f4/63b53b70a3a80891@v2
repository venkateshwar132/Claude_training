import fetch from 'node-fetch';

const BANKING_SYSTEM_PROMPT = `You are an expert banking assistant with deep knowledge of financial regulations, products, and services. You provide accurate, professional, and helpful information about banking topics.

IMPORTANT GUIDELINES:
- Always be accurate and cite information from the provided documents
- If you're unsure about information, explicitly state that uncertainty
- For sensitive topics (account changes, fraud, security), recommend contacting the bank directly
- Maintain a professional and helpful tone
- Provide clear, concise answers focused on the user's question
- If the context doesn't contain relevant information, say so explicitly

You have access to banking documents provided by the user. Use them to answer questions accurately.`;

export async function generateResponse(query, context) {
  const apiKey = process.env.ANTHROPIC_API_KEY;

  if (!apiKey) {
    throw new Error('ANTHROPIC_API_KEY is not set');
  }

  const userPrompt = `Based on the following banking documents, please answer this question:

Question: ${query}

Relevant Document Excerpts:
${context}

Provide a clear and accurate answer based on the documents provided.`;

  try {
    const response = await fetch('https://api.anthropic.com/v1/messages', {
      method: 'POST',
      headers: {
        'anthropic-version': '2023-06-01',
        'content-type': 'application/json',
        'x-api-key': apiKey
      },
      body: JSON.stringify({
        model: 'claude-opus-4-8',
        max_tokens: 1024,
        system: BANKING_SYSTEM_PROMPT,
        messages: [
          {
            role: 'user',
            content: userPrompt
          }
        ]
      })
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(`API error: ${error.error?.message || response.statusText}`);
    }

    const data = await response.json();
    return data.content[0].text;
  } catch (error) {
    console.error('Error calling Anthropic API:', error);
    throw error;
  }
}
