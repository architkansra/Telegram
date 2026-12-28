# AI agent workflows

# Building AI Agent Workflows That Actually Run Unattended

I stopped manually moving data between my CRM, my documentation site, and my invoice generator after I built an agent workflow that handles the handoffs for me. The difference between a chatbot and an agent workflow is that a chatbot answers once and stops. An agent workflow plans, acts, checks its own work, and only stops when a defined condition is met.

Here is how I build them, what I use, and where they break down.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph of language-model calls separated by deterministic code. The model does not run free-form forever. It executes inside guardrails I write in Python.

My standard design uses three node types:

1. **Planner** – Reads the goal and available tools, then outputs the next single action as structured JSON.
2. **Executor** – Runs that action through an API, database query, or shell command.
3. **Verifier** – Checks the result against success criteria. If it fails, it routes back to the planner with an error message; if it passes, it moves to the next step or terminates.

I cap the loop at ten iterations. Without a hard cap, a misconfigured agent will call the same failing tool repeatedly until the budget is gone.

## A concrete example: processing support tickets

I run this workflow on a queue of inbound support tickets. The goal is to categorize each ticket, pull relevant context from our knowledge base, draft a reply, and save it for review.

**Step 1: Intent classification**
The planner receives the ticket text and returns one of five categories plus a confidence score. If confidence is below 0.8, the ticket is routed to a human queue instead of continuing.

**Step 2: Context retrieval**
A second node queries a vector store for documentation chunks matching the ticket category. I limit retrieval to three chunks and keep the total context under 4,000 tokens to control cost.

**Step 3: Draft generation**
An executor node generates a reply using the ticket text and retrieved chunks. I use a temperature of 0.2 here because I want consistency, not creativity.

**Step 4: Verification**
A verifier checks that the draft does not contain promises outside our service terms and that it answers the specific question asked. If it fails, the planner revises the draft once. If it fails twice, the ticket goes to a human.

**Step 5: Output**
Approved drafts are written to a drafts folder in our help desk system. Rejected tickets are logged with the failure reason.

The full run takes roughly eight seconds per ticket and costs under two cents in API fees at current token pricing. I process about 120 tickets per day through this pipeline without manual intervention.

## The stack I use

I write the orchestration in Python. For the graph itself, I have used LangGraph and CrewAI interchangeably; both let me define nodes and edges explicitly rather than hoping the model figures out the sequence. For the model layer, I call the OpenAI and Anthropic APIs directly. I store embeddings in Chroma because it runs locally during development and scales to a managed instance later without changing the query code.

Each agent node gets its own system prompt. I keep prompts under 600 tokens and version them in a YAML file so I can roll back if a change increases failure rates.

For secrets, I never hardcode API keys. I load them from environment variables at runtime and run the worker inside a Docker container with a read-only filesystem except for a single logs volume.

## Numbers I track

I monitor three metrics for every workflow deployment:

- **Loop depth**: Average number of planner-executor-verifier cycles per run. If this creeps above three, a prompt is usually too vague.
- **
