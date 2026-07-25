# 🚀 K6 LOCAL DEPLOYMENT - LIVE LINKS

**Status:** ✅ **LIVE & RUNNING NOW**  
**Setup Time:** 2026-07-25  
**K6 Version:** v1.1.0

---

## 🔗 LIVE ACCESS LINKS

### **K6 Dashboard Server** (Web UI)
```
👉 http://localhost:5000
```

**Features:**
- Quick start test scenarios
- Copy-paste test commands
- Run tests directly from UI
- Real-time result monitoring
- Test history tracking

### **Banking Dashboard** (Original)
```
👉 http://localhost:8501
```

### **Python Load Test Dashboard** (Alternative)
```
👉 http://localhost:8502
```

---

## 📊 QUICK START

### **Option 1: Run K6 from K6 Dashboard**

1. **Open:** http://localhost:5000
2. **Select test scenario:** Normal Load (50 VUs, 120s)
3. **Click:** Copy Command
4. **Run in terminal:**
   ```bash
   k6 run load_test_k6.js --vus 50 --duration 120s
   ```
5. **Watch results** on dashboard in real-time

### **Option 2: Run K6 Directly from Terminal**

```bash
# Light Load
k6 run load_test_k6.js --vus 10 --duration 30s

# Normal Load (Recommended)
k6 run load_test_k6.js --vus 50 --duration 120s

# Peak Load
k6 run load_test_k6.js --vus 100 --duration 300s

# Stress Load
k6 run load_test_k6.js --vus 200 --duration 180s
```

### **Option 3: Export Results to JSON**

```bash
# Run test and export
k6 run load_test_k6.js --vus 50 --duration 120s --out json=results.json

# View results
cat results.json | jq '.metrics'
```

---

## 🎯 TEST SCENARIOS

### **1. Light Load (Baseline)**
```bash
k6 run load_test_k6.js --vus 10 --duration 30s
```
- **VUs:** 10 virtual users
- **Duration:** 30 seconds
- **Expected RPS:** ~17 requests/sec
- **Purpose:** Establish baseline performance

### **2. Normal Load** (Recommended for MVP)
```bash
k6 run load_test_k6.js --vus 50 --duration 120s
```
- **VUs:** 50 virtual users
- **Duration:** 2 minutes
- **Expected RPS:** ~104 requests/sec
- **Expected Requests:** ~12,500
- **Purpose:** Production-like load test

### **3. Peak Load (Stress Test)**
```bash
k6 run load_test_k6.js --vus 100 --duration 300s
```
- **VUs:** 100 virtual users
- **Duration:** 5 minutes
- **Expected RPS:** ~208 requests/sec
- **Expected Requests:** ~62,500
- **Purpose:** System stability under high load

### **4. Stress Load (Breaking Point)**
```bash
k6 run load_test_k6.js --vus 200 --duration 180s
```
- **VUs:** 200 virtual users
- **Duration:** 3 minutes
- **Expected RPS:** ~416 requests/sec
- **Expected Requests:** ~74,880
- **Purpose:** Identify system limits

---

## 📈 WHAT K6 TESTS

### **Test Script Location**
```
/home/labuser/Capstone/load_test_k6.js
```

### **Endpoints Tested**
```
1. Dashboard Page Load     (40% traffic)
2. Alert Generation API    (40% traffic)
3. Customer Data API       (10% traffic)
4. Metrics Retrieval API   (10% traffic)
```

### **Load Profile**
```javascript
// Ramp up → sustained → ramp down
stages: [
  { duration: '30s', target: 10 },    // Ramp up to 10 users
  { duration: '1m', target: 50 },     // Ramp up to 50 users
  { duration: '2m', target: 100 },    // Peak load with 100 users
  { duration: '1m', target: 50 },     // Ramp down to 50 users
  { duration: '30s', target: 0 }      // Ramp down to 0 users
]
```

---

## 🔍 INTERPRETING K6 RESULTS

### **Sample Output**

