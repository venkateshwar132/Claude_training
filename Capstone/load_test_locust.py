"""
Locust Load Testing Script for Banking Agent Dashboard
Tests dashboard performance under varying load conditions
"""

from locust import HttpUser, task, between, events
from locust.contrib.fasthttp import FastHttpUser
import json
import os
import time
from datetime import datetime

class BankingAgentUser(FastHttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        """Setup phase - runs once per user"""
        self.results = {
            'requests': 0,
            'errors': 0,
            'start_time': datetime.now(),
            'response_times': []
        }

    @task(3)
    def load_dashboard(self):
        """Load main dashboard - 3x weight"""
        start = time.time()
        response = self.client.get("/", name="Dashboard Main")
        duration = (time.time() - start) * 1000

        self.results['response_times'].append(duration)
        if response.status_code != 200:
            self.results['errors'] += 1
        self.results['requests'] += 1

    @task(2)
    def get_alerts(self):
        """Generate alerts for customer - 2x weight"""
        start = time.time()
        payload = {
            'customer_id': 'CUST001',
            'include_metrics': True
        }
        response = self.client.post(
            "/api/generate-alerts",
            json=payload,
            name="Alert Generation"
        )
        duration = (time.time() - start) * 1000

        self.results['response_times'].append(duration)
        if response.status_code != 200:
            self.results['errors'] += 1
        self.results['requests'] += 1

    @task(2)
    def get_customers(self):
        """Fetch customer data - 2x weight"""
        start = time.time()
        response = self.client.get("/api/customers", name="Customer Data")
        duration = (time.time() - start) * 1000

        self.results['response_times'].append(duration)
        if response.status_code != 200:
            self.results['errors'] += 1
        self.results['requests'] += 1

    @task(1)
    def get_metrics(self):
        """Fetch system metrics - 1x weight"""
        start = time.time()
        response = self.client.get("/api/metrics", name="System Metrics")
        duration = (time.time() - start) * 1000

        self.results['response_times'].append(duration)
        if response.status_code != 200:
            self.results['errors'] += 1
        self.results['requests'] += 1


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    """Save test results when test stops"""
    results = {
        'tests': [],
        'timestamp': datetime.now().isoformat(),
        'total_requests': 0,
        'total_errors': 0,
    }

    for user in environment.runner.locusts:
        if hasattr(user, 'results'):
            results['tests'].append(user.results)
            results['total_requests'] += user.results['requests']
            results['total_errors'] += user.results['errors']

    # Save to file
    with open('load-test-locust-results.json', 'w') as f:
        json.dump(results, f, indent=2, default=str)

    print(f"\n✅ Load test completed!")
    print(f"   Total Requests: {results['total_requests']}")
    print(f"   Total Errors: {results['total_errors']}")
    print(f"   Results saved to: load-test-locust-results.json")
