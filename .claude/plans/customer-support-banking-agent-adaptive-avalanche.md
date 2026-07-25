# Customer Support Banking Agent - Implementation Plan

## Context
Building a beginner-friendly AI chatbot application for banking customer support using Python, Streamlit/Gradio, and Claude AI. The agent will answer queries from a local banking knowledge base and refuse out-of-scope questions with a focus on educational clarity and scalable multi-agent architecture.

## Problem Statement
- Need a simple banking support chatbot that handles common queries
- Must be limited to banking domain (balance, branches, ATM, bills, loans, complaints)
- Should serve as both a working product and a learning platform for multi-agent AI architecture
- Requires implementation of sub-agents, isolation, delegation, and scalability patterns

## Approach Overview

### Phase 1: Foundation (Steps 1-3)
- **Problem identification** ✓ (Banking support chatbot with domain boundaries)
- **AIDLC planning** ✓ (Already mapped to 17 steps)
- **Project structure & configuration**
  - Create clean directory structure with `src/`, `backend/`, `frontend/`, `data/`
  - Initialize CLAUDE.md with project documentation
  - Create Skills.md for skill definitions
  - Configure Hooks settings for workflow automation

### Phase 2: Core Application (Steps 4-7)
- **Backend Sub-agent** (Python)
  - Banking knowledge base (FAQ data in JSON)
  - LLM integration with Claude API
  - Agent orchestration and routing
  - Domain validation (banking-only queries)
  
- **Frontend Sub-agent** (Streamlit/Gradio)
  - Chat UI with conversation history
  - Input validation
  - Response formatting
  - User session management

- **P3-Triage-Agent**
  - Review and validate agent responses
  - Check knowledge base relevance
  - Generate quality reports

- **Isolation & Delegation**
  - Worker pool pattern for scaling
  - Message passing between agents
  - Context window management

### Phase 3: Optimization (Steps 8-11)
- **Context Management**
  - Memory allocation (12-15% of corpus for history summaries)
  - Keep latest 8-10 prompts in active context
  - Conversation summarization strategy

- **Configuration & Reusability**
  - Centralized config management
  - Plugin/tool registration system
  - Environment-based settings

- **RAG Engine**
  - Index banking knowledge base
  - Semantic search for relevant FAQs
  - Relevance scoring

### Phase 4: Enterprise & Testing (Steps 12-16)
- **Code Review & Security**
  - Static analysis and code review
  - Security audit
  - Performance profiling

- **MCP Server Integration**
  - Custom MCP server for orchestrated app dev
  - Tool registration and management
  - Multi-agent coordination protocol

- **Load Testing**
  - JMeter/K6 setup for concurrent users
  - Dashboard with Grafana/visualization
  - Performance bottleneck identification

- **Prompt Engineering & POC**
  - Iterative prompt refinement
  - User feedback integration
  - Production readiness

## Critical Files to Create

### Structure
```
Day5_2/
├── README.md                      # Project setup & usage guide
├── CLAUDE.md                      # Project documentation
├── Skills.md                      # Skill definitions
├── requirements.txt               # Python dependencies
├── .env.example                   # Environment template
├── settings.json                  # Claude Code hooks config
│
├── src/
│   ├── __init__.py
│   ├── config.py                  # Configuration management
│   ├── constants.py               # Banking domain rules
│   └── utils.py                   # Shared utilities
│
├── backend/
│   ├── __init__.py
│   ├── knowledge_base.py          # Banking FAQ loader
│   ├── agent.py                   # Main banking agent
│   ├── triage_agent.py            # P3 triage/review agent
│   ├── llm_client.py              # Claude API client
│   └── validators.py              # Domain validators
│
├── frontend/
│   ├── __init__.py
│   ├── streamlit_app.py           # Main Streamlit UI
│   ├── gradio_app.py              # Alternative Gradio UI
│   └── components.py              # Reusable UI components
│
├── data/
│   ├── banking_faq.json           # Banking knowledge base
│   ├── rag_index.pkl              # Cached RAG embeddings
│   └── conversation_logs.json     # User conversations
│
├── tests/
│   ├── test_agent.py
│   ├── test_validators.py
│   └── test_knowledge_base.py
│
├── config/
│   ├── development.yaml           # Dev configuration
│   ├── production.yaml            # Prod configuration
│   └── mcp_server_config.json     # MCP server setup
│
└── monitoring/
    ├── dashboard.py               # Visualization dashboard
    └── load_test.py               # JMeter/K6 definition
```

