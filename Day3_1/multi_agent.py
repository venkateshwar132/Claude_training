import os
from anthropic import Anthropic
from helios_tools import lookup_booking, read_policy, estimate_refund, escalation_check
 
client = Anthropic()
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")
 
 
def ask_agent(agent_name: str, system: str, task: str) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=800,
        system=system,
        messages=[{"role": "user", "content": task}],
    )
    text = response.content[0].text
    print(f"\n--- {agent_name} OUTPUT ---\n{text}\n")
    return text
 
 
def triage_agent(ticket_text: str) -> str:
    risk = escalation_check(ticket_text)
    return ask_agent(
        "TRIAGE_AGENT",
        "You classify travel support tickets. Return intent, urgency, missing information, and escalation risk.",
        f"Ticket: {ticket_text}\nEscalation check result: {risk}",
    )
 
 
def policy_agent(ticket_text: str) -> str:
    policies = {
        "baggage": read_policy("baggage"),
        "refund": read_policy("refund"),
        "escalation": read_policy("escalation"),
    }
    return ask_agent(
        "POLICY_AGENT",
        "You are a policy specialist. Use only the supplied policy text. Do not invent policy.",
        f"Ticket: {ticket_text}\nPolicies: {policies}",
    )
 
 
def refund_agent(ticket_text: str, booking_id: str | None) -> str:
    data = {"booking": None, "refund": None}
    if booking_id:
        data["booking"] = lookup_booking(booking_id)
        data["refund"] = estimate_refund(booking_id, reason="customer support ticket")
    return ask_agent(
        "REFUND_AGENT",
        "You analyze refund eligibility. You may recommend, but you must not issue money.",
        f"Ticket: {ticket_text}\nData: {data}",
    )
 
 
def customer_message_agent(ticket_text: str, triage: str, policy: str, refund: str) -> str:
    return ask_agent(
        "CUSTOMER_MESSAGE_AGENT",
        "You draft empathetic support messages. If escalation is required, say a specialist will take over.",
        f"Ticket: {ticket_text}\nTriage: {triage}\nPolicy: {policy}\nRefund: {refund}",
    )
 
 
def orchestrator(ticket_text: str, booking_id: str | None = None):
    print("ORCHESTRATOR: Received ticket and decomposing work.")
    triage = triage_agent(ticket_text)
 
    # Simple deterministic routing signal for the classroom demo.
    needs_policy = any(word in ticket_text.lower() for word in ["baggage", "refund", "cancel", "compensation"])
    needs_refund = any(word in ticket_text.lower() for word in ["refund", "cancel", "compensation"])
 
    policy = policy_agent(ticket_text) if needs_policy else "No policy lookup required."
    refund = refund_agent(ticket_text, booking_id) if needs_refund else "No refund analysis required."
    final = customer_message_agent(ticket_text, triage, policy, refund)
 
    print("\n=== FINAL ORCHESTRATED RESPONSE ===")
    print(final)
 
 
if __name__ == "__main__":
    orchestrator(
        ticket_text="Cancel my Lisbon trip, refund me, and email a receipt. Booking BK-1002.",
        booking_id="BK-1002",
    )
