# Freelancing with AI agents

# How I Built a Multi-Agent Pipeline to Handle Freelance Web Development

When I took on three backend integration contracts at the same time, I knew my standard development loop would break. Writing boilerplate CRUD endpoints, mapping third-party webhooks, and writing integration tests by hand takes roughly twenty hours per client. 

Instead of turning down contracts or working eighty-hour weeks, I decoupled myself from the manual execution phase. I built a local pipeline of coordinated AI agents to draft, test, and package features before I ever open a pull request.

Here is the exact architecture, the configuration I use, and the trade-offs that come with running an agent-assisted freelance practice.

---

## The System Architecture

The biggest mistake developers make when freelancing with AI is treating it as an interactive chat window. Pasting code back and forth between an IDE and a browser tab is slow and context-poor.

To make agentic freelancing profitable, the execution must run autonomously in a sandbox. My pipeline uses three distinct roles orchestrated via a lightweight Python harness:

```
[Client Spec / Ticket]
         │
         ▼
 ┌───────────────┐
 │ 1. Architect  │ ──> Breaks spec into task manifest + Pytest definitions
 └───────────────┘
         │
         ▼
 ┌───────────────┐
 │ 2. Developer  │ <──┐ Runs code in isolated Docker container
 └───────────────┘    │ Loops until tests pass
         │            │
         ▼            │
 ┌───────────────┐    │
 │ 3. Reviewer   │ ───┘ (Sends diffs back if linting or tests fail)
 └───────────────┘
         │
         ▼
[Human Verification & PR]
```

### Agent 1: The Architect (Decomposition)
The architect agent takes a raw client brief—often messy user stories or Jira tickets—and produces two artifacts:
1. A structured JSON schema defining inputs, outputs, database migrations, and error boundaries.
2. A failing test suite written against the client’s existing test framework.

### Agent 2: The Developer (Execution)
The developer agent receives the test suite and the current project context. It works inside an isolated Docker container with access to a bash tool. It writes code, executes the test suite, reads the stderr trace if tests fail, and iterates until the suite passes.

### Agent 3: The Reviewer (Static Analysis)
The reviewer agent parses git diffs. It runs `ruff`, `mypy`, and security checks (`bandit` or `semgrep`). If the developer agent introduced unnecessary dependencies, insecure database queries, or type errors, the reviewer rejects the patch and sends it back to the developer with a targeted feedback prompt.

---

## A Minimal Working Orchestration Script

I keep the core logic simple using standard API calls and function calling rather than heavy orchestration frameworks. Here is a simplified version of the execution loop that drives the developer agent:

```python
import os
import subprocess
from openai import OpenAI

client = OpenAI(api_key=os.environ["API_KEY"])

def run_tests_in_sandbox() -> tuple[int, str]:
    """Runs tests inside the isolated container and captures output."""
    result = subprocess.run(
        ["docker", "exec", "dev-sandbox", "pytest", "tests/generated/"],
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stdout + result.stderr

def dev_agent_loop(task_description: str, max_iterations: int = 5) -> bool:
    iteration = 0
    history = [
        {"role": "system", "content": "You are a senior engineer.
