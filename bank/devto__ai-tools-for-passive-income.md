# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most "passive income with AI" content is fantasy. Here's what actually worked for me, the numbers behind each stream, and where the real work hides.

## The Three Streams

### 1. Niche Micro-SaaS: SEO Title Generator ($340/mo)

**What it does:** Generates click-worthy, keyword-optimized titles for blog posts. Users paste a topic + target keyword, get 20 variations scored by predicted CTR.

**Stack:** Next.js + Vercel + Supabase + OpenAI API (gpt-4o-mini) + Stripe

**Build time:** 3 weekends (≈40 hours)

**Costs/month:**
- Vercel Pro: $20
- Supabase Pro: $25
- OpenAI API: ~$12 (≈40K requests)
- Stripe: 2.9% + 30¢ per transaction
- Domain: $12/year amortized
- **Total: ~$58/mo**

**Revenue:** 68 paying users × $5/mo = $340/mo
**Net: ~$282/mo**

**The honest part:** Churn is 8% monthly. I spend 2-3 hours/week on support emails, feature requests, and cancelling stuck subscriptions. Not passive. *Maintenance* income.

**Key technical decision:** Used structured outputs with a strict JSON schema for title variations. Cut hallucination rate from ~15% to <1%. The schema:

```json
{
  "titles": [
    {
      "title": "string",
      "score": "number (0-100)",
      "angle": "string (how-to, listicle, question, controversial, etc.)"
    }
  ]
}
```

### 2. Digital Product Pack: Notion Templates for Agency Owners ($1,200/mo)

**What it is:** 12 Notion templates (client onboarding, project tracking, invoice automation, retainer dashboards) sold as a $47 bundle.

**AI's role:** 
- Drafted all template structures via Claude 3.5 Sonnet (prompts like "Create a Notion database schema for tracking 20+ client retainers with rollup fields for utilization rate")
- Wrote the 40-page user guide
- Generated 50+ marketing angles for Gumroad description
- Built the email sequence (7 emails) in one sitting

**Build time:** 2 weeks evenings (≈30 hours)

**Costs/month:**
- Gumroad: 10% + processing fees
- ConvertKit (up to 1K subs): $29
- Notion: free tier
- **Total: ~$35/mo + 10% revenue share**

**Revenue:** ~28 bundles/mo × $47 = $1,316/mo
**Net: ~$1,150/mo**

**The honest part:** Sales spike when I post on LinkedIn (≈2x baseline). Zero organic search traffic. If I stop posting, revenue drops 60% in 3 weeks. This is *audience-dependent* income, not passive.

**What I'd do differently:** Build an affiliate program earlier. 30% of sales now come from 3 affiliates I recruited manually.

### 3. API Wrapper: Competitor Keyword Gap Analysis ($890/mo)

**What it does:** Agencies paste their domain + 3 competitors. Returns keywords competitors rank for that they don't, filtered by difficulty ≤30, volume ≥500, commercial intent.

**Stack:** FastAPI on Railway + PostgreSQL + DataForSEO API + OpenAI for intent classification

**Build time:** 5 weekends (≈60 hours)

**Costs/month:**
- Railway: $15
- DataForSEO: $200 (pay-per-call, ~50K calls/mo)
- OpenAI: $8
- PostgreSQL (managed): $15
- **Total: ~$238/mo**

**Revenue:** 22 agencies × $47/mo + 4 enterprise × $197/mo = $1,828/mo
**Net: ~$1,590/mo**

**The honest part:** DataForSEO rate limits bite. At 22 customers, I'm at 85% of my plan. Next tier is $500/mo. Scaling requires either price increase or caching layer (Redis + background jobs). Currently handling this manually—run fresh reports Mon/Wed/Fri via cron.

**Technical detail that saved me:** Cached DataForSEO responses for 14 days in PostgreSQL with a `last_checked` timestamp. Cut API costs 60%. The query:

```sql
SELECT * FROM keyword_gaps 
WHERE user_id = $1 
AND last_checked > NOW() - INTERVAL '14 days'
AND difficulty <= 30 
AND volume >= 500;
```

## The Real Numbers (12-Month Rolling)

| Stream | Gross Revenue | Costs | Net | Hours/Month Maintenance |
|--------|--------------|-------|-----|------------------------|
| Micro-SaaS | $340 | $58 | $282 | 8-12 |
| Templates | $1,316 | $167* | $1,149 | 4-6 |
| API Wrapper | $1,828 | $238 | $1,590 | 6-10 |
| **Total** | **$3,484** | **$463** | **$3,021** | **18-28** |

*Includes 10% Gumroad fee

**Total build investment:** ~130 hours over 6 months
**Current hourly rate (net/maintenance):** ~$110-170/hr

## What Nobody Tells You About "AI Passive Income"

### 1. The API Cost Curve Is Non-Linear
gpt-4o-mini is cheap until you hit 1M tokens/day. Then you're optimizing prompts, caching aggressively, or switching to fine-tuned smaller models. My title generator uses 120 tokens/request. At 40K requests/mo, that's 4.8M tokens. Still in the cheap zone. The API wrapper uses DataForSEO, not OpenAI, for the heavy lifting—intent classification is only 200 tokens/report.

### 2. Distribution > Product
The template pack outsells the SaaS 4:1 despite 1/3 the build time. Why? I had 2,400 LinkedIn followers in the agency niche before launch. The SaaS has zero audience—relies on
