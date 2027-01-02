# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship

I have shipped eleven agent workflows into production over the last two years. Seven of them were quietly retired within a month. The failures were almost never about model quality. They were about workflow shape: agents that could plan but not act, agents that acted without checking, and agents that looped until the bill arrived.

This is the architecture I settled on after burning through those seven. It is not clever. It is deliberately boring, and that is why it holds up.

## The Three Roles I Always Separate

Every workflow I build has three distinct roles, implemented as separate prompts with separate tool sets:

1. **Planner** — reads the user request and the available tools, then emits a numbered plan as JSON. It is not allowed to call any tool. Its only output is a plan.
2. **Executor** — receives one step from the plan at a time, calls the tools needed for that step, and returns a structured result. It cannot rewrite the plan.
3. **Critic** — reviews the accumulated results against the original request. It either marks the task complete or returns a revised plan to the Planner.

The reason this matters: a single agent doing all three tends to skip verification. Splitting them forces an explicit checkpoint between "deciding what to do" and "doing it." In my own testing, this alone cut failed runs by more than half.

## Tool Design: Fewer, Broader, Stricter

I used to give agents twenty narrow tools. That produced constant tool-selection errors. I now give four to six tools, each with a clear verb-noun name and a strict JSON schema.

Example tool set for a support triage workflow:

- `fetch_ticket(ticket_id)` — returns subject, body, customer tier, prior threads
- `classify_issue(ticket, categories)` — returns category and severity
- `draft_reply(ticket, policy_snippet)` — returns a draft, never sends
- `escalate(ticket_id, team, reason)` — creates an escalation record

Two rules I never break:

- **Every tool returns a small, fixed schema.** No free-text blobs. If I need prose, I put it in a named field like `summary`, capped at 300 characters.
- **No tool has side effects the agent cannot undo.** Sending email, charging cards, deleting records — these require a human approval gate.

## The Human Approval Gate

I insert a gate between the Executor and any irreversible action. The agent produces a "proposed action" object with three fields: `action`, `target`, `reasoning`. That object is shown to a human. The human clicks approve or reject, or edits the target.

For high-volume workflows, I do not approve every item. I approve the first twenty, sample ten percent thereafter, and route edge cases (low confidence, high value, sensitive category) to a manual queue. This keeps throughput high without surrendering control.

## Memory: Two Stores, Not One

I keep two separate stores:

- **Working memory** — the plan, step results, and current state. Stored in Redis with a 30-minute TTL. Discarded after the run completes.
- **Long-term memory** — customer facts, prior decisions, policy versions. Stored in a vector database with metadata filters. Queried only when the Planner explicitly requests context.

Mixing these was a mistake I made early. The agent would pull stale context into a live task and produce answers that referenced last week's ticket. Separating them by retrieval path, not just by table, fixed that.

## Observability: Log the Plan, Not Just the Output

I log four things per run:

1. The original request
2. Every plan version the Planner emitted
3. Every tool call with inputs and outputs
4. The Critic's verdict and reasoning

I store these as structured rows, not as prose. When a run fails, I can replay it step by step against the same inputs. This has saved more debugging time than any other practice. I use Langfuse for tracing, but any tool that captures spans with metadata works.

## Cost Control: Hard Caps Per Run

Agents loop. I set three hard caps:

- **Step cap:** 8 tool calls per run. If exceeded, the run stops and is marked `needs_human`.
- **Token cap:** 25,000 tokens per run across all three roles.
- **Cost cap:** $0.50 per run. When any cap trips, the workflow halts and the partial result is saved with a `halted` status.

These caps feel aggressive. They are. Without them, a single confusing ticket can consume $15 in retries. With them, the worst case is bounded and predictable.

## A Concrete Example: Support Triage

Here is the flow for one real workflow, handling incoming support tickets:

1. Trigger: new ticket arrives via webhook.
2. Planner reads the ticket and emits a plan: classify, fetch customer tier, fetch similar resolved tickets, draft reply.
3. Executor runs `classify_issue`. If severity is `critical`, the plan is discarded and the ticket is escalated immediately.
4. Executor fetches customer tier and similar tickets in parallel.
5. Executor calls `draft_reply` with the policy snippet matching the category.
6. Critic reviews the draft. If it references a feature the customer does not have, it returns a revised plan with a correction step.
7. If approved by the Critic, the draft enters the human approval queue.
8. On approval, a human sends the reply.

Average runtime: 9 seconds. Average cost: $0.11 per ticket. Escalation rate: 14 percent.

## The Honest Limitation

Here is the trade-off I cannot engineer away: the Critic is only as good as its criteria
