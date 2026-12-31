# AI agent workflows

# How I Structure AI Agent Workflows for Production

The first agent I put on a schedule spent $84 in API calls during one unattended run because it kept retrying the same failed step. I had given it too much freedom, too little memory, and no hard stop. Since then, I have rebuilt my agent workflows around a repeatable pattern that keeps cost, latency, and failure modes predictable.

Here is the pattern I use, with the specific tools and numbers I rely on.

## The anatomy I use

Every agent workflow I build follows five layers: trigger, planner, executor, memory, and guardrails. Skipping any one of them usually leads to silent failures or runaway token usage.

### 1. Trigger and input schema

I never let an agent start with a free-form prompt. The trigger emits a structured payload, and I validate it before the agent touches an LLM.

For example, if the workflow is "research a topic and draft a summary," the input schema looks like this:

```json
{
  "topic": "string",
  "max_sources": 5,
  "output_format": "markdown",
  "deadline_seconds": 120,
  "budget_usd": 0.50
}
```

I use n8n for the trigger layer because it handles webhooks, cron schedules, and retry logic without custom infrastructure. If the input fails validation, the workflow stops immediately. No agent time is wasted.

### 2. Planner vs executor

I split thinking from doing. The planner agent receives the input and returns a ordered list of steps. The executor agent performs one step at a time and reports back.

In code, that separation looks like this:

```python
class Planner:
    def plan(self, input: dict) -> list[dict]:
        # Returns: [{"step": 1, "tool": "web_search", "args": {...}}, ...]
        pass

class Executor:
    def run(self, step: dict) -> dict:
        # Calls the tool, returns result or error
        pass
```

I cap the planner at eight steps. Beyond that, the workflow becomes hard to debug and expensive to run. If a task needs more than eight steps, I break it into two workflows instead of one monolithic agent.

### 3. Memory and state

Agents forget unless you give them a place to write things down. I use Supabase for long-term state and Redis for short-term scratchpad memory within a single run.

Short-term memory stores:
- The current step index
- Results from previous steps
- Tool errors and retry counts

Long-term memory stores:
- Completed workflow outputs
- User feedback on those outputs
- Embeddings of past research for reuse

Before each step, the executor loads the relevant context from Redis. After the workflow finishes, I write the final result and a summary to Supabase. This means if the same topic comes up again, the planner can reference prior work instead of starting from zero.

### 4. Guardrails and retries

This is where I lost money on that first run. Now every workflow has hard limits:

- **LLM timeout:** 30 seconds per call
- **Max retries per step:** 3, with exponential backoff
- **Max total cost per run:** $0.50 (configurable per workflow)
- **Max total runtime:** 120 seconds

If a step fails three times, the executor marks it as failed and moves to a fallback step or ends the workflow. It does not retry forever. I also enforce a "human review" gate before any action that writes to a production system, such as publishing an article or sending an email.

### 5. Observability

I log every agent decision, tool call, token count, and error to a central table
