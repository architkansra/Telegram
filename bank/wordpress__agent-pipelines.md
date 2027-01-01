# Agent pipelines

# Building Agent Pipelines That Actually Run Unattended

I stopped trusting single-agent chatbots after I watched one invent a citation in a client report. It sounded confident, cited a page number that did not exist, and nearly went out under my name. That is when I stopped treating language models as oracles and started treating them as stages in a pipeline.

An agent pipeline is a sequence of small, specialized agents where the output of one becomes the input of the next, with validation gates between stages. Instead of asking one model to research, write, and fact-check an article in a single pass, you split the work. One agent gathers sources. Another drafts. A third checks claims against those sources. A fourth formats the final output. If any stage fails its gate, the item routes to a human queue instead of publishing.

Here is how I build them, the stack I use, and where they break.

## The stack I rely on

I write these pipelines in Python. My standard stack is:

- **LangGraph** for orchestration and state management between nodes
- **Pydantic** for strict input/output schemas on every agent
- **Redis** for short-term state so a failed run can resume from the last good node
- **OpenAI GPT-4o** for reasoning-heavy nodes and **Anthropic Claude** for long-context reading
- **Python 3.11** as the runtime

Every agent receives a validated object and returns a validated object. If the schema does not match, the pipeline halts before the next model call.

## A concrete example: document intake pipeline

I run a pipeline that processes vendor invoices. It has four stages:

1. **Extractor agent** – Reads a PDF and returns vendor name, invoice number, total amount, and due date as a Pydantic model.
2. **Validator agent** – Checks the extracted total against line-item sums. Rejects if the variance exceeds 2 percent.
3. **Router agent** – If confidence is below 0.85, flags the document for human review. Otherwise, passes it forward.
4. **Writer agent** – Formats the validated data into the accounting system’s import template.

On a batch of 100 invoices, the pipeline completes in about 45 minutes. The extractor hits 92 percent first-pass accuracy. The validator catches the rest. Roughly 6 percent of documents escalate to a human queue. Cost per document runs about $0.14 in model tokens.

## Steps to build your first pipeline

**Step 1: Define the contract.** Before writing any agent logic, define the Pydantic schema for what enters and leaves each stage. If you cannot describe the output in strict types, the agent is too vague to trust.

**Step 2: Build one agent and test it in isolation.** Run the extractor against 50 sample inputs. Measure accuracy. Do not add a second agent until the first one is predictable.

**Step 3: Add a validator.** This agent does not create new content. It checks the previous agent’s output against business rules—math, format, allowed values, confidence thresholds.

**Step 4: Wire the state layer.** Save the pipeline state after every node. If the writer agent times out, you should be able to resume from validation instead of re-extracting and re-validating.

**Step 5: Add the human gate.** Route low-confidence outputs to a review queue. The pipeline should fail closed, not open.

## One honest limitation

Debugging a multi-agent pipeline is harder than debugging a single prompt. When the final output is wrong, the error could live in the extractor, the validator, or the router. Tracing which agent introduced a hallucination requires structured logging at every node, and even then, fixing one stage can regress another
