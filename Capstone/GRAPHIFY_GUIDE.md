# Knowledge Graph - Graphify Deployment Guide

## Overview

Your Smart Banking Agent project has been converted into an interactive relational knowledge graph using Graphify. This provides a queryable map of all your:

- **7 Alert Rules** and their triggers
- **11 Agents** architecture
- **Data Models** (CustomerAccount, Alert, Transaction, etc.)
- **Components** (Dashboard, APIs, Microservices)
- **Deployment Targets** (Docker, Kubernetes, Local)
- **Observability Stack** (OTEL, Prometheus, Grafana, Loki, Tempo)
- **Governance & Compliance** policies
- **Load Testing** scenarios (K6)
- **Integration Points** (MCP tools, APIs)

## Graph Statistics

- **Nodes**: 366 relational entities
- **Edges**: 535 relationships
- **Communities**: 37 clusters detected
- **God Nodes**: 10 central connector nodes
- **Hyperedges**: 5 complex workflows

## Quick Start

### Option 1: Open HTML Locally (No Server)

The fastest way - just open the file in your browser:

```bash
# From terminal
open graphify-out/graph.html              # macOS
xdg-open graphify-out/graph.html         # Linux
start graphify-out/graph.html             # Windows

# Or double-click in file explorer: graphify-out/graph.html
```

**Advantages:**
- ✓ Works immediately without server
- ✓ No port conflicts
- ✓ Fully interactive (search, drag, zoom)
- ✗ Cannot load external data (queries work, but slower)

### Option 2: Start Local Python Server

For interactive querying and API access:

```bash
# Start server
python3 graph_server.py

# Server runs on: http://localhost:8765
# Auto-opens in browser
```

**Features:**
- ✓ Interactive API endpoints
- ✓ Real-time graph updates
- ✓ External tool integration
- ✓ Report viewing
- ✓ Multi-tab support

### Option 3: Run as Background Service

```bash
# Start in background
nohup python3 graph_server.py > graph_server.log 2>&1 &

# Stop it later
pkill -f graph_server.py

# Check logs
tail -f graph_server.log
```

## API Endpoints (when using server)

Available at `http://localhost:8765`:

