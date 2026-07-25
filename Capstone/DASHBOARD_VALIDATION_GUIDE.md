# 🎯 Dashboard Validation Guide & Testing Procedures

**Purpose:** Step-by-step guide to validate all system components through the dashboard  
**Audience:** QA Teams, Developers, Testers  
**Last Updated:** 2026-07-25  
**Estimated Validation Time:** 20-25 minutes

---

## **PART 1: PRE-DASHBOARD VALIDATION (5 MINUTES)**

### **Step 1A: Verify Prerequisites**

Before launching the dashboard, ensure all components are ready.

```bash
# Check 1: Python version
python3 --version
📋 Expected: Python 3.8+ (e.g., Python 3.10.12)

# Check 2: Virtual environment
which python3 | grep venv
📋 Expected: Points to .venv/bin/python3

# Check 3: Dependencies
pip list | grep streamlit
📋 Expected: streamlit (version 1.x.x)
```

**Validation Check:**
- [ ] Python 3.8+ installed
- [ ] Virtual environment active
- [ ] streamlit installed

---

### **Step 1B: Run Backend Tests**

```bash
# Command 1: Test alert generation
python3 -c "
from banking_agent import generate_sample_customers, generate_alerts

customers = generate_sample_customers()
print('🧪 BACKEND TEST RESULTS:')
print('=' * 50)

for customer in customers:
    alerts = generate_alerts(customer)
    summary = {
        'Urgent': sum(1 for a in alerts if a.category == 'Urgent'),
        'Warning': sum(1 for a in alerts if a.category == 'Warning'),
        'Info': sum(1 for a in alerts if a.category == 'Info')
    }
    print(f'{customer.name:20} | Total: {len(alerts):2} | Urgent: {summary[\"Urgent\"]} | Warning: {summary[\"Warning\"]} | Info: {summary[\"Info\"]}')
"

📋 Expected Output:
Raj Kumar             | Total:  6 | Urgent: 2 | Warning: 3 | Info: 1
Priya Singh          | Total:  2 | Urgent: 0 | Warning: 1 | Info: 1
Amit Patel           | Total:  6 | Urgent: 2 | Warning: 2 | Info: 2
```

**Validation Check:**
- [ ] All 3 customers load
- [ ] Total alerts: 14 (or 9-15 range acceptable)
- [ ] Urgent alerts ≥ 2
- [ ] No Python errors

---

### **Step 1C: Performance Baseline**

```bash
# Measure generation speed
python3 -c "
import time
from banking_agent import generate_sample_customers, generate_alerts

# Warm-up run
customers = generate_sample_customers()
for c in customers:
    generate_alerts(c)

# Timed runs
times = []
for run in range(5):
    start = time.perf_counter()
    customers = generate_sample_customers()
    for c in customers:
        generate_alerts(c)
    elapsed = time.perf_counter() - start
    times.append(elapsed * 1000)  # Convert to ms

avg_ms = sum(times) / len(times)
print(f'⏱️  Generation Time: {avg_ms:.2f}ms average')
print(f'   Target: < 500ms')
print(f'   Status: ✅ PASS' if avg_ms < 500 else '   Status: ❌ FAIL')
"

📋 Expected Output:
⏱️  Generation Time: 2.45ms average
   Target: < 500ms
   Status: ✅ PASS
```

**Validation Check:**
- [ ] Generation time < 500ms
- [ ] Consistent across runs
- [ ] No performance degradation

---

## **PART 2: DASHBOARD LAUNCH & INITIALIZATION (3 MINUTES)**

### **Step 2A: Start Dashboard**

```bash
# Option 1: Direct command
streamlit run app.py

# Option 2: Using skill
/launch-dashboard

📋 Expected Console Output:
  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  The server has started and is ready to receive connections...
```

