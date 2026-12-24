# AI agent workflows

# Building Deterministic AI Agent Workflows

I spent six months debugging an agent that kept inventing API endpoints. It had access to a calculator, a search tool, and a database client. The problem was not the model. It was the workflow: I gave the agent too much freedom and not enough structure. After I replaced the open-ended loop with a directed graph, the failure rate dropped from roughly 40 percent to under 5 percent. That is the difference between a chatbot and a workflow.

## What I mean by an agent workflow

An agent workflow is a state machine, not just a prompt chain. It consists of three parts: agents that decide what to do, tools that execute actions, and edges that route control between them. The state lives in a database, so if the system crashes halfway through, it can resume from the last checkpoint instead of starting over.

I distinguish this from a simple LLM pipeline by one test: can a human trace exactly which tool was called, with what input, and why the next step was chosen? If the answer is no, you have a black box, not a workflow.

## The stack I use

I write these systems in Python. My standard stack includes:

- **LangGraph** or **CrewAI** for graph definition and agent orchestration
- **PostgreSQL** for persistent state and checkpoints
- **Redis** for task queues and short-lived caches
- **Docker** to run untrusted tool code in isolated containers
- **Anthropic or OpenAI APIs** as the model backend, with the API key injected at runtime, never hard-coded

I pin dependency versions in a `requirements.txt` file and review them quarterly. I do not rely on browser-based agent frameworks for production workloads because I need deterministic network egress controls.

## A concrete example: invoice processing

Here is a workflow I run in production. It processes vendor invoices and decides whether to auto-approve them or route them to a human.

**Step 1 — Classifier.**  
An agent reads the extracted text from a PDF and assigns one of three categories: `services`, `goods`, or `expense`. It outputs a JSON object with a confidence score.

**Step 2 — Extractor.**  
A second agent pulls line items, tax totals, and vendor IDs. It validates the output against a JSON schema. If validation fails, it retries up to three times with the error message appended to the prompt.

**Step 3 — Policy check.**  
This is not an LLM step. It is a hard-coded rules engine that compares the extracted totals against spend limits. For example, any invoice over $5,000 requires manager approval. This rule lives in a YAML file that non-engineers can edit.

**Step 4 — Router.**  
If the policy check passes, the workflow writes an `approved` record to PostgreSQL and sends a webhook to the accounting system. If it fails, the workflow creates a task in a human review queue and pauses.

**Numbers from production:**  
- About 90 percent of invoices auto-approve without human intervention.  
- Each step has a 30-second timeout.  
- The full workflow completes in under two minutes for 95 percent of cases.  
- Failed steps are retried with exponential backoff starting at one second.

## State and memory

I checkpoint state after every edge transition. The state object includes the thread ID, the current step, the raw inputs, tool outputs, and any user messages. If a worker node dies during step 3, a new worker picks up the thread ID, loads the checkpoint, and resumes at step 3. This prevents duplicate charges and duplicate emails, which are the most common failure modes in agent systems.

Memory is scoped to the thread
