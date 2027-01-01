# AI agent workflows

# How I Structure AI Agent Workflows

I stopped treating LLMs as chatbots and started treating them as workers on an assembly line. My first agent workflow cost fourteen dollars in API calls and returned a blank spreadsheet. The second one worked because I stopped asking the model to "do research" and instead gave it a fixed sequence: plan, act, verify, repeat.

Here is the pattern I use, the tools I reach for, and where it breaks down.

## The core loop

Every agent workflow I build follows four stages. The model never gets a single open-ended prompt. It gets a role, a toolset, and a stop condition.

1. **Planner** — breaks the goal into ordered subtasks.
2. **Executor** — runs one subtask using a specific tool.
3. **Reviewer** — checks the output against success criteria.
4. **Router** — either accepts the result, sends it back to the executor with feedback, or halts after a maximum number of attempts.

I cap the loop at three iterations. Without a hard stop, an agent can spiral into expensive token consumption while chasing its own tail.

## A concrete example: research brief generator

I built a workflow that takes a list of URLs, extracts claims, cross-references them, and outputs a markdown brief with citations.

### Step 1: Define the schema

Before writing any agent logic, I define the input and output contracts.

Input:
```json
{
  "topic": "remote work productivity",
  "sources": ["https://example.com/study-1", "https://example.com/article-2"],
  "max_iterations": 3
}
```

Output:
```markdown
## Research Brief: Remote Work Productivity

### Key Findings
- Claim 1 ... [Source: URL]
- Claim 2 ... [Source: URL]

### Conflicts
- Source A says X; Source B says Y.
```

If the executor returns something that does not match this shape, the reviewer rejects it.

### Step 2: The tools

I give the executor access to exactly three tools:

- **Fetch** — retrieves HTML from a URL and strips navigation boilerplate.
- **Extract** — reads cleaned text and pulls out claims relevant to the topic.
- **Compare** — takes two extracted claims and flags contradictions.

I do not give it general web search. General search introduces too many variables and makes debugging nearly impossible.

### Step 3: The planner prompt

The planner receives the topic and source list. It outputs a JSON task list like this:

```json
[
  {"step": 1, "action": "fetch", "target": "https://example.com/study-1"},
  {"step": 2, "action": "extract", "target": "step_1_output"},
  {"step": 3, "action": "fetch", "target": "https://example.com/article-2"},
  {"step": 4, "action": "extract", "target": "step_3_output"},
  {"step": 5, "action": "compare", "target": ["step_2_output", "step_4_output"]}
]
```

### Step 4: Execution and state

I persist every step in a SQLite table. Each row stores the step number, tool used, input, output, and reviewer verdict. If iteration two fails, iteration three starts from the last accepted state, not from scratch.

Typical run metrics for this workflow:
- Average token usage: 8,000–12,000 tokens per brief.
- Cost: roughly $0.40–$0.70 per run depending on model pricing.
- Success rate: about 90% on structured extraction, compared to roughly 60% when I used a single-shot prompt.

## Tools I actually use

- **
