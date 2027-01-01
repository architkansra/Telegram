# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a customer-support agent that worked perfectly in testing but hallucinated refund policies in production. The problem wasn't the model—it was the workflow architecture. Here's what I learned building agent systems that survive contact with real users.

## The Architecture That Held Up

My production stack settled on three layers:

**Orchestration**: LangGraph (not LangChain's older executor). The state-graph model lets me define explicit transitions, add human-in-the-loop checkpoints, and persist state to Postgres. A typical support ticket flows through 12–15 nodes before resolution.

**Tool Execution**: A custom sandboxed Python runner with a 30-second timeout and 512MB memory limit. Every tool call logs input/output to ClickHouse for debugging. I've seen agents try to `rm -rf /` in the sandbox—container isolation saved us.

**Evaluation**: A golden dataset of 2,400 real tickets (anonymized) with expected tool-call sequences. We run this nightly. Regression detection catches 80% of breaking changes before deploy.

## Concrete Patterns That Work

### 1. Explicit State Machines Over Prompt Chaining

Instead of "think step by step" prompts, I define states as typed Pydantic models:

```python
class TicketState(BaseModel):
    ticket_id: str
    category: Literal["billing", "technical", "account"]
    customer_tier: Literal["free", "pro", "enterprise"]
    conversation_history: list[Message]
    attempted_tools: list[str]
    escalation_count: int = 0
```

The graph transitions are deterministic. `classify_ticket` → `check_policy` → `attempt_resolution` → `verify_with_customer` → `close_or_escalate`. No "agent decides what to do next" ambiguity.

### 2. Tool Result Validation as a Separate Node

Every tool call gets a validator node immediately after:

```python
def validate_refund_result(state: TicketState) -> TicketState:
    result = state.last_tool_result
    if result.get("status") == "denied" and state.customer_tier == "enterprise":
        return state.model_copy(update={"escalation_count": state.escalation_count + 1})
    return state
```

This catches the "model claims tool succeeded but data says otherwise" failure mode that plagued early versions.

### 3. Human Checkpoint Before Irreversible Actions

Refunds, account deletions, subscription changes—all pause the graph and write a review task to our internal dashboard. Average human review time: 47 seconds. The agent preserves full context so the reviewer sees the exact reasoning chain.

## Numbers From Production

- **12.3 tool calls** per resolved ticket (median)
- **87% resolution rate** without human intervention
- **2.1% escalation rate** to human agents (down from 18% with pure prompting)
- **$0.034 average cost** per ticket (GPT-4o-mini for classification, GPT-4o for resolution)
- **94% customer satisfaction** on post-resolution surveys

The cost breakdown surprised me: classification and policy lookup are 73% of tokens but only 12% of cost because they run on the cheaper model.

## The Honest Limitation

**Multi-turn context drift remains unsolved.** After 8+ conversation turns, the agent starts contradicting earlier commitments—promising a refund in turn 3, then denying it in turn 9 because the policy snippet retrieved in turn 8 was slightly different. We mitigate this with a "commitment tracker" node that extracts and re-injects promises, but it's brittle. Long conversations (>15 turns) still require human takeover 34% of the time.

I've tried summarization, sliding windows, and explicit memory stores. Nothing fully eliminates it. If your use case involves extended back-and-forth, budget for human escalation paths.

## What I'd Build Differently

If starting over, I'd invest earlier in **offline simulation**. We now generate 50,000 synthetic tickets from our golden set, mutate them (angry tone, missing info, conflicting requests), and run the full graph against them nightly. Caught three production bugs last month that unit tests missed.

The workflow isn't magic. It's careful state management, ruthless validation, and accepting that some conversations need a human. Ship the deterministic skeleton first. Let the model fill in the gaps.
