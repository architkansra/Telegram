# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been testing AI tools for income generation for about two years. Most of what gets sold as "passive income with AI" is either a scam or requires way more work than advertised. Here's what actually worked for me, the numbers behind each stream, and where I'm still losing time.

---

## The Three Streams

### 1. Micro-SaaS Tools Built with Cursor + Vercel

**Monthly revenue:** $340–$520 (varies by season)  
**Time to first dollar:** 6 weeks  
**Current maintenance:** 3–4 hours/month

I build tiny tools that solve one specific problem for a niche audience. Not "AI content generator" — that market is saturated. Instead:

- **Schema Markup Generator for Local Businesses** — $12/month, 47 paying users. Built in a weekend with Cursor. Handles the 15 most common local business schema types. Charges via Stripe, deployed on Vercel's hobby plan ($0).
- **CSV-to-JSON Converter with Field Mapping** — $9/month, 31 users. Targets non-technical marketers who get data dumps from clients. The "field mapping" feature is the only reason people pay instead of using free online converters.
- **UTM Link Builder with Campaign Templates** — $7/month, 58 users. Agencies buy seats for their junior staff.

**Stack:** Next.js + Supabase (auth + database) + Stripe + Vercel. Total infrastructure cost: $23/month.

**The part nobody mentions:** Cursor writes 80% of the code, but I still spend 60% of my time on *distribution*. Cold emailing directory owners, writing comparison articles, answering support tickets. The code is the easy part.

---

### 2. Digital Asset Packs Sold on Gumroad

**Monthly revenue:** $180–$290  
**Time to first dollar:** 11 days  
**Current maintenance:** 2 hours/month (mostly customer emails)

I create prompt libraries and Notion templates for specific professional use cases. Not "1000 ChatGPT prompts" — that sells for $7 and gets refunded. Instead:

- **Technical SEO Audit Prompt Pack** — $29, 142 sales lifetime. 47 prompts covering crawl budget, indexation, Core Web Vitals, international SEO. Each prompt includes example output and "when to use this" notes.
- **Freelance Proposal System (Notion + Prompts)** — $39, 89 sales. Template database + 12 prompts for discovery calls, scope definition, pricing, contract clauses.
- **Local SEO Client Onboarding Kit** — $24, 67 sales. Checklist template, email sequences, questionnaire prompts, reporting dashboard template.

**Creation process:** I solve the problem for a real client first, then productize the deliverables. The Technical SEO pack came from auditing 12 client sites. The Freelance system came from my own proposal process refined over 3 years.

**Tools:** Notion for templates, ChatGPT/Claude for prompt refinement, Gumroad for delivery. No custom code.

**Honest limitation:** Gumroad takes 10% + $0.30 per sale. On a $29 product, that's $3.20 gone per transaction. I've considered moving to Lemon Squeezy (5% + $0.50) or self-hosting with Stripe, but the migration effort hasn't been worth it yet.

---

### 3. Affiliate Commissions from AI Tool Reviews

**Monthly revenue:** $90–$210 (highly variable)  
**Time to first dollar:** 4 months  
**Current maintenance:** 5–6 hours/month

I write deep-dive comparisons of AI tools for specific workflows. Not "best AI writers" — that's SEO suicide. Instead:

- **"Cursor vs. Copilot vs. Codeium for React Development"** — 3,400 words, screenshots of actual outputs, pricing breakdown per team size. Ranks #3 for "cursor vs copilot react." Drives ~$40/month in Cursor Pro referrals.
- **"Notion AI vs. Custom GPT for Client Reporting"** — 2,800 words. Real example reports from both. Ranks #1 for the long-tail query. $25–$60/month from Notion affiliate program.
- **"Supabase vs. Firebase for AI App Backends"** — Technical comparison with load test numbers. $15–$30/month.

**Content strategy:** I only review tools I use in the other two income streams. The screenshots are real. The complaints are real (Cursor's tab completion still hallucinates imports; Notion AI can't reference database properties).

**Traffic source:** 90% organic search. Zero social media promotion. I target keywords with 50–200 monthly searches where the top results are listicles from sites that clearly never used the tools.

---

## The Tools I Actually Pay For

| Tool | Monthly Cost | Use Case |
|------|-------------|----------|
| Cursor Pro | $20 | Writing all SaaS code |
| Claude Pro | $20 | Prompt engineering, content outlines |
| Supabase Pro | $25 | Database + auth for 3 micro-SaaS |
| Vercel Pro | $20 | Deployments, edge functions |
| Gumroad | $0 (rev share) | Digital product delivery |
| Ahrefs Lite | $99 | Keyword research for affiliate content |
| ConvertKit | $29 | Email list for product launches |

**Total monthly tool spend:** $213  
**Combined monthly revenue:** $610–$1,020  
**Net:** $397–$807

---

## Where This Model Breaks

**1. Platform risk is real.** Gumroad could change fees. Vercel could kill the hobby tier. Cursor could get acquired and change pricing. I mitigate by owning the customer relationship (email list, 1,200 subscribers) and keeping code portable.

**2. The "passive" label is misleading.** Month 1: 40 hours/week. Month 6: 15 hours/week. Month 18: 8–10 hours/week. It compounds, but the front-loaded work is intense. If you need money *this month*, this isn't it.

**3. Affiliate income is the least stable.** Algorithm updates, program terminations, cookie duration changes. I treat it as bonus, not foundation.

**4. Support doesn't scale linearly.** The Schema Markup Generator gets 2–3 support emails/week. Most are "how do I add this to WordPress?" — not bugs, just implementation questions. I've started recording Loom walkthroughs, but it's still time.

---

## If You're Starting From Zero

**Week 1–2:** Pick one problem you
