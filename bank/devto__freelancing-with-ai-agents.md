# Freelancing with AI agents

# How I Built a $3,200/Month Freelance Workflow Using AI Agents (And Where It Still Breaks)

I didn't set out to build an AI agent pipeline. I set out to stop losing weekends to repetitive client work.

Six months ago, I was handling three retainer clients—content strategy, technical documentation, and email newsletter production. The work paid well ($4,800/month combined), but 60% of my hours went to the same mechanical tasks: researching competitors, drafting outlines, formatting docs in Notion, scheduling social posts. The actual strategy and writing—the parts clients paid premium rates for—got squeezed into late nights.

I tried the obvious fixes first. Templates. Checklists. A virtual assistant for two months (cost: $1,200, result: more management overhead than time saved). Then I built something different.

## The Pipeline That Actually Works

Here's the current system, component by component.

### Agent 1: Research & Competitive Intelligence
**Tool:** Custom GPT-4o agent with browsing + a local vector database (ChromaDB) storing 200+ client-specific sources.

**What it does:** When a new topic lands, the agent pulls the top 15 ranking pages, extracts key arguments/data points, cross-references against the client's existing content library, and outputs a structured brief: content gaps, angle opportunities, required citations, estimated word count.

**Time saved:** 90 minutes → 12 minutes per brief.

**The prompt skeleton:**
```
You are a content strategist for [CLIENT]. Given topic [X], browse top 15 SERP results. 
Extract: (1) recurring themes, (2) missing angles, (3) cited statistics with sources, 
(4) content format patterns. Cross-reference against [vector DB of client's last 50 pieces]. 
Output JSON brief with fields: recommended_angle, content_gaps, required_citations, 
competitor_formats, estimated_word_count, confidence_score.
```

### Agent 2: Outline & Structure Generator
**Tool:** Same GPT-4o instance, different system prompt + few-shot examples from the client's best-performing pieces.

**What it does:** Takes the research brief, applies the client's proven content frameworks (problem-agitation-solution for newsletters, diagonal structure for technical docs), outputs a detailed outline with section hooks, transition notes, and placeholder data points.

**Time saved:** 45 minutes → 8 minutes.

**Critical detail:** I feed it 5-7 of the client's highest-engagement pieces as few-shot examples. Without those, the outlines feel generic. With them, the structure matches the client's voice patterns 85% of the time.

### Agent 3: First Draft Writer (The Controversial One)
**Tool:** Claude 3.5 Sonnet via API, temperature 0.3, max tokens 8192.

**What it does:** Writes the full draft section by section, not all at once. I feed it the outline + voice guide (a 2-page doc capturing sentence length preferences, metaphor density, humor tolerance, forbidden phrases). It writes section 1, I review, adjust the voice guide if needed, then trigger section 2.

**Time saved:** 3 hours → 45 minutes (including my review passes).

**Why section-by-section:** Single-pass long-form output drifts. Section-by-section lets me course-correct voice before errors compound. The 45 minutes includes 3-4 revision cycles per piece.

### Agent 4: Formatting & Publishing Automation
**Tool:** n8n workflows (self-hosted on a $6/month VPS) + Notion API + Buffer API + client CMS webhooks.

**What it does:** Takes approved markdown, applies client-specific formatting rules (heading hierarchy, callout styles, image placeholder tags), pushes to Notion for client review, schedules social variants to Buffer, and triggers the CMS webhook when client clicks "approve" in Notion.

**Time saved:** 60 minutes → 3 minutes.

**The n8n webhook for Notion approval is the linchpin.** Client clicks a checkbox property → webhook fires → n8n publishes to CMS + schedules social → Slack notifies me. Zero manual copy-paste.

## The Numbers After 4 Months

| Metric | Before | After | Delta |
|--------|--------|-------|-------|
| Avg hours/client/month | 38 | 14 | -63% |
| My effective hourly rate | $42 | $114 | +171% |
| Client revision requests | 3.2/piece | 1.1/piece | -66% |
| Months with zero weekend work | 0 | 3 of 4 | — |

I kept two of three retainers (the third churned for unrelated budget reasons). Added one new client at a higher rate because I had capacity. Net monthly: $3,200 from 18 hours/week.

## Where It Still Breaks (The Honest Part)

**Voice drift on long-form technical work.**

The section-by-section approach works for newsletters and blog posts (1,500-2,500 words). But for 5,000+ word technical guides—API documentation, implementation tutorials—Claude starts hallucinating API parameters or inventing method signatures around section 6, even with the full spec in context.

I've tried: chunked context with rolling summaries, RAG against the spec doc, lower temperature, chain-of-thought prompting. Nothing reliably eliminates it.

**My workaround:** I write sections 6+ myself. The agents handle research, outline, and first 4-5 sections (usually the conceptual/overview portions). I take over for the dense implementation sections. This adds 90 minutes back per guide, but the alternative is shipping wrong code examples—which costs infinitely more in credibility.

**Secondary breakage:** New clients without 5+ existing pieces. The few-shot outline generator degrades noticeably with fewer examples. I now require a "voice calibration project" (paid, 2-3 pieces) before onboarding into the pipeline. Adds 2 weeks to ramp but prevents the "this doesn't sound like us" feedback loop.

## What I'd Build Next If I Had Time

1. **Automated fact-checking agent** that cross-references every statistic/citation in the draft against the original sources from Agent 1's research. Currently manual.

2. **Client feedback loop trainer** that ingests revision requests and auto-updates the voice guide. Right now I update it manually after each piece.

3. **Multi-agent code verification** for technical guides: one agent writes the code example, a second runs it in a sandbox, a third compares output to expected. Would solve the hallucination problem but requires infrastructure I haven't justified yet.

## The Stack Summary (Copy-Paste Ready)

- **LLMs:** GPT-4o (research/outline), Claude 3.5 Sonnet (drafting) via API
- **Vector DB:** ChromaDB local, ~200 docs/client, updated weekly
- **Automation:** n8n self-hosted (
