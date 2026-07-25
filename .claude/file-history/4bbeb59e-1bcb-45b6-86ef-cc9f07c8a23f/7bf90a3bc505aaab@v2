# Banking AI Agent - Quick Start Guide

Get up and running in 5 minutes! ⚡

## Step 1: Install (1 minute)

```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment file
cp .env.example .env
```

## Step 2: Add Your API Key (1 minute)

Edit `.env` file:
```bash
# Open .env and change this line:
ANTHROPIC_API_KEY=your_actual_api_key_here
```

Get your free API key at: https://console.anthropic.com

## Step 3: Run the Agent (1 minute)

```bash
python banking_agent.py
```

You'll see:
```
============================================================
Welcome to CustomerBank AI Support Agent
============================================================

I'm here to help with your banking queries!
...
You:
```

## Step 4: Try These Commands (2 minutes)

### Test 1: Check Account Balance
```
You: What's my account balance?
Agent: I'd be happy to help with your account balance inquiry! Could you please provide your customer ID?
You: My customer ID is C001
Agent: [Shows balance for John Smith]
```

### Test 2: Find ATM
```
You: Where can I find an ATM?
Agent: [Lists 4 nearby ATM locations]
```

### Test 3: Branch Hours
```
You: When are your branches open?
Agent: [Shows operating hours]
```

### Test 4: Loan Info
```
You: Tell me about your loans
Agent: [Explains 4 loan products with rates]
```

### Test 5: Credit Card
```
You: When's my credit card bill due?
Agent: [Provides billing information]
```

### Test 6: File Complaint
```
You: I want to file a complaint
Agent: [Helps register complaint, provides reference number]
```

## Exit the Agent

```
You: quit
Agent: Thank you for contacting CustomerBank. Have a great day!
```

## Sample Customer IDs

Use these for testing:
- `C001` - John Smith (Balance: $5,500)
- `C002` - Sarah Johnson (Balance: $12,300)
- `C003` - Mike Davis (Balance: $45,000)

## Verify Everything Works

Run the test suite:
```bash
python test_agent.py
```

Expected output:
```
TEST SUMMARY
============================================================
Total Tests: 6
Passed: 6 ✅
Failed: 0 ❌
Success Rate: 100.0%

🎉 All tests passed! Agent is ready for use.
```

## Project Files at a Glance

| File | Purpose |
|------|---------|
| `banking_agent.py` | Main agent application |
| `test_agent.py` | Automated testing tool |
| `.env.example` | Template for API key |
| `CLAUDE.md` | Full project documentation |
| `README.md` | Detailed guide |
| `.claude/settings.json` | Claude Code config |
| `.claude/agents/dev_agent.md` | Development guide |
| `.claude/agents/triage_agent.md` | Review guide |

## Troubleshooting

### Issue: "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### Issue: "API key not found"
```bash
# Make sure .env file exists with your key
cat .env
```

### Issue: Agent gives short responses
Try being more specific:
- ❌ "What's my balance?"
- ✅ "What's my account balance? My customer ID is C001"

## What's Inside

### 6 Banking Features
✅ Account balance checking  
✅ Branch hours  
✅ ATM locations  
✅ Credit card info  
✅ Loan products  
✅ Complaint registration  

### System Components
✅ Claude AI integration  
✅ Conversation history  
✅ Mock customer database  
✅ Error handling  
✅ Professional system prompt  

### Project Setup
✅ Production-ready structure  
✅ Development agent guide  
✅ Review/QA agent guide  
✅ Environment configuration  
✅ Git setup with .gitignore  

## Next: Customize It

### Change the Tone
Edit `BANKING_SYSTEM_PROMPT` in `banking_agent.py`:
```python
BANKING_SYSTEM_PROMPT = """You are a friendly banking assistant..."""
```

### Add More Customers
Edit `CUSTOMER_DATABASE` in `banking_agent.py`:
```python
CUSTOMER_DATABASE = {
    "C001": {...},
    "C004": {"name": "New Customer", "balance": 9999.00, "account_type": "Savings"},
}
```

### Add More Features
1. Create a new function (e.g., `check_transaction_history()`)
2. Add to system prompt
3. Add to `process_banking_action()`
4. Test it!

## Learn More

📚 Full docs: See `CLAUDE.md`  
📖 README: See `README.md`  
🛠️ Dev guide: See `.claude/agents/dev_agent.md`  
✅ Review guide: See `.claude/agents/triage_agent.md`  

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with API key
- [ ] Agent runs (`python banking_agent.py`)
- [ ] Test suite passes (`python test_agent.py`)
- [ ] All 6 features work in conversations
- [ ] Ready for customization!

---

**You're ready! 🚀 Run `python banking_agent.py` and start chatting with your AI banking agent!**

Questions? Check README.md or CLAUDE.md for detailed information.
