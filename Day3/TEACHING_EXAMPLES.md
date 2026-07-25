# Teaching Examples: Where Does This Instruction Go?

This guide helps you decide whether guidance belongs in CLAUDE.md, a Skill, or a Hook.

---

## The Three Layers

```
┌─────────────────────────────────────────────┐
│  Layer 1: CLAUDE.md                         │
│  (Persistent project knowledge)             │
│  Always loaded. Rarely changes.             │
└─────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────┐
│  Layer 2: Skills                            │
│  (Task-specific guidance)                   │
│  On-demand or auto-triggered.               │
│  Project-level or nested by path.           │
└─────────────────────────────────────────────┘
                      ↓
┌─────────────────────────────────────────────┐
│  Layer 3: Hooks                             │
│  (Automated enforcement)                    │
│  Always-on. Runs before/after tools.        │
└─────────────────────────────────────────────┘
```

---

## Example 1: Team Convention

**Statement**: "We use Snake_Case for Python variable names. CamelCase is for class names only."

**Where?** → **CLAUDE.md**

```markdown
## Code Style

### Naming Conventions

- **Variables & functions**: `snake_case`
  - Example: `process_claim()`, `claim_data`
- **Classes**: `PascalCase`
  - Example: `ClaimProcessor`, `PaymentHandler`
- **Constants**: `UPPER_SNAKE_CASE`
  - Example: `MAX_CLAIM_AMOUNT`, `DEFAULT_TIMEOUT`
```

**Why CLAUDE.md?**
- Applies to all code, all the time
- Team convention, not task-specific
- Doesn't require automation (developer judgment)
- Referenced frequently in code reviews

**What should NOT be here:**
- ❌ "Check variable names match this style" — that's not a convention, that's a checklist (belongs in skill or hook)
- ❌ "Automatically rename variables" — that's automation (belongs in a hook)

---

## Example 2: Review Checklist

**Statement**: "When you're reviewing claim processing code, verify that claim amounts are validated against MIN/MAX bounds before processing."

**Where?** → **Skill** (e.g., `claim-schema-check`)

```yaml
---
name: Claim Schema Check
description: Use when reviewing claims schema
---

# Claim Schema Check Checklist

Before approving claim processing changes:
1. Verify MIN/MAX bounds are enforced on amounts
2. Check that required fields block processing
3. Ensure null values are handled explicitly
4. Review confidence field logic for human escalation
```

**Why a Skill?**
- Specific to a task (schema review)
- Not a team convention (only applies to schema changes)
- Can't be fully automated (requires judgment)
- On-demand: you ask for guidance when doing schema reviews

**What should NOT be here:**
- ❌ "All code should validate amounts" — that's a convention (belongs in CLAUDE.md)
- ❌ "Automatically reject amounts > MAX" — that's code (belongs in production, not guidance)

---

## Example 3: Automated Warning

**Statement**: "When a developer is about to save a file edit that contains the word 'email', warn them that it might be logging PII."

**Where?** → **Hook** (PreToolUse, before Edit/Write)

```python
# block_unsafe_pii_edits.py (PreToolUse hook)
def check_for_unsafe_pii_patterns(file_path, new_content):
    warnings = []
    
    if 'email' in new_content.lower():
        lines = new_content.split('\n')
        for i, line in enumerate(lines, 1):
            if 'email' in line.lower():
                if any(kw in line.lower() for kw in ['log', 'print']):
                    warnings.append(f"Line {i}: 'email' + logging detected")
    
    return warnings
```

**Why a Hook?**
- Automated, always-on
- Runs at tool-execution time (before file is saved)
- Prevents human mistakes
- Doesn't require manual invocation

**What should NOT be here:**
- ❌ "Never log emails" — that's a convention (belongs in CLAUDE.md)
- ❌ "When reviewing code, check for email logging" — that's a checklist (belongs in a skill)

---

## Example 4: Audit Logging

**Statement**: "For compliance, every file edit must be recorded with timestamp, filename, and editor identity."

**Where?** → **Hook** (PostToolUse, after Edit/Write)

```python
# audit_claim_edits.py (PostToolUse hook)
def main():
    file_path = os.environ.get('CLAUDE_HOOK_FILE_PATH')
    tool_name = os.environ.get('CLAUDE_HOOK_TOOL')
    
    audit_entry = {
        'timestamp': datetime.now().isoformat(),
        'file': file_path,
        'tool': tool_name,
        'editor': 'claude-code',  # Could track user identity
    }
    
    # Write to .audit/edits.jsonl
```

**Why a Hook?**
- Needs to run after every edit (automated)
- Can't be forgotten (unlike manual logging)
- Creates compliance trail automatically
- Runs after tool completes, so data is available

**What should NOT be here:**
- ❌ "All changes must be auditable" — that's a requirement (belongs in CLAUDE.md)
- ❌ "When reviewing, check for audit logging" — that's a review checklist (belongs in a skill)

---

## Example 5: Directory-Specific Rules

**Statement**: "Settlement code is high-risk. Before editing anything under src/settlement/, verify settlement windows and T+1/T+2 behavior."

**Where?** → **Nested Skill** (under `src/settlement/.claude/skills/`)

```yaml
---
name: Settlement Guard
description: Use when changing files under src/settlement
paths: "src/settlement/**"
---

# Settlement Guide

Before editing settlement code:
1. Identify settlement window, region, and monetary impact
2. Check whether the change affects T+1/T+2 behavior
3. Add or update tests for each affected region
4. Explain rollback risk
```

