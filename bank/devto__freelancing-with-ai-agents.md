# Freelancing with AI agents

# How I Freelance Using AI Agents

I billed $4,200 for a project that took me 11 hours of direct work. Six of those hours were spent reviewing agent output, not writing code or drafting copy. The rest was handled by a small team of AI agents I orchestrate between client calls.

Here is how I run it, what it costs, and where it breaks.

## What I mean by agents

I do not mean a chatbot you prompt once and hope for the best. An agent, in my setup, is an autonomous loop: it receives a goal, selects tools, executes steps, evaluates its own output, and corrects course until the task is done or it hands off to me. I use them for repeatable freelance deliverables—content audits, lead list enrichment, boilerplate code generation, and documentation drafts.

## My stack

I keep the stack boring so I can debug it at 2 a.m. without learning a new framework:

- **Orchestration:** CrewAI
- **Language models:** OpenAI Assistant API via API keys
- **Workflow triggers:** n8n self-hosted on a $5 VPS
- **Storage and version control:** Private GitHub repository plus Notion for client-facing briefs
- **Authentication:** OAuth tokens stored in environment variables, never in code

Total monthly tooling cost runs around $60 to $90 depending on API usage.

## A typical project workflow

1. **Intake.** The client fills a Typeform. n8n catches the submission, creates a Notion page, and drops a folder in GitHub.
2. **Brief parsing.** One agent reads the brief, extracts requirements, and writes a task list in Markdown.
3. **Execution crew.** I spin up three agents: a researcher (scrapes public URLs and sitemaps), a writer (drafts the deliverable), and a reviewer (checks against the original requirements and flags missing items).
4. **Human checkpoint.** I review the reviewer’s notes in a shared Google Doc. I make edits directly. The agents do not touch client-facing work without my pass.
5. **Delivery.** An agent assembles the final files into a zip and emails the link. I send the invoice separately.

## Real numbers from one project

A SaaS client hired me for a competitive content audit. Manually, I estimated 20 hours: crawling two sitemaps, extracting H1/H2 structures, comparing topic coverage, and building a spreadsheet.

The agents handled the crawl and extraction. I spent three hours reviewing the CSV output, cleaning mismatches, and writing the executive summary. I charged $3,000 flat. API token costs for the run were $14. My effective rate was roughly $986 per hour of my time.

## The honest limitation

Agents hallucinate links and credentials. On one early project, an agent drafted a client email that referenced a fake API endpoint. The client caught it before I did. Now I treat every agent as a junior subcontractor: fast, cheap, and unsupervised only for internal drafts. Anything client-facing gets a human review pass. The trade-off is speed versus accountability—I save time, but I remain legally and professionally responsible for every output.

## How to start without breaking a client project

Pick one repeatable task you do for at least three clients. Build a single agent for that task, not a swarm. Set a hard monthly cap on API spending so a runaway loop does not surprise you. Require yourself to review the first ten outputs manually before you trust the agent unattended.

Agents handle the execution layer. I still own the client relationship, the pricing, and the quality bar. That split is what makes the economics work.
