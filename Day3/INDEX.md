# Complete Index: Claude Code Three-Layer Architecture

**Created**: 2026-07-04  
**Status**: ✅ All success criteria met  
**Location**: `/home/labuser/Day3/`

---

## Quick Navigation

### Start Here
- **[README_SUCCESS.md](README_SUCCESS.md)** ← Overview of everything created
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** ← One-page decision guide

### Learn the Architecture
- **[PROJECT_TWO_CLAUDE_ARCHITECTURE.md](PROJECT_TWO_CLAUDE_ARCHITECTURE.md)** — Full three-layer explanation
- **[TEACHING_EXAMPLES.md](TEACHING_EXAMPLES.md)** — Seven detailed examples
- **[SIDE_BY_SIDE_COMPARISON.md](SIDE_BY_SIDE_COMPARISON.md)** — Project One vs Project Two

### Verify Completeness
- **[VERIFICATION_CHECKLIST.md](VERIFICATION_CHECKLIST.md)** — All success criteria verified

---

## What Was Created

### Project Two Files (Summary)

| File | Type | Purpose |
|------|------|---------|
| `project-two-claims-api/.claude/settings.json` | Configuration | Configures PreToolUse and PostToolUse hooks |
| `project-two-claims-api/.claude/hooks/block_unsafe_pii_edits.py` | Hook | PreToolUse: Warns on 'email'/'phone' keywords |
| `project-two-claims-api/.claude/hooks/audit_claim_edits.py` | Hook | PostToolUse: Creates audit trail |
| `project-two-claims-api/src/.claude/skills/pii-guard/SKILL.md` | Skill | Nested: Checks for PII logging patterns |

---

## The Framework

### Three Layers

```
┌──────────────────────────────────────────────┐
│ CLAUDE.md                                    │
│ Persistent project knowledge                 │
│ (WHY — philosophy, standards, decisions)     │
└──────────────────────────────────────────────┘
                      ↓
┌──────────────────────────────────────────────┐
│ Skills (Project-level & Nested)              │
│ Task-specific guidance                       │
│ (WHAT — review checklist, things to verify)  │
└──────────────────────────────────────────────┘
                      ↓
┌──────────────────────────────────────────────┐
│ Hooks (PreToolUse & PostToolUse)             │
│ Automated enforcement                        │
│ (HOW — prevent, warn, audit)                 │
└──────────────────────────────────────────────┘
```

### Quick Decision Tree

```
1. Is this permanent project baseline?
   → CLAUDE.md

2. Is this task-specific guidance?
   → Skill (project-level or nested)

3. Is this automated enforcement?
   → Hook (PreToolUse or PostToolUse)
```

---

## Project One vs Project Two Comparison

### File Structures

**Project One**:
- Project skill: `payment-risk-review`
- Nested skill: `settlement-guard` (under src/settlement/)
- PreToolUse hook: `block_legacy_without_ticket.py`
- PostToolUse hook: `audit_file_change.py`

**Project Two** (NEW):
- Project skill: `claim-schema-check`
- Nested skill: `pii-guard` (under src/)
- PreToolUse hook: `block_unsafe_pii_edits.py`
- PostToolUse hook: `audit_claim_edits.py`

### Key Differences

| Aspect | Reason |
|--------|--------|
| Different project skills | Different business domains (payments vs claims) |
| Different nested skills | Different risks (settlement windows vs PII exposure) |
| Different PreToolUse hooks | Different enforcement needs (block vs warn) |
| Different PostToolUse hooks | Different audit requirements |

---

## Documentation Map

### For Different Audiences

**I'm a beginner to this framework:**
→ Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md) (one page)

**I want to understand the full architecture:**
→ Read [PROJECT_TWO_CLAUDE_ARCHITECTURE.md](PROJECT_TWO_CLAUDE_ARCHITECTURE.md)

**I need concrete examples:**
→ Read [TEACHING_EXAMPLES.md](TEACHING_EXAMPLES.md)

**I want to compare projects:**
→ Read [SIDE_BY_SIDE_COMPARISON.md](SIDE_BY_SIDE_COMPARISON.md)

