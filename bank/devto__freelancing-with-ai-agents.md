# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Worked When I Stopped Treating Them Like Fancy Autocomplete

I spent two years treating AI agents as faster autocomplete. Tab, accept, move on. Then in 2023 I lost a $4,200 fixed-price contract because the generated code compiled but silently mishandled a timezone edge case in a billing report. The client caught it, not me. That loss is what pushed me to figure out where agents genuinely help a solo freelancer and where they quietly wreck you.

This is that map.

## The Three Jobs I Actually Delegate

I run a one-person shop doing backend integrations and data pipelines for small SaaS companies. My agent setup is deliberately boring: Claude Code for repo-aware work, Cursor for in-editor loops, and a custom script layer that wraps OpenAI's API for repetitive extraction tasks. Three jobs get delegated. Everything else stays manual.

**Job 1: Boilerplate and scaffolding.** New FastAPI service, new Alembic migration, new Pydantic model from a JSON sample. I describe the contract in plain English, the agent writes the skeleton, I read every line before committing. This saves roughly 90 minutes per new endpoint. The review step is non-negotiable. I've caught wrong default values, missing `nullable=False` on columns, and once a completely fabricated import path that would have failed at runtime.

**Job 2: Test generation against existing code.** I feed the agent a module plus its docstrings and ask for pytest cases covering happy path, null inputs, and boundary values. I then delete about a third of what it produces because the tests assert implementation details rather than behavior. The remaining two-thirds are genuinely useful and have caught two regressions in the last six months.

**Job 3: Data wrangling scripts.** CSV normalization, schema mapping, one-off ETL for client migrations. These are throwaway scripts where I don't care about long-term maintainability. Agents are excellent here. I still eyeball the output against a sample of ten rows.

## The Pricing Shift

The interesting part isn't speed. It's pricing.

When I quoted before agents, I priced by estimated hours plus margin. Now I price by outcome. A data migration that used to take me three days bills at $1,800 flat. With agents it takes me one day. My effective hourly rate roughly triples, but only because I stopped billing hours. The moment I tried billing hours after adopting agents, clients asked why a "simple" task took so long. Outcome pricing removes that conversation entirely.

I also added a line item to every proposal: "AI-assisted development with human review of all deliverables." Clients don't object. Two have asked follow-up questions. Zero have withdrawn.

## Where I Got Burned

Three failure modes, in order of how often they've bitten me.

**Silent correctness bugs.** Agents optimize for plausible code, not correct code. A generated SQL query that uses `INNER JOIN` instead of `LEFT JOIN` returns clean results on small test data and silently drops rows in production. I now require every generated query to run against a fixture with at least one null foreign key before I ship it.

**Context drift in long sessions.** Past roughly 40,000 tokens of conversation, the agent starts forgetting constraints I stated early. "Use only stdlib" becomes "import requests." I restart sessions aggressively and keep a `CONSTRAINTS.md` file in the repo that I re-paste at the top of each new session. Costs me thirty seconds. Saves hours.

**Overconfidence in unfamiliar domains.** I had an agent generate a Stripe webhook handler. It looked right. The signature verification was wrong in a way that would have accepted forged events. I caught it because I'd read the Stripe docs years ago and recognized the discrepancy. If it had been a domain I didn't know, I would have shipped it. Rule I now follow: I don't let agents write code in domains where I couldn't write it myself from memory. They accelerate me in areas I already understand. They don't substitute for understanding.

## The Setup That Matters More Than the Model

People ask which model is best. Wrong question. The answer that mattered for me was tooling around the model.

- A `CLAUDE.md` or `.cursorrules` file at repo root with conventions, forbidden imports, and naming patterns. Reduces review time by about 40%.
- Git hooks that run `ruff`, `mypy`, and the test suite before commit. The agent's first draft never passes all three. The feedback loop is what makes the second draft good.
- A snippet library of my own past solutions that I feed as context. Agents are better at adapting my style than inventing one.

The model itself is maybe 20% of the outcome. The surrounding discipline is the other 80%.

## The Honest Trade-off

Here it is: I'm faster and I earn more per hour, but my work feels less like craft and more like review. I used to write code the way a carpenter cuts wood. Now I write prompts and inspect output. Some days that's fine. Some days I miss the actual typing. I've started reserving one afternoon a week for a personal project where I write everything by hand, no agents, just to keep the skill alive. It's slower and worse and I enjoy it more than anything I ship to clients.

If you're considering this path, my advice is specific: don't adopt agents to work less. Adopt them to work differently, price differently, and guard the quality gate yourself. The moment you trust the output without reading it, you're not freelancing with AI. You're freelancing on borrowed time.

---

*What's your review process for agent-generated code? I'm curious whether other solo devs have found stricter or looser approaches than mine.*
