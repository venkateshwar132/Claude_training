---
title: System Overview
type: architecture
---

# Banking Agent System Overview

## Three-Tier Architecture

```
┌─────────────────────────────────────────┐
│  Frontend (Streamlit)                   │
│  - Session Management                   │
│  - Chat Interface                       │
│  - Response Formatting                  │
└────────────┬────────────────────────────┘
             │ HTTP /query
             ▼
┌─────────────────────────────────────────┐
│  Backend (FastAPI)                      │
│  - JWT Authentication                   │
│  - Query Routing                        │
│  - Response Orchestration               │
└────────────┬────────────────────────────┘
             │
      ┌──────┴──────┬──────────┬─────────┐
      ▼             ▼          ▼         ▼
   Intent       Knowledge    Response   Telemetry
   Classifier   Base         Generator  & Logging
```

## Key Components

### Frontend Layer
- **[[Streamlit Frontend & UI]]** — chat interface, session tracking
- **SessionManager** — maintains conversation history
- **ResponseFormatter** — formats API responses with confidence indicators

### Backend Layer
- **[[FastAPI Backend Endpoints]]** — HTTP API, query dispatcher
- **[[Authentication & Tokens]]** — JWT token creation & validation
- **FAQItem & QueryRequest/Response** — data models

### Business Logic Layer
- **[[Intent Classification]]** — categorizes user queries into banking topics
- **[[Knowledge Base Search]]** — FAQ loading & similarity search
- **[[Response Generator]]** — ranks FAQs by confidence, selects best match

### Observability Layer
- **[[Instrumentation & Tracing]]** — OpenTelemetry spans for each operation
- **[[API Telemetry]]** — health checks, metrics collection
- **get_logger()** — centralized logging hub

## Data Flow: Query → Response

```
1. User submits query in Streamlit
   ↓
2. SessionManager appends to conversation history
   ↓
3. Frontend sends POST /query with Bearer token
   ↓
4. Backend auth middleware validates JWT
   ↓
5. IntentClassifier extracts category + keywords
   ↓
6. KnowledgeBase searches FAQs by category & keyword
   ↓
7. ResponseGenerator ranks results by confidence
   ↓
8. If confidence > threshold: return best FAQ
   Else: escalate to human agent
   ↓
9. Frontend displays response with confidence badge
   ↓
10. SessionManager logs interaction for trace correlation
```

## God Nodes (Most Connected)

| Node | Edges | Role |
|------|-------|------|
| [[UserInDB]] | 19 | User model hub |
| [[KnowledgeBase]] | 19 | FAQ search engine |
| [[ResponseGenerator]] | 15 | Query orchestrator |
| [[SessionManager]] | 12 | Conversation tracking |

## Bridge Nodes (Cross-Community)

- **[[get_logger()]]** bridges Auth ↔ API ↔ Telemetry ↔ Instrumentation
- **[[KnowledgeBase]]** connects Search ↔ Intent ↔ Backend ↔ Tracing
- **[[ResponseGenerator]]** connects Intent ↔ Search ↔ API ↔ Tests

## Technologies

- **Frontend:** Streamlit (Python web UI)
- **Backend:** FastAPI (Python async web framework)
- **Auth:** JWT tokens with SHA256 hashing
- **Query Processing:** Intent classification + semantic search + confidence scoring
- **Observability:** OpenTelemetry → Grafana/Prometheus/Tempo/Loki

---

**Related:** [[Index]], [[Data Flow]], [[Communities]]
