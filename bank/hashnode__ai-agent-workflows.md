# AI agent workflows

# How I Build AI Agent Workflows That Don't Fall Apart at Step Three

I have built around thirty agent workflows in the last two years, for myself and for clients. Most of them broke. The ones that survived all share a handful of patterns I wish someone had told me before I started.

Here is what actually works.

## Start with a state machine, not a chat loop

The first agent I built was a "just keep talking until it's done" loop. It worked on the happy path and panicked on everything else. The fix was to stop treating the agent as a conversation and treat it as a state machine with named states, allowed transitions, and explicit terminal conditions.

A simple support-triage agent I shipped looks like this:

```
states:
  - classify_intent
  - fetch_account
  - decide_action
  - draft_reply
  - verify_reply
  - send_or_escalate

transitions:
  classify_intent -> fetch_account: always
  fetch_account -> decide_action: if account_found
  fetch_account -> escalate: if not account_found
  decide_action -> draft_reply: if action in [reply, refund, escalate]
  draft_reply -> verify_reply: always
  verify_reply -> send_or_escalate: if checks_passed
  verify_reply -> draft_reply: if checks_failed and attempts < 2
```

That `attempts < 2` line is the single most important thing in the file. Without a bounded retry, an agent will happily loop on its own output forever, burning tokens and producing nothing. I cap retries at two everywhere. Past that, escalate to a human.

## Tool descriptions matter more than the prompt

I used to spend hours polishing the system prompt and five minutes writing tool descriptions. That ratio was backwards. The model spends far more of its reasoning budget deciding *which tool to call* than deciding *what to say*. A vague tool description produces vague calls.

Bad:

```
def search_orders(customer_id, query):
    """Search orders."""
```

Good:

```
def search_orders(customer_id: str, query: str):
    """Search a customer's order history. Use this when you need
    to find a specific order by product name, date range, or status.
    Do NOT use for refund eligibility checks (use check_refund_policy).
    Returns list of {order_id, status, items, total, created_at}.
    customer_id must be the internal UUID, not the email address."""
```

The "do NOT use" sentence is not optional. Models will reach for a familiar tool even when a better one exists. Explicit negative guidance cuts misfires by roughly half in my experience.

## Memory: three tiers, and only one should be long

I store agent memory in three tiers:

1. **Working memory** — the current state object. Small, structured, overwritten every step. This is what the model actually sees as "context."
2. **Session memory** — a running transcript of tool calls and results for the current run. Appended, never summarized mid-run. I keep the last 20 tool results raw.
3. **Long-term memory** — a vector store of past resolutions, queried by intent. Only consulted at the start of a run, never injected blindly.

The mistake I made early was stuffing long-term memory into every prompt. Retrieval quality dropped because the model couldn't tell signal from noise. Now I fetch at most three past resolutions and require a similarity score above 0.82 before including them. If nothing clears the bar, the agent proceeds with no long-term context, which is fine.

## Always run a verification step that is not the same model

This is the trade-off I accept: every agent run is roughly 40% more expensive because I run a separate verification pass. The verifier is a different model (I use a smaller, cheaper one) given only the draft output and the original task, with a prompt like: "Does this output satisfy the task? Answer only YES or NO. If NO, state the single most important problem."

The key is *different model*. When I used the same model to verify itself, it agreed with itself about 94% of the time, including when it was wrong. A different model catches a different failure distribution. My false-positive rate on "task complete" dropped from roughly 18% to about 4% after I added this.

## Idempotency on every side effect

Any tool that mutates state — send email, issue refund, update record — must be idempotent. I pass a `run_id` into every mutating call and store it in a `processed_runs` table. If the agent retries (and it will), the second call returns the cached result instead of doing the thing twice.

I learned this the hard way when a flaky API caused a refund agent to double-issue three refunds in one afternoon. The fix took twenty minutes. The customer conversations took two hours.

## What I don't do

I don't use "autonomous" agents for anything with money or reputation attached. Agents are great at *drafting* and *triaging*; they are unreliable at *deciding*. Every workflow I run in production has a human gate at the final step for anything irreversible. The agent prepares the action, a person approves it. That is not a limitation I plan to remove.

## The checklist I actually use

Before shipping a new agent, I verify:

- State machine has named states and bounded retries
- Every tool description includes at least one "do not use" sentence
- Mutating tools are idempotent and keyed on run_id
- Verification uses a different model than generation
- Long-term memory is gated on similarity score
- There is a human gate before any irreversible action

If any of those six is missing, the workflow is not ready. I have shipped workflows missing items on this list. They all broke eventually. The ones with all six have run for months without a single incident requiring a code change.

That is the whole thing. None of it is clever. It is just discipline applied consistently.
