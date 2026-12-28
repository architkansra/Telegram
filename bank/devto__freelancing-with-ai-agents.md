# Freelancing with AI agents

# Freelancing with AI Agents: What Actually Worked for Me

I run a solo software consultancy. Eighteen months ago I was billing 32 hours a week and working 55. The gap was admin, boilerplate, and research — not client code. I started handing chunks of that to AI agents. This is what survived.

## What I mean by "agent," since the word is overloaded

A chatbot answers a question and stops. An agent I'll actually pay for does three things: it takes a goal, uses tools to act on the world, and loops until it finishes or gets stuck. Concretely, that means:

- **Claude Code** reading my repo, editing files, and running the test suite before reporting back
- **Cursor's agent mode** refactoring across multiple files with a linter attached
- **n8n** flows that pull a client's invoice PDF, extract line items, and write them to my accounting sheet
- **Perplexity** with a saved search profile doing first-pass vendor research

If it can't touch a tool and check its own work, it's autocomplete with extra steps. I don't delegate to those.

## The three workflows I actually delegate

**1. Boilerplate and scaffolding.** New client wants a CRUD API in their stack? I point an agent at a template repo with my conventions encoded in a `CLAUDE.md`/`.cursorrules` file, give it the schema, and let it generate routes, models, and tests. I review the diff. This used to eat 6 hours; now it's 90 minutes of review. The rule I enforce: no agent-generated code ships without `npm test` passing locally and a manual read of every changed file.

**2. Proposals and scoping.** I keep a folder of past proposals. An agent gets the new client's brief plus three similar past proposals and drafts a scope with line-item estimates. I rewrite the pricing and tone, but the structure and risk sections are 70% usable. First draft time dropped from 3 hours to 40 minutes.

**3. Admin plumbing.** Expense categorization, meeting note summaries, status emails to clients. n8n + a small model handles 90% of this. I spot-check weekly.

## What the numbers looked like

Before agents: 32 billable hours, 20+ unbillable, $75/hr average rate.

After: 41 billable hours, 11 unbillable, $95/hr on new contracts. The rate increase wasn't me being greedy — faster turnaround on proposals let me take on two larger engagements, and my portfolio of "shipped faster" justifies it. Revenue went up roughly a third, but I'll be honest about where the time actually went: about half the reclaimed hours became billable, and the other half became review and verification that I hadn't planned for.

## The review tax — my one honest limitation

Agents hallucinate. They invent function signatures that don't exist, import packages with the wrong API, and write tests that assert the bug rather than the behavior. I've shipped an agent-written bug exactly once — a subtle off-by-one in date handling that passed tests because the agent also wrote the test. It cost me a Saturday and a free fix.

My response is structural, not aspirational: every agent task has a verification step I do myself, and I never let an agent both write code and write the test for the same unit. I also disclose AI tooling in my master services agreement. Two clients didn't care; one asked for a discount. I declined and they signed anyway.

## How I'd start if I were beginning today

1. Pick the single most repetitive task in your week. Write down the exact steps you do.
2. Give an agent those steps as a system prompt with two or three examples of your actual output. Run it five times on real inputs and grade the results honestly.
3. Add a verification step you control before anything reaches a client. If you can't verify it, don't delegate it.

Skip the "automate your whole business" courses. They're selling the dream; the reality is one workflow at a time, verified by hand, for months.

If you've got a specific workflow you're stuck on, drop it in the comments — I've probably tried to automate it and failed at least once.
