# Agent Architecture - Smart Banking Notification AI Agent

**Document Purpose:** Define the multi-agent system design, component interactions, and data flows  
**Target Audience:** Developers, architects, system designers  
**Last Updated:** 2026-07-25

---

## **1. SYSTEM OVERVIEW**

### **1.1 Architecture Vision**

The Smart Banking Notification AI Agent uses a **modular, event-driven, multi-agent architecture** where specialized agents handle distinct responsibilities. Each agent is autonomous, focused, and communicates through well-defined interfaces.

```
┌─────────────────────────────────────────────────────────────┐
│                    CUSTOMER DATA LAYER                       │
│  (Banking API / Database - Real customer financial data)    │
└────────────────────┬────────────────────────────────────────┘
                     │
     ┌───────────────┼───────────────┐
     │               │               │
     ▼               ▼               ▼
┌──────────────┐┌──────────────┐┌──────────────┐
│   Data       ││   Data       ││   Data       │
│  Ingestion   ││  Validation  ││  Enrichment  │
│   Agent      ││   Agent      ││   Agent      │
└──────┬───────┘└──────┬───────┘└──────┬───────┘
       │                │                │
       └────────────────┼────────────────┘
                        ▼
              ┌──────────────────────┐
              │  Alert Generation    │
              │    Engine            │
              │  (Rule Evaluator)    │
              └──────────┬───────────┘
                         │
       ┌─────────────────┼─────────────────┐
       │                 │                 │
       ▼                 ▼                 ▼
  ┌────────────┐  ┌────────────┐  ┌────────────┐
  │ Filtering  │  │Prioritization│ │ Deduplication
  │  Agent     │  │   Agent    │  │   Agent
  └────┬───────┘  └────┬───────┘  └────┬───────┘
       │                │                │
       └────────────────┼────────────────┘
                        ▼
              ┌──────────────────────┐
              │  Alert Orchestration │
              │    (Scheduler)       │
              └──────────┬───────────┘
                         │
       ┌─────────────────┼─────────────────┐
       │                 │                 │
       ▼                 ▼                 ▼
  ┌────────────┐  ┌────────────┐  ┌────────────┐
  │  Delivery  │  │ Persistence│  │ Analytics &│
  │   Agent    │  │   Agent    │  │Feedback Ag.│
  │(Multi-ch.) │  │(Database)  │  │            │
  └────┬───────┘  └────┬───────┘  └────┬───────┘
       │                │                │
       └────────────────┼────────────────┘
                        ▼
        ┌───────────────────────────────┐
        │  CUSTOMER COMMUNICATION LAYER │
        │  (Push, SMS, Email, Web)      │
        └───────────────────────────────┘
```

---

## **2. AGENT DEFINITIONS**

### **2.1 Data Ingestion Agent**

**Purpose:** Fetch and normalize customer financial data from banking systems

**Responsibilities:**
- Connect to banking APIs/database
- Retrieve customer account information
- Validate data completeness
- Handle connection failures & retries
- Cache recent data fetches

**Inputs:**
- Customer ID list
- Connection parameters
- Batch query requests

**Outputs:**
- Normalized `CustomerAccount` objects
- Ingestion success/failure logs
- Data freshness timestamps

**Interfaces:**

```python
class DataIngestionAgent:
    def fetch_customer_data(customer_id: str) -> CustomerAccount
    def fetch_batch_customers(customer_ids: List[str]) -> List[CustomerAccount]
    def validate_data_completeness(data: Dict) -> ValidationResult
    def handle_connection_error(error: Exception) -> RetryStrategy
    def cache_customer_data(customer: CustomerAccount, ttl: int) -> None
```

**Configuration:**
- API endpoints & credentials
- Timeout thresholds
- Retry policy (exponential backoff)
- Cache TTL (time-to-live)
- Batch size limits

**Error Handling:**
- API connection timeouts → Retry (3x) with exponential backoff
- Invalid data format → Log & skip
- Missing required fields → Raise validation error
- Rate limiting → Implement queue-based retry

---

### **2.2 Data Validation Agent**

**Purpose:** Ensure data quality and detect anomalies before alert generation

**Responsibilities:**
- Validate data types and ranges
- Detect impossible values (negative balance, future dates)
- Identify missing critical fields
- Flag suspicious patterns
- Prepare sanitized data for downstream processing

**Inputs:**
- Raw customer data
- Validation rules & thresholds
- Historical patterns

**Outputs:**
- Sanitized customer data
- Validation report (warnings/errors)
- Anomaly flags

**Interfaces:**

