# Freelancing with AI agents

# Freelancing with AI Agents: The Workflow That Cut My Delivery Time in Half

Earlier in my freelance career I was the bottleneck on every project. A client would ask for a small CRUD API, I'd estimate five days, and by day three I'd be deep in boilerplate, auth wiring, and migration scripts. I still write the hard parts by hand, but an AI agent does the scaffolding, and I ship the same scope in two days without raising my rates.

Here's the workflow I actually use, with the numbers that matter.

## 1. Scope the job like an agent can't

Agents are good at filling in patterns, terrible at deciding boundaries. Before I touch any tool, I write a one-page spec in plain English: endpoints, request/response shapes, auth model, error format, and the three or four edge cases that would embarrass me if I missed them. That document becomes the contract I hold the agent to.

If I can't describe the feature in a page, the scope is too fuzzy for an agent and usually too fuzzy for a fixed-price quote. I split it.

## 2. Let the agent scaffold, not decide

I keep two tools in rotation: Cursor for interactive work and Claude Code for longer, multi-file tasks. Aider is my fallback when I want a plain terminal loop I can script. The rule is simple: the agent writes the boring 80 percent, I write the 20 percent that carries risk.

A typical flow for a new service:

- I paste the spec into the agent and ask for the project skeleton: router, models, migrations, Dockerfile, and a Makefile.
- I ask for one endpoint at a time, with the request/response types explicit in the prompt.
- I never let the agent touch secrets, env loading, or deployment config. Those are five-line files and the blast radius of a mistake is too high.

On a recent $1,400 fixed-price API, the scaffold took about ninety minutes of agent time. Doing it by hand used to take a full day.

## 3. Tests are the contract

This is the step most people skip, and it's where agents earn their keep or burn your reputation. I generate tests with the agent, then rewrite the assertions myself.

My checklist before I call anything done:

- Every endpoint has a happy-path test and at least two failure cases.
- I add one integration test that hits a real database, not mocks, because agents love to mock things into passing.
- I run the suite three times in a row. Flaky tests from agent-generated async code are common, and I'd rather find them than my client.

The test suite is what lets me trust the code I didn't write. Without it, I'm just shipping a stranger's work with my name on it.

## 4. Review like a maintainer, not an author

When I review my own hand-written code, I skim. When I review agent output, I read every line, and I run `git diff` with no filters. Agents produce plausible code: correct imports, reasonable names, and a subtle bug buried in the middle of a happy path.

I look specifically for:

- N+1 queries in any
