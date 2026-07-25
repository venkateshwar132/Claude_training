import json
import os
from pathlib import Path
from anthropic import Anthropic
 
client = Anthropic()
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")
 
record_claim_tool = {
    "name": "record_claim",
    "description": "Record one extracted health insurance claim. Use null for fields not explicitly present in the source email.",
    "input_schema": {
        "type": "object",
        "properties": {
            "claimant_email": {"type": ["string", "null"]},
            "policy_number": {"type": ["string", "null"]},
            "claim_type": {"type": "string", "enum": ["hospitalization", "day_care", "reimbursement", "other"]},
            "admission_date": {"type": ["string", "null"], "description": "YYYY-MM-DD or null"},
            "discharge_date": {"type": ["string", "null"], "description": "YYYY-MM-DD or null"},
            "estimated_amount_inr": {"type": ["number", "null"]},
            "cashless": {"type": ["boolean", "null"]},
            "hospital_name": {"type": ["string", "null"]},
            "member_relation": {"type": ["string", "null"]},
            "missing_fields": {"type": "array", "items": {"type": "string"}},
            "confidence": {"type": "string", "enum": ["low", "medium", "high"]},
            "requires_human_review": {"type": "boolean"},
            "review_reasons": {"type": "array", "items": {"type": "string"}},
        },
        "required": [
            "claimant_email", "policy_number", "claim_type", "admission_date", "discharge_date",
            "estimated_amount_inr", "cashless", "hospital_name", "member_relation",
            "missing_fields", "confidence", "requires_human_review", "review_reasons"
        ],
    },
}
 
SYSTEM = """
You extract health insurance claim data from emails.
Rules:
- Use only information explicitly present in the email.
- Do not invent values.
- Use null for missing values.
- Set requires_human_review=true when policy number is missing, amount is unclear, multiple procedures are mixed, or confidence is low.
"""
 
 
def validate(record: dict) -> list[str]:
    errors = []
    if record["confidence"] == "high" and record["policy_number"] is None:
        errors.append("High confidence is invalid when policy_number is missing.")
    if record["estimated_amount_inr"] is None and not record["requires_human_review"]:
        errors.append("Missing amount should require human review.")
    if record["claim_type"] not in ["hospitalization", "day_care", "reimbursement", "other"]:
        errors.append("Invalid claim_type.")
    return errors
 
 
def extract(path: str):
    email = Path(path).read_text(encoding="utf-8")
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=SYSTEM,
        tools=[record_claim_tool],
        tool_choice={"type": "tool", "name": "record_claim"},
        messages=[{"role": "user", "content": f"Extract this claim email:\n\n{email}"}],
    )
    tool_use = next(block for block in response.content if block.type == "tool_use")
    record = tool_use.input
    errors = validate(record)
    print(json.dumps({"record": record, "validation_errors": errors}, indent=2))
 
 
if __name__ == "__main__":
    extract("claims/claim_b.txt")

1