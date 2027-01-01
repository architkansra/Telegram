# AI agent workflows

# How I Build AI Agent Workflows That Run Without Babysitting

The first agent I deployed to production sent 400 API calls to a vendor in one night because it got stuck in a retry loop. It cost me $80 in token fees and taught me that an AI agent is not a magic script. It is a state machine with an LLM as the decision layer, and if you do not bound that layer, it will burn money and annoy your users.

I now build agent workflows as constrained loops, not open-ended conversations. Here is the pattern I use, the tools I pick, and where it breaks.

## What an agent workflow actually is

To me, an agent workflow is a program that repeats four steps until a task is done or a hard limit is hit:

1. **Observe** – Read input from a trigger (email, webhook, database row, Slack message).
2. **Reason** – Ask an LLM what to do next, given the current state and available tools.
3. **Act** – Execute one tool: query an API, write to a database, send a message, or run code.
4. **Remember** – Save the result to short-term memory so the next iteration knows what happened.

If the task is not complete, the loop restarts. I cap it at five iterations per trigger. Without that cap, a reasoning error becomes an infinite loop.

## A concrete workflow I run

I operate an inbox triage agent for a small operations team. It handles incoming support emails.

**Trigger:** New unread message in a shared Gmail inbox.

**Tools available to the agent:**
- Gmail API (read, mark read, draft reply, send)
- Notion API (search internal knowledge base)
- Slack API (post to a channel, send direct message)
- Linear API (create a ticket)
- Python snippet (extract dates and invoice numbers with regex)

**The loop:**
1. The agent reads the email body and subject.
2. The LLM classifies it: invoice, support question, sales lead, or spam.
3. If invoice: it extracts the vendor name and amount using regex, creates a draft in QuickBooks, and posts a summary to Slack.
4. If support question: it searches Notion for matching articles, drafts a reply, and waits for human approval before sending.
5. If sales lead: it creates a Linear ticket and assigns it to the sales owner.
6. If spam: it marks the email read and archives it.

After each action, the agent records the outcome in a Postgres table keyed by message ID. If the same message ID appears again, the loop skips it.

**Numbers I track:**
- Max 5 reasoning steps per email.
- 30-second timeout per tool call.
- About 80% of emails reach resolution without human intervention.
- Roughly $0.04 to $0.09 per email in LLM and API costs, depending on message length.

## The stack I use

I do not chase new frameworks. I pick tools that let me see every step in logs.

- **Orchestration:** LangGraph or CrewAI. LangGraph gives me explicit state control; CrewAI is faster to prototype but harder to debug at scale.
- **Reasoning model:** A mid-tier model for planning (GPT-4o or Claude 3.5 Sonnet class). I do not use the largest model for every step; it is slower and more expensive without better outcomes for simple classification.
- **Memory:** Postgres with pgvector for conversation history and semantic search. Pinecone if I need managed vector infrastructure, but I prefer keeping everything in one database.
- **Glue:** Python for the agent core, n8n for webhook ingestion and Slack notifications when the agent needs a human.

##
