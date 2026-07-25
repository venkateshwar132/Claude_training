# 2slides MCP Server - Local Deployment Guide

## Overview

This guide covers setting up and running the 2slides MCP (Model Context Protocol) server locally for testing. The 2slides MCP server enables Claude and other MCP clients to generate AI-powered presentations.

## Project Structure

```
day4_1/
├── 2slides-mcp/                 # MCP Server source code
│   ├── src/
│   │   ├── server.ts            # Main MCP server implementation
│   │   ├── cli.ts               # CLI entry point
│   │   └── types/
│   ├── dist/                    # Compiled JavaScript
│   ├── package.json
│   ├── tsconfig.json
│   └── README.md
├── test-app.js                  # Interactive test application
├── .env                         # Environment configuration
├── docker-compose.yml           # Docker deployment configuration
└── DEPLOYMENT_GUIDE.md          # This file
```

## Prerequisites

- **Node.js**: v18+ (v22.22.2 installed)
- **npm**: v10.9.7+
- **Git**: For cloning repositories
- **Docker** (optional): For containerized deployment

## Quick Start

### 1. Build the MCP Server

```bash
cd 2slides-mcp
npm install
npm run build
```

**Output:**
- Compiled files in `dist/` directory
- Ready for execution

### 2. Set Your API Key

