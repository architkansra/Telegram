# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Works in Practice

I run a solo freelance practice building web apps and internal tools for small businesses. Before I started using agents, a typical project meant 60 billable hours of me typing boilerplate, writing tests I already knew the shape of, and assembling documentation nobody wanted to write. Today my delivery time on the same scope is closer to 40 hours, and the quality of what I ship is higher, not lower. That gap is not magic. It is a set of habits.

This article is about those habits: which agents I actually keep in my workflow, how a project flows from proposal to handoff, what I charge, and where the whole thing breaks down if you are not careful.

## The stack I actually use

I have tried a lot of tools. Most of them did not survive a month. What remains:

- **Claude Code** for repo-wide refactors, dependency upgrades, and writing the tedious half of a test suite. It is the only agent I trust with multi-file edits because I can review a diff before anything lands.
- **Cursor** for inline edits and small completions inside files I already understand. Fast, low-friction, and easy to ignore when it is wrong.
- **n8n** for client workflow automation. I self-host it on a $5 VPS and bill clients a flat setup fee plus a small monthly retainer for maintenance.
- **Playwright** with agent-assisted test generation. I write the happy path by hand and let the agent draft edge cases I would otherwise skip.
- **Whisper (local)** for transcribing discovery calls so I never re-listen to a 45-minute recording.

I do not use agents for architecture decisions, pricing, or client communication. Those are the parts where being wrong costs more than being slow.

## How a project actually flows

1. **Discovery.** I record the call with consent, transcribe it, and feed the transcript to an agent with the prompt: "List the explicit requirements, the implied requirements, and the open questions." I send the open questions back to the client before writing a proposal. This alone cut my revision cycles in half.
2. **Proposal and scoping.** The agent turns the requirements into a task list grouped by milestone. I edit it heavily, especially the estimates, because agents are optimistic about how long integration work takes.
3. **Build.** I write the skeleton: routes, data model, auth boundaries, the parts that define whether the app is correct. The agent fills in handlers, validation, and UI scaffolding. Every diff gets reviewed. No exceptions.
4. **QA.** Agent drafts tests. I delete the ones that test implementation details and keep the ones that test behavior. Then I do a manual pass on the three or four flows that would actually hurt if they broke.
5. **Handoff.** The agent writes a runbook, env var reference, and a "how to deploy" doc from the repo. I rewrite the intro paragraph so it sounds like a human wrote it.

## What the numbers look like

On a typical four-week project I bill roughly 40 hours instead of 60, at $90 per hour, for a $3,600 engagement. Flat-fee projects land between $3,000 and $8,000 depending on integration count. The saved hours are not all profit. Some go into better testing, some into a second review pass, and some into the proposal work that used to get skipped.

n8n retainers run $150 to $400 per month per client. They are the most predictable income in the practice because the work is bounded and the failure modes are well understood.

## The honest limitation

Agents are confident about dependencies that do not exist. They will happily import a package that was renamed two versions ago, or call a method with a plausible signature that was never implemented. Early on I shipped a broken deploy because I skimmed a diff instead of running it. The fix was not a better agent. The fix was a rule: nothing ships without a green test run and a local smoke test of the main flow.

There is a second trade-off nobody mentions. When an agent writes most of your code, your hands-on skill in that