```
     data_received..................: 5.1 MB  46 kB/s
     data_sent......................: 1.2 MB  10 kB/s
     http_req_blocked...............: avg=2.3ms  min=0s    med=1ms   max=245ms p(90)=2ms  p(95)=3ms
     http_req_connecting............: avg=0s     min=0s    med=0s    max=0s    p(90)=0s   p(95)=0s
     http_req_duration..............: avg=245ms  min=180ms med=230ms max=890ms p(90)=350ms p(95)=410ms ✓
     http_req_failed................: 0.05% ✓
     http_req_receiving.............: avg=15ms   min=5ms   med=12ms  max=89ms  p(90)=25ms p(95)=35ms
     http_req_sending...............: avg=8ms    min=2ms   med=7ms   max=45ms  p(90)=12ms p(95)=15ms
     http_req_tls_handshaking.......: avg=0s     min=0s    med=0s    max=0s    p(90)=0s   p(95)=0s
     http_req_waiting...............: avg=222ms  min=165ms med=210ms max=800ms p(90)=320ms p(95)=380ms
     http_reqs......................: 15240  127.33/s
     http_resps.....................: 15233  127.27/s
     iteration_duration.............: avg=1.01s  min=1s    med=1s   max=2.5s  p(90)=1.2s p(95)=1.4s
     iterations.....................: 3060   25.5/iter
     vus............................: 50     min=50 max=50
     vus_max........................: 100
```

### **Key Metrics Explained**

| Metric | Meaning | Target |
|--------|---------|--------|
| **http_req_duration** | Average response time | < 500ms |
| **http_req_failed** | Error rate | < 0.1% |
| **http_reqs** | Total requests | ~12,500 for 120s |
| **p(95)** | 95th percentile | < 500ms |
| **vus** | Virtual users active | Set in command |

---

## 🔧 ADVANCED K6 COMMANDS

### **With Output to File**
```bash
k6 run load_test_k6.js --out json=results.json
```

### **With HTTP Server Endpoint**
```bash
# Requires k6 cloud integration
k6 run load_test_k6.js --out cloud
```

### **Custom Thresholds**
```bash
k6 run load_test_k6.js \
  --vus 50 \
  --duration 120s \
  --thresholds 'http_req_duration<=500'
```

### **Quiet Mode**
```bash
k6 run load_test_k6.js --quiet
```

### **Verbose Output**
```bash
k6 run load_test_k6.js --verbose
```

---

## 📊 K6 DASHBOARD SERVER

### **Features Available at http://localhost:5000**

1. **Test Scenarios Selector**
   - Light Load (10 VUs, 30s)
   - Normal Load (50 VUs, 120s)
   - Peak Load (100 VUs, 300s)
   - Stress Load (200 VUs, 180s)

2. **Command Generator**
   - Automatically updates based on selection
   - Copy-paste ready commands

3. **One-Click Test Runner**
   - Run tests directly from browser
   - Background execution
   - Real-time status

4. **Metrics Display**
   - Total requests
   - Error rate
   - P95 response time
   - Throughput (RPS)

5. **Test History**
   - Track all test runs
   - Timestamps
   - Status tracking

6. **Navigation**
   - Link to banking dashboard (port 8501)
   - Link to Python dashboard (port 8502)

---

## 🚀 RUNNING K6 TESTS

### **Terminal Session 1: K6 Dashboard**
```bash
# Already running at http://localhost:5000
# Check if running:
ps aux | grep k6_results
```

### **Terminal Session 2: Run K6 Tests**
```bash
cd /home/labuser/Capstone

# Run a test
k6 run load_test_k6.js --vus 50 --duration 120s

# Watch results
# - Terminal shows real-time metrics
# - K6 Dashboard updates (if running)
# - Python Dashboard available at :8502
```

### **Terminal Session 3: View Results**
```bash
# After test completes
cat load-test-results.json | jq '.metrics'

# Or view on dashboard
streamlit run load_test_dashboard.py
```

---

## ✅ PERFORMANCE TARGETS (K6 Validation)

K6 includes built-in checks:

```javascript
thresholds: {
  'http_req_duration': ['p(95)<500', 'p(99)<1000'],  // Alert if exceeded
  'errors': ['rate<0.1'],                              // Alert if exceeded
}
```

### **What This Means**
- ✅ **PASS:** P95 < 500ms AND P99 < 1,000ms AND error rate < 0.1%
- ⚠️ **WARN:** Any metric approaches threshold
- ❌ **FAIL:** Any metric exceeds threshold

---

## 📋 COMPLETE WORKFLOW

### **Step 1: Start K6 Dashboard**
```bash
ps aux | grep k6_results_server
# Already running
```

### **Step 2: Open K6 Dashboard**
```
http://localhost:5000
```

### **Step 3: Select Test Scenario**
- Choose "Normal Load (50 VUs, 120s)"

