# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I've spent the last eighteen months wiring up agent systems for production use—customer support triage, code review automation, data extraction pipelines. Most tutorials show you a clean LangChain diagram. Reality looks different. Here's what actually works.

## The Architecture That Survives Contact With Production

```
User Request → Classifier → Router → Specialist Agent → Validator → Response
                    ↓
              Fallback Handler
```

Every component fails differently. The classifier hallucinates categories. The router sends billing questions to the technical agent. The specialist returns valid JSON wrapped in markdown fences. The validator passes garbage because the schema was too loose.

I run three separate validation layers now. Cost: ~40% more tokens. Result: 94% reduction in escalations to human review.

## Concrete Stack Choices

**Orchestration**: LangGraph (not LangChain). The state machine model maps to how agents actually behave—loops, retries, human-in-the-loop checkpoints. I tried AutoGen, CrewAI, raw function calling. LangGraph's checkpointing saves me when the LLM goes sideways at step 7 of 12.

**Models**: 
- Classifier/Router: `gpt-4o-mini` — 3.2¢/1k tokens, 95% routing accuracy on my test set
- Specialists: `gpt-4o` for reasoning-heavy tasks, `claude-3.5-sonnet` for code tasks
- Validator: `gpt-4o-mini` with strict JSON schema enforcement

**Observability**: LangSmith + custom metrics dashboard. I track: routing accuracy, tool call success rate, validator rejection rate, end-to-end latency (p50: 8.2s, p95: 23s), cost per resolved ticket.

## The Prompt Pattern That Reduced Hallucination by 60%

Every specialist agent gets this system prompt structure:

```
You are a [DOMAIN] specialist. You have access to [TOOLS].

Constraints:
- Never invent [ENTITY TYPES]. Use tools.
- If uncertain, return {"action": "escalate", "reason": "..."}
- Output ONLY valid JSON matching the schema below.

Schema: { ... }

Examples:
[3-5 few-shot examples covering edge cases]
```

The escalation action is the key. Agents that can say "I don't know" instead of guessing cut my error rate dramatically. But you must define what "uncertain" means concretely—confidence thresholds, missing required fields, tool errors.

## Tool Design: The Hidden Lever

Bad tools break agents more than bad prompts. My rules:

1. **One tool, one job**. `query_database(sql)` fails. `get_customer_orders(customer_id, status, limit)` succeeds.
2. **Return structured data, not strings**. Tools return typed objects. The agent never parses text.
3. **Idempotency keys on every mutating tool**. `refund_order(order_id, idempotency_key)` prevents double-charges when the agent retries.
4. **Tool timeouts at 8 seconds**. Longer calls get wrapped in async jobs with polling.

I measure tool success rate weekly. Anything below 99% gets rewritten or split.

## The Human-in-the-Loop Checkpoint

For high-stakes actions (refunds >$100, account deletions, security changes), the workflow pauses:

```python
# LangGraph checkpoint
def requires_approval(state):
    if state["action"] in HIGH_RISK_ACTIONS:
        return "human_review"
    return "execute"
```

Reviewers see: original request, agent reasoning trace, tool calls made, proposed action. They approve/reject/modify. Average review time: 47 seconds. This handles the 3% of cases where the agent is confident but wrong.

## Cost Reality

Per resolved ticket (support triage workflow):
- Classifier + Router: ~$0.003
- Specialist (avg 2.3 tool calls): ~$0.045
- Validator: ~$0.008
- **Total: ~$0.056**

At 10k tickets/month: $560. The human team it augments costs $40k/month. But the 6% escalation rate still needs humans. Don't sell "fully autonomous" to stakeholders.

## The Limitation No One Talks About

**Context window fragmentation kills multi-step reasoning.**

An agent with 128k context still fails at step 10 because the relevant context from step 2 was pushed out by tool results at steps 3-9. Summarization loses nuance. RAG retrieval misses the implicit context.

My workaround: explicit state passing. Every agent writes its key findings to a structured `shared_scratchpad` that gets carried forward. It's manual. It's brittle. It works—but it means I'm designing the agent's memory management, not the LLM.

## Starting Point for Your First Workflow

1. Pick one narrow, high-volume, low-risk task (e.g., "categorize incoming emails and draft reply templates")
2. Build the classifier + router first. Measure accuracy on 500 real examples.
3. Add one specialist. Give it 3 tools max. Test 200 cases.
4. Add the validator. Measure false pass rate.
5. Only then add human review checkpoint.

Skip any step and you'll debug it in production anyway.

---

*Running agent workflows in production? I'd love to hear what broke for you—email me at [redacted] or find me on GitHub @[redacted].*