Get your API key from [2slides.com/api](https://2slides.com/api), then:

```bash
export API_KEY=your_actual_api_key_here
```

Or edit `.env`:
```env
API_KEY=your_actual_api_key_here
LOG_LEVEL=info
```

### 3. Run the Test Application

```bash
node test-app.js
```

The application provides an interactive menu to:
- Search for presentation themes
- Generate slides using pre-built themes
- Create custom-designed slides
- Check job status
- View MCP server status

### 4. Alternative: Start MCP Server Directly

```bash
cd 2slides-mcp
API_KEY=your_key npm start
```

## MCP Tools Available

The 2slides MCP server exposes these tools:

| Tool | Description | Mode | Credits |
|------|-------------|------|---------|
| `themes_search` | Search pre-built themes | Sync | Free |
| `slides_generate` | Generate PowerPoint with theme | Sync/Async | 1 per page |
| `slides_create_like_this` | Custom slides from style reference | Async | 100-200 per page |
| `slides_create_pdf_slides` | Custom slides from description | Async | 100-200 per page |
| `slides_generate_narration` | Add AI voice narration | Async | 210 per page |
| `slides_download_pages_voices` | Export slides + audio as ZIP | Sync | Free |
| `jobs_get` | Poll job status | Sync | Free |

## Integration with Claude Desktop

1. Get your API key from [2slides.com/api](https://2slides.com/api)

2. Edit or create `~/.config/Claude/claude_desktop_config.json` (Linux/Windows):

```json
{
  "mcpServers": {
    "2slides": {
      "command": "npx",
      "args": ["2slides-mcp"],
      "env": {
        "API_KEY": "your_2slides_api_key"
      }
    }
  }
}
```

Or on macOS, edit `~/Library/Application Support/Claude/claude_desktop_config.json`

3. Fully restart Claude Desktop

4. Open a chat and the 2slides tools should appear in the tools panel

## Docker Deployment

### Using Docker Compose

```bash
docker-compose up -d
```

This deploys:
- MCP server running on stdio (Claude integration)
- Mounts source code for live updates
- Environment variables configured from `.env`

### Build Custom Docker Image

```bash
docker build -t 2slides-mcp:local .
docker run -e API_KEY=your_key 2slides-mcp:local
```

## Typical Workflows

### Fast PPT (Theme-based)

1. Use `themes_search` to find a theme
2. Use `slides_generate` (sync mode) to get immediate download

```json
{
  "query": "business"
}
→ Get themeId from results
→ slides_generate({ themeId, userInput, mode: "sync" })
→ Get downloadUrl
```

### Nano Banana (Custom Design, Async)

1. Start generation with style reference or description
2. Poll job status until completion
3. Optionally add narration
4. Download final presentation

```json
slides_create_pdf_slides({ userInput, designStyle, mode: "async" })
→ Get jobId
→ Poll jobs_get({ jobId }) every 20s
→ Once status: "success", get downloadUrl
```

### With Voice Narration

```json
slides_create_pdf_slides({ userInput, mode: "async" })
→ Get jobId1, poll until complete
→ slides_generate_narration({ jobId: jobId1, mode: "single", voice: "Puck" })
→ Get jobId2, poll until complete
→ slides_download_pages_voices({ jobId: jobId1 })
→ Get ZIP with pages/ audio/ transcript.txt
```

## Testing the Server

### Via Test Application

```bash
node test-app.js
```

Choose option 5 to verify server status and available tools.

### Direct Process Test

```bash
cd 2slides-mcp
node dist/server.js
```

The server will start listening on stdio for MCP messages.

### Check Installation

```bash
cd 2slides-mcp
npx 2slides-mcp --help
```

## Environment Variables

| Variable | Purpose | Default |
|----------|---------|---------|
| `API_KEY` | 2slides.com API authentication | *(required)* |
| `LOG_LEVEL` | Logging verbosity | info |
| `NODE_ENV` | Node environment | production |

## Troubleshooting

### API Key Issues

**Error:** `403 Unauthorized`
- Check your API key is correct: https://2slides.com/api
- Verify it's exported: `echo $API_KEY`
- Try with a fresh key from dashboard

### Server Won't Start

**Error:** `Cannot find module 'dist/server.js'`
```bash
cd 2slides-mcp
npm run build
```

### MCP Server Not Appearing in Claude Desktop

- Edit config file with absolute paths
- Fully restart Claude Desktop (not just quit)
- Check logs: `tail -n 50 -f ~/Library/Logs/Claude/mcp*.log`

### Job Status Query Failures

- Verify jobId is correct (should be UUID format)
- Poll every 20 seconds (don't hammer the endpoint)
- Check if job timed out (status will be "failed")

## API Response Examples

### Themes Search Response

```json
{
  "themes": [
    {
      "id": "st-1756528793701-fcg5fblt2",
      "name": "Modern Business",
      "description": "Clean and professional",
      "previewUrl": "https://...",
      "tags": ["business", "modern", "professional"]
    }
  ]
}
```

### Slides Generate Response (Sync)

```json
{
  "downloadUrl": "https://2slides.com/downloads/ppt-abc123.pptx",
  "slideCount": 5
}
```

### Job Status Response

```json
{
  "jobId": "a1b2c3d4-...",
  "status": "success",
  "downloadUrl": "https://2slides.com/downloads/ppt-xyz789.pptx",
  "slidePageCount": 8,
  "duration": 45000,
  "createdAt": "2025-07-11T12:34:56Z",
  "updatedAt": "2025-07-11T12:35:41Z"
}
```

## Performance Notes

- **Sync mode**: Presentations generated in 10-30 seconds
- **Async mode**: Custom designs take 30-120 seconds per page
- **Narration**: Add 20-30 seconds per page for voice generation
- **API Rate Limits**: Standard tier: 100 requests/minute

## Next Steps

1. **Generate your first presentation**: Run `node test-app.js`
2. **Integrate with Claude**: Follow "Integration with Claude Desktop" section
3. **Explore advanced features**: Try custom design with style references
4. **Monitor usage**: Check your 2slides dashboard for credit usage

## Resources

- **2slides API Docs**: https://2slides.com/api
- **MCP Protocol**: https://modelcontextprotocol.io
- **GitHub Repo**: https://github.com/2slides/2slides-mcp
- **Claude Desktop Config**: See files section in claude_desktop_config.json

## Support

For issues related to:
- **2slides service**: Contact support@2slides.com
- **MCP server**: Check GitHub issues: https://github.com/2slides/2slides-mcp/issues
- **Claude Desktop integration**: See Claude documentation
