# Banking Agent Skills Registry

## Overview
This document defines all skills and tools available to the multi-agent system for the Customer Support Banking Agent.

## Sub-Agent Skills

### Frontend Agent Skills
**Primary Responsibility**: User interaction and UI management

| Skill | Purpose | Input | Output |
|-------|---------|-------|--------|
| `render_chat_interface` | Display conversation history | User messages, agent responses | HTML-rendered chat |
| `format_response` | Format agent response for display | Raw agent response | Formatted, user-friendly text |
| `manage_session_state` | Handle user session persistence | User ID, session data | Session object |
| `validate_input` | Sanitize user input, detect Intent | User input text | Cleaned input + detected intent |
| `show_warning` | Display domain violation warning | Warning message | UI notification |
| `stream_response` | Stream response tokens in real-time | Token stream | Progressive UI update |

### Backend Agent Skills
**Primary Responsibility**: Query processing and knowledge retrieval

| Skill | Purpose | Input | Output |
|-------|---------|-------|--------|
| `retrieve_faq` | Fetch relevant FAQ from knowledge base | Query text | Top-K FAQ entries |
| `validate_domain` | Check if query is banking-related | Query text | Boolean (is_banking) + confidence |
| `route_query` | Route to appropriate handler | Query + domain check | Handler ID + parameters |
| `call_claude_api` | Call Claude with banking context | Query + system prompt | Response text |
| `parse_response` | Extract structured info from Claude | Raw response | Structured data |
| `track_conversation` | Log conversation for analysis | Query + response | Logged entry |

### P3-Triage-Agent Skills
**Primary Responsibility**: Quality validation and reporting

| Skill | Purpose | Input | Output |
|-------|---------|-------|--------|
| `review_response_quality` | Validate response relevance | Response + query + FAQ used | Quality score |
| `check_domain_adherence` | Verify banking-only rule followed | Response text | Adherence report |
| `flag_uncertain_answers` | Identify low-confidence responses | Score + response | Flag report |
| `generate_quality_report` | Create metrics summary | N responses + reviews | Report JSON |
| `detect_hallucination` | Check for knowledge base coherence | Response text + knowledge base | Confidence score |

## Tool Integration

### Internal Tools (Backend)
```python
# Knowledge Base Access
tools.retrieve_faq(query: str, top_k: int) -> List[Dict]

# Domain Validation
tools.is_banking_query(query: str) -> (bool, float)  # (is_banking, confidence)

# LLM Integration
tools.call_claude(prompt: str, context: str, model: str) -> str

# Data Logging
tools.log_conversation(user_id: str, query: str, response: str) -> bool
```

### External Tools (Claude Plugins)
- **Banking Data API** (Future): Real balance/branch/ATM lookup
- **Notification Service** (Future): Send complaint tickets
- **Feedback Collection** (Future): Post-interaction surveys

### MCP Server Tools (Step 13-14)
```
mcp://banking-agent/retrieve-faq
mcp://banking-agent/validate-query
mcp://banking-agent/get-metrics
mcp://banking-agent/search-knowledge-base
```

## Knowledge Base Categories

### Banking Query Categories
1. **Account & Balance** - Account information, balance inquiry, transaction history
2. **Branch Services** - Branch locations, timings, services offered
3. **ATM Locator** - ATM locations, nearby ATM finder, ATM fees
4. **Cards & Billing** - Credit card bill due date, statement, rewards, fees
5. **Loans** - Loan products, eligibility, rates, application process
6. **Complaints** - Complaint registration, grievance redressal, escalation

## Skill Composition Patterns

### Simple Query Flow
```
Input → Validate Domain → Retrieve FAQ → Call Claude → Format Response → Display
```

### Complex Query Flow
```
Input → Validate Domain → Multi-part Routing 
  → Retrieve FAQ (category 1)
  → Retrieve FAQ (category 2)
  → Call Claude (multi-context)
  → Triage Review → Format Response → Display
```

### Escalation Flow
```
Input → Validate Domain → Insufficient FAQ → Generate Ticket
  → Escalate to Human → Send Notification → Track Status
```

## Skill Configuration

### Runtime Configuration (`config/production.yaml`)
```yaml
skills:
  retrieve_faq:
    top_k: 3
    similarity_threshold: 0.6
  validate_domain:
    confidence_threshold: 0.7
  call_claude_api:
    model: claude-opus-4-8
    temperature: 0.3
    max_tokens: 1024
  triage_review:
    enabled: true
    quality_threshold: 0.8
```

## Scalability Considerations

### Skill Priorities
- **Critical**: `retrieve_faq`, `validate_domain`, `call_claude_api`
- **Important**: `format_response`, `manage_session_state`
- **Optional**: `log_conversation`, `generate_quality_report`

### Resource Allocation
- Validate Domain: <100ms (local regex)
- Retrieve FAQ: 50-200ms (embedding search)
- Call Claude API: 500-2000ms (network)
- Triage Review: 200-500ms (local processing)

### Fallback Strategies
- **FAQ Retrieval Fails**: Return generic "How can we help?" + FAQ index
- **Claude API Timeout**: Return cached response or escalate
- **Domain Check Uncertain**: Apply conservative rule (ask for clarification)

## Testing Skills

### Unit Test Coverage
```python
test_retrieve_faq_accuracy()
test_validate_domain_boundary_cases()
test_call_claude_error_handling()
test_format_response_edge_cases()
test_triage_quality_scoring()
```

### Integration Test Coverage
```python
test_full_banking_query_flow()
test_non_banking_query_rejection()
test_multi_part_query_handling()
test_session_state_persistence()
test_concurrent_user_requests()
```

## Future Skills (Steps 13-17)

### MCP Integration
- Tool registration protocol
- Multi-agent orchestration
- Cross-agent communication

### Load Testing
- Performance metrics collection
- Latency distribution analysis
- Throughput measurement

### Prompt Engineering
- Dynamic system prompt tuning
- Response quality optimization
- User feedback incorporation

## Monitoring & Metrics

### Skill Usage Metrics
- Invocation count per skill
- Average execution time
- Error rate and types
- User satisfaction rating

### Performance SLAs
- Query response: <2 seconds
- FAQ retrieval: <200ms
- Domain validation: <100ms
- Overall system uptime: >99%
