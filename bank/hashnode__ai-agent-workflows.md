# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that worked perfectly in my notebook and failed spectacularly in production. The agents would hallucinate tool calls, get stuck in loops, or silently drop context between handoffs. Here's what I learned building workflows that survive contact with real users.

## The Architecture That Held Up

My production setup uses three layers:

**Orchestrator layer** — A single LangGraph state machine that owns the conversation lifecycle. It doesn't do reasoning; it routes. Every agent registers its capabilities as a JSON schema, and the orchestrator validates inputs/outputs against those schemas before passing control.

**Specialist agents** — Each handles one domain: code generation, data retrieval, document synthesis. They're stateless functions with strict contracts. No shared memory, no implicit context. If Agent B needs something from Agent A, it's passed explicitly in the payload.

**Verification layer** — Every agent output passes through a lightweight validator before the user sees it. For code: syntax check + unit test execution in a sandbox. For data: row-count assertions against known baselines. For text: a second LLM call with a strict rubric (factual consistency, tone, completeness).

This cost me about 40% more latency per turn, but eliminated the class of bugs where an agent confidently returns garbage that propagates downstream.

## Concrete Tool Choices

| Layer | Tool | Why |
|-------|------|-----|
| Orchestration | LangGraph (v0.1+) | Explicit state, human-in-the-loop checkpoints, retry policies |
| Agents | Instructor + Pydantic v2 | Structured outputs with validation, no parsing gymnastics |
| Verification | Custom validators + pytest for code | Deterministic checks beat LLM-as-judge for latency/cost |
| Observability | LangSmith + custom event log | Full trace reconstruction, not just metrics |

I tried AutoGen and CrewAI early on. Both are fine for prototypes. Neither gave me the per-node control I needed for production guardrails — specifically, the ability to intercept a tool call, mutate its arguments, and retry without the agent knowing.

## The Pattern That Reduced Hallucination by 80%

**Tool schemas as contracts, not suggestions.**

Every agent receives a system prompt that includes the exact JSON schema for each tool it can call. The schema includes `description` fields that read like API docs: required parameters, enum constraints, examples of valid/invalid calls.

```python
# Example: strict schema for a code execution tool
execute_code_schema = {
    "type": "object",
    "properties": {
        "language": {"type": "string", "enum": ["python", "javascript", "sql"]},
        "code": {"type": "string", "minLength": 1, "maxLength": 5000},
        "timeout_seconds": {"type": "integer", "minimum": 1, "maximum": 30, "default": 10}
    },
    "required": ["language", "code"],
    "additionalProperties": False
}
```

The orchestrator validates the agent's tool call against this schema *before* execution. Invalid calls get rejected with the specific validation error, and the agent retries. After two failures, the orchestrator escalates to a human or falls back to a simpler path.

This eliminated the "agent invents a parameter that doesn't exist" failure mode entirely.

## Handling Context Without Exploding Token Budgets

My agents don't share a conversation history. They share a **structured context object** that the orchestrator maintains and prunes.

```python
@dataclass
class WorkflowContext:
    user_request: str
    retrieved_docs: List[Document] = field(default_factory=list)
    generated_artifacts: Dict[str, Artifact] = field(default_factory=dict)
    validation_results: List[ValidationResult] = field(default_factory=list)
    turn_count: int = 0
```

Each agent receives only the fields it declares as dependencies. The code agent gets `user_request` and `retrieved_docs`. The synthesis agent gets `generated_artifacts` and `validation_results`. Nothing else.

Pruning strategy: after each turn, the orchestrator drops `retrieved_docs` older than 3 turns unless flagged as "pinned" by a validation step. This keeps context under 8k tokens for 95% of workflows.

## The Honest Trade-off

**You lose emergent behavior.**

Tight contracts, explicit handoffs, and validation gates mean agents can't "figure it out together" in unexpected ways. I've had stakeholders ask why the system doesn't spontaneously discover a better approach like a human team would. It doesn't. It executes the workflow you designed.

If your problem needs open-ended exploration, this architecture fights you. If your problem needs reliable, auditable, debuggable execution — this is the architecture that ships.

## What I'd Build Next

A **workflow compiler** that takes a directed graph of agent specs + validation rules and emits the LangGraph boilerplate, the Instructor models, the pytest harness, and the observability wiring. Right now I copy-paste 300 lines of scaffolding for each new workflow. That's the real bottleneck — not the agent logic, not the prompts, the glue code.

---

*Running this in production since Q3. Happy to share the scaffold repo if there's interest — drop a comment.*
