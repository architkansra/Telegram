# Agent pipelines

# Agent Pipelines: How I Build Reliable Multi-Step AI Workflows That Survive Contact With Reality

I got into agent pipelines after watching a single “do everything” agent collapse under a simple support-ticket job: classify the issue, look up the account, draft a reply, and flag refunds. The model could handle each step in isolation, but put in one prompt with no structure, it skipped the account lookup, invented a policy detail, and wrote a confident answer that was wrong in three places. Splitting the work into a pipeline fixed most of that. Not all of it, but most.

An agent pipeline is a controlled sequence of steps where one or more AI agents reason, call tools, pass structured outputs to the next stage, and stop at defined boundaries. It is not “a chatbot with a fancy prompt.” It is closer to an assembly line with judgment stations: each station has a job, inputs, outputs, permissions, and a way to fail safely.

This article is the setup I use when the task is too messy for a script but too important to leave to one unconstrained agent.

## When an agent pipeline is the right tool

Use an agent pipeline when the work has three properties:

1. **Judgment is required**, but not everywhere.  
   Example: deciding whether a customer email sounds like billing, technical support, or cancellation risk. A script can route by keywords until it cannot.

2. **Tools are required**.  
   The agent needs to query a CRM, search docs, run a calculation, open a ticket, or check inventory.

3. **The output must be inspectable**.  
   You need logs, intermediate artifacts, and the ability to say why step 3 chose what it chose.

Do not use an agent pipeline when the rules are fixed and cheap to encode. If the job is “if invoice amount is over 500, route to finance,” write the rule. Agents add latency, cost, and variability. They are useful where ambiguity lives, not where arithmetic lives.

A good rule of thumb from my own builds: if I can write the decision table in under an hour and it will not change often, I use deterministic code. If the decision table would be 40 pages of exceptions, I let an agent propose and code or policy dispose.

## The anatomy of a reliable pipeline

A production-grade agent pipeline usually has seven parts.

### 1. Intake and normalization

Raw input arrives messy: emails, PDFs, chat transcripts, webhook payloads, CSV rows. The first stage normalizes it into a predictable envelope:

```json
{
  "request_id": "req_8f3a",
  "source": "support_email",
  "customer_id": "cust_1042",
  "raw_text": "...",
  "attachments": [],
  "constraints": {"language": "en", "max_reply_words": 180}
}
```

I keep the raw input immutable. Every later stage reads from it, but no stage overwrites it. That single decision saves hours when someone asks why the agent said what it said.

### 2. Classification and routing

A lightweight classifier decides the path. This can be a small model, a rules-plus-model hybrid, or a frontier model with a strict schema. The output should be boring:

```json
{
  "intent": "refund_request",
  "confidence": 0.86,
  "needs_account_lookup": true,
  "risk_flags": ["billing", "possible_churn"]
}
```

If confidence is below a threshold, say 0.70, route to a human or a safe default. Do not let a low-confidence classification waltz into an action stage.

### 3. Retrieval and tool access

This is where the agent earns its keep. It can search a knowledge base, query order history, check entitlement status, or fetch policy documents. The key is permission design.

Give each stage only the tools it needs. A drafting agent does not
