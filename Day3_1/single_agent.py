import json
import os
from anthropic import Anthropic
from helios_tools import lookup_booking, read_policy, estimate_refund, escalation_check
 
client = Anthropic()
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")
 
TOOLS = [
    {
        "name": "lookup_booking",
        "description": "Look up booking details by booking ID. Read-only. Use when a ticket includes a booking ID or asks about a booking.",
        "input_schema": {
            "type": "object",
            "properties": {"booking_id": {"type": "string", "description": "Example: BK-1001"}},
            "required": ["booking_id"],
        },
    },
    {
        "name": "read_policy",
        "description": "Read a Helios Travel policy by topic. Read-only. Topics: baggage, refund, escalation.",
        "input_schema": {
            "type": "object",
            "properties": {"topic": {"type": "string", "description": "baggage, refund, or escalation"}},
            "required": ["topic"],
        },
    },
    {
        "name": "estimate_refund",
        "description": "Estimate refund amount for a booking. Does not issue money. Use only after lookup_booking confirms the booking exists.",
        "input_schema": {
            "type": "object",
            "properties": {
                "booking_id": {"type": "string"},
                "reason": {"type": "string"},
            },
            "required": ["booking_id", "reason"],
        },
    },
    {
        "name": "escalation_check",
        "description": "Check whether a ticket must be escalated to a human based on risk keywords or refund amount.",
        "input_schema": {
            "type": "object",
            "properties": {
                "ticket_text": {"type": "string"},
                "amount_inr": {"type": ["integer", "null"]},
            },
            "required": ["ticket_text"],
        },
    },
]
 
TOOL_FUNCS = {
    "lookup_booking": lookup_booking,
    "read_policy": read_policy,
    "estimate_refund": estimate_refund,
    "escalation_check": escalation_check,
}
 
SYSTEM = """
You are Helios Travel Single-Agent Support Architect.
Goal: resolve low-risk tickets and escalate risky tickets.
Rules:
- Use tools when factual booking or policy information is needed.
- Never claim a refund is issued. You may only estimate and recommend next action.
- Escalate medical emergencies, legal threats, compensation demands, unclear identity, or refund amounts above INR 50,000.
- Final answer must include: decision, tool evidence, customer response draft, and next internal action.
"""
 
 
def run_agent(ticket_text: str):
    messages = [{"role": "user", "content": ticket_text}]
 
    for turn in range(6):
        response = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            system=SYSTEM,
            tools=TOOLS,
            messages=messages,
        )
        messages.append({"role": "assistant", "content": response.content})
 
        tool_uses = [block for block in response.content if block.type == "tool_use"]
        if not tool_uses:
            return response.content[0].text
 
        tool_results = []
        for tool_use in tool_uses:
            result = TOOL_FUNCS[tool_use.name](**tool_use.input)
            print(f"TOOL CALLED: {tool_use.name}({tool_use.input}) -> {result}")
            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tool_use.id,
                "content": json.dumps(result),
            })
        messages.append({"role": "user", "content": tool_results})
 
    return "Agent stopped because max tool loop turns were reached."
 
 
if __name__ == "__main__":
    ticket = input("Paste customer ticket: ")
    print("\n--- AGENT OUTPUT ---")
    print(run_agent(ticket))
