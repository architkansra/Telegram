# AI agent workflows

# How I Structure AI Agent Workflows That Actually Ship

I spent four months building agent systems that looked brilliant in demos and collapsed the moment a real user typed something unexpected. The thing that finally fixed them was not a smarter model. It was a boring workflow shape.

## What I mean by "agent workflow"

An agent workflow is a sequence of steps where a model decides what happens next, instead of me hardcoding every branch. The keyword is *decides*. If I have a single prompt that returns an answer, that is a chatbot. If the model picks tools, retries, or hands off to another model, that is a workflow.

The trap is treating the model like a junior developer who will figure out the plan. Left alone, it will plan forever, hallucinate tool calls, or loop. The fix is to constrain the planning to a small, explicit graph.

## The shape I use: router plus specialists

After trying monolithic "do everything" agents, I settled on a router pattern. One cheap, fast model reads the user request and classifies it into one of four buckets: lookup, calculation, draft, or escalate. Then a specialist handles only that bucket. Each specialist has at most three tools and a strict output schema.

Numbers from my last project: the router runs on a small model (around 8B parameters) and costs roughly $0.0004 per request. The specialists run on a larger model and cost about $0.006 per request. Total per request: under one cent. Before the split, a single large model doing everything cost $0.024 per request and failed 31% of the time on tool selection. After the split, tool-selection failures dropped to 4%.

## The concrete example: a document Q&A agent

Here is the workflow I built for answering questions over uploaded PDFs.

1. **Ingestion.** Parse the PDF with a layout-aware parser (I use `unstructured` with `hi_res` strategy). Chunk at 512 tokens with 50-token overlap. Embed with a 1536-dim model. Store in a vector database with metadata: page number, section heading, document ID.

2. **Router.** The small model reads the question and returns one of: `fact_lookup`, `summary`, `comparison`, `unanswerable`. If `unanswerable`, return a canned "I cannot find this" message immediately. No tool call. This single branch cut hallucinated answers by about 60%.

3. **Specialist retrieval.** For `fact_lookup`, retrieve top-8 chunks by cosine similarity, rerank with a cross-encoder, keep top-3. For `summary`, retrieve top-20 and map-reduce summarize. For `comparison`, retrieve top-5 per document mentioned.

4. **Answer generation.** The large model gets the question plus retrieved chunks plus a system prompt that says: answer only from the provided context, cite chunk IDs in brackets, say "not found" if absent. I force JSON output with fields `answer` and `citations`.

5. **Validation gate.** A tiny deterministic check: does every cited chunk ID exist in the retrieved set? If not, retry once with a stricter prompt. If still bad, return "low confidence" to the user. This gate catches about 1 in 12 answers.

## Tools I actually use

- **LangGraph** for the state machine. I define nodes as Python functions and edges as conditional logic. It gives me replay and checkpointing, which matters when a tool call fails halfway through.
- **Pydantic** for every model output. If the model returns malformed JSON, Pydantic rejects it and I retry with the error message appended. I never parse free text by string splitting anymore.
- **A local SQLite table** for state between steps. Redis is overkill for a single-user workflow and adds a dependency I have to operate.

## The one honest limitation

The router pattern assumes the classification buckets are stable. In my document Q&A project they were. But when I tried the same shape for a customer-support agent, the buckets kept shifting. "Refund request" sometimes meant "I want money back" and sometimes meant "why was I charged." The router accuracy sat at 78% and the whole system felt unreliable. I ended up adding a human-in-the-loop confirmation for any action that spends money or deletes data. That is not a workflow optimization; it is an admission that some decisions should not be automated. If your domain has high-stakes ambiguity, budget for a human gate from day one instead of retrofitting it after the first embarrassing failure.

## What I would do differently starting over

I would write the output schemas before writing any prompts. Schemas force clarity about what the workflow actually produces. I would also log every router decision to a file from day one, because debugging a misclassified request is impossible if you cannot see what the router saw.

The biggest lesson: constrain the model's freedom at the boundaries, let it be creative in the middle. That is the whole trick.
