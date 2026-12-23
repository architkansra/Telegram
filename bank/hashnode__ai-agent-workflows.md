# AI agent workflows

# How I Build AI Agent Workflows That Survive Production

I have shipped roughly a dozen AI agent workflows for clients over the past couple of years, and three of them still run daily without me touching them. The other nine taught me everything I know. The difference between the survivors and the failures was never the model. It was the plumbing.

An agent workflow is not a chatbot with extra steps. It is a small system where a language model makes decisions, calls tools, and hands off to other models or humans, with state preserved between steps. When people say their agent "works in demo but breaks in production," what they usually mean is that they skipped the boring parts: boundaries, retries, and observability.

Here is the architecture I default to now.

## The four-layer stack

1. **Planner.** One model call decides what to do next. I keep this cheap and fast. For most workflows, a small model with a tight system prompt outperforms a large model given room to ramble.
2. **Executor.** A deterministic runner invokes the chosen tool. The model never calls APIs directly. It emits a structured intent; my code executes it. This is the single most important rule.
3. **Critic.** A second model call checks the executor's output before it is committed. This adds latency but cuts failure rates dramatically.
4. **Memory.** A thin store of recent decisions and tool results, trimmed to the last few turns. I do not dump full conversation history into context.

## The concrete example: support ticket triage

A client had a shared inbox receiving about 180 tickets per day. I built a triage agent with this loop:

- Pull the 20 newest tickets every 15 minutes.
- For each ticket, classify into one of six categories and assign a priority 1–4.
- Draft a reply for priorities 3 and 4 using a template.
- Route priority 1 and 2 to a human queue with a one-line summary.
- Log everything to a database with the model's reasoning attached.

Numbers that matter: median end-to-end time per ticket is 4.2 seconds. Human review time dropped from roughly 90 seconds per ticket to about 20 seconds, because reviewers only read the summary and approve or edit the draft. Cost is around $0.003 per ticket at current pricing.

## The tooling I actually use

- **Orchestration:** n8n for visual flows I need clients to understand; a plain Python runner for anything with branching logic heavier than three levels.
- **Models:** I default to a mid-tier model for planning and a smaller, cheaper model for classification. I only escalate to the largest model when the critic flags low confidence.
- **Validation:** Pydantic schemas on every model output. If parsing fails, the step retries once with the error message appended. If it fails again, the ticket routes to humans.
- **Observability:** Every run writes a JSON trace with inputs, model outputs, tool calls, and latency. I review a sample of traces weekly. This is what turns "the agent is acting weird" into a fixable bug.

## Guardrails that earn their keep

- **Hard caps.** Maximum five tool calls per ticket. Maximum 30 seconds per run. Anything exceeding either routes to a human queue.
- **Allow-listed tools.** The agent can only call tools I have explicitly registered. No open-ended code execution.
- **Confidence thresholds.** Below 0.7, the output goes to review. This single rule prevented more incidents than any other change.
- **Idempotency.** Every tool call is keyed so a retry does not double-charge, double-send, or double-insert.

## The honest trade-off

The critic layer doubles my latency and adds about 40% to cost. For a workflow where a wrong answer costs a refund or a lost customer, that is a bargain. For a workflow where a wrong answer costs nothing, I drop the critic and accept a higher error rate. I learned this the hard way: I once ran a critic on a low-stakes summarization job for six weeks before realizing I was paying for safety I did not need. Match the architecture to the cost of being wrong, not to your anxiety about being wrong.

## The thing nobody tells you

The hardest part is not building the agent. It is deciding what "done" means. Define the success metric before you write a line of code. For the triage client, success was "human review time under 30 seconds per ticket with under 3% misclassification." Everything else was decoration. With that number written down, every design choice became obvious, and every scope creep request became a conversation about the metric instead of a debate about features.