```python
class DataValidationAgent:
    def validate_customer_data(data: CustomerAccount) -> ValidationReport
    def check_business_rules(data: CustomerAccount) -> RuleCheckResult
    def detect_anomalies(data: CustomerAccount, history: List[Dict]) -> AnomalyDetection
    def sanitize_data(data: CustomerAccount) -> SanitizedData
    def get_validation_metrics() -> ValidationMetrics
```

**Validation Rules:**
```
- Account balance: >= 0, <= credit_limit * 2
- EMI amount: > 0, <= 50% of average salary
- CC usage: >= 0, <= CC limit
- Dates: Valid day of month (1-31)
- Transaction amounts: > 0
- Credit card limit: > 0
```

**Anomaly Detection:**
- Sudden large transactions (3σ from mean)
- Unusual spending patterns
- Frequent overdrafts
- Multiple high-value transactions in short timeframe

---

### **2.3 Data Enrichment Agent**

**Purpose:** Add context and derived metrics to customer data

**Responsibilities:**
- Calculate financial metrics (ratios, trends)
- Historical analysis (previous behavior)
- Add temporal context (days until events)
- Compute spending velocity
- Enrich with market/demographic data

**Inputs:**
- Validated customer data
- Historical transaction data
- External data sources

**Outputs:**
- Enriched customer context
- Calculated metrics & ratios
- Trend indicators

**Interfaces:**

```python
class DataEnrichmentAgent:
    def calculate_financial_metrics(data: CustomerAccount) -> FinancialMetrics
    def compute_spending_patterns(transactions: List[Dict]) -> SpendingPattern
    def calculate_risk_score(data: CustomerAccount) -> float
    def add_temporal_context(data: CustomerAccount) -> TemporalContext
    def fetch_external_signals(customer_id: str) -> ExternalSignals
```

**Enrichment Examples:**
```python
# Calculate metrics
{
    "cc_utilization_ratio": 0.78,  # Usage / Limit
    "debt_to_income_ratio": 0.45,  # Monthly debt / monthly income
    "savings_rate": 0.22,          # (Income - Expenses) / Income
    "spending_velocity": 4500,     # Avg daily spend
    "balance_trend": "declining",  # Recent 30-day trend
}

# Risk indicators
{
    "default_risk": 0.25,          # ML-based risk score
    "trend": "worsening",          # Multi-month trajectory
    "anomaly_count": 2,            # Recent unusual patterns
}
```

---

### **2.4 Alert Generation Engine (Core)**

**Purpose:** Evaluate 7 smart rules and generate alerts

**Responsibilities:**
- Implement all 7 alert rules
- Apply rule logic against customer data
- Determine alert severity (Info/Warning/Urgent)
- Attach contextual metadata
- Return structured alert objects

**Alert Rules:**

| Rule # | Name | Trigger | Severity |
|--------|------|---------|----------|
| 1 | Low Balance | Balance < ₹10k (Urgent) / < ₹20k (Warning) | Info/Warning/Urgent |
| 2 | EMI Payment Reminder | Due date -5 days (Warning) / Today (Urgent) | Warning/Urgent |
| 3 | CC Bill Reminder | Due date -7 days (Warning) / Today (Urgent) | Warning/Urgent |
| 4 | High Spending | Recent spend > 50% of monthly EMI | Info |
| 5 | Salary Credit | Salary date -2 days | Info |
| 6 | High CC Utilization | Usage > 75% (Warning) / > 85% (Urgent) | Warning/Urgent |
| 7 | Insufficient Funds | Balance < 1.5× monthly EMI | Warning |

**Interfaces:**

```python
class AlertGenerationEngine:
    def evaluate_all_rules(customer: CustomerAccount, context: Context) -> List[Alert]
    def evaluate_rule(rule_id: int, customer: CustomerAccount) -> List[Alert]
    def apply_business_logic(alerts: List[Alert]) -> List[Alert]
    def calculate_alert_score(alert: Alert) -> float
    def get_rule_definitions() -> List[RuleDefinition]
```

**Rule Implementation Pattern:**

```python
def evaluate_rule_1_low_balance(customer: CustomerAccount) -> Alert:
    """Rule 1: Low Balance Monitoring"""
    if customer.account_balance < 10000:
        return Alert(
            category="Urgent",
            message=f"Critical low balance: ₹{customer.account_balance:,}",
            amount=customer.account_balance,
            rule_id=1,
            confidence=1.0
        )
    elif customer.account_balance < 20000:
        return Alert(
            category="Warning",
            message=f"Low balance: ₹{customer.account_balance:,}",
            amount=customer.account_balance,
            rule_id=1,
            confidence=0.9
        )
    return None
```

---

### **2.5 Alert Filtering Agent**

**Purpose:** Filter irrelevant alerts based on user preferences and frequency

