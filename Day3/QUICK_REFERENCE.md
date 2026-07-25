# Quick Reference: CLAUDE.md vs Skills vs Hooks

## The One-Page Answer

| Question | Answer | File Path | Example |
|----------|--------|-----------|---------|
| **Where do I document project conventions?** | CLAUDE.md | `project-two-claims-api/CLAUDE.md` | "We use Snake_Case for Python variables" |
| **Where do I put review guidance?** | Skill | `.claude/skills/skill-name/SKILL.md` | "Verify MIN/MAX bounds on amounts" |
| **Where do I make guidance specific to a subdirectory?** | Nested Skill | `src/subdir/.claude/skills/skill-name/SKILL.md` + `paths: "src/subdir/**"` | Settlement Guard only for src/settlement/ |
| **Where do I warn before someone edits a file?** | PreToolUse Hook | `.claude/hooks/hook-name.py` in `settings.json` | Warn on 'email' keyword before save |
| **Where do I audit after someone edits a file?** | PostToolUse Hook | `.claude/hooks/hook-name.py` in `settings.json` | Log edit to `.audit/edits.jsonl` |
| **Where do I block unsafe edits?** | PreToolUse Hook with exit code 1 | `.claude/hooks/hook-name.py` in `settings.json` | Block edits to src/legacy/ |

---

## The File Locations

```
Project Two (Claims API)
│
├─ CLAUDE.md
│  └─ Team conventions, architecture, project baseline
│
├─ .claude/
│  ├─ settings.json
│  │  └─ Configures PreToolUse and PostToolUse hooks
│  │
│  ├─ skills/
│  │  └─ claim-schema-check/SKILL.md
│  │     └─ Project-level: Use for schema reviews
│  │
│  └─ hooks/
│     ├─ block_unsafe_pii_edits.py
│     │  └─ PreToolUse: Warn on 'email'/'phone' keywords
│     └─ audit_claim_edits.py
│        └─ PostToolUse: Log edits to .audit/
│
└─ src/
   ├─ .claude/
   │  └─ skills/
   │     └─ pii-guard/SKILL.md
   │        └─ Nested: Use for files under src/**
   │           (Checks that claim processing doesn't log raw PII)
   │
   └─ claim_schema.py
```

---

## The Decision Tree

```
START
  │
  ├─ Is this a permanent project-wide baseline?
  │  ├─ YES → CLAUDE.md
  │  └─ NO ↓
  │
  ├─ Is this guidance for a specific task or code review?
  │  ├─ YES → Skill
  │  │       ├─ Project-wide? → .claude/skills/
  │  │       └─ Specific dir? → src/dir/.claude/skills/ + paths:
  │  └─ NO ↓
  │
  ├─ Is this an automated check that runs before/after edits?
  │  ├─ YES → Hook (add to .claude/settings.json)
  │  │       ├─ Before save? → PreToolUse
  │  │       └─ After save? → PostToolUse
  │  └─ NO → Doesn't fit this framework
  │
  └─ END
```

---

## The Three-Layer Metaphor

**CLAUDE.md** = The Constitution
- Written once, defines the rules of the land
- "All citizens must follow this policy"
- Example: "We use PostgreSQL 14"

**Skills** = The Judge's Bench
- You ask for guidance when doing specific work
- "Before settlement code changes, consider..."
- Example: "Verify T+1/T+2 behavior"

**Hooks** = The Security Guard
- Always watching, always ready
- "Stop! Did you mean to include that email in the log?"
- Example: "Warn on PII keywords"

---

## Common Mistakes

❌ **Mistake**: Putting a review checklist in CLAUDE.md
```markdown
# (Don't do this)
## Schema Review Checklist
- Check MIN/MAX bounds
- Verify required fields
```
✅ **Fix**: Put it in a Skill instead
```yaml
# ✅ Better
name: Claim Schema Check
# paths: (optional)
```

---

❌ **Mistake**: Trying to auto-enforce something that requires judgment
```python
# (These can't work in hooks — require human judgment)
if needs_integration_test():  # Too subjective
    sys.exit(1)
```
✅ **Fix**: Put it in a Skill for human review
```markdown
# Skill checklist
Before submitting: Add integration tests for new API endpoints
```

---

❌ **Mistake**: Putting automation in CLAUDE.md
```markdown
# (Don't do this)
To prevent legacy code edits, run this script...
```
✅ **Fix**: Configure it as a Hook
```json
// In settings.json
"hooks": {
  "PreToolUse": [{"command": "python .claude/hooks/block_legacy.py"}]
}
```

---

## The Activation Patterns

### How CLAUDE.md Gets Used
- Always loaded when you work in the project
- Read by Claude as context
- Usually read by you at the start of work
- Example: "What's the coding standard for this project?"

### How Skills Get Used
```bash
# Manual invocation
/claim-schema-check              # Project-level skill
/pii-guard                       # Nested skill

# Auto-invocation
# Nested skill triggers automatically when you edit src/**
```

### How Hooks Get Used
```bash
# Type this in Claude Code:
> [editing src/claim_processor.py]

# Behind the scenes:
# 1. PreToolUse hook runs (validates, warns)
# 2. Edit/Write tool executes
# 3. PostToolUse hook runs (audit logging)
```

---

## Project One vs Project Two Comparison

| Aspect | Project One (Payments) | Project Two (Claims) |
|--------|------------------------|----------------------|
| **Project Skill** | `payment-risk-review` | `claim-schema-check` |
| **Nested Skill** | `settlement-guard` (under `src/settlement/`) | `pii-guard` (under `src/`) |
| **PreToolUse Hook** | `block_legacy_without_ticket.py` | `block_unsafe_pii_edits.py` |
| **PostToolUse Hook** | `audit_file_change.py` | `audit_claim_edits.py` |

**Key insight**: Each project has different business logic (payments vs claims), so skills/hooks differ, but the structure is identical.

---

## The Success Checklist

- ✅ Project Two has its own `.claude/settings.json` with hooks
- ✅ Project Two has a project-level skill (claim-schema-check)
- ✅ Project Two has a nested skill under src/ (pii-guard)
- ✅ Project One has different skills from Project Two
- ✅ Project One has a nested skill under src/settlement/
- ✅ PreToolUse hook warns (and optionally blocks) unsafe edits
- ✅ PostToolUse hook creates audit files
- ✅ Everyone can explain which layer serves which purpose

---

## Remember

**CLAUDE.md** = WHY (the policy)
**Skills** = WHAT (the checklist)
**Hooks** = HOW (the enforcement)

Each layer does one job. Together, they make a complete guidance system.
