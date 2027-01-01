# AI agent workflows

# How I Structure AI Agent Workflows

The first agent I built looped forever. It had a web search tool, a scratchpad, and a stop condition I thought was airtight. It wasn't. After the third redundant search, I realized that giving a model tools is not the same as giving it a process. What fixed it was not a smarter model, but a stricter workflow.

I now treat an AI agent as a state machine with four mandatory blocks: plan, act, observe, and remember. The model does not roam freely. It moves between these blocks under hard constraints I define in code.

## My stack

I use LangGraph for orchestration, Pinecone for long-term memory, and Postgres for short-term state. The inference endpoint is an OpenAI-compatible API, but the logic does not depend on any single provider. I run three distinct calls per turn:

- Planner: temperature 0.1, max tokens 500
- Executor: temperature 0.3, max tokens 1,500
- Verifier: temperature 0.0, max tokens 300

I cap tool retries at three and set a hard timeout of sixty seconds per agent step. If a workflow hits either limit, it halts and returns the last valid state to a human queue.

## The workflow pattern

Every agent I deploy follows the same sequence.

**1. Plan.** The planner receives the user goal and the current state. It outputs a single next action in JSON: the tool to call, the arguments, and the expected success criteria. It is forbidden to chain more than one tool call per turn.

**2. Act.** The executor runs the tool. I wrap every tool in a try/except block. A failure returns an error object to the observer, not a crash to the user.

**3. Observe.** The verifier reads the tool output and compares it against the success criteria from the plan. It returns one of three signals: `continue`, `retry`, or `complete`. A retry increments a counter; after three failures, the workflow escalates.

**4. Remember.** Before the next turn, I write the result and the verifier's signal to Postgres. I also embed the summary into Pinecone with a namespace tied to the user session. Future turns retrieve the top five most relevant memories by cosine similarity.

## Example: research-to-draft pipeline

Here is a concrete workflow I use to turn a source URL into a publication draft.

**Step 1 — Extract.** The planner selects a reader tool. The executor pulls the HTML and strips navigation, ads, and boilerplate. Output: clean text, roughly 3,000 to 8,000 tokens depending on the page.

**Step 2 — Outline.** The planner reads the clean text and generates a six-point outline. The verifier checks that each point maps to a section in the source text. If a point is hallucinated, it triggers a retry with a stricter prompt.

**Step 3 — Draft sections.** The executor writes each section separately, retrieving relevant chunks from Pinecone for context. I process sections in batches of two to stay within rate limits.

**Step 4 — Assemble.** A final verifier checks word count, tone consistency, and citation presence. If the draft is under 800 words or missing source links, it loops back to the draft step.

**Step 5 — Save.** The completed draft writes to Postgres with a status of `pending_review`. No agent publishes directly.

## Pseudocode for the loop

```python
state = initial_state(goal=user_goal)
max_turns = 10

for turn in range(max_turns):
    plan = planner.invoke(state)
    if plan.action == "FINISH":
        break

    result = execute_tool(
