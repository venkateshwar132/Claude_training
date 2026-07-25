import os
from anthropic import Anthropic
from helios_tools import lookup_booking, estimate_refund, escalation_check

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


def receipt_agent(ticket_text: str, booking_id: str | None) -> str:
    """Generate structured email with receipt for a booking."""
    data = {"booking": None, "refund": None}
    if booking_id:
        data["booking"] = lookup_booking(booking_id)
        data["refund"] = estimate_refund(booking_id, reason="receipt generation")

    return ask_agent(
        "RECEIPT_AGENT",
        "You are a receipt specialist. Generate a professional customer email with a detailed receipt. "
        "Format the email with the following structure:\n"
        "To: [customer email]\n"
        "From: support@travelagency.com\n"
        "Subject: Your Travel Booking Receipt - [Booking ID]\n\n"
        "Body:\n"
        "[Professional greeting]\n"
        "[Receipt details including booking ID, dates, destinations, amounts, fees, and total]\n"
        "[Professional closing]\n\n"
        "Include all transaction details, fees, and amounts. Make it clear, professional, and easy to read.",
        f"Ticket: {ticket_text}\nBooking Data: {data}",
    )


def escalation_response_agent(ticket_text: str, booking_id: str | None) -> str:
    """Generate escalation response when high-priority issues are detected."""
    escalation_risk = escalation_check(ticket_text)
    data = {"booking": None}
    if booking_id:
        data["booking"] = lookup_booking(booking_id)

    return ask_agent(
        "ESCALATION_RESPONSE_AGENT",
        "You handle escalated customer issues. Provide a professional, empathetic response "
        "that acknowledges the severity of the issue and confirms a specialist will review it. "
        "Include next steps and expected timeline.",
        f"Ticket: {ticket_text}\nEscalation Risk: {escalation_risk}\nBooking Data: {data}",
    )


def orchestrator(ticket_text: str, booking_id: str | None = None):
    """Orchestrate receipt and escalation handling."""
    print("ORCHESTRATOR: Processing receipt request and checking escalation status.")

    # Check if escalation is needed
    escalation_risk = escalation_check(ticket_text)
    is_escalated = "high" in str(escalation_risk).lower() or "critical" in str(escalation_risk).lower()

    print(f"\nEscalation Status: {escalation_risk}")

    if is_escalated:
        print("\n=== ESCALATION DETECTED ===")
        escalation_response = escalation_response_agent(ticket_text, booking_id)
        print("\n=== ESCALATION RESPONSE ===")
        print(escalation_response)
    else:
        print("\n=== GENERATING RECEIPT ===")
        receipt = receipt_agent(ticket_text, booking_id)
        print("\n=== RECEIPT OUTPUT ===")
        print(receipt)


if __name__ == "__main__":
    # Test case: Normal receipt request
    print("=== TEST 1: NORMAL RECEIPT REQUEST ===")
    orchestrator(
        ticket_text="Please email me a receipt for my Lisbon trip. Booking BK-1002.",
        booking_id="BK-1002",
    )

    # Test case: Escalation required
    print("\n\n=== TEST 2: ESCALATION REQUIRED ===")
    orchestrator(
        ticket_text="I was overcharged significantly and I need immediate refund! This is unacceptable. Booking BK-1003.",
        booking_id="BK-1003",
    )
