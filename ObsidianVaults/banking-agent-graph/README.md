# Banking Agent Knowledge Vault

Interactive knowledge vault for the Banking Agent codebase generated from Graphify analysis.

## 📊 Contents

- **284 Nodes** from graphify-out/graph.json
- **445 Edges** mapping dependencies and interactions
- **20 Communities** organized by functionality
- **10 God Nodes** (most connected hubs)

## 📁 Structure

```
├── Architecture/
│   ├── Index.md                 ← START HERE
│   ├── System_Overview.md
│   └── Communities/
│       ├── Authentication & Tokens.md
│       ├── FastAPI Backend Endpoints.md
│       └── ... (20 community files)
│
├── God Nodes/
│   ├── UserInDB.md
│   ├── KnowledgeBase.md
│   ├── ResponseGenerator.md
│   └── ... (10 god node files)
│
├── Data Flow/
│   └── Query_Processing_Pipeline.md
│
└── Modules/
    ├── KnowledgeBase.md
    └── ... (module deep-dives)
```

## 🚀 Quick Start

1. **Start here:** [[Architecture/Index|Index]]
2. **System overview:** [[System Overview]]
3. **Find a component:** Search for its name
4. **Browse god nodes:** Click [[KnowledgeBase]], [[ResponseGenerator]], etc.
5. **Explore communities:** [[Authentication & Tokens]], [[FastAPI Backend Endpoints]], etc.

## 🔍 Common Queries

### "How does a query get processed?"
→ [[Query Processing Pipeline]]

### "What's KnowledgeBase connected to?"
→ Navigate to [[KnowledgeBase]] god node page

### "Which components use Authentication?"
→ Browse [[Authentication & Tokens]] community

### "What are the most critical components?"
→ [[God Nodes]] (10 hubs with 10+ edges)

## 🔗 Cross-Links

Obsidian will auto-generate:
- **Backlinks** — shows which pages link to current page
- **Graph view** — visual network of all connections
- **Local graph** — immediate neighbors of current page

## 📈 Statistics

| Metric | Value |
|--------|-------|
| Total Nodes | 284 |
| Total Edges | 445 |
| Communities | 20 |
| God Nodes | 10 |
| Import Cycles | 0 |
| Extraction Type | 94% EXTRACTED, 6% INFERRED |

## 💾 Data Source

Generated from: `/home/labuser/day5_3/graphify-out/graph.json`

**Last Updated:** 2026-07-18

## 🛠️ Tools

- **Graphify:** Python package for AST extraction + clustering
- **Obsidian MCP:** Knowledge management plugin
- **D3.js Dashboard:** Interactive visualization at `http://localhost:8765/graphify_dashboard.html`

---

**Welcome to the Banking Agent Knowledge Vault!** 🧠✨
