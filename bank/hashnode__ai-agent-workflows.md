# AI agent workflows

# Building Reliable AI Agent Workflows: A Step-by-Step Framework

The first agent I built looped for 47 iterations before I killed the process. It was supposed to read three PDFs, extract pricing tables, and email a summary. Instead, it kept rewriting the same paragraph and burned through roughly $0.12 of API credits per minute. I learned that an agent is not just a chatbot with a longer prompt. It is a workflow with loops, guards, and exit conditions.

Here is how I structure AI agent workflows so they run unattended without becoming expensive infinite loops.

## What I mean by an agent workflow

An AI agent workflow is a sequence of steps where a large language model decides which action to take next, rather than following a fixed script. The model has access to tools—search, database queries, email sends, code execution—and it chooses when to use them.

The difference between a standard prompt chain and an agent workflow is the feedback loop. A chain runs linearly: input to model A, then to model B. An agent observes the result of its own action, decides if the task is complete, and either finishes or tries again.

## The pattern I use

Every agent workflow I deploy follows six stages:

1. **Trigger**: A webhook, cron schedule, or manual button starts the run.
2. **Classifier**: A small, fast model categorizes the input. This keeps expensive models from working on irrelevant tasks.
3. **Planner**: The main model breaks the goal into numbered subtasks and writes them to a scratchpad.
4. **Worker**: Specialized prompts execute one subtask at a time, each with its own tool access.
5. **Validator**: A separate model or rule-based check judges whether the output meets the acceptance criteria.
6. **Output handler**: The result is written to a database, sent via email, or queued for human review.

If the validator fails, the workflow returns to the planner with the error message attached. I cap retries at three attempts. After that, the run fails and alerts me.

## A concrete example: support ticket triage

I run a workflow that processes incoming support emails. Here is the exact flow:

**Step 1 — Intake**  
An email arrives via webhook. The payload includes sender, subject, body, and attachments.

**Step 2 — Classification**  
I send the subject and first 500 characters of the body to a small model with temperature set to 0. It returns one of four labels: billing, technical, feature-request, or spam. Spam is discarded immediately. This step costs less than $0.001 per email.

**Step 3 — Knowledge retrieval**  
For technical tickets, the workflow queries a vector database (I use Pinecone) with the ticket text. It retrieves the three most relevant documentation chunks, limited to a combined 4,000 tokens to stay inside context limits.

**Step 4 — Drafting**  
A planner model with temperature 0.7 writes a draft response and lists any missing information. It also assigns a priority: P1 for production outages, P4 for general questions.

**Step 5 — Validation**  
A validator model checks the draft against two rules: it must not promise features that do not exist, and it must not include the customer’s email address in the body. I run this validator on a local model to avoid API costs on every ticket.

**Step 6 — Delivery**  
If validation passes, the draft goes to a Slack channel for human approval. A teammate clicks “Approve” or “Reject.” Approved drafts are sent through SendGrid. Rejected drafts return to the planner with the reviewer’s comment attached.

## Tools in my stack

- **Orchestration**: LangGraph (Python)
