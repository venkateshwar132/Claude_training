# Graph Report - .  (2026-07-25)

## Corpus Check
- Large corpus: 91 files · ~1,103,238 words. Semantic extraction will be expensive (many Claude tokens). Consider running on a subfolder.

## Summary
- 366 nodes · 535 edges · 37 communities (18 shown, 19 thin omitted)
- Extraction: 74% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 20 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Alert Rules & Monitoring
- Alert Rules & Monitoring
- Alert Rules & Monitoring
- Deployment & Infrastructure
- Alert Rules & Monitoring
- Alert Rules & Monitoring
- Alert Rules & Monitoring
- Testing & Performance
- Alert Rules & Monitoring
- System Component 9
- System Component 10
- Deployment & Infrastructure
- Observability & Telemetry
- Dashboard & UI Components
- Governance & Compliance
- Testing & Performance
- System Component 16
- System Component 17
- System Component 18
- Deployment & Infrastructure
- Governance & Compliance
- System Component 22
- System Component 23
- System Component 24
- Observability & Telemetry
- System Component 26
- System Component 27
- System Component 28
- Dashboard & UI Components
- System Component 30
- System Component 31
- System Component 32
- Testing & Performance
- System Component 34
- System Component 35
- System Component 36

## God Nodes (most connected - your core abstractions)
1. `generate_alerts()` - 21 edges
2. `execute_tool()` - 19 edges
3. `CustomerAccount` - 18 edges
4. `generate_sample_customers()` - 18 edges
5. `Alert` - 17 edges
6. `get_alert_summary_stats()` - 14 edges
7. `MetricsStore` - 13 edges
8. `BankingAgentTools` - 13 edges
9. `LoadTestRunner` - 10 edges
10. `DeploymentHandler` - 9 edges

## Surprising Connections (you probably didn't know these)
- `generate_alerts_instrumented()` --references--> `Alert`  [EXTRACTED]
  banking_agent_instrumented.py → banking_agent.py
- `AlertModel` --uses--> `Alert`  [INFERRED]
  mcp_adapters.py → banking_agent.py
- `AlertRuleModel` --uses--> `Alert`  [INFERRED]
  mcp_adapters.py → banking_agent.py
- `AlertStatsModel` --uses--> `Alert`  [INFERRED]
  mcp_adapters.py → banking_agent.py
- `Config` --uses--> `Alert`  [INFERRED]
  mcp_adapters.py → banking_agent.py

## Import Cycles
- None detected.

## Communities (37 total, 19 thin omitted)

### Community 0 - "Alert Rules & Monitoring"
Cohesion: 0.11
Nodes (26): color_category(), display_alert_card(), Streamlit Dashboard for Smart Banking Notification AI Agent Displays banking ale, Return color badge HTML for alert category., Display a single alert as a formatted card., generate_alerts(), generate_sample_customers(), get_alert_summary_stats() (+18 more)

### Community 1 - "Alert Rules & Monitoring"
Cohesion: 0.13
Nodes (30): Alert, CustomerAccount, Represents a single banking alert with category and message., Stores customer account and transaction information., BaseModel, alert_to_model(), AlertModel, AlertRuleModel (+22 more)

### Community 2 - "Alert Rules & Monitoring"
Cohesion: 0.09
Nodes (32): Rule 1: Low Balance Monitoring, Rule 2: EMI Payment Reminder, Rule 3: Credit Card Bill Reminder, Rule 4: High Spending Alert, Rule 5: Salary Credit Notification, Rule 6: Credit Card Utilization Warning, Rule 7: Insufficient Funds Warning, Alert Generation Engine (Core) (+24 more)

### Community 3 - "Deployment & Infrastructure"
Cohesion: 0.09
Nodes (28): OTEL_ENABLED Flag, OTEL Exporter Endpoint (localhost:4317), Grafana Dashboard (Port 3000), Docker Deployment, Kubernetes Deployment, Local Deployment, Local Deployment (No Docker), Backend Agent (AGENT-002) (+20 more)

### Community 4 - "Alert Rules & Monitoring"
Cohesion: 0.09
Nodes (24): Alert Filtering Agent, Alert Generation Engine, Analytics & Feedback Agent, Data Enrichment Agent, Data Ingestion Agent, Data Validation Agent, Alert Deduplication Agent, Multi-Channel Delivery Agent (+16 more)

### Community 5 - "Alert Rules & Monitoring"
Cohesion: 0.12
Nodes (20): api_alerts(), api_alerts_customer(), api_customers(), api_metrics(), api_rules(), api_stats(), api_status(), dashboard() (+12 more)

