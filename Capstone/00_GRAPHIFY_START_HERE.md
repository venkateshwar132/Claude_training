# 🚀 START HERE - Knowledge Graph Deployment

> Your Banking Agent system is now a queryable, interactive knowledge graph

## ⚡ Quick Start (30 seconds)

**Choose ONE option:**

### Option A: Direct (Fastest)
Copy this link into your browser address bar:
```
file:///home/labuser/Capstone/graphify-out/graph.html
```
✓ Works immediately | No installation needed | Fully interactive

### Option B: Server (Recommended)
```bash
cd /home/labuser/Capstone
python3 graph_server.py
```
Then open: `http://localhost:8765`

### Option C: One Command
```bash
# Linux/macOS
open graphify-out/graph.html

# Or from terminal
xdg-open graphify-out/graph.html
```

---

## 📊 What You Have

**Your 91 files → Knowledge Graph:**
- ✅ **366 Nodes** - All system entities
  - 7 Alert Rules
  - 11 Agent Definitions  
  - Data Models, Components, Infrastructure
  - Observability Stack, Governance Policies
  - Testing & Performance Baselines

- ✅ **535 Edges** - Semantic relationships
  - Alert generation flows
  - Deployment dependencies
  - Governance gates
  - Integration touchpoints

- ✅ **37 Communities** - Logical groupings
  - Alert & Monitoring (8)
  - Deployment (3)
  - Observability (2)
  - Governance (2)
  - Testing (3)
  - Dashboard & UI (3)
  - Multi-Agent System (remaining)

- ✅ **10 God Nodes** - Central system spine
  - banking_agent.py
  - app.py
  - Alert model
  - CustomerAccount
  - generate_alerts()
  - And 5 more

---

## 🔍 How to Explore

### In the Graph
1. **Open** `graph.html` in browser
2. **Search** for: "Rule", "Docker", "Agent", "Alert", "Prometheus"
3. **Click nodes** to see relationships
4. **Drag & zoom** to explore

### Key Things to Find
- **Alert Rules** - Search "Rule 1-7" or individual rule names
- **Deployment** - Search "Docker", "Kubernetes", "Local"
- **Governance** - Search "governance", "compliance", "policy"
- **Monitoring** - Search "Prometheus", "Grafana", "OTEL"
- **Testing** - Search "K6", "load test", "performance"
- **Agents** - All 11 agent definitions
- **Integrations** - MCP tools, APIs

---

## 📚 Documentation Files

| File | Purpose | Read if |
|------|---------|---------|
| **GRAPHIFY_ACCESS.txt** | Quick start guide | You want the basics |
| **GRAPHIFY_GUIDE.md** | Complete user guide | You want full details |
| **GRAPHIFY_DEPLOYMENT_MANIFEST.md** | Technical details | You want deployment specs |
| **graphify-out/GRAPH_REPORT.md** | Analysis & findings | You want system insights |
| **graphify-out/graph.json** | Raw graph data | You want to export/analyze |

```bash
# Read quickly
cat GRAPHIFY_ACCESS.txt

# Full guide
cat GRAPHIFY_GUIDE.md

# Analysis report
cat graphify-out/GRAPH_REPORT.md
```

---

## 🎯 What Each Node Represents

### Core System
- `banking_agent.py` → Alert engine, all rules executed here
- `app.py` → Streamlit dashboard UI
- `Alert` → Data model for all alerts
- `CustomerAccount` → Root entity for all customers

### Rules (7 Total)
- Rule 1: Low Balance Monitoring
- Rule 2: EMI Payment Reminder
- Rule 3: Credit Card Bill Reminder
- Rule 4: High Spending Alert
- Rule 5: Salary Credit Notification
- Rule 6: Credit Card Utilization Warning
- Rule 7: Insufficient Funds Warning

### Infrastructure
- Docker → Container deployment
- Kubernetes → Production orchestration
- Local → Development environment

### Observability
- OpenTelemetry SDK → Instrumentation
- Prometheus → Metrics storage & querying
- Grafana → Visualization & dashboards
- Loki → Log aggregation
- Tempo → Distributed tracing

### Governance (6 Policies)
- P-001: Data Protection
- P-002: Compliance
- P-003: Security
- P-004: Operations
- P-005: Risk Management
- P-006: Audit & Monitoring

