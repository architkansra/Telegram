# AI agent workflows

# Building Unattended AI Agent Workflows

The first agent workflow I left running overnight processed 47 support tickets. It drafted replies for 31 of them and escalated 16 to a human queue. It also hallucinated a refund policy once, which cost me a morning of cleanup. That experience taught me the difference between a demo that works in a notebook and a workflow that runs unattended.

An AI agent workflow is not just a chatbot with extra steps. It is a loop where a language model decides which tools to call, interprets the results, and decides whether to continue, hand off, or stop. The LLM is the runtime; everything else is plumbing.

## What I actually build

I separate the agent into five parts:

1. **Trigger**: A webhook, a scheduled cron job, or a new file landing in a folder.
2. **Planner**: The LLM receives a system prompt, the current state, and a list of available tools.
3. **Tools**: API calls, database queries, email drafts, or Slack messages. Each tool returns structured text back to the planner.
4. **Memory**: A short conversation buffer plus a persistent store—usually a JSON blob or a vector database—for facts that outlive a single run.
5. **Guardrails**: A maximum step count, a hard timeout, and an output schema the LLM must follow.

Without guardrails, an agent can loop forever calling the same tool or burn through tokens on a task that should have failed fast.

## A concrete workflow: invoice triage

Here is a workflow I run to handle incoming vendor invoices:

**Trigger**: A PDF lands in a monitored folder.

**Step 1 — Extract**: A local OCR script turns the PDF into raw text.

**Step 2 — Classify**: The LLM reads the text and outputs one of three labels: `purchase_order`, `recurring_subscription`, or `unrecognized`.

**Step 3 — Extract fields**: If classified, the LLM pulls vendor name, invoice number, amount, and due date into a strict JSON schema.

**Step 4 — Verify**: A Python script checks the invoice number against an internal spreadsheet via API.

**Step 5 — Act**:
- If the invoice matches and the amount is under $2,000, the agent drafts an email in my drafts folder for approval.
- If the amount is over $2,000, it posts to a Slack channel for a manager.
- If anything fails validation, it logs the issue and notifies me directly.

I orchestrate this with Python and LangChain for the agent logic, and n8n for the folder watching and HTTP calls. The LLM calls are made through the OpenAI API with temperature set to 0.1 for extraction tasks and 0.4 for drafting.

## Failure handling that matters

Agents fail in predictable ways. I plan for three:

**Output parsing errors**: The LLM returns markdown instead of JSON. I wrap every tool call in a retry loop—maximum three attempts—and if it still fails, I route the item to a human queue instead of guessing.

**Tool timeouts**: An external API hangs. I set a 12-second timeout on every outbound call. On timeout, the agent logs the failure and moves to the next step rather than blocking the whole run.

**Cost drift**: Because agents can call the LLM multiple times per task, I track token usage per workflow ID. If a single run exceeds 8,000 total tokens, it pauses and alerts me. That limit stopped one runaway loop before it reached a $40 bill.

## The honest trade-off

The biggest trade-off is observability. A traditional script fails at a line number; an agent fails inside a probabilistic decision you cannot step through with a debugger. When an agent
