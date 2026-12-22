# AI workflows

# How I Built an AI Workflow That Handles 80% of My Content Research

The first time I tried chaining AI tools together, I spent three hours debugging a prompt loop that kept hallucinating citation dates. The second time, I got a 4,000-word research brief in 47 minutes that would've taken me a full day. The difference wasn't better prompts—it was structure.

Here's the workflow I've refined across fifty-plus projects.

## The Architecture

**Tool stack:** Claude 3.5 Sonnet (primary reasoning), Perplexity Pro (source gathering), Notion (orchestration), and a custom Python script for deduplication. Total monthly cost: ~$68.

**The pipeline:**
1. **Topic intake** — I drop a one-sentence brief into a Notion database with three properties: *Angle*, *Target Word Count*, *Citation Density* (low/medium/high).
2. **Source sweep** — Perplexity runs a saved search template: `"site:arxiv.org OR site:scholar.google.com OR site:github.com [topic] after:2022"`. Returns 40-60 sources. The Python script strips duplicates by DOI/URL hash.
3. **Triage** — Claude scores each source 1-5 on relevance, credibility, and novelty. Anything below 3 on credibility gets auto-discarded. This kills about 35% of results.
4. **Synthesis** — Claude receives the top 15 sources plus my angle parameter. Output: structured brief with claims, evidence quotes, confidence scores, and gap flags.
5. **Verification pass** — I spot-check 3-5 citations manually. If error rate exceeds 10%, I re-run step 3 with stricter thresholds.

## Concrete Numbers From Last Month

- **12 briefs produced**
- **Average research time:** 52 minutes (range: 31-89)
- **Manual verification time:** 8 minutes per brief
- **Hallucination catch rate:** 94% (verified against source PDFs)
- **Sources per brief:** 11-18 after triage

The 89-minute outlier was a biomedical topic where Perplexity's academic coverage was thin—I had to supplement with manual PubMed searches.

## The Limitation Nobody Talks About

This workflow **fails on genuinely novel topics**. If fewer than ~20 credible sources exist post-2022, the triage step starves the synthesis. I learned this the hard way on a quantum error correction piece—got a polished brief that recycled the same three papers five different ways.

Workaround: I keep a "thin coverage" tag in Notion. Those get routed to a slower, human-first process. Adds 3-4 hours but prevents confident-sounding nonsense.

## One Tweak That Saved Hours

Changed my Perplexity template from keyword search to **citation network traversal**: `"citedby:[seed_paper_doi] OR references:[seed_paper_doi]"`. Found 3x more relevant papers on niche ML topics. The Python dedupe script became essential—citation networks produce massive overlap.

## If You're Building Your First One

Start with two tools max. I ran Claude + Notion manually for six weeks before adding Perplexity. The Python script came month three. Each addition should solve a specific bottleneck you've measured, not a hypothetical one.

And keep a failure log. Mine has 23 entries. Three taught me more than the twenty successes combined.