### Agents (11 Planned)
- Frontend Agent - UI & user interactions
- Backend Agent - API & data processing
- Triage Agent - Alert prioritization
- (+ 8 more in architecture)

---

## 🚀 Three Ways to Use

### 1️⃣ Visual Exploration
- Open graph → Search → Click → Explore
- Best for: Understanding system relationships
- Time: 5-15 minutes

### 2️⃣ Reference Lookup
- "Where is Rule 1?" → Search in graph
- "What calls generate_alerts?" → Click node
- Best for: Finding specific components
- Time: 1-2 minutes

### 3️⃣ Architecture Documentation
- Use for: Design docs, presentations
- Screenshot: Press PrtScn while viewing
- Share: Push `graphify-out/` to git
- Team: Run server for shared access

---

## 💡 Pro Tips

### Search Tricks
- **"Rule"** → All 7 rules
- **"Rule 1"** → Specific rule
- **"banking_agent"** → Core engine
- **"generate_alerts"** → Main function
- **"Alert"** → Data model
- **"Docker"** → Deployment

### Visual Navigation
- **Red/Orange nodes** → High importance
- **Small nodes** → Leaf nodes (no dependencies)
- **Large nodes** → Central connectors
- **Connected clusters** → Same color = related

### Browser Tips
- **Search bar** - Ctrl/Cmd+F to find text
- **Zoom** - Scroll wheel or pinch
- **Pan** - Click-drag empty space
- **Select** - Click node to highlight connected
- **Mobile** - Tap to interact

---

## 🔄 Keeping It Updated

When you make changes to your code:

```bash
# Quick re-extract
graphify --update

# Watch for auto-rebuild
graphify --watch

# Full rebuild if needed
graphify /home/labuser/Capstone
```

---

## 📤 Sharing with Team

### 1. Push to GitHub
```bash
git add graphify-out/ graph_server.py GRAPHIFY_*.md
git commit -m "[DOCS] Add knowledge graph"
git push
```

### 2. Add to README
```markdown
## System Architecture
[View Interactive Knowledge Graph](graphify-out/graph.html)
```

### 3. Run Server for Team
```bash
# On shared machine
python3 graph_server.py

# Team accesses at:
http://shared-server-ip:8765
```

### 4. Reference in Docs
```markdown
The [Rule 1: Low Balance](graphify-out/graph.html?search=Rule%201) 
alert triggers when balance < ₹10,000
```

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Graph won't load in browser | Try a different browser (Chrome/Firefox) |
| "File not found" error | Use full path: `file:///home/labuser/Capstone/graphify-out/graph.html` |
| Port 8765 already in use | Kill process: `lsof -i :8765` and `kill -9 <PID>` |
| Blank page appears | Clear browser cache (Ctrl+Shift+Delete), refresh |
| Search doesn't work | Make sure JavaScript is enabled in browser |
| Too slow to load | Use direct HTML file instead of server |

---

## 📞 Resources

- **Graph File**: [graphify-out/graph.html](graphify-out/graph.html)
- **Full Guide**: [GRAPHIFY_GUIDE.md](GRAPHIFY_GUIDE.md)
- **Quick Ref**: [GRAPHIFY_ACCESS.txt](GRAPHIFY_ACCESS.txt)
- **Analysis**: [GRAPH_REPORT.md](graphify-out/GRAPH_REPORT.md)
- **Raw Data**: [graph.json](graphify-out/graph.json)
- **Graphify Docs**: https://github.com/safishamsi/graphify

---

## ✅ Next Steps

1. **NOW**: Open the graph using one of the links above
2. **5 min**: Search for your key components (Rule, Agent, Docker)
3. **10 min**: Read GRAPHIFY_GUIDE.md for full navigation
4. **Later**: Share with team, reference in docs, keep updated

---

## 🎉 You're Ready!

Your Smart Banking Agent system is now:
- ✅ **Visualized** - Interactive graph with all components
- ✅ **Documented** - Complete knowledge graph analysis
- ✅ **Queryable** - Search and explore relationships
- ✅ **Shareable** - Push to git, run server, embed in docs
- ✅ **Maintainable** - Easy incremental updates

**👉 Start exploring:** [Open Graph](file:///home/labuser/Capstone/graphify-out/graph.html)

---

**Created**: 2026-07-25  
**Nodes**: 366 | **Edges**: 535 | **Communities**: 37  
**Status**: ✅ Ready for exploration and team collaboration
