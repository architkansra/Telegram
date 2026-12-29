# AI agent workflows

# Building AI Agent Workflows: A Practitioner's Guide

Last month I spent four weeks debugging a workflow that was supposed to automate customer support ticket routing. What started as a simple "triage and send" system became a tangled mess of rate limits, hallucinated responses, and cascading failures. Here's what actually works—and what doesn't.

## The Core Architecture

My current production setup uses a three-tier pattern:

1. **Input Handler** - Receives and validates incoming requests
2. **Decision Engine** - Routes, categorizes, or transforms based on business logic
3. **Action Executor** - Performs the actual work (API calls, database writes, etc.)

I implemented this with LangChain's `RunnableLambda` for the decision engine, which gave me fine-grained control over the reasoning process. The key insight was separating the "what to do" from the "how to do it"—otherwise you end up with monolithic agents that are impossible to debug.

## Real Implementation Example

Here's the customer support router I finally got working:

```python
def route_ticket(ticket_data):
    # Extract intent from ticket
    intent = classify_intent(ticket_data['body'])
    
    # Apply business rules
    if intent == 'billing' and ticket_data['priority'] > 2:
        return {'action': 'escalate', 'team': 'finance'}
    elif intent == 'technical' and 'error' in ticket_data['body'].lower():
        return {'action': 'tag', 'labels': ['requires_debug']}
    else:
        return {'action': 'queue', 'priority': ticket_data['priority']}

# Chain it with an LLM for nuanced cases
router = RunnableLambda(route_ticket)
fallback_classifier = ChatOpenAI(model="gpt-4", temperature=0)

workflow = router | fallback_classifier
```

The fallback classifier only kicks in for edge cases, keeping costs predictable while handling ambiguity.

## Handling the Reality

Three things bit me repeatedly:

**Rate limiting cascade**: When my LLM calls hit limits, the entire workflow would stall. I added exponential backoff with `tenacity` library and circuit breakers that temporarily route to human agents when APIs fail consistently.

**Hallucination in structured data**: Early versions would invent ticket IDs or customer emails. I now validate all structured outputs against known schemas using Pydantic models before proceeding.

**State management**: Long-running workflows (multi-hour processes) needed persistent state. I switched to Redis with TTL-based expiration so failed workflows don't clog the system indefinitely.

## Monitoring What Matters

I track three metrics religiously:

- **End-to-end latency**: Time from input to final action
- **LLM token usage**: Direct cost tracking per workflow type  
- **Human escalation rate**: Percentage of cases requiring manual intervention

When escalation rates exceed 5%, I trigger a workflow review. This caught several edge cases where my business rules were incomplete rather than just pushing the problem downstream.

## One Hard Limitation

My biggest ongoing trade-off: sophisticated reasoning requires more LLM calls, which increases both cost and failure points. I've had to accept that some workflows will be less intelligent but more reliable. For example, simple keyword-based routing costs 1/10th of LLM-based classification and fails gracefully when APIs are down.

The sweet spot for me has been using LLMs for decision-making complexity but keeping execution simple and deterministic. I'd rather have a slightly less accurate but predictable system than one that's brilliant one day and broken the next.
