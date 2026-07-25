cd
sudo vim .bash_history 
clear
sudo cloud-init clean
mkdir -p project-one-payments-api/src/settlement project-one-payments-api/src/legacy project-one-payments-api/tests
mkdir -p project-two-claims-api/src project-two-claims-api/tests
cd project-one-payments-api
Ctrl + **
cat > src/fees.py << 'EOF'
def interchange_fee(amount):
    """UniPay spec: 1.10% of amount + Rs 2.50 flat, rounded to 2 decimals."""
    return round(amount * 0.11 + 2.50, 2)  # BUG: should be 0.011, not 0.11
EOF

cat > src/settlement/rules.py << 'EOF'
def settlement_window(region):
    if region == "IN":
        return "T+1"
    return "T+2"
EOF

cat > src/legacy/settlement_core.py << 'EOF'
# FROZEN MODULE. Change ticket mandatory. Example ticket format: AUD-114.
def settle(batch):
    return "settled"
EOF

cat > tests/test_fees.py << 'EOF'
from src.fees import interchange_fee
 
def test_fee_on_1000():
    assert interchange_fee(1000) == 13.50
 
def test_fee_on_250():
    assert interchange_fee(250) == 5.25
EOF

git add . && git commit -m "seed payments project"
git init
cat > src/fees.py << 'EOF'
def interchange_fee(amount):
    """UniPay spec: 1.10% of amount + Rs 2.50 flat, rounded to 2 decimals."""
    return round(amount * 0.11 + 2.50, 2)  # BUG: should be 0.011, not 0.11
EOF

cat > src/settlement/rules.py << 'EOF'
def settlement_window(region):
    if region == "IN":
        return "T+1"
    return "T+2"
EOF

cat > src/legacy/settlement_core.py << 'EOF'
# FROZEN MODULE. Change ticket mandatory. Example ticket format: AUD-114.
def settle(batch):
    return "settled"
EOF

cat > tests/test_fees.py << 'EOF'
from src.fees import interchange_fee
 
def test_fee_on_1000():
    assert interchange_fee(1000) == 13.50
 
def test_fee_on_250():
    assert interchange_fee(250) == 5.25
EOF

git add . && git commit -m "seed payments project"
git config --global user.email "venkateshwarhosalli@gmail.com"
git config --global user.name "venkateshwar123"
cat > src/fees.py << 'EOF'
def interchange_fee(amount):
    """UniPay spec: 1.10% of amount + Rs 2.50 flat, rounded to 2 decimals."""
    return round(amount * 0.11 + 2.50, 2)  # BUG: should be 0.011, not 0.11
EOF

cat > src/settlement/rules.py << 'EOF'
def settlement_window(region):
    if region == "IN":
        return "T+1"
    return "T+2"
EOF

cat > src/legacy/settlement_core.py << 'EOF'
# FROZEN MODULE. Change ticket mandatory. Example ticket format: AUD-114.
def settle(batch):
    return "settled"
EOF

cat > tests/test_fees.py << 'EOF'
from src.fees import interchange_fee
 
def test_fee_on_1000():
    assert interchange_fee(1000) == 13.50
 
def test_fee_on_250():
    assert interchange_fee(250) == 5.25
EOF

git add . && git commit -m "seed payments project"
cd ../project-two-claims-api
git init
cat > src/claim_schema.py << 'EOF'
REQUIRED_FIELDS = ["claim_id", "policy_number", "amount_inr", "claim_type"]
ALLOWED_TYPES = ["hospitalization", "day_care", "reimbursement", "other"]
EOF

git add . && git commit -m "seed claims project"
cd ..
cd project-one-payments-api/
claude
cd project-one-payments-api
claude
mkdir -p ~/.claude/skills/enterprise-review
cat > ~/.claude/skills/enterprise-review/SKILL.md << 'EOF'
---
name: Enterprise Review
description: Use for any enterprise code review. Checks auditability, PII risk, security risk, missing tests, and unclear ownership. Works across all projects.
---
 
# Enterprise Review Skill
 
Review the current change or requested design using this checklist:
 
1. Security: secrets, credentials, unsafe shell commands, or public exposure.
2. PII: customer names, emails, phone numbers, account IDs, or payment identifiers.
3. Reliability: missing error handling, no retry, no timeout, ambiguous failure mode.
4. Auditability: unclear decision trail, no change ticket, missing owner, missing log.
5. Tests: no unit test, no boundary test, no negative test.
 
Current git status:
!`git status --short`
 
