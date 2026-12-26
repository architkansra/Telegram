# Freelancing with AI agents

# How I Freelance With AI Agents

I charge $1,200 to build a lead-qualification agent for a solo consultant. The agent reads inbound form submissions, researches the company domain, scores the lead against a rubric I help the client define, drafts a personalized outreach email, and logs everything in a spreadsheet. I do not write the emails myself. I design the system that does it.

Here is how I structure the work, the tools I use, and where it breaks down.

## What I mean by an agent

To me, an agent is not a chatbot. It is a scripted loop that takes an input, calls a language model to decide what to do next, executes a tool, observes the result, and repeats until a condition is met. The model does not just answer questions. It chooses actions.

A typical agent I build has three parts:
- A trigger (new row in Google Sheets, new email in an inbox, webhook from a website)
- A reasoning loop (language model plus tool definitions)
- A destination (Slack message, email draft, database record, calendar event)

## My stack

I keep the stack boring so clients can maintain it without me.

- **n8n**: workflow orchestration and the agent loop. It self-hosts or runs in the cloud, and it connects to almost any API.
- **OpenAI API**: the reasoning engine. I use function calling so the model can request specific actions instead of just generating text.
- **Supabase**: short-term memory and state storage. The agent writes conversation history and task status here so it does not repeat steps if it restarts.
- **Slack API**: notifications and manual approval checkpoints. The agent posts a draft and waits for a reaction before sending.

I avoid proprietary agent frameworks that lock me into a single vendor’s abstraction layer. If a tool changes its API, I want to rewrite one HTTP node, not relearn a framework.

## A standard project workflow

1. **Discovery.** I record a 30-minute call where the client shows me the manual process they want to offload. I ask for three examples of completed work and three examples of rejected work. I need to see both the happy path and the edge cases.

2. **Tool inventory.** I list every tool the agent needs access to: Gmail, Google Sheets, LinkedIn, Stripe, etc. I check API documentation for rate limits and authentication requirements before I promise anything.

3. **Rubric design.** I write a one-page scoring rubric with the client. For a lead agent, it might be: company size over 10 employees, uses a custom domain, decision-maker email found, budget signal present. The model scores each lead from 0 to 100 based on these rules.

4. **Build the loop in n8n.**
   - Trigger: new Google Sheet row.
   - AI node: “Decide the next action. Available tools: search_domain, draft_email, log_result, ask_human.”
   - Tool node: executes the chosen action via HTTP request.
   - Condition: if confidence below 0.8, route to Slack for human approval; otherwise continue.
   - Loop: repeat until task marked complete or max five iterations reached.

5. **Edge-case testing.** I run the agent against 20 historical records. I intentionally break inputs: missing email fields, fake domains, out-of-office replies. I fix the prompts and tool descriptions until the failure rate drops below 5 percent.

6. **Handoff.** I deliver a Loom walkthrough, a read-only n8n export, and a one-page runbook explaining how to pause the agent, rotate API keys, and read the Supabase logs.

## Pricing and positioning

I sell outcomes, not hours.

- **Build fee:** $8
