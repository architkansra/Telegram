# Freelancing with AI agents

# How I Built an Agentic Freelance Pipeline to Deliver Client Projects

When I shifted from billing by the hour to fixed-scope freelancing, my profit margin stopped depending on the clock and started depending on my throughput. If a $4,000 backend integration takes forty hours, my effective rate is $100/hr. If I can deliver the same tested, production-ready codebase in twelve hours, my rate jumps to over $330/hr.

To make that shift without burning out or delivering shoddy code, I stopped writing boilerplate by hand and built a pipeline of specialized AI agents. I treat these agents not as autocomplete engines, but as junior developers operating inside strictly isolated environments.

Here is the exact architecture of my freelance delivery pipeline, the tools I use, and the single major limitation you need to account for before selling this capability to clients.

---

## The Three-Agent Architecture

Instead of relying on a single mega-prompt, I split the client delivery process into three discrete roles, each running in its own script with isolated state.

```
Client Input (Transcript / Brief)
               │
               ▼
┌──────────────────────────────┐
│     1. Spec Agent            │ ──> Generates OpenAPI spec, schema, & task list
└──────────────────────────────┘
               │
               ▼
┌──────────────────────────────┐
│     2. Execution Agent       │ ──> Writes code inside a sandboxed Docker container
└──────────────────────────────┘
               │
               ▼
┌──────────────────────────────┐
│     3. Reviewer Agent        │ ──> Runs linters, tests, and validates edge cases
└──────────────────────────────┘
               │
               ▼
     Human Review & PR
```

### 1. The Spec Agent (Discovery to PRD)

Clients rarely hand over clean technical specifications. Usually, I receive a disjointed brief, a Figma file, and thirty minutes of call transcripts. 

My first agent runs locally via a Python script using the Anthropic API. Its sole job is to parse unstructured input and output three files:
- `requirements.md` (Functional scope and explicit out-of-scope boundaries)
- `schema.sql` or `models.py` (The data layer)
- `tasks.json` (An ordered list of atomic implementation steps)

Here is a simplified version of the system prompt for this step:

```python
SPEC_SYSTEM_PROMPT = """
You are a Principal Software Architect. Your job is to ingest raw client 
transcripts and requirements, then output a strict implementation plan.

Rules:
1. Every task in tasks.json must be atomic (affecting no more than 2 files).
2. Define explicit edge cases for authentication, null states, and validation.
3. Output valid JSON only for the task list. Do not write application code yet.
"""
```

I do not proceed until I manually review `requirements.md` and send it to the client for sign-off. Locking the spec down early eliminates scope creep before a single line of code is written.

### 2. The Execution Agent (Sandboxed Implementation)

Once the spec is locked, the Execution Agent takes over. I run this agent inside an ephemeral Docker container with network access restricted only to package registries (npm, PyPI).

The runner loops through `tasks.json`. For each task, the agent receives:
- The current repository tree.
- The specific target file.
- The interface definitions it must respect.

Instead of outputting markdown text blocks, the agent calls tool functions: `
