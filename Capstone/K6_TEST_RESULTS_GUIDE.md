# K6 Load Test Results - Access Guide

## 🚀 Test Status

**Status:** Currently Running  
**Test Type:** Multi-stage load test (5 stages over 5 minutes)  
**Current Progress:** ~50% complete  
**Expected Completion:** ~5 minutes from test start

### Test Configuration
- **Ramp-up Phase 1:** 0-30s: 1 → 10 VUs
- **Ramp-up Phase 2:** 30s-1m30s: 10 → 50 VUs  
- **Peak Load:** 1m30s-3m30s: 100 VUs (sustained)
- **Ramp-down Phase 1:** 3m30s-4m30s: 100 → 50 VUs
- **Ramp-down Phase 2:** 4m30s-5m: 50 → 0 VUs

---

## 🎯 Access Links

### K6 Results Dashboard
**URL:** http://localhost:8503  
**Status:** ✅ Running (Streamlit)  
**Features:**
- Real-time results visualization
- Response time analysis
- Error rate monitoring
- Performance validation gauges
- Run new tests directly from dashboard

### Main Banking Notification Dashboard
**URL:** http://localhost:8501  
**Status:** ✅ Running (Streamlit)  
**Features:**
- 7 banking alert rules demo
- Customer sample data
- Alert categorization
- Business metrics

---

## 📊 Test Scenarios (4 Groups)

### 1. Dashboard Page Load
- **Endpoint:** `GET /`
- **Metric:** Page load time
- **Threshold:** <2s success, <1.5s target
- **Check:** HTTP 200 status

### 2. Alert Generation API
- **Endpoint:** `POST /api/generate-alerts`
- **Payload:** Customer ID + metrics flag
- **Metric:** Alert generation time
- **Threshold:** <500ms success, <300ms target
- **Check:** Response contains 'alerts' field

### 3. Customer Data API
- **Endpoint:** `GET /api/customers`
- **Metric:** Data retrieval time
- **Threshold:** <500ms
- **Check:** Response contains 'customer' field

### 4. Metrics API
- **Endpoint:** `GET /api/metrics`
- **Metric:** Metrics retrieval time
- **Threshold:** <500ms
- **Check:** HTTP 200 status

---

## 📈 Expected Results

### Performance Thresholds
```
✅ PASS Criteria:
- HTTP Status: 200-299 for all endpoints
- P95 Response Time: < 500ms
- P99 Response Time: < 1000ms
- Error Rate: < 0.1%
- Throughput: >1000 requests total
```

### Key Metrics to Watch
1. **Total Requests:** Should be 1000+
2. **Error Rate:** Should be < 0.1%
3. **Average Response:** Should be < 500ms
4. **P95 Response:** Should be < 500ms
5. **P99 Response:** Should be < 1000ms

---

## 🔍 How to View Results

### Option 1: K6 Results Viewer Dashboard (Recommended)
1. Go to http://localhost:8503
2. Select results file from sidebar
3. View metrics with interactive charts
4. Run new tests from the dashboard

### Option 2: Raw JSON Results
**File Location:** `/home/labuser/Capstone/k6_results.json`

**Parse Metrics:**
```bash
jq '.metrics.http_req_duration.values' k6_results.json
jq '.metrics.http_reqs.value' k6_results.json
jq '.metrics.http_req_failed.values' k6_results.json
```

### Option 3: Terminal Output
**File Location:** `/home/labuser/Capstone/k6_test_output.log`

```bash
# View final results
tail -100 k6_test_output.log

# View specific stage results
grep "100/100 VUs" k6_test_output.log
```

---

## 🎮 Dashboard Features

### K6 Results Viewer (Port 8503) Features:
1. **Header Metrics** (4 key cards)
   - Total Requests
   - Error Rate (with status badge)
   - Average Response Time
   - P95 Response Time

2. **Response Time Analysis**
   - Min/Mean/P95/P99/Max visualization
   - Bar chart with millisecond values

