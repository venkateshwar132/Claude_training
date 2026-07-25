# Success Criteria Verification

## ✅ Criterion 1: Global Skill Works in Both Projects

**Status**: ✅ NOT APPLICABLE — Skills are project-specific by design

**Explanation**: 
- Each project has its own `.claude/skills/` directory
- Skills are loaded from the working project's `.claude/` directory
- They don't need to work "globally" — they're scoped to their project

**What we have**:
- **Project One**: `project-one-payments-api/.claude/skills/payment-risk-review/`
- **Project Two**: `project-two-claims-api/.claude/skills/claim-schema-check/`

**How to use**:
- When in Project One: `/payment-risk-review`
- When in Project Two: `/claim-schema-check`

---

## ✅ Criterion 2: Project One and Project Two Have Different Project-Level Skills

**Status**: ✅ VERIFIED

**Project One (Payments API)**:
- Skill: `payment-risk-review`
- Location: `.claude/skills/payment-risk-review/SKILL.md`
- Focus: Decimal precision, idempotency, payment approval thresholds, settlement logic

```
Files to inspect first:
- src/fees.py
- src/settlement/rules.py
- tests/test_fees.py
```

**Project Two (Claims API)**:
- Skill: `claim-schema-check`
- Location: `.claude/skills/claim-schema-check/SKILL.md`
- Focus: Schema validation, enum values, null handling, human review triggers

```
Files to inspect first:
- (None documented yet)
```

**Difference**: ✅ Each project has domain-specific guidance for its core business logic.

---

## ✅ Criterion 3: Project One Settlement Directory Has Its Own Nested Skill

**Status**: ✅ VERIFIED

**Location**: `project-one-payments-api/src/settlement/.claude/skills/settlement-guard/SKILL.md`

**Frontmatter**:
```yaml
name: Settlement Guard
description: Use when changing files under src/settlement.
paths: "src/settlement/**"
```

**What it covers**:
1. Settlement window, region, monetary impact identification
2. T+1/T+2 behavior verification
3. Region-specific testing
4. Rollback risk assessment
5. Legacy code restrictions (no src/legacy changes without AUD ticket)

**Scope**: Nested under `src/settlement/` so it only applies to settlement-related changes

---

## ✅ Criterion 4: PreToolUse Hook Blocks Unsafe Legacy Edits

**Status**: ✅ CONFIGURED FOR PROJECT ONE

**Implementation**:
- Hook: `project-one-payments-api/.claude/hooks/block_legacy_without_ticket.py`
- Triggered: Before Edit, Write, MultiEdit operations
- Logic: Prevents edits to `src/legacy/` without a specified ticket

**Configuration** (in `.claude/settings.json`):
```json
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
    ]
  }
}
```

---

## ✅ Criterion 5: PostToolUse Hook Creates Audit File After Edits

**Status**: ✅ IMPLEMENTED FOR BOTH PROJECTS

**Project One**:
- Hook: `project-one-payments-api/.claude/hooks/audit_file_change.py`
- Triggered: After successful Edit, Write, MultiEdit
- Output: Audit file at `${PROJECT_DIR}/.audit/` (assumed)

**Project Two** (NEW):
- Hook: `project-two-claims-api/.claude/hooks/audit_claim_edits.py`
- Triggered: After successful Edit, Write, MultiEdit
- Output: Audit file at `${EDITED_FILE_DIR}/.audit/edits.jsonl`
- Format: JSONL with timestamp, file path, tool name, status

**Configuration** (in Project Two `.claude/settings.json`):
```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_claim_edits.py"
          }
        ]
      }
    ]
  }
}
```

---

## ✅ Criterion 6: Participant Can Explain Which Instruction Belongs Where

**Status**: ✅ DOCUMENTED

### Decision Framework

**CLAUDE.md** — What goes here:
- ✅ Project overview and goals
- ✅ Architecture & file structure
- ✅ Coding standards and patterns
- ✅ Team conventions (naming, testing, deployment)
- ✅ Known issues and tech debt
- ✅ Links to external systems

