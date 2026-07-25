#!/usr/bin/env python3
"""
Load Testing Runner for Banking Agent
Simulates concurrent users and generates performance metrics
"""

import concurrent.futures
import time
import requests
import json
import statistics
from datetime import datetime
from collections import defaultdict
import sys

class LoadTestRunner:
    def __init__(self, base_url="http://localhost:8501", num_users=50, duration=120):
        self.base_url = base_url
        self.num_users = num_users
        self.duration = duration
        self.results = {
            'dashboard_loads': [],
            'alert_generations': [],
            'customer_fetches': [],
            'metrics_fetches': [],
            'errors': [],
            'timestamps': []
        }
        self.start_time = None
        self.session = requests.Session()

    def run_user_session(self, user_id):
        """Simulate a single user session"""
        session_results = {
            'user_id': user_id,
            'requests': 0,
            'errors': 0,
            'response_times': []
        }

        elapsed = 0
        while elapsed < self.duration:
            try:
                # Task 1: Load Dashboard (40% of requests)
                if len(session_results['response_times']) % 10 < 4:
                    response, duration = self._make_request('GET', '/')
                    if response:
                        session_results['response_times'].append(duration)
                        self.results['dashboard_loads'].append(duration)

                # Task 2: Generate Alerts (40% of requests)
                elif len(session_results['response_times']) % 10 < 8:
                    payload = {
                        'customer_id': f'CUST{user_id:03d}',
                        'include_metrics': True
                    }
                    response, duration = self._make_request(
                        'POST',
                        '/api/generate-alerts',
                        json=payload
                    )
                    if response:
                        session_results['response_times'].append(duration)
                        self.results['alert_generations'].append(duration)

                # Task 3: Fetch Customers (10% of requests)
                elif len(session_results['response_times']) % 10 < 9:
                    response, duration = self._make_request('GET', '/api/customers')
                    if response:
                        session_results['response_times'].append(duration)
                        self.results['customer_fetches'].append(duration)

                # Task 4: Fetch Metrics (10% of requests)
                else:
                    response, duration = self._make_request('GET', '/api/metrics')
                    if response:
                        session_results['response_times'].append(duration)
                        self.results['metrics_fetches'].append(duration)

                session_results['requests'] += 1
                time.sleep(0.1)  # Small delay between requests
                elapsed = time.time() - self.start_time

            except Exception as e:
                session_results['errors'] += 1
                self.results['errors'].append(str(e))
                elapsed = time.time() - self.start_time

        return session_results

    def _make_request(self, method, endpoint, **kwargs):
        """Make HTTP request and measure response time"""
        try:
            url = f"{self.base_url}{endpoint}"
            start = time.time()

            if method == 'GET':
                response = self.session.get(url, timeout=5)
            elif method == 'POST':
                response = self.session.post(url, timeout=5, **kwargs)
            else:
                return None, 0

            duration = (time.time() - start) * 1000
            return response if response.status_code < 400 else None, duration

        except Exception as e:
            self.results['errors'].append(f"{method} {endpoint}: {str(e)}")
            return None, 0

    def run_load_test(self):
        """Execute load test with multiple concurrent users"""
        print(f"\n{'='*70}")
        print(f"🚀 LOAD TEST CONFIGURATION")
        print(f"{'='*70}")
        print(f"Base URL:        {self.base_url}")
        print(f"Number of Users: {self.num_users}")
        print(f"Duration:        {self.duration}s")
        print(f"Start Time:      {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}\n")

        self.start_time = time.time()

        # Run concurrent user sessions
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.num_users) as executor:
            futures = [
                executor.submit(self.run_user_session, user_id)
                for user_id in range(self.num_users)
            ]

            completed = 0
            for future in concurrent.futures.as_completed(futures):
                try:
                    future.result()
                    completed += 1
                    progress = (completed / self.num_users) * 100
                    print(f"\r📊 Progress: {progress:.1f}% ({completed}/{self.num_users} users)", end='')
                except Exception as e:
                    print(f"Error in user session: {e}")

        print(f"\n✅ Load test completed!\n")
        return self.generate_report()

    def generate_report(self):
        """Generate comprehensive load test report"""
        total_time = time.time() - self.start_time

        report = {
            'summary': {
                'timestamp': datetime.now().isoformat(),
                'total_duration_seconds': total_time,
                'num_users': self.num_users,
                'total_requests': sum(len(v) for v in [
                    self.results['dashboard_loads'],
                    self.results['alert_generations'],
                    self.results['customer_fetches'],
                    self.results['metrics_fetches']
                ]),
                'total_errors': len(self.results['errors']),
            },
            'response_times': {
                'dashboard': self._calculate_stats(self.results['dashboard_loads']),
                'alert_generation': self._calculate_stats(self.results['alert_generations']),
                'customer_fetch': self._calculate_stats(self.results['customer_fetches']),
                'metrics_fetch': self._calculate_stats(self.results['metrics_fetches']),
            },
            'throughput': {
                'requests_per_second': report['summary']['total_requests'] / total_time if total_time > 0 else 0,
                'dashboard_loads_per_sec': len(self.results['dashboard_loads']) / total_time if total_time > 0 else 0,
                'alerts_per_sec': len(self.results['alert_generations']) / total_time if total_time > 0 else 0,
            },
            'errors': {
                'total': len(self.results['errors']),
                'error_rate': len(self.results['errors']) / max(report['summary']['total_requests'], 1),
            }
        }

        # Fix circular reference
        report['summary']['throughput'] = report['throughput']

        self._print_report(report)
        self._save_report(report)

        return report

    def _calculate_stats(self, times):
        """Calculate statistics for response times"""
        if not times:
            return {
                'min': 0,
                'max': 0,
                'mean': 0,
                'median': 0,
                'p95': 0,
                'p99': 0,
                'count': 0,
                'status': '⚠️  No data'
            }

        sorted_times = sorted(times)
        count = len(sorted_times)
        p95_idx = int(count * 0.95)
        p99_idx = int(count * 0.99)

        return {
            'min': round(min(sorted_times), 2),
            'max': round(max(sorted_times), 2),
            'mean': round(statistics.mean(sorted_times), 2),
            'median': round(statistics.median(sorted_times), 2),
            'p95': round(sorted_times[p95_idx], 2),
            'p99': round(sorted_times[p99_idx], 2),
            'count': count,
            'status': '✅ PASS' if sorted_times[p95_idx] < 500 else '⚠️  WARN' if sorted_times[p95_idx] < 1000 else '❌ FAIL'
        }

    def _print_report(self, report):
        """Print formatted load test report"""
        print(f"\n{'='*70}")
        print(f"📊 LOAD TEST RESULTS SUMMARY")
        print(f"{'='*70}\n")

        summary = report['summary']
        print(f"Execution Summary:")
        print(f"  Total Duration:      {summary['total_duration_seconds']:.2f}s")
        print(f"  Total Users:         {summary['num_users']}")
        print(f"  Total Requests:      {summary['total_requests']}")
        print(f"  Total Errors:        {summary['total_errors']}")
        print(f"  Error Rate:          {(summary['total_errors']/max(summary['total_requests'], 1)*100):.2f}%")
        print(f"\nThroughput:")
        print(f"  Requests/s (RPS):    {summary['throughput']['requests_per_second']:.2f}")
        print(f"  Dashboard Loads/s:   {summary['throughput']['dashboard_loads_per_sec']:.2f}")
        print(f"  Alerts Generated/s:  {summary['throughput']['alerts_per_sec']:.2f}")

        print(f"\nResponse Times (milliseconds):")
        for endpoint, stats in report['response_times'].items():
            print(f"\n  {endpoint.upper()}:")
            print(f"    Min:        {stats['min']} ms")
            print(f"    Max:        {stats['max']} ms")
            print(f"    Mean:       {stats['mean']} ms")
            print(f"    Median:     {stats['median']} ms")
            print(f"    P95:        {stats['p95']} ms {stats['status']}")
            print(f"    P99:        {stats['p99']} ms")
            print(f"    Requests:   {stats['count']}")

        print(f"\n{'='*70}\n")

    def _save_report(self, report):
        """Save load test report to JSON file"""
        with open('load-test-results.json', 'w') as f:
            json.dump(report, f, indent=2, default=str)
        print(f"✅ Report saved to: load-test-results.json\n")


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Load Test Banking Agent Dashboard')
    parser.add_argument('--url', default='http://localhost:8501', help='Base URL of the dashboard')
    parser.add_argument('--users', type=int, default=50, help='Number of concurrent users')
    parser.add_argument('--duration', type=int, default=120, help='Test duration in seconds')

    args = parser.parse_args()

    runner = LoadTestRunner(
        base_url=args.url,
        num_users=args.users,
        duration=args.duration
    )

    try:
        runner.run_load_test()
    except KeyboardInterrupt:
        print("\n\n❌ Load test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Load test failed: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
