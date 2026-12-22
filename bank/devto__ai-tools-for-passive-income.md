# AI tools for passive income

# How I Built $2,300/Month in Passive Income Using AI Tools (And Where It Actually Breaks)

I've been running a portfolio of AI-assisted micro-products since early 2023. The total revenue crossed $2,300/month in January 2024. Here's the stack, the numbers, and the parts that still require human labor.

## The Portfolio Breakdown

| Product | Type | Monthly Revenue | Time to Build | Ongoing Hours/Month |
|---------|------|-----------------|---------------|---------------------|
| SEO keyword tool | Micro-SaaS | $1,100 | 3 weeks | 4 |
| Notion template pack | Digital product | $650 | 5 days | 1 |
| Chrome extension | Freemium tool | $400 | 2 weeks | 2 |
| Affiliate niche site | Content site | $150 | 6 weeks | 3 |

Total: ~$2,300/month. Total ongoing maintenance: ~10 hours/month.

---

## The Actual AI Tools I Use Daily

### Coding: Cursor + Claude 3.5 Sonnet
Cursor's Composer mode writes 70-80% of my boilerplate. I still write the architecture decisions, database schemas, and anything involving payments. Claude handles the repetitive CRUD, type definitions, and test scaffolding.

**Concrete example:** Built the Chrome extension's background script, content scripts, and popup UI in 6 hours. Would've taken 20+ without AI. The manifest v3 migration? Cursor did it in 45 minutes.

### Content: Custom GPT + Perplexity
I trained a GPT on my top 50 performing articles. It drafts outlines and first passes. Perplexity handles research with citations. I rewrite 60% of what the GPT produces—voice, examples, and the "I tried this and here's what happened" sections are mine.

### Design: v0.dev + Figma AI
v0 generates React components from screenshots. Figma AI creates variant sets from one design. I still do the final polish, spacing systems, and dark mode refinements.

### Automation: n8n (self-hosted)
Replaced Zapier entirely. Runs on a $6 DigitalOcean droplet. Handles:
- Stripe webhook → Notion database → email sequence
- GitHub releases → changelog generation → Twitter/LinkedIn posts
- Weekly competitor price checks → Google Sheets alert

Cost: $6/month vs $100+/month for Zapier at my volume.

---

## The Workflow That Actually Works

### 1. Validation Before Code (2 hours max)
```
1. Search Reddit/Twitter for "how do I [problem]" + "frustrated" + "pay for"
2. Check Ahrefs: KD < 20, volume > 500/month
3. Build waitlist landing page in v0 (30 min)
4. Post in 3 relevant communities
5. Need 50 emails or $500 in pre-sales before writing code
```

Saved me from building 4 products nobody wanted.

### 2. Build in Public, Ship Ugly
- Day 1-2: Database schema + auth + Stripe
- Day 3-5: Core feature (one thing only)
- Day 6: Landing page + docs
- Day 7: Launch to waitlist

The Chrome extension launched with zero settings, one keyboard shortcut, and a hardcoded API key. 47 people paid anyway.

### 3. Automate the Boring Stuff
Every product gets:
- Error tracking → Slack (Sentry free tier)
- Uptime monitoring (UptimeRobot free)
- Weekly revenue email (n8n + Stripe API)
- Monthly churn analysis (SQL query in Metabase)

---

## Where AI Still Fails Me (Honest Limitations)

**1. Architecture decisions that compound**
AI suggests React Query for everything. My SEO tool needed TanStack Query + SWR hybrid because of aggressive caching requirements. AI didn't catch the memory leak until production.

**2. Payment edge cases**
Stripe webhooks, proration, failed payment retries, trial conversion—AI hallucinates the flow. I write these by hand after losing $400 to a double-charge bug.

**3. SEO content that ranks**
The GPT writes "comprehensive guides." Google wants "I tested 12 tools and here's the spreadsheet." My affiliate site only ranked after I replaced 80% of AI content with original screenshots, data tables, and failure stories.

**4. Design systems**
v0 gives you components. It doesn't give you a design system. Spacing scale, color tokens, responsive breakpoints—I maintain these manually across 4 codebases.

---

## The Numbers That Matter

| Metric | Value |
|--------|-------|
| Total AI tool spend/month | $87 (Cursor Pro, Claude API, Perplexity Pro, v0) |
| Infrastructure spend/month | $34 (3 DO droplets, 2 Supabase projects, domain renewals) |
| Time invested (first 6 months) | ~300 hours |
| Time invested (months 7-12) | ~40 hours |
| Hourly rate (month 12) | ~$575/hr |
| Churn rate (SaaS) | 4.2% monthly |
| Refund rate | 1.8% |

---

## What I'd Do Differently

1. **Start with n8n, not Zapier** — Saved $1,200/year
2. **Build one distribution channel first** — I split across SEO, Twitter, Product Hunt, newsletter. SEO compounded; the rest were noise.
3. **Charge from day one** — Free users give bad feedback. Paying users tell you what's broken.
4. **Document the AI prompts that worked** — I lost 3 weeks re-figuring out the same prompting patterns.

---

## Starter Stack If You're Beginning Today

```
Code: Cursor ($20/mo) + Claude API (~$15/mo usage)
Content: Perplexity Pro ($20/mo) + custom GPT ($20/mo)
Design: v0.dev (free tier) + Figma free
Automation: n8n on $6 DO droplet
Database: Supabase free tier (2 projects)
Hosting: Vercel free + DO for workers
Analytics: Umami self-hosted (free)
Payments: Stripe (2.9% + 30¢)
```

Total fixed cost: ~$81/month before revenue.

---

## The Reality Check

This isn't passive. It's **deferred active work**. I front-loaded 300 hours to get to 10 hours/month. The "passive" part only exists because:
- I built systems, not just products
- I automated the repeatable decisions
- I accepted 4% monthly churn as the cost of not doing sales calls

If you want truly passive income, buy index funds. If you want leveraged income where code works while you sleep, this
