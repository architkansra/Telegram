# Freelancing with AI agents

# Freelancing with AI Agents: How I Actually Use Them to Ship Client Work Faster

I run a freelance practice building automations and small SaaS tools for clients. About eighteen months ago I started using AI agents — not chatbots, but agents that can plan, call tools, read files, and execute code — inside my actual client delivery pipeline. This is what works, what doesn't, and the exact setup I'd recommend to another freelancer.

## What I mean by "agent" vs. a chatbot

A chatbot gives you text. An agent gives you completed work: it can open a repo, run tests, hit an API, draft a migration, and come back with a pull request. The difference in practice is that a chatbot helps me *think*; an agent helps me *ship*. I still review everything, but the grunt work of scaffolding, refactoring, and writing boilerplate moves off my plate.

The tools I use day to day: Claude Code for codebase-level work, Cursor for inline editing inside a project, and a small custom agent (LangChain-based, roughly 200 lines) that I pointed at client Stripe and Postgres instances for billing reconciliation tasks. Total tooling cost lands around $40–60/month.

## Where agents actually save me time

**1. First-pass scaffolding.** A client wants a small Next.js dashboard with auth and a Stripe webhook. I used to spend 4–6 hours on boilerplate. With an agent I describe the spec, it generates the project structure, routes, and a working (but ugly) UI. I spend my time on the business logic. Roughly 3 hours saved per project.

**2. Test writing.** I'm honest with clients that I write tests. Agents are excellent at generating edge-case tests for functions I've already written. I review them, delete the silly ones, keep the rest. This cut my test-writing time by about 60%.

**3. Legacy refactors.** One client had a 4,000-line Rails controller. An agent split it into services in about an hour of supervised work that would have taken me a full day. I reviewed every diff. None of the business logic changed. The client paid for a day; I delivered in half.

**4. Client communication drafts.** Not writing code — drafting the weekly status update email based on git log and Linear tickets. I give the agent my notes, it drafts, I edit in 5 minutes instead of 30.

## The setup that makes this reliable

Agents fail in predictable ways. The setup matters more than the model.

- **Give it a working directory, not a chat.** Agents need file system access and a terminal. Running Claude Code or Cursor inside the actual repo beats copy-pasting code into a web chat by a wide margin.
- **A CLAUDE.md / .cursorrules file.** I keep a per-project file with conventions: "we use pnpm not npm", "tests live next to source", "never touch the migrations folder without asking". This single file cut my "no, redo that" iterations by maybe 70%.
- **Small, scoped tasks.** "Refactor the whole auth system" produces garbage. "Extract the password reset flow into its own service with these three methods" works. I break work into chunks an agent can hold in context.
- **Always run tests before declaring done.** Agents will happily report success on code that doesn't compile. I wire the test command into the agent's loop so it can't mark a task complete without green tests.
- **Git branches per task.** Every agent run gets its own branch. If it goes sideways, I throw it away. Cheap insurance.

## Pricing: how I actually charge

I don't discount because I'm faster. I charge the same project price and absorb the margin. Clients buy outcomes, not hours. The agent speed means I can take on two more projects per month without working weekends, which is the real win. On hourly contracts I still bill actual hours — I just finish in 12 hours what used to take 20, and the client is happy.

One thing I stopped doing: telling clients I use agents. Some love it, some get nervous about "AI writing their code." I frame it as tooling, same as I'd mention VS Code. The code is mine; I review it, I ship it, I support it.

## The honest limitation

Agents are confident liars. They'll invent an API method that doesn't exist, hallucinate a config option, or write a test that passes because it asserts the wrong thing. I've shipped a bug from an agent-written test that asserted `true === true`. This means **you cannot skip review**. The time you save generating code, you spend (partly) verifying it. Net, you still come out ahead — but only if you treat agent output as a junior dev's PR, not as finished work. If you're the kind of freelancer who doesn't review your own code carefully, agents will make your problems worse, not better.

## Where to start

If you're new to this: pick one repetitive task in your current workflow — writing tests, generating migrations, drafting client emails — and give an agent a constrained version of it for two weeks. Don't try to automate everything at once. Measure the time saved honestly. Then expand.

The freelancers who will do well over the next few years aren't the ones who refuse AI, and they're not the ones who blindly trust it. They're the ones who learned where the boundary sits between "agent does this" and "I do this." That boundary is different for every person. Find yours.