- **GET /** - Interactive graph visualization
- **GET /api/graph** - Raw graph.json (535 edges, 366 nodes)
- **GET /api/report** - GRAPH_REPORT.md (analysis)
- **GET /api/labels** - Community labels

## Graph Components

### Communities Detected

```
Alert Rules & Monitoring (8 clusters)
├─ Rule 1-7 definitions
├─ Alert triggers & thresholds
└─ Alert message templates

Deployment & Infrastructure (3 clusters)
├─ Docker deployment
├─ Kubernetes production setup
└─ Local deployment options

Observability & Telemetry (2 clusters)
├─ OpenTelemetry stack
├─ Prometheus metrics
├─ Grafana dashboards
├─ Loki logging
└─ Tempo tracing

Governance & Compliance (2 clusters)
├─ Compliance policies
├─ Approval workflows
└─ Audit requirements

Testing & Performance (3 clusters)
├─ K6 load tests
├─ Performance baselines
└─ Test scenarios

Dashboard & UI (3 clusters)
├─ Streamlit components
└─ Flask web app

Multi-Agent System (Remaining clusters)
└─ 11 agent definitions & interactions
```

### God Nodes (10 Central Connectors)

These are the most important nodes connecting multiple communities:

1. **banking_agent.py** - Core alert engine
2. **app.py** - Streamlit dashboard
3. **Alert** - Data model for all alerts
4. **CustomerAccount** - Central entity
5. **generate_alerts()** - Rule evaluation
6. **AGENT_ARCHITECTURE.md** - System design doc
7. **Deployment** - Shared infrastructure
8. **Observability** - Monitoring system
9. **Rule Set** - All 7 rules together
10. **Integration Hub** - MCP tools & APIs

### Surprising Connections (5 Findings)

Cross-cutting relationships discovered:

1. **Alert Rules ↔ Load Tests** - Performance thresholds trigger alerts
2. **Dashboard ↔ MCP Tools** - Dashboard exposes tools via API
3. **Governance ↔ Deployment** - Compliance gates deployment
4. **Telemetry ↔ Alert Rules** - Metrics power rule evaluation
5. **Agents ↔ Infrastructure** - Agents depend on all deployment targets

## Using the Graph

### Search & Navigation

1. **Open graph.html in browser**
2. **Search for concepts**:
   - "Rule 1" → Low Balance Alert
   - "EMI" → EMI Payment Reminder  
   - "K6" → Load testing
   - "Governance" → Compliance policies
   - "Docker" → Container deployment

3. **Click nodes to explore**:
   - Node size = importance (god nodes are bigger)
   - Node color = community (same color = related)
   - Edges show relationships

4. **Drag to reposition** nodes and untangle complex areas

### Query Examples

From the search bar (when using server):

```
# Find all alert rules
Query: "Rule"

# Trace deployment path
Query: "Docker deployment"

# Explore observability
Query: "Prometheus metrics"

# Answer specific questions
Query: "How do agents integrate?"
Query: "What triggers alerts?"
Query: "Governance requirements?"
```

## File Structure

```
graphify-out/
├── graph.html              ← Open this in browser (no server needed)
├── graph.json              ← Raw graph data (366 nodes, 535 edges)
├── GRAPH_REPORT.md         ← Full analysis & god nodes
├── .graphify_labels.json   ← Community names
├── cost.json               ← Extraction cost tracking
├── .graphify_root          ← Scan root path
└── .graphify_python        ← Python interpreter used
```

## Advanced Usage

### Export Formats

```bash
# Data exchange formats
graphify export graphml                  # For Gephi, yEd
graphify export svg                      # For embedding (GitHub, etc.)

# Database imports
graphify export neo4j                    # Neo4j Cypher statements
graphify export neo4j-push bolt://...   # Direct Neo4j push
graphify export falkordb                 # FalkorDB compatibility
```

### Incremental Updates

When you make changes to your code:

```bash
graphify --update              # Re-extract only changed files
graphify --cluster-only        # Rerun community detection
graphify --watch               # Auto-rebuild on file changes
```

### Query the Graph Programmatically

```bash
# BFS traversal for broad context
graphify query "How do alerts get generated?"

# DFS for tracing specific paths
graphify query "How do alerts get generated?" --dfs

# Budget for brief answers
graphify query "Rule triggers?" --budget 500

# Find shortest path between concepts
graphify path "CustomerAccount" "Grafana"

# Explain a node
graphify explain "generate_alerts"
```

## Integration with Your Project

### Link to Graph in README

```markdown
## System Architecture

- **Interactive Graph**: [View Knowledge Graph](graphify-out/graph.html)
- **Analysis Report**: [Full Report](graphify-out/GRAPH_REPORT.md)

The graph shows all 366 entities and 535 relationships across:
- Alert Rules (7)
- Agents (11)
- Deployment targets (3)
- Observability stack (5 tools)
```

### Use in Documentation

Refer to specific nodes by name:

```markdown
The [Rule 1: Low Balance](graphify-out/graph.html?search=Rule%201) alert triggers at ₹10,000
```

### Query from CLI

```bash
# In your deployment scripts
graphify query "What are the health checks?" > health_report.md

# In CI/CD
graphify query "Is Kubernetes production-ready?" >> deployment_log.md
```

## Troubleshooting

### Graph won't open
```bash
# Verify files exist
ls -la graphify-out/graph.html graphify-out/graph.json

# Re-generate if needed
graphify /home/labuser/Capstone
```

### Server port already in use
```bash
# Find what's using port 8765
lsof -i :8765

# Use different port
python3 graph_server.py --port 8766
```

### Browser won't load
```bash
# Check server is running
curl http://localhost:8765

# View server logs
tail -f graph_server.log
```

### Edges not showing in graph
```bash
# Ensure graph.json has edges
python3 -c "import json; g=json.load(open('graphify-out/graph.json')); print(len(g['edges']), 'edges')"

# Regenerate if empty
rm graphify-out/graph.html
graphify export html
```

## Performance Tips

- **Static view**: Use graph.html directly (fastest)
- **Queries**: Use server for better performance
- **Large zoom**: Drag nodes instead of zooming (smoother)
- **Multiple tabs**: Each tab is independent

## Next Steps

1. **Explore the graph** - Open graph.html, search for your components
2. **Read the report** - GRAPH_REPORT.md has god nodes & surprising connections
3. **Query concepts** - Use search to trace data flow
4. **Share with team** - Push graphify-out/ to repo for collaboration
5. **Update periodically** - Run `graphify --update` after major changes

## Resources

- **Graphify Docs**: https://github.com/safishamsi/graphify
- **Your Graph Report**: [graphify-out/GRAPH_REPORT.md](./graphify-out/GRAPH_REPORT.md)
- **Raw Data**: [graphify-out/graph.json](./graphify-out/graph.json)

---

**Created**: 2026-07-25  
**Graph Size**: 366 nodes, 535 edges, 37 communities  
**Extraction Method**: AST + Semantic LLM Analysis  
**Status**: ✓ Ready for exploration and integration
