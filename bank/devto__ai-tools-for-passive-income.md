# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've tested dozens of AI tools over the past two years. Most are toys. These three aren't.

## The Template Shop (Midjourney + Etsy)

**Monthly revenue: $340–$520**  
**Time investment: 4–6 hours/month after setup**

I sell Notion templates, Canva social media kits, and printable planners. Midjourney generates the visual assets. I spend Saturday mornings batching 20–30 designs, upscale them with Topaz Gigapixel ($99 one-time), list them on Etsy with SEO-optimized titles.

**The stack:**
- Midjourney ($30/month Pro plan)
- Topaz Gigapixel AI (one-time $99)
- Canva Pro ($120/year) for template assembly
- eRank ($9.99/month) for keyword research

**Honest trade-off:** Etsy takes 6.5% + $0.20 per listing + payment processing. You're building on rented land. Algorithm changes can cut traffic 40% overnight. I mitigate this by capturing emails via a free lead magnet (a 5-page planner sample) and moving buyers to my own Gumroad store.

## The Micro-SaaS (GPT-4 API + Bubble)

**Monthly revenue: $1,200–$1,800**  
**Time investment: 10–15 hours/month maintenance**

A niche tool that helps Etsy sellers write listing descriptions optimized for their specific category. Built on Bubble (no-code), powered by GPT-4 API with a fine-tuned prompt chain. 147 paying users at $12/month.

**Costs:**
- Bubble: $29/month (Personal plan)
- GPT-4 API: ~$180/month at current usage
- Stripe: 2.9% + $0.30
- Domain + email: ~$15/month

**Net margin: ~72%**

**Honest trade-off:** Bubble's performance ceiling is real. Page loads hit 3–4 seconds on complex workflows. Migrating to a coded stack (Next.js + Supabase) is on my Q3 roadmap but will cost 40–60 hours of dev time I don't have right now. Technical debt compounds silently.

## The Affiliate Comparison Site (Claude + Astro + Netlify)

**Monthly revenue: $890–$1,450** (highly variable)  
**Time investment: 8 hours/month content updates**

Static site comparing AI writing tools, image generators, and video editors. 42 pages. Built with Astro, deployed on Netlify (free tier). Content generated via Claude with a structured prompt system, then I edit heavily—fact-checking pricing, verifying feature claims, adding screenshots I capture myself.

**Traffic sources:** 78% organic search, 15% direct/brand, 7% referral.

**The prompt system (simplified):**
```
You are a technical reviewer. Compare [Tool A] vs [Tool B] for [specific use case].
Output: markdown table with pricing, key differentiators, ideal user, dealbreakers.
Tone: practitioner who has used both. No marketing fluff.
Include: "I tested this by [specific task]" statement.
```

**Honest trade-off:** Affiliate commissions drop without notice. One program cut rates from 30% to 15% recurring last quarter. Diversification across 12 programs helps, but you're always one email away from a 40% revenue haircut. I'm slowly adding sponsored placements ($200–$500/month per slot) to reduce dependency.

---

## What I'd Tell My Past Self

**Start with one.** I ran all three simultaneously for six months and burned out. The template shop paid for the SaaS development. The SaaS taught me API integration I used for the affiliate site. Sequence matters.

**Track real hourly rate.** Template shop: ~$85/hr. SaaS: ~$45/hr (lower because of dev debt). Affiliate site: ~$180/hr but highest variance. Your numbers will differ.

**Automate the boring, not the creative.** I use Zapier ($29/month) to auto-upload Etsy listings from Airtable, auto-send SaaS onboarding emails, auto-ping IndexNow when affiliate content updates. I still write every product description and review myself. AI generates structure; I inject judgment.

**The moat isn't the tool.** It's the distribution. Email list (2,800 subscribers), SEO rankings (47 keywords top 3), returning customers (31% repeat rate on templates). Tools are commodities. Attention assets compound.

---

## Starter Checklist (If You're Building Your First)

- [ ] Pick one model: digital product, micro-SaaS, or content/affiliate
- [ ] Validate with $50 in ads or 20 cold DMs to target users before building
- [ ] Set a hard launch deadline: 14 days max for v1
- [ ] Build in public—weekly updates on X/LinkedIn create accountability + early users
- [ ] Instrument everything: Stripe webhooks → Airtable → weekly dashboard
- [ ] Plan the "what if this goes to zero" scenario before you need it

---

The tools will change. The fundamentals—distribution, margins, honest evaluation—won't. Pick your lane, ship ugly v1, iterate in public, protect your downside.