**Responsibilities:**
- Apply user opt-in/opt-out preferences
- Implement alert fatigue mitigation
- Check throttling rules (max N alerts/day)
- Remove duplicate alerts (same type/customer in timeframe)
- Respect quiet hours

**Inputs:**
- Generated alerts
- User preferences
- Historical alert log
- Time context

**Outputs:**
- Filtered alert list
- Filtering decision log

**Interfaces:**

```python
class AlertFilteringAgent:
    def apply_user_preferences(alerts: List[Alert], preferences: UserPreferences) -> List[Alert]
    def check_throttle_limits(alerts: List[Alert], customer_id: str) -> List[Alert]
    def detect_duplicates(alerts: List[Alert]) -> List[Alert]
    def respect_quiet_hours(alerts: List[Alert], customer_id: str) -> List[Alert]
    def get_filter_metrics(customer_id: str) -> FilterMetrics
```

**Filtering Rules:**
```
- Opt-out alerts: Remove if user disabled
- Throttling: Max 3 alerts/day; consolidate if exceeded
- Duplicates: Same rule + customer + within 6 hours = skip newer
- Quiet hours: 10 PM - 7 AM (custom per user) = hold alerts
- Frequency: Don't repeat same alert within 24 hours
```

---

### **2.6 Alert Prioritization Agent**

**Purpose:** Rank alerts by urgency and actionability

**Responsibilities:**
- Score alerts based on severity and impact
- Rank alerts by importance
- Determine delivery priority
- Group related alerts
- Set time-sensitivity window

**Inputs:**
- Filtered alerts
- Customer context
- Business rules

**Outputs:**
- Prioritized alert list
- Priority scores
- Recommended action sequences

**Interfaces:**

```python
class AlertPrioritizationAgent:
    def score_alert(alert: Alert, context: CustomerContext) -> float
    def prioritize_alerts(alerts: List[Alert]) -> PrioritizedAlerts
    def group_related_alerts(alerts: List[Alert]) -> List[AlertGroup]
    def set_delivery_window(alert: Alert) -> TimeWindow
    def is_time_sensitive(alert: Alert) -> bool
```

**Priority Scoring Algorithm:**

```python
score = (
    severity_weight[alert.category] * 0.5 +
    impact_weight[alert.type] * 0.3 +
    urgency_factor[days_until_event] * 0.2
)

# Severity weights: Urgent=1.0, Warning=0.6, Info=0.3
# Impact weights: Payment=1.0, Spending=0.7, Balance=0.8
# Urgency: Today=1.0, Tomorrow=0.9, 5-days=0.5
```

---

### **2.7 Alert Deduplication Agent**

**Purpose:** Eliminate redundant alerts while preserving coverage

**Responsibilities:**
- Identify redundant alerts across time
- Merge similar alerts from multiple rules
- Consolidate related warnings
- Track deduplication decisions

**Inputs:**
- All generated alerts (pre-filter)
- Historical deduplication log
- Deduplication rules

**Outputs:**
- Deduplicated alert list
- Deduplication log

**Interfaces:**

```python
class DeduplicationAgent:
    def detect_duplicates(alerts: List[Alert]) -> DuplicateGroups
    def merge_similar_alerts(group: List[Alert]) -> Alert
    def consolidate_multi_rule_alerts(alerts: List[Alert]) -> List[Alert]
    def get_dedup_history(customer_id: str) -> DeduplicationLog
```

**Example Deduplication:**
```
Input: 
  - Alert 1: "Critical low balance: ₹9,500" (Rule 1)
  - Alert 2: "Balance may not cover EMI" (Rule 7)
  - Alert 3: "Insufficient funds warning" (Rule 7 duplicate)

Output:
  - Alert: "Critical situation: Low balance (₹9,500) won't cover EMI"
    (Merged from Rules 1, 7 with highest priority)
```

---

### **2.8 Alert Orchestration Agent (Scheduler)**

**Purpose:** Manage alert delivery timing and sequencing

**Responsibilities:**
- Schedule alert delivery (immediate, batch, delayed)
- Coordinate multi-step alert sequences
- Manage alert lifecycle (created → delivered → acknowledged)
- Handle delivery retries
- Track delivery status

**Inputs:**
- Prioritized alerts
- Customer communication preferences
- Operational schedules

**Outputs:**
- Delivery schedule
- Status tracking
- Delivery confirmations

**Interfaces:**

```python
class AlertOrchestrationAgent:
    def schedule_alerts(alerts: List[Alert], customer: CustomerAccount) -> DeliverySchedule
    def create_delivery_sequence(alerts: List[Alert]) -> Sequence
    def update_delivery_status(alert_id: str, status: DeliveryStatus) -> None
    def handle_delivery_failure(alert_id: str, reason: str) -> RetryStrategy
    def get_delivery_metrics() -> DeliveryMetrics
```

