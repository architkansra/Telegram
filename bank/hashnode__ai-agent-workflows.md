# AI agent workflows

# How I Build AI Agent Workflows That Run Unattended

I run agent workflows as unattended background jobs. The first one I deployed cost me $140 in API fees because I forgot to cap recursion depth. Since then, I treat every agent as a state machine with hard limits, not a chatbot with a long prompt.

Here is the structure I use, the tools I rely on, and the trade-off I accept.

## The core loop I follow

I break every workflow into five discrete stages. Each stage is its own function with a strict input and output contract.

1. **Intent parser.** Receives the raw trigger (an email, a webhook payload, or a CSV row) and classifies it into one of four categories: research, extraction, synthesis, or action. If confidence is below 0.85, it routes to a human queue instead of continuing.

2. **Planner.** Takes the classified intent and emits a JSON list of atomic steps. Example: `["fetch_customer_record", "compare_against_policy", "draft_response", "send_email"]`. I store this plan in a database table before execution so I can resume from a specific step if something fails.

3. **Executor.** Runs each atomic step in order. Each step calls a tool through a strict schema. I limit the executor to five tool-calling turns per step. If it needs a sixth turn, it halts and logs an exception.

4. **Critic.** Reviews the executor's output against a rubric. For a draft email, the rubric checks for hallucinated customer names, missing unsubscribe links, and tone. If the critic rejects the output, the workflow loops back to the executor with the critique attached. Maximum two loops per step.

5. **Memory writer.** Writes the final result, token usage, and latency to a Postgres table keyed by a run ID. This becomes the context for future runs involving the same customer or project.

## Tools and numbers I actually use

- **Language:** Python. I keep the agent logic in plain functions and only import orchestration libraries for state management.
- **Orchestration:** LangGraph for the control flow graph, because it lets me define conditional edges (if critic rejects, go back to executor) without writing spaghetti if/else blocks.
- **LLM providers:** Anthropic for extraction and criticism (I use temperature 0.2), OpenAI for drafting and synthesis (temperature 0.7). I never mix providers inside a single step.
- **State store:** Postgres with JSONB columns for run state and Redis for short-lived locks that prevent duplicate runs of the same trigger.
- **Timeouts:** 30 seconds per LLM call, 3 retry attempts with exponential backoff, and a hard ceiling of 120 seconds for the entire workflow. Anything longer gets killed and queued for manual review.
- **Observability:** I log every tool call, every LLM response, and every state transition to a structured log. I review a sample of traces weekly to find where the critic is too strict or too lenient.

## A concrete example: customer refund requests

A refund request arrives through a webhook.

- The intent parser classifies it as "action" with 0.92 confidence.
- The planner emits three steps: verify purchase, check refund window, generate response.
- The executor fetches the order from the internal API, compares the purchase date against today's date minus 30 days, and drafts an email.
- The critic flags that the draft references a "manager approval" step that does not exist in the policy document.
- The executor rewrites the email without the false claim.
- The memory writer saves the final email, the order ID, and the total token count (about 1,400 tokens across all calls).
