# Banking Customer Support AI Agent

A beginner-friendly Python application that provides an AI-powered chatbot for banking customer support using Claude AI.

## 🎯 Features

The agent can help customers with:
- 📊 **Account Balance Inquiry** - Check account balances with customer ID
- 🏦 **Branch Timings** - Operating hours and locations
- 🏧 **ATM Locations** - Find nearby ATM branches
- 💳 **Credit Card Bills** - Billing cycles and due dates
- 💰 **Loan Products** - Information on all loan types with APR
- 📝 **Complaint Registration** - Register and track customer complaints

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or later
- Anthropic API key ([Get one free](https://console.anthropic.com))

### Installation

1. **Clone/Download the project**
   ```bash
   cd banking-support-ai
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your ANTHROPIC_API_KEY
   ```

4. **Run the agent**
   ```bash
   python banking_agent.py
   ```

## 💬 Usage Examples

Once the agent is running, try these queries:

```
You: What's my account balance?
Agent: I'd be happy to help! Could you please provide your customer ID?

You: My customer ID is C001
Agent: [Retrieves balance and provides information]

You: When are you open?
Agent: [Returns branch timings]

You: Where's the nearest ATM?
Agent: [Lists nearby ATM locations]

You: Tell me about your loan products
Agent: [Explains all loan types with rates and terms]

You: I want to file a complaint
Agent: [Helps register complaint and provides reference number]
```

## 📁 Project Structure

```
banking-agent/
├── banking_agent.py       # Main application
├── test_agent.py          # Testing utility
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
├── .env                   # (Create this) Your API key
├── CLAUDE.md              # Project documentation
├── README.md              # This file
└── .claude/
    ├── settings.json      # Claude Code configuration
    └── agents/
        ├── dev_agent.md   # Development agent guide
        └── triage_agent.md # Review agent guide
```

## 🧪 Testing

Run the test suite to verify everything works:

```bash
python test_agent.py
```

This will:
- ✅ Verify all required files are present
- ✅ Check environment configuration
- ✅ Test all 6 banking features
- ✅ Report success rate

## 🔧 Configuration

### System Prompt
Edit the `BANKING_SYSTEM_PROMPT` in `banking_agent.py` to:
- Customize the agent personality
- Add new banking information
- Change tone or guidelines
- Add compliance requirements

### Model Selection
Current: `claude-3-5-sonnet-20241022`

To change, edit this line in `banking_agent.py`:
```python
model="claude-3-5-sonnet-20241022"  # Change model here
```

Available models:
- `claude-opus-4-8` - Most capable
- `claude-sonnet-5` - Balanced (recommended for production)
- `claude-haiku-4-5-20251001` - Fastest/cheapest

## 🗄️ Data Structure

### Mock Customer Database
Currently uses in-memory storage for demo:
```python
CUSTOMER_DATABASE = {
    "C001": {"name": "John Smith", "balance": 5500.00, "account_type": "Savings"},
    "C002": {"name": "Sarah Johnson", "balance": 12300.00, "account_type": "Checking"},
    "C003": {"name": "Mike Davis", "balance": 45000.00, "account_type": "Investment"},
}
```

To add more customers, edit this dictionary directly.

## 🔐 Security Notes

⚠️ **IMPORTANT**: This is a development/demo application. For production:

1. **Never commit `.env` file** - Add to `.gitignore`
2. **Use database instead of mock data** - sqlite, postgresql, etc.
3. **Implement authentication** - User login/verification
4. **Encrypt sensitive data** - Customer info, transaction history
5. **Add rate limiting** - Prevent API abuse
6. **Log securely** - Don't log PII (personally identifiable info)
7. **Validate all input** - Prevent injection attacks

## 📊 Conversation History

The agent maintains conversation history for context:
- Allows multi-turn conversations
- Agent remembers previous messages
- Context window: Limited by API (grows over conversation)

For production with many users, consider:
- Limiting history size
- Storing conversations in database
- Implementing session management

## 🐛 Troubleshooting

### "ANTHROPIC_API_KEY not found"
```bash
cp .env.example .env
# Edit .env and add your API key
```

### "ModuleNotFoundError: No module named 'anthropic'"
```bash
pip install -r requirements.txt
```

### "Connection refused" / Timeout errors
- Check internet connection
- Verify API key is valid
- Check Anthropic service status
- Try reducing max_tokens if hitting limits

### Agent giving short/irrelevant responses
- Update system prompt with more detail
- Provide more context in your query
- Check max_tokens setting (currently 1024)

## 📈 Performance Tips

- **Faster responses**: Reduce max_tokens (currently 1024)
- **Better accuracy**: Use claude-opus-4-8
- **Lower cost**: Use claude-haiku-4-5-20251001
- **Longer conversations**: Implement conversation history cleanup

## 🚦 Agent Status

- ✅ Core functionality working
- ✅ All 6 banking features implemented
- ✅ System prompt configured
- ✅ Error handling basic
- ⏳ Production-ready features (Phase 2)
  - Database integration
  - User authentication
  - Web interface
  - Real API integration

## 📚 Learning Resources

### About Claude AI
- [Claude Documentation](https://docs.anthropic.com)
- [API Reference](https://docs.anthropic.com/reference)
- [Getting Started Guide](https://docs.anthropic.com/quickstart)

### Python
- [Python Official Docs](https://docs.python.org/3/)
- [Real Python Tutorials](https://realpython.com)

### Banking APIs (For Phase 2)
- [Open Banking APIs](https://www.openbanking.org.uk/)
- [Plaid Documentation](https://plaid.com/docs/)
- [Stripe Banking API](https://stripe.com/docs)

## 🤝 Contributing

This is a learning project. To enhance it:

1. **Feature Ideas**: Add to "Future Enhancements" in CLAUDE.md
2. **Bug Reports**: Test thoroughly and document issues
3. **Code Quality**: Follow PEP 8 style guide
4. **Testing**: Manually test new features
5. **Documentation**: Update CLAUDE.md for changes

## 📞 Support

For issues:
- Check CLAUDE.md for architecture details
- Review test_agent.py for working examples
- Check .claude/agents/ for development guidelines
- Read troubleshooting section above

## 📝 License

This is a beginner learning project. Feel free to use and modify for educational purposes.

## 🎓 Learning Outcomes

By working with this project, you'll learn:
- ✅ How to use Claude AI API
- ✅ Conversational app design
- ✅ System prompts and agent behavior
- ✅ Python best practices
- ✅ Application architecture
- ✅ Error handling patterns
- ✅ Environment configuration
- ✅ Testing patterns

## 📌 Next Steps

1. **Try the agent** - Run and have conversations
2. **Customize it** - Edit system prompt for your use case
3. **Add more customers** - Expand mock database
4. **Build Phase 2** - Add database and authentication
5. **Deploy it** - Web interface or messaging platform

---

**Happy Banking! 🏦✨**

Questions? Check [Claude Documentation](https://docs.anthropic.com) or CLAUDE.md in this project.
