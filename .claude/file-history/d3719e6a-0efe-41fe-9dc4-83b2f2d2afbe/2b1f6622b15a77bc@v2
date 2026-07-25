---
name: graphify-banking-agent-graph
description: "Graphify analysis of banking agent codebase—284 nodes, 445 edges, 20 communities"
metadata: 
  node_type: memory
  type: project
  originSessionId: d3719e6a-0efe-41fe-9dc4-83b2f2d2afbe
  modified: 2026-07-18T09:58:28.614Z
---

## Banking Agent Knowledge Graph (2026-07-18)

High-level map of the banking agent system generated via Graphify AST extraction.

**Scope:** `/home/labuser/day5_3` — 73 files (33 code, 40 docs)  
**Graph Size:** 284 nodes · 445 edges · 20 communities  
**Extraction Cost:** 0 tokens (AST-only, no LLM)

### Most Connected (God Nodes)
1. `UserInDB` (19 edges) — user model used everywhere
2. `KnowledgeBase` (19 edges) — FAQ search engine, central hub
3. `ResponseGenerator` (15 edges) — orchestrates query → response
4. `SessionManager` (12 edges) — Streamlit conversation tracking
5. `authenticate_user()` (11 edges) — auth entry point
6. `create_access_token()` (11 edges) — token factory
7. `get_logger()` (11 edges) — logging bridge across modules

### Bridge Nodes (Cross-Community)
- `get_logger()` — connects Instrumentation ↔ Auth ↔ API ↔ Telemetry
- `KnowledgeBase` — connects Search ↔ Backend ↔ Intent ↔ Tracing
- `ResponseGenerator` — connects Intent ↔ Search ↔ API ↔ Tests

### Core Communities (8 major)
| # | Name | Nodes | Role |
|---|------|-------|------|
| 0 | Auth & Tokens | 50 | JWT, passwords, roles |
| 1 | FastAPI Backend | 40 | Endpoints, models, dependencies |
| 2 | Streamlit Frontend | 22 | UI, session mgmt, formatting |
| 3 | Intent Classification | 28 | Category detection, keywords |
| 4 | Instrumentation | 20 | Tracing, spans, OpenTelemetry |
| 5 | Knowledge Base | 20 | FAQ search, loading |
| 6 | API Telemetry | 24 | Health checks, metrics |
| 7 | Response Generator | 14 | Rank FAQs, confidence scoring |

### Key Insights
- **Clean architecture:** 0 import cycles, clear three-tier separation (frontend → backend → business logic)
- **Logging centralization:** `get_logger()` is a consistent bridge across all modules
- **Intent-driven:** Intent Classification sits between frontend and KB/response generation
- **Observability-first:** Instrumentation module integrated into query pipeline + telemetry stack

### Graph Artifacts
- `graphify-out/graph.json` — raw node/edge data (ready for Neo4j, etc.)
- `graphify-out/GRAPH_REPORT.md` — full audit with surprising connections
- `graphify-out/graph.html` — D3 standalone visualization
- `graphify_dashboard.html` — custom dashboard with inspector (at `http://localhost:8765`)

### How to Use This Graph
- **Find dependencies:** `graphify query "What calls KnowledgeBase?"`
- **Trace data flow:** `graphify path "Streamlit" "KnowledgeBase"`
- **Explore communities:** Open `graphify-out/graph.html` or dashboard
- **Incremental updates:** After code changes, run `graphify --update` (fast, only new/changed files)

### Related Memories
[[banking-agent-architecture]] — three-tier design details  
[[observability-stack]] — telemetry, tracing, logging

---

**How to apply:** When analyzing the banking agent codebase, reference this graph for:
- Understanding module dependencies and data flow
- Identifying critical hubs (UserInDB, KnowledgeBase, ResponseGenerator)
- Finding cross-module communication bridges (get_logger, instrumentation)
- Locating tests corresponding to specific components (Response Generator Tests community)

If the codebase changes significantly (new modules, major refactors), re-run `graphify --update` to keep the graph fresh.
