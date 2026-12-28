# Freelancing with AI agents

# How I Run a Freelance Practice With AI Agents (Without Losing the Client Relationship)

I started treating AI agents as junior contractors about a year into my solo practice, and the honest version of the story is less dramatic than the hype. My revenue did not triple. My client list did not explode. What changed is that I stopped spending twelve hours a week on work that no client was actually paying for, and I started spending that time on the parts of the job that justify my rate.

This is the setup I use, the mistakes I made getting here, and the one limitation that still bites me regularly.

## What "freelancing with AI agents" actually means for me

I do not run a fully autonomous agency. I am one person with a handful of clients, mostly in software and data work, and I use agents to do the repetitive middle of each project: scaffolding, drafting, refactoring, summarizing, and first-pass QA. The client-facing judgment stays mine. The contract stays mine. The apology when something breaks stays mine.

Concretely, my stack is boring on purpose:

- A coding agent (I use Cursor and Claude Code interchangeably) for scaffolding, test generation, and refactoring existing repositories.
- A research agent for turning a messy client brief into a structured spec with open questions flagged.
- A documentation agent that turns my commit history and notes into a readable changelog and handoff doc.
- A small automation agent (n8n, self-hosted) that runs nightly jobs: repo backups, dependency scans, draft status reports.

That is four agents. I tried more and the overhead ate the savings.

## The workflow, step by step

A typical engagement, say a six-week build, runs like this:

1. **Discovery call notes to spec.** I paste my raw notes into the research agent with a prompt that asks for: goals, constraints, unknowns, and a list of questions I owe the client before quoting. It usually surfaces two or three questions I would have missed. I send those to the client before writing a line of code.
2. **Scaffold.** Once the spec is signed, I hand the coding agent the spec and ask for a repo skeleton: folder structure, CI, linting, a README with setup steps, and one vertical slice of the feature. I review every file before committing. This step used to take a full day. It now takes about ninety minutes.
3. **Feature work in slices.** I write the feature tests first, by hand, then let the agent implement against them. The tests are the contract. When the agent drifts, the tests fail, and I correct course. I stopped letting agents write both tests and implementation after the third time the tests quietly agreed with a bug.
4. **Refactor pass.** After the feature works, I run a refactor pass focused only on naming, duplication, and dead code. I do not let it restructure architecture. Architecture decisions are where I earn my rate.
5. **Handoff doc.** The documentation agent turns the final repo state into a handoff document: how to run it, how to deploy, what is not covered, and a short "gotchas" section. I edit it heavily, but the skeleton saves me a day.
6. **Status reports.** The automation agent drafts a weekly status email from commit messages and my notes. I rewrite the intro and outro. Clients cannot tell, and I have never had a complaint about tone.

## What I charge and how I frame it

I did not lower my rates when I started using agents. That is the single most important business decision in this whole setup. Clients are paying for judgment, accountability, and a single throat to choke. The agent is my tool, the same way a drill is a carpenter's tool. I charge for the house.

What I did change is scope. Because scaffolding is cheaper for me now, I can include things I used to skip: test coverage, a proper README, a deploy script, a handoff doc. The deliverable is better at the same price, which is what keeps clients from shopping around.

## The honest limitation

Here is the part I would not skip. Agents are confidently wrong about client-specific context. They do not know that the client's production database has a quirk from a 2019 migration. They do not know that the staging environment is actually production with a different DNS record. They do not know that the CTO's "small ask" is a political landmine.

Every time I have let an agent make a decision that depended on something only I knew from working with the client, it has been wrong, and twice it has been wrong in a way that cost me a day of trust repair. So my rule now: agents propose, I dispose, and anything that touches client-specific context goes through me first. That rule is annoying and it is the reason I still have clients.

## If you are starting

Start with one agent and one repetitive task. Do not build a pipeline. Pick the task you resent most, automate it partially, and measure whether you actually got time back or just moved the work around. For me the first win was test scaffolding. It was small, it was repeatable, and it failed safely because tests are easy to verify.

Then add the second agent only when the first one is boring. Boring is the signal that an automation is working. If an agent still surprises you weekly, you are not ready to add another.

The goal is not to remove yourself from the work. The goal is to remove yourself from the parts of the work that were never the point.
