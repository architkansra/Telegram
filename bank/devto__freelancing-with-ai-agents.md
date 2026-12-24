# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work Without Losing Control

I used to bill 40 hours for a technical SEO audit. Now I bill 22, and the client receives a more detailed report than I could write by hand. The difference is not a faster typing speed. It is an AI agent that crawls a site, extracts metadata, compares it against a checklist, and drafts the findings before I ever open a text editor.

I do not use "AI" as a buzzword. I mean an autonomous system that can take a goal, break it into subtasks, and execute them with tools: a headless browser, a file writer, an API client, and a language model that decides the next step. I have been freelancing this way for several years, and it changed how I price, scope, and deliver work.

## What an agent actually does for me

A chatbot answers questions. An agent performs work. In my workflow, the agent is the junior associate, and I am the senior reviewer.

Here is a concrete example from a recent content migration project:

1. **Ingestion.** The agent reads a sitemap XML, extracts every URL, and flags pages missing canonical tags.
2. **Extraction.** It visits each URL with a headless browser, pulls the H1, meta description, and word count, and saves the results to a CSV.
3. **Analysis.** It compares the extracted data against the client's style guide and marks violations.
4. **Drafting.** It writes a migration brief for each section, including recommended redirects and copy edits.
5. **Review.** I open the brief, correct the agent's mistakes, and send it to the client.

The first four steps take about 90 minutes for a 200-page site. Doing them manually took me roughly eight hours. I still spend two hours reviewing, which means I deliver in under three hours what used to take a full day.

## The stack I run

I keep the stack boring and replaceable. If one service shuts down, I can swap it without rewriting the whole system.

- **Language model:** API access to a frontier model with a large context window. I use it for reasoning and drafting, not for factual lookup.
- **Browser automation:** Playwright or Puppeteer for scraping and form interaction. I run it headless on a small VPS.
- **Orchestration:** A simple task queue. I write the agent's loop in Python: it pulls a job, executes a tool, observes the result, and decides the next action.
- **Memory:** A local vector database stores client-specific context, such as brand voice guidelines and past deliverables, so the agent does not forget preferences between sessions.
- **Storage:** Plain Markdown files and CSVs in a Git repository. Every agent run produces a commit, so I have an audit trail.

I do not recommend building everything from scratch unless you enjoy debugging browser selectors at midnight. Start with one narrow task. My first agent only did one thing: it checked whether image alt text existed on a list of URLs. That single task saved me two hours per project and taught me where the agent tends to fail.

## Pricing changed more than my workflow

The hardest part was not the code. It was the invoice.

When I billed hourly, the agent was a threat. If a task dropped from ten hours to two, my income dropped with it. I switched to project-based and value-based pricing. I charge for the outcome—the audit, the migration brief, the competitor matrix—not for the hours I sit at the keyboard.

I tell clients upfront that I use automation. I do not hide it. The conversation goes like this:

> I use AI agents to handle the repetitive parts of this project: data extraction, first drafts, and quality checks. I personally review
