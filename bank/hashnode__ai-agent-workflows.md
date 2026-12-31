# AI agent workflows

# How I Build AI Agent Workflows That Survive Real Workloads

The first agent I shipped looked impressive in a demo and collapsed on real data. It could browse, summarize, and call APIs, but it also invented customer IDs, retried the same failed request 11 times, and prepared a refund email before anyone approved it. That failure changed how I build every workflow: an agent is not a model with tools. It is a small system with a model inside it.

Here is the architecture and process I use now.

## What I Mean by an Agent Workflow

A chatbot answers questions. An agent workflow changes state in the world. It reads an invoice, extracts fields, checks a vendor record, decides whether the invoice needs approval, and writes a structured result to a queue. The difference matters because a wrong chatbot answer is annoying; a wrong agent action costs money or trust.

Because of that, I do not start by choosing a model. I start by drawing the state machine.

## The Four Parts I Always Separate

I keep four layers distinct, even in small projects.

### 1. Planner

The planner decides the next action. I give it a narrow job: choose one tool, pass validated arguments, and stop when the task is complete. I do not let it write prose to the user and call tools in the same turn unless the task is genuinely conversational.

I cap the planner at six steps. If it has not finished in six steps, I stop the run and send it to a human queue. That single rule prevents most runaway loops.

### 2. Tool Layer

Tools are ordinary functions with strict schemas. I use Pydantic models for arguments and return values, even when the model supports function calling. If the model returns `{"vendor_id": "ACME"}` but my schema expects an integer, the tool call fails before anything touches the database.

I keep the tool set small. Five tools is usually my upper limit for a first version. If I need more, I split the workflow into two agents rather than giving one planner a larger menu.

### 3. State and Memory

I store state explicitly: task ID, input, completed steps, tool results, errors, and current status. I do not rely on the model to remember what happened three steps ago. LangGraph makes this easy, but plain Python with a small state object works fine for simpler tasks.

I also keep a compact run log. Every tool call, result, and decision is recorded with timestamps and token counts. When a run fails, I want to inspect the exact sequence without guessing.

### 4. Evaluator and Guardrails

After the planner proposes an action, a separate validation step checks it. I use rule-based checks first: required fields present, numeric ranges sensible, vendor exists, amount below approval threshold. Only after those checks pass does the action execute.

For high-impact actions, such as refunds, account changes, or external emails, I add an approval gate. The agent can prepare the action, but a human must approve it before execution.

## A Concrete Example: Invoice Triage

Here is a simplified workflow I use for invoice triage.

Input: an invoice PDF and metadata.

Step one: extract fields with a document parser. I do not ask the LLM to read raw PDF text unless the parser fails.

Step two: the planner calls `lookup_vendor` with a normalized vendor name. The tool returns `vendor_id`, `payment_terms`, and `risk_score`.

Step three: the planner calls `check_duplicate_invoice` using vendor ID, invoice number, and amount.

Step four: if duplicate risk is high, the workflow stops and routes to review. Otherwise, it calls `calculate_approval_route`, which returns one of `auto_pay`, `manager_review
