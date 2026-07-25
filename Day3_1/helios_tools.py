BOOKINGS = {
    "BK-1001": {
        "customer": "Maya Rao",
        "route": "DEL-LIS",
        "fare": "economy",
        "status": "confirmed",
        "amount_inr": 72000,
        "departure": "2026-07-20",
        "baggage": "1 cabin bag + 1 checked bag up to 23 kg",
    },
    "BK-1002": {
        "customer": "Arjun Mehta",
        "route": "DEL-LIS",
        "fare": "economy",
        "status": "cancelled_by_airline",
        "amount_inr": 86000,
        "departure": "2026-07-21",
        "baggage": "1 cabin bag + 1 checked bag up to 23 kg",
    },
}
 
POLICIES = {
    "baggage": "Economy fare includes 1 cabin bag and 1 checked bag up to 23 kg.",
    "refund": "Airline-cancelled trips are eligible for full refund. Customer-requested cancellation may include charges.",
    "escalation": "Escalate medical emergency, legal threat, compensation demand, refund above INR 50,000, or unclear identity.",
}
 
 
def lookup_booking(booking_id: str) -> dict:
    booking = BOOKINGS.get(booking_id)
    if not booking:
        return {"ok": False, "error": "BOOKING_NOT_FOUND", "booking_id": booking_id}
    return {"ok": True, "booking": booking}
 
 
def read_policy(topic: str) -> dict:
    policy = POLICIES.get(topic.lower())
    if not policy:
        return {"ok": False, "error": "POLICY_NOT_FOUND", "available_topics": list(POLICIES)}
    return {"ok": True, "topic": topic, "policy": policy}
 
 
def estimate_refund(booking_id: str, reason: str) -> dict:
    booking = BOOKINGS.get(booking_id)
    if not booking:
        return {"ok": False, "error": "BOOKING_NOT_FOUND", "booking_id": booking_id}
    if booking["status"] == "cancelled_by_airline":
        amount = booking["amount_inr"]
        approval_required = amount > 50000
        return {
            "ok": True,
            "refund_amount_inr": amount,
            "approval_required": approval_required,
            "reason": reason,
        }
    return {
        "ok": True,
        "refund_amount_inr": int(booking["amount_inr"] * 0.70),
        "approval_required": True,
        "reason": "Customer cancellation requires human review.",
    }
 
 
def escalation_check(ticket_text: str, amount_inr: int | None = None) -> dict:
    text = ticket_text.lower()
    keywords = ["oxygen", "medical", "legal", "compensation", "stranded", "chargeback", "lawyer"]
    reasons = [kw for kw in keywords if kw in text]
    if amount_inr and amount_inr > 50000:
        reasons.append("refund_above_50000")
    return {"escalate": bool(reasons), "reasons": reasons}
