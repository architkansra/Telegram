# AI agent workflows

# How I Build AI Agent Workflows That Don't Fall Apart at Step Four

Most agent demos I've seen look like magic until you ask them to do a second task in a row. Then the model forgets the first result, misreads a tool output, or confidently calls a function with arguments that don't exist. I spent about three months rebuilding the same three workflows before I stopped treating "agent" as a buzzword and started treating it as a fragile pipeline with rules.

Here's what actually works.

## The Shape That Survived

I stopped building single "do everything" agents. Instead, each workflow is a chain of small, single-purpose steps with explicit handoffs. A typical research-then-write pipeline looks like this:

1. **Planner step** — takes the goal, outputs a JSON plan with named sub-tasks
2. **Retrieval step** — fetches sources, returns structured excerpts with URLs
3. **Draft step** — writes from excerpts only, never from its own memory
4. **Verifier step** — checks every claim in the draft against the excerpts
5. **Publisher step** — formats and posts

Each step is a separate LLM call with its own system prompt, temperature, and output schema. Five calls instead of one. My token cost roughly tripled compared to a naive single agent. My success rate on end-to-end runs went from about 35% to 88%. That trade-off is the whole story.

## The Rules That Made the Difference

**Rule 1: JSON in, JSON out.** Every step receives structured input and must return structured output validated against a schema. I use `pydantic` models in Python and reject anything that doesn't parse. If a step returns prose when I asked for a list, the orchestrator re-prompts once, then fails loudly. Silent coercion is where bugs hide.

**Rule 2: Tools are dumb; agents are dumber.** When an agent has access to a web search tool, it will call it seventeen times if you let it. I cap tool calls per step at three. I also write the tool to return a fixed-width excerpt — never the full page — because the model will otherwise paste entire documents into the context and drown the next step.

**Rule 3: Pass artifacts, not vibes.** Between steps I pass files or JSON objects, never a summary the previous agent wrote about its own work. Summaries drift. If step 2 found three sources, step 3 receives the three excerpts, not "I found some good sources about X."

**Rule 4: A verifier that can say no.** The verifier step has one job: for every factual claim in the draft, find a supporting excerpt or mark it unsupported. Unsupported claims get stripped before publishing. This single step cut my hallucination rate more than anything else I tried.

## A Concrete Example

Here's a stripped-down orchestrator sketch:

```python
from pydantic import BaseModel
import json

class Plan(BaseModel):
    subtasks: list[str]

class Excerpt(BaseModel):
    url: str
    text: str

def run_step(client, system, payload, schema):
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=2000,
        system=system,
        messages=[{"role": "user", "content": json.dumps(payload)}],
    )
    return schema.model_validate_json(resp.content[0].text)

plan = run_step(client, PLANNER_PROMPT, {"goal": goal}, Plan)
excerpts = []
for task in plan.subtasks[:3]:
    excerpts.append(run_step(client, RETRIEVER_PROMPT, {"task": task}, Excerpt))
draft = run_step(client, DRAFTER_PROMPT, {"excerpts": excerpts}, Draft)
verified = run_step(client, VERIFIER_PROMPT, {"draft": draft, "excerpts": excerpts}, VerifiedDraft)
```

Notice the `[:3]` slice. I never let the planner's ambition decide my cost. Three sub-tasks is usually enough; if the plan wants more, that's a sign the goal is vague and I should fix the prompt upstream.

## The Limitation I Keep Hitting

The verifier step is expensive and still imperfect. It catches obvious fabrications well — invented quotes, wrong numbers, sources that don't contain what the draft claims. But it struggles with *omissions*: a draft that accurately reports three facts but skips a fourth crucial one. Verifying completeness is much harder than verifying accuracy, and I haven't found a clean way to automate it. I currently handle it with a human-in-the-loop review on anything that ships externally. If your workflow can't tolerate that, design for narrow outputs where completeness is easy to check — a list of prices, a yes/no classification, a count.

## What I'd Tell You to Start With

Don't build five steps on day one. Start with two: a producer and a verifier. Get that loop stable, measure your failure modes, then split. The architecture I described above took me three rewrites to arrive at, and the first version was worse than a single prompt. The value isn't in the number of agents. It's in the boundaries between them being explicit, testable, and cheap to retry.
