# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months last year debugging a multi-agent system that was supposed to automate our code review pipeline. The architecture looked clean on paper: a planner agent, a coder agent, a reviewer agent, and a tester agent, all orchestrated by a supervisor. In practice, it hallucinated file paths, got stuck in loops, and once tried to refactor a 3,000-line legacy module into a microservice at 2 AM.

Here's what I learned building agent workflows that survive contact with production.

## The Core Pattern: Plan → Execute → Verify → Loop

Every reliable agent workflow I've seen follows this cycle. The planner doesn't write code—it produces a structured task list with acceptance criteria. The executor takes one task at a time, writes the diff, and hands off to the verifier. The verifier runs tests, lints, and checks against the acceptance criteria. If anything fails, the loop restarts with the error context fed back to the planner.

```python
# Minimal orchestrator skeleton
class AgentWorkflow:
    def __init__(self, planner, executor, verifier, max_retries=3):
        self.planner = planner
        self.executor = executor
        self.verifier = verifier
        self.max_retries = max_retries
    
    def run(self, goal: str):
        plan = self.planner.create_plan(goal)
        for task in plan.tasks:
            for attempt in range(self.max_retries):
                diff = self.executor.execute(task)
                result = self.verifier.verify(diff, task.criteria)
                if result.passed:
                    break
                task.context = result.errors  # feed back for retry
            else:
                raise WorkflowError(f"Task failed after {self.max_retries} attempts: {task.id}")
```

This looks simple. The devil is in the interfaces between agents.

## Structured Outputs Are Non-Negotiable

Free-text communication between agents fails. The planner outputs JSON. The executor expects JSON. The verifier returns JSON. I use Pydantic models for every handoff:

```python
class Task(BaseModel):
    id: str
    description: str
    files_to_modify: list[str]
    acceptance_criteria: list[str]
    context: dict = {}

class VerificationResult(BaseModel):
    passed: bool
    errors: list[str]
    coverage_delta: float
    lint_issues: list[str]
```

When the executor receives a task, it knows exactly which files to touch and what "done" looks like. No ambiguity, no "I think you meant..." loops.

## Tool Access: Give Agents Real Tools, Not Shell Access

Early versions let agents run arbitrary bash commands. Bad idea. An agent with `rm -rf` access will eventually use it. Instead, wrap every capability in a typed function:

```python
@tool
def read_file(path: str) -> str:
    """Read a file from the workspace. Path must be relative to repo root."""
    # validation, sandboxing, logging
    ...

@tool
def write_file(path: str, content: str) -> None:
    """Write content to a file. Creates parent directories if needed."""
    ...

@tool
def run_tests(pattern: str = "test_*.py") -> TestResult:
    """Run pytest with the given pattern. Returns structured results."""
    ...
```

The agent's system prompt lists available tools with signatures. It calls them by name with JSON arguments. The orchestrator executes the function and returns the result. This gives you audit trails, rate limiting, and the ability to swap implementations (local vs. CI vs. staged environment) without changing the agent.

## Context Management: The 80/20 Rule

Agents drown in context. A 50-file codebase exceeds most context windows once you add conversation history, tool results, and error traces. My rule: **never pass more than 8,000 tokens to any single agent call.**

Strategies that work:
- **Summarize aggressively**: After each task, have a summarizer agent condense the conversation to 500 tokens of "what changed and why."
- **RAG for codebase context**: Index the repo with embeddings. When the planner needs to understand a module, it queries the index instead of reading entire files.
- **Checkpoint state**: Persist the workflow state (plan, completed tasks, current task, error history) to a database. If the orchestrator crashes, it resumes from the last checkpoint.

## The Verification Agent Is Where Quality Lives

Don't skimp here. My verifier runs:
1. **Syntax/lint** — ruff, mypy, eslint (parallel, <10 seconds)
2. **Unit tests** — only tests touching modified files (pytest --co, ~30 seconds)
3. **Integration smoke** — a curated subset of 15 critical-path tests (~2 minutes)
4. **Acceptance criteria check** — LLM evaluates the diff against the task's criteria list

If any stage fails, the verifier returns structured errors. The executor gets a fresh attempt with those errors as context. After three failures, the task escalates to a human with a Slack message containing the full trace.

## One Honest Trade-off

**Latency kills iteration speed.** A single task cycle (plan → execute → verify) takes 45–90 seconds with GPT-4-class models. A 20-task feature takes 15–30 minutes end-to-end. I've tried smaller models for the executor—Llama-3-70B runs 3x faster but fails verification 40% more often. The math only works if you parallelize independent tasks, which requires a planner that correctly identifies independence. That's still a research problem for me.

## What I'd Build Next

If I started over, I'd invest first in:
1. **A local evaluation harness** — synthetic tasks with known-good diffs to measure agent accuracy before deploying
2. **Deterministic replay** — record every agent decision, tool call, and model output so failures are reproducible
3. **Human-in-the-loop checkpoints** — not just on failure, but on high-risk files (auth, payments, migrations)

The workflow pattern is solid. The engineering around it—observability, evals, rollback—is where the time goes. Plan for that.
