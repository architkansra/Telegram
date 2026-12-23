# AI agent workflows

# Building AI Agent Workflows That Actually Ship: A Practitioner's Notes

I have shipped six agent-based workflows in production over the past two years, and only two of them are still running unchanged. The other four taught me more. This piece is the distilled version of those lessons: what made the survivors work, where I wasted weeks, and the trade-offs I would make again.

## What I Mean by "Agent Workflow"

I am not talking about a chatbot with a system prompt. An agent workflow is a loop: observe input, decide an action, execute a tool, evaluate the result, repeat until a stop condition. The decision step is where everything either holds together or falls apart. If your model is just formatting text, you have a pipeline, not an agent. The distinction matters because agents fail differently than pipelines, and debugging them requires different habits.

## The Architecture That Survived

The two workflows still running share a shape I now default to:

- A router step that classifies the incoming task into one of four buckets: extract, generate, transform, or escalate.
- A bounded tool set of five to eight tools, never more. Each tool has a single responsibility and a strict input schema.
- A shared scratchpad (a plain JSON object, not a vector store) that carries state between steps.
- A hard cap of twelve loop iterations. When hit, the workflow stops and hands off to a human queue.
- A final validator pass that checks the output against a schema before anything leaves the system.

That is it. No autonomous planning layer. No multi-agent negotiation. Those additions sound impressive in demos and quietly produce nondeterministic failures in production.

## Tooling Choices

I have used LangChain, LangGraph, CrewAI, and AutoGen in real projects. My current default is LangGraph for anything stateful, plain function calls for anything simple. LangGraph's explicit graph model forces you to name every node and edge, which sounds like overhead until you are debugging a four-hour-old run at midnight and can read the trace like a flowchart.

CrewAI is genuinely pleasant for prototypes. I built a content research agent in an afternoon with it. But I moved that workflow to LangGraph within two weeks because the implicit role handoffs made retry logic painful. Roles that "decide" to delegate are hard to test deterministically.

AutoGen earned its place for one specific case: two agents arguing through a structured critique loop (draft, critique, revise). That pattern worked well for a code review workflow where the critic had a different model and a different prompt. I have not found a second use case for it.

## The Prompt That Does the Heavy Lifting

The single biggest improvement across all six projects came from one change in the agent prompt. Instead of asking the model to "think step by step," I give it a fixed decision rubric:

```
Given the current scratchpad and the user goal:
1. Is the goal already satisfiable from scratchpad? If yes, output FINAL.
2. Is there a tool whose output would reduce uncertainty? If yes, call it.
3. Are you uncertain which tool applies? Output ESCALATE with a one-line reason.
Do not invent tools. Do not call a tool whose result you already have.
```

This sounds obvious. It is not. Before this, models would re-call tools with identical arguments, hallucinate tool names, and emit partial answers with no flag. The rubric cut redundant tool calls by roughly sixty percent in my measurements and made the failure modes legible.

## Concrete Example: The Invoice Extraction Agent

The simplest workflow that earns its keep in my stack is an invoice extraction agent. It receives a PDF, pulls structured fields, validates against a vendor master list, and routes exceptions.

Steps:
1. Router classifies input as "extract."
2. Tool `pdf_to_text` runs OCR and returns raw text plus layout hints.
3. Agent extracts vendor name, invoice number, date, line items, totals into a JSON schema.
4. Tool `vendor_lookup` checks the vendor name against the master list and returns a match score.
5. If match score is below 0.8, the agent calls `fuzzy_search` on the full vendor table.
6. Validator checks arithmetic: line items must sum to the stated total within a tolerance of 0.01.
7. If validation passes, output is written. Otherwise, escalate with the specific failing field.

This runs on roughly 400 invoices a day. Average latency is 4.2 seconds per invoice. Cost is about 0.003 USD per invoice using a mid-tier model for extraction and a cheaper model for classification. The error rate that reaches a human reviewer is under 1.5 percent, and most of those are genuinely ambiguous documents, not agent failures.

## The Honest Limitation

Here is the trade-off I cannot remove: agent workflows are terrible at tasks where the correct sequence depends on information you do not have until step four. You can paper over this with retry loops, but you are really just paying tokens to discover structure you could have encoded as rules. In my invoice workflow, I spent three weeks letting the agent "figure out" which validation order to apply. I replaced it with a deterministic validator in an afternoon, and accuracy went up. Agents belong at the fuzzy edges, extraction and classification. Rules belong in the middle. The moment I forget that, I start building something that demos beautifully and breaks at scale.

## A Closing Note

If you are starting today, build the smallest version that touches a real file and a real database. Skip the framework until you have felt the pain it solves. The frameworks are excellent at removing pain you have actually experienced and mediocre at removing pain you have only imagined.

One last thing: log every tool call with inputs and outputs, untruncated, from day one. The first time you need to replay a production run, you will understand why.
