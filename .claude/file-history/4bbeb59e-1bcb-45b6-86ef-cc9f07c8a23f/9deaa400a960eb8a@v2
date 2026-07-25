# Banking Customer Support AI Agent

## Project Overview

A beginner-friendly Python application that provides an AI-powered banking customer support chatbot using Claude AI. The agent helps customers with common banking queries including account inquiries, branch information, ATM locations, billing details, loan products, and complaint registration.

**Project Live Date**: 2026-07-04  
**Status**: Development  
**Primary Contributors**: Development Team

## Project Goals

1. ✅ Create a simple, conversational banking support chatbot
2. ✅ Integrate Claude AI API for intelligent responses
3. ✅ Provide quick answers to common banking queries
4. ✅ Build a foundation for future scaling and integration
5. ✅ Maintain beginner-friendly code structure

## Architecture

### Core Components

- **banking_agent.py**: Main application with Claude integration
  - System prompt with banking knowledge base
  - Conversation history management
  - Mock customer database for demo purposes
  - Banking action handlers (balance check, timings, ATM locations, etc.)

- **requirements.txt**: Python dependencies (Anthropic SDK, python-dotenv)

- **.env.example**: Environment configuration template

### Data Storage

Currently uses in-memory mock database:
```python
CUSTOMER_DATABASE = {
    "C001": {"name": "John Smith", "balance": 5500.00, "account_type": "Savings"},
    "C002": {"name": "Sarah Johnson", "balance": 12300.00, "account_type": "Checking"},
    "C003": {"name": "Mike Davis", "balance": 45000.00, "account_type": "Investment"},
}
```

## Supported Banking Features

1. **Account Balance Inquiry** - Check balance with customer ID
2. **Branch Timings** - Operating hours information
3. **ATM Location** - Find nearby ATM branches
4. **Credit Card Bills** - Billing cycle and due date info
5. **Loan Products** - Information on all loan types
6. **Complaint Registration** - Register and track complaints

## System Prompt

The agent uses a comprehensive banking system prompt that:
- Defines the agent as a CustomerBank support representative
- Provides banking information database (operating hours, loan products, etc.)
- Sets guidelines for professional, empathetic interactions
- Includes escalation paths for complex issues
- Specifies fallback behavior for unknown queries

## Setup Instructions

### Prerequisites
- Python 3.8+
- Anthropic API key

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment:
```bash
cp .env.example .env
# Add your ANTHROPIC_API_KEY to .env
```

3. Run the agent:
```bash
python banking_agent.py
```

## Usage Examples

**Customer**: "What's my account balance?"  
**Agent**: (Asks for customer ID, retrieves from mock database, provides balance)

**Customer**: "When are you open?"  
**Agent**: (Returns branch timings)

**Customer**: "Where's the nearest ATM?"  
**Agent**: (Provides ATM locations)

**Customer**: "Tell me about loan products"  
**Agent**: (Explains all available loan types with APR and terms)

**Customer**: "I want to file a complaint"  
**Agent**: (Registers complaint, provides reference number)

## Configuration

### Model Configuration
- Current Model: claude-3-5-sonnet-20241022
- Max Tokens: 1024
- Temperature: Default (0.7)

### Modify System Prompt
Edit `BANKING_SYSTEM_PROMPT` in `banking_agent.py` to:
- Add new banking products
- Change guidelines or tone
- Add new compliance requirements
- Customize for your bank brand

## Development Workflow

### Code Style
- Follow PEP 8 standards
- Use descriptive function names
- Add docstrings for functions
- Keep functions focused and simple

### Adding New Features

1. **New Banking Action**: Add function to `banking_agent.py`
2. **Update System Prompt**: Add info to `BANKING_SYSTEM_PROMPT`
3. **Register Handler**: Add case to `process_banking_action()`
4. **Test Manually**: Run agent and test new feature

## Future Enhancements

### Phase 2 (Medium Priority)
- [ ] Database integration (SQLite/PostgreSQL)
- [ ] User authentication
- [ ] Transaction history
- [ ] Payment processing
- [ ] Multi-language support

### Phase 3 (Long Term)
- [ ] Web/Mobile interface
- [ ] Integration with real banking APIs
- [ ] Advanced NLP for better intent recognition
- [ ] Analytics dashboard
- [ ] Real agent handoff system

## Testing

### Manual Testing Checklist
- [ ] Test account balance inquiry with valid/invalid IDs
- [ ] Verify branch timings are displayed correctly
- [ ] Check ATM locations are helpful
- [ ] Test loan product information accuracy
- [ ] Verify complaint registration generates unique IDs
- [ ] Test conversation continuity across multiple messages
- [ ] Check error handling for API failures

### Future: Unit Tests
Add tests in `tests/` directory once project is more complex.

## Troubleshooting

### Common Issues

**"ANTHROPIC_API_KEY not found"**
- Copy `.env.example` to `.env`
- Add your API key to `.env`
- Ensure `.env` is in the project root

**"ModuleNotFoundError: No module named 'anthropic'"**
- Run `pip install -r requirements.txt`
- Verify Python version is 3.8+

**"API Rate Limit"**
- Wait a few seconds between requests
- Check Anthropic console for usage limits

## Performance Considerations

- Conversation history grows with each message (RAM usage concern)
- API calls are synchronous (consider asyncio for scaling)
- Mock database is in-memory (replace with persistent DB for production)

## Security Notes

- Never commit `.env` file with real API keys
- Mock customer database has hardcoded data (use secure auth in production)
- Validate customer identity before sharing account info
- Implement proper encryption for sensitive data

## Monitoring & Logging

Current: Console output only

Future enhancements:
- [ ] Log conversation history to file
- [ ] Add error logging
- [ ] Track user queries for improvement
- [ ] Monitor API performance

## Support & Escalation

For issues beyond the agent's scope:
- Provide support phone: 1-800-BANK-123
- Escalate to human agent
- Generate reference numbers for tracking

## Team

- **Development**: AI Assistant + User
- **Review**: Claude AI Triage Agent
- **Status**: Active Development

## Important Notes

- This is a development/demo application
- Replace mock database with real banking system
- Implement proper security/compliance measures before production
- Add authentication before handling real customer data
- Review Anthropic terms for production use
