# AI tools for passive income

# How I Built a $400/Month Content Pipeline Using AI (And Where It Breaks)

I didn't set out to build a passive income stream. I set out to stop writing the same product descriptions for the twelfth time.

Six months later, a cluster of micro-sites I barely touch generates around $400 monthly from affiliate commissions and display ads. The content is 90% AI-generated. The remaining 10%—the part that actually matters—is human judgment.

Here's the exact stack, the workflow, and the one thing nobody tells you about scaling this way.

## The Stack (Total Monthly Cost: $67)

| Tool | Purpose | Cost |
|------|---------|------|
| **Claude Pro** | Long-form drafting, outline expansion | $20 |
| **GPT-4o (API)** | Bulk generation via custom scripts | ~$15 |
| **Surfer SEO** | On-page optimization scoring | $89 (shared seat) |
| **Ahrefs Lite** | Keyword research, competitor gaps | $129 (shared seat) |
| **WordPress + GeneratePress** | Site infrastructure | $12 hosting |
| **WP All Import** | Bulk publishing from CSV | Free |
| **Custom Python scripts** | Workflow automation | $0 |

I split the Ahrefs and Surfer seats with two other builders. That brings my real monthly cost to roughly $67.

## The Keyword Strategy: Low Competition, High Intent

I don't chase "best [category] 2024" keywords. Everyone does that. The SERPs are saturated with Forbes, Wirecutter, and AI-spam farms.

Instead, I target **problem-solution pairs** with 50–300 monthly searches and KD (Keyword Difficulty) under 15:

- "how to remove [specific stain] from [specific fabric]"
- "[appliance model] error code E4 fix"
- "can you use [product A] with [product B]"

These convert better because the searcher has a wallet-out problem *right now*. My average RPM (revenue per thousand sessions) on these pages: $42. On "best of" pages: $18.

**My research process:**
1. Export 500+ keywords from Ahrefs' "Questions" report for a seed topic
2. Filter: KD ≤ 15, Volume ≥ 50, no major brand domains in top 3
3. Cluster by parent topic using a simple Python script (groups by shared URL overlap in SERPs)
4. Prioritize clusters where at least 3 keywords have affiliate programs

This yields 20–30 publishable articles per niche site. I build 3–5 articles per cluster, interlink them heavily, and let topical authority compound.

## The Content Pipeline: From Keyword to Published in 22 Minutes

I timed this. Median: 22 minutes per article. Here's the breakdown:

### 1. Outline Generation (3 minutes)
```python
# Pseudocode - my actual prompt template
prompt = f"""
Target keyword: "{keyword}"
Search intent: {intent_analysis}
Competitor headings: {competitor_h2s}

Create a detailed outline with:
- H2/H3 structure
- Key points per section
- Specific data points to include (model numbers, measurements, prices)
- Internal link opportunities from my existing site map
- FAQ schema candidates
"""
```
Claude Pro handles this. I review, adjust, approve.

### 2. Section-by-Section Drafting (12 minutes)
I feed each H2 into a specialized prompt with strict constraints:
- **Word count target** per section (prevents fluff)
- **Required entities** (extracted from top-ranking pages via NLP)
- **Tone**: "experienced technician explaining to a competent DIYer"
- **Forbidden phrases**: "in today's world," "delve," "tapestry," "unlock," "game-changer"

GPT-4o API runs these in batch. I get a CSV back with columns: `h2, content, word_count, entities_covered`.

### 3. Human Edit Pass (5 minutes)
This is the 10% that matters. I check:
- **Factual accuracy**: Model numbers, voltage specs, compatibility claims
- **Safety**: No dangerous advice (mixing chemicals, electrical work without warnings)
- **Voice consistency**: Does it sound like *me*?
- **Affiliate link placement**: Natural context, not stuffed

I fix maybe 15% of sentences. The rest publishes as-is.

### 4. Optimization & Publish (2 minutes)
- Paste into Surfer, hit 75+ content score (usually 82–94 first try)
- WP All Import pushes CSV → draft posts
- Featured images: Canva template, batch-generated (20 at a time)
- Schema: FAQ + HowTo auto-injected via Rank Math

## The Numbers After 8 Months

| Metric | Value |
|--------|-------|
| Total articles published | 312 |
| Indexed (GSC) | 287 |
| Pages with ≥1 click/month | 143 |
| Monthly sessions (organic) | ~9,400 |
| Affiliate revenue | $280 |
| Display ad revenue (Mediavine) | $120 |
| **Total monthly** | **~$400** |
| Time invested (monthly maintenance) | 3–4 hours |

Traffic growth has been linear, not exponential. No viral hits. No penalties. Just compounding long-tail visibility.

## Where This Breaks: The Honest Limitation

**AI cannot verify physical reality.**

I published an article on "can you use Drano in a garbage disposal." The AI confidently said "yes, but flush with cold water." The *manufacturer's manual* says never use chemical drain cleaners—they corrode the grind ring and void the warranty.

I caught it in the edit pass. But I've missed things before. A compatibility claim for a smart bulb that worked in testing but failed on a specific hub firmware. A torque spec off by 5 Nm.

**The trade-off:** You can scale content velocity 10x, but your liability surface area scales with it. One dangerous error on a high-traffic page can destroy trust, trigger demonetization, or worse—cause actual harm.

My rule now: **Any claim involving safety, warranty, electrical, chemical, or structural specifications gets verified against a primary source (manufacturer manual, UL listing, building code) before publish.** No exceptions. This adds ~3 minutes per article but it's non-negotiable.

## What I'd Do Differently

1. **Start with 1 site, 50 articles, full topical coverage** — I spread too thin across 4 niches initially. The site I went deep on outperforms the other three combined.

2. **Build a custom fact-checking layer** — I'm currently wiring a script that cross-references specs against a local
