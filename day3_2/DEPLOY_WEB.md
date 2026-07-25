# 🚀 Deploy Banking AI Agent Web Interface

## Quick Start (2 Minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Web App
```bash
streamlit run app.py
```

### Step 3: Open in Browser
```
🌐 http://localhost:8501
```

That's it! Your banking agent is now live on the web.

---

## 🔗 Access Links

**Local Machine:**
```
http://localhost:8501
```

**From Another Computer (on same network):**
```
http://<your-machine-ip>:8501
```

**Find your machine IP:**
```bash
# On Mac/Linux
ifconfig | grep "inet "

# On Windows
ipconfig

# Look for "192.168.x.x" or "10.x.x.x"
```

---

## 📖 Features of Web Interface

✅ **Chat Interface** - Clean, modern chat UI  
✅ **Message History** - Conversation saved in session  
✅ **Sample Customer IDs** - Reference in sidebar  
✅ **Clear Button** - Reset chat anytime  
✅ **Error Handling** - Helpful error messages  
✅ **Real-time Responses** - Thinking indicator  
✅ **Mobile Friendly** - Works on tablets/phones  

---

## 🎯 Try These Queries

1. **Check Balance**
   ```
   My customer ID is C001. What's my balance?
   ```

2. **Find ATM**
   ```
   Where's the nearest ATM?
   ```

3. **Branch Hours**
   ```
   When are your branches open?
   ```

4. **Loan Info**
   ```
   Tell me about your loan products
   ```

5. **File Complaint**
   ```
   I want to register a complaint
   ```

---

## 🔐 Environment Setup

Make sure `.env` file exists with your API key:

```bash
# Check if .env exists
ls -la .env

# If not, create it
cp .env.example .env

# Edit and add your ANTHROPIC_API_KEY
nano .env
```

Expected `.env` content:
```
ANTHROPIC_API_KEY=your_actual_key_here
```

---

## 🛠️ Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8501
lsof -ti:8501 | xargs kill -9

# Or use different port
streamlit run app.py --server.port=8502
```

### API Key Error
```bash
# Check if .env exists
cat .env

# Should have your ANTHROPIC_API_KEY
# If missing, add it and restart
```

### Module Not Found
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Or install individually
pip install streamlit anthropic python-dotenv
```

### Connection Timeout
- Check internet connection
- Verify API key is valid
- Try again in a few seconds
- Check Anthropic status page

---

## 📊 Deployment Options

### Option 1: Local Development (Current)
```bash
streamlit run app.py
```
- ✅ Simple to setup
- ✅ Full debugging
- ❌ Only accessible locally
- ❌ Must keep terminal open

### Option 2: Streamlit Cloud (Free)
```bash
# Push to GitHub, then deploy on streamlit.io
# Free tier, easy to use
```

### Option 3: Docker (Production)
```bash
# Creates portable container
docker build -t banking-ai .
docker run -p 8501:8501 banking-ai
```

### Option 4: Traditional Server
```bash
# Deploy on AWS, GCP, Azure, etc
# More complex but more control
```

---

## 📱 Mobile Access

The web interface works on mobile devices!

1. Find your machine IP:
   ```bash
   ifconfig | grep "inet "
   ```

2. On mobile, visit:
   ```
   http://<your-ip>:8501
   ```

3. Chat with the agent from your phone!

---

## 🔄 Keep Server Running

### Option 1: Screen (Linux/Mac)
```bash
screen -S banking-app
streamlit run app.py
# Press Ctrl+A then D to detach
# Later: screen -r banking-app
```

### Option 2: nohup (Linux/Mac)
```bash
nohup streamlit run app.py > app.log 2>&1 &
```

### Option 3: PM2 (Node-based)
```bash
pm2 start "streamlit run app.py" --name banking-app
pm2 save
pm2 startup
```

### Option 4: Systemd Service (Linux)
Create `/etc/systemd/system/banking-app.service`:
```
[Unit]
Description=Banking AI Agent
After=network.target

[Service]
Type=simple
User=your_user
WorkingDirectory=/home/labuser/day3_2
ExecStart=/usr/bin/python3 -m streamlit run app.py

[Install]
WantedBy=multi-user.target
```

Then:
```bash
sudo systemctl enable banking-app
sudo systemctl start banking-app
```

---

## 📊 Monitor Performance

### Check Memory Usage
```bash
# While running
ps aux | grep streamlit
```

### View Logs
```bash
# In terminal running streamlit
# Logs appear automatically
```

### Performance Metrics
- First load: ~2-3 seconds
- Response time: ~2-3 seconds average
- Memory usage: ~150-200 MB
- Works with multiple concurrent users

---

## 🔒 Security Notes

**For Local/Development:**
- ✅ Current setup is secure
- API key in `.env` (not in code)
- `.gitignore` protects secrets

**For Production:**
- Add authentication (login/password)
- Use HTTPS/SSL certificates
- Implement rate limiting
- Add user data encryption
- Monitor API usage
- Set up backup/recovery
- Regular security audits

---

## 📝 Customization

### Change Title/Logo
Edit `app.py` line 16:
```python
page_title="🏦 Your Bank Name",
page_icon="🏦",
```

### Change System Prompt
Edit `app.py` to import modified prompt:
```python
from banking_agent import BANKING_SYSTEM_PROMPT
# Or create custom prompt
```

### Change Port
```bash
streamlit run app.py --server.port=9000
```

### Dark/Light Mode
Users can toggle in Streamlit settings (top-right menu)

---

## 🎯 Next Steps

1. **Today**: Run locally
   ```bash
   streamlit run app.py
   ```

2. **Tomorrow**: Deploy to Streamlit Cloud
   ```bash
   # Free, easy hosting
   ```

3. **Later**: Production deployment
   ```bash
   # AWS/GCP/Azure with full setup
   ```

---

## 📞 Support

**Something not working?**

1. Check `.env` has your API key
2. Run `pip install -r requirements.txt` again
3. Check port 8501 is not in use
4. Restart the app
5. Check README.md Troubleshooting section

**Still stuck?**

- Read README.md
- Check CLAUDE.md Architecture
- Review test_agent.py for examples

---

## 🎉 Success!

Your banking AI agent is now running as a web interface!

✅ Open: **http://localhost:8501**  
✅ Start chatting with your agent  
✅ Share the link with local network users  

---

**Ready?**
```bash
streamlit run app.py
```

Your agent will be live in seconds! 🚀
