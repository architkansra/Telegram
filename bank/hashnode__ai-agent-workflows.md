# AI agent workflows

# Building AI Agent Workflows That Actually Run Unattended

I started building AI agent workflows because I was tired of copying form submissions into a spreadsheet, searching company websites by hand, and drafting the same outreach email twenty times a week. The first version took me three weekends and about $14 in API calls before it stopped hallucinating phone numbers.

An AI agent workflow is different from a regular automation. In a standard Zapier or n8n flow, step A always triggers step B. In an agent workflow, the model looks at the output of step A, decides which tool to call next, and can loop back if the result is incomplete. That flexibility is also where most of the bugs live.

Here is the stack I use and one workflow I run every week without touching it.

## My stack

- **Language:** Python 3.11
- **Orchestration:** LangGraph (state machine for agent loops)
- **Model:** GPT-4o-mini via OpenAI API
- **Search:** Serper.dev API
- **Scraping:** Playwright with a headless Chromium instance
- **Database:** PostgreSQL with pgvector for short-term memory
- **Notifications:** Slack incoming webhook
- **Email:** Resend API
- **Hosting:** $5/month VPS running Docker

Total monthly cost, including API usage at my volume, is roughly $22.

## The workflow: inbound lead enrichment

This workflow triggers when someone fills out a contact form on my site. It runs end-to-end in about 90 seconds.

**Step 1: Intake**
A webhook receives the lead’s email and company domain. I write the raw payload to Postgres with a status of `pending`.

**Step 2: Company research**
The agent receives the domain and has two tools available: `web_search` and `scrape_page`. It searches for the company’s official site, then scrapes the pricing and about pages. If the first search returns a competitor instead of the target, the agent rewrites the query once. I cap this at two search attempts.

**Step 3: Profile generation**
Using the scraped text, the agent writes a 150-word company summary and identifies one specific pain point based on the pricing page (for example, “charges per seat, which gets expensive for remote teams”). It saves this to the database.

**Step 4: Draft outreach**
The agent drafts a short email referencing the pain point. It does not send it yet. Instead, it posts the draft to a private Slack channel with two buttons: Approve and Rewrite.

**Step 5: Human gate**
If I click Approve, the workflow proceeds. If I click Rewrite, the agent gets my comment (for example, “make it less salesy”) and generates a second draft. I only allow one rewrite cycle before the lead goes to a manual queue.

**Step 6: Send and log**
On approval, the email sends via Resend. The workflow updates the Postgres row to `sent` and logs the token count and latency.

## Concrete numbers from running this

- **Average runtime:** 87 seconds from webhook to Slack notification
- **Cost per lead:** $0.04 to $0.09, mostly from scraping and model calls
- **First-pass approval rate:** 71% of drafts get approved without edits
- **Failure mode:** About 6% of runs time out because the target website blocks headless browsers. I added a 120-second hard timeout per step and a fallback that marks the lead as `needs_manual_research`.

## One honest limitation

Agents are non-deterministic. The same input can produce a different company summary on Tuesday than it does on Thursday, even with temperature set
