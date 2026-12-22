# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years putting agent-based systems into production across three different companies. Most tutorials show you a clean diagram: user asks → agent thinks → tool calls → answer returns. Reality looks different. Here's what I've learned building workflows that don't fall over when users do unexpected things.

## The Architecture That Survives Contact

My current default stack: **LangGraph** for orchestration, **PostgreSQL** for state persistence, **Redis** for the message queue, and **OpenTelemetry** for observability. I've tried LangChain's older agent executor, AutoGen, and custom loops. LangGraph's checkpointing and human-in-the-loop primitives are the only ones that have handled production edge cases without constant patching.

A minimal viable agent workflow needs four components:

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Ingestion  │────▶│  Planner    │────▶│  Executor   │────▶│  Verifier   │
│  (normalize)│     │  (decompose)│     │  (tools)    │     │  (critique) │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
```

Each component is a separate node with its own retry policy, timeout, and fallback. The planner node, for instance, gets 3 retries with exponential backoff (2s, 4s, 8s) before escalating to a human reviewer queue. The executor has a hard 30-second timeout per tool call—anything longer gets killed and retried once with a simplified prompt.

## State Management: The Part Everyone Gets Wrong

Don't stuff everything into the LLM context window. I learned this after a workflow that worked fine in testing started hallucinating when real users sent 50-message conversations. Now I persist structured state to Postgres at every node transition:

```python
# Simplified checkpoint schema
class WorkflowState(TypedDict):
    user_id: str
    session_id: str
    original_request: str
    plan: List[PlanStep]
    completed_steps: List[CompletedStep]
    current_step_index: int
    tool_results: Dict[str, Any]
    error_count: int
    human_review_required: bool
```

The planner writes a plan (max 8 steps, each with a tool name, expected input schema, and success criteria). The executor reads one step at a time, executes, writes the result, increments the index. If the verifier rejects a step output, we decrement the index and re-plan from that point—not from scratch. This alone cut our rework loops by 60%.

## Tool Design: Constraints Over Freedom

Early on I gave agents access to 40+ tools "just in case." Error rates hovered around 35%. Now I cap at 8 tools per workflow, each with strict JSON Schema validation on input and output. A tool that returns unstructured text gets wrapped in a parser that either extracts structured data or throws a retryable error.

Example tool definition that actually works:

```python
class SearchKnowledgeBase(BaseModel):
    query: str = Field(min_length=3, max_length=200)
    filters: Optional[Dict[str, List[str]]] = Field(default=None)
    max_results: int = Field(default=5, ge=1, le=20)

    def execute(self) -> SearchResults:
        # Vector search + keyword hybrid, returns structured chunks
        ...
```

The planner sees the schema, not the implementation. This means I can swap the underlying search from Pinecone to Weaviate to PostgreSQL pgvector without touching the agent logic. I've done this twice now—takes about 4 hours including tests.

## The Verification Loop That Catches Hallucinations

Every executor output passes through a verifier node before state advances. The verifier is a separate LLM call with a focused prompt:

> "You are a quality checker. Given the original request, the plan step, and the tool output, determine if the step succeeded. Check: 1) Does the output match the expected schema? 2) Does it answer the step's success criteria? 3) Are there obvious hallucinations (made-up IDs, impossible dates, contradictory claims)? Return PASS/FAIL with specific reason."

This catches about 12% of executor outputs that would otherwise propagate garbage downstream. The verifier itself has a 95% agreement rate with human reviewers on a sample of 500 cases. The 5% disagreement is almost always borderline cases where the verifier is stricter—acceptable trade-off.

## Human-in-the-Loop Without Blocking

Three triggers escalate to human review:
1. **Error count > 2** on the same step (prevents infinite retry loops)
2. **Verifier FAIL** on a step marked `critical: true` in the plan
3. **User explicitly requests** via a "talk to human" button in the UI

The human reviewer sees the full state: original request, plan, all completed steps with tool inputs/outputs, and the current stuck step. They can either provide corrected output (which gets written to state and the workflow continues) or rewrite the remaining plan. Average resolution time: 3 minutes. We handle ~200 escalations/day with 2 part-time reviewers.

## Observability That Lets You Sleep

Every workflow run emits structured logs to OpenTelemetry with these attributes:
- `workflow.id`, `workflow.version`, `workflow.name`
- `node.name`, `node.duration_ms`, `node.status` (success/retry/fail/escalated)
- `llm.model`, `llm.tokens_in`, `llm.tokens_out`, `llm.latency_ms`
- `tool.name`, `tool.duration_ms`, `tool.status`

I have a Grafana dashboard showing p50/p95/p99 latency per node, error rate by tool, escalation rate by workflow type, and token cost per successful completion. Alert fires if any workflow's success rate drops below 85% over a 100-run window. This has caught two regressions before users noticed: once when a model provider silently changed token limits, once when a database index went missing after a migration.

## Concrete Numbers From Production

| Metric | Value |
|--------|-------|
| Workflow success rate (no human) | 87% |
| Human escalation rate | 8% |
| Avg workflow duration | 4.2 seconds |
| Avg tokens per workflow | 3,800 |
| Cost per successful workflow | $0.034 |
| Verifier false positive rate | ~3% |
| Planner re-plan rate | 14% |

These numbers are across ~50,000 workflow runs/month on a mix of GPT-4o and Claude 3.5 Sonnet. The cost figure includes all LLM calls, tool executions, and infrastructure.

## The Honest
