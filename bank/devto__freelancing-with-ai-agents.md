# Freelancing with AI agents

# How I Use AI Agents to Run a Solo Freelance Practice

I run a one-person consulting practice that delivers data pipelines, content systems, and small internal tools for clients. Over the past couple of years I have rebuilt almost every part of that practice around AI agents — not as a gimmick, but because the economics forced it. Clients expect senior-level output at junior-level budgets, and I need to keep margins healthy without burning out.

This is what actually works.

## What I Mean by "AI Agent"

I am not talking about a chatbot you paste prompts into. An agent in my setup is a system that takes a goal, breaks it into steps, calls tools (file system, browser, shell, APIs), and iterates until it produces a deliverable. Concretely, my stack looks like this:

- **Claude Code** (terminal-based) for refactoring, test generation, and scaffolding new projects
- **Cursor** with agent mode for in-editor edits across multiple files
- **Make.com** scenarios that chain LLM calls with Google Sheets, Notion, and Slack
- A small library of **Python scripts** wrapping the OpenAI and Anthropic APIs for batch jobs like classification and summarization
- **Playwright** driven by an agent loop for scraping and UI automation tasks

The unifying idea: I describe the outcome, the agent handles the mechanical execution, and I review the output like a senior engineer reviewing a junior's PR.

## The Three Workflows That Actually Pay

### 1. Data pipeline builds ($1,500–$6,000 per project)

A client hands me a messy CSV export, an API key, and a vague brief like "we need this in our warehouse, deduplicated, with a dashboard." Previously this was two weeks of plumbing. Now it is roughly three days.

My process:

1. Drop the source data and a written spec into a project folder
2. Ask the agent to propose an architecture (ingestion, transform, load, tests)
3. Have it generate the dbt models, Python ingestion script, and a Great Expectations suite
4. Run the pipeline locally, feed errors back into the agent, iterate
5. I personally review every SQL transform and every test assertion before delivery

The agent writes maybe 80% of the code. I write the 20% that matters: edge-case handling, idempotency logic, and the parts where a wrong assumption would corrupt downstream reports.

### 2. Content and research systems ($800–$2,500/month retainers)

Clients want a steady stream of SEO articles, competitor tracking, and internal briefs. I build them a system once and maintain it monthly.

Typical architecture:

- A Make.com scenario pulls new keywords from a Google Sheet
- An agent researches each keyword, drafts an outline, and writes a first pass
- A second agent grades the draft against a rubric (fact density, structure, banned phrases)
- I do a final editorial pass and publish

I charge for the system and the maintenance, not per word. The agents handle volume; I handle judgment.

### 3. Internal tools and automations ($500–$3,000)

Small apps: a Slack bot that answers "where is this order," a script that reconciles invoices against bank statements, a Chrome extension that fills a form. These are high-margin because agents are excellent at boilerplate — React components, FastAPI endpoints, cron jobs — and the scope is small enough that I can fully comprehend and own the output.

## Pricing and Positioning

I do not sell "AI." I sell outcomes: "clean data in your warehouse," "four articles a week," "invoice reconciliation in 30 seconds." Clients do not care how it gets done. Some ask; I tell them I use AI tooling the way a carpenter uses a nail gun. That framing has never cost me a deal.

My rates are based on value, not hours. Because agents compress delivery time, hourly billing would punish me. I quote fixed prices and keep the efficiency gain as margin.

## Where Agents Actually Fail

Here is the honest part. Agents are unreliable in four specific ways, and pretending otherwise loses you clients:

1. **They hallucinate facts.** Any research output goes through a verification step — cross-reference against primary sources, never trust a cited statistic without checking.
2. **They over-engineer.** Left alone, an agent will build an abstraction layer you do not need. I constrain scope explicitly in every prompt: "simplest implementation that passes these tests."
3. **They drift across long contexts.** After about 60–80k tokens in a single session, quality degrades. I break work into smaller files and sessions.
4. **They cannot judge business priority.** An agent will happily spend three hours optimizing a function that nobody cares about. That is my job.

The fix is structural: agents generate, I verify. Every deliverable passes through a human review gate before the client sees it. No exceptions.

## Getting Started Without Overbuilding

If you are a freelancer considering this, do not buy ten tools on day one. Pick one workflow you already do manually and automate the most tedious sub-task:

- If you write code: install Cursor or Claude Code and use it for test generation first. Tests are low-risk, high-value, and easy to verify.
- If you write content: build a single Make.com scenario that drafts outlines from a keyword list.
- If you do data work: try having an agent generate your next dbt model from a written spec, then review it line by line.

Measure the time saved. Then reinvest it into selling more work, not into more tooling.

## The Real Risk

The risk is not that AI replaces freelancers. The risk is that a freelancer who uses agents replaces one who does not. The differentiator is not access to the tools — anyone can subscribe. It is the judgment to know when the agent is wrong, the domain knowledge to specify what "right" looks like, and the discipline to never ship unreviewed output.

That last part is what I am actually selling. The agents are just how I deliver it faster.
