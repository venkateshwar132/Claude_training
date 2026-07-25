"""
Example script demonstrating alert generation without the UI.
Run this to see sample output: python3 example_alerts.py
"""

from banking_agent import generate_sample_customers, generate_alerts, get_alert_summary_stats
from datetime import datetime


def print_customer_report(customer):
    """Print a detailed alert report for a customer to console."""

    print("\n" + "="*70)
    print(f"  BANKING ALERT REPORT - {customer.name}")
    print("="*70)
    print(f"Customer ID: {customer.customer_id}")
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    # Account Overview
    print("\n📊 ACCOUNT OVERVIEW")
    print("-" * 70)
    print(f"  Current Balance:        ₹{customer.account_balance:>12,.0f}")
    print(f"  Monthly EMI:            ₹{customer.monthly_emi:>12,.0f} (Due on {customer.emi_due_date}th)")
    print(f"  CC Limit:               ₹{customer.credit_card_limit:>12,.0f}")
    print(f"  CC Used:                ₹{customer.credit_card_used:>12,.0f} " +
          f"({(customer.credit_card_used/customer.credit_card_limit)*100:.1f}%)")
    print(f"  Salary Credit Date:     {customer.salary_credit_date}th of month")
    print(f"  CC Due Date:            {customer.cc_due_date}th of month")

    # Generate and display alerts
    print("\n🔔 GENERATED ALERTS")
    print("-" * 70)

    alerts = generate_alerts(customer)
    summary = get_alert_summary_stats(alerts)

    # Priority: sort Urgent first, then Warning, then Info
    category_priority = {"Urgent": 0, "Warning": 1, "Info": 2}
    alerts_sorted = sorted(alerts, key=lambda x: category_priority.get(x.category, 3))

    # Alert Summary
    print(f"\n  Summary: {summary['total']} total alerts")
    print(f"    🔴 Urgent:  {summary['urgent']}")
    print(f"    🟠 Warning: {summary['warning']}")
    print(f"    🔵 Info:    {summary['info']}")

    # Detailed Alerts
    if len(alerts_sorted) == 0:
        print("\n  ✅ No alerts - Your finances look good!")
    else:
        print("\n  Detailed Alerts:")
        for idx, alert in enumerate(alerts_sorted, 1):
            # Format alert with proper indentation
            lines = alert.message.split('\n')
            print(f"\n    {idx}. {lines[0]}")
            for line in lines[1:]:
                print(f"       {line}")

            # Show additional details if available
            if alert.amount > 0:
                print(f"       Amount: ₹{alert.amount:,.0f}")
            if alert.days_until > 0:
                plural = "day" if alert.days_until == 1 else "days"
                print(f"       Time: {alert.days_until} {plural}")

    # Recent Transactions
    print("\n💳 RECENT TRANSACTIONS")
    print("-" * 70)
    for txn in customer.recent_transactions:
        direction = "↓" if txn["type"] == "debit" else "↑"
        print(f"  {txn['date']} | {direction} {txn['description']:<20} | ₹{txn['amount']:>10,.0f}")

    print("\n" + "="*70 + "\n")


def main():
    """Generate and display alerts for all sample customers."""

    print("\n" + "🏦 SMART BANKING NOTIFICATION AI AGENT - CONSOLE REPORT 🏦".center(70))

    # Load sample customers
    customers = generate_sample_customers()

    # Generate reports for all customers
    for customer in customers:
        print_customer_report(customer)

    # Summary comparison across all customers
    print("\n" + "📈 COMPARATIVE ANALYSIS".center(70))
    print("="*70)

    print(f"\n{'Customer Name':<20} {'Balance':<15} {'Alerts':<10} {'Risk Level':<15}")
    print("-" * 70)

    for customer in customers:
        alerts = generate_alerts(customer)
        summary = get_alert_summary_stats(alerts)

        # Determine risk level based on alerts
        urgent_count = summary['urgent']
        if urgent_count >= 2:
            risk_level = "🔴 CRITICAL"
        elif urgent_count == 1:
            risk_level = "🟠 HIGH"
        elif summary['warning'] > 1:
            risk_level = "🟡 MEDIUM"
        else:
            risk_level = "🟢 LOW"

        print(f"{customer.name:<20} ₹{customer.account_balance:>13,.0f} "
              f"{summary['total']:>9} {risk_level:<15}")

    print("="*70)


if __name__ == "__main__":
    main()
    print("\nTo run the interactive dashboard, execute: streamlit run app.py")