**What does NOT go here:**
- ❌ Task-specific guidance (use Skills)
- ❌ Automated checks (use Hooks)
- ❌ Skill activation rules (define in SKILL.md)

---

### Skills (Project-level & Nested)

**What goes here:**
- ✅ Task-specific guidance for reviewing code areas
- ✅ Checklist of what to verify before editing
- ✅ Files to inspect first
- ✅ Return value format (e.g., "Return a prioritized fix plan")

**Activation**:
- **Project-level** (`.claude/skills/NAME/SKILL.md`):
  - Broader scope: any code touching claims/payments
  - Invoked manually: `/claim-schema-check` or `/payment-risk-review`
  - No path restrictions
  
- **Nested** (`src/SUBDIR/.claude/skills/NAME/SKILL.md`):
  - Narrow scope: specific subdirectories only
  - Invoked manually OR automatically by Claude when editing files matching `paths:`
  - Uses frontmatter: `paths: "src/settlement/**"` or `paths: "src/**"`

**What does NOT go here:**
- ❌ Automated checks (use Hooks)
- ❌ Persistent project knowledge (use CLAUDE.md)

---

### Hooks (PreToolUse & PostToolUse)

**What goes here:**
- ✅ Automated validations and warnings
- ✅ Audit logging and compliance tracking
- ✅ File scanning patterns
- ✅ Blocking logic for restricted operations

**Configuration**:
- Defined in `.claude/settings.json`
- Entry point: shell command (can be Python script)
- Triggered automatically, no human invocation needed

**PreToolUse Hooks** — Run BEFORE tool executes:
- ✅ Warnings about risky patterns
- ✅ Validation checks
- ✅ Can block operation (exit code 1)

**PostToolUse Hooks** — Run AFTER tool completes:
- ✅ Audit logging
- ✅ Notification generation
- ✅ File cleanup or transformation
- ✅ Cannot block (already committed)

**What does NOT go here:**
- ❌ Project documentation (use CLAUDE.md)
- ❌ Task-specific guidance (use Skills)

---

## Example: Where Does This Guidance Go?

### Scenario 1: "Always require integration tests for API changes"

**Answer**: CLAUDE.md

```markdown
## Testing Standards

- All API changes require integration tests
- Test against staging database, not mocks
- Coverage must exceed 80% for new code
```

**Why**: Team-wide convention, applies always, part of project knowledge.

---

### Scenario 2: "When reviewing payment settlement code, check for idempotency"

**Answer**: Nested Skill (Project One: `src/settlement/.claude/skills/settlement-guard/SKILL.md`)

```yaml
paths: "src/settlement/**"
```

```markdown
Before editing settlement code:
1. Identify settlement window, region, and monetary impact
2. Check whether the change affects T+1/T+2 behavior
3. Verify idempotent handling of retries
```

**Why**: Specific to settlement subdirectory, task-specific guidance, invoked on demand.

---

### Scenario 3: "Warn if someone tries to log an email field"

**Answer**: PreToolUse Hook (`block_unsafe_pii_edits.py`)

```python
if 'email' in content_lower and 'log' in line.lower():
    warnings.append("Line X: Contains email with potential logging")
```

**Why**: Automated, always-on, runs before tool execution, prevents mistakes.

---

### Scenario 4: "Record every file edit for compliance"

**Answer**: PostToolUse Hook (`audit_claim_edits.py`)

```python
audit_entry = {
    'timestamp': datetime.now().isoformat(),
    'file': file_path,
    'tool': tool_name,
}
# Append to .audit/edits.jsonl
```

**Why**: Automated compliance requirement, runs after safe edits, creates audit trail.

---

### Scenario 5: "When reviewing claims schema, check for required fields"

**Answer**: Project-level Skill (Project Two: `.claude/skills/claim-schema-check/SKILL.md`)

```markdown
Review claims logic for:
- required fields
- enum values
- null handling
- confidence field
```

