# Freelancing with AI agents

# How I Run a Solo Freelance Practice With AI Agents Doing the Grunt Work

I charge $95/hour for Python and data work, and my effective hourly rate is closer to $140 because half my billable hours are spent reviewing output an agent produced, not typing it. This piece is about the boring mechanics of that arrangement: which agents I actually use, how I scope work around them, and the one place where they still cost me real money.

## What "AI agent" means in my workflow

I'm not talking about a chat window I paste code into. An agent, for my purposes, is a tool that can take a multi-step task, execute commands in a terminal or browser, read files, and report back. The ones I keep in rotation:

- A coding agent inside my editor that can run tests and fix failures iteratively.
- A research agent that pulls documentation, GitHub issues, and Stack Overflow threads into a single summary before I start a new integration.
- A browser agent that fills out forms, scrapes public data with explicit client permission, and clicks through admin panels I don't want to manually navigate.

I do not let any of them merge code, send emails to clients, or touch production credentials. Everything passes through my hands. That constraint is the whole reason this stays profitable instead of becoming a liability.

## The stack, with real numbers

My monthly tool cost is roughly $120: $20 for the editor agent, $30 for the research agent's API usage on heavy projects, $50 for a terminal-based agent with file access, and $20 for the browser automation layer. I pass none of this to clients as a line item. It's overhead, same as my laptop.

On a typical week I bill about 22 hours. Of those, maybe 6 are pure "agent doing the work while I supervise" hours, 10 are review and integration, and 6 are client calls, scoping, and invoicing that no agent touches. The 6 supervised hours are where the margin lives. If I had to type that code myself, those 6 hours become 14, and suddenly I'm working 30-hour weeks to bill the same 22.

## How I scope a project around agents

The mistake I made early on was selling "AI-accelerated development" as a feature. Clients heard that and expected either a discount or magic. Now I sell outcomes and scope the work so that an agent can carry the load without the client ever knowing.

My scoping rule: if a task can be described in a spec file with inputs, expected outputs, and a test command, an agent can probably do the first pass. If it requires judgment about the client's business, it stays with me.

A recent example: a client needed a weekly report that pulled data from three SaaS APIs, joined it on a customer ID, and emitted a CSV. I wrote the test suite first, spent 45 minutes defining the schema and edge cases, then handed the implementation to the coding agent. It produced working code in about 12 minutes. I spent 90 minutes reviewing, fixing a timezone bug it missed, and wiring up the scheduler. Total billable time: 2.5 hours. Without the agent, that's a 6-hour job. The client paid for 2.5 and was happy with the turnaround.

## Where agents actually fail me

Here's the honest part. The research agent is confident in a way that is actively dangerous. It will summarize a library's API with authority, and roughly one in five summaries contains a hallucinated method or a version mismatch. I now verify every claim it makes by running the code. That verification step costs me about 20 minutes per research task, which eats into the savings.

The browser agent is also fragile. It works on simple, stable interfaces. The moment a site uses shadow DOM, dynamic loading, or aggressive bot detection, it stalls and I'm back to doing it manually. I've stopped promising browser automation on any site I haven't personally tested first.

And there's the trade-off I didn't expect: client trust. When I deliver fast, some clients assume the work is low quality. I've started including a short "what was automated" note in my handoff docs, not to disclose tooling, but to explain that speed came from process, not corner-cutting. That note has cut follow-up questions by about half.

## Pricing and the perception problem

I price by value, not by hours saved. A data pipeline that saves a client 10 hours a week is worth more than 2.5 hours of my time, so I quote a flat fee based on the outcome. The agent makes me efficient; it does not make me cheap. If I priced at cost-plus, I'd be competing on speed with other agent users, and that race ends badly for everyone.

My floor is $95/hour for anything I touch directly. Anything fully agent-generated that I only review goes out at $60/hour, and I tell the client it's "automation-assisted" work. Nobody has ever objected to the lower rate. Several have asked for more of it.

## The limitation I won't pretend away

Context windows. On a codebase larger than about 15,000 lines, the coding agent starts losing track of imports, duplicating utility functions, and "fixing" things that aren't broken. I've learned to break large projects into modules under 4,000 lines and feed them in separately. That's manual orchestration work the agent can't do for me, and it's the reason I still cap my practice at roughly one major client project at a time.

## If you're starting out

Don't buy five agents. Buy one. Pick the agent that handles the task you hate most and that you can verify with a test command. For me that was code generation, because tests tell me immediately whether the output is real. Use it on three real projects before you decide it's worth your money. Most people quit after one bad result, and one bad result is guaranteed. The skill isn't prompting. The skill is knowing when the agent is wrong, and that only comes from being burned a few times.
