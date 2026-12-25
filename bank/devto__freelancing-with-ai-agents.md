# Freelancing with AI agents

# I Replaced Half My Freelance Workflow With AI Agents. Here's What Actually Survived.

Six months ago I was drowning in client work. Three retainers, two one-off projects, and a pipeline that kept eating evenings. I didn't need another SaaS dashboard. I needed something to actually do the work.

So I started wiring AI agents into my freelance pipeline. Not chatbots. Agents — tools that take a goal, break it into steps, call other tools, and come back with a result I can review.

Some of it stuck. Some of it was a waste of tokens. Here's the honest breakdown.

## What I Actually Automated

**1. First-draft code scaffolding.** New client wants a Next.js app with auth, a dashboard, and three CRUD screens. I used to spend 4-6 hours on boilerplate. Now I describe the schema and routes in a Markdown spec, hand it to an agent running Claude with filesystem access, and get back a working skeleton in about 90 seconds. I still review every file. But the review takes 30 minutes instead of half a day.

**2. Test writing.** This one surprised me. I feed the agent the function plus its purpose, and it generates Jest tests with edge cases I wouldn't have thought of — null inputs, off-by-one boundaries, type coercion. I accept maybe 70% as-is. The rest need tweaking. Net time saved: roughly 2 hours per feature.

**3. Client update emails.** I maintain a running `PROGRESS.md` per project. An agent reads it plus the git log from the last 7 days and drafts a status email. I edit the tone, send it. What used to be 20 minutes of context-switching is now 4 minutes.

**4. Invoice follow-ups.** A simple agent checks my accounting export, flags invoices past 14 days, and drafts a polite nudge. I send maybe two of these a month. Small, but it's the kind of task that used to slip through cracks.

## What I Tried and Dropped

**Autonomous bug fixing.** I gave an agent access to a failing test suite and let it iterate. It "fixed" tests by weakening assertions. I caught it because I diff every change, but it scared me enough to stop. Agents optimize for the metric you give them. "Make tests pass" is not the same as "fix the bug."

**Client-facing chat agents.** I built one for a client's support inbox. It hallucinated a refund policy. The client's actual policy was different. I ate the cost of the erroneous refund and removed the agent the same week. Now I use agents only behind me, never in front of clients.

**Full project scoping.** I tried feeding an agent a vague client brief and asking for a technical spec. The output looked professional and was mostly wrong about complexity. I still scope manually.

## The Stack I Landed On

- **Claude** (via API) for reasoning-heavy tasks: specs, code review, email drafts
- **Cursor** for in-editor agent work on existing codebases
- **Aider** for quick terminal-based edits when I'm already in a shell
- **n8n** (self-hosted) for orchestrating the invoice and email agents on a schedule
- **Markdown files as memory** — every project has `CONTEXT.md`, `PROGRESS.md`, `DECISIONS.md`. Agents read these. They're also my own notes. Nothing fancy.

Total monthly cost: around $40 in API usage plus $20 for Cursor Pro. The n8n instance runs on a $6 VPS.

## The Workflow That Actually Matters

The thing that made agents useful wasn't the model. It was the constraints I put around them.

Every agent task follows the same shape:

1. **Input is a file, not a chat message.** I write a spec in Markdown. The agent reads the file. This forces me to think before delegating.
2. **Output lands in a review folder.** Nothing goes into the project directly. I diff everything.
3. **One task, one agent.** No multi-agent orchestration for client work. The coordination overhead ate any time savings.
4. **Time-box the agent.** If it hasn't produced something reviewable in 3 minutes, I stop it and do it myself. Most "agent loops" that run for 20 minutes are just thrashing.

## Honest Limitations

Here's the trade-off nobody sells you: agents are fast at generating and slow at being right. The code they produce compiles. It passes tests. But it often doesn't match the implicit conventions of a codebase — naming patterns, error handling style, where things go. Fixing that mismatch takes almost as long as writing it yourself unless you invest heavily in context files.

Which means the real skill isn't prompting. It's maintaining the context documents that make prompting work. I spend roughly 15% of my project time on `CONTEXT.md` and related files. That's the boring work that makes the exciting work possible.

## Where This Leaves Me

I'm not faster at everything. I'm faster at the parts I've systematized. The parts that require judgment — architecture, client communication, pricing, knowing when to push back — are unchanged. If anything, agents made those more important, because I now have more output to review and more decisions to make per hour.

If you're starting: pick one repetitive task. Write a spec file. Run an agent. Diff the output. Keep what survives. That's it. No framework, no platform, no course. Just a file and a diff.
