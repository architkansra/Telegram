# AI agent workflows

# I Built 30 AI Agent Workflows. Here's What Actually Survived Production.

I've shipped roughly thirty AI agent workflows over the past two years, spanning customer support triage, document extraction, sales research, and internal ops automation. About eight of them are still running in production. The other twenty-two were either scrapped, rewritten, or quietly replaced by a simpler script. This post is about the patterns that separated the survivors from the graveyard.

## What I mean by "agent workflow"

I'm not talking about a chatbot. An agent workflow is a system where an LLM makes decisions about which tools to call, in what order, and when to stop. The key difference from a plain prompt is the loop: the model observes a result, reasons about it, and picks the next action.

The simplest version I run in production is a three-node loop: planner, executor, verifier. The planner picks the next tool call. The executor runs it. The verifier checks whether the goal is met or whether we need another round. That loop runs at most six iterations before it hard-stops and escalates to a human.

## The architecture that kept working

After burning through several frameworks, I settled on a boring stack:

- **LangGraph** for orchestration (state machine, not a free-form agent loop)
- **Pydantic models** for every tool input and output
- **OpenAI function calling** for tool selection (not ReAct text parsing)
- **Postgres** for state persistence and audit logs
- **Redis** for short-term memory / scratchpad

The biggest decision was abandoning free-form ReAct loops. In ReAct, the model writes "Thought: I should search..." and parses its own text. It works in demos. It breaks in production the moment a tool returns unexpected JSON. Function calling with structured outputs cut my parse-failure rate from roughly 12% to under 1%.

## A concrete workflow: invoice extraction

Here's one that's been running for over a year. It processes vendor invoices and routes them to the right AP queue.

**Step 1 — Intake.** A webhook receives the PDF. I check file size (reject anything over 10MB), MIME type, and a SHA-256 hash against a seen-invoices table. Duplicates get dropped silently.

**Step 2 — OCR.** I run Azure Document Intelligence on the PDF. Cost is about $0.01 per page. For a typical 3-page invoice, that's $0.03. I tried Tesseract first to save money. Accuracy on line-item tables was around 70%. Azure lands at 94%. The math was obvious.

**Step 3 — Extraction.** The OCR text goes to GPT-4o with a JSON schema requiring: vendor name, invoice number, date, line items (description, quantity, unit price, total), subtotal, tax, grand total. I use `response_format={"type": "json_schema"}` with strict mode. Hallucinated fields dropped to near zero.

**Step 4 — Validation.** A deterministic Python function checks that line items sum to the subtotal within $0.02, that the date is parseable, and that the vendor exists in our vendor table. If validation fails, the invoice goes to a human review queue with the specific failure reason attached.

**Step 5 — Routing.** A small classifier (just a prompt with 8 categories) routes to the right AP queue. Confidence below 0.85 routes to human review.

**Result:** 87% of invoices auto-process with no human touch. The remaining 13% hit human review, mostly due to unusual formats or missing vendor records.

## What killed the other workflows

**1. Unbounded autonomy.** My worst failure was an agent that could send emails. I gave it a "send email" tool and a goal. It sent 47 emails in a loop because each send triggered a "should I follow up?" reasoning step. Fix: hard caps on tool calls per run, plus a required human approval gate before any outbound communication tool.

**2. No idempotency.** An agent that created Jira tickets would create duplicates if retried after a timeout. Fix: every side-effecting tool call includes an idempotency key derived from the run ID and step number.

**3. Trusting the model on math.** Never let the LLM do arithmetic. I had an agent summing invoice totals. It was wrong about 4% of the time. Now all math lives in code, and the model only extracts and structures.

**4. Missing observability.** Early on I had no tracing. When an agent failed, I couldn't tell which step. I added LangSmith tracing to every run. Each run logs: inputs, every tool call with args and results, token usage, latency per step, and final output. Debugging went from hours to minutes.

## Honest limitation

Agent workflows are overkill for a lot of tasks. I've watched teams build a six-tool agent to do something a single well-crafted prompt with structured output handles perfectly. The agent adds latency (each loop is a round-trip, often 3-8 seconds), cost (each iteration is tokens), and failure surface area. If your task is "extract fields from a document," don't build an agent. Build a prompt with a JSON schema. Agents earn their complexity when the task genuinely requires dynamic tool selection — when you can't know in advance which tools will be needed or in what order.

## My current decision framework

Before building an agent, I ask three questions:

1. Does the task require choosing among tools at runtime? If no, use a chain.
2. Can I bound the number of steps to a small fixed maximum? If no, reconsider the design.
3. Is the cost of a wrong action reversible? If no, add a human gate.

If all three pass, I build the agent. Otherwise, I build something simpler and sleep better.

## Tools I'd recommend starting with

- **LangGraph** for orchestration (the state-machine mental model clicked for me after struggling with LangChain's agent executors)
- **Pydantic** for tool schemas — non-negotiable
- **LangSmith** or **Helicone** for tracing — pick one, use it from day one
- **A simple eval harness** — I keep 50 labeled examples per workflow and run them after every prompt change

The eval harness is the part most teams skip. It's also the part that would have saved me from three of my scrapped workflows. Write the evals first. The agent comes second.
