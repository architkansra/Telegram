# AI agent workflows

# Building Reliable AI Agent Workflows

I first started experimenting with autonomous task completion when the core tension between planning and reacting became impossible to ignore in every prototype. What followed was a cycle of trial, error, and refinements that I still use when I need a system that doesn’t just run once, but runs reliably over multiple attempts.

### A Workflow That Doesn’t Guess

Every agent workflow I build starts with three fixed boundaries, not because they’re trendy, but because they keep the system from ballooning into useless complexity.

1. **Goal framing** – I write the objective as a single, verifiable condition. Instead of “analyze this topic,” I phrase it as “determine whether the input contains at least three distinct claims about renewable energy.” This lets the agent know exactly when to stop.

2. **Tool budgeting** – I assign a hard limit on tool calls per cycle. In my setup, five calls max keeps the average cost under $0.10 per run on a standard per-token pricing model, and more importantly, it prevents the agent from looping uselessly through APIs.

3. **Output validation** – Before passing the agent’s result to the next stage, I run a lightweight check: does the response match the expected format? If not, the loop restarts with a truncated prompt. This step alone catches about 80% of “hallucinated” outputs before they cascade.

### The Loop I Use

The heart of any workflow I publish is a simple conditional loop. Here’s the pattern, stripped of framework-specific syntax but kept concrete:

```
max_iterations = 5
iteration = 0
while iteration < max_iterations:
    iteration += 1
    result = agent.run(current_prompt)
    if validate(result):
        break
    current_prompt = f"Previous attempt failed. Try again. Goal: {original_goal}"
```

In practice, I’ve seen this loop terminate in as few as two iterations for well-scoped tasks, and cap out at five for edge cases where the model keeps missing a formatting detail. The key is that the boundary is explicit, not implied.

### Tools That Stay Put

I keep the toolset small and stable. A typical workflow includes:

- **A search or retrieval tool** – used only when the prompt explicitly asks for up-to-date information. I usually add a “prefer local knowledge” clause to avoid unnecessary calls.
- **A calculation or formatting utility** – I prefer a deterministic script over an LLM for tasks like summing numbers or converting units. It costs near zero and returns in milliseconds.
- **A language model** – I choose one with a known token limit and predictable cost structure. The specific model name doesn’t matter for the workflow’s logic; what matters is that I can predict the expense per run.

### One Honest Limitation

The trade-off I’ve accepted is that stricter guardrails mean slower turnaround. Every additional validation step, every loop cap, every format check adds latency. In my experience, adding a second validation pass typically adds 300–600 milliseconds to the total runtime, and if I’m chasing near-perfect accuracy, the iteration count creeps upward, pushing the cost per task higher. I don’t try to eliminate that trade-off; I just make sure the boundaries are visible so I can adjust them when speed matters more than precision, or vice versa.

### Closing Thought

What keeps these workflows useful months—or years—from now is that they’re not built around a specific model’s quirks or a fleeting prompt engineering trick. They’re built around conditions, limits, and checks that stay valid regardless of which model sits under the hood. If you’re designing something meant to outlast the current hype cycle, start with those three boundaries, and let the agent work within them.