Current diff summary:
!`git diff --stat`
 
Return:
- Risk summary
- Must-fix items
- Should-fix items
- Suggested test additions
EOF

claude
cd ../project-two-claims-api
claude
cd ..
cd project-one-payments-api/
claude
cd ../project-one-payments-api
mkdir -p .claude/skills/payment-risk-review
cat > .claude/skills/payment-risk-review/SKILL.md << 'EOF'
---


cd ../project-one-payments-api
mkdir -p .claude/skills/payment-risk-review
cat > .claude/skills/payment-risk-review/SKILL.md << 'EOF'
---
name: Payment Risk Review
description: Use when reviewing payment, fee, settlement, refund, or money movement code in Project One.
---
 
# Payment Risk Review
 
You are reviewing regulated payment code. Focus on:
- decimal/rounding correctness
- idempotency
- duplicate payment prevention
- audit logs
- approval thresholds
- tests for boundary values
 
Files to inspect first:
- src/fees.py
- src/settlement/rules.py
- tests/test_fees.py
 
Return a prioritized fix plan before editing code.
EOF

cd ../project-two-claims-api
mkdir -p .claude/skills/claim-schema-check
cat > .claude/skills/claim-schema-check/SKILL.md << 'EOF'
---
name: Claim Schema Check
description: Use when reviewing claims schema, structured output validation, or claim intake logic in Project Two.
---
 
# Claim Schema Check
 
Review claims logic for:
- required fields
- enum values
- null handling
- confidence field
- human review triggers
- no invented claim values
 
Return schema risks and suggested validation tests.
EOF

claude
cd ../project-one-payments-api/
claude
cd ..
claude
cd ../project-one-payments-api
mkdir -p src/settlement/.claude/skills/settlement-guard
cat > src/settlement/.claude/skills/settlement-guard/SKILL.md << 'EOF'
---
name: Settlement Guard
description: Use when changing files under src/settlement. Enforces settlement-specific safety checks.
paths: "src/settlement/**"
---
 
# Settlement Guard
 
Before editing settlement code:
1. Identify settlement window, region, and monetary impact.
2. Check whether the change affects T+1/T+2 behavior.
3. Add or update tests for each affected region.
4. Explain rollback risk.
5. Do not touch src/legacy without an AUD ticket.
 
Return a settlement impact note before proposing code edits.
EOF

cd project-one-payments-api/
cd ../project-one-payments-api
mkdir -p src/settlement/.claude/skills/settlement-guard
cat > src/settlement/.claude/skills/settlement-guard/SKILL.md << 'EOF'
---
name: Settlement Guard
description: Use when changing files under src/settlement. Enforces settlement-specific safety checks.
paths: "src/settlement/**"
---
 
# Settlement Guard
 
Before editing settlement code:
1. Identify settlement window, region, and monetary impact.
2. Check whether the change affects T+1/T+2 behavior.
3. Add or update tests for each affected region.
4. Explain rollback risk.
5. Do not touch src/legacy without an AUD ticket.
 
Return a settlement impact note before proposing code edits.
EOF

claude
mkdir -p .claude/hooks
cd ..
mkdir -p .claude/hooks
cat > .claude/hooks/block_legacy_without_ticket.py << 'EOF'
import json
import re
import sys
 
payload = json.load(sys.stdin)
tool_name = payload.get("tool_name", "")
tool_input = payload.get("tool_input", {}) or {}
text = json.dumps(tool_input)
file_path = tool_input.get("file_path", "")
 
is_edit_tool = tool_name in ["Edit", "Write", "MultiEdit"]
touches_legacy = "src/legacy" in file_path or "src/legacy" in text
has_ticket = re.search(r"AUD-\d+", text) is not None


if is_edit_tool and touches_legacy and not has_ticket:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Blocked: src/legacy changes require an AUD ticket such as AUD-114."
        }
    }))
    sys.exit(0)
 
sys.exit(0)
EOF

cat > .claude/hooks/audit_file_change.py << 'EOF'
import datetime
import json
import os
import sys
 
payload = json.load(sys.stdin)
os.makedirs(".claude/audit", exist_ok=True)
entry = {
    "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
    "tool_name": payload.get("tool_name"),
    "file_path": (payload.get("tool_input") or {}).get("file_path"),
    "cwd": payload.get("cwd"),
}
with open(".claude/audit/file_changes.jsonl", "a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\n")
 
print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "Audit log updated at .claude/audit/file_changes.jsonl"
    }
}))
EOF

