# AI workflows

# Building AI Workflows That Actually Save Time

I spent six months trying to automate my research process with ChatGPT before realising I was approaching it backwards. I kept asking the model to do everything in one prompt — research, synthesis, formatting, fact-checking — and getting mediocre results across the board. The breakthrough came when I stopped treating AI as a replacement for my workflow and started treating it as a component within one.

## The Architecture That Works

My current research pipeline runs on three distinct stages, each with a specific model and prompt template. I use Claude 3.5 Sonnet for synthesis, GPT-4o for fact extraction, and a local Llama 3.1 70B instance via Ollama for first-pass summarisation. The local model handles the bulk — processing 200-page PDFs in about four minutes — while the API models handle the reasoning-heavy steps.

Here's the concrete breakdown:

**Stage 1 — Ingestion (Local Llama 3.1 70B)**
```
Prompt: "Extract all key claims, statistics, and cited sources from this document. 
Output as JSON with fields: claim, evidence_quote, page_number, confidence_score."
```
Cost: £0.00 (runs on my 48GB Mac Studio). Throughput: ~50 pages/minute.

**Stage 2 — Verification (GPT-4o via API)**
```
Prompt: "For each claim in this JSON, search your training data for corroborating 
or contradicting evidence. Flag claims with confidence < 0.7. Output updated JSON."
```
Cost: ~£0.15 per 100 claims. I batch these to stay under rate limits.

**Stage 3 — Synthesis (Claude 3.5 Sonnet)**
```
Prompt: "Using only the verified claims in this JSON, write a 2,000-word briefing 
for a UK policy audience. Structure: executive summary, context, key findings, 
implications, gaps. Cite claims by ID."
```
Cost: ~£0.08 per briefing.

Total cost per research project: £2–4. Time saved versus manual: roughly 12 hours.

## The Prompt Templates I Actually Use

I keep a Notion database of 47 prompt templates. Here are the five that earn their keep:

**1. Contract Review (Claude)**
```
"You are a UK commercial solicitor. Review this clause for: 
a) Unusual liability caps, b) Termination triggers, c) IP assignment scope, 
d) GDPR compliance gaps. Output as a risk register with severity ratings."
```

**2. Code Migration (GPT-4o)**
```
"Convert this Python 3.8 pandas script to Polars. Preserve all logic. 
Add type hints. Flag any behavioural differences. Output full file."
```

**3. Interview Prep (Claude)**
```
"Given this person's LinkedIn and last 3 talks, generate 15 questions 
that haven't been asked in previous interviews. Categorise by theme."
```

**4. Dataset Cleaning (Local Llama)**
```
"Analyse this CSV. Identify: missing value patterns, outliers (>3 sigma), 
inconsistent categories, date parsing issues. Output cleaning plan as SQL."
```

**5. Decision Memo (Claude)**
```
"Write a 600-word decision memo for [specific stakeholder]. 
Structure: recommendation, rationale, risks, mitigation, next steps. 
Tone: direct, no hedging. Use only facts provided."
```

## Tooling That Survived Contact With Reality

After testing two dozen tools, these are the ones still in daily use:

**LangGraph** (not LangChain) for orchestration. The stateful graph model maps to how I actually think about workflows — nodes with defined inputs/outputs, explicit branching, checkpointing. I built a 12-node graph for competitive intelligence that runs overnight and delivers a digest by 7am.

**Ollama** for local inference. The Mac Studio with 48GB unified memory runs Llama 3.1 70B at 8-bit quantisation (Q8_0) with zero perceptible quality drop for extraction tasks. I've tested Q4_K_M — it hallucinates more on numerical claims.

**PostgreSQL + pgvector** for the knowledge base. Not Pinecone, not Weaviate. Postgres handles my 2.3M embeddings fine, supports hybrid search (keyword + vector), and I already know SQL. The `ivfflat` index with 1,000 lists gives ~50ms query latency.

**Prefect** for scheduling and observability. It replaced my cron + log files mess. I can see exactly which node failed, retry from that point, and get Slack alerts when the nightly run breaks.

**Cursor** (not Copilot) for writing the workflow code itself. The Composer feature lets me describe a new node in plain English and it writes the LangGraph node, the Pydantic models, and the unit tests. I still review every line.

## The Honest Trade-off

Here's what nobody tells you: **local models fail silently on edge cases.**

Last month, my pipeline processed a 340-page regulatory consultation. The local model extracted 1,240 claims. GPT-4o verification flagged 230 as low-confidence. Manual review of a random 50-sample found 12 claims the local model had invented — plausible-sounding statistics attributed to real-sounding organisations that don't exist. The hallucination rate on numerical claims was 4.2% even at Q8_0.

I now run a "sanity check" node: a separate prompt that asks the local model to re-extract only the numerical claims from its own output, then compares the two JSONs. Discrepancies get routed to GPT-4o. It adds £0.03 per document and catches ~80% of the fabrications.

The trade-off is latency. That sanity check adds 90 seconds per 100 pages. For overnight batch jobs, irrelevant. For interactive use, it breaks the flow.

## What I'd Build Next

If I had another month, I'd add a **critic loop**: after synthesis, a separate model instance reviews the output against the verified claims and scores it for faithfulness, completeness, and tone. Anything below 0.85 gets sent back with specific revision instructions. This exists in research papers (Reflexion, Self-RAG) but I haven't productionised it yet.

I'd also move the verification stage to a fine-tuned 7B model. The task — "does training data support this claim?" — is narrow enough that a small specialist should beat GPT-4o at 1/50th the cost. But fine-tuning requires labelled data I don't
