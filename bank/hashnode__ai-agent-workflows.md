# AI agent workflows

# Building AI Agent Workflows That Run Without Supervision

The first agent I built ran for forty minutes and burned through twenty dollars in API credits before I manually killed the process. It was supposed to summarize three research papers and email me the key findings. Instead, it kept re-reading the same PDF, hallucinating citation numbers, and spawning new sub-tasks with no exit condition. I learned that an agent without a rigid workflow is just an expensive loop.

Over the years I have moved away from treating agents as autonomous geniuses and started treating them as state machines with language models as the decision nodes. Here is the pattern I use, the tools I wire together, and the one trade-off I accept every time.

## What I mean by an agent workflow

A single prompt is a request. A workflow is a sequence of bounded requests where each step can read the output of the previous step, decide whether to continue, and write to shared memory. I build workflows, not free-roaming agents, because workflows have start conditions, end conditions, and failure modes I can test.

My standard pattern has four nodes:

1. **Classifier** — Reads the input and assigns it a category. Temperature set to 0. Max 200 tokens.
2. **Planner** — Breaks the category into a numbered list of tool calls. Max 5 steps.
3. **Executor** — Runs the tools one at a time. Each tool has a 30-second timeout and a maximum of 2 retries.
4. **Validator** — Checks the final result against a hard rule set. If it fails, the workflow routes back to the planner with the error message appended.

If the validator passes, the workflow writes to a database or sends an email. If it fails after three total loops, it escalates to a human inbox.

## A concrete example: invoice triage

I run this workflow to process incoming vendor invoices. It replaces a manual copy-paste job that used to take about fifteen minutes per document.

**Step 1: Ingest.** A PDF lands in a cloud storage bucket. A trigger extracts the raw text using a PDF parser and drops it into a Redis key with a 24-hour TTL.

**Step 2: Classify.** The classifier reads the first 2,000 characters and outputs one of: `utility`, `software`, `contractor`, or `unclear`.

**Step 3: Extract.** Based on the class, the planner selects a specific extraction prompt. For `software` invoices, it asks for vendor name, license count, renewal date, and total amount. For `contractor` invoices, it asks for hours worked, rate, and project code.

**Step 4: Match.** The executor queries an internal PostgreSQL table of approved vendors and open purchase orders. If the vendor is not in the table, it flags the record for manual review instead of guessing.

**Step 5: Draft.** If the match succeeds, the executor drafts an email to the accounts payable mailbox with the extracted fields pre-filled. The validator checks that the total amount matches the purchase order within a 2 percent tolerance. If it does not, the workflow pauses and sends a Slack notification to the finance lead.

The whole thing usually completes in under 90 seconds and costs roughly eight to twelve cents in API tokens per invoice.

## The stack I actually use

I do not chase the newest framework. I use tools with observable state and retry logic.

- **Orchestration:** LangGraph or CrewAI when I need Python control; n8n when I want a visual trigger from email or webhooks.
- **Models:** One small, cheap model for classification (temperature 0), one larger model for extraction and drafting (temperature 0.3).
- **Memory:** Redis for short-term workflow state; a
