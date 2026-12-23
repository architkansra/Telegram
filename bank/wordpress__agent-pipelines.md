# Agent pipelines

# Agent Pipelines: How I Chain AI Agents Without Losing the Thread

The first time I built a multi-agent system, I let four agents talk to each other in a loop. It was supposed to research a topic, outline an article, write it, and edit it. Instead, the research agent kept handing the outline agent more and more "context," the outline grew to 40 sections, the writer produced 9,000 words, and the editor approved it because its only instruction was "make it better." Three hours later I had a 9,000-word post nobody wanted and a $47 API bill.

That failure taught me the lesson I now build every agent pipeline around: **agents don't need more freedom to collaborate, they need stricter contracts between them.**

## What an agent pipeline actually is

An agent pipeline is a sequence of specialized AI agents where the output of one becomes the constrained input of the next. Not a chat room. A factory line. Each station has one job, a defined input schema, a defined output schema, and a hard stop when it's done.

The shape I use most often for content work looks like this:

1. **Researcher** — takes a topic, returns a JSON object with 5-8 facts, each with a source URL
2. **Strategist** — takes those facts, returns a title, angle, and 4-6 section headers
3. **Writer** — takes the outline + facts, returns a draft of 900-1,200 words
4. **Editor** — takes the draft, returns a revised draft plus a list of 3-5 specific changes made

Four agents. Four schemas. No agent sees the conversation history of the others. No agent can ask another agent a question. If the writer needs something the researcher didn't fetch, the writer flags it in a `missing_facts` array and the pipeline stops for a human decision.

## The schema is the product

I spend more time writing JSON schemas than prompts. A prompt tells an agent what to do. A schema forces it to prove it did it.

My researcher's output schema looks roughly like this:

```json
{
  "facts": [
    {
      "claim": "string, max 200 chars",
      "source_url": "string, must start with https://",
      "confidence": "high | medium | low"
    }
  ],
  "gaps": ["string"]
}
```

The `gaps` field is the trick. Without it, the researcher fabricates plausible facts to fill silence. With it, the researcher has permission to say "I couldn't find X," which is a valid and useful output. Downstream agents check `gaps` and either adjust scope or halt.

## Handoffs: the part everyone underestimates

The handoff between agents is where most pipelines break. I use three rules:

**Rule 1 — Pass the artifact, not the conversation.** When the strategist hands off to the writer, I don't pass the strategist's reasoning. I pass the final outline JSON. The writer never learns *how* the strategist decided. This prevents the writer from second-guessing the angle mid-draft.

**Rule 2 — Strip everything except what the next agent needs.** My researcher returns 8 facts. The writer needs 4. I filter in code, not in the prompt. If I let the writer see all 8, it will use all 8 and the piece bloats.

**Rule 3 — Validate before passing.** I run the output through a Zod schema (or Pydantic, if I'm in Python). If validation fails, I retry the same agent once with the validation error appended to its prompt. If it fails twice, I halt and log. I do not silently pass malformed data forward. Bad data compounds.

## Where I run them

I've built this stack three ways:

- **LangGraph** for anything with branching or retry logic. State graph, checkpointing, easy to resume.
- **n8n** when a non-developer needs to edit the flow. Visual, good enough for linear pipelines, frustrating for anything with conditionals.
- **Plain Python with `asyncio.gather`** for simple linear pipelines where I want zero dependencies. About 120 lines of code for a 4-agent pipeline.

The tool matters less than the discipline. I've seen LangGraph pipelines that are spaghetti and n8n pipelines that are clean. The cleanliness comes from the schemas, not the framework.

## One honest limitation

Here's the trade-off I haven't solved: **agent pipelines are terrible at tasks that require global judgment.** 

When I needed an agent to evaluate whether a finished article matched a brand voice guide across its full length, the per-section agent kept approving sections in isolation. Each section passed. The whole article felt off. No pipeline stage had enough context to see the problem because I'd deliberately stripped context to keep agents focused.

The fix I use now is a separate "whole-document review" agent that runs after the pipeline, receives the complete final artifact, and has a different job: not *produce*, but *evaluate cohesion*. It costs more tokens and it's slower. I only run it on pieces that will be published under a byline. For bulk content, I accept the trade-off and ship slightly inconsistent work.

Pipelines reward narrow scope. They punish holistic taste. Design accordingly — and don't pretend one architecture handles both.
