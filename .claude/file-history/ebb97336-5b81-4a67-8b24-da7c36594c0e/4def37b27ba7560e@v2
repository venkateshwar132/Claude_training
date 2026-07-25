# 2slides MCP Server - Quick Start Guide

## 🚀 Get Running in 2 Minutes

### Step 1: Set Your API Key
```bash
export API_KEY=your_api_key_from_https://2slides.com/api
# Or edit .env file
```

### Step 2: Run Test Application
```bash
node test-app.js
```

### Step 3: Explore the Interactive Menu
- Search themes
- Generate presentations
- Check job status
- View available tools

---

## 📋 What's Included

| File | Purpose |
|------|---------|
| `2slides-mcp/` | MCP server source code (ready to build) |
| `test-app.js` | Interactive test application |
| `DEPLOYMENT_GUIDE.md` | Detailed setup & integration instructions |
| `setup.sh` | Automated setup verification |
| `docker-compose.yml` | Docker deployment configuration |

---

## 🔄 Available Workflows

### Quick Presentations (Theme-Based)
```
Search for theme → Generate slides → Download
(Takes 10-30 seconds)
```

### Custom Design (Async)
```
Create custom slides → Poll status → Optional: Add narration → Download
(Takes 30-120+ seconds depending on complexity)
```

---

## 🎯 Integration Options

### Option A: Test Locally (Fastest)
```bash
node test-app.js
```

### Option B: Start Server Only
```bash
cd 2slides-mcp && npm start
```

### Option C: Docker Deployment
```bash
docker-compose up -d
```

### Option D: Claude Desktop Integration
Edit `~/.config/Claude/claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "2slides": {
      "command": "npx",
      "args": ["2slides-mcp"],
      "env": {"API_KEY": "your_key"}
    }
  }
}
```
Then restart Claude Desktop.

---

## 📊 MCP Tools Available

- `themes_search` - Find presentation themes
- `slides_generate` - Generate with theme
- `slides_create_pdf_slides` - Custom design
- `slides_generate_narration` - Add voice
- `jobs_get` - Check job status
- And 2 more specialized tools

---

## ❓ FAQ

**Q: Do I need an API key?**  
A: Yes, from https://2slides.com/api (free tier available)

**Q: Can I use it with Claude?**  
A: Yes! See "Option D: Claude Desktop Integration"

**Q: What's the cost?**  
A: Check 2slides dashboard. Most operations are 1-210 credits.

**Q: How fast are presentations generated?**  
A: 10-30 seconds (quick theme), 30-120+ seconds (custom design)

**Q: Can I deploy in Docker?**  
A: Yes! `docker-compose up -d`

---

## 🔧 Troubleshooting

**Server won't start?**
```bash
cd 2slides-mcp && npm install && npm run build
```

**API key not working?**
```bash
# Verify export
echo $API_KEY
# Get new key from https://2slides.com/api
```

**Test app crashes?**
```bash
# Check Node.js version
node -v  # Should be v18+
# Check npm path
which npm
```

---

## 📚 Learn More

- **Full Guide**: `DEPLOYMENT_GUIDE.md`
- **Verification**: `VERIFICATION.md`
- **2slides Docs**: https://2slides.com/api
- **MCP Protocol**: https://modelcontextprotocol.io

---

## 💡 Next Steps After Testing

1. **Integrate with Claude Desktop** (Option D above)
2. **Try creating presentations** via Claude chat
3. **Monitor usage** in 2slides dashboard
4. **Deploy to production** when ready

---

## ✨ You're All Set!

```bash
# Test it now:
node test-app.js

# Or with your API key:
API_KEY=your_key node test-app.js
```

Enjoy creating AI-powered presentations! 🎉
