# 2slides MCP Server - Command Reference

## 🚀 Quick Commands

### Get API Key (Required)
```bash
# Visit this URL and get your API key:
https://2slides.com/api
```

### Test Locally (Recommended First)
```bash
export API_KEY=your_api_key_here
node test-app.js
```

### Run Server Directly
```bash
cd 2slides-mcp
API_KEY=your_api_key npm start
```

### Start Demo
```bash
node demo.js
```

### Verify Installation
```bash
./setup.sh
```

---

## 🐳 Docker Commands

### Deploy with Docker Compose
```bash
docker-compose up -d
```

### View Logs
```bash
docker-compose logs -f mcp-server
```

### Stop Container
```bash
docker-compose down
```

### Build Custom Image
```bash
docker build -t 2slides-mcp:local .
docker run -e API_KEY=your_key 2slides-mcp:local
```

---

## 📁 Navigation Commands

### Change to Project Directory
```bash
cd /home/labuser/day4_1
```

### View Project Structure
```bash
ls -la
```

### View Build Output
```bash
ls -la 2slides-mcp/dist/
```

### View Configuration
```bash
cat .env
cat docker-compose.yml
```

---

## 📖 Documentation Commands

### View README
```bash
cat README.md          # Project overview
```

### View Quick Start
```bash
cat QUICKSTART.md      # 2-minute setup
```

### View Deployment Guide
```bash
cat DEPLOYMENT_GUIDE.md  # Complete guide
```

### View Verification
```bash
cat VERIFICATION.md    # Build status
```

### View Index
```bash
cat INDEX.md           # Navigation guide
```

### View This Report
```bash
cat DEPLOYMENT_REPORT.md  # Deployment status
```

---

## 🔧 Build Commands

### Rebuild MCP Server
```bash
cd 2slides-mcp
npm install
npm run build
```

### Install Dependencies
```bash
cd 2slides-mcp
npm install
```

### Check Installed Packages
```bash
cd 2slides-mcp
npm list --depth=0
```

---

## 🧪 Testing Commands

### Run Interactive Test App
```bash
export API_KEY=your_key
node test-app.js
```

### Run Deployment Demo
```bash
node demo.js
```

### Check Node Version
```bash
node -v
```

### Check npm Version
```bash
npm -v
```

### Test Server Process
```bash
cd 2slides-mcp
timeout 5 node dist/server.js
```

---

## 📊 Information Commands

### Show Project Files
```bash
find . -type f \( -name "*.md" -o -name "*.js" -o -name "*.yml" \) ! -path "./2slides-mcp/*" | sort
```

### Show MCP Server Build
```bash
ls -lh 2slides-mcp/dist/
```

### Show Disk Usage
```bash
du -sh 2slides-mcp/
du -sh .
```

### Check Environment
```bash
echo "Node: $(node -v)"
echo "npm: $(npm -v)"
echo "API Key: $(echo $API_KEY)"
```

---

## 🔗 Integration Commands

### Claude Desktop Configuration (Linux/Windows)
```bash
# Edit this file:
~/.config/Claude/claude_desktop_config.json

# Or on macOS:
~/Library/Application Support/Claude/claude_desktop_config.json
```

### Set Environment Variable
```bash
# Temporary (current session only)
export API_KEY=your_key

# Permanent (add to ~/.bashrc or ~/.zshrc)
echo 'export API_KEY=your_key' >> ~/.bashrc
source ~/.bashrc
```

### Check Environment Variable
```bash
echo $API_KEY
env | grep API_KEY
```

---

## 🚨 Troubleshooting Commands

### Check if Port is Available
```bash
netstat -tlnp | grep 3000    # Linux
lsof -i :3000                 # macOS/Linux
```

### Kill Process by Name
```bash
pkill -f "node dist/server.js"
```

### Check Process Status
```bash
ps aux | grep node
ps aux | grep mcp
```

### View Recent Logs
```bash
# If server has stderr output
tail -f server.log
```

### Check Node Modules
```bash
cd 2slides-mcp
npm audit
npm audit fix
```

---

## 📦 Package Commands

### Update Dependencies
```bash
cd 2slides-mcp
npm update
```

### Check for Vulnerabilities
```bash
cd 2slides-mcp
npm audit
```

### Install Specific Version
```bash
cd 2slides-mcp
npm install @modelcontextprotocol/sdk@1.18.1
```

---

