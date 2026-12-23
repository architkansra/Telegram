# Developer productivity with AI

# I Gave My Entire Workflow to AI for 90 Days. Here's What Actually Stuck.

Six months ago I was spending roughly 40% of my coding time on boilerplate — writing CRUD endpoints, generating test cases, formatting config files, and the endless cycle of "search docs, copy snippet, adapt, debug." I decided to systematically test every AI tool I could get my hands on and keep only what measurably saved time without degrading code quality. This is the honest result, including the two tools I uninstalled.

## The Setup

I work on a mid-size SaaS product — roughly 120k lines of TypeScript, a Node backend, React frontend, Postgres. My team is four engineers. Nothing exotic. I tracked everything in a simple spreadsheet: task type, time before, time after, number of edits needed on generated code, and whether it made it through review unmodified.

I tested GitHub Copilot (inline completions), Cursor (full IDE with chat), Claude for architecture discussions, and a couple of CLI tools. I gave each a fair shot — two weeks minimum — before deciding.

## What Earned a Permanent Spot

**1. Inline completions for the boring 60%**

Copilot's inline suggestions are genuinely useful for one category of work: code that follows a clear pattern. Writing a new React component that mirrors an existing one? It gets 90% right. Adding a new field to a Zod schema and updating the corresponding Prisma model, validation, and form? It tracks the pattern across files if you're in a single file long enough for context. I estimate I save about 2-3 hours per week here. The catch: it over-suggests. I disabled it for prose and commit messages because the noise-to-signal ratio was terrible.

**2. Chat-driven debugging — but only with full context**

I moved my debugging workflow into Cursor's chat panel. The key was pasting the entire error trace, the relevant code, and the input that caused it — not just the error. When I gave it full context, it found the root cause on the first try about 70% of the time. When I gave it just the error, it hallucinated fixes that compiled but broke other tests. That's a massive gap, and it's entirely about input quality.

**3. Test generation with a specific prompt**

This was the biggest surprise. I use a prompt template that I've refined over months:

```
Generate unit tests for the following function. 
Cover: happy path, empty input, null input, boundary values, 
and one adversarial case. Use Jest. Do not mock dependencies 
that are pure functions. Explain each test case in one sentence 
before the code.
```

The "explain each test case" constraint is what made it useful — it forces the model to articulate its reasoning, which I can skim to catch wrong assumptions before running anything. Generated tests that pass on first run: about 60%. The other 40% needed one or two corrections, mostly around mock setup. Still faster than writing from scratch.

**4. Schema and migration drafting**

I describe the data model change in plain English and ask for a Prisma migration plus the corresponding Zod schemas. This works because the task is highly structured and verifiable. I'd estimate 45 minutes of work becomes 5 minutes plus review.

## What I Uninstalled

**1. AI code review bots on PRs**

I tried three different GitHub-integrated review bots. Every single one produced comments that were either obvious (unused variable, missing semicolon) or wrong (flagging intentional patterns as bugs). The signal-to-noise ratio was so bad that I started ignoring all bot comments, including the ones from my human colleagues that got buried underneath. Removed all of them. Code review stays human.

**2. AI-generated commit messages**

I wanted this to work. It didn't. The messages were either too vague ("update files") or tried to infer intent that wasn't there. I write better commit messages in 15 seconds than any tool I tried. This is pure time waste disguised as automation.

## The Honest Limitation

Here's the thing nobody talks about: AI assistance has a **review tax**. Every line generated is a line I have to read critically. For boilerplate, that tax is low. For anything with side effects, concurrency, or security implications, the tax approaches or exceeds the cost of writing it myself — because I'm now debugging someone else's logic instead of my own.

My rule of thumb: if I can't verify the output in under 60 seconds of reading, I write it by hand. This disqualifies AI from most algorithmic work, anything involving auth flows, and any database query that touches more than two tables. The tools are incredible at pattern completion and mediocre at reasoning. Knowing which is which is the entire skill.

## Numbers

- Weekly hours saved: ~6-8, concentrated in boilerplate and test writing
- Weekly hours lost to review and correction: ~1.5-2
- Net gain: roughly 4-6 hours per week
- Code review rejection rate on AI-assisted code vs. hand-written: statistically identical (I tracked this specifically)

## What I'd Tell Someone Starting Today

Start with one tool. Not three. Pick the pain point that eats the most time and measure it for two weeks before and after. Don't chase the newest model — chase the workflow that fits your actual codebase. And keep a kill list: if a tool adds more friction than it removes after a fair trial, uninstall it without guilt. The market will still be there in six months.

The biggest gain wasn't any single tool. It was the discipline of identifying what I was doing that was actually just pattern-matching, and automating that specifically.
