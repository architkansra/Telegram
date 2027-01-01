# AI agent workflows

# How I Build AI Agent Workflows

The first agent workflow I built cost me $47 in API credits and never sent a single email. It looped for six hours because the planner kept deciding it needed more research, and I had no circuit breaker. I have since rebuilt that pattern three times, and each version is cheaper, slower in a good way, and actually stops when it should.

An AI agent workflow is not a chatbot. It is a sequence where a large language model decides which tools to call, in what order, based on a goal you set. The model does not just answer; it acts. It can query a database, write a file, send an HTTP request, or route a task to a human. My job is to give it guardrails so it cannot act forever.

## The parts I always include

Every workflow I ship has five pieces. Leave one out and the system eventually breaks in production.

**1. Trigger**  
Something starts the run. In my setup this is usually a webhook, a file upload to object storage, or a cron schedule. I never let an agent start itself without an external event.

**2. Planner**  
An LLM receives the goal and available tools, then outputs a step list. I use structured output so the planner returns JSON, not free text. If it returns malformed JSON three times, the run fails.

**3. Executor**  
A runtime that calls the tools the planner requested. I have used n8n for visual orchestration and LangChain for code-based control. The executor must handle timeouts, retries, and API rate limits separately from the LLM.

**4. Memory**  
Context that persists between steps. I store conversation history in PostgreSQL and long-term facts in a vector database. Without memory, the agent forgets what it did two steps ago.

**5. Evaluator**  
A check that decides if the output is good enough. This can be another LLM call, a regex match, or a simple threshold. If the evaluator says no, the workflow loops back to the planner with feedback.

## A concrete example: vendor invoice processing

Here is a workflow I run weekly to process incoming invoices.

1. A PDF lands in an S3 bucket.
2. A text-extraction tool converts the PDF to plain text.
3. An LLM extracts vendor name, total amount, due date, and line items. I request JSON with strict schema validation.
4. The executor compares the vendor name against a QuickBooks customer list using fuzzy matching.
5. If the amount is under $5,000 and the vendor matches, the executor creates a draft bill in QuickBooks and sends a Slack message to the accounting channel.
6. If the amount is over $5,000 or the vendor does not match, the executor posts to a review channel and waits for manual approval.
7. Every step writes to a PostgreSQL log with the run ID, tool used, input, output, and latency.

Numbers I track for this workflow:
- Extraction accuracy: about 92% on digital PDFs, roughly 67% on scanned images.
- Cost: about $0.012 per invoice at standard token rates.
- Latency: 8 to 22 seconds per invoice, mostly spent waiting on the LLM and QuickBooks API.
- False approval rate: under 1 in 200 when the evaluator includes a vendor-name threshold.

## Tools I actually reach for

I do not chase new frameworks. I pick tools that let me see what happened when something fails.

- **Language model**: OpenAI GPT-4 or Anthropic Claude for planning and extraction. I switch based on which one follows JSON schema better for the specific task.
- **Orchestration**: n8n when the team needs to
