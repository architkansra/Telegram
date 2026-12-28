# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Works After 14 Months

I started using AI agents in my freelance workflow fourteen months ago. Not to replace myself. To handle the parts of the job I was bad at: triaging incoming messages, drafting follow-ups, scraping and cleaning client data, and generating first-pass boilerplate for repeatable deliverables.

Here's what I learned, what broke, and what I'd do differently.

## What "AI agent" means in this context

I'm not talking about autonomous AGI. I mean small, scoped automations built on top of LLM APIs: a script that reads my inbox, classifies emails into "urgent client", "lead", "vendor", "ignore", and drafts a reply in my tone. A Playwright bot that logs into a client's admin panel, exports a CSV, and drops it into a Google Sheet. A local model that turns a client's half-finished spec into a structured task list.

Each agent does one job. The value came from chaining them, not from any single one being brilliant.

## The stack

- **Orchestration**: n8n (self-hosted, $20/month VPS). I moved off Zapier after hitting task limits at ~$80/month.
- **Models**: Claude 3.5 Sonnet for drafting and reasoning, GPT-4o-mini for classification (cheap, fast), Llama 3.1 8B local via Ollama for anything involving client PII.
- **Scraping**: Playwright with residential proxies (~$15/month). Headless Chromium on a $10 VPS.
- **Storage**: Postgres for job state, Redis for queue. Not fancy. Reliable.
- **Voice**: A fine-tuned prompt file with 40 examples of my actual sent emails. This matters more than the model choice.

Total monthly cost: roughly $75. I charge it as a "tooling retainer" line on invoices. No client has objected.

## Agent 1: Inbox triage

This one paid for the whole stack. Before: 45 minutes every morning sorting email. After: 8 minutes reviewing drafts.

The flow: IMAP pull every 5 minutes → classify with GPT-4o-mini into four buckets → for "lead" and "urgent client", draft a reply using Claude with my tone file → push to Gmail drafts folder → Slack notification.

Accuracy after three weeks of tuning: ~91% on classification, ~70% on drafts needing only light editing. The drafts that fail are usually ones where the client is angry or the context spans multiple threads. I review those manually, always.

## Agent 2: Data pulls for recurring reports

Three clients pay me monthly to compile dashboards. Previously 4 hours each. Now 35 minutes, mostly verifying output.

Playwright logs into their systems (stored credentials in Bitwarden, injected at runtime), exports the data, a Python script cleans it, and a template renders the final report. The agent doesn't decide what the report means. It fetches and formats. I still write the commentary.

This is the one clients actually care about. They don't pay for the report. They pay for the interpretation. The agent just removes the part I was resenting.

## Agent 3: Spec-to-task breakdown

When a client sends a messy brief, I run it through a structured prompt that outputs: user stories, acceptance criteria, estimated hours, and open questions. I review, adjust, send back as a proposal.

Time saved: roughly 2 hours per proposal. More importantly, the quality of my proposals went up because I stopped skipping the "open questions" section.

## What broke

**Hallucinated client data.** Early on, an agent invented a metric in a report. A client caught it. I now have a hard rule: no agent writes a number that isn't directly sourced from an extracted field. Everything else is flagged `[VERIFY]`.

**Over-automation of communication.** I tried letting an agent send follow-up emails automatically. One went out with the wrong client's name. Never again. All outbound client communication goes through drafts + my review. No exceptions.

**Context rot.** Long-running agents accumulate stale state. A "lead nurture" agent kept referencing a project I'd finished. I added a 14-day TTL on context and a weekly manual audit. Boring, essential.

## The trade-off I won't pretend away

The honest limitation: I spend about 6 hours a week maintaining these systems. Bug fixes, selector updates when clients redesign their admin panels, re-tuning prompts when models change behavior. That's real time. If I were billing those hours at my rate, the agents would be a net loss on a purely hourly basis.

They're not a loss because they convert my time from low-value (data entry, sorting) to high-value (strategy, client conversations, scoping). But if you're expecting "set it and forget it," you'll be disappointed. Agents are junior employees who never stop needing supervision.

## What I'd tell someone starting

1. Pick one painful, repetitive task. Automate only that. Don't build a platform.
2. Keep the human in the loop on anything client-facing for at least 90 days.
3. Log everything. When an agent fails, you'll want the trace.
4. Budget 20% of the time you save for maintenance. If you can't afford that, don't build it.

The freelancers I know who failed with agents all made the same mistake: they tried to automate their judgment. Automate your typing instead.
