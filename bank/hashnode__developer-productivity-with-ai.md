# Developer productivity with AI

# The AI Pair Programmer I Actually Use Every Day

I write code for a living, and for the past couple of years my most-used tool hasn't been an IDE plugin or a framework — it's been a conversational AI sitting in a browser tab next to my editor. Not because it writes my code. It doesn't, and I'll get to that. But because it compresses the boring parts of my job into seconds, and that compression compounds across a week in a way that's hard to appreciate until you measure it.

Here's what I actually do with it, what I don't do, and the one trade-off nobody talks about.

## The Three Tasks Where It Pays Off

### 1. Boilerplate and plumbing

I keep a running file of prompts I've refined over months. When I need a FastAPI router with Pydantic validation, a Prisma schema migration, or a GitHub Actions workflow with caching, I don't start from scratch. I paste a template prompt like:

> "Write a FastAPI router for a `/users` resource. CRUD endpoints. Use Pydantic v2 models. Include pagination with `limit` and `offset` query params defaulting to 20 and 0. Add a try/except around the DB calls that raises HTTPException 500 with a sanitized message. No comments."

That last line — "no comments" — matters. Comments in AI-generated code are usually noise, and stripping them forces the model to spend tokens on logic instead of narration.

The output is never perfect. I'd estimate 70% usable on first pass. But 70% of a 200-line file is 140 lines I didn't type, and the remaining 60 lines take me four minutes to fix instead of twenty to write.

### 2. Translating between formats

This is the most underrated use case. I had a legacy config file in YAML that needed to become a Terraform variables block. I had a JSON schema that needed to become TypeScript interfaces. I had a SQL query that needed to become a parameterized Prisma query.

These are mechanical tasks. The AI does them in seconds. I spend my time reviewing the output, which is the part that actually requires judgment.

### 3. Reading code I didn't write

When I inherit a repository, the first thing I do is paste the entry point into a long-context model and ask:

> "Summarize what this service does in 5 bullets. Identify the main data flow. List the 3 most likely places a bug would hide."

This isn't perfect — the model hallucinates about architecture it doesn't fully understand. But it gives me a map. I read the code with the map in hand, and I catch things faster because I know where to look.

## What I Don't Use It For

**Architecture decisions.** The model will confidently propose a microservices split for a codebase that should be a monolith. It optimizes for the shape of code that looks right, not code that will be maintainable in 18 months.

**Debugging logic I care about.** I'll paste an error message and ask for likely causes. That's useful. But I won't let it "fix" the code — I've lost an hour chasing a fix that compiled and passed tests but silently changed business logic. The model doesn't know what the code is supposed to do. Only I do.

**Writing tests for code I haven't thought about.** AI-generated tests often assert the implementation rather than the contract. They pass. They're worthless. I write tests by hand or use AI to scaffold test *structure* (fixtures, setup, teardown) while I write the assertions.

## The Trade-Off Nobody Mentions

Speed is the obvious benefit. The hidden cost is **skill atrophy on the mechanical layer**.

I've noticed that when I use AI heavily for a month, I'm slower when I can't use it — on a plane, in a secure environment, during an outage. My fingers remember less. The muscle memory for writing a migration by hand, for remembering the exact `kubectl` flag, for recalling a regex — it fades.

This is the same thing that happened with calculators and arithmetic, and with GPS and navigation. It's probably fine. But it's worth being honest about. I've started doing "no-AI Fridays" once a month where I write everything by hand. It's slower and mildly painful, and I think that's the point.

## A Concrete Setup That Works For Me

- **Editor:** VS Code with Copilot for inline completion (tab to accept, never accept whole blocks)
- **Chat:** A separate browser tab for the conversational work described above
- **Prompts:** A `prompts.md` file in my home directory with 15-20 refined prompts I reuse. I version-control it.
- **Rule:** Never paste secrets, customer data, or proprietary code into a model I don't control. I use a local model for sensitive codebases.

## The Honest Limitation

The biggest limitation isn't accuracy. It's **context**. The model doesn't know my team's conventions, my deployment quirks, or the fact that `legacy_users` table has a weird nullable column that breaks every ORM. I have to supply that context every time, and I get lazy about it, and then I get output that's technically correct and practically wrong.

The fix isn't a smarter model. It's a better prompt that includes the constraints. I've started prepending a 4-line "project context" block to every prompt:

> Stack: Python 3.11, FastAPI, Postgres via SQLAlchemy. Convention: snake_case, no ORM magic. Constraint: don't touch the `legacy_users` table.

That single block has saved me more debugging time than any model upgrade.

## Closing

AI in my workflow is a junior developer who types 200 words a minute, never gets tired, and has zero institutional knowledge. Treat it like that — useful, fast, and in need of supervision — and it's the best tool I've ever had. Treat it like a senior engineer and you'll ship bugs you don't understand.

The productivity gain isn't in the code it writes. It's in the code I don't have to write, the formats I don't have to translate, and the codebases I can onboard to in an afternoon instead of a week. That's real, and it's measurable: my PR throughput went from roughly 8 per week to 12, and my after-hours debugging time dropped noticeably.

But I still write the tests by hand. That part, I'm not outsourcing.
