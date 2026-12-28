# Freelancing with AI agents

# How I Freelance Using AI Agents

I run a freelance business building small automation tools for clients. Most of my delivery work now passes through at least one AI agent before I review it. I do not sell "AI strategy" or prompt packs. I sell working systems that handle repetitive client tasks, and I use agents to build them faster.

Here is the exact workflow I use, with the tools, numbers, and steps I follow.

## The services I offer

I typically scope three types of agent-based projects:

1. **Lead qualification.** An agent reads inbound form submissions, enriches them with public data, scores them against my client's ideal customer profile, and drafts a reply. I charge $800 to $1,200 for this.
2. **Support ticket triage.** An agent categorizes tickets, pulls relevant context from a help desk, and suggests a response. A human agent on my client's team approves before anything is sent. I charge $1,000 to $1,500.
3. **Content repurposing.** An agent takes a long-form document, extracts key points, and formats them for three different platforms with platform-specific constraints. I charge $600 to $900.

I used to charge $400 to $600 for manual versions of these same setups. The agent layer lets me deliver in 6 to 10 hours of build time instead of 20 to 30 hours of manual configuration.

## My stack

I keep the stack boring so I can hand it off without the client needing a machine learning engineer.

- **Orchestration:** CrewAI when I need distinct roles (researcher, writer, reviewer); LangGraph when I need stateful loops and memory.
- **Database/state:** Supabase for storing conversation history and job queues.
- **Integrations:** Gmail API, Notion API, Google Sheets API, and Slack webhooks.
- **Hosting:** Railway or a $6/month VPS running Docker.
- **Payments and contracts:** Stripe for invoicing, HelloSign for contracts, GitHub for version control.

## Step-by-step delivery process

**Step 1: Pick a task that is repetitive and rules-heavy.**
I only take on work where the input and output are predictable. If a task requires high-stakes judgment or creative taste, I do not put an agent on it. Good examples: sorting emails, summarizing meeting notes, updating CRM fields. Bad examples: negotiating prices, writing brand voice from scratch, handling angry customers.

**Step 2: Define the agent's tools.**
I list every API the agent is allowed to call. For a lead qualification agent, that might be: `search_company`, `write_to_sheet`, `send_draft_email`. I never give an agent direct write access to production databases or the ability to send emails without a human-in-the-loop checkpoint.

**Step 3: Write the system prompt and provide examples.**
I write a system prompt that defines the agent's role, constraints, and output format. I include three to five few-shot examples of good and bad outputs. If the agent is supposed to draft a Slack message, I show it what a good draft looks like and what a hallucinated one looks like.

**Step 4: Run it in a sandbox with my own data.**
Before the client sees anything, I run the agent against 20 to 30 historical records from my own accounts. I check for hallucinated API parameters, infinite loops, and off-topic responses. This debugging phase usually takes two to three hours.

**Step 5: Add a review gate.**
Every agent output lands in a Notion database or a Slack channel where I (or the client) approve it before it goes live. The agent drafts; a human
