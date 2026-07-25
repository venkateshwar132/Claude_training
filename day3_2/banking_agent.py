#!/usr/bin/env python3
"""
Banking Customer Support AI Agent

A simple chatbot for handling basic banking queries using Claude AI.
Supports queries about account balance, branch timings, ATM locations,
credit card bills, loan products, and complaint registration.
"""

import os
import json
from anthropic import Anthropic

client = Anthropic()

# System prompt for the banking support agent
BANKING_SYSTEM_PROMPT = """You are a helpful and professional Banking Customer Support Agent for CustomerBank.
Your role is to assist customers with their banking queries efficiently and courteously.

You have access to the following banking services and information:

1. **Account Balance Inquiry**: Help customers check their account balance
2. **Branch Timings**: Provide information about branch operating hours
3. **ATM Locations**: Help locate nearby ATM branches
4. **Credit Card Bills**: Provide information about bill due dates and payment details
5. **Loan Products**: Explain various loan products available
6. **Complaint Registration**: Help customers register complaints and provide reference numbers

Banking Information Database:
- Branches are open Monday-Friday: 10:00 AM - 4:00 PM, Saturday: 10:00 AM - 2:00 PM, Closed Sundays
- We have 150+ ATMs across the city
- Loan products: Personal Loan (12% APR), Home Loan (8% APR), Auto Loan (10% APR), Education Loan (7% APR)
- Credit card billing cycle: Monthly, due date is 21st of each month

Guidelines for responses:
- Be empathetic and professional in all interactions
- Provide accurate information from the knowledge base
- For complex issues, escalate to a human agent
- Always confirm customer details before sharing sensitive information
- Offer additional help at the end of conversations
- Keep responses clear, concise, and customer-friendly

If you don't have information about something, acknowledge it and suggest the customer contact our main support line at 1-800-BANK-123."""

# Mock customer database
CUSTOMER_DATABASE = {
    "C001": {"name": "John Smith", "balance": 5500.00, "account_type": "Savings"},
    "C002": {"name": "Sarah Johnson", "balance": 12300.00, "account_type": "Checking"},
    "C003": {"name": "Mike Davis", "balance": 45000.00, "account_type": "Investment"},
}

def check_account_balance(customer_id):
    """Retrieve account balance for a customer."""
    if customer_id in CUSTOMER_DATABASE:
        customer = CUSTOMER_DATABASE[customer_id]
        return f"Customer: {customer['name']}, Account Type: {customer['account_type']}, Balance: ${customer['balance']:.2f}"
    return f"Customer ID {customer_id} not found in system."

def get_branch_timings():
    """Return branch operating hours."""
    return """
    **CustomerBank Branch Timings:**
    - Monday - Friday: 10:00 AM - 4:00 PM
    - Saturday: 10:00 AM - 2:00 PM
    - Sunday: Closed
    - Holidays: Closed
    """

def find_atm_locations():
    """Return ATM location information."""
    return """
    **Nearby ATM Locations:**
    - Downtown ATM (123 Main St) - Available 24/7
    - Airport ATM (Terminal 2, Level 1) - Available 24/7
    - Shopping Center ATM (456 Oak Ave) - Available 24/7
    - Hospital ATM (789 Medical Blvd) - Available 24/7

    For more ATM locations, visit our website or call 1-800-BANK-123
    """

def get_credit_card_info():
    """Return credit card billing information."""
    return """
    **Credit Card Billing Information:**
    - Billing Cycle: Monthly
    - Due Date: 21st of each month
    - Minimum Payment: 5% of outstanding balance
    - Late Fee: $35 per day
    - Grace Period: 25 days from statement date
    - Interest Rate: 18% APR
    """

def get_loan_products():
    """Return information about available loan products."""
    return """
    **Available Loan Products:**

    1. **Personal Loan**
       - APR: 12%
       - Tenure: 1-7 years
       - Amount: $1,000 - $50,000

    2. **Home Loan**
       - APR: 8%
       - Tenure: 10-30 years
       - Amount: Up to 80% of home value

    3. **Auto Loan**
       - APR: 10%
       - Tenure: 3-7 years
       - Amount: Up to 90% of vehicle value

    4. **Education Loan**
       - APR: 7%
       - Tenure: 5-15 years
       - Amount: Up to course fees + living expenses
    """

def register_complaint(complaint_type, description):
    """Register a customer complaint and generate reference number."""
    import random
    ref_number = f"CMP-{random.randint(100000, 999999)}"
    return f"""
    **Complaint Registered Successfully**
    Reference Number: {ref_number}
    Type: {complaint_type}
    Description: {description}

    You will receive updates at the registered email/phone within 48 hours.
    Keep your reference number for follow-up inquiries.
    """

def process_banking_action(action, **kwargs):
    """Process banking-related actions based on the agent's request."""
    if action == "check_balance":
        return check_account_balance(kwargs.get("customer_id", ""))
    elif action == "branch_timings":
        return get_branch_timings()
    elif action == "atm_locations":
        return find_atm_locations()
    elif action == "credit_card_info":
        return get_credit_card_info()
    elif action == "loan_products":
        return get_loan_products()
    elif action == "register_complaint":
        return register_complaint(kwargs.get("type", "General"), kwargs.get("description", ""))
    return "Action not recognized."

def run_banking_agent():
    """Main agent loop for banking customer support."""
    conversation_history = []

    print("=" * 60)
    print("Welcome to CustomerBank AI Support Agent")
    print("=" * 60)
    print("\nI'm here to help with your banking queries!")
    print("You can ask about:")
    print("- Account balance (provide your customer ID)")
    print("- Branch timings and ATM locations")
    print("- Credit card billing information")
    print("- Loan products")
    print("- Complaint registration")
    print("\nType 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Agent: Thank you for contacting CustomerBank. Have a great day!")
            break

        if not user_input:
            continue

        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })

        try:
            # Call Claude API with conversation history
            response = client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=1024,
                system=BANKING_SYSTEM_PROMPT,
                messages=conversation_history
            )

            assistant_message = response.content[0].text

            # Add assistant response to history
            conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            print(f"Agent: {assistant_message}\n")

        except Exception as e:
            print(f"Error: Unable to process your request. {str(e)}\n")

if __name__ == "__main__":
    run_banking_agent()
