# Freelancing with AI agents

# I Freelance Using AI Agents—Here's My Actual Workflow

I built my first agent to scrape competitor pricing for a retail client. It ran on a schedule and dropped a spreadsheet into their Slack channel by Monday morning. The client never asked how many hours I spent on it. They paid a flat monthly fee, and I spent the rest of the week on higher-value work.

That is the core shift: when you freelance with AI agents, you sell outcomes, not time. The agent does the execution. You do the architecture, quality control, and client management.

## What I mean by "AI agent"

I use the term to describe a system that chains together a large language model, tools, and memory to complete a multi-step task without me clicking through every step. It is not just a chatbot. It can search the web, read a PDF, update a CRM, draft an email, and decide whether the result is good enough to send—or flag it for me.

## My stack

I keep the toolbox small so I am not maintaining ten different integrations:

- **n8n** for workflow automation and scheduling
- **OpenAI** models for reasoning and drafting
- **Pinecone** for storing client-specific context and past work
- **Google Sheets** as a lightweight database for client deliverables
- **Slack** for notifications and approvals

Everything connects through API keys. I do not write custom infrastructure. I glue existing services together.

## A concrete example: SEO content briefs

One recurring client needs weekly SEO briefs for their blog. Previously, I spent about four hours per brief manually researching top-ranking pages, extracting headings, and noting keyword gaps.

Now the agent handles the first draft:

1. It takes a target keyword from a Google Sheet row.
2. It pulls the top ten search results for that keyword.
3. It scrapes the H1, H2, and meta description from each page.
4. It compares those against the client’s existing style guide stored in Pinecone.
5. It drafts a brief with recommended headings, word count, internal linking opportunities, and a short outline.
6. It posts the draft to a private Slack channel and waits for my reaction.

I review the brief in ten minutes, make edits if needed, and approve it. The client receives it by their usual deadline. I bill a flat fee per brief. The effective hourly rate is much higher than when I did the research manually, but the client pays for the result, not my clock time.

## How I price agent-based work

I use three models depending on the client:

- **Flat fee per deliverable.** Best for repeatable outputs like briefs, lead lists, or product descriptions. The client knows the cost upfront. I keep the margin from time saved.
- **Monthly retainer.** Best for ongoing monitoring or enrichment, such as competitor tracking or CRM hygiene. The agent runs in the background; I handle exceptions.
- **Setup fee plus maintenance.** For custom agent builds. I charge for the initial build and a smaller monthly fee to keep APIs connected and prompts tuned.

I never bill hourly for work an agent performs. If I did, I would be penalizing myself for being efficient.

## The honest limitation

Agents hallucinate. They will invent a competitor’s phone number, misread a pricing table, or cite a page that no longer exists. I treat every agent output as a first draft that requires human review. I also spend more time upfront building and debugging the workflow than I would doing the task manually once. The investment pays off only after the task repeats enough times to amortize the setup.

## Getting started without overbuilding

Pick one task you do for a client that meets three conditions:

1. It happens on a regular schedule.
2. It follows clear rules you can write down.
3. It has
