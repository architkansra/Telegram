# Agent pipelines

# How I Built an Agent Pipeline That Runs My Content Business While I Sleep

I spent six weeks building a multi-agent pipeline that researches topics, drafts posts, checks them, and publishes to WordPress. It now handles roughly 70% of my publishing volume. The other 30% still needs me, and that's by design.

Here's the architecture, the mistakes, and the numbers.

## What "Agent Pipeline" Actually Means

A single LLM call is a tool. An agent pipeline is a chain of specialized agents, each with a narrow job, passing structured state from one to the next. The key word is *structured*. If agent B reads free-form text from agent A, errors compound fast.

My pipeline has five agents:

1. **Scout** — finds topics from keyword lists and existing post gaps
2. **Researcher** — pulls facts, stats, and source URLs
3. **Writer** — drafts the post in my voice using a style guide
4. **Editor** — checks claims, tone, and formatting rules
5. **Publisher** — formats markdown, uploads media, creates the WordPress draft

Each one writes to a shared JSON state object. No agent sees another's chain-of-thought. It only sees the fields it needs.

## The Stack

- Python 3.11 with `asyncio`
- LangGraph for orchestration (state graph, not chains)
- OpenAI `gpt-4o` for Writer and Editor, `gpt-4o-mini` for Scout and Researcher
- PostgreSQL for state persistence and audit logs
- Redis for job queues and rate-limit tracking
- WordPress REST API with application passwords
- n8n as the trigger layer (cron + webhook)

Total infrastructure cost: about $40–$60 per month at my volume. The biggest line item is the Writer model.

## State Shape

Everything flows through one object:

```json
{
  "job_id": "uuid",
  "topic": "string",
  "keywords": ["string"],
  "research": {
    "facts": [{"claim": "...", "source_url": "...", "confidence": 0.0}],
    "gaps": ["string"]
  },
  "draft": {"title": "...", "body": "...", "meta": {...}},
  "editor_notes": [{"severity": "low|med|high", "note": "..."}],
  "status": "queued|researching|writing|editing|publishing|done|failed"
}
```

The Editor can set `status` back to `writing` with a revision note. That loop runs at most three times before the job escalates to me. This single guardrail prevented more bad publishes than anything else.

## Step-by-Step Build

### 1. Start with the contract, not the prompt

I wrote the JSON schema first. Then I wrote prompts that *must* output valid JSON matching it. I validate with Pydantic on every boundary. If validation fails, the agent retries once with the error injected, then fails the job. No silent corruption.

### 2. Give each agent one tool

- Scout: search API + a list of my top 50 performing posts
- Researcher: search API + URL fetcher with a 3-second timeout
- Writer: none (pure generation from state)
- Editor: none (pure evaluation)
- Publisher: WordPress REST API + media upload

The moment I gave the Writer a search tool, quality dropped. It started "researching" mid-draft and drifted off-topic. Narrow scope wins.

### 3. Add observability before features

Every agent logs: input tokens, output tokens, latency, model used, and the full prompt hash. I store these in Postgres. When a post reads wrong, I can replay the exact inputs. Without this, debugging a bad draft takes hours.

### 4. Gate publishing behind a human checkpoint

The Publisher only creates a *draft* in WordPress, never a published post. I review drafts in batches. The 30% I rewrite by hand is mostly the ones where the Editor escalated or where the topic needs personal experience I can't synthesize.

### 5. Rate-limit the queue, not just the API

I cap the pipeline at 12 jobs per day. Not because of API limits — because reviewing 12 drafts is my daily ceiling. If the Scout finds 40 topics, they queue. Quality of oversight matters more than throughput.

## Mistakes I Made

**Skipping the Editor's revision loop.** First version: Writer → Publisher. Output was fast and bad. Roughly one in four drafts had a fabricated statistic. The Researcher had the facts, but nothing forced the Writer to use them.

**Letting agents chat.** I tried a "discussion" mode where Writer and Editor exchanged messages. Token usage tripled, quality didn't improve. Structured state beats conversation every time.

**No idempotency on publish.** Early on, a retry created duplicate drafts. Fix: `job_id` becomes the WordPress slug prefix. Re-running a job updates the existing draft instead of creating a new one.

## The Honest Trade-off

The pipeline is great at *format*. It's mediocre at *insight*. It will produce a clean, well-structured, factually sound post about almost anything in my niche. It will not produce a post where I say "I tried this for three months and here's what broke." That's the 30% I still write myself.

If your content strategy depends on personal experience and voice, an agent pipeline should be your junior writer, not your replacement. Automate the research scaffolding and the formatting. Keep the judgment.

## Numbers After 90 Days

- Jobs run: ~840
- Jobs completed without escalation: ~588 (70%)
- Average cost per published draft: $0.38
- Average time from queue to WordPress draft: 4 minutes
- Duplicates or bad publishes: 0 (after the idempotency fix)
- Hours saved per week: roughly 14

## Getting Started

If you want to build this, start smaller than you think. One agent, one narrow task, one validated output. Add the next agent only when the previous one is boring and reliable. Boring is the goal.
