# Developer productivity with AI

# I Stopped Fighting My Editor and Let AI Handle the Boring 40% of My Job

I spent about six months treating AI coding assistants like a novelty. Tab completion on steroids. Then I actually sat down and measured where my week went, and the result was embarrassing: roughly 40% of my engineering time went to mechanical work that didn't require judgment — writing boilerplate, translating between formats, chasing down API docs, refactoring repeated patterns, and writing tests for trivial branches.

That's the part I now hand off. Here's the exact setup, numbers, and the one trade-off nobody warns you about.

## The Audit That Changed My Mind

Before adopting anything, I logged one week in 15-minute blocks. The breakdown:

- 31% — actual feature work requiring design decisions
- 24% — reading and navigating code I didn't write
- 19% — tests, types, and boilerplate
- 14% — documentation, PR descriptions, commit messages
- 12% — debugging and reproduction

The last three buckets (45% total) were where AI helped. The first two were where it mostly got in the way.

I'm explicit about this split because most "AI productivity" posts skip it. The tool isn't a multiplier on all of your work. It's a multiplier on the mechanical third.

## My Actual Stack

I use three things in combination. Each has a different job.

**1. An in-editor completion tool** (I've used Copilot and Cursor's tab; both are fine). Job: inline completion for boilerplate, test scaffolding, repetitive transforms. I set it to suggest only on explicit trigger, not on every keystroke — constant ghost text destroyed my flow.

**2. A chat assistant with my repo context.** Job: "explain this module," "where is X configured," "what does this regex actually do." I keep it scoped to files I point at. Unscoped queries return confident nonsense.

**3. A terminal agent for repetitive shell work.** Job: "rename this variable across the repo and update the tests," "generate a migration from this diff." I review every diff it proposes. Always.

The combination matters. Using just completion, I got maybe 8% time back. Using all three with clear role boundaries, I got to 25–30%.

## The Workflow That Actually Stuck

Here's a concrete example from last month. I needed to add CSV export to a report endpoint.

1. **Scaffold** — asked the chat assistant: "Given this existing JSON endpoint, what's the minimal change to add CSV?" Got a 4-line diff plus a missing-content-type header I'd have forgotten.
2. **Types** — completion tool filled in the `CsvRow` interface from the JSON shape. I checked field names against the DB schema. One was wrong (it hallucinated a `created_at` that was actually `created`). Caught it because I check.
3. **Tests** — asked the agent to generate tests for the three branches: empty, single row, unicode in names. It produced 11 tests. Two were wrong (they asserted on formatting I didn't care about). I deleted them, kept nine.
4. **PR description** — pasted the diff, got a summary. Rewrote the "why" paragraph myself because the model doesn't know my team's context.

Total: about 45 minutes. My estimate without AI: 2.5 hours. The saving was real, but notice what I did in each step: I checked, deleted, and rewrote. The AI never shipped anything alone.

## Numbers From Three Months of Tracking

I kept a simple log: task, estimated time without AI, actual time with AI, error rate.

- Boilerplate-heavy tasks (new CRUD endpoint, migration, config file): **60–70% faster**. This is where the tool shines.
- Debugging: **roughly neutral**. Sometimes faster at "what could cause this," sometimes a confident wrong answer that cost me 20 minutes to disprove.
- Architecture decisions: **slower if I let it influence me.** I now ban AI from design discussions. Its suggestions sound plausible and average, which is the enemy of good design.
- Code review: **modestly faster** for me as reviewer — the assistant summarizes the diff. As author, I write my own PR descriptions now; the generated ones were too generic and reviewers started skimming.

Net: about 25% more shipped per week. Not 10x. Not even 2x. But consistent, and compounding.

## The Honest Trade-Off

Here's the part I think people understate: **AI makes me faster at producing code and slower at understanding it.**

When I write code by hand, I build a mental model as I go. When I accept a generated block, I skip that step. Three weeks in, I caught myself modifying a module I didn't really understand, because the assistant had written most of it. The change I made was locally correct and globally wrong. It took a full day to untangle.

The fix I landed on: **for any code I didn't write, I read it before editing it.** Not skim — read. If I can't explain a function in one sentence, I ask the assistant to explain it, then verify the explanation against the code. This costs 3–5 minutes per module. It's the price of the speedup.

The second trade-off: **dependency on the tool's availability.** When my completion tool had an outage for two hours, my flow broke harder than I expected. I'd atrophied the "just type it" muscle. I now do one task a week fully by hand to keep it.

## What I'd Tell Someone Starting Out

1. **Measure first.** Log a week before adopting anything. Otherwise you can't tell whether you're faster or just busier.
2. **Assign roles.** Decide what each tool is for. Mixing them ("just ask the AI anything") produces inconsistent results.
3. **Never ship unreviewed generated code.** Review it as strictly as a junior's PR. The model will confidently invent APIs that don't exist.
4. **Keep design and architecture human.** Use AI for the "how," never the "what" or "why."
5. **Read before you edit.** Compensate for the lost mental model explicitly.

The 25% is real and worth it. But it comes from discipline, not from the tool. The tool is a fast typist with amnesia. Treat it like one.
