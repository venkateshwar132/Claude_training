import os
import json
from anthropic import Anthropic

client = Anthropic()
MODEL = os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-6")


def ask_agent(agent_name: str, system: str, task: str) -> str:
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=system,
        messages=[{"role": "user", "content": task}],
    )
    text = response.content[0].text
    print(f"\n--- {agent_name} OUTPUT ---\n{text}\n")
    return text


def code_review_agent(code_content: str, filename: str) -> str:
    """Review code and identify issues."""
    return ask_agent(
        "CODE_REVIEW_AGENT",
        "You are a code review specialist. Analyze the provided code and identify issues such as: "
        "bugs, performance problems, security vulnerabilities, error handling gaps, type issues, "
        "architectural concerns, and code quality problems. Be thorough and specific.",
        f"File: {filename}\n\nCode:\n{code_content}",
    )


def ticket_generator_agent(code_review: str, filename: str) -> str:
    """Convert code review findings into structured tickets."""
    return ask_agent(
        "TICKET_GENERATOR_AGENT",
        "You are a ticket creation specialist. Based on the code review findings, generate structured tickets "
        "in JSON format. Each ticket should have: 'title', 'severity' (critical/high/medium/low), 'description', "
        "'root_cause', 'suggested_fix', 'affected_areas', and 'acceptance_criteria'. "
        "Return a JSON array of tickets.",
        f"File: {filename}\n\nCode Review Findings:\n{code_review}",
    )


def priority_assessment_agent(tickets_json: str, filename: str) -> str:
    """Assess and prioritize tickets."""
    return ask_agent(
        "PRIORITY_ASSESSMENT_AGENT",
        "You are a triage specialist. Review the provided tickets and assess their priority based on: "
        "severity, business impact, dependencies, and risk. Return a prioritized list with reasoning for each priority level. "
        "Group them by urgency: CRITICAL (needs immediate attention), HIGH (next sprint), MEDIUM (backlog), LOW (nice-to-have).",
        f"File: {filename}\n\nTickets:\n{tickets_json}",
    )


def orchestrator(code_file_path: str):
    """Orchestrate the code review and ticket generation process."""
    print(f"\nORCHESTRATOR: Starting triage for {code_file_path}")

    # Read the code file
    try:
        with open(code_file_path, "r") as f:
            code_content = f.read()
    except FileNotFoundError:
        print(f"Error: File {code_file_path} not found.")
        return

    filename = os.path.basename(code_file_path)

    # Step 1: Code Review
    print("\n=== STEP 1: CODE REVIEW ===")
    code_review = code_review_agent(code_content, filename)

    # Step 2: Generate Tickets
    print("\n=== STEP 2: GENERATING TICKETS ===")
    tickets_json = ticket_generator_agent(code_review, filename)

    # Step 3: Priority Assessment
    print("\n=== STEP 3: PRIORITY ASSESSMENT ===")
    priority_assessment = priority_assessment_agent(tickets_json, filename)

    # Step 4: Final Output
    print("\n" + "=" * 60)
    print("=== FINAL TRIAGE REPORT ===")
    print("=" * 60)
    print(f"\nFile: {filename}")
    print("\n--- IDENTIFIED TICKETS ---")
    print(tickets_json)
    print("\n--- PRIORITY ASSESSMENT ---")
    print(priority_assessment)
    print("\n" + "=" * 60)


if __name__ == "__main__":
    # Triage multi_agent.py
    orchestrator("/home/labuser/Day3_1/multi_agent.py")
