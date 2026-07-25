---
title: KnowledgeBase
type: module
community: "Knowledge Base Search"
edges: 19
---

# KnowledgeBase Module

**God Node:** 19 edges

## Role
Central FAQ search engine used by:
- [[Response Generator]] (ranking)
- [[Intent Classification]] (category filtering)
- [[FastAPI Backend Endpoints]] (/get_faq, /get_all_faqs)

## Class Definition

```python
class KnowledgeBase:
    """Load and search banking FAQs."""
    
    def load_faqs(self) -> List[FAQItem]
    def get_by_id(self, faq_id: str) -> FAQItem
    def search_by_category(self, category: str) -> List[FAQItem]
    def search_by_keyword(self, keyword: str) -> List[FAQItem]
    def get_all_categories(self) -> List[str]
```

## FAQ Data Structure

```json
{
  "id": "faq_101",
  "category": "account_information",
  "question": "How do I check my balance?",
  "answer": "You can check your balance by..."
}
```

## Connection Points

### Incoming (Uses KnowledgeBase)
- [[Response Generator]] → `kb.search_by_category(category)`
- [[Intent Classification]] → validation
- [[FastAPI Backend Endpoints]] → direct API access
- [[Instrumentation & Tracing]] → wrapped in spans

### Outgoing (KnowledgeBase Uses)
- [[FAQItem]] → data model
- `load_faqs()` → reads banking_faqs.json

## Tests
Location: `banking_agent/tests/test_knowledge_base.py`

```python
def test_kb_loads_faqs()
def test_search_by_category()
def test_search_by_keyword()
def test_get_by_id()
```

## Performance

- Load time: ~10ms (JSON file)
- Search: O(n) linear scan
- Index size: 25+ FAQ entries

---

**Related:** [[Response Generator]], [[Intent Classification]], [[Knowledge Base Search]]