### Community 6 - "Alert Rules & Monitoring"
Cohesion: 0.15
Nodes (18): _extract_rule_number(), generate_alerts_instrumented(), generate_dashboard_data_instrumented(), get_sample_customers_instrumented(), Instrumented version of banking_agent with OpenTelemetry metrics and traces. Wra, Instrumented version of generate_sample_customers.      Returns:         List of, Generate complete dashboard data with observability tracking.      Returns:, Extract rule identifier from alert message. (+10 more)

### Community 7 - "Testing & Performance"
Cohesion: 0.16
Nodes (9): LoadTestRunner, main(), Execute load test with multiple concurrent users, Generate comprehensive load test report, Calculate statistics for response times, Print formatted load test report, Save load test report to JSON file, Simulate a single user session (+1 more)

### Community 8 - "Alert Rules & Monitoring"
Cohesion: 0.12
Nodes (10): FastHttpUser, BankingAgentUser, on_test_stop(), Locust Load Testing Script for Banking Agent Dashboard Tests dashboard performan, Setup phase - runs once per user, Load main dashboard - 3x weight, Generate alerts for customer - 2x weight, Fetch customer data - 2x weight (+2 more)

### Community 9 - "System Component 9"
Cohesion: 0.19
Nodes (10): main(), MCPClient, Any, Clean up server process., CLI for testing MCP tools., Test client for MCP server., Initialize MCP client., Send JSON-RPC 2.0 request to MCP server via stdin/stdout.          Args: (+2 more)

### Community 10 - "System Component 10"
Cohesion: 0.17
Nodes (10): main(), MCPServer, Any, Run MCP server - read from stdin, write to stdout.         Implements stdio tran, Entry point for MCP server., Smart Banking Notification AI Agent MCP Server., Initialize MCP server., Handle tool call request.          Args:             tool_name: Name of the tool (+2 more)

### Community 11 - "Deployment & Infrastructure"
Cohesion: 0.18
Nodes (9): DeploymentHandler, HTTP request handler for deployment server, Generate dashboard information page, Generate system status JSON, Convert markdown to basic HTML, Start both documentation and Streamlit servers, Generate documentation index page, start_servers() (+1 more)

### Community 12 - "Observability & Telemetry"
Cohesion: 0.21
Nodes (5): create_app(), generate_sample_telemetry(), main(), MetricsStore, Generate sample telemetry data from banking agent

### Community 13 - "Dashboard & UI Components"
Cohesion: 0.22
Nodes (12): create_performance_gauge(), create_response_time_chart(), create_status_table(), create_throughput_chart(), load_results(), main(), Load Test Results Dashboard Visualization Displays load test metrics in Streamli, Create performance gauge chart (+4 more)

### Community 14 - "Governance & Compliance"
Cohesion: 0.18
Nodes (11): RBI DPSS Compliance, Change Management Policy (P-001), Governance Council, Data Policy (P-004), Security Policy (P-002), beforeCommit Hook (Security Scanning), Governance Implementation (5 Phases), Secret Scanning (beforeCommit Hook) (+3 more)

### Community 15 - "Testing & Performance"
Cohesion: 0.29
Nodes (7): activeUsers, errorRate, generationTime, handleSummary(), options, textSummary(), throughput

### Community 17 - "System Component 17"
Cohesion: 0.50
Nodes (3): get_thresholds(), Configuration file for Smart Banking Notification AI Agent. Centralize all alert, Return all alert thresholds as a dictionary.

## Knowledge Gaps
- **7 isolated node(s):** `errorRate`, `generationTime`, `throughput`, `activeUsers`, `options` (+2 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `generate_alerts()` connect `Alert Rules & Monitoring` to `Alert Rules & Monitoring`, `Alert Rules & Monitoring`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Why does `execute_tool()` connect `Alert Rules & Monitoring` to `Alert Rules & Monitoring`, `Alert Rules & Monitoring`, `System Component 10`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Why does `generate_dashboard_data_instrumented()` connect `Alert Rules & Monitoring` to `Alert Rules & Monitoring`, `Observability & Telemetry`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `CustomerAccount` (e.g. with `AlertModel` and `AlertRuleModel`) actually correct?**
  _`CustomerAccount` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Are the 8 inferred relationships involving `Alert` (e.g. with `AlertModel` and `AlertRuleModel`) actually correct?**
  _`Alert` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `errorRate`, `generationTime`, `throughput` to the rest of the system?**
  _7 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Alert Rules & Monitoring` be split into smaller, more focused modules?**
  _Cohesion score 0.1066066066066066 - nodes in this community are weakly interconnected._