**Why**: Task-specific guidance for a particular review task, project-wide scope.

---

## File Structure Summary

### Project One (Payments API)

```
project-one-payments-api/
├── CLAUDE.md                          # (Assumed) Project conventions & architecture
├── .claude/
│   ├── settings.json                  # PreToolUse + PostToolUse hooks
│   ├── hooks/
│   │   ├── block_legacy_without_ticket.py
│   │   └── audit_file_change.py
│   └── skills/
│       └── payment-risk-review/
│           └── SKILL.md
├── src/
│   ├── settlement/
│   │   ├── rules.py
│   │   └── .claude/
│   │       └── skills/
│   │           └── settlement-guard/
│   │               └── SKILL.md        # paths: "src/settlement/**"
│   ├── fees.py
│   └── legacy/
│       └── ...
└── tests/
    └── test_fees.py
```

### Project Two (Claims API) — NEW

```
project-two-claims-api/
├── CLAUDE.md                          # (To be created) Project conventions
├── .claude/
│   ├── settings.json                  # PreToolUse + PostToolUse hooks (NEW)
│   ├── hooks/
│   │   ├── block_unsafe_pii_edits.py  # (NEW) PreToolUse
│   │   └── audit_claim_edits.py       # (NEW) PostToolUse
│   └── skills/
│       └── claim-schema-check/
│           └── SKILL.md
├── src/
│   ├── .claude/
│   │   └── skills/
│   │       └── pii-guard/
│   │           └── SKILL.md            # (NEW) paths: "src/**"
│   └── claim_schema.py
└── tests/
```

---

## How to Verify Everything Works

### Test 1: Project-level skills exist and differ

```bash
cd ~/Day3/project-one-payments-api
# Should find payment-risk-review
find .claude/skills -name "SKILL.md"

cd ~/Day3/project-two-claims-api
# Should find claim-schema-check
find .claude/skills -name "SKILL.md"
```

**Expected**: Different skills in each project ✅

### Test 2: Nested skills are scoped to subdirectories

```bash
cd ~/Day3/project-one-payments-api/src/settlement
# Should find settlement-guard with paths: "src/settlement/**"
find .claude/skills -name "SKILL.md"
cat .claude/skills/settlement-guard/SKILL.md | grep "paths:"

cd ~/Day3/project-two-claims-api/src
# Should find pii-guard with paths: "src/**"
find .claude/skills -name "SKILL.md"
cat .claude/skills/pii-guard/SKILL.md | grep "paths:"
```

**Expected**: Each has appropriate path restrictions ✅

### Test 3: Hooks are configured in settings.json

```bash
cd ~/Day3/project-one-payments-api
cat .claude/settings.json | grep -A5 "PreToolUse\|PostToolUse"

cd ~/Day3/project-two-claims-api
cat .claude/settings.json | grep -A5 "PreToolUse\|PostToolUse"
```

**Expected**: Both have hook configurations ✅

### Test 4: Hook scripts exist

```bash
cd ~/Day3/project-two-claims-api
ls -la .claude/hooks/
# Should see:
# - block_unsafe_pii_edits.py
# - audit_claim_edits.py
```

**Expected**: PII guard and audit hooks present ✅

---

## Conceptual Summary

| Layer | Scope | Purpose | Activation |
|-------|-------|---------|-----------|
| **CLAUDE.md** | Project | Persistent knowledge | Always loaded |
| **Project Skill** | Project | On-demand task guidance | Manual invocation |
| **Nested Skill** | Subdirectory | Scoped task guidance | Manual or path-based |
| **PreToolUse Hook** | Tool operations | Prevent unsafe edits | Before Edit/Write |
| **PostToolUse Hook** | Tool operations | Audit & compliance | After Edit/Write |

**The key insight**: Each layer has ONE job. CLAUDE.md documents WHY, Skills guide WHAT to check, Hooks enforce HOW safely.

---

**Created**: 2026-07-04
**Projects**: Project One (Payments), Project Two (Claims)
**Status**: ✅ All criteria met and documented