**Delivery Strategies:**
```
- IMMEDIATE: Critical alerts (e.g., payment due today) → Send now
- BATCH: Non-urgent alerts → Group & send once/day (morning)
- DELAYED: Low priority info → Send at optimal time
- RETRY: Failed delivery → Retry 3×, exponential backoff
- ESCALATE: Repeated failures → Escalate to support queue
```

---

### **2.9 Multi-Channel Delivery Agent**

**Purpose:** Send alerts across multiple channels (Push, SMS, Email, In-App, Web)

**Responsibilities:**
- Route alerts based on user preference
- Format messages per channel (character limits, markdown)
- Handle channel-specific constraints
- Track delivery success/failure per channel
- Implement channel fallback logic

**Inputs:**
- Scheduled alerts
- Delivery routes (customer preferences)
- Channel configurations

**Outputs:**
- Delivery confirmations
- Channel-specific metrics
- Failure logs

**Interfaces:**

```python
class MultiChannelDeliveryAgent:
    def send_alert(alert: Alert, channels: List[Channel]) -> DeliveryResult
    def format_for_channel(alert: Alert, channel: Channel) -> str
    def track_delivery(alert_id: str, channel: Channel, status: DeliveryStatus) -> None
    def fallback_on_failure(alert: Alert, failed_channel: Channel) -> Channel
    def get_delivery_stats() -> Dict[Channel, Stats]
```

**Channel Implementation:**
```python
channels = {
    "push": {
        "max_length": 240,
        "format": "brief",
        "action_link": True,
        "priority": 1,  # Highest priority
    },
    "sms": {
        "max_length": 160,
        "format": "ultra_brief",
        "action_link": False,  # URL as callback
        "priority": 2,
    },
    "email": {
        "max_length": 5000,
        "format": "detailed",
        "action_link": True,
        "priority": 3,
    },
    "in_app": {
        "max_length": 500,
        "format": "rich",
        "action_link": True,
        "priority": 4,
    },
    "web_dashboard": {
        "max_length": unlimited,
        "format": "full",
        "action_link": True,
        "priority": 5,
    },
}
```

---

### **2.10 Persistence Agent (Data Storage)**

**Purpose:** Store alerts and associated data for audit & analytics

**Responsibilities:**
- Persist alert records to database
- Store delivery status & timestamps
- Maintain customer engagement history
- Enable historical queries
- Implement data retention policies

**Inputs:**
- Generated/delivered alerts
- Delivery confirmations
- Customer interactions

**Outputs:**
- Persistence confirmations
- Query results
- Storage health metrics

**Interfaces:**

```python
class PersistenceAgent:
    def store_alert(alert: Alert) -> AlertRecord
    def update_delivery_status(alert_id: str, status: DeliveryStatus) -> None
    def record_customer_interaction(customer_id: str, action: str) -> None
    def query_alerts(filters: QueryFilters) -> List[AlertRecord]
    def cleanup_old_records(retention_days: int) -> int
```

**Data Schema:**
```sql
CREATE TABLE alerts (
    id PRIMARY KEY,
    customer_id,
    rule_id,
    category,
    message,
    amount,
    created_at,
    delivered_at,
    delivery_channels,
    customer_action,
    action_timestamp,
    status (pending/delivered/acknowledged/expired),
    retention_until
);
```

---

### **2.11 Analytics & Feedback Agent**

**Purpose:** Collect metrics, insights, and feedback for continuous improvement

**Responsibilities:**
- Track alert effectiveness (customer action rate)
- Measure false positive rate
- Monitor system performance metrics
- Collect user feedback & preferences
- Generate insights for ML model training
- Flag underperforming rules

**Inputs:**
- Alert history
- Delivery logs
- Customer actions/interactions
- System performance data
- User feedback

**Outputs:**
- Analytics dashboards
- Alert effectiveness reports
- Rule performance scores
- Recommendations for optimization

**Interfaces:**

```python
class AnalyticsAgent:
    def track_alert_effectiveness(alert_id: str, action: str) -> None
    def calculate_metrics(timeframe: str) -> AnalyticsReport
    def identify_underperforming_rules() -> List[RulePerformance]
    def collect_user_feedback(customer_id: str, feedback: Feedback) -> None
    def generate_insights() -> InsightReport
```

**Key Metrics:**
```
- Alert Delivery Rate: Delivered / Generated
- Customer Action Rate: Acted / Delivered
- False Positive Rate: No-action / Delivered
- Alert ROI: Financial impact / Alert cost
- Rule Effectiveness: Success rate per rule (1-7)
- System Latency: Time from generation to delivery
- User Satisfaction: Average rating of alerts
```

---

## **3. DATA FLOW ARCHITECTURE**

