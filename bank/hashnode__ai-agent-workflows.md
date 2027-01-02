# AI agent workflows

# AI Agent Workflows That Survive Contact With Real Work

I stopped treating AI agents like smarter chatbots after one kept “helpfully” rewriting a refund policy and skipping the part where a human had to approve it. The model was fluent, the demo looked impressive, and the workflow was still unusable for actual operations. The fix was not a bigger prompt. It was a better workflow: clear roles, narrow tools, explicit state, checkpoints, and boring logging.

An AI agent workflow is a repeatable system where one or more models can plan, call tools, inspect results, and hand work to the next step until a defined outcome is reached. The useful version is not “the model decides everything.” It is “the model handles judgment inside a bounded process, and the process decides what is allowed to happen.”

That distinction matters because most agent failures are process failures wearing a model costume. If an agent cannot explain why it chose an action, cannot retry safely, cannot stop itself, and cannot leave an audit trail, it is a demo, not a workflow.

## Start With The Job, Not The Agent

Before choosing a framework, write the job as a plain sentence: “Given an inbound support email, classify it, retrieve the relevant policy, draft a response, and route billing disputes above a threshold to a human.” That sentence already contains the workflow: trigger, inputs, decisions, tools, limits, and handoff.

I use a simple intake sheet with seven fields:

- Trigger: what starts the run, such as a form submission, webhook, email, ticket, or scheduled batch.
- Inputs: the exact fields the agent receives.
- Allowed tools: search, database read, draft creation, ticket update, HTTP request, none of the above.
- Forbidden actions: issuing refunds, changing permissions, sending external email, deleting records.
- Decision points: where judgment is required and what options are legal.
- Stop conditions: success, confidence too low, missing data, policy conflict, tool failure.
- Human checkpoint: the exact moment a person approves, edits, or rejects.

If you cannot fill that in without hand-waving, do not add autonomy yet. Add a narrower deterministic step first.

A good first workflow is usually boring: invoice triage, lead qualification, internal knowledge retrieval, log summarization, changelog drafting, meeting action-item extraction, or first-pass content briefs. A bad first workflow is one where a mistake is expensive and irreversible: wire transfers, production deploys without review, legal commitments, medical advice, or access-control changes.

## The Core Pattern: Plan, Act, Observe, Verify

Most reliable agent workflows reduce to four moves.

Plan: the agent converts the task into a short list of steps. For a support ticket, that might be “classify intent, fetch account status, search policy, identify required data, draft response.”

Act: the agent calls one tool at a time. It searches the knowledge base, reads the CRM record, or calculates the refund eligibility window.

Observe: the tool returns structured output, not a wall of prose. A search tool should return titles, snippets, URLs, and confidence signals. A database tool should return typed fields.

Verify: a separate step checks whether the result is sufficient, consistent, and permitted before continuing.

The verify step is where reliability is won. I often use a second model call with a strict rubric: “Does the draft cite policy? Does it answer the customer’s actual question? Does it request missing information instead of inventing it? Is any forbidden action implied?” The verifier does not need to be brilliant. It needs to be consistent and skeptical.

For higher-risk paths, verification is not a model at all. It is code: schema validation, allowlist checks, amount thresholds, required citations, regex for account numbers, and policy gates. Use models for ambiguity, code for invariants
