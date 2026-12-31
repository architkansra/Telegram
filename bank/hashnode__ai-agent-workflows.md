# AI agent workflows

# How I Structure AI Agent Workflows That Actually Hold Up

Most agent demos work once and break the moment you feed them real inputs. The gap between demo and production is almost entirely about control flow, not model capability. Here's the structure I landed on after enough failures to stop pretending one big prompt would do it.

## The shape: router, specialists, verifier

I stopped building single agents with giant system prompts. The workflow I run now has three layers:

1. **Router** — classifies the task and picks a specialist.
2. **Specialists** — each has a narrow tool set and a short prompt.
3. **Verifier** — checks the output before it leaves the system.

For a research-and-draft workflow specifically:

- **Router** takes the user request and emits `{intent, specialist, constraints}`.
- **Researcher** has web search plus a page reader, returns a structured brief.
- **Writer** takes the brief plus a style guide, produces the draft.
- **Verifier** checks every factual claim against the brief and flags unsupported statements.

## Why split them

When one agent does everything, errors compound silently. You can't tell whether a bad draft came from bad research or bad writing. Splitting keeps each prompt short enough to actually reason about, and it lets me test each piece in isolation. The router is dumb on purpose — it's a classification call with a constrained output schema, nothing more.

## The handoff contract

The thing that made the biggest difference wasn't the agents, it was the schema between them. Every handoff is a typed JSON object, validated before the next step runs. No free-form "here's what I found, do your thing" text. If the Researcher's brief doesn't have a `sources` array with URLs, the Writer step never fires — it raises and I fix the upstream prompt instead of debugging a hallucination three steps later.

Rough contract for the brief:

```json
{
  "question": "string",
  "findings": [{"claim": "string", "source_url": "string", "quote": "string"}],
  "gaps": ["string"],
  "confidence": "low | medium | high"
}
```

The `gaps` field is the part I'd most recommend. Forcing the researcher to list what it couldn't find stops it from papering over holes with confident-sounding prose, which is the single most common failure mode I hit.

## Concrete numbers

On a 50-task eval