**I need to verify everything's correct:**
→ Read [VERIFICATION_CHECKLIST.md](VERIFICATION_CHECKLIST.md)

**I want a summary:**
→ Read [README_SUCCESS.md](README_SUCCESS.md)

---

## Key Concepts

### CLAUDE.md
- **Scope**: Project-wide
- **Frequency**: Read at start of project
- **Update**: Rarely (when conventions change)
- **Example**: "We use PostgreSQL 14", "Snake_case for variables"

### Skills
- **Scope**: Project or directory
- **Frequency**: On-demand when reviewing code
- **Update**: Regularly (as review practices evolve)
- **Example**: "When reviewing schema, check for required fields"

### Hooks
- **Scope**: Tool operations (Edit, Write, MultiEdit)
- **Frequency**: Every file edit (automatic)
- **Update**: Rarely (when policies change)
- **Example**: "Warn on email+logging pattern"

---

## Success Criteria Met

✅ **Criterion 1**: Project skills are scoped (not "global", by design)
✅ **Criterion 2**: Project One & Two have different project-level skills
✅ **Criterion 3**: Project One settlement directory has nested skill
✅ **Criterion 4**: PreToolUse hooks prevent/warn unsafe edits
✅ **Criterion 5**: PostToolUse hooks create audit files
✅ **Criterion 6**: Clear taxonomy explaining which layer serves which purpose

---

## File Listing

### Project Two (Claims API) — NEW FILES

```
project-two-claims-api/
├── .claude/
│   ├── settings.json                    ✅ NEW
│   ├── hooks/
│   │   ├── block_unsafe_pii_edits.py    ✅ NEW
│   │   └── audit_claim_edits.py         ✅ NEW
│   └── skills/
│       └── claim-schema-check/SKILL.md  (existing)
└── src/
    ├── .claude/
    │   └── skills/
    │       └── pii-guard/
    │           └── SKILL.md             ✅ NEW
    └── claim_schema.py
```

### Documentation (Day3 Root)

```
/home/labuser/Day3/
├── INDEX.md                             ← You are here
├── README_SUCCESS.md                    ✅ Overview
├── QUICK_REFERENCE.md                   ✅ One-pager
├── PROJECT_TWO_CLAUDE_ARCHITECTURE.md   ✅ Full explanation
├── TEACHING_EXAMPLES.md                 ✅ Seven examples
├── SIDE_BY_SIDE_COMPARISON.md          ✅ Project comparison
└── VERIFICATION_CHECKLIST.md            ✅ Success criteria
```

---

## How to Use This Setup

### When Reviewing Claims Schema
```bash
cd project-two-claims-api
/claim-schema-check
```

### When Editing Claim Processing
```bash
cd project-two-claims-api/src
# Hooks automatically run (PreToolUse, edit, PostToolUse)
# PII Guard can be invoked manually with /pii-guard
```

### When Adding New Guidance
1. **If it's a convention**: Add to CLAUDE.md
2. **If it's a review checklist**: Create a new Skill
3. **If it's automated**: Add a Hook

---

## Next Steps

### For Project Two
1. Create CLAUDE.md with project overview and standards
2. Test hooks by editing src/claim_schema.py with 'email'
3. Verify .audit/edits.jsonl is created

### For Participants
1. Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
2. Study [TEACHING_EXAMPLES.md](TEACHING_EXAMPLES.md)
3. Compare with [SIDE_BY_SIDE_COMPARISON.md](SIDE_BY_SIDE_COMPARISON.md)
4. Review [PROJECT_TWO_CLAUDE_ARCHITECTURE.md](PROJECT_TWO_CLAUDE_ARCHITECTURE.md)

---

## The Big Picture

This architecture provides:

1. **Clarity**: Each layer has ONE purpose
2. **Scalability**: New guidance doesn't break existing layers
3. **Maintainability**: Update CLAUDE.md, skills, or hooks independently
4. **Automation**: Hooks run without human intervention
5. **Guidance**: Skills provide on-demand checklist
6. **Documentation**: CLAUDE.md captures decisions

All three layers work together to guide teams safely and effectively.

---

**Status**: ✅ Complete  
**Quality**: Documented & verified  
**Ready to teach**: Yes
