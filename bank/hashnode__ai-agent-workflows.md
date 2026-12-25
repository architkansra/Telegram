# AI agent workflows

# Building AI Agent Worksheets That Run Without Me

I once spent six hours every Monday copying CRM rows into a spreadsheet, researching each lead, drafting outreach, and logging the results. I replaced that manual loop with an agent workflow that reads a new lead, decides what to do with it, writes a message, and waits for my approval before sending anything. It is not magic. It is a graph of LLM calls with hard guardrails, and it runs the same way whether I am awake or asleep.

## What I mean by an agent workflow

A single prompt is a request. An agent workflow is a loop where a model chooses which tool to use next based on the output of the previous tool. I treat it like a very junior employee who can read documents, call APIs, and write drafts, but who needs a manager to sign off before anything goes live.

The core loop I build looks like this:

1. **Intent** – Incoming data arrives (form submission, email, webhook).
2. **Plan** – The model lists the steps needed to handle it.
3. **Act** – It calls one tool: scrape a website, query a database, or draft text.
4. **Observe** – It reads the tool result and decides if the task is done or if another tool is needed.
5. **Decide** – Repeat or hand off to a human.

I cap this loop at five iterations. Without a hard stop, a model can spiral into endless tool calls that cost money and never finish.

## The stack I actually use

I do not chase the newest framework. I use tools with stable APIs and good error logging:

- **Language:** Python
- **Orchestration:** LangGraph or CrewAI, depending on whether I need strict state machine control (LangGraph) or role-based agents (CrewAI)
- **Models:** GPT-4o for classification and routing, Claude 3 Sonnet for long-form drafting
- **Memory:** PostgreSQL with pgvector for storing past outcomes
- **Triggers:** n8n or a lightweight FastAPI webhook
- **Notifications:** Slack incoming webhook for approval requests
- **Email:** SendGrid API, only after a manual approve button is clicked

## A concrete example: inbound lead qualification

Here is the exact workflow I run for new website leads:

**Step 1: Trigger.** A form submission hits a webhook with name, email, company, and message.

**Step 2: Research.** The agent scrapes the company website (timeout: 30 seconds) and feeds the text plus the lead message into a classification prompt. Temperature: 0.2. It outputs a JSON object with `fit_score` (1–10), `reason`, and `recommended_action`.

**Step 3: Branch.** If `fit_score` is below 6, the agent tags the lead as low-priority in Airtable and ends. If it is 6 or higher, it moves to drafting.

**Step 4: Draft.** A second model call writes a short, personalized email. Temperature: 0.7. It must include the lead’s name, one specific detail from their website, and a clear call to action. The output is validated against a JSON schema before it is saved.

**Step 5: Human gate.** A Slack message posts to a private channel with the draft, the fit score, and two buttons: Approve and Reject. Nothing is sent until someone clicks Approve.

**Step 6: Execute and log.** On approval, SendGrid sends the email. The result (sent, bounced, error) is written to PostgreSQL. Total cost per lead is roughly $0.04 to $0.08 in API tokens, depending on website length.

## One honest limitation

These workflows are non-deterministic. Give
