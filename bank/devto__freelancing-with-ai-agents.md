# Freelancing with AI agents

# I Run a Freelance Practice With AI Agents. Here's What Actually Works.

I'm a solo freelancer. I build web apps, write technical content, and do a fair amount of consulting. Eighteen months after I first wired an AI agent into my workflow, I can say plainly: the agents did not replace my work. They replaced the *boring* parts of it, and they created new failure modes I had to learn to catch. That distinction matters, and most articles about this topic blur it.

Here is what my setup actually looks like, what it costs, where it breaks, and what I would tell someone starting from zero.

## The Split: What I Delegate vs. What I Keep

The rule I landed on: I delegate tasks where being wrong is cheap and being slow is expensive. I keep tasks where being wrong is expensive and being slow is acceptable.

**Delegated to agents:**

- **First drafts of boilerplate code.** CRUD endpoints, form validation, test scaffolding. I write the spec and the acceptance criteria; the agent writes the first 70%. I edit the rest.
- **Research synthesis.** "Here are four docs. Summarize the breaking changes between v2 and v3, and list anything that affects my integration." I read the summary, then spot-check two or three claims against the source.
- **Client email triage.** An agent reads my inbox, labels threads by project, drafts replies to status-update requests, and flags anything that needs me personally. I approve every reply before it sends. Nothing goes out unreviewed.
- **Invoice and follow-up reminders.** A small script checks my time tracker, generates invoices, and emails reminders at 7 and 14 days overdue. This one is boring and saves me real money.
- **Meeting notes to action items.** I paste a transcript; the agent pulls out decisions, owners, and due dates into a table I paste into the project doc.

**Kept by me, always:**

- Architecture decisions and anything touching a client's data model.
- Pricing, scoping, and any written communication that sets expectations.
- Final review of every line of code that ships.
- Anything a client has specifically asked me to do personally.

The agents make me faster at the edges. They do not make the core decisions. I tried letting an agent propose architecture once, on a small internal tool. It produced something that worked and was quietly unmaintainable. I rewrote it. Lesson learned.

## The Actual Stack

Nothing exotic. Total monthly cost: roughly $45 in API fees plus $20 for a tool subscription.

- **Claude (API, Sonnet tier)** for the heavy lifting: code generation, document analysis, long-context research. I pay per token. On a busy month this runs about $30.
- **Cursor** for in-editor completions and refactors. $20/month. Worth it for the diff view alone.
- **A small Python script** I wrote myself that wraps the API for the inbox triage and invoice reminders. About 200 lines. It calls the API, formats output, and drops drafts into my mail client as drafts (never sends).
- **n8n** (self-hosted) for the glue: triggers, scheduling, routing between tools. Free if you self-host.

I deliberately did not build a multi-agent orchestration framework. I tried one early on. It was clever, hard to debug, and broke in ways that took longer to fix than the time it saved. Single-purpose scripts, each doing one thing, composed manually, beat clever pipelines for a solo operator.

## The Workflow on a Real Project

A typical web feature, start to finish:

1. **Intake (me).** Client describes the feature in a call. I write a one-page spec with acceptance criteria and edge cases. Twenty minutes.
2. **Scaffold (agent).** I paste the spec into Claude with the repo's conventions file. It produces the route, model, validation, and tests. Three minutes.
3. **Review and repair (me).** I read every line. Usually I fix two or three
