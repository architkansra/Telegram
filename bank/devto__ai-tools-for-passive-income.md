# AI tools for passive income

# How I Built a $400/Month Passive Income Stack Using AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same copy-paste tasks every week.

Six months in, the system generates roughly $400/month across three channels. It's not life-changing money. It covers my cloud bills, a few subscriptions, and the occasional hardware upgrade. Here's exactly how it works, what tools I use, and where the whole thing falls apart.

## The Core Philosophy: Automate the Boring, Keep the Judgment

Every "passive income" pitch sells the dream of zero work. Reality: you front-load the work, then maintain. My rule: if I do a task more than three times, it gets automated or deleted.

The stack has three layers:
1. **Content generation** — articles, descriptions, metadata
2. **Distribution** — publishing, scheduling, cross-posting
3. **Monetization** — affiliate links, digital products, ad placement

Each layer uses different tools. They talk to each other via n8n (self-hosted) and a few Python scripts.

---

## Layer 1: Content Generation

### What I Actually Automate

- **Product roundups**: "Best X for Y" articles (15-20 per month)
- **Comparison tables**: Specs, pricing, pros/cons pulled from structured data
- **Meta descriptions, alt text, schema markup**: The SEO grunt work
- **Social variants**: Same core content, rewritten for LinkedIn, Twitter, dev.to

### What I Don't Automate

- **Opinion pieces**: The "why I switched from X to Y" posts
- **Tutorials with decision points**: Anything requiring "it depends" judgment
- **Code walkthroughs**: AI still hallucinates API signatures

### Tool Stack & Costs

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| **Claude API (Opus)** | ~$80 | Long-form drafting, reasoning-heavy tasks |
| **GPT-4o API** | ~$45 | High-volume short tasks (meta, alt text, variants) |
| **Perplexity API** | ~$20 | Fact-checking, current pricing, spec verification |
| **Custom Python + pandas** | $0 | Data normalization, CSV → markdown tables |
| **n8n (self-hosted on Hetzner CX22)** | €4.50 | Orchestration, webhooks, scheduling |

**Total**: ~$150/month in API + infrastructure.

### The Prompt Pattern That Works

I don't use "write me an article about X." I use structured prompts with examples:

```markdown
## Task
Write a 1,200-word roundup: "Best [CATEGORY] for [USE CASE]"

## Input Data
[CSV with 12 products: name, price, key specs, target user, affiliate URL]

## Structure
1. Hook (50 words): Specific problem this solves
2. Quick pick table (markdown): Top 3 with one-line rationale
3. Deep dives (8 products × 120 words): 
   - Who it's for
   - Standout feature
   - Honest drawback
   - Price tier
4. Decision framework: "Choose X if..." / "Avoid X if..."
5. FAQ (3 questions from actual search data)

## Voice Constraints
- First person where I have experience
- "I tested" only for products I've actually used
- No "game-changer," "revolutionary," "seamless"
- Specific numbers over adjectives

## Negative Examples
[3 paragraphs showing what NOT to do]
```

This produces ~80% publish-ready drafts. The other 20% needs fact correction or tone adjustment.

---

## Layer 2: Distribution

### The Pipeline

```
n8n workflow triggers daily at 6 AM
    ↓
Pulls approved drafts from Airtable (status = "Ready")
    ↓
Runs through formatter: adds canonical URLs, schema, internal links
    ↓
Publishes to:
  - Ghost (primary blog) via Admin API
  - dev.to via API (canonical pointing to Ghost)
  - Medium via RSS import (manual approval step)
    ↓
Generates social variants → Buffer queue
    ↓
Updates Airtable: status = "Published", logs URLs
```

### The dev.to Specifics

dev.to's API is straightforward but has quirks:
- **Series**: Must create series first, then add articles. No bulk.
- **Tags**: Max 4, must exist in their taxonomy. I maintain a mapping table.
- **Canonical URL**: Required for SEO. Set via `canonical_url` field.
- **Cover image**: Hosted on Cloudinary, URL passed in frontmatter.

```python
# Simplified publish function
def publish_to_devto(article, cover_url, series_id=None):
    payload = {
        "article": {
            "title": article.title,
            "body_markdown": article.markdown,
            "published": True,
            "tags": article.tags[:4],
            "canonical_url": article.canonical_url,
            "cover_image": cover_url,
            "series_id": series_id
        }
    }
    response = requests.post(
        "https://dev.to/api/articles",
        headers={"api-key": DEVTO_KEY},
        json=payload
    )
    return response.json()
```

**Time saved**: ~45 minutes per article vs. manual publishing.

---

## Layer 3: Monetization

### Three Channels, Real Numbers

| Channel | Monthly Revenue | Setup Time | Ongoing Maintenance |
|---------|----------------|------------|---------------------|
| **Affiliate (hosting, tools, courses)** | $220 | 2 weeks | 2 hrs/month link auditing |
| **Digital product (Notion template + video course)** | $130 | 6 weeks | 1 hr/month support emails |
| **AdSense / Carbon Ads** | $50 | 1 day | Near zero |

**Affiliate breakdown**: 60% hosting (recurring commissions), 25% dev tools (one-time), 15% courses.

**Digital product**: A $47 "Technical SEO Audit Template" — Notion database + 90-min Loom walkthrough. Sold 34 copies in month 1, now 8-12/month organically.

### Affiliate Link Management

I learned the hard way: **never hardcode affiliate links in content**.

Instead:
1. Shortlinks via my own domain (`go.mysite.com/hosting-xyz`)
2. Redirect rules in Cloudflare Workers (free tier handles 100k req/day)
3. Airtable base: `Product | Network | Raw URL | Short Code | Commission Rate | Last Verified`
4. Monthly script clicks each link, flags 404s or changed terms

This saved me when a hosting provider
