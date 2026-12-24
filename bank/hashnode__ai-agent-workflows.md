# AI agent workflows

# Building Deterministic AI Agent Workflows That Actually Run

The first autonomous agent I deployed sent the same follow-up email to a prospect twelve times in one hour. It had no stop condition, no human gate, and no memory of what it had already done. That mistake taught me the difference between an LLM chatbot and an agent workflow: a chatbot answers; a workflow decides, acts, observes, and decides again—repeatedly, until a condition is met.

I now build agent workflows as small, stateful machines rather than open-ended conversations. Here is the anatomy I use, a concrete example, and the trade-off I accept every time.

## The Anatomy of a Workflow I Trust

Every agent workflow I run has five fixed parts. Without all five, the system eventually drifts into an infinite loop or leaks data.

**1. Router (LLM with a narrow job)**
I use one model call strictly to classify intent and pick the next tool. Temperature stays at 0.1. Max output is capped at 400 tokens. The router never writes final copy; it only returns a JSON object like `{"tool": "search_company", "args": {"domain": "acme.com"}}`.

**2. Tool Registry**
Tools are plain functions with strict input schemas. I keep the registry small: web search, database read, email draft, calendar check, and a calculator. Each tool returns structured text, not HTML or raw JSON blobs, so the next model call can parse it without cleaning.

**3. Executor with Guardrails**
The executor runs the chosen tool and captures the output. I enforce three hard limits on every run:
- Maximum 8 reasoning steps per workflow instance.
- Maximum 30 seconds per tool call.
- Maximum 3 retry attempts with exponential backoff starting at 2 seconds.

If any limit is hit, the workflow halts and flags a human for review.

**4. Memory Layer**
Short-term memory lives in Redis as a sliding window of the last 6 turns. Long-term facts—customer preferences, past tickets, product specs—live in PostgreSQL with pgvector. Before the router runs, I inject the 3 most relevant long-term documents plus the short-term window into the system prompt.

**5. Human Gate**
Any tool that writes to the outside world—sending email, creating a calendar event, updating a CRM record—requires an approval step. The agent drafts the action, pauses, and waits for a human to click confirm.

## A Concrete Workflow: Lead Enrichment and Outreach

Here is a workflow I run weekly to qualify inbound leads.

**Step 1: Trigger**
A new lead submits a contact form. The webhook pushes the name, email, and company domain into the workflow state.

**Step 2: Company Research**
The router selects the web search tool. It searches for the domain and returns the company size, industry, and recent funding stage. I save these fields to the lead record.

**Step 3: Pricing Check**
If the company has a public pricing page, the agent fetches it and extracts the entry-level plan price. I compare that number against a threshold I set—currently $500/month—to decide whether to route the lead to sales or self-service.

**Step 4: Draft Message**
A second, larger model call writes a short email using the researched details. The prompt includes three examples of emails that previously got replies. The output is saved as a draft, not sent.

**Step 5: Approval**
The draft appears in my inbox with a single approve/reject button. If I approve, the email sender tool fires. If I reject, the agent rewrites once with a new prompt instruction, then asks again.

**Step 6: Log**
Regardless of outcome, the full trace—router decisions
