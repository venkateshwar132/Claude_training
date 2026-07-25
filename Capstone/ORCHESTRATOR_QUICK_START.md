# Orchestrator Quick Start Guide

## **TL;DR - Run Everything**

```bash
cd /home/labuser/Capstone
python3 .claude/orchestrator.py
```

That's it! This runs all 3 agents and generates a complete report.

---

## **What Happens When You Run It**

```
1. ✅ Frontend-Agent starts
   • Builds dashboard UI
   • Runs performance tests
   • Checks accessibility
   • Returns: metrics, report

2. ✅ Backend-Agent starts  
   • Implements 7 alert rules
   • Processes test data
   • Validates data
   • Returns: alerts, metrics

3. ✅ P3-Triage-Agent starts
   • Reviews both agents' code
   • Runs 45 integration tests
   • Validates quality gates
   • Returns: approval + report
```

---

## **View the Results**

### **1. Command Line Output**
```bash
python3 .claude/orchestrator.py
# Shows execution progress and final status
```

### **2. Detailed JSON Report**
```bash
# Pretty-print the full report
python3 -c "import json; print(json.dumps(json.load(open('orchestration_report.json')), indent=2))"

# Or just check if it passed
grep "release_readiness" orchestration_report.json
```

### **3. Quick Summary**
```bash
# Check final status
grep "overall_status" orchestration_report.json

# Check quality gates
grep -A5 "quality_assessment" orchestration_report.json

# Check findings
grep -A20 "findings" orchestration_report.json
```

---

## **Understanding the Output**

### **Success Indicators**

```
✅ PASS - Agent completed successfully
✅ APPROVED FOR DEPLOYMENT - Triage agent approved release
✅ READY_FOR_DEPLOYMENT - All quality gates passed
✅ 0 critical issues - No blocking problems
✅ 0 high issues - No major issues
```

### **Warning Indicators**

```
⚠️  Medium/Low issues - Minor problems (non-blocking)
⏳ Timeout - Agent took too long (may need tuning)
❌ FAILED - Agent encountered error
```

---

## **Configuration Files** 

### **agent-config.json** - Configure agent behavior
```
.claude/agent-config.json
├─ Agent memory limits (512MB, 1GB, 2GB)
├─ CPU cores (1, 2, 4)
├─ Timeouts (5min, 10min, 30min)
├─ Access controls
└─ Quality gates
```

### **orchestrator.py** - The engine
```
.claude/orchestrator.py
├─ Initializes agents
├─ Executes sequentially
├─ Runs quality checks
└─ Generates reports
```

---

## **Common Tasks**

### **Check if Release is Ready**
```bash
python3 .claude/orchestrator.py | grep -i "ready"
```

### **Run Just One Agent** (manual)
```python
# Edit orchestrator.py, comment out other agents in start_orchestration()
# Or: from .claude.orchestrator import Agent, AgentContext, AgentType
```

### **Change Quality Gate Thresholds**
```bash
# Edit .claude/agent-config.json
# Update "quality_gates" section for each agent
# Example: Change "lighthouse_score" from 85 to 90
```

### **Increase Memory/CPU for an Agent**
```bash
# Edit .claude/agent-config.json
# Find the agent in "sub_agents" array
# Increase "memory_limit_mb" or "cpu_cores"
# Example: {"memory_limit_mb": 2048} instead of 1024
```

### **See What Each Agent Does**
```bash
# Frontend-Agent responsibilities
grep -A10 "\"id\": \"agent-001-frontend\"" .claude/agent-config.json | grep responsibilities

# Backend-Agent responsibilities  
grep -A10 "\"id\": \"agent-002-backend\"" .claude/agent-config.json | grep responsibilities

# P3-Triage responsibilities
grep -A10 "\"id\": \"agent-003-triage\"" .claude/agent-config.json | grep responsibilities
```

---

## **Agent Isolation Quick Ref**

### **Frontend-Agent (Agent-001)**
```
Type:    Worktree (isolated git workspace)
Memory:  512 MB max
CPU:     1 core max
Time:    5 minutes max
CAN:     Build dashboard UI, test frontend
CANNOT:  Access backend, database, APIs
```

### **Backend-Agent (Agent-002)**
```
Type:    Worktree (isolated git workspace)
Memory:  1 GB max
CPU:     2 cores max
Time:    10 minutes max
CAN:     Implement alert rules, test APIs
CANNOT:  Modify frontend, touch production DB
```

