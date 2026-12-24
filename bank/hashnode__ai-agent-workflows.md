# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent three months building an agent that would research a topic, draft a summary, and file it into a notes folder. The first version ran for eleven minutes, called the search API forty-seven times, and produced a paragraph that confidently cited sources that did not exist. The second version, after I stopped letting the model decide its own loop boundaries, finished in under ninety seconds and cost me about four cents per run. This article is about the gap between those two versions.

## What an agent workflow actually is

An agent is not a chatbot with extra steps. It is a loop: observe state, decide an action, execute it, observe the result, repeat until done. The model is the decision-maker; your code is the body. That separation matters. If the model both decides and executes, you get the eleven-minute disaster. If your code enforces the contract, you get something you can run in production.

A useful workflow has three parts. A planner that breaks the goal into steps. Tools the agent can call, each with a strict schema. And a controller that decides when to stop. Most tutorials focus on the planner and ignore the controller. That is why most demos fail on real inputs.

## The stack I landed on

I use Python 3.11, LangGraph for the state machine, and a small set of hand-written tools. LangGraph over LangChain because I want explicit state transitions I can read in a debugger. I tried CrewAI for two weeks; it is pleasant for demos and painful when an agent loops, because the abstractions hide the loop.

My tool set for the research agent:

- `search_web(query: str) -> list[Result]` — wraps a search API, returns five results with title, snippet, url.
- `fetch_page(url: str) -> str` — fetches and strips HTML to plain text, truncated to 4000 tokens.
- `write_note(path: str, content: str) -> None` — writes markdown to a local folder.
- `finish(summary: str) -> None` — terminal tool. Calling it ends the run.

Four tools. That is the ceiling I have found useful. Past six, the model starts confusing them. Past ten, it invents parameters.

## The controller is the whole game

The failure mode that bit me hardest was not bad answers. It was runaway loops. The model would search, read a page, decide it needed more context, search again, read another page, and never converge. Sometimes it would call `search_web` with the same query three times and act surprised each time.

My controller enforces four rules:

1. **Hard step cap.** Twenty tool calls maximum per run. The graph raises if exceeded. This single change cut my worst-case cost by roughly 90%.
2. **Dedup on tool calls.** Before executing, hash `(tool_name, canonical_args)`. If seen before, return a cached result with a note that says "already done, try something else." The model usually pivots.
3. **Forced finish.** After step fifteen, I inject a system message: "You have five steps remaining. Summarize what you have." This alone moved completion from ~60% to ~95% on my eval set.
4. **Strict output schema.** Every tool returns JSON with a fixed shape. No prose. Prose in tool results is how you get the model to hallucinate context.

## Eval before you tune

I built a set of thirty inputs with expected behaviors, not expected answers. "Should call search_web at least once." "Should not call fetch_page more than three times." "Should end with finish." These are cheap to check and catch regressions fast. Answer-quality evals came later, and only after the behavioral ones were green.

My first eval suite took an afternoon to write and has saved me from at least a dozen bad prompt changes. The prompt change that felt clever almost always broke something measurable.

## Cost and latency numbers

On my eval set, median run is 6.2 seconds and 0.0043 USD with a small model. P95 is 22 seconds and 0.019 USD. The long tail comes from pages that are slow to fetch, not from the model. I added a three-second timeout on `fetch_page` and a fallback to the snippet, which cut P95 latency in half.

I use a small model for tool selection and a larger one only for the final summary. This two-tier split cut costs by about 60% versus using one large model throughout, with no measurable drop in task success on my set.

## One honest limitation

Tool schemas are a contract, and models violate contracts when the schema is ambiguous. I spent two days debugging a case where the model passed `path` as a list because my description said "file path or paths." The fix was changing the description to "single file path as a string." No code change. The honest limitation is that a lot of agent reliability is description-writing, and descriptions are hard to test. I still do not have a good way to regression-test a tool description change beyond re-running the eval set and eyeballing diffs.

## Where I would start today

If I were building this from scratch now, the order would be: write the tools with strict schemas first, then the controller with caps and dedup, then a trivial planner that just loops, then evals, then prompt tuning. Most people do it backwards and wonder why their agent is flaky. The model is the last thing to optimize. The scaffolding is the product.

That is the whole thing. Forty-seven API calls down to four tools and twenty steps. The eleven-minute version was not smarter. It was just less constrained. Constraint is the feature.
