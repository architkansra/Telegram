# AI agent workflows

# Building Deterministic-ish AI Agent Workflows

I stopped treating AI agents like chatbots and started treating them like unreliable junior employees. They can draft, research, and format, but they forget instructions, invent sources, and get stuck in loops. The fix is not a smarter model. It is a stricter workflow.

Here is the pattern I use, the tools I rely on, and the one trade-off I accept.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph of steps where an LLM decides which tool to call next, based on the output of the previous step. It is not a single prompt that hopes for the best. It is a sequence: plan, act, observe, correct, repeat.

I separate the agent logic from the business logic. The agent handles reasoning and tool selection. The tools handle deterministic work like fetching data, writing files, or running calculations.

## My stack

I build these in Python using LangGraph for orchestration, the OpenAI API for model calls, and SQLite for state persistence. I do not use a no-code builder because I need to inspect every transition and cap every loop.

Specific settings I use across projects:

- **Planner temperature:** 0.1
- **Writer temperature:** 0.7
- **Max agent iterations:** 5
- **Tool retry limit:** 3
- **State store:** SQLite table with columns `run_id`, `step`, `status`, `output`, `error`

If a step fails three times, the workflow halts and flags the run for manual review. I do not let agents retry forever.

## A concrete example: research-to-draft workflow

I use this pattern for turning a topic into a published-ready outline. It has five nodes.

**Node 1: Planner**
Input: topic string.  
Output: JSON array of three search queries and one hypothesis.  
Prompt constraint: "Return only valid JSON. No markdown fences."

**Node 2: Search tool**
Runs the three queries against a search API. Returns raw snippets and URLs. This is deterministic Python code; the LLM does not touch the internet directly.

**Node 3: Summarizer**
Input: snippets + hypothesis.  
Output: a 600-word brief with inline citations.  
Constraint: "Do not include claims that lack a source URL."

**Node 4: Critic**
Input: brief + source snippets.  
Output: pass or fail, plus a list of unsupported claims.  
If fail, the workflow loops back to Node 3 with the critic’s notes appended. Maximum two loops.

**Node 5: Writer**
Input: approved brief.  
Output: final draft in Markdown.

Here is a simplified version of the loop guard I write:

```python
MAX_LOOPS = 2

def critic_node(state):
    result = critic_chain.invoke(state["brief"])
    if result["verdict"] == "pass" or state["loop_count"] >= MAX_LOOPS:
        return {"status": "approved", "brief": state["brief"]}
    return {
        "brief": state["brief"] + "\n\nCorrections
