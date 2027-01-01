# AI agent workflows

# How I Built AI Agent Workflows That Handle Online Earning Tasks

The first agent I built to scrape affiliate listings and draft outreach emails cost me fourteen dollars in tokens and sent zero replies. It could read a webpage, summarize the offer, and write a polite pitch, but it had no way to know whether the program was already in my spreadsheet or whether the commission rate was worth chasing. I learned that an AI agent is not useful because it can generate text. It is useful because it can decide what to do next, verify its own work, and hand off to a human when it is unsure.

I now run agent workflows that monitor partner programs, enrich lead records, and draft partnership emails without me opening a dashboard. Here is how I put them together, what they cost, and where they break.

## What I mean by an agent workflow

A standard prompt is linear: input goes in, output comes out. An agent workflow loops. It takes an input, chooses a tool, runs the tool, reads the result, and decides whether to continue, retry, or stop. I treat it like a junior operator who has access to a browser, a database, and an email account, but needs a manager to sign off on spending money.

My workflows follow four blocks:

1. **Intent capture** – a trigger brings in raw data (a new row in a spreadsheet, a form submission, an RSS item).
2. **Reasoning** – an LLM decides which tools to call and in what order.
3. **Execution** – tools fetch, write, or calculate something.
4. **Verification** – a second LLM pass or a rule checks the result before it ships.

If verification fails, the agent loops back to reasoning with the error message attached. I cap retries at three attempts to prevent runaway token costs.

## The stack I actually use

I do not code these from scratch. I use:

- **n8n** for orchestration and visual flow control.
- **OpenAI GPT-4** for reasoning and drafting. Temperature set to 0.3 for factual steps, 0.7 for creative copy.
- **Supabase** as long-term memory. It stores past promotions, contacted partners, and opt-out lists.
- **Apify** for web scraping when a site has no API.
- **Resend** for sending email drafts.

A single candidate evaluation—read a partner page, extract commission details, check Supabase for duplicates, draft an email—costs about $0.04 in tokens and takes roughly four seconds. I run batches of fifty candidates for under two dollars.

## A concrete example: affiliate partner outreach

This is the workflow I use most often for online earning tasks.

**Step 1: Intake.** A new affiliate program URL lands in a Google Sheet. n8n watches the sheet and starts the flow.

**Step 2: Extraction.** The agent fetches the page and pulls out the program name, commission percentage, cookie duration, and payout threshold. It writes these to a temporary JSON object.

**Step 3: Filtering.** A rule checks whether the commission is below 20 percent. If it is, the flow stops and logs a skip. If it passes, the agent queries Supabase to see if I have already contacted this domain in the last ninety days.

**Step 4: Drafting.** If no contact exists, the agent writes a short outreach email using a template I maintain in n8n. It references the specific commission rate and cookie duration so the email does not look like a mass mail merge.

**Step 5: Approval gate.** The draft lands in a Slack channel with Approve and Reject buttons. I click one. If I do nothing within twenty-four hours, the draft expires and no email sends.

**Step 6: Send.** On approval, Resend sends the
