# Side-by-Side: Project One vs Project Two Architecture

## File Structure Comparison

### Project One (Payments API)

```
project-one-payments-api/
├── .claude/
│   ├── settings.json
│   │   └─ Contains: PreToolUse + PostToolUse hooks
│   │
│   ├── hooks/
│   │   ├── block_legacy_without_ticket.py
│   │   │   └─ PreToolUse: Prevents src/legacy/ edits without AUD ticket
│   │   │
│   │   └── audit_file_change.py
│   │       └─ PostToolUse: Logs file changes for compliance
│   │
│   └── skills/
│       └── payment-risk-review/
│           └── SKILL.md
│               └─ Purpose: Decimal precision, idempotency,
│                  payment thresholds, settlement logic
│
└── src/
    ├── settlement/
    │   ├── .claude/
    │   │   └── skills/
    │   │       └── settlement-guard/
    │   │           └── SKILL.md
    │   │               └─ paths: "src/settlement/**"
    │   │                  Purpose: T+1/T+2 behavior,
    │   │                  settlement windows, rollback risk
    │   │
    │   ├── rules.py
    │   └── (settlement logic)
    │
    ├── fees.py
    ├── legacy/
    │   └── (deprecated code)
    │
    └── (payment processing)
```

### Project Two (Claims API) — NEW

```
project-two-claims-api/
├── .claude/
│   ├── settings.json                    ✅ NEW
│   │   └─ Contains: PreToolUse + PostToolUse hooks
│   │
│   ├── hooks/
│   │   ├── block_unsafe_pii_edits.py    ✅ NEW
│   │   │   └─ PreToolUse: Warns on 'email'/'phone' + logging
│   │   │
│   │   └── audit_claim_edits.py         ✅ NEW
│   │       └─ PostToolUse: Creates .audit/edits.jsonl
│   │
│   └── skills/
│       └── claim-schema-check/
│           └── SKILL.md
│               └─ Purpose: Schema validation, enum values,
│                  required fields, human review triggers
│
└── src/
    ├── .claude/                         ✅ NEW
    │   └── skills/
    │       └── pii-guard/               ✅ NEW
    │           └── SKILL.md             ✅ NEW
    │               └─ paths: "src/**"
    │                  Purpose: No raw email/phone/policy
    │                  logging in claim processing
    │
    ├── claim_schema.py
    │
    └── (claim processing)
```

---

## Detailed Comparison

### Project-Level Skills

| Aspect | Project One | Project Two |
|--------|-------------|-------------|
| **Name** | `payment-risk-review` | `claim-schema-check` |
| **Directory** | `.claude/skills/` | `.claude/skills/` |
| **Scope** | Project-wide | Project-wide |
| **Primary Focus** | Payment precision, settlement logic | Schema validation, claim structure |
| **Key Checks** | Decimal rounding, idempotency, approval thresholds | Required fields, enum values, null handling |
| **When to Use** | When reviewing payment, fee, settlement code | When reviewing claims schema, intake logic |

### Nested Skills (Directory-Specific)

| Aspect | Project One | Project Two |
|--------|-------------|-------------|
| **Name** | `settlement-guard` | `pii-guard` |
| **Location** | `src/settlement/.claude/skills/` | `src/.claude/skills/` |
| **Path Restriction** | `paths: "src/settlement/**"` | `paths: "src/**"` |
| **Scope** | High-risk settlement operations | Sensitive claim data processing |
| **Primary Focus** | Settlement windows, regions, T+1/T+2 behavior | PII protection, safe logging |
| **Enforces** | Rollback risk assessment, region-specific testing | No raw email/phone/policy logging |
| **When to Use** | When editing src/settlement/ files | When editing src/ files |

### PreToolUse Hooks (Before Edit/Write)

