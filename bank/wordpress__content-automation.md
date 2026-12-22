# Content automation

# How I Automated 80% of My Content Production Without Losing Quality

I used to spend 15 hours a week writing blog posts, newsletters, and social captions. Now I spend three. The other twelve go to strategy, outreach, and the work that actually moves revenue.

Here's the exact system I built.

## The Stack That Runs It

**Core writing:** Claude 3 Opus for long-form, GPT-4o for short-form and repurposing  
**Workflow orchestration:** Make (formerly Integromat) — 47 scenarios running  
**Content calendar:** Notion database with 14 custom properties  
**Publishing:** WordPress REST API + Buffer API + ConvertKit API  
**Quality gate:** Custom Python script that checks readability, keyword density, and brand voice compliance  
**Image generation:** Midjourney v6 for hero images, DALL-E 3 for inline graphics  
**Cost:** $312/month total across all tools

## The 5-Stage Pipeline

### Stage 1: Topic Mining (Automated)
A Make scenario runs every Monday at 6 AM. It pulls:
- Top 50 keywords from Ahrefs API for my target clusters
- Trending questions from AnswerThePublic API
- Competitor content gaps via Semrush API
- My own Google Search Console data (queries with impressions > 100, CTR < 2%)

Output: A Notion database with 200+ scored topics. Scoring formula: `(Search Volume × 0.4) + (Keyword Difficulty⁻¹ × 0.3) + (Business Relevance × 0.3)`. Top 15 move to Stage 2 automatically.

### Stage 2: Brief Generation (Semi-Automated)
For each approved topic, a Claude prompt generates:
- Target keyword + 5 semantic variations
- Search intent classification (informational/commercial/transactional)
- Outline with H2s, H3s, and target word counts per section
- Internal link opportunities from my existing content map
- Competitor content analysis (top 3 ranking pages, their gaps)
- Brand voice parameters (tone, vocabulary blacklist, required examples)

I review these in batch — 15 briefs in 25 minutes. Reject rate: ~20%. The rest auto-advance.

### Stage 3: Draft Production (Fully Automated)
This is where most people fail. They ask AI to "write a blog post." I don't.

My Make scenario chains 7 distinct Claude calls per article:

1. **Hook generator** — writes 5 opening options, picks best by readability score
2. **Section writer** — one call per H2, fed the outline + brand voice + competitor gaps
3. **Transition builder** — stitches sections with contextual bridges
4. **Data inserter** — pulls stats from my curated Google Sheet of 340 verified data points
5. **Example generator** — creates 2-3 concrete scenarios per major point
6. **CTA matcher** — selects relevant lead magnet from my library of 12
7. **Meta optimizer** — writes title, meta description, social variants

Total API calls per article: ~23. Cost: $0.87. Time: 4 minutes.

### Stage 4: Quality Gate (Automated + Human)
The Python script runs 12 checks:
- Flesch-Kincaid grade level 7-9
- Keyword in first 100 words, H1, 3+ H2s, conclusion
- Semantic keyword coverage > 80%
- No blacklisted words (57 terms including "delve," "tapestry," "in today's world")
- Internal links: 3-5 per 1500 words
- External links: 2+ to authoritative sources
- Image alt text present and descriptive
- Word count within 10% of target
- No duplicate sentences (n-gram check)
- Brand voice compliance score > 85/100
- Readable by Hemingway standards
- Passes Copyscape

Failures route back to Stage 3 with specific correction prompts. Pass rate: 73% first try.

### Stage 5: Multi-Channel Distribution (Fully Automated)
On publish, the Make scenario:
- Pushes to WordPress with schema markup
- Creates 3 Twitter threads (different angles)
- Generates LinkedIn carousel via PDF.co API
- Schedules 2 newsletter segments in ConvertKit
- Submits to IndexNow API
- Updates Notion status to "Published" with live URL
- Logs performance baseline in Google Sheets

## The Numbers After 6 Months

| Metric | Before | After | Change |
|--------|--------|-------|--------|
| Articles/month | 8 | 34 | +325% |
| Avg. time/article | 11.2 hrs | 1.4 hrs | -87% |
| Organic traffic | 12.4K/mo | 47.8K/mo | +285% |
| Newsletter signups | 234/mo | 1,187/mo | +407% |
| Cost/article | $440 | $38 | -91% |
| Avg. position (target KWs) | 14.2 | 6.8 | -52% |

## The Honest Limitation

**This system cannot originate genuine insight.**

It synthesizes, structures, and scales. But the 340 data points in my Google Sheet? I collected them manually from primary sources over three years. The competitor gaps? I identified the strategic angles. The brand voice parameters? I wrote the 50-page style guide by analyzing my best-performing content.

Automation amplifies expertise. It doesn't replace it.

When I tried feeding it "write an original framework for X," the output was plausible-sounding garbage. The frameworks that actually rank and convert — the "Content Automation Maturity Model," the "Keyword Intent Mapping Matrix" — came from me staring at a whiteboard for two hours.

Use automation for the 80% that's execution. Keep the 20% that's thinking.

## What I'd Build Differently

If starting over, I'd invest earlier in a proper vector database (Pinecone or Weaviate) instead of Google Sheets for my knowledge base. The sheet works at my scale but query latency becomes noticeable past 500 entries. Also: I'd build a custom fine-tuned model for my brand voice rather than prompt-engineering every call. The 15% failure rate at Stage 4 would drop to ~5%.

## Your First Week

Don't build the whole pipeline. Pick one bottleneck.

If you're drowning in drafts: automate Stage 4 (quality gate). A 200-line Python script saves 3 hours/week.

If you're stuck on topics: automate Stage 1. The Ahrefs + Search Console combo finds 50+ viable topics in 10 minutes.

If you're slow at distribution: automate Stage 5. Buffer
