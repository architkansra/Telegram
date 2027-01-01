# AI agent workflows

# Building Resilient AI Agent Workflows: From Unstable Loops to Deterministic Pipelines

The most expensive mistake I made when deploying large language models into production was letting an autonomous loop run without explicit structural rails. 

The promise of an open-ended "ReAct" (Reasoning + Acting) loop sounds compelling: provide an LLM with five tools, give it an objective, and let it decide what to execute next until it declares the task complete. In practice, pure autonomous loops suffer from compounding entropy. If each intermediate step has a 95% success rate, a seven-step run leaves you with roughly a 69% chance of reaching the target state without drifting, looping infinitely, or hallucinating tool arguments.

Reliable AI agent workflows are not fully autonomous black boxes. They are deterministic state machines that leverage language models for fuzzy evaluation and dynamic extraction, wrapped within strict code-level boundaries.

Here is how I design production-grade agent workflows that maintain high reliability across thousands of consecutive runs.

---

## The Core Pattern: Router, Worker, Evaluator

Instead of using one mega-prompt that tries to handle routing, computation, and output formatting simultaneously, the workflow splits into discrete, isolated steps. 

```
[User Request] 
       │
       ▼
 ┌───────────┐
 │  Router   │ ──(Selects deterministic track)
 └─────┬─────┘
       │
       ▼
 ┌───────────┐       ┌─────────────┐
 │  Worker   │ ◄───► │ Tool Engine │
 └─────┬─────┘       └─────────────┘
       │
       ▼
 ┌───────────┐       Retry (Max 3)
 │ Evaluator │ ──────────────────────┐
 └─────┬─────┘                       │
       │ Pass                        │
       ▼                             ▼
[Final Output]              [Worker with Feedback]
```

### 1. The Router (Narrowing the Problem Space)
The Router receives raw input and maps it to a predefined intent using structured output. It does not solve the problem; it classifies the task into a rigid schema.

By constraining the model to output a strict schema (such as a Pydantic model), the output can be mapped directly to an internal enum. If the classification confidence is ambiguous, the workflow falls back to a deterministic triage function rather than guessing.

### 2. The Worker (Constrained Context Execution)
The Worker is an agent instance given only the tools necessary for that specific task type. If the Router classifies an input as a "Database Query Task," the Worker prompt receives schemas for SQL execution and table definitions—not documentation search tools, external API integrations, or notification senders.

Limiting tool availability per state node directly reduces context window pollution and drops argument-parsing errors dramatically.

### 3. The Evaluator (Deterministic Validation + Fuzzy Verification)
Never let an agent declare its own output as "correct." 

The Evaluator is a dedicated gatekeeper. It runs two layers of checks:
1. **Deterministic checks:** Does the output