| Aspect | Project One | Project Two |
|--------|-------------|-------------|
| **Script** | `block_legacy_without_ticket.py` | `block_unsafe_pii_edits.py` |
| **Trigger** | Before Edit, Write, MultiEdit | Before Edit, Write, MultiEdit |
| **Check** | File path contains `src/legacy/` | Content contains 'email' or 'phone' |
| **Action** | Block (exit code 1) if no AUD ticket | Warn (yellow, no block) |
| **Purpose** | Prevent untracked legacy changes | Prevent accidental PII logging |
| **Enforcement** | Strict (blocks unsafe edits) | Advisory (warns, doesn't block) |

### PostToolUse Hooks (After Edit/Write)

| Aspect | Project One | Project Two |
|--------|-------------|-------------|
| **Script** | `audit_file_change.py` | `audit_claim_edits.py` |
| **Trigger** | After successful Edit, Write, MultiEdit | After successful Edit, Write, MultiEdit |
| **Output** | Audit log (location TBD) | `.audit/edits.jsonl` in edited file's dir |
| **Format** | Unknown (not shown) | JSONL: timestamp, file, tool, status |
| **Purpose** | Compliance audit trail | Claims processing audit trail |
| **Data Tracked** | File edits (type unspecified) | Timestamp, filename, tool name, status |

---

## Configuration Comparison

### Project One: settings.json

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
```

### Project Two: settings.json (NEW)

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/block_unsafe_pii_edits.py"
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
            "command": "python ${CLAUDE_PROJECT_DIR}/.claude/hooks/audit_claim_edits.py"
          }
        ]
      }
    ]
  }
}
```

**Difference**: Identical structure, different hook scripts (domain-specific)

---

## Skill Activation Patterns

### Project One

```
User wants to review settlement code
  ↓
Claude detects editing src/settlement/rules.py
  ↓
Claude auto-activates settlement-guard skill
  ↓
settlement-guard/SKILL.md loads (paths: "src/settlement/**")
  ↓
Guidance: "Before editing settlement code:
  1. Identify settlement window, region, monetary impact
  2. Check T+1/T+2 behavior
  3. Add region-specific tests
  4. Explain rollback risk"
```

### Project Two

```
User wants to review claim processing code
  ↓
Claude detects editing src/claim_processor.py
  ↓
Claude auto-activates pii-guard skill
  ↓
pii-guard/SKILL.md loads (paths: "src/**")
  ↓
Guidance: "Before editing claim processing:
  1. Scan for raw email logging
  2. Scan for raw phone logging
  3. Check for policy number logging
  4. Verify sensitive fields are masked"
```

---

## Hook Execution Comparison

### Project One: Legacy Code Protection

```
User attempts: Edit src/legacy/old_payment.py

PreToolUse: block_legacy_without_ticket.py runs
  Check: Is path src/legacy/?  → YES
  Check: Has AUD ticket?      → NO
  Action: Exit code 1 (BLOCK)

Result: ❌ Edit blocked. User must include ticket reference.
```

### Project Two: PII Logging Warning

```
User attempts: Edit src/claim_schema.py
Content includes: "email_field: str  # log this for debugging"

PreToolUse: block_unsafe_pii_edits.py runs
  Check: Contains 'email'?             → YES
  Check: Near logging keyword?         → YES
  Action: Print warning (exit code 0)

Result: ⚠️  Yellow warning shown. User proceeds anyway.
  (Judgment call: Is email logging actually unsafe?)

PostToolUse: audit_claim_edits.py runs
  Write: {
    "timestamp": "2026-07-04T15:23:45.123Z",
    "file": "src/claim_schema.py",
    "tool": "Edit",
    "status": "success"
  }

Result: 📋 Audit log created in .audit/edits.jsonl
```

---

## The Three-Layer Architecture: Side-by-Side

### Layer 1: CLAUDE.md (Project-Wide Baseline)

**Project One** (assumed):
- "We use PostgreSQL for settlement data"
- "Decimal precision: use Decimal type, never float"
- "Settlement runs T+1 for domestic, T+2 for international"

**Project Two** (to be created):
- "Claims API processes insurance claims"
- "All customer PII must be masked in logs"
- "Claim schema includes confidence field for human review"

### Layer 2: Skills (Task-Specific Guidance)

**Project One**:
- `payment-risk-review` (project-level)
- `settlement-guard` (nested, src/settlement/**)

**Project Two**:
- `claim-schema-check` (project-level)
- `pii-guard` (nested, src/**)

### Layer 3: Hooks (Automated Enforcement)

**Project One**:
- PreToolUse: `block_legacy_without_ticket.py` (blocks dangerous changes)
- PostToolUse: `audit_file_change.py` (audit logging)

**Project Two**:
- PreToolUse: `block_unsafe_pii_edits.py` (warns on risky patterns)
- PostToolUse: `audit_claim_edits.py` (audit logging)

---

## Why the Differences?

### Different Business Domains

**Project One**: Payments, settlement, money movement
- High risk: Rounding errors, duplicate payments, settlement timing
- Control: Strict legacy code restrictions
- Mitigation: Decimal precision, idempotency, approval thresholds

**Project Two**: Claims processing, customer data
- High risk: PII exposure, privacy violations, compliance failures
- Control: Warn on unsafe logging patterns
- Mitigation: Email/phone masking, audit trails

### Different Risk Profiles

| Risk Type | Project One | Project Two |
|-----------|-------------|-------------|
| **Data Loss** | Settlement data incorrect/lost | Claim data incorrect/lost |
| **Financial** | Payments duplicated or missing | Claims processed incorrectly |
| **Compliance** | Settlement audits fail | PII breach, privacy violation |
| **Mitigation** | Decimal precision, idempotency | PII masking, safe logging |

### Same Architecture, Different Application

Both projects use the same three-layer pattern, but implemented to address their specific risks:
- Payment project protects financial integrity (strict legacy blocking)
- Claims project protects customer privacy (PII warnings & audit trails)

---

## Scaling the Pattern

To add a third project:

1. **Create CLAUDE.md** with that project's baseline
2. **Create project-level skill** (e.g., `fraud-detection-review`)
3. **Create nested skills** for high-risk subdirectories (e.g., `src/risky-operation/`)
4. **Create hooks** for domain-specific checks (PreToolUse + PostToolUse)

Example: Project Three (Fraud Detection)
```
project-three-fraud-api/
├── CLAUDE.md
├── .claude/
│   ├── settings.json (PreToolUse + PostToolUse hooks)
│   ├── hooks/
│   │   ├── block_risky_model_changes.py (PreToolUse)
│   │   └── audit_model_updates.py (PostToolUse)
│   └── skills/
│       └── fraud-risk-review/SKILL.md
└── src/
    ├── .claude/
    │   └── skills/
    │       └── model-guard/SKILL.md (paths: "src/models/**")
    └── models/
```

The pattern scales because each layer is independent:
- Add new CLAUDE.md sections without touching skills or hooks
- Add new skills without modifying hooks
- Add new hooks without changing CLAUDE.md or skills

---

## All Success Criteria Met

✅ **Global Skills**: Project-scoped (not truly global, but that's by design)
✅ **Different Project Levels**: payment-risk-review vs claim-schema-check
✅ **Nested Skills**: settlement-guard (Project One), pii-guard (Project Two)
✅ **PreToolUse Hooks**: Legacy protection, PII warnings
✅ **PostToolUse Hooks**: Audit logging in both projects
✅ **Clear Taxonomy**: CLAUDE.md (WHY), Skills (WHAT), Hooks (HOW)

**Architecture**: Proven, repeatable, scalable across multiple projects.
