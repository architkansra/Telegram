# AI agent workflows

# Building AI Agent Workflows That Actually Finish the Job

I've shipped four agent workflows into production over the past two years — two that worked well, one that was quietly retired, and one that I rebuilt three times before it stopped embarrassing me. The thing I wish someone had told me on day one: an agent is not a chatbot with tools attached. It's a state machine where the model makes decisions about which state to enter next, and your job is to constrain those decisions until the failure modes become boring.

This is the playbook I now start from.

## What I Mean by "Agent Workflow"

A workflow is a defined set of steps with a goal. An agent is a model choosing the next step. Put them together and you get something that decides, acts, observes, and decides again — until it either finishes or hits a boundary you set.

The simplest version I still use looks like this:

```python
from langgraph.graph import StateGraph, END

class State(TypedDict):
    question: str
    plan: list[str]
    results: list[dict]
    final: str

graph = StateGraph(State)
graph.add_node("plan", make_plan)
graph.add_node("act", run_tools)
graph.add_node("reflect", check_done)
graph.set_entry_point("plan")
graph.add_edge("plan", "act")
graph.add_conditional_edges("reflect", route, {"done": END, "again": "act"})
```

That's it. Plan, act, reflect, route. Everything fancy is a variation on this loop.

## The Four Patterns That Cover 90% of Cases

**1. ReAct (Reason + Act).** The model alternates between thinking and calling a tool. Works for research, lookup, multi-step math. I use it when the number of steps is unknown but bounded — say, "find the pricing page for three competitors and compare."

**2. Plan-and-execute.** One model call produces a plan; cheaper, faster calls execute each step. I switched a customer-support triage agent to this pattern and cut token cost by roughly 60% while keeping accuracy the same. The planner is the expensive brain; the executor can be a smaller model.

**3. Router.** A classifier sends the request to a specialist. Use this when you have distinct domains — billing vs. technical vs. sales. Don't make one agent do everything.

**4. Tool-use with retry.** The agent calls a tool, and if the result is malformed or empty, it retries with adjusted arguments. This is the pattern most people skip, and it's the one that separates demos from production.

## Building a Minimal Agent That Doesn't Spiral

The failure mode I see most often: the agent loops. It calls the same tool with the same arguments, gets the same result, and calls again. The fix is not a smarter model. The fix is a `visited` set and a hard step cap.

```python
MAX_STEPS = 8

def run(question):
    state = {"q": question, "steps": 0, "seen": set()}
    while state["steps"] < MAX_STEPS:
        action = decide(state)
        key = (action.tool, tuple(sorted(action.args.items())))
        if key in state["seen"]:
            return escalate(state)  # break the loop deliberately
        state["seen"].add(key)
        result = call_tool(action)
        state = update(state, result)
        if is_done(state):
            return state["final"]
    return escalate(state)
```

Eight steps. That number is not sacred — I've used 5 for simple lookups and 15 for research tasks — but I've never found a reason to go above 15. If your task needs more, it needs decomposition into sub-tasks with their own caps, not a bigger cap.

## Memory: Keep It Boring

I tried vector memory early on. It added latency, cost, and a retrieval-failure mode I couldn't debug. For most workflows, two kinds of memory are enough:

- **Working memory:** the current task state, held in the graph. Short, structured, explicit.
- **Long-term memory:** a small key-value store of facts the user has confirmed ("prefers metric units", "company has 40 employees"). Inject the relevant facts into the system prompt at the start of each run.

I keep long-term memory to under 500 tokens per user. Past that, retrieval quality drops and the model starts contradicting itself. If you need more, summarize aggressively and re-confirm with the user.

## Orchestration: Single Agent vs. Crew

My rule: start with one agent. Add a second only when you can name the specific failure the first one has and show that a separate prompt fixes it.

Multi-agent setups (CrewAI, AutoGen, LangGraph with subgraphs) are genuinely useful for parallel research — three agents reading three sources simultaneously, then a synthesizer merging. They are genuinely painful for anything sequential, because handoffs lose context and you spend more time debugging the seams than the work.

One concrete pattern that works: a "researcher" agent gathers facts into a structured JSON object, a "writer" agent turns that object into the deliverable, and a "checker" agent verifies claims against the object. Three agents, one shared schema, clear boundaries. I've used this for report generation and it holds up.

## Evaluation: The Unsexy Part

I maintain a test set of 30–50 representative tasks with expected outcomes. Not unit tests — outcome tests. "Given this input, does the final artifact contain these three facts and avoid these two claims?" I run the suite weekly and after any prompt change.

Two metrics I actually track:
- **Completion rate** (did it finish within the step cap?)
- **Fact accuracy** (did a human or a checker model verify the claims?)

I stopped tracking "tool call success rate" because a successful call that returns wrong data is still wrong. Judge the artifact, not the plumbing.

## Guardrails I Don't Skip Anymore

- **Input validation before the agent runs.** Reject empty, oversized, or off-topic inputs. Saves money and prevents weird failures.
- **Output schema enforcement.** If the deliverable must be JSON, parse it and fail loudly if it isn't. Don't trust the model to format
