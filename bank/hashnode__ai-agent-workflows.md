# AI agent workflows

# How I Built a Reliable AI Agent Workflow That Actually Ships Work

The first agent I shipped emailed a client a pricing sheet that didn't exist. It hallucinated a SKU, filled in a discount column, and sent it at 2 AM. I woke up to an apology email I had to write by hand. That failure cost me a weekend and taught me more about agent design than any tutorial.

Since then I have built agent workflows for four small businesses. The pattern that survived is boring on purpose. This post is that pattern, with the numbers and the mistakes included.

## What I mean by an agent workflow

An agent is not a chatbot with a longer prompt. In my usage it is a small program that can call tools, observe results, and decide the next action. A workflow is the harness around it: memory, retries, human approval gates, logging, and a kill switch. Most of the value lives in the harness, not in the model.

## The four stages I standardized

Every workflow I ship now has the same four stages. Skipping any one of them is what produced my 2 AM disaster.

**1. Plan.** The model receives the task and returns a structured plan: a list of tool calls with arguments, plus a confidence score. I use a strict JSON schema validated with Pydantic. If validation fails, I retry once with the error appended. After two failures I route to a human.

**2. Act.** A separate executor runs the planned tool calls. The model never touches APIs directly. The executor checks allow-lists: an agent that can read invoices cannot write refunds. Tool results are truncated to 2,000 tokens before being fed back.

**3. Verify.** A second model call checks the output against a rubric I wrote for that task. Did it include all required fields? Does the total match the sum of line items? Is the recipient on the approved list? Failures here loop back to Plan with the rubric's reason attached.

**4. Deliver.** Only after verification does anything leave the system. Delivery is idempotent: a UUID key prevents duplicate sends if a retry fires.

## The concrete stack

For a typical client, invoice reconciliation, my stack is:

- **Orchestration:** n8n for the outer flow, because non-engineers can read it and fix it at 9 PM.
- **Planning model:** GPT-4o-mini at temperature 0.1. Cheap, fast, good enough for structured plans. About $0.0004 per plan.
- **Drafting model:** Claude Sonnet for the final email text. About $0.012 per draft.
- **State:** Postgres with a `runs` table storing plan, tool results, verification result, and final output. Every run is replayable.
- **Queue:** Redis with a dead-letter queue. Failed runs land there instead of silently disappearing.
- **Observability:** OpenTelemetry traces sent to a Grafana dashboard. I log token counts, latency, and which rubric check failed.

A full run costs roughly $0.018 and takes 9 to 14 seconds. Success rate on the invoice task is 94 percent after three months of tuning. The remaining 6 percent routes to a human inbox with the partial work attached.

## The honest limitation

The limitation is prompt drift. The rubric in Verify is itself a prompt, and prompts decay. When a client changes their invoice format or adds a new vendor, the verification rules silently stop matching. I have caught this only because I review the dead-letter queue every Friday. There is no automatic alert for "the model got worse at this task." Anyone selling you fully autonomous agents is selling you a monitoring problem you have not seen yet.

## If you want to start

Pick one task with a clear right answer and a clear wrong answer. Write the rubric before you write the prompt. Add the human approval gate on day one, not after the first incident. Budget two hours a week to read the dead-letter queue. That habit, more than any framework choice, is what keeps the workflow honest.