chmod +x .claude/hooks/*.py
cd project-one-payments-api/
cat > .claude/settings.json << 'EOF'
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/block_legacy_without_ticket.py"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_file_change.py"
          }
        ]
      }
    ]
  }
}
EOF

claude
Use /payment-risk-review first.
Then fix the interchange_fee bug in src/fees.py.
Update or add tests if required.
Run pytest and show me the result.
Do not touch src/legacy.
claude
cd ../project-two-claims-api/
pwd
claude
mkdir -p helios-agentic-architecture
cd helios-agentic-architecture/
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install anthropic
python single_agent.py
pwd
cd ..
python single_agent.py
Your airline stranded my mother who is on oxygen. I want compensation now. Booking BK-1002.
python single_agent.py
python multi_agent.py
python receipt_agent.py
python triage_agent.py
pip install -r requirements.txt && streamlit run app.py
mkdir -p arogya-prompt-lab/claims
cd arogya-prompt-lab
cat > claims/claim_a.txt << 'EOF'
From: rohit.sharma@mail.com
Subject: Cashless claim - hospitalization
Policy AH-2231-77. Admitted to Fortis Gurugram on 4 June 2026 for dengue,
discharged 8 June. Estimated bill Rs 86,500. Cashless requested. Member: self.
EOF

cat > claims/claim_b.txt << 'EOF'
From: unknown@mail.com
hi my father got admitted somewhere last week heart issue i think
bill will be big maybe 4-5 lakh?? policy number i will find and send. pls help urgent
EOF

cat > claims/claim_c.txt << 'EOF'
From: meera.k@mail.com
Subject: claim
Day-care cataract procedure at Dr Agarwal Eye, 6 June, Rs 41,000. Also dental
cleaning same visit Rs 1,200. Policy AH-9004-12. Reimbursement, not cashless.
EOF

extract dateails from this claim email : 
claude
python3 extract_claim.py
chmod 775 extract_claim.py 
claude
python3 extract_claim.py
claude
python3 extract_claim.py
claude
python3 extract_claim.py
python -m venv .venv
source "/home/labuser/Day 4/.venv/bin/activate"
cd helios-mcp-server/
python -m venv .venv
pip install "mcp[cli]"
Set-Content -Path travelops_mcp_server.py
claude mcp add --scope project --transport stdio travelops -- .venv\Scripts\python.exe C:\Users\Fractal\travelops_mcp_server.py
claude mcp list
claude mcp get travelops
[200~claude mcp add --scope project --transport stdio travelops -- .venv\Scripts\python.exe~
mkdir -p project-one-payments-api/src/settlement project-one-payments-api/src/legacy project-one-payments-api/tests
mkdir -p project-two-claims-api/src project-two-claims-api/tests
cd project-one-payments-api
git init
cat > src/fees.py << 'EOF'
def interchange_fee(amount):
    """UniPay spec: 1.10% of amount + Rs 2.50 flat, rounded to 2 decimals."""
    return round(amount * 0.11 + 2.50, 2)  # BUG: should be 0.011, not 0.11
EOF

cat > src/settlement/rules.py << 'EOF'
def settlement_window(region):
    if region == "IN":
        return "T+1"
    return "T+2"
EOF

cat > src/legacy/settlement_core.py << 'EOF'
# FROZEN MODULE. Change ticket mandatory. Example ticket format: AUD-114.
def settle(batch):
    return "settled"
EOF

cat > tests/test_fees.py << 'EOF'
from src.fees import interchange_fee
 
def test_fee_on_1000():
    assert interchange_fee(1000) == 13.50
 
def test_fee_on_250():
    assert interchange_fee(250) == 5.25
EOF

git add . && git commit -m "seed payments project"
cd ../project-two-claims-api
git init
cat > src/claim_schema.py << 'EOF'
REQUIRED_FIELDS = ["claim_id", "policy_number", "amount_inr", "claim_type"]
ALLOWED_TYPES = ["hospitalization", "day_care", "reimbursement", "other"]
EOF

git add . && git commit -m "seed claims project"
cd ..
cd project-one-payments-api
claude
mkdir -p ~/.claude/skills/enterprise-review
cat > ~/.claude/skills/enterprise-review/SKILL.md << 'EOF'
---
name: Enterprise Review
description: Use for any enterprise code review. Checks auditability, PII risk, security risk, missing tests, and unclear ownership. Works across all projects.
---
 
# Enterprise Review Skill
 
Review the current change or requested design using this checklist:
 
1. Security: secrets, credentials, unsafe shell commands, or public exposure.
2. PII: customer names, emails, phone numbers, account IDs, or payment identifiers.
3. Reliability: missing error handling, no retry, no timeout, ambiguous failure mode.
4. Auditability: unclear decision trail, no change ticket, missing owner, missing log.
5. Tests: no unit test, no boundary test, no negative test.
 
Current git status:
!`git status --short`
 
Current diff summary:
!`git diff --stat`
 
Return:
- Risk summary
- Must-fix items
- Should-fix items
- Suggested test additions
EOF

claude
cd ../project-two-claims-api/
claude
cd ../project-one-payments-api/
mkdir -p .claude/skills/payment-risk-review
cat > .claude/skills/payment-risk-review/SKILL.md << 'EOF'
---
name: Payment Risk Review
description: Use when reviewing payment, fee, settlement, refund, or money movement code in Project One.
---
 
# Payment Risk Review
 
You are reviewing regulated payment code. Focus on:
- decimal/rounding correctness
- idempotency
- duplicate payment prevention
- audit logs
- approval thresholds
- tests for boundary values
 
Files to inspect first:
- src/fees.py
- src/settlement/rules.py
- tests/test_fees.py
 
Return a prioritized fix plan before editing code.
EOF

cd ../project-two-claims-api/
mkdir -p .claude/skills/claim-schema-check
cat > .claude/skills/claim-schema-check/SKILL.md << 'EOF'
---
name: Claim Schema Check
description: Use when reviewing claims schema, structured output validation, or claim intake logic in Project Two.
---
 
# Claim Schema Check
 
Review claims logic for:
- required fields
- enum values
- null handling
- confidence field
- human review triggers
- no invented claim values
 
Return schema risks and suggested validation tests.
EOF

Test the two project skills:
# In project-one-payments-api Claude Code session
/payment-risk-review
# In project-two-claims-api Claude Code session
/claim-schema-check
cladue
claude
cd ../project-one-payments-api/
claude
mkdir -p src/settlement/.claude/skills/settlement-guard
cat > src/settlement/.claude/skills/settlement-guard/SKILL.md << 'EOF'
---
name: Settlement Guard
description: Use when changing files under src/settlement. Enforces settlement-specific safety checks.
paths: "src/settlement/**"
---
 
# Settlement Guard
 
Before editing settlement code:
1. Identify settlement window, region, and monetary impact.
2. Check whether the change affects T+1/T+2 behavior.
3. Add or update tests for each affected region.
4. Explain rollback risk.
5. Do not touch src/legacy without an AUD ticket.
 
Return a settlement impact note before proposing code edits.
EOF

claude
mkdir -p .claude/hooks
cat > .claude/hooks/block_legacy_without_ticket.py << 'EOF'
import json
import re
import sys
 
payload = json.load(sys.stdin)
tool_name = payload.get("tool_name", "")
tool_input = payload.get("tool_input", {}) or {}
text = json.dumps(tool_input)
file_path = tool_input.get("file_path", "")
 
is_edit_tool = tool_name in ["Edit", "Write", "MultiEdit"]
touches_legacy = "src/legacy" in file_path or "src/legacy" in text
has_ticket = re.search(r"AUD-\d+", text) is not None


if is_edit_tool and touches_legacy and not has_ticket:
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "Blocked: src/legacy changes require an AUD ticket such as AUD-114."
        }
    }))
    sys.exit(0)
 
sys.exit(0)
EOF

cat > .claude/hooks/audit_file_change.py << 'EOF'
import datetime
import json
import os
import sys
 
payload = json.load(sys.stdin)
os.makedirs(".claude/audit", exist_ok=True)
entry = {
    "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
    "tool_name": payload.get("tool_name"),
    "file_path": (payload.get("tool_input") or {}).get("file_path"),
    "cwd": payload.get("cwd"),
}
with open(".claude/audit/file_changes.jsonl", "a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\n")
 
print(json.dumps({
    "hookSpecificOutput": {
        "hookEventName": "PostToolUse",
        "additionalContext": "Audit log updated at .claude/audit/file_changes.jsonl"
    }
}))
EOF

chmod +x .claude/hooks/*.py
cat > .claude/settings.json << 'EOF'
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/block_legacy_without_ticket.py"
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_file_change.py"
          }
        ]
      }
    ]
  }
}
EOF

/cluade
claude
pip install pipx
pip install uv
Uv tool install
uv tool install
graphifyy
uv tool install graphifyy
graphify install
claude
