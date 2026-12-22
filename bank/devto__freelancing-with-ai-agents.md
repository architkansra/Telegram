# Freelancing with AI agents

# How I Run a One-Person Freelance Shop With AI Agents

I sell outcomes, not hours. Clients pay for a working feature, a cleaned dataset, or a documented API, and they do not care how many keystrokes it took. AI agents are the reason I can quote a two-week project and deliver it in five days without hiring anyone. This is the setup I actually use, what it costs, and where it still breaks.

## What I mean by "agent"

Not autocomplete. An agent is a program that can read files, run commands, search the web, and loop until a task is done. In my shop I keep three:

- A terminal coding agent that can edit a repo and run the test suite.
- An IDE agent for inline refactors while I review.
- A research agent that fetches docs and summarizes them into a notes file.

I treat them like junior contractors. They do the first draft. I own the judgment.

## My stack

- Repo template with linting, tests, and a Makefile. Agents fail less when the rules are encoded.
- A `AGENTS.md` file at the repo root with project conventions, forbidden patterns, and the exact test command.
- One long system prompt per client project saved as a file, so context survives across sessions.
- A separate scratchpad repo where agents dump research before anything touches client code.

Nothing exotic. The leverage comes from discipline, not from a clever tool.

## Workflow for a typical project

1. Scope call. I write a one-page spec with acceptance criteria as checkboxes.
2. Agent scaffolds the project from my template and writes a failing test for each criterion.
3. I review the tests. This is where I catch misunderstandings before any code exists.
4. Agent implements against the tests, running them after each change.
5. I review the diff in chunks, not as one giant PR. I reject anything I cannot explain in one sentence.
6. Agent writes the README and a short runbook. I rewrite the client-facing parts.
7. I run the full suite plus a manual smoke test, then ship.

Steps 2 through 6 used to be the whole job. Now they are mostly review.

## Where the time actually goes

Roughly, on a medium-sized web feature:

- Research and spec: 4 hours. Unchanged. Agents do not reduce thinking.
- Scaffolding and tests: 1 hour instead of 6.
- Implementation: 3 hours instead of 12.
- Review and fixes: 4 hours. This went up.
- Docs and handoff: 1 hour instead of 3.

Net: about 13 hours instead of 25. I quote the same price I always did and keep the margin.

## The honest limitation

Agents are confident about wrong dependencies. They will happily import a package that does not exist, pin a version with a known CVE, or write a migration that drops a column. My rule: every new dependency gets a manual check, and every database change gets a rollback script written by me, not by the agent. The review step is not optional polish. It is the job. If you skip it, you are not freelancing with agents, you are gambling with someone else's production data.

## Pricing and client communication

I price by outcome and never mention the agent. Clients buy a result. When a project finishes early, I use the spare time on documentation and a Loom walkthrough, which is what actually earns referrals. I do tell clients that I use automated tooling for boilerplate, because transparency protects the relationship if a bug surfaces later.

## Getting started

Do not start on a paid client project. Pick a small open-source task or a personal script. Write an `AGENTS.md` with three rules. Run the agent on a branch, review every line, and note what it got wrong. After three small projects you will know which tasks to delegate and which to keep. The skill is not prompting. The skill is knowing what to reject.
