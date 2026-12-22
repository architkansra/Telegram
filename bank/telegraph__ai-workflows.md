# AI workflows

# How I Built an AI Workflow That Handles 80% of My Content Research Without Hallucinating Sources

I spent three months trying to get AI to do deep research for me. Most attempts produced confident-sounding nonsense with fake citations. Here's the system that actually works.

## The Problem I Was Solving

I write long-form technical articles — 3,000 to 5,000 words each — on topics like distributed systems, database internals, and infrastructure scaling. Research takes 60% of my time. I needed a way to gather, verify, and organize source material without reading 50 tabs manually.

Generic prompts like "research Kubernetes networking" fail because the model hallucinates RFC numbers, invents blog posts that don't exist, and conflates concepts from different versions.

## The Architecture That Works

I built a four-stage pipeline using tools that exist today and don't require fine-tuning.

### Stage 1: Source Collection (Perplexity + Custom Search)

I start with Perplexity Pro set to "Academic" mode, but I don't trust its output directly. I use it to generate search queries, then run those through a custom Google Programmable Search Engine restricted to 200 domains I've curated: major cloud provider docs, CNCF project pages, ACM digital library, IEEE Xplore, and about 150 technical blogs I've verified over years.

**Concrete numbers:** My domain list yields ~40% fewer results than open web search, but 90%+ are citable. I save the top 20 URLs per query to a JSON file.

### Stage 2: Extraction (Firecrawl + Local LLM)

I run Firecrawl against those URLs to get clean markdown. Then I feed each page to a local Llama-3.1-70B-Instruct (quantized to 4-bit, runs on my 48GB VRAM) with this prompt:

> Extract every specific technical claim from this text. For each claim, output: the claim verbatim, the section heading it appeared under, and whether it's a fact, opinion, or speculation. Do not summarize. Do not infer. If the page doesn't contain the information, say "NOT_FOUND."

This gives me ~200-400 atomic claims per research session. I store them in SQLite with source URL, timestamp, and claim type.

### Stage 3: Verification (Cross-Reference + Human Check)

I wrote a Python script that clusters claims by semantic similarity (sentence-transformers/all-mpnet-base-v2, cosine similarity > 0.82). Claims that appear in 3+ independent sources get "verified" flag. Claims from 1 source get "single-source." Contradictory claims get flagged for manual review.

**Time cost:** This step runs in ~4 minutes for a typical batch. I spend 15-20 minutes reviewing the flagged items — usually 12-18 claims per article.

### Stage 4: Synthesis (Structured Output)

I feed verified claims into a second LLM call with a rigid output schema:

```json
{
  "sections": [
    {
      "heading": "string",
      "claims": ["claim_id_1", "claim_id_3"],
      "gaps": ["what's missing for this section"]
    }
  ],
  "unresolved_contradictions": ["claim_id_5 vs claim_id_12"],
  "confidence_score": 0.0-1.0
}
```

The model doesn't write prose. It maps claims to an outline I provide. I write the actual article — this system just ensures I'm building on verified ground.

## Tools and Costs

| Component | Tool | Monthly Cost |
|-----------|------|--------------|
| Search | Perplexity Pro + Google CSE | $20 + $5/1000 queries |
| Scraping | Firecrawl Cloud | $50 (10k pages) |
| Local LLM | Llama-3.1-70B-4bit (self-hosted) | $0 after hardware |
| Embeddings | sentence-transformers (local) | $0 |
| Storage | SQLite + JSON | $0 |

Total: ~$75-120/month depending on volume. My hardware cost was $3,200 for a dual-3090 rig (bought used), amortized over 2 years that's ~$133/month. So real cost is ~$200-250/month.

## Results After 47 Articles

- Research time dropped from 8-12 hours to 1.5-2.5 hours per article
- Zero hallucinated citations in published work (I check every citation manually before publish)
- 23% of claims flagged as contradictory or single-source — those become "according to X" or "Y suggests" rather than stated as fact
- I've caught 3 cases where official documentation was wrong (kube-proxy IPVS behavior, PostgreSQL WAL compression defaults, AWS ALB idle timeout limits)

## The Honest Limitation

**This system fails on emerging topics.** If a technology is under 18 months old, my curated domain list lacks coverage, and the verification step collapses because there aren't 3 independent sources. For Kubernetes 1.30 features or a newly announced database engine, I still do manual research. The pipeline assumes a body of existing, cross-referenceable knowledge — it doesn't discover new information.

I've tried adding arXiv and GitHub issues to the source pool. Signal-to-noise drops too far. The verification threshold becomes meaningless when everyone's citing the same design doc.

## What I'd Build Next

A feedback loop: when I manually verify a single-source claim and confirm it, that source gets added to the domain list automatically. But that requires a confidence calibration I haven't solved — too much risk of poisoning the well with one bad judgment.

For now, the 80/20 holds: 80% of research is automated, 20% stays human. That 20% is where the actual thinking happens.