## Implementation Details

### Step 3: Project Setup
1. Create directory structure
2. Initialize CLAUDE.md with codebase overview
3. Create Skills.md with available skills
4. Initialize settings.json for hooks configuration
5. Set up requirements.txt with dependencies:
   - `streamlit` or `gradio` for UI
   - `anthropic` for Claude API
   - `python-dotenv` for env management
   - `pydantic` for data validation
   - `chromadb` or `faiss` for RAG

### Step 4: Sub-agents
**Backend Agent responsibilities:**
- Load and parse banking FAQ database
- Route queries through Claude with banking context
- Validate responses stay within banking domain
- Handle error cases gracefully

**Frontend Agent responsibilities:**
- Render chat interface
- Manage conversation state
- Format agent responses for display
- Handle user sessions

### Step 5: P3-Triage-Agent
- Validate backend responses match knowledge base
- Check for domain adherence
- Flag uncertain or out-of-domain responses
- Generate quality metrics report

### Step 6-7: Isolation & Delegation
- Use message queues for inter-agent communication
- Worker pool pattern for scaling
- Separate memory contexts per agent
- Graceful degradation if any agent fails

### Step 11: RAG Engine
- Embed banking FAQ entries using sentence transformers
- Index embeddings in ChromaDB/FAISS
- Hybrid search (semantic + keyword)
- Return top-K relevant FAQs for context

### Step 13-14: MCP Server
- Register banking agent as MCP tool
- Expose knowledge base search endpoint
- Enable multi-agent tool orchestration
- Version management for API updates

## Verification & Testing
1. **Functional Testing**
   - Test each banking query type (balance, branch, ATM, bill, loan, complaint)
   - Verify refusal of non-banking questions
   - Check edge cases and error handling

2. **Integration Testing**
   - Test sub-agent communication
   - Verify triage agent quality checks
   - Load testing with concurrent users

3. **Security Testing**
   - Prompt injection resistance
   - No data leakage from knowledge base
   - API rate limiting and auth

4. **Performance Testing**
   - Response latency (<2s for typical queries)
   - Throughput under load (K6/JMeter)
   - Memory efficiency with 8-10 prompt history

## Dependencies & Tools
- **Framework**: Streamlit (primary) / Gradio (alternative)
- **LLM**: Claude API (via anthropic SDK)
- **RAG**: ChromaDB or FAISS for embeddings
- **Validation**: Pydantic dataclasses
- **Config**: YAML/JSON with environment overrides
- **Testing**: pytest, unittest
- **Load Testing**: K6 or Apache JMeter
- **Monitoring**: Custom dashboard + logs

## Selected Options
- **UI Framework**: Streamlit (beginner-friendly, rapid prototyping)
- **Implementation Scope**: Full 17-step implementation (complete product + scaling)
- **Knowledge Base**: JSON-based (sample banking FAQs for development)

## Success Criteria
✓ Streamlit chatbot handles 6 banking query types  
✓ Refuses non-banking questions politely  
✓ Code is beginner-friendly with clear comments  
✓ Multi-agent architecture implemented (backend, frontend, triage agents)  
✓ Scalable patterns for enterprise use (context trimming, worker pools)  
✓ Full documentation and README  
✓ MCP server for orchestration  
✓ Load testing dashboard (K6/JMeter integration)  
✓ Code review and security audit completed  
✓ Ready for user demonstration with POC improvements  

## Next Steps
1. ✓ Plan approved - proceed to implementation
2. Create project structure with all directories
3. Initialize CLAUDE.md, Skills.md, and configuration files
4. Implement backend banking agent and knowledge base
5. Build Streamlit frontend
6. Create sub-agents and isolation context
7. Add P3-Triage-Agent
8. Implement context trimming and memory management
9. Build configuration and plugin system
10. Create RAG engine
11. Add code review and security testing
12. Implement MCP server
13. Set up load testing infrastructure
14. Refine with prompt engineering
15. Prepare demonstration
