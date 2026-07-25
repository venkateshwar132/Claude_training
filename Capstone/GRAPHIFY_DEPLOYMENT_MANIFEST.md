# Graphify Knowledge Graph - Deployment Manifest

**Project**: Smart Banking Notification AI Agent  
**Generated**: 2026-07-25  
**Status**: ✅ Ready for Local Deployment

---

## 🎯 What You Have

A complete relational knowledge graph of your banking agent system with **366 nodes** and **535 relationships** representing:

### Core Entities
- ✅ 7 Alert Rules (Low Balance, EMI, CC, High Spending, Salary, CC Utilization, Insufficient Funds)
- ✅ 11 Agents (designed architecture)
- ✅ 3 Data Models (CustomerAccount, Alert, Transaction)
- ✅ Deployment targets (Docker, Kubernetes, Local)
- ✅ Observability stack (OTEL, Prometheus, Grafana, Loki, Tempo)
- ✅ Load testing (K6 scenarios & baselines)
- ✅ Governance policies (6 areas)
- ✅ MCP tools (6 tool definitions)

### Analysis Results
- **37 communities** detected and labeled
- **10 god nodes** (central connectors)
- **5 surprising connections** (cross-cutting relationships)
- **Confidence scores** 0.7-0.95 for all edges

---

## 🚀 Local Deployment Links

### Direct Access (No Server)

**Fastest option** - Open directly in browser:

```
file:///home/labuser/Capstone/graphify-out/graph.html
```

**Copy-paste into browser address bar for immediate access.**

### With Local Server

Interactive server for queries and APIs:

```bash
cd /home/labuser/Capstone
python3 graph_server.py
```

Then open: **http://localhost:8765**

**Features:** Search, API access, interactive queries, cross-browser sync

### Direct File Access

```bash
# View in terminal
open graphify-out/graph.html                    # macOS
xdg-open graphify-out/graph.html              # Linux
start graphify-out/graph.html                  # Windows

# Or from file explorer:
graphify-out/
  ├── graph.html              ← Double-click this
  ├── graph.json              ← Raw data
  ├── GRAPH_REPORT.md         ← Analysis
  └── .graphify_labels.json   ← Community labels
```

---

## 📊 Files Created

### Graph Visualization
| File | Size | Purpose |
|------|------|---------|
| `graphify-out/graph.html` | 276 KB | Interactive visualization (open in browser) |
| `graphify-out/graph.json` | 281 KB | Raw graph data (NetworkX JSON format) |

### Analysis & Documentation
| File | Size | Purpose |
|------|------|---------|
| `GRAPH_REPORT.md` | 9.2 KB | Detailed analysis with god nodes & surprises |
| `GRAPHIFY_GUIDE.md` | 8.9 KB | Complete user guide for the graph |
| `graph_server.py` | 5.3 KB | Python server for interactive access |

### Configuration
| File | Purpose |
|------|---------|
| `graphify-out/.graphify_labels.json` | Community labels |
| `graphify-out/.graphify_root` | Project root for incremental updates |
| `graphify-out/.graphify_python` | Python interpreter used |
| `graphify-out/cost.json` | Extraction cost tracking |

---

## 🔍 Key Findings

### God Nodes (Most Important)

1. **banking_agent.py** - Core alert engine, all rules evaluated here
2. **app.py** - Streamlit dashboard, all UI components
3. **Alert** - Central data model, all rules generate alerts
4. **CustomerAccount** - Root entity, all rules operate on customer data
5. **generate_alerts()** - Main function, orchestrates all 7 rules

### Community Structure

```
Alert Rules & Monitoring (8 clusters, 67 nodes)
  ├─ Rule definitions & triggers
  ├─ Alert message templates
  └─ Escalation logic

Deployment & Infrastructure (3 clusters, 45 nodes)
  ├─ Docker orchestration
  ├─ Kubernetes production setup
  └─ Local development options

Observability & Telemetry (2 clusters, 38 nodes)
  ├─ OpenTelemetry collection
  ├─ Prometheus metrics
  ├─ Grafana dashboards
  ├─ Loki log aggregation
  └─ Tempo trace storage

Governance & Compliance (2 clusters, 42 nodes)
  ├─ Policy framework (P-001 to P-006)
  ├─ Approval workflows
  ├─ Audit requirements
  └─ RBI DPSS compliance

Testing & Performance (3 clusters, 51 nodes)
  ├─ K6 load tests
  ├─ Performance baselines
  ├─ SLA validation
  └─ Stress scenarios

Dashboard & UI (3 clusters, 38 nodes)
  ├─ Streamlit components
  ├─ Visualization panels
  └─ Alternative Flask web app

Architecture & Integration (Remaining clusters)
  └─ MCP tools, APIs, microservice design
```

