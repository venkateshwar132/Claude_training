import http from 'k6/http';
import { check, group, sleep } from 'k6';
import { Rate, Trend, Gauge, Counter } from 'k6/metrics';

// Custom metrics
const errorRate = new Rate('errors');
const generationTime = new Trend('generation_time');
const throughput = new Counter('requests');
const activeUsers = new Gauge('active_users');

// Configuration
export const options = {
  stages: [
    { duration: '30s', target: 10 },    // Ramp up to 10 users
    { duration: '1m', target: 50 },     // Ramp up to 50 users
    { duration: '2m', target: 100 },    // Peak load with 100 users
    { duration: '1m', target: 50 },     // Ramp down to 50 users
    { duration: '30s', target: 0 },     // Ramp down to 0 users
  ],
  thresholds: {
    'http_req_duration': ['p(95)<500', 'p(99)<1000'],
    'errors': ['rate<0.1'],
  },
};

const BASE_URL = 'http://localhost:8501';

export default function () {
  activeUsers.add(__VU);

  // Test 1: Dashboard Main Page Load
  group('Dashboard Page Load', function () {
    const response = http.get(BASE_URL);

    check(response, {
      'status is 200': (r) => r.status === 200,
      'page load < 2s': (r) => r.timings.duration < 2000,
      'page load < 1.5s': (r) => r.timings.duration < 1500,
    });

    generationTime.add(response.timings.duration);
    throughput.add(1);
    errorRate.add(response.status !== 200);

    sleep(1);
  });

  // Test 2: API - Generate Alerts
  group('Alert Generation API', function () {
    const payload = {
      customer_id: 'CUST001',
      include_metrics: true,
    };

    const response = http.post(`${BASE_URL}/api/generate-alerts`, JSON.stringify(payload), {
      headers: { 'Content-Type': 'application/json' },
    });

    check(response, {
      'alert generation status 200': (r) => r.status === 200,
      'generation time < 500ms': (r) => r.timings.duration < 500,
      'generation time < 300ms': (r) => r.timings.duration < 300,
      'response has alerts': (r) => r.body.includes('alerts'),
    });

    generationTime.add(response.timings.duration);
    throughput.add(1);
    errorRate.add(response.status !== 200);

    sleep(0.5);
  });

  // Test 3: Customer Data Retrieval
  group('Customer Data API', function () {
    const response = http.get(`${BASE_URL}/api/customers`);

    check(response, {
      'status is 200': (r) => r.status === 200,
      'response time < 500ms': (r) => r.timings.duration < 500,
      'has customer data': (r) => r.body.includes('customer'),
    });

    generationTime.add(response.timings.duration);
    throughput.add(1);
    errorRate.add(response.status !== 200);

    sleep(0.5);
  });

  // Test 4: Metrics Retrieval
  group('Metrics API', function () {
    const response = http.get(`${BASE_URL}/api/metrics`);

    check(response, {
      'status is 200': (r) => r.status === 200,
      'metrics response < 500ms': (r) => r.timings.duration < 500,
    });

    generationTime.add(response.timings.duration);
    throughput.add(1);
    errorRate.add(response.status !== 200);

    sleep(0.5);
  });

  sleep(1);
}

export function handleSummary(data) {
  return {
    'stdout': textSummary(data, { indent: ' ', enableColors: true }),
    'load-test-results.json': JSON.stringify(data),
  };
}

function textSummary(data, options) {
  let summary = '\n\n=== Load Test Results Summary ===\n\n';
  summary += `Total Requests: ${data.metrics.requests?.values?.count || 0}\n`;
  summary += `Total Errors: ${data.metrics.errors?.values?.rate || 0}\n`;
  summary += `P95 Response Time: ${data.metrics.http_req_duration?.values['p(95)'] || 'N/A'}ms\n`;
  return summary;
}