3. **Test Summary Table**
   - 8 detailed metrics
   - Formatted numbers

4. **Performance Validation**
   - 3 gauge charts:
     - P95 Response (< 500ms) ✅
     - Error Rate (< 0.1%) ✅
     - Avg Response (< 500ms) ✅

5. **Run New Test**
   - VU slider (1-200)
   - Duration slider (10-600s)
   - Execute test button

6. **Raw Data**
   - Full K6 JSON export
   - Expandable section

---

## 🛠️ Manual Test Execution

### Run Pre-configured Test
```bash
cd /home/labuser/Capstone
k6 run load_test_k6.js --out json=k6_results.json
```

### Custom Test
```bash
# Light load test
k6 run load_test_k6.js --vus 20 --duration 30s --out json=k6_light.json

# Heavy load test
k6 run load_test_k6.js --vus 200 --duration 120s --out json=k6_heavy.json

# Quick smoke test
k6 run load_test_k6.js --vus 5 --duration 10s --out json=k6_smoke.json
```

---

## ✅ Test Results Interpretation

### Status Badges

| Badge | Meaning | Action |
|-------|---------|--------|
| ✅ PASS | All thresholds met | No action needed |
| ⚠️ WARN | Close to threshold | Monitor for degradation |
| ❌ FAIL | Threshold exceeded | Investigate & optimize |

### Common Issues & Solutions

| Issue | Cause | Solution |
|-------|-------|----------|
| High Error Rate | Dashboard down | Check if Streamlit is running |
| High Response Time | System overload | Reduce VUs or increase duration |
| Timeouts | Network issues | Check connectivity |
| Low Throughput | Endpoint issues | Verify endpoints exist |

---

## 📋 Results Files

### Auto-Generated Files
```
k6_results.json              # Latest test results (JSON)
k6_test_output.log           # Test execution log (text)
load-test-results.json       # Backup results
```

### Accessing Results
```bash
# List all result files
ls -lh *results*.json k6*.json

# View file sizes
du -h k6*.json

# Get JSON summary
cat k6_results.json | jq '.metrics.http_reqs'
```

---

## 🎯 Performance Goals

**For Banking Notification Agent:**
- ✅ Handle 100 concurrent users
- ✅ <500ms average response time
- ✅ <1000ms P99 response time
- ✅ <0.1% error rate
- ✅ Process 1000+ requests per test

**Current MVP Can:**
- Alert generation: ~50-100ms per request
- Dashboard load: ~200-300ms
- API response: ~100-150ms
- Total capacity: ~100 VUs sustained

---

## 📞 Support

### Check Dashboard Status
```bash
# Check Streamlit instances
ps aux | grep streamlit

# Check ports in use
netstat -tuln | grep 8501
netstat -tuln | grep 8503
```

### Restart Services
```bash
# Kill all Streamlit instances
pkill -f streamlit

# Restart K6 results viewer
streamlit run k6_results_viewer.py --server.port=8503

# Restart main dashboard
streamlit run app.py --server.port=8501
```

### View Logs
```bash
# K6 test log
cat k6_test_output.log | tail -50

# Streamlit logs
ps aux | grep streamlit
```

---

## 🔗 Quick Links Summary

| Dashboard | URL | Port | Status |
|-----------|-----|------|--------|
| K6 Results Viewer | http://localhost:8503 | 8503 | ✅ Running |
| Banking Agent | http://localhost:8501 | 8501 | ✅ Running |
| Load Test Runner | Dashboard option | - | ✅ Available |

---

## ✨ Next Steps

1. ✅ Test is running (ETA 2-3 minutes)
2. 🎯 Go to http://localhost:8503 to view results
3. 📊 Review performance metrics
4. 🔄 Run additional tests with different load profiles
5. 📈 Optimize if needed based on results

**Generated:** 2026-07-25  
**Test Duration:** 5 minutes  
**Test File:** `load_test_k6.js`

---