### **3.1 Complete Alert Generation Flow**

```
1. DATA INGESTION
   └─→ Fetch customer data from banking system
       Batch: Hourly for all customers / Real-time for key accounts

2. DATA VALIDATION
   └─→ Check data completeness and quality
       If invalid: Log, alert ops team, retry
       If valid: Pass to enrichment

3. DATA ENRICHMENT
   └─→ Calculate metrics, trends, risk scores
       Add temporal context (days until events)
       Fetch external signals (market data, demographic)

4. ALERT GENERATION
   └─→ Evaluate 7 rules against enriched data
       For each rule: Generate alert if triggered
       Return [Alert, Alert, Alert, ...] (unsorted)

5. DEDUPLICATION
   └─→ Identify redundant alerts
       Merge similar alerts from multiple rules
       Return consolidated alert list

6. FILTERING
   └─→ Apply user preferences
       Check throttle limits (max alerts/day)
       Remove opt-out categories
       Respect quiet hours
       Return filtered alert list

7. PRIORITIZATION
   └─→ Score each alert by urgency/impact
       Sort by priority score (descending)
       Group related alerts
       Return ranked list with delivery metadata

8. ORCHESTRATION
   └─→ Decide delivery strategy per alert
       Schedule immediate/batch/delayed delivery
       Create delivery sequence
       Return delivery schedule

9. DELIVERY
   └─→ Route to selected channels per user preference
       Format message per channel constraints
       Send via SMS/Push/Email/In-App/Web
       Track delivery status
       Retry on failure (3×, exponential backoff)
       Return delivery confirmation

10. PERSISTENCE
    └─→ Store alert record in database
        Update delivery status
        Log customer interactions
        Maintain audit trail

11. ANALYTICS
    └─→ Track alert effectiveness
        Monitor system performance
        Collect user feedback
        Generate insights for optimization
        Flag underperforming rules
```

### **3.2 Event Sequence Diagram**

```
TIME    DATA        DATA       DATA                         ALERT    ALERT    DELIVERY   PERSISTENCE
        INGESTION   VALIDATION ENRICHMENT  ALERT GENERATION FILTERS  ORCHESTR AGENT      AGENT
        AGENT       AGENT      AGENT       ENGINE            AGENT    AGENT
  |        |          |          |           |                |        |       |          |
  |-----→  |          |          |           |                |        |       |          |
  |     Fetch Data    |          |           |                |        |       |          |
  |        |-----→    |          |           |                |        |       |          |
  |        |      Validate       |           |                |        |       |          |
  |        |        |-----→      |           |                |        |       |          |
  |        |        |        Enrich Data    |                |        |       |          |
  |        |        |           |-----→     |                |        |       |          |
  |        |        |           |      Get Rules & Evaluate  |        |       |          |
  |        |        |           |           |-----→          |        |       |          |
  |        |        |           |           | Generate Alerts|        |       |          |
  |        |        |           |           |-----→          |        |       |          |
  |        |        |           |           |          Filter & Dedup |       |          |
  |        |        |           |           |                |-----→  |       |          |
  |        |        |           |           |          Filtered Alerts|       |          |
  |        |        |           |           |                |-----→P |       |          |
  |        |        |           |           |                |    prioritize  |          |
  |        |        |           |           |                |        |-----→ |          |
  |        |        |           |           |                |        | Schedule Delivery
  |        |        |           |           |                |        |-----→ |          |
  |        |        |           |           |                |        |   Send Alerts   |
  |        |        |           |           |                |        |       |-----→   |
  |        |        |           |           |                |        |       | Store Alert Record
  |        |        |           |           |                |        |       |          |-----→
  |        |        |           |           |                |        |       |          | Track & Analytics
  |        |        |           |           |                |        |       |          |
```

---

## **4. AGENT COMMUNICATION PATTERNS**

### **4.1 Message Passing Protocol**

Agents communicate via **event-based pub-sub** or **request-response** patterns:

```
REQUEST-RESPONSE (Synchronous):
┌─────────────┐                    ┌─────────────┐
│   Consumer  │───Request────────→ │   Provider  │
│             │                    │             │
│             │←────Response────── │             │
└─────────────┘                    └─────────────┘

PUB-SUB (Asynchronous):
┌─────────────┐                    ┌──────────────┐
│ Event Source│───Emit Event────→ │ Event Queue  │
└─────────────┘                    └──────┬───────┘
                                         │
                         ┌───────────────┼───────────────┐
                         │               │               │
                    ┌────▼───┐      ┌────▼───┐      ┌────▼───┐
                    │ Handler │      │ Handler│      │ Handler│
                    │    A    │      │    B   │      │    C   │
                    └─────────┘      └────────┘      └────────┘
```

