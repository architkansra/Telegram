# AI agent workflows

# How I Build AI Agent Workflows That Actually Finish Tasks

I spent four months watching agents stall halfway through real work before I stopped treating them like chatbots with tools bolted on. The difference between a demo and a shipped workflow is not the model. It is the loop around it. Here is the exact structure I use now, with the numbers I measured.

## What I mean by an agent workflow

A chatbot answers a question and stops. An agent workflow takes a goal, picks actions, observes results, and keeps going until the goal is done or it decides it cannot proceed. In practice that loop is: plan, act, observe, replan. Every failure I have seen traces back to one of those four steps being implicit instead of explicit.

## The stack I actually run

- Planner model: Claude 3.5 Sonnet or GPT-4o, depending on which is cheaper that week
- Orchestration: LangGraph with a state object, not a freeform agent class
- Tools: Tavily for search, a Playwright browser, a small SQLite store for memory and run state
- Output validation: Pydantic schemas on every tool input and final answer

LangGraph matters because the state is a dictionary I can inspect mid-run. When something breaks at step nine, I can replay from step seven instead of starting over.

## The five steps I never skip

### 1. Write the goal as a verifiable sentence

Bad goal: "research competitors." Good goal: "produce a table of five competitors with pricing, a one-line positioning statement, and a source URL for each, saved as CSV." If I cannot write a pass/fail check for the output, the agent cannot finish. Vague goals produce vague stopping.

### 2. Define tools with narrow, boring schemas

Each tool does one thing. My search tool returns titles, URLs, and snippets. My browser tool returns cleaned text from one URL. I do not write a tool called `do_research`. I write `search_web(query)` and `fetch_page(url)`. Narrow tools fail in predictable ways, and predictable failures are the only kind you can recover from.

### 3. Cap the loop before it starts

Three hard limits live in the graph config:

- Maximum 12 steps before forcing a human checkpoint
- Token budget of 40,000 per run, with a warning at 30,000
- Two retries per tool call, then a recorded failure, not an infinite retry loop

Before I added these caps, a single bad search result could burn 200,000 tokens while the agent politely retried forever.

### 4. Add a "verify before finish" node

This single change moved my task success rate from 34 percent to 71 percent on a fixed set of 20 golden tasks. The node takes the draft final answer, checks it against the original goal sentence, and asks the model one question: "Which requirement is not yet satisfied, if any?" If the answer is anything other than "none," the loop continues. Most agent failures I see are premature termination, not wrong reasoning.

### 5. Gate side effects behind a human approval

Any tool that writes, sends, or purchases pauses the graph and waits for my click. Read-only steps run automatically. This is not a safety lecture. It is economics. One wrong email to a client costs more than the twenty minutes I spend approving runs.

## The numbers from my last eval

- 20 golden tasks, unchanged for six weeks
- Success rate: 71 percent, up from 34 percent before the verify node
- Median run length: 4.2 minutes
- Median cost: 0.18 dollars per run
- Failure breakdown: 60 percent tool errors, 25 percent bad planning, 15 percent hitting the step cap

The tool-error bucket is why I spend more time on error messages than on prompts. A search tool that returns "no results" with a suggestion of alternate queries beats one that returns an empty array and leaves the model guessing.

## The one honest trade-off

Structure kills autonomy. My workflows finish more often precisely because I removed most of the model's freedom: fixed tool set, fixed step cap, fixed verify question, fixed human gate. A more open agent can handle novel tasks I never anticipated, and mine cannot. I chose reliability over range, and for paid client work that is the right call. If you are building something exploratory, you may want the opposite trade.

## Where I still get stuck

Ambiguous tool failures. When a browser returns a 403 with a JavaScript challenge, the model cannot tell whether to retry, switch tools, or give up. I have not solved this. My current workaround is a fallback rule: after two failed fetches on the same domain, log the URL and stop, then I handle it by hand. It is ugly and it works.

Start with the verify node. It is the cheapest change and it carries most of the value.
