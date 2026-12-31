# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Moved My Bottom Line

I'm a freelance software consultant, and I want to be honest about something: the first six months I "used AI," I wasn't using agents at all. I was pasting code into a chat window and copying answers back. That's autocomplete with extra steps. Real agents — tools that take a goal, plan steps, execute them, and report back — changed my economics in a way chat never did. Here's what actually happened, including the parts that hurt.

## What I mean by "agent" (and what I don't)

A chatbot answers a question. An agent does a job. Concretely, an agent is a loop: it receives a task, breaks it into subtasks, calls tools (terminal, browser, file system, APIs), checks its own output, and iterates until it hits a stop condition.

The ones I've put into production work:
- **Cursor's agent mode** for codebase-level changes (refactors, test generation, bug fixes across files).
- **Claude Code** for terminal-driven tasks where I want diffs I can review line by line.
- **n8n with an LLM node** for client reporting pipelines — pull metrics from three sources, summarize, draft an email.
- **A small custom agent** (Python + Anthropic API + tool use) that researches a competitor's pricing page and writes a structured comparison into a spreadsheet.

I'm not using anything exotic. No multi-agent swarms, no autonomous deployment to production without my review. The boring, single-purpose agents are the ones that paid off.

## Where agents actually saved me hours

**Code review and test generation.** I used to spend ~4 hours on a typical bug-fix ticket: reproduce, fix, write regression tests, update docs. With Cursor's agent scoped to "fix the failing test in `payments/` and add coverage for the edge case in the issue," that's down to ~90 minutes — and most of that is me reading the diff. Over a month, that's roughly 20 hours back.

**Client reporting.** One retainer client wanted a weekly summary pulling from Stripe, PostHog, and their support inbox. I built an n8n workflow that runs Sunday night, drafts the summary, and lands in my drafts folder. I edit for tone and send Monday morning. That was ~6 hours/week of copy-paste-and-format work; now it's 40 minutes of editing.

**Research synthesis.** When a client asks "how does our competitor's onboarding compare to ours," I used to spend a day. An agent that screenshots flows, extracts copy, and produces a comparison table gets me 80% there in an hour. I still verify every claim manually.

Net effect: my billable hours per week didn't drop. My *revenue* per hour of my own attention went up, because I stopped doing work that didn't require my judgment.

## Pricing: I did not discount, and here's why

The trap freelancers fall into: "AI made this faster, so I'll charge less." That's a race to the bottom where you compete on speed against a tool.

What I do instead: fixed-scope pricing based on value delivered, not hours logged. Example: a landing page build I used to quote at $1,200 (18 hours of my time, ~$67/hour effective). With agents handling scaffolding, copy drafts, and accessibility checks, I finish in ~6 hours. Same $1,200. Effective rate ~$200/hour. I'm not hiding the AI use — I tell clients I use AI-assisted tooling the same way I tell them I use React and Tailwind. Nobody discounts for using a framework.

The one exception: tasks that are genuinely commoditized (data entry, basic CRUD screens) — I pass those to cheaper contractors or fixed-price templates. Agents made the middle of my service ladder more profitable; they didn't make the bottom tier worth keeping.

## The failure modes I paid for

**Hallucinated APIs.** An agent confidently used a method that didn't exist in the version of a library we were on. I shipped it, the build failed in CI, and I spent three hours untangling it. Lesson: pin versions in the prompt, and always run the test suite before trusting an agent's diff. The agent is fast; verification is still mine.

**