### **4.2 Agent Interface Contract**

Each agent exposes a standardized interface:

```python
class Agent:
    """Base interface for all agents"""
    
    def initialize(config: Config) -> None:
        """Initialize agent with configuration"""
        pass
    
    def execute(input_data: Dict) -> Dict:
        """Execute agent logic with input data"""
        pass
    
    def get_status() -> Status:
        """Return current agent status"""
        pass
    
    def handle_error(error: Exception) -> RecoveryStrategy:
        """Handle errors gracefully"""
        pass
    
    def shutdown() -> None:
        """Clean shutdown"""
        pass
```

### **4.3 Service Discovery**

Agents register with a service registry for dynamic discovery:

```python
SERVICE_REGISTRY = {
    "data_ingestion": {
        "url": "http://localhost:5001",
        "health_check": "/health",
        "timeout": 30,
    },
    "data_validation": {
        "url": "http://localhost:5002",
        "health_check": "/health",
        "timeout": 20,
    },
    "alert_generation": {
        "url": "http://localhost:5003",
        "health_check": "/health",
        "timeout": 15,
    },
    # ... more agents
}
```

---

## **5. DEPLOYMENT ARCHITECTURE**

### **5.1 Multi-Environment Deployment**

```
┌─────────────────────────────────────────────────────────┐
│                     CI/CD PIPELINE                       │
│  (GitHub Actions / Jenkins / GitLab CI)                 │
└──────────┬────────────────────────────────┬──────────────┘
           │                                │
           ▼                                ▼
    ┌─────────────┐              ┌──────────────────┐
    │ Development │              │ Production       │
    │  Env        │              │  Env             │
    │             │              │                  │
    │ - Single    │              │ - Docker         │
    │   Agent     │              │   Containers     │
    │ - SQLite DB │              │ - K8s Orchestr.  │
    │ - Local     │              │ - Cloud DB       │
    │   Testing   │              │ - LoadBalancer   │
    └─────────────┘              │ - Multi-region   │
                                  │ - Blue-Green     │
                                  │   Deploy         │
                                  └──────────────────┘
```

### **5.2 Containerized Agent Deployment**

```dockerfile
# Example multiservice Docker Compose
version: '3.8'

services:
  data-ingestion-agent:
    image: banking-agent:data-ingestion
    ports: ["5001:5001"]
    environment:
      - API_KEY=${BANKING_API_KEY}
      - DB_URL=${DATABASE_URL}
    healthcheck:
      test: curl -f http://localhost:5001/health
      interval: 30s
      timeout: 10s

  alert-generation-engine:
    image: banking-agent:alert-engine
    ports: ["5003:5003"]
    depends_on:
      - data-ingestion-agent
    environment:
      - DATA_INGESTION_URL=http://data-ingestion-agent:5001
      - RULE_VERSION=${RULE_VERSION}

  delivery-agent:
    image: banking-agent:delivery
    ports: ["5009:5009"]
    environment:
      - SMS_API_KEY=${SMS_API_KEY}
      - EMAIL_SERVICE=${EMAIL_SERVICE}
      - PUSH_SERVICE=${PUSH_SERVICE}
    healthcheck:
      test: curl -f http://localhost:5009/health
      interval: 30s

  persistence-agent:
    image: banking-agent:persistence
    ports: ["5010:5010"]
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - RETENTION_DAYS=90
    volumes:
      - database:/var/lib/postgresql/data

volumes:
  database:
```

---

## **6. SCALABILITY & PERFORMANCE**

### **6.1 Horizontal Scaling**

```
Single Instance Setup:          Multi-Instance Setup:
┌──────────────────┐           ┌──────────┐  ┌──────────┐
│ Alert Agent 1    │           │ Alert    │  │ Alert    │
│ (All 7 rules)    │    ==→    │ Gen 1    │  │ Gen 2    │
│ 1,000 alerts/min │           │ Sub rules│  │ Sub rules│
└──────────────────┘           └──────┬───┘  └──────┬───┘
                                      │             │
                                      └──────┬──────┘
                                             │
                                    ┌────────▼────────┐
                                    │ Alert Broker    │
                                    │ (Load balance)  │
                                    └─────────────────┘
                                    10,000 alerts/min
```

### **6.2 Performance Targets**

```
Metric                          Target          Current
───────────────────────────────────────────────────────
Alert Generation Latency        < 500ms         ~200ms
End-to-End Delivery Time        < 2 minutes     ~1m 30s
System Throughput               10k alerts/min  1k alerts/min
False Positive Rate             < 5%            ~3%
Alert Delivery Success Rate     > 99%           ~98.5%
Data Freshness                  < 5 minutes     ~3 minutes
```

