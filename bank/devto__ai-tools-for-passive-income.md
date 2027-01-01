# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most attempts failed. Three stuck. Here's the unvarnished breakdown of what works, what the numbers look like, and where the grind actually lives.

---

## The Three Streams

### 1. Niche Micro-SaaS: PDF Form Filler for Insurance Adjusters
**Monthly revenue:** $2,100–$2,800  
**Time invested upfront:** 6 weeks (nights/weekends)  
**Ongoing maintenance:** 2–3 hours/month

Insurance adjusters drown in PDF forms. State-specific, carrier-specific, hundreds of variations. I built a wrapper around GPT-4Vision + pdfplumber that extracts form fields, maps them to a standardized schema, and auto-populates from claim data exports.

**Stack:** FastAPI, PostgreSQL, React, hosted on Railway ($20/month). Stripe for billing.  
**Customer acquisition:** Cold emailed 200 independent adjusting firms. 14 replied. 6 became paying customers at $299/month/seat.  
**Churn:** 2 customers in 14 months. Both switched to Guidewire enterprise contracts.

**The catch:** Every state regulation change breaks field mappings. I spend one Saturday per quarter updating the schema. Can't fully automate that—legal language is too ambiguous.

---

### 2. Automated Content Site: Vintage Watch Repair Guides
**Monthly revenue:** $400–$900 (highly seasonal, peaks in November)  
**Time invested upfront:** 3 weeks  
**Ongoing maintenance:** 4 hours/month

I scraped 1,200 public domain watch repair manuals (pre-1970, copyright expired), used GPT-4 to restructure them into search-optimized guides with parts cross-references, and published to a static Astro site on Cloudflare Pages (free tier).

**Traffic source:** 87% organic search. Target long-tail: "omega seamaster 1968 crown replacement," "valjoux 7750 service manual pdf."  
**Monetization:** Amazon Associates (watch parts/tools), AdSense, one digital product ($27 "Watchmaker's Parts Cross-Reference Database" — sells 3–8/month).

**The catch:** Google's helpful content updates crushed two competitor sites doing similar things. Mine survived because every guide includes original photos I took disassembling my own movements. AI can't generate those. That moat cost me 40 hours at a watchmaker's bench.

---

### 3. Template Marketplace: Notion Systems for Creative Agencies
**Monthly revenue:** $1,500–$3,200  
**Time invested upfront:** 10 weeks  
**Ongoing maintenance:** 6 hours/month (support + new templates)

Creative agencies run on chaotic Notion workspaces. I built 12 opinionated systems: resource planning, client onboarding, creative review cycles, retainer tracking. Each template includes pre-built databases, formulas, and automations (via Make.com webhooks).

**Distribution:** Gumroad + my own email list (2,400 subscribers). Launched each template to the list first, then public.  
**Pricing:** $49–$149 per template. Bundle at $299. 60% of revenue comes from the bundle.  
**Support load:** 15–20 emails/week. Mostly "how do I customize this formula?" I record Loom replies—scales better than text.

**The catch:** Notion changes their API or formula syntax twice a year. Every change breaks 3–4 templates. I've automated regression testing with Playwright, but formula logic still needs manual verification.

---

## Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| GPT-4 API | ~$180 | Core logic for all three products |
| Railway | $20 | SaaS hosting |
| Make.com | $29 | Template automations |
| Ahrefs | $99 | Keyword research (content site) |
| ConvertKit | $45 | Email list (template biz) |
| Loom | $15 | Support videos |
| **Total** | **~$388** | |

Everything else runs on free tiers: Cloudflare Pages, GitHub Actions, PostgreSQL (Supabase free), Stripe (percentage only).

---

## The Honest Math

**Combined monthly revenue:** $4,000–$6,900  
**Combined monthly costs:** ~$388 + 12–15 hours maintenance  
**Effective hourly rate (maintenance only):** $250–$500/hr

But that ignores the 19 weeks of upfront work. Amortized over 18 months: **~$65/hr**. Not passive. *Deferred active work.*

The "passive" label is marketing. What these actually are: **high-leverage assets**. You front-load the labor, then collect while you sleep—until something breaks. Something always breaks.

---

## What I'd Do Differently

1. **Start with distribution, not product.** The template business only worked because I spent 8 months writing a weekly newsletter about agency operations *before* launching. The SaaS only worked because I had adjusting contacts from a previous job. The content site was pure SEO luck—I'd never build another without an audience first.

2. **Charge more, support less.** My first SaaS tier was $99/month. Support volume was 4x higher than at $299. Price filters for customers who read docs.

3. **Automate the boring breaks.** I built a monitoring script that pings the SaaS API every 5 minutes and alerts me via PagerDuty when field extraction confidence drops below 0.82. Caught 3 carrier form changes before customers noticed. Worth the 6 hours to build.

---

## One Limitation I Haven't Solved

**Platform risk is real and uninsurable.**

- Notion could change their template sharing policy tomorrow.
- Google could deindex the content site with one algorithm update.
- A carrier could build the PDF filler in-house and mandate it.

I mitigate by owning the customer relationship (email list, direct Stripe subscriptions) and keeping each stream under 40% of total revenue. But I can't eliminate it. No one can.

---

## If You're Starting Today

Pick **one** stream. Not three. The context-switching tax is brutal.

- **Technical builder?** Micro-SaaS. Pick a boring industry you have access to. Solve one painful, repetitive document workflow.
- **Writer/researcher?** Content site. Pick a niche with expensive physical products and deep public-domain knowledge. Add original media (photos, diagrams, video) that AI can't replicate.
- **Systems thinker?** T