### **P3-Triage-Agent (Agent-003)**
```
Type:    Independent (read-only)
Memory:  2 GB max
CPU:     4 cores max
Time:    30 minutes max
CAN:     Review code, run tests, approve release
CANNOT:  Modify code, deploy, change configs
```

---

## **Quality Gates - What They Mean**

| Gate | Target | Why It Matters |
|------|--------|---|
| Lighthouse Score | >85 | Dashboard performance & best practices |
| Page Load | <2 sec | User experience (fast = more usage) |
| Bundle Size | <500KB | Download speed (matters for slow networks) |
| WCAG | AA+ | Accessibility (legal requirement) |
| Alert Gen Time | <500ms | Real-time performance |
| Integration Tests | 100% pass | Frontend-Backend works together |
| Critical Issues | 0 | No release blockers |
| High Issues | 0 | No major problems |

---

## **Troubleshooting**

### **Agent Timeout**
```
Problem: 🕐 Agent takes too long
Fix:     Increase timeout in agent-config.json
         OR optimize the agent code
         OR split work into smaller tasks
```

### **Memory Error**
```
Problem: Out of memory
Fix:     Increase memory in agent-config.json
         OR optimize agent code to use less
         OR reduce test data size
```

### **Quality Gate Fails**
```
Problem: Agent passes but quality gate fails
Fix:     1. Read orchestration_report.json findings
         2. Fix the issue in source code
         3. Run orchestrator again
         4. Verify it passes
```

### **Import Errors**
```
Problem: "ModuleNotFoundError"
Fix:     cd Capstone
         python3 -m venv venv
         source venv/bin/activate
         pip install -r requirements.txt
```

---

## **File Locations Quick Ref**

```
Main files:
- Orchestrator:    .claude/orchestrator.py
- Config:          .claude/agent-config.json
- Report:          orchestration_report.json

Documentation:
- Guide:           .claude/MULTI_AGENT_GUIDE.md
- This file:       ORCHESTRATOR_QUICK_START.md
- Full summary:    MULTI_AGENT_SYSTEM_SUMMARY.md

Source code:
- Alert engine:    banking_agent.py
- Dashboard:       app.py
- Config:          config.py
```

---

## **Next Steps After First Run**

1. ✅ **Review Report** - Check orchestration_report.json
2. ✅ **Read Findings** - P3-Triage provides recommendations
3. ✅ **Address Issues** - Fix any medium/low priority items
4. ✅ **Re-run Test** - python3 .claude/orchestrator.py
5. ✅ **Deploy** - When all gates pass ✅

---

## **Key Facts**

- **3 Agents:** Frontend (UI), Backend (Logic), Triage (QA)
- **Isolation:** Each agent in isolated context (prevents conflicts)
- **Sequential:** Runs one after another (not parallel in MVP)
- **Report:** JSON with detailed findings and recommendations
- **Time:** Usually < 1 second for current dataset
- **Portable:** Run from any directory with correct path

---

## **Quick Ref: Common Commands**

```bash
# Run orchestration
python3 .claude/orchestrator.py

# View report
cat orchestration_report.json | python3 -m json.tool

# Check if ready to deploy
grep "release_readiness" orchestration_report.json

# View quality assessment
jq '.quality_assessment' orchestration_report.json

# Count issues found
jq '.agent_results.triage.output.code_review_issues' orchestration_report.json

# See recommendations
jq '.agent_results.triage.output.recommendations' orchestration_report.json

# View test results
jq '.agent_results' orchestration_report.json | grep -i "status"
```

---

## **Visual: What Happens**

```
START
  ↓
┌──────────────────────────┐
│ 1️⃣  FRONTEND-AGENT      │
│ Builds Dashboard UI     │
│ Result: ✅ PASS        │
└──────────────────────────┘
  ↓
┌──────────────────────────┐
│ 2️⃣  BACKEND-AGENT      │
│ Implements Alert Rules │
│ Result: ✅ PASS        │
└──────────────────────────┘
  ↓
┌──────────────────────────┐
│ 3️⃣  P3-TRIAGE-AGENT     │
│ Reviews & Tests All    │
│ Result: ✅ APPROVED    │
└──────────────────────────┘
  ↓
┌──────────────────────────┐
│ 📊 GENERATE REPORT      │
│ All results + approval  │
└──────────────────────────┘
  ↓
✅ READY FOR DEPLOYMENT
```

---

**Last Updated:** 2026-07-25  
**Quick Start Guide - Version 1.0**
