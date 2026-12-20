# Freelancing with AI agents

# Freelancing With AI Agents: My Setup and the Trade-Offs

I bill clients for outcomes, not hours, but my agents do the hours.

I started freelancing as a developer who wrote scripts and moved data between apps. Over the last few years, I shifted to building small autonomous loops—AI agents—that watch an inbox, draft replies, update a CRM, and flag exceptions for me to review. I now run three of these loops across two clients, and they handle roughly 150 tasks a week that I used to do manually.

Here is how I set it up, what I charge, and where it breaks.

## What I mean by an agent

I do not mean a chatbot you talk to in a sidebar. I mean a program that receives a trigger, reasons through a task using a large language model, takes action in other tools, and writes the result back somewhere. The loop looks like this:

1. **Trigger:** A new email arrives in a shared support inbox, or a row is added to a Google Sheet.
2. **Reasoning:** An LLM reads the message, checks past tickets in a vector database, and decides what to do.
3. **Action:** It drafts a response, creates a task in a project board, or updates a database record.
4. **Review:** The draft sits in a pending folder. I approve, edit, or reject it before anything goes to the client.

That last step is non-negotiable. I never let an agent send something without a human checkpoint.

## My stack

I keep the stack boring and replaceable. If one service changes its pricing or shuts down, I can rebuild the loop in a weekend.

- **Orchestration:** n8n or Make. I use n8n for self-hosted workflows and Make when a client needs something they can tweak themselves.
- **Language model:** Anthropic Claude or OpenAI GPT, depending on which handles the client's document format better. I switch models per task, not per project.
- **Memory:** Supabase with pgvector. I store previous tickets, client style guides, and product FAQs there so the agent can retrieve context instead of guessing.
- **Authentication:** OAuth2 through the individual platforms (Gmail, Slack, Notion, etc.). I never paste API keys into a chat interface.

Costs stay low. The API calls for a loop that handles 150 items a week usually run under $30 a month. The real expense is the time I spend writing prompts and monitoring edge cases.

## A concrete client example

One client runs an e-commerce store. Customers email about order status, returns, and product compatibility. Before I built the agent, my client spent four hours every morning sorting those emails.

I built a loop that:

- Watches the support inbox via IMAP.
- Classifies each email into one of five categories using the LLM.
- Pulls the order number and checks it against the Shopify API.
- Drafts a reply in Gmail using the client's tone guide stored in Supabase.
- Marks the email as "needs review" and leaves it in a draft folder.

My client reviews the drafts in about 20 minutes each morning and hits send. The agent does not process refunds or change shipping addresses. Those actions require my manual approval through a separate button in the workflow.

## How I price this work

I do not charge by the hour for the agent's runtime. I charge for the system.

- **Build fee:** $2,000 to $5,000 per agent, depending on how many tools it touches and how much cleanup the client's data needs.
- **Monthly retainer:** $500 to $1,500 per agent for monitoring, prompt tuning, and handling API changes.

The retain
