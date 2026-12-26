# Freelancing with AI agents

# I Let AI Agents Handle My Freelance Admin Work

The first time I billed a client for work an AI agent did, I felt like I was cheating. It wasn’t. I had spent six hours building a pipeline that reads incoming briefs, researches competitors, and drafts a first version of a landing page. The client paid $800. The agent’s API calls cost me $4.12.

I’m not talking about pasting prompts into a chat window. I mean an agent: a system that takes an input, decides which tools to use, executes them, checks the result, and loops until the task is done. For freelancers, that changes the math of what you can sell and how fast you can deliver it.

## What I actually delegate

I split my freelance work into three buckets:

1. **Work only I can do:** strategy calls, final creative direction, complex architecture decisions.
2. **Work an agent can draft:** first-pass copy, competitor summaries, SEO outlines, code scaffolding, email responses.
3. **Work an agent can do end-to-end:** formatting CSVs, enriching lead lists, transcribing and summarizing call notes, scheduling follow-ups.

I never send raw agent output to a client. The agent produces a draft. I review it, edit it, and take responsibility for it. That distinction protects my reputation and justifies my rate.

## The stack I run

This is the setup I use. You can swap the brands, but the pattern stays the same.

- **LLM provider:** API access to a large model (I use Anthropic and OpenAI interchangeably depending on the task).
- **Orchestration:** n8n for visual workflows, with a LangChain fallback for more complex logic.
- **Memory:** a local Postgres database with pgvector so the agent remembers client preferences across projects.
- **Triggers:** webhooks from Typeform, Trello, or Gmail.
- **Actions:** web scraping, Google Sheets, Slack, and email via SMTP.

A typical client onboarding flow looks like this:

1. Client submits a brief through a form.
2. Webhook triggers the agent.
3. Agent extracts budget, timeline, and deliverables into my CRM.
4. Agent searches the client’s domain and three competitor domains for public pricing and messaging.
5. Agent drafts a project proposal in my Notion workspace.
6. I get a Slack notification: “Proposal ready. Review before sending.”

Total setup time for that flow: about four hours. It now runs in under two minutes per client.

## Pricing with agents in the mix

I stopped billing purely by the hour for routine deliverables. If I charge $100 per hour and a landing page draft takes me three hours, that’s $300. If an agent produces the draft in twenty minutes and I spend forty minutes editing, the client still receives the same value.

I now use hybrid pricing:

- **Fixed project fee** for the deliverable.
- **Hourly rate** for strategy, calls, and revisions.
- **Monthly retainer** for ongoing agent-maintained tasks like lead enrichment or social listening.

This means I’m not penalized for being faster. The client pays for the outcome, and I keep the efficiency gain.

## Step-by-step: your first agent

If you want to try this, start small. Do not automate your entire business in one weekend.

**Step 1:** Pick one repetitive task. Something with clear inputs and outputs. Examples: turning call notes into action items, or converting a brief into a project timeline.

**Step 2:** Map the manual steps. Write them down as if you were training a junior assistant. “Open email. Copy attachment. Read page one. Summarize in three bullets. Post to Slack.”

**Step 3:**
