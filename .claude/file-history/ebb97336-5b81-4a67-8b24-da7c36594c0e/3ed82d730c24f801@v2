FROM node:22-alpine

WORKDIR /app

# Install git for dependencies that might pull from git
RUN apk add --no-cache git

# Copy the MCP server code
COPY 2slides-mcp/ .

# Install dependencies and build
RUN npm ci && npm run build

# Set default environment
ENV NODE_ENV=production
ENV LOG_LEVEL=info

# API_KEY should be provided at runtime via -e flag
# Example: docker run -e API_KEY=your_key 2slides-mcp:local

# Start the MCP server
CMD ["node", "dist/server.js"]
