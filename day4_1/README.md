# 2slides MCP Server - Complete Local Deployment

✅ **Status**: Ready for Local Testing

---

## 📦 What's Been Set Up

This directory contains a fully built and configured **2slides MCP (Model Context Protocol) Server** for local testing and Claude Desktop integration.

### Core Components
- ✅ **2slides-mcp/** - MCP server source code (TypeScript, compiled)
- ✅ **test-app.js** - Interactive test application
- ✅ **.env** - Environment configuration template
- ✅ **Documentation** - Complete setup guides

### Build Status
- ✅ TypeScript compiled to `dist/`
- ✅ All dependencies installed (106 packages)
- ✅ Ready for immediate execution

---

## 🚀 Quick Start

### 1. Set Your API Key
```bash
export API_KEY=your_key_from_2slides.com/api
```

### 2. Run the Test App
```bash
node test-app.js
```

### 3. Explore
Choose from the interactive menu:
- Search presentation themes
- Generate slides
- Create custom designs
- Check job status
- View available MCP tools

---

## 📖 Documentation

Choose your deployment strategy:

1. **[QUICKSTART.md](QUICKSTART.md)** - 2-minute setup overview
2. **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** - Full setup & integration instructions
3. **[VERIFICATION.md](VERIFICATION.md)** - Build status & troubleshooting

---

## 🎯 Integration Options

### Local Testing (Recommended First)
```bash
node test-app.js
```

### Claude Desktop Integration
Edit `~/.config/Claude/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "2slides": {
      "command": "npx",
      "args": ["2slides-mcp"],
      "env": {"API_KEY": "your_api_key"}
    }
  }
}
```

### Docker Deployment
```bash
docker-compose up -d
```

---

## 📊 Available MCP Tools

| Tool | Purpose |
|------|---------|
| `themes_search` | Search pre-built presentation themes |
| `slides_generate` | Generate PowerPoint with chosen theme |
| `slides_create_like_this` | Custom slides matching a style reference |
| `slides_create_pdf_slides` | Custom slides from text description |
| `slides_generate_narration` | Add AI voice narration to slides |
| `slides_download_pages_voices` | Export slides + audio as ZIP |
| `jobs_get` | Poll job status for async operations |

---

## 🔧 Project Structure

```
.
├── 2slides-mcp/              # MCP Server (source + compiled)
│   ├── src/                  # TypeScript source
│   ├── dist/                 # Compiled JavaScript
│   ├── package.json
│   └── node_modules/
├── test-app.js               # Interactive test application
├── .env                      # Environment variables
├── setup.sh                  # Automated setup script
├── Dockerfile                # Docker image definition
├── docker-compose.yml        # Docker deployment
├── QUICKSTART.md             # 2-minute setup
├── DEPLOYMENT_GUIDE.md       # Complete guide
├── VERIFICATION.md           # Build status
└── README.md                 # This file
```

---

## ✨ Features

### 🎨 Presentation Generation
- **Fast PPT**: Pre-built themes for quick generation
- **Custom Design**: Create unique designs with style descriptions
- **With Narration**: Add single or dual-speaker AI voice narration
- **Export Options**: Download as PPTX, PDF slides, images, or audio

### 🚀 Async Operations
- Generate presentations in the background
- Poll job status for completion
- Suitable for large or complex presentations

### 🛠️ Developer Friendly
- TypeScript-based server
- MCP protocol standard
- Easy Claude Desktop integration
- Docker-ready

---

## 📋 Prerequisites

Environment already verified:
- ✅ Node.js v22.22.2
- ✅ npm v10.9.7
- ✅ All dependencies installed
- ✅ Server compiled and ready

### To Get Started:
1. Get API key from https://2slides.com/api
2. Run `node test-app.js`
3. Start exploring!

---

## 🎬 Example Workflows

### Workflow 1: Generate Quick Presentation
```
Step 1: themes_search with query "business"
Step 2: slides_generate with theme ID
Step 3: Download PowerPoint immediately
```

### Workflow 2: Create Custom Design with Voice
```
Step 1: slides_create_pdf_slides (async)
Step 2: Poll jobs_get until complete
Step 3: slides_generate_narration with voice
Step 4: Poll narration job
Step 5: slides_download_pages_voices
Step 6: Get ZIP with slides + audio
```

---

## 🚨 Troubleshooting

### Server won't start?
```bash
cd 2slides-mcp && npm install && npm run build
```

### API key not working?
- Get fresh key from https://2slides.com/api
- Verify it's exported: `echo $API_KEY`
- Check .env file if not using export

### Test app crashes?
- Ensure Node.js v18+: `node -v`
- Check npm is available: `which npm`
- Try `npm install --legacy-peer-deps` in 2slides-mcp

---

## 📞 Support

- **2slides Documentation**: https://2slides.com/api
- **MCP Protocol**: https://modelcontextprotocol.io
- **GitHub Issues**: https://github.com/2slides/2slides-mcp/issues

---

## 📈 Next Steps

1. **Try the test app**: `node test-app.js`
2. **Read QUICKSTART**: See [QUICKSTART.md](QUICKSTART.md)
3. **Integrate with Claude**: Follow [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
4. **Deploy to Docker**: Use `docker-compose.yml`
5. **Monitor usage**: Check 2slides dashboard for credit usage

---

## 🎉 Ready to Go!

Everything is built and ready for local testing. Start with:

```bash
node test-app.js
```

Get started now! 🚀
