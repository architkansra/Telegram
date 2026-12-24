# AI agent workflows

# How I Chain Four AI Agents Into a Content Pipeline That Actually Ships

I spent three months running a single-agent setup that kept stalling halfway through long articles, and the failure mode was always the same: the model would confidently produce a beautifully formatted draft that quietly dropped three of the ten points I asked for. The fix was not a bigger model. It was splitting the job into four small agents with strict contracts between them, and forcing each one to hand off structured data instead of prose.

Here is the exact pipeline I run now, the tools I use, and the one place it still bites me.

## The four agents and what each owns

1. **Research agent** — takes a topic and returns a JSON list of claims, each with a source URL and a one-line evidence quote.
2. **Outline agent** — takes the claim list and returns a numbered outline where every section maps to at least one claim.
3. **Draft agent** — takes one outline section at a time and returns markdown for just that section, never the whole article.
4. **Editor agent** — takes the assembled draft and returns a diff-style list of cuts, merges, and rewordings.

Each agent is a single function call with a Pydantic schema. No agent is allowed to see the full article except the editor. That constraint is what killed the "drop points halfway" problem.

## The stack

- **Python 3.11** with `pydantic` v2 for schemas
- **OpenAI chat completions** with function calling, `gpt-4o` for research and editor, `gpt-4o-mini` for outline and draft
- **Redis** as the queue between stages, with a 90-second visibility timeout
- **n8n** only as the trigger layer; the logic lives in Python, not in no-code nodes

I tried building the whole thing in n8n first. It worked for a demo and collapsed the moment I needed retries with backoff. Python plus a queue is boring and that is the point.

## The contracts

The research agent's schema is the most important one, because everything downstream trusts it:

```python
from pydantic import BaseModel, HttpUrl, Field

class Claim(BaseModel):
    statement: str = Field(min_length=20)
    source: HttpUrl
    evidence: str = Field(min_length=10, max_length=400)

class ResearchOutput(BaseModel):
    claims: list[Claim] = Field(min_length=5, max_length=15)
```

Two details matter more than they look. The `evidence` field is capped at 400 characters, which forces the model to quote instead of paraphrasing. The `min_length=5` on `claims` means a thin topic fails loudly instead of producing a hollow article.

The outline agent receives only the claim list and returns:

```python
class Section(BaseModel):
    heading: str
    claim_indices: list[int]  # references into the claim list

class Outline(BaseModel):
    sections: list[Section] = Field(min_length=4, max_length=8)
```

The `claim_indices` field is the glue. The draft agent, when it writes section three, gets only the claims whose indices appear in section three. It cannot accidentally invent a statistic for another section because it never sees the other claims.

## The retry and cost logic

Each stage has three retries with exponential backoff: 2s, 8s, 32s. If a stage fails three times, the job lands in a dead-letter list in Redis with the full payload, and I get a Slack ping. In practice, retries fire about 6% of the time, almost always on the research agent when a source URL 404s.

Cost per finished article averages $0.11. Breakdown on the last hundred runs: research $0.06, outline $0.01, draft $0.03 across four to six section calls, editor $0.01. Runtime is roughly four minutes end to end, mostly waiting on the model.

## The editor agent and why it is not optional

The draft agent is told to be thorough and tends to overwrite. The editor agent receives the full draft and a checklist: cut any sentence that does not trace to a claim, merge sections under 150 words, flag any heading that has no supporting claim. It returns a list of edits, not a rewritten article. A small Python function applies the edits. Keeping the editor's output as a diff rather than a full rewrite is what keeps the voice consistent across sections.

## Where it still breaks

Here is the honest part. The pipeline assumes the research agent finds real sources. When the topic is narrow or recent, it will sometimes return a URL that exists but does not say what the evidence quote claims. My schema cannot catch that, because the quote is grammatically fine. I catch roughly one in five of these by spot-checking, and I have not found a clean automated fix. Adding a verification agent that fetches each URL and checks the quote exists on the page would work, but it would double runtime and add about $0.04 per article. I have not decided whether that trade is worth it.

So the limitation is simple: the pipeline is fast and cheap because it trusts its first source. On broad topics that trust is earned. On niche topics it is a gamble, and I still read every finished article before it ships.

## If you want to build this
