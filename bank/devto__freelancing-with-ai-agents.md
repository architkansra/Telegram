# Freelancing with AI agents

# How I Actually Freelance With AI Agents

I freelance as a full-stack developer, and roughly half my billable hours now involve an AI agent in the loop. Not chat autocomplete. Actual agents that run commands, edit files, open PRs, and run tests. Here's what that looks like in practice, what I charge, and where it bites me.

## The setup

Primary tool: Claude Code in a terminal, pointed at the client's repo. Secondary: Cursor for small, visual edits. I do not use fully autonomous cloud agents for client work, because I will not put my name on a diff I haven't read.

Workflow for a typical ticket:

1. Client files it in Linear or Jira. I read it and write a three-to-five bullet spec in a scratchpad file in the repo.
2. The agent explores the codebase and proposes a plan. I approve or redirect.
3. The agent implements, runs the test suite, and opens a draft PR.
4. I review the diff line by line, run it locally, and push.

A ticket that used to take six hours takes about two and a half. I bill hourly at $95, so the client pays roughly $237 instead of $570. I make less per ticket, but I ship about twice the volume, and monthly revenue moved from around $6k to around $9k.

## Pricing

I keep hourly billing, never fixed price, because agent speed is unpredictable. Fixed price would eat the upside. I tell clients upfront: "I use AI tooling; you pay for my judgment, not my keystrokes." Most don't care. Two clients asked for discounts. I said no, and kept both.

## Where it breaks

Agents hallucinate dependencies. Twice an agent added a package that wasn't in the lockfile, and tests passed locally because `node_modules` was stale. It was caught in CI. Now I always run `npm ci` in a clean container before opening a PR.

Messy repos make it worse. Clients with no tests and no types get poor results, because the agent has nothing to verify against. I add a 20% premium on those projects, or decline.

## The honest limitation

Context. Agents forget decisions across sessions. I keep a `DECISIONS.md` per project and paste relevant chunks into the prompt, but I still lose around fifteen percent of a session re-explaining things. Persistent memory that actually works would be worth paying for.

## Takeaway

Bill for judgment. Review every diff. Never hand a client raw agent output. The margin is in speed plus trust.
