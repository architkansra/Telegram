# AI agent workflows

# Building Reliable AI Agent Workflows

I spent six weeks debugging an agent that kept rewriting its own instructions until it crashed. The fix was not a smarter model. It was a stricter workflow.

An AI agent workflow is a loop where a model chooses a tool, runs it, reads the output, and decides what to do next. Without guardrails, that loop can run forever. I learned this by watching an agent burn through $80 in API calls in one afternoon because it never recognized that the task was finished.

Here is the system I use now, and the exact boundaries I set around it.

## The stack I run

- **Language:** Python
- **Orchestration:** LangGraph for state management and conditional edges
- **Memory:** PostgreSQL with pgvector for conversation history
- **Queue:** Redis for job scheduling and retry tracking
- **Models:** A large reasoning model for planning, a smaller model for classification and extraction
- **Notifications:** Slack webhook for alerts and manual overrides

I keep the stack boring so the only unpredictable part is the model output.

## A concrete workflow: inbound lead research

This is the workflow I run for qualifying new business inquiries.

**Step 1: Trigger and intake**
A webhook receives an email. A classifier model reads the subject and body and labels it as `sales`, `support`, or `spam`. If the label is `spam`, the workflow ends. This costs less than one cent per message.

**Step 2: Entity extraction**
An extraction model pulls the company name, domain, and contact name from the email. I validate the domain with a DNS check. If the domain does not resolve, the workflow pauses and flags the record for manual review.

**Step 3: Research**
A research agent uses a search API to find the company homepage and LinkedIn page. It scrapes the homepage and summarizes the value proposition in under 200 words. I set a 30-second timeout per scrape. If the site does not respond, the agent moves on without that data rather than hanging.

**Step 4: Scoring**
A scoring model rates the lead from 1 to 10 based on four rules I hard-coded: industry match, company size, presence of a decision-maker title, and whether the email contains a specific pain point. Each rule is weighted. The model must output a JSON object with a score and a one-sentence justification.

**Step 5: Routing**
- Score 8 to 10: Slack notification to the sales channel with the full summary.
- Score 5 to 7: Draft email saved to a review folder. No automatic send.
- Score 1 to 4: Auto-reply with a calendar link. No human involvement.

**Step 6: Logging**
Every step writes to PostgreSQL: input, output, model used, token count, and latency. I review this table weekly to find where agents hallucinate or repeat themselves.

## Guardrails that prevent runaway costs

I enforce three hard limits on every agent run:

1. **Maximum iterations:** 10 steps per workflow. If the agent does not reach a terminal state, it stops and returns an incomplete status.
2. **Tool timeout:** 60 seconds for any external API call. Longer calls fail fast and trigger a retry.
3. **Budget alert:** A daily spending cap per workflow. When the cap is hit, new runs are queued for manual approval instead of executing automatically.

I also use a smaller, cheaper model for classification and extraction, reserving the larger model for the final scoring and summary. This cut my per-run cost by roughly 60 percent compared to sending every step through the most expensive model.

## Error handling

Agents fail in ways traditional code does not. A tool might return valid JSON but factually wrong
