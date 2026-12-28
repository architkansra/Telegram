# Freelancing with AI agents

# Freelancing With AI Agents: My Workroll and the Trade-Offs

The first time I let an AI agent draft a client email, it addressed the recipient as "Dear Valued Partner" instead of using their name. I caught it before it went out, but it taught me something: agents are fast, but they need guardrails.

I run a freelance business that spans technical writing, data cleanup, and light automation setup. I do not use one all-powerful agent. I use small, single-purpose agents chained together through n8n and the OpenAI API. Each agent has one job, one prompt, and one output format.

Here is how I use them, what I charge, and where they break down.

## The agents I run

### Research agent
When a new client brief arrives, I feed it into a research agent that summarizes the client’s industry, lists three direct competitors, and pulls out pricing models from public pages. I review the output and edit it. This used to take me three hours. It now takes twenty minutes, plus ten minutes of fact-checking.

### Drafting agent
A second agent takes the research summary and my voice notes, then writes a first draft of the deliverable—usually a blog post, whitepaper, or API documentation outline. I set a word count ceiling and a tone instruction. The agent outputs Markdown, which I paste directly into my editor.

### Revision agent
Before I send anything to a client, I run the draft through a revision agent that checks for passive voice, inconsistent terminology, and placeholder text like "Lorem ipsum." It flags issues but does not auto-fix them. I make the final edits.

### Admin agent
A separate workflow handles invoicing and follow-up reminders. When a project is marked complete in my task board, the agent generates a PDF invoice, emails it to the client, and schedules a polite reminder seven days later if the invoice remains unpaid.

## My actual stack

- **Orchestration:** n8n self-hosted on a small VPS
- **LLM:** OpenAI API (GPT-4 class models)
- **Vector storage:** Pinecone for client-specific style guides and past work
- **Language:** Python for glue code and API handling
- **Task board:** Trello, connected via webhook to n8n

I pay roughly $60 to $90 per month in API tokens and hosting. That replaces what I used to spend on a part-time virtual assistant.

## A typical project flow

1. Client sends a brief via email or Trello card.
2. n8n triggers the research agent with the client’s website and project goals.
3. I review the research summary and add voice notes in a shared Notion doc.
4. The drafting agent produces a first draft in Markdown.
5. I edit the draft in VS Code, then run it through the revision agent.
6. I send the final file to the client and mark the task complete.
7. The admin agent generates the invoice and sends it.

A project that used to take me eight billable hours now takes me four hours of human work, mostly editing and client calls. I still charge the same project rate, so my effective hourly rate has gone up.

## Pricing with agents in the mix

I do not tell clients "AI wrote this." I tell them I use automation to handle research and first drafts, which keeps turnaround time short. I charge per project, not per hour. For a 1,500-word technical guide, I charge $600. The agent handles the first two hours of work; I handle the strategy, interviews, and final polish.

If a client asks for a rush job, the agent makes it feasible. I can deliver a first draft within a day and spend the next day refining it, rather than spending three
