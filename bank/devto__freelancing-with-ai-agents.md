# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I use AI agents to handle the repetitive parts of my freelance projects so I can focus on strategy and client relationships. It is not about replacing my judgment; it is about not doing the same data entry, formatting, and first-draft work for every new client.

Here is how I have structured it, what I charge, and where it breaks down.

## What I delegate to agents

I split client work into three buckets: agent-only, human-only, and agent-drafted with human review.

**Agent-only tasks:**
- Summarizing long documents or client briefs into one-page briefs
- Cleaning and normalizing messy CSV exports
- Turning meeting transcripts into action-item lists with owners and due dates
- Drafting standard status emails based on project board updates

**Human-only tasks:**
- Final pricing and contract terms
- Strategic recommendations
- Delivering bad news or scope changes to clients
- Signing off on anything that goes directly to a customer

**Agent-drafted, human-reviewed:**
- Blog outlines and first drafts
- Code scaffolding for boilerplate features
- Social media captions from long-form content
- Proposal sections based on previous winning proposals

## My stack

I keep the toolchain small so I do not spend more time maintaining the automation than doing the work.

- Language models via API: Anthropic and OpenAI
- Workflow orchestration: n8n or Make
- Vector store for client knowledge bases: Pinecone or pgvector
- Client knowledge storage: Notion or Airtable
- Notifications and handoffs: Slack and Gmail

I do not build custom agents from scratch for every client. I clone a base workflow and swap in the client’s brand voice document and data sources.

## Step-by-step workflow for a new client

**Step 1: Map the process**
I record a Loom video of myself doing the task once manually. I write down every decision point, every copy-paste, and every place where I have to ask the client for clarification. If the task has fewer than three decision points, it is a candidate for an agent.

**Step 2: Build the knowledge base**
I create a client-specific folder in Notion or Airtable. I upload their brand guidelines, past work examples, style preferences, and any standard operating procedures they have shared. I connect this folder to a vector store so the agent can retrieve context instead of guessing.

**Step 3: Configure the agent**
In n8n or Make, I set up a trigger. Common triggers are:
- A new row added to a client Google Sheet
- A new email with a specific subject line
- A file uploaded to a specific Dropbox folder

The agent pulls the input, queries the client knowledge base for relevant context, generates an output using the language model API, and posts the result to a Slack channel for my review.

**Step 4: Set guardrails**
I add a mandatory human approval step before anything reaches the client. The agent output lands in a “pending review” channel. I edit it, approve it, or reject it with feedback. Rejected outputs go back into the knowledge base as negative examples so the agent does not repeat the mistake.

**Step 5: Handoff to the client**
Approved work is delivered through the client’s existing channel—email, Slack, or their project management tool. The client never knows an agent was involved unless I tell them.

## How I price it

I stopped charging by the hour for tasks agents handle. Instead, I use project-based pricing with three tiers:

- **Strategy tier:** I do the thinking, planning, and client calls. ($150–$250 per hour)
- **Production tier:** I use agents for drafts and cleanup, then polish
