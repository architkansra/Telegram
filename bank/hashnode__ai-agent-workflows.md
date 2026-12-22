# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year trying to get a multi-agent system to reliably process customer support tickets. The first three months produced mostly expensive errors. Here's what finally worked.

## The Architecture That Stuck

After iterating through half a dozen frameworks, I settled on a pattern that's boring but effective: a single orchestrator agent that delegates to specialized workers, with a persistent state machine tracking everything.

```
Orchestrator → Planner → [Worker A, Worker B, Worker C] → Aggregator → Output
                    ↑                                    ↓
                    └──────── State Store (Redis) ←───────┘
```

The orchestrator doesn't reason. It routes. The planner breaks the incoming request into discrete, ordered tasks. Each worker does exactly one thing well. The aggregator stitches results together. The state store is the source of truth—every agent reads and writes there, nothing passes through context windows.

## Concrete Stack

**Orchestrator/Planner**: LangGraph (not LangChain—the graph execution model matters). State is a TypedDict with Pydantic validation.

**Workers**: 
- `TicketClassifier` — fine-tuned DistilBERT, 94% accuracy on our 12-category taxonomy, ~15ms latency
- `KnowledgeRetriever` — hybrid search: BM25 + sentence-transformers (all-MiniLM-L6-v2) over 50k docs, top-5 reranked with cross-encoder
- `ResponseDrafter` — GPT-4o-mini with few-shot examples, constrained to JSON schema
- `EscalationChecker` — rule-based + small classifier, catches 97% of cases needing human review

**State Store**: Redis with 24-hour TTL, keys prefixed by `ticket:{id}`. Each agent writes its output to a namespaced field. Costs ~$12/month for our volume.

**Observability**: LangSmith tracing + custom Prometheus metrics. I track: planner accuracy (tasks match ground truth), worker latency p50/p95, aggregate success rate, escalation rate.

## The Prompt Pattern That Reduced Hallucination

Every worker prompt follows this structure:

```python
SYSTEM = """You are a {role}. 
Output ONLY valid JSON matching this schema: {schema}.
If uncertain, set "confidence": 0.3 and "needs_review": true.
Never hallucinate facts. Use ONLY the provided context."""

USER = """Context: {context}
Task: {task}
Previous outputs: {previous_outputs}"""
```

The `confidence` field is the key. Workers self-assess. The aggregator routes low-confidence outputs to a review queue instead of shipping garbage. Our escalation rate dropped from 23% to 6% after adding this.

## Numbers From Production

| Metric | Before | After |
|--------|--------|-------|
| End-to-end latency (p95) | 4.2s | 1.8s |
| Human review rate | 23% | 6% |
| Cost per ticket | $0.31 | $0.09 |
| Hallucination incidents/week | 12-15 | 0-1 |

The cost drop came from replacing GPT-4 with GPT-4o-mini for drafting, plus caching classifier embeddings. The latency improvement came from parallelizing the three workers—they don't depend on each other.

## The Honest Limitation

This architecture falls apart when tasks have deep interdependencies. If Worker C needs Worker A's output to even understand its task, the parallel execution model breaks. I've tried dynamic DAG construction—it adds 800ms overhead and introduces race conditions in the state store.

For those cases, I fall back to a sequential chain with checkpointing. It's slower, but the state machine still prevents lost work when something crashes mid-execution.

## What I'd Build Differently

If starting over, I'd use Temporal instead of Redis for state. The durability guarantees and built-in retries would have saved me three weekends debugging lost updates. But Redis was faster to prototype, and "good enough" shipped six weeks earlier.

---

*Running this in production at a 50-person B2B SaaS. Happy to share the LangGraph config if anyone wants to see the actual graph definition.*
