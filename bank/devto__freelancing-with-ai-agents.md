# Freelancing with AI agents

# Freelancing with AI Agents: How I Actually Use Them (and Where They Break)

I started treating AI agents as junior contractors about a year into my freelance career, and that mental shift mattered more than any tool choice. The ones that worked weren't chatbots I asked questions to. They were agents I gave a task, a deadline, and a folder, then walked away from.

Here's what that looks like in practice.

## The Setup I Run

I keep a simple split between "thinking" work and "doing" work, and I only hand the doing to an agent.

My stack:

- **Claude Code** for anything touching a real codebase. It reads files, runs tests, opens PRs. I give it a branch and a spec, not a vague prompt.
- **Cursor** for smaller, single-file edits where I want to stay in flow and review inline.
- **A small Python script** (about 40 lines) that wraps an LLM API and pipes repo context in for repetitive tasks: renaming across files, generating test stubs, writing migration scripts.
- **n8n** for client-facing automations — the "agent" that runs nightly, not the one I babysit.

Total recurring cost: roughly $40/month in API spend plus the tools I already owned. The n8n instance runs on a $6/month VPS.

## Three Workflows That Actually Earn Money

**1. The "first pass" refactor.** A client sends a 2,000-line module and wants it split into services. I spend 20 minutes writing a spec: target structure, naming rules, which tests must stay green. The agent does the mechanical splitting in ~10 minutes. I review for 45 minutes. Total: ~90 minutes for work I used to bill 4–5 hours. I still bill the client the same rate — I just take on more clients.

**2. Test backfill.** Most freelance gigs inherit codebases with zero coverage. An agent can generate pytest/Jest skeletons from function signatures in minutes. The catch: I never ship generated tests without reading them, because they confidently assert wrong things. But even reading and fixing, I'm 3x faster than writing from scratch.

**3. Client reporting automation.** One n8n workflow pulls hours from my tracker, joins it with git commit metadata, and drafts a weekly status email. I review and send. This alone recovered about 3 hours a week I used to spend on admin.

## The Honest Trade-off

Here's the limitation nobody puts in the marketing: **agents are great at tasks with a verifiable end state and terrible at tasks with taste.**

A refactor with tests that pass is verifiable. "Make this codebase feel cleaner" is not, and an agent will happily produce a diff that passes tests but reads like noise. I learned this the hard way on a $1,200 gig where I handed over agent output I hadn't carefully reviewed. The client pushed back on naming consistency, and I ended up redoing half the work on my own dime.

So now I have a rule: **if I can't write an acceptance check in under two minutes, I don't delegate it.** That single rule fixed most of my quality problems.

## Pricing Reality

I did not raise my rates when I started using agents. I kept rates flat and increased throughput. That was the right call for the first six months while I built trust in the output. After that, I started quoting "complexity-based" pricing — fixed fee for a defined deliverable rather than hourly — which captures the efficiency without clients ever needing to know how I produced it.

One thing I don't do: I never tell clients I used an agent unless they ask. Not because it's dishonest, but because it invites the wrong conversation. The deliverable is the same quality; the tool is my business.

## Getting Started (If You're New to This)

1. Pick one repetitive task you do weekly. Make it concrete: "rename X across the repo," not "improve the codebase."
2. Write the spec as if explaining to a new hire on their first day. Be that specific.
3. Run it, review the diff line by line the first five times.
4. Only after five clean runs do you stop reading every line.

The agents don't replace your judgment. They replace your typing. That distinction is the whole game.
