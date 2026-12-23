# Freelancing with AI agents

# How I Run a Solo Freelance Practice With AI Agents (And Where It Breaks)

I ship 12-page marketing sites in roughly 9 hours of my own time. Two years back that was a 4-day job. The difference is not that I type faster — it is that I stopped doing the typing myself.

Here is what the actual setup looks like, what I delegate, and the one place where the whole thing falls apart.

## The stack

I run four tools, nothing exotic:

- **Claude Code** for scaffolding, refactoring, and writing tests. It reads my repo, runs commands, and iterates on failures.
- **Cursor** for inline edits while I am inside a file thinking through logic.
- **n8n** (self-hosted) for the boring glue: form submissions to Slack, lead qualification, invoice reminders, client status pings.
- **Playwright** driven by an agent for smoke tests before I hand a build to a client.

No custom frameworks. No "AI operating system." Just tools that read and write files and run commands.

## What I actually delegate

I split work into three buckets.

**Bucket 1 — Boilerplate and wiring (fully delegated).** Project setup, ESLint/Prettier config, Tailwind setup, auth scaffolding, CRUD routes, form validation, email templates. An agent writes these from a one-line spec. I review the diff and merge. This is where most of the time savings live — roughly 60% of a typical project.

**Bucket 2 — Feature logic (delegated, then rewritten).** I describe the feature in a paragraph, let the agent produce a first pass, then rewrite the parts that touch business rules. The agent gets me to a working skeleton in minutes; I spend my hours on the decisions that actually matter to the client.

**Bucket 3 — Never delegated.** Pricing, scope conversations, anything client-facing in copy, and security review of anything auth-related. Agents are confident and wrong about authorization rules more often than you would expect.

## A concrete project

A recent engagement: a B2B SaaS landing page plus a small admin dashboard. Fixed price, $4,800.

Old workflow (no agents): ~36 hours across 5 days.
New workflow:

- Hour 0–1: scope call, write a spec doc (me).
- Hour 1–3: agent scaffolds Next.js app, shadcn components, Supabase schema, auth, dashboard CRUD. I review and correct two mistakes (wrong RLS policy, missing env var).
- Hour 3–6: I write the hero copy, pricing section, and case-study layout by hand. Agent fills in the remaining sections from a tone guide I wrote once.
- Hour 6–8: Playwright agent runs flows, fixes a broken redirect, generates a Lighthouse report.
- Hour 8–9: deploy to Vercel, write handoff doc, record a 6-minute Loom walkthrough.

Nine hours of my time. Same deliverable, same quality bar, same price. The margin change is the whole point — I am not cheaper, I am faster, and speed is what lets me take on more clients without hiring.

## Pricing: charge for outcomes, not hours

This is the part freelancers get wrong. If you bill hourly, agents destroy
