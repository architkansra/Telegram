# AI agent workflows

# Building AI Agent Workflows That Actually Ship: A Practitioner's Guide

I've spent the last eighteen months building agent-based systems for a mid-sized fintech company. We started with three engineers and a lot of enthusiasm. We now have twelve agents in production handling everything from transaction categorization to compliance report generation. Here's what I wish someone had told me before I wrote my first `AgentExecutor` loop.

## The Architecture That Survived Contact With Reality

Our production system doesn't look like the LangChain tutorials. It looks like this:

```
┌─────────────────────────────────────────────────────────────┐
│                    Orchestration Layer                       │
│  (Temporal workflows + custom state machine)                │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  Classifier   │    │  Extractor    │    │  Validator    │
│  Agent        │    │  Agent        │    │  Agent        │
│  (GPT-4o)     │    │  (Claude 3.5) │    │  (GPT-4o-mini)│
└───────────────┘    └───────────────┘    └───────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              ▼
                   ┌───────────────────────┐
                   │   Shared Memory Store │
                   │   (Redis + PostgreSQL)│
                   └───────────────────────┘
```

**Key decision**: We don't chain agents directly. Every agent writes to a shared memory store, and the orchestrator decides what happens next based on state. This means we can replay, debug, and insert human checkpoints without rewiring agent logic.

## Concrete Agent Specifications

### Classifier Agent
- **Model**: GPT-4o (temperature 0.1)
- **Input**: Raw transaction description + merchant metadata
- **Output**: JSON with `category`, `confidence`, `reasoning`
- **Latency budget**: 800ms p99
- **Cost**: ~$0.002 per classification

```python
# Actual production prompt structure
CLASSIFIER_PROMPT = """You are a financial transaction classifier.
Categories: {categories}
Rules: {business_rules}

Transaction: {description}
Merchant: {merchant_name}
MCC: {mcc_code}

Respond ONLY with valid JSON:
{{"category": "...", "confidence": 0.XX, "reasoning": "..."}}"""
```

### Extractor Agent
- **Model**: Claude 3.5 Sonnet (better at structured extraction)
- **Input**: Document pages (PDF, images) + classification context
- **Output**: Normalized fields with page references for audit
- **Latency budget**: 3 seconds per page
- **Cost**: ~$0.015 per page

### Validator Agent
- **Model**: GPT-4o-mini (cost-optimized)
- **Input**: Extracted data + business rules + historical patterns
- **Output**: `pass`/`flag`/`reject` with specific rule violations
- **Latency budget**: 400ms
- **Cost**: ~$0.0005 per validation

## The Orchestration Layer: Why Temporal?

We evaluated three approaches:

| Approach | Pros | Cons | Our Verdict |
|----------|------|------|-------------|
| LangGraph | Native agent support, visual debugging | Immature, scaling issues | Rejected |
| Custom asyncio | Full control, minimal deps | Reinventing retries/timeouts | Rejected |
| **Temporal** | **Durable execution, built-in retries, visibility** | **Learning curve, operational overhead** | **Chosen** |

Temporal's durability saved us during a 4-hour OpenAI outage last quarter. Workflows paused, resumed automatically when the API recovered, and zero transactions were lost. The operational cost: one dedicated DevOps engineer at 0.5 FTE.

## Memory Architecture: The Part Everyone Underestimates

Agents need context. Our memory tier:

**Hot (Redis, TTL 24h)**: Current workflow state, recent tool outputs, conversation history
**Warm (PostgreSQL)**: Completed workflow results, human feedback, model performance metrics
**Cold (S3 + Athena)**: Full audit trail for compliance, training data generation

```python
# Simplified memory interface
class AgentMemory:
    def __init__(self, redis_client, pg_pool):
        self.redis = redis_client
        self.pg = pg_pool
    
    def write_hot(self, workflow_id: str, key: str, value: dict, ttl=86400):
        self.redis.setex(f"wf:{workflow_id}:{key}", ttl, json.dumps(value))
    
    def read_hot(self, workflow_id: str, key: str) -> dict | None:
        data = self.redis.get(f"wf:{workflow_id}:{key}")
        return json.loads(data) if data else None
    
    def persist_warm(self, workflow_id: str, result: dict):
        # Upsert to PostgreSQL with full audit columns
        ...
```

**Hard-learned lesson**: Don't stuff everything into the LLM context window. A 128k context doesn't mean you should use it. Our classifier gets 2k tokens max. The extractor gets the relevant pages plus the classification result. The validator gets extracted fields plus the last 5 similar transactions from warm storage.

## Evaluation: The Only Way to Sleep at Night

We run three evaluation pipelines:

### 1. Regression Suite (every commit)
- 2,400 golden-set transactions
- Must maintain: 94%+ category accuracy, 98%+ extraction field accuracy
- Runtime: 12 minutes in CI
- Blocks merge on regression > 0.5%

### 2. Shadow Evaluation (continuous)
- 5% of production traffic mirrored to candidate models
- Compares: latency, cost, accuracy, hallucination rate
- Auto-promotes if candidate beats production on composite score for 7 days

### 3. Human-in-the-Loop Audit (weekly)
- Random sample of 200 flagged transactions
- Compliance team reviews validator decisions
- Feeds back into prompt tuning and rule updates

**Numbers from last quarter**:
- Classifier accuracy: 96.2% (target 94%)
- Extractor field accuracy: 98.7% (target 98%)
- Validator false positive rate: 3.1% (target < 5%)
- End-to-end cost per transaction: $0.018 (target < $0.025)

## The Hon
