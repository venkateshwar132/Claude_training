# Project Two: Claude Architecture Guide

## Overview

This document explains the three-layer architecture of Claude Code guidance for Project Two (Claims API):

1. **CLAUDE.md** — Project-wide documentation & conventions
2. **Skills** — Task-specific guidance that activates on demand
3. **Hooks** — Automated checks that run before/after tool use

---

## Layer 1: CLAUDE.md

**Purpose**: Persistent project knowledge, team conventions, and architectural decisions.

**What goes here:**
- Project overview and goals
- Architecture & file structure
- Coding standards and patterns
- Team conventions (naming, testing, deployment)
- Known issues and tech debt
- Links to external systems (Linear, docs, Slack channels)

**What does NOT go here:**
- Task-specific guidance (use Skills instead)
- Automated checks (use Hooks instead)
- Skill activation rules (define in SKILL.md frontmatter)

**Scope**: Applied globally when working in this project. Not inherited by subdirectories.

---

## Layer 2: Skills

Skills are **opt-in, on-demand guidance** that Claude reads when you ask for a related review.

### Project-Level Skill: `claim-schema-check`

**Location**: `.claude/skills/claim-schema-check/SKILL.md`

**When it activates**: When you explicitly invoke `/claim-schema-check` (via the Skill tool)

**What it does**: Guides review of claims schema, structured output validation, and claim intake logic

**Scope**: Project-wide, applies to any code touching claims structure

---

### Nested Skill: `pii-guard`

**Location**: `src/.claude/skills/pii-guard/SKILL.md`

**When it activates**: 
- When you explicitly invoke `/pii-guard` 
- Automatically when editing files matching `paths: "src/**"`

**What it does**: Checks that claim processing does not log raw PII:
- Raw emails (patterns like `log.*email`)
- Raw phone numbers (patterns like `log.*phone`)
- Raw policy numbers (patterns like `log.*policy`)

**Scope**: Only applies to `src/` directory and subdirectories. More specific than project-level skills.

**Frontmatter**:
```yaml
paths: "src/**"  # Activates for files under src/
```

---

## Layer 3: Hooks

Hooks are **automated, always-on checks** that run at specified tool-use moments.

### Hook Configuration

**Location**: `.claude/settings.json`

**How it works**:
1. `PreToolUse` hooks run BEFORE you execute Edit/Write/MultiEdit
2. `PostToolUse` hooks run AFTER the tool completes

### Project Two Hooks

#### PreToolUse: `block_unsafe_pii_edits.py`

**Trigger**: Before Edit, Write, or MultiEdit operations

**What it does**:
- Scans the content being written for 'email' or 'phone' keywords
- Checks if those keywords appear in logging/print contexts
- Issues a warning (does not block) if found

**Output**: Yellow warning in stderr, advice to verify PII handling

**Why not block?**: PII keywords have legitimate uses (schema fields, comments, safe hashing)

#### PostToolUse: `audit_claim_edits.py`

**Trigger**: After successful Edit, Write, or MultiEdit operations

**What it does**:
- Creates `.audit/edits.jsonl` file in the edited file's directory
- Logs timestamp, filename, tool name, and status
- Enables compliance auditing of who changed what and when

**Output**: Audit file per-directory for compliance tracking

---

## Comparison: Project One vs. Project Two

### Project One (Payments API)

**Project-level skill**: `payment-risk-review` (focuses on decimal precision, idempotency, approval thresholds)

**Nested skill**: `settlement-guard` under `src/settlement/` (focuses on settlement windows, T+1/T+2 behavior, rollback risk)

**Hooks**: Same pattern as Project Two (PreToolUse + PostToolUse)

### Project Two (Claims API)

**Project-level skill**: `claim-schema-check` (focuses on schema validation, enum values, human review triggers)

**Nested skill**: `pii-guard` under `src/` (focuses on PII logging prevention)

**Hooks**: Same pattern (PreToolUse for warnings, PostToolUse for audit logging)

---

## Decision Tree: Where Does Your Guidance Go?

