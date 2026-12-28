# AI agent workflows

# Building Reliable AI Agent Workflows

I built my first autonomous agent workflow because I was tired of copying data between dashboards. The setup was simple on paper: a language model, a few tools, and a loop. In practice, it spent forty-five minutes spinning in circles before I added guardrails. After running these systems for internal tools, I have settled on a repeatable pattern that balances flexibility with control.

## What an agent workflow is

An agent workflow is not just a prompt chain. It is a system where a language model decides which tools to call, interprets the results, and decides whether to continue or stop. I separate this from static pipelines by one rule: the model can change the execution path based on output it has not seen before.

## My standard architecture

I use three roles in every workflow:

1. **Planner** – breaks the goal into discrete steps and assigns tools to each step.
2. **Executor** – calls the tools and returns raw output without interpreting it.
3. **Verifier** – checks the output against constraints before accepting it as complete.

The loop runs until the verifier returns a pass signal or a step limit is reached.

### Tools I use

- **Language**: Python 3.11+
- **Model API**: OpenAI or Anthropic, accessed through their official SDKs
- **Orchestration**: LangChain or LangGraph for state management
- **Vector memory**: Chroma or Weaviate for document retrieval
- **Short-term state**: Redis for conversation history and intermediate results
- **Deployment**: Docker containers behind a simple API gateway

## A concrete example

Here is a workflow I use for processing unstructured customer requests into structured tickets.

**Step 1: Define the schema.**  
I specify the output fields upfront: ticket ID, category, priority, and summary. The verifier rejects any response missing these fields.

**Step 2: Set model parameters.**  
- Planner: temperature 0.3, max tokens 1024  
- Executor: temperature 0.0, max tokens 2048  
- Verifier: temperature 0.1, max tokens 512

**Step 3: Limit the loop.**  
I set a hard cap of ten iterations. If the verifier does not pass by then, the workflow escalates to a human queue. This prevents infinite loops and runaway API costs.

**Step 4: Add tool descriptions.**  
Each tool gets a strict JSON schema and a one-sentence description. Vague descriptions cause the model to guess parameters; exact schemas reduce failed calls by roughly 60 percent in my experience.

**Step 5: Log every turn.**  
I write planner output, tool calls, raw results, and verifier decisions to a structured log. When a ticket comes out wrong, the log usually shows exactly which step introduced the error.

A single run typically takes 18 to 45 seconds and costs between $0.08 and $0.15 in API tokens, depending on document length.

## The honest limitation

Agent workflows are non-deterministic. The same input can produce different tool sequences on different runs, which makes debugging and regression testing harder than with traditional code. I mitigate this with strict schemas and iteration caps, but I cannot eliminate variance entirely. If your use case requires byte-for-byte identical output every time, a deterministic script is the better choice.

## What to start with

If you are building your first agent workflow, start with one tool and one verifier. Add a planner only after the loop works reliably. More agents mean more failure modes, not more intelligence.
