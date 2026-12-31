# AI agent workflows

# How I Build AI Agent Workflows That Actually Run

I stopped treating LLMs as chatbots and started treating them as workers with a checklist. The shift happened when I stopped asking one model to write an answer and started wiring together a loop: read input, decide which tool to call, run the tool, read the result, decide again. That loop is what I call an AI agent workflow.

Here is how I structure them, what I use, and where they break down.

## The Anatomy I Repeat Every Time

Every agent workflow I deploy has four parts:

1. **Trigger.** A webhook, a scheduled cron, or a new row in a database.
2. **Planner.** An LLM that reads the input and picks the next action from a fixed list.
3. **Tools.** Deterministic functions: search a database, send an email, scrape a page, calculate a total.
4. **Memory.** A key-value store that remembers what happened in the previous step so the agent does not ask for the same information twice.

Without memory, the agent forgets. Without a fixed tool list, it hallucinates actions. Without a trigger, it never starts.

## A Concrete Example: Lead Intake

I built one workflow to handle inbound lead emails. It runs like this:

**Step 1 — Capture.** A new email hits a shared inbox. n8n catches the webhook and passes the subject, sender, and body to the agent.

**Step 2 — Classify.** The planner reads the email and outputs one of three labels: `sales`, `support`, or `spam`. It uses a small, cheap model for this classification. If the confidence score is below 0.8, it routes to a human queue instead of guessing.

**Step 3 — Enrich.** For `sales` leads, the agent calls a CRM lookup tool with the sender's email domain. It pulls company size and industry if they exist in the database.

**Step 4 — Respond.** A second LLM drafts a reply using the enrichment data. The draft is saved as a draft email, not sent automatically. A human reviews and hits send.

**Step 5 — Log.** The outcome is written to a Postgres table with a timestamp, the label chosen, and whether a human edited the draft.

End-to-end, the agent handles the first four steps in about 20 seconds. The human review adds roughly two minutes. Before this workflow, the same intake took a person fifteen minutes of copy-pasting between Gmail, LinkedIn, and the CRM.

## Tools in My Stack

I keep the stack boring so the workflow is easy to debug six months from now.

- **Orchestration:** n8n. It handles the webhook, the branching logic, and the retries when a tool times out.
- **LLM access:** OpenAI API and Anthropic API. I use the cheaper model for classification and the more capable model for drafting.
- **Memory and state:** Supabase. I store conversation state in a JSONB column so the agent can resume if the connection drops.
- **Vector search:** pgvector inside Supabase. I use it when the agent needs to find past tickets that resemble the current one.
- **Notifications:** Slack webhook. The agent posts a message when it escalates to a human.

I avoid chaining more than five tools in a single run. Longer chains increase the chance that one bad API response breaks the whole sequence.

## Numbers I Track

For every workflow I maintain, I watch three metrics:

- **Automation rate:** The percentage of runs that finish without human intervention. My lead intake workflow sits at roughly 70 percent. The other 30 percent need a human to edit the draft or fix a CRM mismatch.
- **Cost per run:** I calculate token usage plus API call
