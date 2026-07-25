# 2slides MCP Server Deployment - Project Index

## 📋 Complete Checklist (All Items ✅)

### Core Deployment
- ✅ MCP server cloned from GitHub
- ✅ TypeScript compiled to JavaScript
- ✅ All 106 npm dependencies installed
- ✅ Build artifacts in `dist/` directory
- ✅ Production-ready JavaScript files

### Application & Testing
- ✅ Interactive test application (`test-app.js`)
- ✅ Environment configuration (`.env`)
- ✅ Automated setup script (`setup.sh`)

### Containerization
- ✅ Dockerfile created (Alpine Linux base)
- ✅ Docker Compose configuration
- ✅ Ready for containerized deployment

### Documentation
- ✅ Main README (project overview)
- ✅ Quick Start guide (2-minute setup)
- ✅ Deployment Guide (comprehensive)
- ✅ Verification checklist (build status)
- ✅ This index

---

## 🎯 Start Here Based on Your Goal

### Goal: "I want to test locally quickly"
→ Read: **[QUICKSTART.md](QUICKSTART.md)**
→ Run: `node test-app.js`

### Goal: "I want complete setup instructions"
→ Read: **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)**
→ Follow integration steps

### Goal: "I want to deploy with Docker"
→ Read: **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** (Docker section)
→ Run: `docker-compose up -d`

### Goal: "I want to integrate with Claude Desktop"
→ Read: **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** (Claude section)
→ Edit: `~/.config/Claude/claude_desktop_config.json`

### Goal: "I want to verify the build is good"
→ Read: **[VERIFICATION.md](VERIFICATION.md)**
→ Run: `./setup.sh`

### Goal: "I want to understand the project structure"
→ Read: **[README.md](README.md)**
→ Explore: Directories listed below

---

## 📁 File Reference

### Documentation Files
| File | Purpose | Read Time |
|------|---------|-----------|
| `README.md` | Project overview & features | 2 min |
| `QUICKSTART.md` | 2-minute setup | 3 min |
| `DEPLOYMENT_GUIDE.md` | Complete setup & integration | 15 min |
| `VERIFICATION.md` | Build status & troubleshooting | 10 min |
| `INDEX.md` | This file | 5 min |

### Executable Files
| File | Purpose | How to Run |
|------|---------|-----------|
| `test-app.js` | Interactive test application | `node test-app.js` |
| `setup.sh` | Automated setup verification | `./setup.sh` |

### Configuration Files
| File | Purpose | Edit When |
|------|---------|-----------|
| `.env` | Environment variables | Setting API key |
| `Dockerfile` | Docker image definition | Custom image needed |
| `docker-compose.yml` | Docker deployment | Custom ports/volumes |

### Source & Build
| Directory | Purpose | Folder Size |
|-----------|---------|------------|
| `2slides-mcp/` | MCP server source & build | 400MB+ (includes node_modules) |
| `2slides-mcp/src/` | TypeScript source code | <50KB |
| `2slides-mcp/dist/` | Compiled JavaScript output | ~50KB |
| `2slides-mcp/node_modules/` | npm dependencies | 400MB |

---

## 🚀 Getting Started (3 Steps)

### Step 1: Set API Key
```bash
export API_KEY=your_api_key_from_https://2slides.com/api
```

### Step 2: Run Test App
```bash
node test-app.js
```

### Step 3: Choose from Menu
```
1. Search themes
2. Generate slides
3. Create custom design
4. Check job status
5. View MCP server status
6. Exit
```

---

## 📊 MCP Tools Reference

### Search & Retrieval (Free, Sync)
- `themes_search` - Find presentation themes
- `jobs_get` - Check job status

### Generation (Async, Credits Used)
- `slides_generate` - Generate with pre-built theme
- `slides_create_like_this` - Custom design from style reference
- `slides_create_pdf_slides` - Custom design from description
- `slides_generate_narration` - Add AI voice narration

### Export (Free, Sync)
- `slides_download_pages_voices` - Export slides + audio

---

## 🔄 Workflow Examples

### Workflow A: Quick Presentation (10-30 sec)
```
1. themes_search("business") 
2. slides_generate(themeId, content, sync)
3. Download PPTX
```

### Workflow B: Custom Design (1-3 min)
```
1. slides_create_pdf_slides(content, async)
2. Poll jobs_get(jobId) every 20s
3. Wait for status="success"
4. Get downloadUrl
5. Download PPTX
```

### Workflow C: With Voice Narration (2-5 min)
```
1. slides_create_pdf_slides(content, async)
2. Poll jobs_get(jobId) until complete
3. slides_generate_narration(jobId, voice)
4. Poll narration jobId
5. slides_download_pages_voices(jobId)
6. Download ZIP (slides + audio)
```

---

## 🐳 Deployment Options

### Local Node.js (Fastest for Testing)
```bash
node test-app.js
```
**Pros**: Instant startup, direct access to all tools
**Cons**: Requires Node.js installed

### Docker (Isolated & Portable)
```bash
docker-compose up -d
```
**Pros**: Isolated environment, easy to scale
**Cons**: Requires Docker

### Claude Desktop (Most User-Friendly)
Edit `~/.config/Claude/claude_desktop_config.json`
**Pros**: Integrated in Claude, natural conversation
**Cons**: Requires Claude Desktop

---

## 📊 System Requirements

### Already Installed & Verified ✅
- Node.js v22.22.2
- npm v10.9.7
- TypeScript compiler
- All MCP dependencies

### Optional for Full Admin Features
- Docker v20+ (for containerization)
- Git (already used for cloning)

---

## 🆘 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| "Cannot find module" | Run: `cd 2slides-mcp && npm install` |
| "API key not accepted" | Verify key at https://2slides.com/api |
| "Port already in use" | Change port in docker-compose.yml |
| "Node not found" | Install Node.js v18+ from nodejs.org |
| "API limit reached" | Check 2slides dashboard for credit usage |

For deeper troubleshooting, see **[VERIFICATION.md](VERIFICATION.md)** or **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)**.

---

## 🔗 External Resources

| Resource | URL | Purpose |
|----------|-----|---------|
| 2slides API | https://2slides.com/api | Get API key |
| 2slides Docs | https://2slides.com | Service documentation |
| MCP Protocol | https://modelcontextprotocol.io | Protocol standards |
| GitHub Repo | https://github.com/2slides/2slides-mcp | Source code |

---

## ✅ Deployment Status

```
✓ Source code: Downloaded & ready
✓ Build: Complete (dist/ directory)
✓ Dependencies: Installed (106 packages)
✓ Testing: test-app.js ready
✓ Documentation: Complete (4 guides)
✓ Docker: Configured & ready
✓ Configuration: .env template included
✓ Reporting: Verification checklist done
```

**🎉 All systems ready for local testing!**

---

## 📞 Need Help?

1. **Quick question?** → Check **QUICKSTART.md**
2. **Setup help?** → See **DEPLOYMENT_GUIDE.md**
3. **Build issues?** → Read **VERIFICATION.md**
4. **Want overview?** → Start with **README.md**
5. **Lost?** → You're reading the right file (INDEX.md)

---

## 🚀 Recommended Next Actions

1. Set your API key: `export API_KEY=...`
2. Run test app: `node test-app.js`
3. Try generating a presentation
4. Read appropriate guide based on your goal
5. Deploy using your chosen method

**Ready? Start with:**
```bash
export API_KEY=your_key
node test-app.js
```