### **6.3 Caching Strategy**

```
Layer 1: Agent-Level Cache
├─ Customer data: TTL = 5 minutes
├─ Exchange rates: TTL = 1 hour
└─ Rule definitions: TTL = 24 hours

Layer 2: Distributed Cache (Redis)
├─ Recent alert decisions: TTL = 30 minutes
├─ User preferences: TTL = 6 hours
└─ Computed metrics: TTL = 10 minutes

Layer 3: Database Query Cache
├─ Frequent queries: TTL = 15 minutes
└─ Aggregations: TTL = 1 hour
```

---

## **7. MONITORING & OBSERVABILITY**

### **7.1 Metrics & Instrumentation**

Each agent exports metrics via Prometheus:

```
banking_agent_requests_total{agent="data_ingestion", status="success"}
banking_agent_request_duration_seconds{agent="alert_generation", quantile="0.95"}
banking_agent_errors_total{agent="delivery", error_type="api_timeout"}
banking_alerts_generated_total{rule_id="1", category="urgent"}
banking_alerts_delivered_total{channel="push", status="success"}
banking_customer_interaction_rate{action="clicked_alert"}
```

### **7.2 Logging Strategy**

```
Level: DEBUG
Content: Variable assignments, intermediate values
Agents: Data Ingestion, Validation

Level: INFO
Content: Rule evaluations, alerts generated, delivery status
Agents: All agents

Level: WARN
Content: Validation failures, rate limit near, slow responses
Agents: All agents

Level: ERROR
Content: API failures, database errors, unhandled exceptions
Agents: All agents

Level: CRITICAL
Content: System-wide failures, data loss risk, security issues
Sample: "Database connection lost for 5+ minutes"
Response: Immediate ops alert
```

### **7.3 Health Check Protocol**

```
Endpoint: GET /health
Response:
{
    "status": "healthy",
    "agent": "alert_generation",
    "uptime_seconds": 3600,
    "last_execution": "2026-07-25T10:30:45Z",
    "error_rate": 0.02,
    "latency_p95_ms": 450,
    "dependencies": {
        "data_ingestion": "healthy",
        "persistence": "healthy",
        "cache": "healthy"
    }
}

Health Check Frequency: Every 30 seconds
Unhealthy Threshold: 3 consecutive failures → Alert + Remediation
```

---

## **8. FAILURE RECOVERY & RESILIENCE**

### **8.1 Failure Scenarios & Recovery**

```
Scenario 1: Data Ingestion API Timeout
┌──────────────────────────────────────┐
│ Issue: API timeout (> 30 seconds)    │
├──────────────────────────────────────┤
│ Recovery:                            │
│ 1. Retry 3× with exponential backoff │
│ 2. If all fail: Use cached data      │
│ 3. If no cache: Skip alerts, log     │
│ 4. Alert ops team if > 5 min down    │
└──────────────────────────────────────┘

Scenario 2: Delivery Agent Failure
┌──────────────────────────────────────┐
│ Issue: SMS service down              │
├──────────────────────────────────────┤
│ Recovery:                            │
│ 1. Detect failure (health check)     │
│ 2. Failover to email (fallback)      │
│ 3. Retry SMS after 5 minutes         │
│ 4. If persistent: Queue for retry    │
│ 5. Send alert summary via other ch.  │
└──────────────────────────────────────┘

Scenario 3: Database Unavailable
┌──────────────────────────────────────┐
│ Issue: Database connection lost      │
├──────────────────────────────────────┤
│ Recovery:                            │
│ 1. Retry connection (exponential)    │
│ 2. Queue alerts in memory buffer     │
│ 3. Use read replica if available     │
│ 4. Fallback to read-only mode        │
│ 5. Pending: Manual intervention      │
└──────────────────────────────────────┘
```

### **8.2 Circuit Breaker Pattern**

```
CLOSED State (Normal):
│ Requests pass through
│ Monitor failure rate
│ If failures > threshold → OPEN
│
├─→ OPEN State (Failing):
│   Reject immediately (fast-fail)
│   Track time in OPEN state
│   If timeout expires → HALF_OPEN
│
└─→ HALF_OPEN State (Testing):
    Allow 1 test request
    If success → CLOSED
    If failure → OPEN (reset timer)
```

---

## **9. CONFIGURATION MANAGEMENT**

### **9.1 Configuration Hierarchy**

```
DEFAULT_CONFIG (Hardcoded)
    ↓
ENVIRONMENT_CONFIG (Docker env vars)
    ↓
VAULT_CONFIG (Secrets: API keys, DB URLs)
    ↓
RUNTIME_CONFIG (Hot-loaded from config service)
    ↓
FINAL_CONFIG (Merged, used by agents)
```

### **9.2 Rule Configuration Format**