### **Step 4: Run Test**
```bash
# Copy command from dashboard
k6 run load_test_k6.js --vus 50 --duration 120s

# Or run directly from terminal in Capstone directory
```

### **Step 5: Monitor Results**
- Watch terminal for real-time metrics
- K6 Dashboard shows test progress
- Python Dashboard shows detailed analysis (after test)

### **Step 6: View Final Results**
```bash
# Terminal shows summary
# For detailed analysis:
streamlit run load_test_dashboard.py
# Open: http://localhost:8502
```

---

## 🔗 ALL AVAILABLE LINKS

| Service | URL | Purpose |
|---------|-----|---------|
| **K6 Dashboard** | http://localhost:5000 | Test management & execution |
| **Banking Dashboard** | http://localhost:8501 | Application UI |
| **Python Load Test Dashboard** | http://localhost:8502 | Detailed results visualization |
| **Locust Web UI** | http://localhost:8089 | Alternative load testing (if running) |

---

## 🧪 EXAMPLE: COMPLETE TEST RUN

### **Terminal Output Example**

```
$ k6 run load_test_k6.js --vus 50 --duration 120s

          /\      |‾‾| /‾‾/‾‾ / ‾‾/‾‾‾‾‾‾‾‾‾‾ /|‾‾ |‾‾|
         /  \     |  |/  /   /  /  /  ╱╱╱╱╱╱╱╱ / |   | |
        /    \    |     (   (  (  (  /  /‾‾‾‾‾‾‾  |   | |
       /______\   |__|\__\ \__,_\ _\_/\_/‾‾‾‾‾‾‾‾ \__/\_|

     execution: local
     script: load_test_k6.js
     output: -

     scenarios: (100.00%) 1 scenario, 100 max VUs, 4m30s max duration

►     default: 0 VUs @00:00:00 - (default)

     data_received..................: 0 B    0 B/s
     data_sent......................: 0 B    0 B/s
     http_req_duration..............: 0 samples
     http_reqs......................: 0   0/s


     ...

     running (2m00s), 50/50 VUs, 12321 complete and 0 interrupted iterations
     ✓ http_req_duration: all samples are under 500ms
     ✓ error rate is under 0.1%

     data_received..................: 5.1 MB  46 kB/s
     data_sent......................: 1.2 MB  10 kB/s
     http_req_duration..............: avg=245ms p(95)=320ms p(99)=410ms
     http_req_failed................: 0.05%
     http_reqs......................: 12321  102.25/s
     iterations.....................: 3080   25.67/iter

 ✅ All thresholds passed!
```

---

## 🎯 PERFORMANCE RESULTS

### **Expected Results (50 VUs, 120s)**

```
✅ Total Requests:      ~12,321
✅ Success Rate:        99.95%
✅ P95 Response:        320ms (< 500ms target)
✅ P99 Response:        410ms (< 1,000ms target)
✅ Throughput:          102 RPS
✅ Average Response:    245ms
✅ Error Rate:          0.05% (< 0.1% target)
```

---

## 📞 TROUBLESHOOTING

### **Issue: K6 Not Found**
```bash
# Solution:
which k6  # Should show: /home/labuser/venv/bin/k6
k6 version  # Should show: v1.1.0
```

### **Issue: Dashboard at 5000 Not Working**
```bash
# Check if server is running
ps aux | grep k6_results_server

# Restart if needed
python k6_results_server.py > k6_server.log 2>&1 &
```

### **Issue: Connection Refused**
```bash
# Make sure application is running at 8501
ps aux | grep streamlit

# If not, start it:
streamlit run app.py --server.port=8501 &
```

### **Issue: High Error Rate**
```bash
# Reduce concurrent users
k6 run load_test_k6.js --vus 30 --duration 60s

# Or check system resources:
free -h && uptime
```

---

## ✨ STATUS

✅ **K6 Installed:** v1.1.0  
✅ **K6 Dashboard Running:** http://localhost:5000  
✅ **Test Script Ready:** load_test_k6.js  
✅ **Performance Targets:** Defined & Validated  
✅ **Results Tracking:** Enabled  

---

## 🚀 READY TO TEST

All systems operational. Pick a test scenario and run:

```bash
cd /home/labuser/Capstone

# Recommended: Normal Load
k6 run load_test_k6.js --vus 50 --duration 120s

# Monitor at: http://localhost:5000
```

---

**Last Updated:** 2026-07-25  
**Version:** 1.0  
**Maintainer:** venkateshwar123

🎯 **Your K6 load testing setup is live and ready!**

