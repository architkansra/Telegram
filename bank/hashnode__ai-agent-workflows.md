# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

I spent about four months building AI agent workflows for a client before I figured out the pattern that actually holds up in production. The first version of our "autonomous research agent" looked great in a demo and fell apart the moment it hit real inputs. This is the approach I settled on after that failure.

## What an Agent Workflow Actually Is

An AI agent workflow is a pipeline where a language model makes decisions at multiple steps — not just one prompt and one response. The model reads intermediate results, decides what to do next, calls tools, and loops until some stopping condition is met.

The mistake I made early: treating the agent like a single smart function. It isn't. It's a state machine that happens to use an LLM as its router.

## The Architecture I Use Now

I build everything as three separate layers. Mixing them is where most projects go sideways.

**Layer 1: Tools.** Small, deterministic functions with narrow contracts. `search_web(query: str) -> list[Result]`, `read_url(url: str) -> str`, `write_file(path, content)`. No LLM logic inside. Each tool validates its own inputs and returns structured data, not prose.

**Layer 2: The router.** The LLM. Its only job is to look at the current state, pick the next tool, and pass arguments. I constrain it hard: a fixed tool list, JSON-only output, and a max iteration count of 12. Twelve is a number I arrived at empirically — above 15, failure rates climb steeply and costs stop being predictable.

**Layer 3: The orchestrator.** Plain Python (or your language of choice). It owns the loop, holds state, enforces the iteration cap, logs every step, and decides when the agent is done versus stuck. The LLM never decides when to stop. That was my biggest lesson.

## A Concrete Example: A Content Research Agent

Here's a workflow I built that researches a topic and produces a structured brief. Six steps.

1. **Seed.** User gives a topic, e.g. "comparing vector databases for small teams." Orchestrator initializes state: `{topic, findings: [], sources: [], iteration: 0}`.

2. **Plan.** Router LLM gets the state and outputs a JSON plan: `{"next_tool": "search_web", "args": {"query": "vector databases comparison small teams 2024"}}`. Note I tell it to include the year in queries — recency matters for research, even if the final article stays evergreen.

3. **Execute.** Orchestrator calls the tool, appends results to state. One tool, one step. No parallelism in my version — I tried parallel tool calls and debugging became a nightmare.

4. **Reflect.** After 3-4 findings, the router gets a second prompt: "Given these findings, what's missing? Should we search more or is this enough?" It outputs either `{"action": "search", "query": ...}` or `{"action": "done"}`.

5. **Synthesize.** Once done, a *different* prompt (not the router) produces the final brief from the findings list. Separating routing from writing improved quality noticeably.

6. **Validate.** A cheap check: does the brief cite at least 3 distinct sources? If not, loop back to step 2 with a nudge. Hard cap of 2 validation retries.

## Tools I Actually Use

- **LangGraph** for the orchestrator layer. State graphs map cleanly onto this mental model, and the checkpointing saved me when debugging long runs.
- **Pydantic** for tool schemas and state validation. Every tool input and output is a model. Caught dozens of bugs where the LLM hallucinated a field name.
- **A simple SQLite table** for run logs: `run_id, step, tool, args, result, tokens, latency_ms`. When something breaks at 2 AM, this is what you query.
- **One model for routing, another for writing.** I route with a fast, cheap model and write with a stronger one. Routing doesn't need frontier capability; writing does.

## The Honest Trade-off

Here's the limitation I have to live with: this architecture is verbose. A single-agent script with function calling is 80 lines. My version is closer to 400, plus tests. For a one-off task, that's overkill and I'd just use a single prompt. The layered approach pays off only when the workflow runs more than a few times a week, when failure modes matter, or when someone other than me has to maintain it. For exploratory work, skip it.

Also — and this is the part nobody wants to hear — the iteration cap is a crutch. A well-designed agent shouldn't need 12 steps. If yours regularly hits the cap, your tools are too coarse or your prompts are vague. The cap is a safety net, not a design target. Treat every hit as a bug.

## What I'd Tell Past Me

Start with the orchestrator and the tool contracts before writing any prompts. I did it backwards — prompts first, then scrambled to fit structure around them — and spent two weeks refactoring. Define the state schema on day one. Make the LLM conform to it, never the other way around.