**Why a Nested Skill?**
- Specific to one subdirectory, not whole project
- Task-specific (settlement review), not a general convention
- Scoped with `paths:` so it only applies to src/settlement/**
- Can't be fully automated (judgment required)

**What should NOT be here:**
- ❌ "Settlement code is high-risk" — that's project knowledge (belongs in CLAUDE.md)
- ❌ "Automatically validate settlement windows" — that's code (belongs in production)

---

## Example 6: Restricted File Access

**Statement**: "Legacy code in src/legacy/ is deprecated. Edits must include an AUD ticket number for auditing."

**Where?** → **Hook** (PreToolUse, with blocking logic)

```python
# block_legacy_without_ticket.py (PreToolUse hook)
def main():
    file_path = os.environ.get('CLAUDE_HOOK_FILE_PATH')
    
    if 'src/legacy' in file_path:
        # Check for ticket number in context
        ticket = os.environ.get('CLAUDE_TICKET_REF')
        if not ticket:
            print("❌ Error: Cannot edit src/legacy/ without AUD ticket")
            sys.exit(1)  # Block the edit
```

**Why a Hook?**
- Can enforce restrictions automatically (block with exit code 1)
- Applies to all legacy edits, can't be bypassed
- Runs at tool-execution time
- Prevents mistakes before committing

**What should NOT be here:**
- ❌ "Legacy code should be migrated" — that's a tech-debt item (belongs in CLAUDE.md)
- ❌ "When reviewing legacy code, require an AUD ticket" — that's a review rule (belongs in a skill)

---

## Example 7: Project-Wide Baseline

**Statement**: "This project uses PostgreSQL 14 for claims storage. Migrations must support backward compatibility for N-1 version."

**Where?** → **CLAUDE.md**

```markdown
## Database & Infrastructure

### PostgreSQL Setup
- **Version**: PostgreSQL 14
- **Schema**: See `migrations/` directory
- **Connection pooling**: PgBouncer (5 min timeout)

### Migration Policy
- All migrations must support backward compatibility with PostgreSQL 13
- Never use JSON operators that changed between versions
- Test migrations with `make test-migrations`
```

**Why CLAUDE.md?**
- Project-wide baseline, applies to all work
- Doesn't change per-task
- Provides context for all engineers
- Links to external systems (migration docs)

---

## Decision Matrix

| Guidance Type | CLAUDE.md? | Skill? | Hook? |
|---------------|-----------|--------|-------|
| Team convention | ✅ YES | ❌ No | ❌ No |
| Code style rules | ✅ YES | ❌ No | ⚠️ Maybe (if automated lint) |
| Review checklist | ❌ No | ✅ YES | ❌ No |
| PII warning | ❌ No | ❌ No | ✅ YES (PreToolUse) |
| Audit logging | ❌ No | ❌ No | ✅ YES (PostToolUse) |
| Directory rules | ⚠️ Maybe | ✅ YES (nested) | ⚠️ Maybe |
| Enforcement/blocking | ❌ No | ❌ No | ✅ YES (PreToolUse) |
| Compliance requirement | ✅ YES (document it) | ❌ No | ✅ YES (enforce it) |

---

## Quick Decision Process

Start here:

```
1. Is this a permanent project baseline?
   └─ YES → CLAUDE.md
   └─ NO → Continue

2. Is this task-specific guidance?
   └─ YES → Skill (project-level or nested)
   └─ NO → Continue

3. Is this automated enforcement?
   └─ YES → Hook (PreToolUse or PostToolUse)
   └─ NO → Doesn't fit this framework
```

---

## Scenario Walk-Through

### Scenario: New PII Policy

**Policy**: "We now require hashing of all customer emails before storage. Every file edit in src/ must be reviewed by the PII Guard skill."

**Breakdown**:

1. **"We require hashing of all customer emails"** → CLAUDE.md
   ```markdown
   ## PII Handling
   
   - All customer emails must be hashed before persistence
   - Use SHA256 with per-customer salt
   - Salt stored separately in secure config
   ```

2. **"Every file edit in src/ must be reviewed by PII Guard skill"** → Nested Skill
   ```yaml
   # src/.claude/skills/pii-guard/SKILL.md
   paths: "src/**"
   ```
   
   ```markdown
   Before editing claim processing:
   - Verify no raw emails are logged
   - Check that emails are hashed before storage
   ```

3. **"Warn if someone tries to log an email"** → PreToolUse Hook
   ```python
   # Scans edits for 'email' + 'log' pattern
   ```

**Result**: Three layers working together:
- CLAUDE.md explains WHY (policy)
- Skill guides WHAT to check (audit hashing)
- Hook prevents WHEN (warns on unsafe patterns)

---

## Summary: Know Your Layer

### CLAUDE.md
- **When**: Permanent project baseline
- **Scope**: Whole project, always active
- **Audience**: All team members
- **Examples**: "We use PostgreSQL 14", "Python Snake_Case naming"

### Skills
- **When**: Task-specific guidance
- **Scope**: Project-level or directory-specific (with `paths:`)
- **Audience**: Smart humans doing code review/changes
- **Examples**: "Verify settlement windows", "Check schema for required fields"

### Hooks
- **When**: Automated enforcement
- **Scope**: Before/after specific tools (Edit, Write, MultiEdit)
- **Audience**: All edits to project files
- **Examples**: "Warn on PII keywords", "Create audit trail"

---

**Remember**: Each layer has ONE job. Do one job well, and the three layers will work together beautifully.
