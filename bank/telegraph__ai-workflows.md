# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent three months trying to automate my content research process with ChatGPT alone. The problem wasn't the model—it was that I kept treating it like a search engine instead of a pipeline component.

Here's the workflow that finally stuck, the tools that make it run, and where it still breaks.

## The Core Loop

**Input → Structure → Enrich → Verify → Output**

Each step runs in a separate tool. No single platform does all of it well, and the handoffs are where most people lose time.

### Step 1: Input — Obsidian + QuickAdd

I capture raw material—article links, PDFs, voice memos, meeting notes—into an Obsidian vault. QuickAdd macros tag everything by project and source type. A meeting note gets `#meeting #client-alpha`. A PDF gets `#research #pdf #pricing-models`.

The macro also runs a local whisper.cpp instance on audio files. Cost: $0. Runs on my M1 MacBook Air. Transcription accuracy hovers around 94% for clear speech, drops to 80% with background noise.

### Step 2: Structure — LangChain + Local LLM

A Python script pulls untagged notes nightly. It uses LangChain to chunk text at 1,500 tokens with 200-token overlap, then feeds each chunk to a local Llama-3-8B-Instruct model (quantized to 4-bit, ~4.7 GB) running via Ollama.

Prompt template:
```
Extract: key claims, specific numbers, named entities, cited sources, and action items. Output as JSON with fields: claim, evidence, confidence (0-1), source_ref.
```

The model hallucinates confidence scores. I've seen it assign 0.92 to a claim that contradicts the source text. Which brings me to step three.

### Step 3: Enrich — Perplexity API + Custom Scoring

Every extracted claim gets verified against live sources via Perplexity's API. I batch 50 claims per request to stay under rate limits. Cost: roughly $0.008 per claim at current pricing.

My scoring function:
```
final_score = (llm_confidence * 0.3) + (perplexity_citation_match * 0.5) + (source_authority * 0.2)
```

Source authority is a manual lookup table I maintain: Tier 1 (primary docs, government data) = 1.0, Tier 2 (reputable outlets) = 0.7, Tier 3 (blogs, forums) = 0.3.

Claims scoring below 0.65 go to a review queue. Usually 15-20% of extracted claims.

### Step 4: Verify — Human-in-the-Loop

This is the part I can't automate. I spend 20 minutes each morning reviewing the queue in a custom Streamlit dashboard. Click "accept," "reject," or "needs context." Rejected claims get logged with rejection reason—feeds back into few-shot examples for the extraction prompt.

### Step 5: Output — Notion + Zapier

Accepted claims push to a Notion database structured by project. Zapier watches the database and triggers: Slack summaries for client-facing work, Google Docs drafts for internal briefs, CSV exports for the data team.

## The Numbers

- **Setup time:** ~40 hours over two weeks
- **Ongoing maintenance:** 2-3 hours/week (prompt tuning, authority table updates, dashboard fixes)
- **Time saved vs. manual research:** ~12 hours/week on a 25-hour research workload
- **Monthly cost:** ~$45 (Perplexity API + Zapier Pro + occasional GPT-4 calls for complex synthesis)
- **Error rate after verification:** <2% on accepted claims

## Where It Breaks

**PDFs with complex layouts—tables, multi-column text, embedded charts—still require manual extraction.** PyMuPDF and pdfplumber miss 30-40% of tabular data. I've tried LayoutLMv3 and Donut; they're better but add 8GB VRAM requirements and 3x processing time. For now, I route complex PDFs to a human assistant at $18/hour. It's the only step I haven't cracked.

## Tools Summary

| Component | Tool | Cost | Local/Cloud |
|-----------|------|------|-------------|
| Capture | Obsidian + QuickAdd | Free | Local |
| Transcription | whisper.cpp | Free | Local |
| Extraction | Ollama + Llama-3-8B | Free | Local |
| Verification | Perplexity API | ~$35/mo | Cloud |
| Review UI | Streamlit | Free | Local |
| Output | Notion + Zapier | ~$10/mo | Cloud |

## One Honest Trade-off

This workflow is brittle. A Perplexity API change, an Ollama update that breaks model compatibility, a Notion schema modification—any of them cascades into a weekend of debugging. I accept this because the alternative (manual research) doesn't scale, but I wouldn't recommend this architecture to someone who can't write Python and read API changelogs.

If you want a maintained product, look at Dust or Vellum. If you want control and don't mind maintenance, the stack above works.
