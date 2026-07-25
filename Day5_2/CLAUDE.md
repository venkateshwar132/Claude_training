# Customer Support Banking Agent - Project Documentation

## Project Overview
A multi-agent AI chatbot system for banking customer support. The application uses Claude AI to answer banking-related queries from a local knowledge base and politely refuses non-banking questions.

**Tech Stack**: Python, Streamlit (UI), Anthropic Claude API, ChromaDB (RAG), Multi-Agent Architecture

## Problem Statement
Build a scalable, beginner-friendly banking support agent that:
1. Handles 6 core banking query types (balance, branches, ATM, bills, loans, complaints)
2. Maintains strict domain boundaries (banking-only)
3. Demonstrates enterprise patterns for multi-agent AI systems
4. Provides clear comments for educational value

## Architecture Overview

### Multi-Agent System
- **Frontend Agent**: Streamlit UI, session management, user interaction
- **Backend Agent**: Query routing, knowledge base lookup, Claude API integration
- **P3-Triage-Agent**: Quality validation, domain adherence checking, reporting
- **Worker Pool**: Scalable orchestration with message passing and isolation

### Core Components
1. **Knowledge Base** (`data/banking_faq.json`): Banking FAQs with categories
2. **RAG Engine** (`backend/rag_engine.py`): Semantic search over knowledge base
3. **Domain Validator** (`backend/validators.py`): Ensures banking-only queries
4. **Agent Orchestrator** (`backend/agent.py`): Main Claude agent with tools
5. **Streamlit App** (`frontend/streamlit_app.py`): User-facing chat interface

## Directory Structure
```
Day5_2/
├── data/
│   ├── banking_faq.json          # Banking knowledge base
│   └── rag_index.pkl             # Cached embeddings
├── backend/
│   ├── agent.py                  # Main banking agent
│   ├── rag_engine.py             # RAG/embeddings
│   ├── validators.py             # Domain validation
│   ├── triage_agent.py           # Quality review
│   └── llm_client.py             # Claude API wrapper
├── frontend/
│   ├── streamlit_app.py          # Main UI
│   └── components.py             # Reusable components
├── src/
│   ├── config.py                 # Configuration
│   ├── constants.py              # Banking domain rules
│   └── utils.py                  # Utilities
├── tests/                        # Unit and integration tests
├── config/                       # YAML configuration files
├── monitoring/                   # Dashboard and load testing
└── .claude/                      # Claude Code workspace config
```

## Getting Started

### Setup
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with your ANTHROPIC_API_KEY

# 3. Initialize knowledge base
python backend/knowledge_base.py init

# 4. Run Streamlit app
streamlit run frontend/streamlit_app.py
```

### Chat with the Agent
- Open http://localhost:8501 in your browser
- Ask banking questions: "What's my account balance?", "Where are your ATMs?", "What's my credit card bill due date?"
- Try non-banking questions to see domain validation in action

## Key Features

### 1. Domain-Aware Banking Agent
- Only answers banking-specific queries
- Gracefully refuses out-of-scope questions
- Provides context from knowledge base

### 2. Multi-Agent Architecture
- Isolated agent contexts with memory management
- Sub-agent delegation for scalability
- P3-Triage-Agent quality validation

### 3. RAG-Enhanced Knowledge Base
- Semantic search over banking FAQs
- Hybrid keyword + embeddings search
- Configurable relevance thresholds

### 4. Educational Comments
- Every function has clear purpose documentation
- Complex logic includes inline comments
- Configuration is self-documenting

### 5. Scalability Patterns
- Context trimming (keep last 8-10 prompts)
- Worker pool orchestration
- Configurable memory allocation (12-15% for history)
- MCP server integration for tool orchestration

## Configuration

### Environment Variables
See `.env.example` for full list. Key variables:
- `ANTHROPIC_API_KEY`: Claude API key (required)
- `AGENT_MODEL`: Model to use (default: claude-opus-4-8)
- `ENV`: development/production
- `RAG_TOP_K`: Number of FAQ results to retrieve

### Configuration Files
- `config/development.yaml`: Dev environment settings
- `config/production.yaml`: Production settings
- `config/mcp_server_config.json`: MCP tool registration

## Development Workflow

### Adding New Banking Query Types
1. Add FAQ entries to `data/banking_faq.json`
2. Update category in `src/constants.py`
3. Test with Streamlit app
4. Run triage agent to validate

### Testing
```bash
# Unit tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=backend --cov=frontend
```

### Code Quality
```bash
# Format code
black src/ backend/ frontend/

# Lint
flake8 src/ backend/ frontend/

# Type checking
mypy src/ backend/ frontend/
```

## Performance & Scaling

### Context Window Management
- Summary of first N prompts → 12-15% of corpus space
- Keep last 8-10 prompts in active context
- Automatic summarization for long conversations

### Load Testing
```bash
# Run K6 load test
k6 run monitoring/load_test.py --vus 10 --duration 60s

# View results in Grafana dashboard
```

### RAG Optimization
- Pre-computed embeddings cached in `data/rag_index.pkl`
- Configurable similarity thresholds
- Top-K result limiting

## Steps Implementation Map

| Step | Task | Status |
|------|------|--------|
| 1 | Problem Statement | ✓ Complete |
| 2 | AIDLC Planning | ✓ Complete |
| 3 | Project Structure & Config | In Progress |
| 4 | Sub-agents (Frontend/Backend) | Planned |
| 5 | P3-Triage-Agent | Planned |
| 6 | Isolation Context | Planned |
| 7 | Delegation Setup | Planned |
| 8 | Context Trimming | Planned |
| 9 | Configuration Reusability | Planned |
| 10 | Plugin System | Planned |
| 11 | RAG Engine | Planned |
| 12 | Code Review & Testing | Planned |
| 13 | MCP Server | Planned |
| 14 | Custom MCP Server | Planned |
| 15 | Load Testing Dashboard | Planned |
| 16 | Prompt Engineering POC | Planned |
| 17 | User Demonstration | Planned |

## Troubleshooting

### Common Issues

**Issue**: "ANTHROPIC_API_KEY not found"
**Solution**: Copy `.env.example` to `.env` and add your API key

**Issue**: Streamlit not starting
**Solution**: Check port 8501 is available, or set `STREAMLIT_PORT` in `.env`

**Issue**: RAG not returning relevant results
**Solution**: Lower `RAG_SIMILARITY_THRESHOLD` in `.env` or increase `RAG_TOP_K`

## References

- [Claude API Documentation](https://docs.anthropic.com)
- [Streamlit Documentation](https://docs.streamlit.io)
- [ChromaDB Documentation](https://docs.trychroma.com)
- [MCP Servers](https://mcpservers.org)

## Contributing
- Follow black/flake8 style guidelines
- Add tests for new features
- Update documentation
- Use clear commit messages

## License
Educational/Research Project
