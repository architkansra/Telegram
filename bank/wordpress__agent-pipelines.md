# Agent pipelines

# How I Build Agent Pipelines That Actually Ship Work

I spent my first three months with agent frameworks building pipelines that looked impressive in demos and quietly failed in production. The pattern was always the same: one agent would hallucinate a tool call, the next agent would dutifully build on the hallucination, and by the end I had a polished, confident, completely wrong answer. The fix wasn't a better model. It was treating the pipeline like a manufacturing line instead of a conversation.

## What an Agent Pipeline Actually Is

An agent pipeline is a chain of specialized AI agents where each one has a narrow job, a defined input, and a defined output. Think of it like an assembly line: the cutting station doesn't also paint. The painter doesn't also package. Each station hands off a workpiece, not a chat history.

The mistake I made early on was giving every agent the full conversation context and asking them to "help." That produces agents that overlap, contradict, and drift. A real pipeline hands each agent exactly what it needs and nothing more.

## The Five-Stage Pipeline I Run Now

After a lot of trial and error, the structure that works for me is five stages. Not always five — sometimes three, sometimes seven — but five is where I default because it maps cleanly to how work actually gets done.

**Stage 1 — Intake and normalization.** This agent receives raw input (a user request, a scraped page, an email) and converts it into a structured object. No reasoning, no opinions. Just parsing. I use a cheap, fast model here because the task is mechanical. Input: messy text. Output: a JSON object with fields like `intent`, `entities`, `constraints`, `missing_info`.

**Stage 2 — Research and retrieval.** This agent takes the structured object and fills in the gaps using tools: web search, a vector store, an API. Its output is a evidence packet — a list of claims, each with a source. Crucially, it does not synthesize. It only gathers. Mixing gathering and synthesis in one agent is where hallucinations breed.

**Stage 3 — Synthesis and drafting.** This is the heavy model. It receives the structured intent and the evidence packet and produces a draft. It is explicitly told: only use claims from the packet. If a needed claim isn't there, mark it `[MISSING]` rather than inventing.

**Stage 4 — Verification.** A separate agent, often a different model family, checks the draft against the evidence packet. It flags unsupported statements, tone mismatches, and format violations. It returns a pass/fail plus a list of specific issues.

**Stage 5 — Format and delivery.** The final agent takes the verified draft and converts it into the output format the user needs: HTML email, markdown post, JSON payload, whatever. No new content is added here. If something is missing, it errors out rather than filling gaps.

## The Handoff Contract

The reason this works is the handoff contract between stages. Every stage has a schema. Not a prompt that says "return JSON" — an actual schema with required fields, enums, and length limits, validated before the next stage runs.

I use Pydantic models in Python for this. Each stage's output is parsed and validated. If validation fails, the pipeline stops. It does not pass garbage forward. This single discipline eliminated roughly 80% of my downstream errors.

A minimal contract looks like this:

```python
from pydantic import BaseModel, Field
from typing import List

class EvidencePacket(BaseModel):
    claims: List[str] = Field(..., min_length=1)
    sources: List[str] = Field(..., min_length=1)
    gaps: List[str] = Field(default_factory=list)

class Draft(BaseModel):
    body: str = Field(..., min_length=50, max_length=4000)
    used_claims: List[int]  # indices into the packet
    flagged_missing: List[str]
```

Notice that `used_claims` is a list of indices, not a summary. The drafter has to point at specific evidence. That makes verification mechanical: did the drafter actually cite real claims, or did it invent?

## Tooling and Cost

My current stack: LangGraph for orchestration, because its state machine model maps naturally to pipelines. Pydantic for contracts. A Postgres-backed checkpointer so a failed run can resume from the last good stage instead of starting over. For models, I mix tiers: a cheap fast model (roughly $0.15 per million input tokens) for stages 1, 2, and 5, and a stronger model (roughly $15 per million input tokens) for stages 3 and 4.

A typical five-stage run costs me between $0.02 and $0.18 depending on input length. Latency is 12 to 45 seconds end to end. That is slower than a single-agent chat, but the error rate is dramatically lower, and the output is something I can actually publish or send to a client without hand-editing.

I set a hard timeout of 90 seconds per stage and 5 minutes per run. If a stage hangs, the pipeline fails loudly rather than silently producing partial output.

## Where I Do Not Use Pipelines

Pipelines are overhead. For simple tasks — drafting a short email, summarizing a single document, answering a factual question — a single agent with good prompting is faster, cheaper, and equally reliable. I reach for a pipeline when at least two of these are true: the task has more than one distinct skill, the output will be used without human review, the input is messy or multi-modal, or the cost of an error is high.

Conversely, if a human is going to read and edit the output anyway, I skip the verification stage entirely. Paying for a verifier on something that will be hand-reviewed is waste.

## The Honest Limitation

Here is the part I still wrestle with: pipelines optimize for correctness at the cost of adaptability. When a user asks something unexpected — a weird edge case, a request that doesn't fit my intake schema — the pipeline either errors out or forces the request into a shape it doesn't fit. A single conversational agent would just... try something. That flexibility has real value, and I lose it.

My compromise is a "fast path": if the intake agent class