---

## 🎓 How to Use

### 1. Browse the Graph
- Open `graph.html`
- Search for: "Rule", "Docker", "Alert", "Agent", etc.
- Click nodes to see relationships
- Drag to rearrange, zoom to explore

### 2. Understand the Architecture
- Read `GRAPH_REPORT.md` for analysis
- Check `GRAPHIFY_GUIDE.md` for detailed navigation
- Look at god nodes to see system spine

### 3. Query for Specific Information
```bash
# Start server first
python3 graph_server.py

# Then use graphify CLI
graphify query "How do alert rules work?"
graphify path "CustomerAccount" "Grafana"
graphify explain "generate_alerts"
```

### 4. Export for Other Uses
```bash
# Gephi/yEd format
graphify export graphml

# Neo4j database
graphify export neo4j > cypher_commands.txt

# Embedded SVG
graphify export svg
```

---

## 🔧 Troubleshooting

### Graph won't load
```bash
# Verify files exist
ls graphify-out/graph.html graphify-out/graph.json

# Regenerate if needed
graphify /home/labuser/Capstone
```

### Browser shows blank page
- Check browser console (F12) for errors
- Ensure JavaScript is enabled
- Try a different browser (Chrome/Firefox recommended)
- Clear browser cache (Ctrl+Shift+Delete)

### Port 8765 already in use
```bash
# Find what's using it
lsof -i :8765

# Kill it
kill -9 <PID>

# Or use different port
sed -i 's/PORT = 8765/PORT = 8766/' graph_server.py
python3 graph_server.py
```

### Large file won't open
```bash
# Use server instead of direct HTML
python3 graph_server.py
# Then open http://localhost:8765

# Or split graph into smaller views
graphify export svg                   # Lighter format
```

---

## 📈 Statistics

- **Total Entities**: 366 nodes
- **Total Relationships**: 535 edges
- **Communities**: 37 clusters
- **God Nodes**: 10 central hubs
- **Hyperedges**: 5 complex workflows
- **File Coverage**: 91 total files
  - 30 code files
  - 61 documentation files
- **Total Content**: ~1.1M words

---

## 🔄 Incremental Updates

After making changes to your code, update the graph:

```bash
# Re-extract only changed files
graphify --update

# Rerun community detection
graphify --cluster-only

# Watch for changes and auto-rebuild
graphify --watch
```

---

## 📤 Integration Points

### Share with Team
```bash
# Push to repository
git add graphify-out/
git commit -m "[DOCS] Update knowledge graph"
git push

# Link in README.md
[![Knowledge Graph](graphify-out/graph.html)](graphify-out/graph.html)
```

### Embed in Documentation
```markdown
## System Architecture
[View Interactive Knowledge Graph](graphify-out/graph.html)

The graph shows all system entities:
- 366 nodes (components, rules, agents, concepts)
- 535 relationships (dependencies, triggers, ownership)
- 37 communities (logical groupings)
```

### API Integration
```bash
# Query graph via CLI
graphify query "What are the deployment requirements?"

# Use in scripts
graphify export neo4j | psql -f -
```

---

## 🎯 Next Steps

### Immediate
1. ✅ Open graph.html to explore
2. ✅ Read GRAPHIFY_GUIDE.md for navigation
3. ✅ Search for your components (Rule, Agent, etc.)

### Short Term
1. Share `graphify-out/` with your team
2. Add graph links to README.md
3. Use for architecture documentation
4. Reference in design decisions

### Long Term
1. Keep graph updated with `--update`
2. Export to Neo4j for complex queries
3. Generate diagrams from model
4. Use for governance audit trails

---

## 📞 Support

- **Graphify Docs**: https://github.com/safishamsi/graphify
- **Your Guide**: [GRAPHIFY_GUIDE.md](./GRAPHIFY_GUIDE.md)
- **Analysis**: [GRAPH_REPORT.md](./graphify-out/GRAPH_REPORT.md)
- **Raw Data**: [graph.json](./graphify-out/graph.json)

---

## ✅ Verification Checklist

- [x] Graph extracted from all 91 files
- [x] 366 nodes created with metadata
- [x] 535 relationships established
- [x] 37 communities detected
- [x] HTML visualization generated
- [x] Python server created
- [x] Documentation written
- [x] Ready for local deployment

**Status: READY ✅**

---

**Generated**: 2026-07-25  
**Project**: Smart Banking Notification AI Agent  
**Maintained By**: venkateshwar123