**Validation Check:**
- [ ] No errors in console
- [ ] Port 8501 is accessible
- [ ] Dashboard URL shown
- [ ] Browser auto-opens (or manually open http://localhost:8501)

---

### **Step 2B: Initial Dashboard Load**

Once dashboard loads, validate initial state:

```
Visual Inspection Checklist:

Page Load
├─ [ ] Page loads completely (no spinning/loading)
├─ [ ] No Python errors in browser console (F12)
├─ [ ] No red error messages on page
└─ [ ] Page title shows "🏦 Smart Banking Notification AI Agent"

Header Section
├─ [ ] Logo/title visible at top
├─ [ ] Navigation appears (if any)
└─ [ ] Sidebar visible on left

Customer Selector (Sidebar)
├─ [ ] "👤 Select Customer" header visible
├─ [ ] Dropdown shows 3 customer options
│   ├─ Raj Kumar (CUST001)
│   ├─ Priya Singh (CUST002)
│   └─ Amit Patel (CUST003)
└─ [ ] Default customer selected (usually first)
```

**Performance Baseline:**
- [ ] Page load time: < 2 seconds (open DevTools → Network)
- [ ] No JavaScript errors (DevTools → Console)
- [ ] All elements render without overflow

---

## **PART 3: COMPONENT-BY-COMPONENT VALIDATION (12 MINUTES)**

### **Test 3.1: Customer Selector (1 minute)**

**Test Case 3.1.1: Dropdown Interaction**

```
Action: Click customer dropdown
Expected: Dropdown expands showing 3 customers

Verification Checklist:
├─ [ ] Dropdown opens smoothly
├─ [ ] All 3 customers visible
├─ [ ] Customer IDs shown (CUST001, CUST002, CUST003)
├─ [ ] Each customer name formatted consistently
└─ [ ] Dropdown closes on select
```

**Test Case 3.1.2: Customer Selection - Raj Kumar**

```
Action: Select "Raj Kumar (CUST001)"
Expected: Dashboard updates to show Raj's data

Verification Checklist:
├─ [ ] Customer changes in sidebar
├─ [ ] Metrics update immediately
├─ [ ] All sections refresh (no stale data)
└─ [ ] No loading delay (< 500ms)
```

---

### **Test 3.2: Alert Metrics (2 minutes)**

**Test for Raj Kumar (CUST001):**

When Raj is selected, the top metric boxes should show:

```
┌─────────────────────────────────────────────────┐
│ 🚨 Urgent     │ ⚠️ Warnings    │ ℹ️ Info       │
│ Alerts: 2     │ Alerts: 3      │ Alerts: 1     │
│ Action needed │                │               │
└─────────────────────────────────────────────────┘
```

**Validation Checklist:**
- [ ] Urgent count: **2** (Red background #ffebee)
- [ ] Warning count: **3** (Orange background #fff3e0)
- [ ] Info count: **3** (Blue background #e3f2fd)
- [ ] "Action needed" delta shows on Urgent
- [ ] Colors are distinct and visible

**Test Case 3.2.1: Switch to Priya Singh**

```
Action: Select "Priya Singh (CUST002)"
Expected: Metrics update

Verification Checklist:
├─ [ ] Urgent: 0 (no red)
├─ [ ] Warnings: 1 (orange)
├─ [ ] Info: 2 (blue)
└─ [ ] Update instant, no reload spinner
```

**Test Case 3.2.2: Switch to Amit Patel**

```
Action: Select "Amit Patel (CUST003)"
Expected: Multiple urgent alerts visible

Verification Checklist:
├─ [ ] Urgent: 2 (shows "Action needed")
├─ [ ] Warnings: 2
├─ [ ] Info: 2
└─ [ ] Critical low balance alert visible
```

**Validation Check:**
- [ ] Alert counts match expected values
- [ ] Counts change when switching customers
- [ ] Colors match severity levels
- [ ] Delta messages display correctly

---

### **Test 3.3: Account Information Section (2 minutes)**

**Raj Kumar Expected Values:**
```
┌──────────────────────────────────────────────┐
│ Metric           │ Expected      │ Actual    │
├──────────────────────────────────────────────┤
│ Account Balance  │ ₹25,000       │ ________  │
│ EMI Amount       │ ₹5,000        │ ________  │
│ Credit Used      │ 78%           │ ________  │
└──────────────────────────────────────────────┘
```

**Test Case 3.3.1: Account Balance**
```
Action: Look at "Account Balance" metric
Expected: ₹25,000

Verify:
├─ [ ] Value: ₹25,000
├─ [ ] Currency symbol (₹) present
├─ [ ] Thousands separator (,) correct
└─ [ ] Alignment: Right-aligned in box
```

**Test Case 3.3.2: EMI Amount**
```
Action: Look at "EMI Amount" metric
Expected: ₹5,000

Verify:
├─ [ ] Value: ₹5,000
├─ [ ] Reflects Raj's monthly_emi
└─ [ ] Matching Rule 2 (EMI reminder)
```

**Test Case 3.3.3: Credit Card Utilization**
```
Action: Look at "Credit Limit Used" metric
Expected: 78.0% (₹78,000 / ₹100,000)

Verify:
├─ [ ] Percentage: 78.0%
├─ [ ] Decimal places: One (.0)
└─ [ ] Calculation: credit_used / credit_limit * 100
```

**Validation Check:**
- [ ] All 3 metrics display
- [ ] Values match source data
- [ ] Formatting consistent (₹, %)
- [ ] No calculation errors

---

### **Test 3.4: Alert Cards Display (3 minutes)**

**Test Case 3.4.1: Urgent Alerts (Raj Kumar)**

```
Expected 2 Urgent Alerts (Red Cards):

Alert 1:
┌─────────────────────────────────────────┐
│ 🔴 Urgent                               │
│ 🚨 Critical low balance: ₹25,000.      │
│    Please ensure sufficient funds.     │
└─────────────────────────────────────────┘

Alert 2:
┌─────────────────────────────────────────┐
│ 🔴 Urgent                               │
│ 🚨 Very high credit card usage: 78.0%   │
└─────────────────────────────────────────┘
```

**Verification:**
- [ ] Both alerts visible on page
- [ ] Red background color (#ffebee in CSS)
- [ ] Red left border (4px solid #d32f2f)
- [ ] 🔴 emoji shows next to "Urgent"
- [ ] Message text fully visible and readable
- [ ] Alerts sorted to top (Urgent first)

---

**Test Case 3.4.2: Warning Alerts (Raj Kumar)**

```
Expected 3 Warning Alerts (Orange Cards):

Alert 3:
┌─────────────────────────────────────────┐
│ 🟠 Warning                              │
│ ⚠️ Low account balance: ₹25,000         │
└─────────────────────────────────────────┘

Alert 4:
┌─────────────────────────────────────────┐
│ 🟠 Warning                              │
│ ⏰ EMI due in 5 day(s). Amount: ₹5,000 │
└─────────────────────────────────────────┘

Alert 5:
┌─────────────────────────────────────────┐
│ 🟠 Warning                              │
│ ⚠️ Heads up: Balance may not cover EMI  │
│   Required: ₹7,500, Available: ₹25,000 │
└─────────────────────────────────────────┘
```

**Verification:**
- [ ] 3 orange warning cards visible
- [ ] Orange background (#fff3e0)
- [ ] Orange left border
- [ ] Appear after urgent alerts
- [ ] All messages visible
- [ ] Numbers formatted with ₹

---

**Test Case 3.4.3: Info Alerts (Raj Kumar)**

```
Expected 1 Info Alert (Blue Card):

Alert 6:
┌─────────────────────────────────────────┐
│ 🔵 Info                                 │
│ ℹ️ High spending detected: ₹6,700 in   │
│   recent transactions                   │
└─────────────────────────────────────────┘
```

**Verification:**
- [ ] 1 blue info card visible
- [ ] Blue background (#e3f2fd)
- [ ] Blue left border
- [ ] Appears after urgent & warning
- [ ] Message displays correctly

---

**Test Case 3.4.4: Alert Sorting Validation**

```
Action: Observe alert order on page
Expected: Urgent → Warning → Info (top to bottom)

Verification:
├─ [ ] Row 1-2: Urgent (red) - ℹ️ Critical low balance, High CC usage
├─ [ ] Row 3-5: Warning (orange) - ℹ️ Low balance, EMI due, EMI won't cover
├─ [ ] Row 6: Info (blue) - ℹ️ High spending
└─ [ ] No mixed ordering (e.g., Info before Warning)
```

**Validation Check:**
- [ ] All cards display (6 for Raj total)
- [ ] Colors match severity
- [ ] Sorted by priority (Urgent → Warning → Info)
- [ ] Content accurate and complete
- [ ] Emojis display correctly
- [ ] No truncation of text

---

### **Test 3.5: Important Dates Section (2 minutes)**

**Test Case 3.5.1: Date Display (Raj Kumar)**

```
Expected Metrics Row:

┌──────────────────────────────────────────────────────────────┐
│ Salary Due  │ EMI Due    │ CC Payment Due │ Today            │
│ 1st         │ 10th       │ 15th           │ 25-07-2026       │
│ +7 days     │ +5 days    │ +8 days        │ Thursday         │
└──────────────────────────────────────────────────────────────┘
```

**Verification Example (May Vary by Current Date):**

```
Salary Due:
├─ [ ] Day: 1st (day of month)
├─ [ ] Delta: X days (should be 1-30)
└─ [ ] Example: "Salary expected in 7 days"

EMI Due:
├─ [ ] Day: 10th
├─ [ ] Delta: X days
└─ [ ] Calculates correctly from today

CC Payment Due:
├─ [ ] Day: 15th
├─ [ ] Delta: X days
└─ [ ] Independent of other dates

Today:
├─ [ ] Format: DD-MM-YYYY
├─ [ ] Day of week shown
└─ [ ] Matches system date
```

**Test Case 3.5.2: Date Calculation Edge Cases**

Switch through different customers and verify:

```
Priya Singh (Salary: 5th, EMI: 20th, CC: 25th):
├─ [ ] Salary next event (earliest)
├─ [ ] CC payment comes last in month
└─ [ ] All dates valid

Amit Patel (Salary: 8th, EMI: 25th, CC: 20th):
├─ [ ] CC payment due before EMI
├─ [ ] Days calculation accurate
└─ [ ] No negative days shown
```

**Validation Check:**
- [ ] All 4 date metrics visible
- [ ] Days until calculated correctly
- [ ] Dates in correct format
- [ ] No negative days
- [ ] Day names accurate (Monday, Tuesday, etc.)

---

### **Test 3.6: Recent Transactions Table (2 minutes)**

**Test Case 3.6.1: Table Structure (Raj Kumar)**

```
Expected Table:

| Date       | Type   | Description | Amount   |
|------------|--------|-------------|----------|
| 2024-12-20 | Debit  | Restaurant  | ₹1,500   |
| 2024-12-19 | Debit  | Shopping    | ₹3,200   |
| 2024-12-18 | Credit | Salary      | ₹45,000  |
| 2024-12-17 | Debit  | Movie ...   | ₹2,000   |
```

**Verification:**
- [ ] Table header visible: Date, Type, Description, Amount
- [ ] 4 transactions shown for Raj
- [ ] Column alignment: Left (Date, Type, Description) | Right (Amount)
- [ ] Date format: YYYY-MM-DD
- [ ] Transaction types: Capitalize first letter (Debit/Credit)
- [ ] Descriptions render fully or truncated with "..."
- [ ] Amount currency: ₹ symbol present
- [ ] Amount formatting: Thousands separator (₹45,000)

---

**Test Case 3.6.2: Transaction Type Verification**

```
Check each transaction type:

Debit Transactions (money out):
├─ [ ] Type shows "Debit"
├─ [ ] Amount shown as outflow
├─ [ ] Associated with spending (Restaurant, Shopping, Movie)
└─ [ ] Example: Restaurant ₹1,500

Credit Transactions (money in):
├─ [ ] Type shows "Credit"
├─ [ ] Amount shown as inflow
├─ [ ] Associated with income (Salary)
└─ [ ] Example: Salary ₹45,000
```

**Validation Check:**
- [ ] All 4 transactions visible
- [ ] Column headers present
- [ ] Data formatted correctly
- [ ] Types (Debit/Credit) capitalized
- [ ] Amounts with currency symbol
- [ ] Dates in YYYY-MM-DD format
- [ ] No broken/truncated content

---

### **Test 3.7: Credit Card Utilization Section (2 minutes)**

**Test Case 3.7.1: Progress Bar Visualization (Raj Kumar)**

```
Expected Display:

┌─────────────────────────────────────────┐
│ Used: ₹78,000        Available: ₹22,000 │
│ [████████████████████░░░░░░░] 78.0%    │
│                              🔴         │
│                        Utilization     │
└─────────────────────────────────────────┘
```

**Verification:**
- [ ] Used amount: ₹78,000 (credit_card_used)
- [ ] Available amount: ₹22,000 (limit - used)
- [ ] Sum equals limit: ₹78,000 + ₹22,000 = ₹100,000
- [ ] Progress bar filled 78% (visual representation)
- [ ] Percentage shown: 78.0% (1 decimal)
- [ ] Color indicator: 🔴 (RED because > 75%)

---

**Test Case 3.7.2: Color Indicator Logic**

```
Test across different utilization scenarios:

Switch to Priya Singh (45% utilization):
├─ [ ] Progress bar shows 45% filled
├─ [ ] Color indicator: 🟢 (GREEN because < 75%)
└─ [ ] Percentage: 45.0%

Switch back to Raj Kumar (78% utilization):
├─ [ ] Progress bar shows 78% filled
├─ [ ] Color indicator: 🔴 (RED because > 75%)
└─ [ ] Percentage: 78.0%

(If available: Test customer > 85%):
├─ [ ] Progress bar maxes out at 100%
├─ [ ] Color indicator: 🔴 (RED)
└─ [ ] Percentage: >85%
```

**Color Logic Validation:**
```
Rule:
├─ 🟢 GREEN: < 75% utilization (safe)
├─ 🟠 ORANGE: 75-85% utilization (caution)
└─ 🔴 RED: > 85% utilization (danger)
```

**Validation Check:**
- [ ] Progress bar width matches percentage
- [ ] Color indicator matches utilization
- [ ] Percentages calculated correctly
- [ ] Updates when switching customers
- [ ] No visual glitches or overflow

---

### **Test 3.8: Footer & Last Updated (1 minute)**

**Test Case 3.8.1: Footer Information**

```
Expected at bottom (scroll down):

┌─────────────────────────────────────────┐
│ Last updated: 2026-07-25 12:34:56      │
│ Smart Banking Notification AI Agent    │
└─────────────────────────────────────────┘
```

**Verification:**
- [ ] Timestamp displays: YYYY-MM-DD HH:MM:SS
- [ ] Timestamp updates on refresh (seconds change)
- [ ] Text centered
- [ ] Gray color (readable but subdued)
- [ ] Footer at bottom of page

**Validation Check:**
- [ ] Timestamp format correct
- [ ] Timestamp updates on browser refresh
- [ ] Footer text visible

---

## **PART 4: CROSS-CUSTOMER VALIDATION (3 MINUTES)**

### **Test 4.1: Switch Through All Customers**

Run this test sequence to ensure consistent functionality:

**Step 1: Select Raj Kumar (CUST001) - HIGH RISK**
```
Expected Behavior:
├─ Dashboard loads Raj's data
├─ Alert count: 6-7 total
├─ Alerts types: Mix of Urgent, Warning, Info
├─ Account Balance: ₹25,000 (low)
├─ CC Utilization: 78% (high)
├─ EMI: ₹5,000
└─ Status: ✅ High-risk customer warning alerts

Checklist:
[ ] All sections update
[ ] No data from previous customer
[ ] Alerts sorted (Urgent first)
[ ] Dates recalculate
[ ] Transactions load
```

---

**Step 2: Select Priya Singh (CUST002) - MODERATE RISK**
```
Expected Behavior:
├─ Dashboard loads Priya's data
├─ Alert count: 2-3 total (fewer than Raj)
├─ Mostly warnings/info (no urgent)
├─ Account Balance: ₹75,000 (healthy)
├─ CC Utilization: 30% (safe)
├─ EMI: ₹8,000
└─ Status: ✅ Low-risk customer minimal alerts

Checklist:
[ ] Alerts decrease significantly
[ ] No urgent alerts expected
[ ] Balance shows as healthy
[ ] CC utilization green
[ ] Transitions smoothly
```

---

**Step 3: Select Amit Patel (CUST003) - CRITICAL RISK**
```
Expected Behavior:
├─ Dashboard loads Amit's data
├─ Alert count: 6+ total
├─ Multiple urgent alerts
├─ Account Balance: ₹12,000 (critical)
├─ CC Utilization: 90% (very high)
├─ EMI: ₹3,500
└─ Status: ✅ Critical-risk customer escalated alerts

Checklist:
[ ] Multiple urgent alerts visible
[ ] Red color dominant in cards
[ ] Critical low balance warning
[ ] EMI coverage warning
[ ] CC utilization red
```

---

**Step 4: Switch Back to Raj Kumar**
```
Purpose: Verify no data persistence errors

Checklist:
[ ] Original Raj data reloads
[ ] No data mixed from Amit/Priya
[ ] Exact same alerts as Step 1
[ ] No performance degradation
[ ] Page loads at same speed
```

**Validation Check:**
- [ ] All 3 customers switch seamlessly
- [ ] Each customer's data unique and correct
- [ ] No data leaking between customers
- [ ] No UI glitches during switches
- [ ] Dashboard responsive (< 500ms per switch)

---

## **PART 5: BROWSER COMPATIBILITY & PERFORMANCE (2 MINUTES)**

### **Test 5.1: Browser DevTools Inspection**

Open DevTools (F12) and validate:

**Console Tab:**
```
Checklist:
[ ] No JavaScript errors (red messages)
[ ] No warnings (yellow messages)
[ ] No 404 errors (failed resource loads)
[ ] Console clean when dashboard action performed
[ ] No repeated error messages
```

**Network Tab:**
```
Checklist:
[ ] Page load < 2 seconds
[ ] XHR requests < 1 second each
[ ] Bundle size < 500 KB
[ ] No failed requests (410+ status codes)
[ ] Resource sizes reasonable
```

**Performance Tab:**
```
Checklist:
[ ] First Contentful Paint: < 1s
[ ] Largest Contentful Paint: < 2s
[ ] Cumulative Layout Shift: < 0.1 (minimal jank)
[ ] No performance warnings
```

---

### **Test 5.2: Responsive Design**

```
Desktop (1920x1080):
[ ] All content visible
[ ] No horizontal scroll
[ ] Metrics boxes side by side
[ ] Cards full width with margin

Tablet (768x1024):
[ ] Layout adapts
[ ] Sidebar accessible
[ ] Card content readable
[ ] No tiny text

Mobile (375x667):
[ ] Single column layout (if applicable)
[ ] Touch targets adequate (>44px)
[ ] Sidebar stacked or toggleable
[ ] Content readable without zoom
```

---

## **PART 6: FINAL VALIDATION CHECKLIST**

Use this comprehensive checklist after all tests:

```markdown
# Final System Validation Checklist

## ✅ Pre-Dashboard
- [ ] Python 3.8+ verified
- [ ] Dependencies installed
- [ ] Backend tests: 9 alerts generated
- [ ] Performance: < 500ms generation

## ✅ Dashboard Launch
- [ ] Dashboard starts on localhost:8501
- [ ] No console errors
- [ ] Page loads < 2 seconds
- [ ] All elements visible

## ✅ Customer Selection
- [ ] Dropdown shows 3 customers
- [ ] Customers load without errors
- [ ] Data switches instantly
- [ ] No stale data retained

## ✅ Alert Metrics
- [ ] Urgent count accurate (Raj: 2, Priya: 0, Amit: 2)
- [ ] Warning count accurate (Raj: 3, Priya: 1, Amit: 2)
- [ ] Info count accurate (Raj: 1, Priya: 2, Amit: 2)
- [ ] Colors match severity

## ✅ Alert Cards
- [ ] 6+ cards display for each customer
- [ ] Red for Urgent alerts
- [ ] Orange for Warning alerts
- [ ] Blue for Info alerts
- [ ] Sorted by priority
- [ ] Text readable

## ✅ Account Information
- [ ] Account Balance displays
- [ ] EMI Amount displays
- [ ] CC Utilization shows percentage
- [ ] Values match source data

## ✅ Important Dates
- [ ] Salary due date shows
- [ ] EMI due date shows
- [ ] CC payment due date shows
- [ ] Today's date shows with day name
- [ ] Days until calculated correctly

## ✅ Recent Transactions
- [ ] Table format correct
- [ ] 4 transactions visible
- [ ] Date format: YYYY-MM-DD
- [ ] Debit/Credit labeled
- [ ] Amounts with ₹ symbol
- [ ] Thousands separator used

## ✅ CC Utilization
- [ ] Progress bar displayed
- [ ] Percentage calculated correctly
- [ ] Color indicator matches utilization
- [ ] Used/Available amounts shown

## ✅ Performance
- [ ] Page load: < 2 seconds
- [ ] Customer switch: < 500ms
- [ ] No console errors
- [ ] No memory leaks (DevTools)
- [ ] Smooth animations

## ✅ Cross-Customer Testing
- [ ] Raj Kumar: High risk (6+ alerts)
- [ ] Priya Singh: Low risk (2-3 alerts)
- [ ] Amit Patel: Critical risk (6+ urgent)
- [ ] Data doesn't mix between customers
- [ ] No performance degradation

## ✅ Browser Compatibility
- [ ] Works on Chrome (latest)
- [ ] Works on Firefox (latest)
- [ ] Works on Safari (if applicable)
- [ ] Responsive on mobile (if applicable)
- [ ] DevTools console clean

## ✅ Release Readiness

Overall Status: _______________

Issues Found:
- Critical: ___ (Blocks release)
- High: ___ (Major issues)
- Medium: ___ (Minor issues)
- Low: ___ (Polish)

Release Recommendation:
☐ APPROVED
☐ APPROVED WITH NOTES
☐ REJECTED - Needs fixes

Validated By: ________________
Date: ________________________
Time Taken: ____ minutes
```

---

## **TROUBLESHOOTING QUICK REFERENCE**

| Issue | Symptom | Solution |
|-------|---------|----------|
| **Dashboard won't start** | Streamlit error | Check Python version, reinstall requirements |
| **Wrong alert count** | Shows 5 instead of 6 | Verify sample data, run /test-alerts |
| **Metrics don't update** | Show prev customer data | Refresh browser (F5) |
| **Dates incorrect** | Shows negative days | Check system date, verify get_days_until_date() |
| **Credit card % wrong** | Shows 45% instead of 78% | Verify credit_card_used value in data |
| **Console errors** | Red errors in F12 | Check app.py syntax, reinstall streamlit |
| **Slow performance** | > 2 sec page load | Close other apps, check network, restart |
| **Transactions missing** | Table shows < 4 rows | Verify recent_transactions field populated |

---

**Validation Document Version:** 1.0  
**Last Updated:** 2026-07-25  
**Estimated Total Time:** 20-25 minutes  
**Status:** ✅ READY FOR QA TESTING

**Next Steps:**
1. Follow all 6 parts sequentially
2. Mark checkboxes as you validate
3. Document any issues found
4. Report results to development team
5. Repeat after each major change