```yaml
# rules.yaml
rules:
  - id: 1
    name: "Low Balance Monitoring"
    enabled: true
    thresholds:
      critical: 10000
      warning: 20000
    frequency: "real-time"
    
  - id: 2
    name: "EMI Payment Reminder"
    enabled: true
    advance_days: 5
    frequency: "once_per_day"
    
  - id: 6
    name: "CC Utilization Warning"
    enabled: true
    thresholds:
      warning: 0.75
      urgent: 0.85
    frequency: "real-time"
```

---

## **10. IMPLEMENTATION ROADMAP**

### **Phase 1: MVP (Complete)**
- ✅ Core alert engine (7 rules)
- ✅ Data models (Customer, Alert)
- ✅ Streamlit dashboard
- ✅ Sample data generation

### **Phase 2: Production Ready (3-4 months)**
- ⏳ Agent architecture implementation
- ⏳ Multi-channel delivery
- ⏳ Database persistence
- ⏳ User preferences & opt-in/opt-out
- ⏳ Monitoring & alerting

### **Phase 3: Advanced Features (4-6 months)**
- ⏳ ML-based prioritization
- ⏳ Anomaly detection
- ⏳ Predictive alerts
- ⏳ A/B testing framework
- ⏳ Advanced analytics

### **Phase 4: Scale & Personalization (Ongoing)**
- ⏳ Real-time streaming architecture
- ⏳ Per-customer ML models
- ⏳ Third-party integrations
- ⏳ Global deployment

---

## **11. AGENT INTERACTION EXAMPLES**

### **Example 1: Complete Alert Flow for Low Balance**

```
Customer: Raj Kumar (CUST001)
Current Balance: ₹9,500
Monthly EMI: ₹5,000

STEP 1: Data Ingestion Agent
└─ Fetches from API: {balance: 9500, emi: 5000, ...}
   
STEP 2: Data Validation Agent
└─ Validates: balance in valid range ✓
   
STEP 3: Data Enrichment Agent
└─ Calculates:
   - CC utilization: 78%
   - Days to EMI: 3 days
   - Risk score: 0.45 (moderate-high)
   
STEP 4: Alert Generation Engine
└─ Evaluates Rule 1: balance < 10000 → Urgent
   └─ Returns: Alert(category="Urgent", message="Critical low balance: ₹9,500")
   
STEP 5: Deduplication Agent
└─ Checks if similar alert sent in last 24h: No
   └─ Returns: Alert (no dedup needed)
   
STEP 6: Filtering Agent
└─ Checks user preferences:
   - Opted in to low balance alerts: Yes
   - Current throttle count (today): 1
   - Max alerts/day: 5 (OK, not exceeded)
   └─ Returns: Alert passes filter
   
STEP 7: Prioritization Agent
└─ Scores: 1.0 (Urgent × high impact)
   └─ Returns: Alert with priority_score=1.0, rank=1
   
STEP 8: Orchestration Agent
└─ Decides: Urgent + payment due in 3 days = IMMEDIATE delivery
   └─ Returns: DeliverySchedule(timing="now", seq=1)
   
STEP 9: Multi-Channel Delivery Agent
└─ User preferences: Push + SMS (email on Wed only)
   └─ Sends:
      - Push: "🚨 Critical low balance: ₹9,500"
      - SMS: "URGENT: Balance ₹9,500. EMI due in 3 days. Action: ₹5000 needed"
   └─ Status: Delivered (push ✓, SMS ✓)
   
STEP 10: Persistence Agent
└─ Stores:
   {
       alert_id: "ALT_001_20260725_001",
       customer_id: "CUST001",
       rule_id: 1,
       category: "Urgent",
       created_at: "2026-07-25T10:30:45Z",
       delivered_at: "2026-07-25T10:30:46Z",
       channels: ["push", "sms"],
       status: "delivered"
   }
   
STEP 11: Analytics Agent
└─ Tracks:
   - Alert generated → Delivered: 1 second
   - Delivery status: Success
   - Awaiting customer action tracking
```

---

## **12. CONCLUSION**

This agent architecture provides:

✅ **Modularity** - Each agent has single responsibility  
✅ **Scalability** - Horizontal scaling per component  
✅ **Resilience** - Failure handling & recovery for each agent  
✅ **Observability** - Comprehensive monitoring & logging  
✅ **Extensibility** - Easy to add new agents or rules  
✅ **Maintainability** - Clear interfaces & contracts  

The architecture supports the solution overview's promise of delivering timely, relevant, and actionable banking alerts to millions of customers while maintaining system reliability and performance.

---

**Document Status:** Agent Architecture - Complete  
**Version:** 1.0  
**Next Review:** After Phase 2 implementation begins
