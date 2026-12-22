# Freelancing with AI agents

# How I Run a Freelance Dev Practice With AI Agents (and Where It Breaks)

I delivered a Next.js dashboard in three days last month that used to take me two weeks. The client paid the same fixed price. The difference was not that I worked faster — it was that I stopped being the only person typing.

I have been freelancing for six years and using AI agents in production work for about eighteen months. Here is the actual setup, the numbers, and the place where it still falls apart.

## What I sell now

My service list shrank and got more expensive:

- Bug fixes and small features: $300–$800 each
- Full feature builds inside an existing codebase: $1,200–$3,500
- Automation scripts and internal tools: $500–$1,500
- Documentation and test coverage passes: $400–$900

I stopped selling "greenfield app from scratch." Agents are bad at architecture decisions that require knowing a business. I am good at that, so I keep it.

## The stack I actually use

I am not loyal to one tool. I rotate based on the job:

- **Claude Code** for repo-wide work: refactors, multi-file features, reading unfamiliar codebases. It understands a directory tree better than anything else I have tried.
- **Cursor** for tight feedback loops when I am actively editing. Tab completion plus inline chat, nothing more.
- **GitHub Copilot** only as a fallback when a client's security policy blocks the others.
- **Aider** when I want git history kept clean and I am pairing on a small, well-defined change.
- **Playwright** for the test suite the agent writes. If tests are not runnable, the agent is guessing.

I also keep a `CLAUDE.md` (or `AGENTS.md`) at the root of every client repo. It contains: stack versions, run commands, forbidden patterns, and the three most common ways past contributors broke things. That file is worth more than any prompt.

## The workflow

1. **Intake.** Client describes the outcome, not the implementation. "Users should be able to export invoices as PDF" — not "add a button that calls jsPDF."
2. **Spec.** I write a one-page spec with acceptance criteria and edge cases. This takes 45–90 minutes and is the highest-leverage hour of the project.
3. **Task slicing.** I break the spec into tasks that each fit in roughly two hours of agent work. Anything larger and the agent loses the thread.
4. **Execution.** Agent implements, runs tests, opens a PR. I review every line. Every. Line.
5. **Verification.** I run the app, click through the feature, and try to break it. Then I run the full test suite.
6. **Delivery.** Loom video walkthrough plus a written changelog. Clients love the Loom. It also protects me in disputes.

## The numbers

On a typical $2,000 feature build:

- Spec and slicing: 2 hours
- Agent execution plus my review: 6–8 hours
- Testing and polish: 3 hours
- Total: ~12 hours

Same project a year ago took 25–30 hours. I now bill fixed price and keep the margin. My monthly revenue sits around $7,000–$9,000 at roughly 22 billable hours a week.

## Where it breaks

Here is the honest part. Agents are confident about wrong APIs. They will import a function that does not exist, reference a config key that was renamed in v3, and write a test that passes because it asserts nothing. I caught a Supabase query last week that would have returned every row in a table because the filter was on the wrong column name. The test passed. The type check passed. Only a manual check caught it.

So my rule: **the agent writes code; I own correctness.** If a bug ships, I fix it for free and I do not blame the tool. That constraint is what keeps me employable.

## The trade-off I accept

Fixed-price billing means I eat the cost when an agent goes down a rabbit hole. Last month I lost four hours fighting a flaky test the agent generated. On hourly billing I would have been paid for that. I chose fixed price because clients prefer it and it forces me to scope tightly, but it means my margin is real only when my slicing is good.

## If you are starting

Do not begin with a client project. Take an open-source repo you understand, pick three small issues, and run them end to end with an agent. Time yourself on review, not just generation. Once you know your actual review speed, you can price honestly. Pricing from generation
