# Agent pipelines

# Building Robust Agent Pipelines: A Practical Guide

When I first started stitching together autonomous agents, I quickly realized that a single “smart” component rarely solves a real‑world problem on its own. The real power emerges when you orchestrate several specialized agents into a pipeline that passes data, decisions, and context from one stage to the next. Below is a step‑by‑step roadmap that walks you through designing, implementing, and maintaining a reliable agent pipeline—complete with concrete tools, sample code, and a candid look at the trade‑offs involved.

---

## 1. Why Use an Agent Pipeline?

| Benefit | What It Means for You |
|---------|-----------------------|
| **Modularity** | Swap or upgrade individual agents without rewriting the whole system. |
| **Scalability** | Parallelize independent stages to handle higher loads. |
| **Error Isolation** | Failures are contained to a single stage, making debugging easier. |
| **Domain Specialization** | Each agent can be fine‑tuned for a specific sub‑task (e.g., data extraction, summarization, decision making). |

---

## 2. Core Components of a Pipeline

1. **Input Adapter** – Normalizes raw input (e.g., API request, CSV file) into a structured format.
2. **Pre‑Processing Agent** – Cleans, validates, and enriches data (e.g., language detection, entity extraction).
3. **Task‑Specific Agent** – Performs the core work (e.g., generating a report, answering a query).
4. **Post‑Processing Agent** – Formats results, adds metadata, and handles output routing.
5. **Orchestrator** – Manages the flow, retries, and conditional branching.

---

## 3. Toolset You Can Assemble Today

| Role | Recommended Tool | Reason |
|------|------------------|--------|
| Orchestrator | **LangChain** (Python) | Flexible chain and agent abstractions; built‑in callbacks for monitoring. |
| LLM Backend | **OpenAI GPT‑4**, **Anthropic Claude**, or **Mistral** | High‑quality generation; optional local inference with **llama.cpp** for privacy. |
| Data Storage | **SQLite** (lightweight) or **PostgreSQL** (production) | Persistent state for checkpoints and retries. |
| Message Queue | **Redis Streams** or **RabbitMQ** | Decouples stages, enables horizontal scaling. |
| Monitoring | **Prometheus** + **Grafana** | Real‑time metrics on latency, error rates, token usage. |

---

## 4. Step‑By‑Step Implementation

Below is a minimal yet functional pipeline built with Python, LangChain, and Redis Streams. The example processes a customer support ticket: it extracts the issue, drafts a response, and logs the outcome.

### 4.1 Set Up the Environment

```bash
pip install langchain openai redis
```

### 4.2 Define the Agents

```python
from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate

# 1️⃣ Pre‑Processing Agent – Extract key entities
extract_prompt = PromptTemplate(
    template="Extract the product name and issue type from the following text:\n\n{text}",
    input_variables=["text"]
)
extract_agent = OpenAI(temperature=0.0, model_name="gpt-4")
extract_chain = extract_prompt | extract_agent

# 2️⃣ Task‑Specific Agent – Draft a response
response_prompt = PromptTemplate(
    template=(
        "You are a friendly support representative. "
        "Based on the product '{product}' and issue '{issue}', write a concise reply."
    ),
    input_variables=["product", "issue"]
)
response_agent = OpenAI(temperature=0.7, model_name="gpt-4")
response_chain = response_prompt | response_agent
```

### 4.3 Orchestrator Logic

```python
import redis
import json
import uuid

r = redis.Redis(host="localhost", port=6379, db=0)

def enqueue_ticket(ticket_text):
    ticket_id = str(uuid.uuid4())
    r.xadd("tickets", {"id": ticket_id, "text": ticket_text})
    return ticket_id

def process_pipeline():
    # Pull the next ticket
    msgs = r.xreadgroup("pipeline", "worker", {"tickets": ">"}, count=1, block=5000)
    if not msgs:
        return

    stream, entries = msgs[0]
    for entry_id, data in entries:
        ticket_id = data[b"id"].decode()
        text = data[b"text"].decode()

        # Stage 1: Extraction
        extraction = extract_chain.invoke({"text": text})
        # Expected format: "Product: X\nIssue: Y"
        product = extraction.split("\n")[0].split(":")[1].strip()
        issue = extraction.split("\n")[1].split(":")[1].strip()

        # Stage 2: Draft response
        reply = response_chain.invoke({"product": product, "issue": issue})

        # Stage 3: Persist result
        r.hset(f"results:{ticket_id}", mapping={"product": product, "issue": issue, "reply": reply})

        # Acknowledge processing
        r.xack("tickets", "pipeline", entry_id)

if __name__ == "__main__":
    # Example usage
    enqueue_ticket("I bought the TurboBlender and the motor stopped after two days.")
    process_pipeline()
```

### 4.4 Scaling the Pipeline

- **Horizontal Workers**: Run `process_pipeline()` in multiple containers; Redis Streams guarantees each message is delivered once per consumer group.
- **Parallel Branches**: Insert conditional logic in the orchestrator (e.g., route tickets with “billing” issues to a finance‑specialized agent).
- **Retry Strategy**: Store a `retry_count` field in the Redis hash; re‑enqueue after exponential backoff if an agent throws an exception.

---

## 5. Monitoring & Observability

1. **Metrics Collection** – Wrap each agent call with a timer and push latency to Prometheus:
   ```python
   from prometheus_client import Summary
   latency = Summary('agent_latency_seconds', 'Latency per agent', ['agent_name'])
   @latency.labels('extract')
   def timed_extract(...):
       ...
   ```
2. **Error Logging** – Use structured JSON logs; include `ticket_id`, `stage`, and the exception message.
3. **Dashboard** – Plot average latency, token consumption, and queue depth to spot bottlenecks early.

---

## 6. Maintenance Tips

| Activity | Frequency | How I Do It |
|----------|-----------|-------------|
| Model Update | Quarterly or when a new version is released | Replace the `model_name` argument; run a regression test suite on a sample of
