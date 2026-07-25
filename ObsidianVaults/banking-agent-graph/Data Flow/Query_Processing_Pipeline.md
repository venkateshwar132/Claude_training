---
title: Query Processing Pipeline
type: data-flow
---

# Banking Agent Query Processing Pipeline

## Complete Flow (10 Steps)

### 1. User Input (Frontend)
```python
# User types query in Streamlit chat
query = "How do I check my Balance?"
```

### 2. Session Management
```python
# SessionManager appends to conversation history
session_history = [
    {"role": "user", "content": query},
    # ... previous messages
]
```

### 3. API Request
```python
# Frontend sends to Backend
POST /query
Authorization: Bearer <JWT_TOKEN>
{
    "query": "How do I check my balance?",
    "session_id": "sess_xyz"
}
```

### 4. Authentication
**Component:** [[Authentication & Tokens]]
- JWT token validation
- User extraction from token
- Role-based access control

### 5. Intent Classification
**Component:** [[Intent Classification]]
```python
# IntentClassifier extracts intent + keywords
category = "account_information"  # confidence: 0.95
keywords = ["balance", "check", "account"]
```

### 6. Knowledge Base Search
**Component:** [[Knowledge Base Search]]
```python
# KnowledgeBase searches FAQs
results = [
    {"id": "faq_101", "question": "How do I check my balance?", "score": 0.92},
    {"id": "faq_102", "question": "What is my account balance?", "score": 0.87},
    # ... more results
]
```

### 7. Response Generation
**Component:** [[Response Generator]]
```python
# ResponseGenerator ranks & selects best match
response = {
    "success": True,
    "answer": "To check your balance...",
    "confidence": 0.92,
    "faq_id": "faq_101",
    "category": "account_information"
}
```

### 8. Telemetry Collection
**Component:** [[API Telemetry]] + [[Instrumentation & Tracing]]
- Classification span recorded
- KB search span recorded
- Response generation span recorded
- All spans correlated and sent to Grafana/Prometheus/Tempo

### 9. Response Formatting
**Component:** [[Streamlit Frontend & UI]]
```python
# ResponseFormatter displays response
📊 Confidence: 92%
✅ Answer: "To check your balance..."
```

### 10. Conversation Logging
```python
# SessionManager logs interaction
{
    "query": "How do I check my balance?",
    "response": {...},
    "category": "account_information",
    "timestamp": "2026-07-18T10:30:45Z",
    "trace_id": "xyz123"
}
```

## Critical Path Components

| Step | Component | Type | Status |
|------|-----------|------|--------|
| 4 | [[Authentication & Tokens]] | Auth | REQUIRED |
| 5 | [[Intent Classification]] | Logic | REQUIRED |
| 6 | [[Knowledge Base Search]] | Logic | REQUIRED |
| 7 | [[Response Generator]] | Logic | REQUIRED |
| 8 | [[Instrumentation & Tracing]] | Observability | OPTIONAL (but integrated) |

## Dependency Tree

```
Frontend (Streamlit)
  ├─ SessionManager → history tracking
  └─ sends query to Backend
     │
     Backend (FastAPI)
     ├─ QueryRequest model validation
     ├─ Authentication → JWT validation
     ├─ Intent Classification
     │   ├─ Category detection
     │   └─ Keyword extraction
     ├─ Knowledge Base Search
     │   ├─ FAQ loading
     │   └─ Similarity matching
     ├─ Response Generator
     │   ├─ Result ranking
     │   └─ Confidence threshold
     └─ Telemetry
         ├─ Span creation
         ├─ Metrics recording
         └─ Log aggregation

Frontend (Streamlit)
  ├─ Receives QueryResponse
  ├─ ResponseFormatter
  ├─ Displays with confidence badge
  └─ SessionManager → logs interaction
```

## Error Handling

### Low Confidence (< 0.7)
```
Response: "I'm not confident in an answer. Please contact support."
Action: Escalate to human agent
```

### Auth Failure
```
Response: 401 Unauthorized
Action: Prompt for re-login
```

### KB Search Miss
```
Response: "No FAQ found for category X"
Action: Return generic help message
```

## Performance Considerations

- Intent classification: ~50ms
- KB search: ~100ms (depends on index size)
- Response generation: ~10ms (just ranking + threshold check)
- **Total latency:** ~200ms (typical)

---

**Related:** [[System Overview]], [[Instrumentation & Tracing]], [[API Telemetry]]
