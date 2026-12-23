# AI agent workflows

# How I Build AI Agent Workflows That Actually Ship Work

I watched my agents produce confident nonsense for a long stretch before I figured out the pattern that makes them useful. The trick wasn't a better model. It was smaller scopes and a human gate at the end.

An AI agent workflow, as I use the term, is a chain of steps where an LLM can call tools, read the results, and decide what to do next. The difference between a workflow that ships and one that hallucinates is almost always how much freedom each step gets.

## The workflow I run for content repurposing

Here's a concrete one. I feed it a long-form piece and get back three shorter assets: a summary, a set of social posts, and a newsletter intro. Five steps.

1. **Extract.** A tool reads the source doc and pulls out headers, key claims, and quoted numbers.
2. **Plan.** The agent proposes an outline for each of the three assets. No writing yet.
3. **Draft.** Three parallel calls, one per asset, each with the outline and the extracted facts.
4. **Verify.** A separate model call checks every number and quote against the source. Anything not found gets flagged.
5. **Human gate.** I read the drafts and approve or reject. Rejected items go back to step 3 with my notes.

The verify step is where most of the value lives. Before I added it, roughly one in five drafts contained a fabricated statistic. After, that dropped to near zero, at the cost of one extra model call per asset.

## Tools I use

- **LangGraph** for the state machine. I like being able to see the graph.
- **Claude** for drafting, a smaller model for extraction and verification.
- **Pydantic** for structured outputs so downstream steps don't parse free text.
- A simple **SQLite** table as the memory store. Nothing fancy.

## The part that took me longest to learn

Scope. My first agents had one prompt that said "do the whole task." They failed quietly. Now each node does one thing and passes a typed object to the next. Smaller prompts, smaller failure surface.

## The honest trade-off

This workflow takes longer to build than a single prompt and costs more per run. A single prompt is cheaper and faster, and for low-stakes tasks I still use one. The agent earns its complexity only when the task has verifiable intermediate artifacts and a real cost to being wrong.

## Where to start

Start with the verify step. Even if you keep everything else as one prompt, adding a separate
