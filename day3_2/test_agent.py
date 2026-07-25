#!/usr/bin/env python3
"""
Banking Agent Test Suite

Quick testing utility to verify the banking agent works correctly.
Run with: python test_agent.py
"""

import os
import sys
from anthropic import Anthropic
from banking_agent import BANKING_SYSTEM_PROMPT, CUSTOMER_DATABASE

def test_agent_responses():
    """Test the agent with predefined banking queries."""

    client = Anthropic()

    # Test queries covering all major banking features
    test_cases = [
        {
            "description": "Account Balance Inquiry",
            "query": "Hi, I'd like to check my account balance. My customer ID is C001."
        },
        {
            "description": "Branch Timings",
            "query": "What are your branch opening hours?"
        },
        {
            "description": "ATM Location",
            "query": "Where can I find an ATM near me?"
        },
        {
            "description": "Credit Card Information",
            "query": "When is my credit card bill due?"
        },
        {
            "description": "Loan Products",
            "query": "Can you tell me about your loan products?"
        },
        {
            "description": "Complaint Registration",
            "query": "I'd like to register a complaint about incorrect charges."
        },
    ]

    print("=" * 70)
    print("BANKING SUPPORT AI AGENT - TEST SUITE")
    print("=" * 70)
    print(f"\nRunning {len(test_cases)} test cases...\n")

    passed = 0
    failed = 0

    for i, test in enumerate(test_cases, 1):
        print(f"Test {i}: {test['description']}")
        print("-" * 70)
        print(f"Query: {test['query']}")

        try:
            # Create a new conversation for each test
            conversation = [
                {"role": "user", "content": test['query']}
            ]

            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=512,
                system=BANKING_SYSTEM_PROMPT,
                messages=conversation
            )

            assistant_response = response.content[0].text

            # Check if response is meaningful (not empty or error)
            if len(assistant_response) > 20:
                print(f"✅ Response: {assistant_response[:200]}...")
                passed += 1
            else:
                print(f"❌ Response too short: {assistant_response}")
                failed += 1

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            failed += 1

        print()

    # Summary
    print("=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Total Tests: {len(test_cases)}")
    print(f"Passed: {passed} ✅")
    print(f"Failed: {failed} ❌")
    print(f"Success Rate: {(passed/len(test_cases))*100:.1f}%")

    if failed == 0:
        print("\n🎉 All tests passed! Agent is ready for use.")
        return 0
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please review.")
        return 1

def verify_setup():
    """Verify that all required files and configurations are present."""

    print("=" * 70)
    print("SETUP VERIFICATION")
    print("=" * 70)

    checks = []

    # Check for required files
    required_files = [
        "banking_agent.py",
        "requirements.txt",
        ".env.example",
        "CLAUDE.md"
    ]

    print("\nChecking required files...")
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
            checks.append(True)
        else:
            print(f"❌ {file} - MISSING")
            checks.append(False)
            all_present = False

    # Check for .env file
    print("\nChecking environment configuration...")
    if os.path.exists(".env"):
        print("✅ .env file exists")
        checks.append(True)
    else:
        print("⚠️  .env file not found (run: cp .env.example .env)")
        checks.append(False)

    # Check for Anthropic API key
    print("\nChecking API key...")
    if os.getenv("ANTHROPIC_API_KEY"):
        print("✅ ANTHROPIC_API_KEY is set")
        checks.append(True)
    else:
        print("❌ ANTHROPIC_API_KEY not set in environment")
        checks.append(False)

    # Check mock database
    print("\nChecking mock database...")
    if CUSTOMER_DATABASE and len(CUSTOMER_DATABASE) > 0:
        print(f"✅ Mock database loaded ({len(CUSTOMER_DATABASE)} customers)")
        checks.append(True)
    else:
        print("❌ Mock database is empty")
        checks.append(False)

    # Summary
    print("\n" + "=" * 70)
    if all(checks):
        print("✅ All checks passed! Ready to run tests.")
        return True
    else:
        print(f"⚠️  {sum(1 for c in checks if not c)} check(s) failed. Please fix before testing.")
        return False

def main():
    """Run verification and tests."""

    # First verify setup
    if not verify_setup():
        print("\nSetup issues detected. Aborting tests.")
        return 1

    print("\n")

    # Then run tests
    return test_agent_responses()

if __name__ == "__main__":
    sys.exit(main())