```
Does it apply globally to the project?
├─ YES: Goes in CLAUDE.md (team conventions) or project-level SKILL.md
│
├─ NO: Is it specific to a subdirectory?
│  ├─ YES: Goes in nested SKILL.md (e.g., src/.claude/skills/)
│  │  └─ Use "paths: 'src/**'" in SKILL.md frontmatter
│  │
│  └─ NO: Is it an automated check that always runs?
│     └─ YES: Goes in a Hook (PreToolUse or PostToolUse in settings.json)
```

---

## Examples

### Example 1: New Team Convention

**Question**: "We should always add integration tests for claim intake."

**Answer**: Goes in CLAUDE.md under "Testing Standards"

```markdown
# Testing Standards

- All claim intake changes require integration tests
- Mock only internal dependencies, test against staging database
```

**Why not a skill?** It's not task-specific guidance, it's a team convention that should always apply.

**Why not a hook?** Can't be automated—requires human judgment about test coverage.

---

### Example 2: Schema Validation Check

**Question**: "When reviewing schema changes, check for required fields."

**Answer**: Goes in `.claude/skills/claim-schema-check/SKILL.md`

```markdown
Review claims logic for:
- required fields
- enum values
- null handling
```

**Why not CLAUDE.md?** It's specific guidance for a particular review task, not a team convention.

**Why not a hook?** Can't be automated—requires architectural judgment about field necessity.

---

### Example 3: PII Warning on Email Keyword

**Question**: "Warn me if I'm about to log something with 'email' in the name."

**Answer**: Goes in PreToolUse hook (`block_unsafe_pii_edits.py`)

```python
if 'email' in content_lower:
    if any(kw in line.lower() for kw in ['log', 'print']):
        warnings.append(f"Line {i}: Contains 'email' with potential logging")
```

**Why not CLAUDE.md?** It's an automated check, not documentation.

**Why not a skill?** It runs automatically, not on-demand; lives in the hook lifecycle.

---

## Testing the Setup

### To test that skills resolve correctly:

```bash
# Project-level skill should be available
/claim-schema-check

# Nested skill should be available when editing src/ files
cd src/
/pii-guard
```

### To test that hooks fire:

```bash
# Edit a file in src/ — should trigger both hooks
# PreToolUse: Yellow warning if 'email' or 'phone' detected
# PostToolUse: .audit/edits.jsonl file created in that directory
```

---

## File Structure Reference

```
project-two-claims-api/
├── .claude/
│   ├── settings.json                    # Hook configuration (PreToolUse + PostToolUse)
│   ├── hooks/
│   │   ├── block_unsafe_pii_edits.py    # PreToolUse: Warn on PII patterns
│   │   └── audit_claim_edits.py         # PostToolUse: Create audit log
│   └── skills/
│       └── claim-schema-check/
│           └── SKILL.md                 # Project-level skill
├── src/
│   ├── .claude/
│   │   └── skills/
│   │       └── pii-guard/
│   │           └── SKILL.md             # Nested skill (src/** scope)
│   └── claim_schema.py
└── tests/
```

---

## Key Takeaways

| Mechanism | Scope | Activation | Use For |
|-----------|-------|-----------|---------|
| **CLAUDE.md** | Project-wide | Implicit (always loaded) | Team conventions, architecture, decisions |
| **Project Skill** | Project-wide | On-demand (`/skillname`) | Task-specific guidance for broad tasks |
| **Nested Skill** | Subdirectory | On-demand or path-based | Directory-specific guidance |
| **PreToolUse Hook** | Tools specified | Before tool executes | Warnings and validations |
| **PostToolUse Hook** | Tools specified | After tool completes | Audit logging, cleanup, notifications |

---

## Next Steps

1. **Create CLAUDE.md** for Project Two with architecture overview and claim processing standards
2. **Add test coverage** for the PII Guard by creating claim files with/without logging and verifying hook output
3. **Document hook environment variables** used by Claude Code (CLAUDE_HOOK_FILE_PATH, CLAUDE_HOOK_FILE_CONTENT, etc.)
4. **Compare with Project One** to ensure consistent patterns across both projects