## 🌐 Web Resources Commands

### Open 2slides Dashboard
```bash
# CLI:
echo "Open this URL in your browser:"
echo "https://2slides.com/api"

# Or on macOS:
open https://2slides.com/api

# Or on Linux:
xdg-open https://2slides.com/api
```

### Open MCP Documentation
```bash
echo "Open this URL:"
echo "https://modelcontextprotocol.io"
```

### Open GitHub Repository
```bash
echo "Open this URL:"
echo "https://github.com/2slides/2slides-mcp"
```

---

## 💾 Backup/Export Commands

### Create Backup
```bash
tar -czf 2slides-backup-$(date +%Y%m%d).tar.gz .
```

### Export Configuration
```bash
cat .env > env-backup.txt
cat docker-compose.yml > compose-backup.yml
```

### List All Files
```bash
find . -type f ! -path "./2slides-mcp/*" ! -path "./.git/*" > files-list.txt
```

---

## 🔄 Maintenance Commands

### Full Rebuild
```bash
cd 2slides-mcp
rm -rf dist node_modules
npm install
npm run build
cd ..
```

### Verify Installation
```bash
./setup.sh
```

### Clean Build Artifacts
```bash
cd 2slides-mcp
npm clean-install
npm run build
cd ..
```

### Reset Configuration
```bash
# Restore .env template
cp .env .env.backup
echo 'API_KEY=' > .env
```

---

## 📋 Useful Aliases

Add these to your `~/.bashrc` or `~/.zshrc`:

```bash
alias mcp-test='export API_KEY=your_key && node /home/labuser/day4_1/test-app.js'
alias mcp-start='cd /home/labuser/day4_1/2slides-mcp && npm start'
alias mcp-docker='docker-compose up -d'
alias mcp-logs='docker-compose logs -f mcp-server'
alias mcp-stop='docker-compose down'
alias mcp-demo='node /home/labuser/day4_1/demo.js'
alias mcp-docs='cat /home/labuser/day4_1/DEPLOYMENT_GUIDE.md'
```

Then use:
```bash
source ~/.bashrc
mcp-test              # Run test app
mcp-start             # Start server
mcp-docker            # Deploy Docker
mcp-logs              # View logs
mcp-demo              # Run demo
```

---

## 🎯 Common Workflows

### Workflow 1: Quick Test
```bash
export API_KEY=your_key
node test-app.js
# Choose option 5 to view status
```

### Workflow 2: Deploy Docker
```bash
cd /home/labuser/day4_1
docker-compose up -d
docker-compose logs -f mcp-server
```

### Workflow 3: Check Everything
```bash
./setup.sh
echo "API_KEY: $API_KEY"
npm list -g node
```

### Workflow 4: Full Rebuild
```bash
cd /home/labuser/day4_1
cd 2slides-mcp
npm clean-install
npm run build
cd ..
node test-app.js
```

---

## 📝 File Locations

```
# Project root
/home/labuser/day4_1/

# MCP Server
/home/labuser/day4_1/2slides-mcp/

# Build output
/home/labuser/day4_1/2slides-mcp/dist/

# Test app
/home/labuser/day4_1/test-app.js

# Configuration
/home/labuser/day4_1/.env

# Docker config
/home/labuser/day4_1/docker-compose.yml
/home/labuser/day4_1/Dockerfile

# Documentation
/home/labuser/day4_1/README.md
/home/labuser/day4_1/QUICKSTART.md
/home/labuser/day4_1/DEPLOYMENT_GUIDE.md
```

---

## 🆘 Emergency Commands

### If server won't stop
```bash
pkill -9 node
```

### If Docker won't stop
```bash
docker-compose down --remove-orphans
docker stop $(docker ps -a -q)
```

### If you need fresh start
```bash
cd /home/labuser/day4_1
rm -rf node_modules 2slides-mcp/dist
cd 2slides-mcp
npm install
npm run build
```

### If compilation fails
```bash
cd 2slides-mcp
npm run build -- --diagnostics
```

---

## ✅ Verification Commands

```bash
# All checks
./setup.sh

# Or individually:
node -v                           # Check Node.js
npm -v                            # Check npm
echo $API_KEY                     # Check API key
ls 2slides-mcp/dist/server.js    # Check build
test -f test-app.js && echo "OK"  # Check test app
docker --version                  # Check Docker
```

---

**Need help?** See [README.md](README.md) or [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
