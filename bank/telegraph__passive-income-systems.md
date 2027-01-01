# Passive income systems

# The Passive Income System That Actually Paid My Mortgage (And the Part Nobody Talks About)

I built my first system in 2018. It was a $29 PDF guide on setting up email automation for Etsy sellers. Took me three weekends to write, design in Canva, and hook up to Gumroad with a ConvertKit sequence. First month: $47. Second month: $312. By month six it cleared $2,100 with zero additional work.

That was the hook. The reality is messier.

## What "Passive" Actually Means in Practice

Passive income isn't passive. It's front-loaded active work that creates an asset. The asset generates revenue without your daily presence. But the asset degrades. Links rot. Platforms change algorithms. Competitors copy. Markets saturate.

My Etsy guide stopped selling in month eighteen when Etsy changed their API and broke half my screenshots. Revenue dropped 90% in six weeks. I had to rebuild it — new screenshots, updated workflows, re-recorded Loom videos. Two weekends of work. Revenue recovered to $1,400/month.

That's the cycle. Build → earn → decay → maintain → earn.

## The Three Systems That Survived Five Years

### 1. Micro-SaaS: Invoice Template Generator

Built a simple React app that generates professional invoices as PDFs. Stripe for payments, Supabase for auth/database, Vercel for hosting. Total build time: four weeks of evenings. $19/month or $149/year.

**Numbers after 3.5 years:**
- 340 active subscribers
- $4,860 MRR
- 3.2% monthly churn
- 4 hours/month maintenance (mostly Stripe disputes and dependency updates)

**The stack that matters:** Next.js + Tailwind + Stripe Billing + Supabase + Resend for transactional email. No custom backend. Every custom backend I've built became technical debt within eighteen months.

### 2. Digital Product Ladder: Notion Templates

Started with a $12 "Content Calendar" template. Added a $27 "Project Dashboard." Then a $67 "Business OS" bundle. Cross-sell rate: 23% of calendar buyers upgrade within 60 days.

**Distribution:** 70% organic search (long-tail keywords like "notion content calendar template free alternative"), 20% newsletter, 10% Gumroad discover.

**Maintenance:** Quarterly updates when Notion releases features that break formulas. One afternoon per quarter. I use a changelog page in each template so buyers self-serve updates.

### 3. Affiliate Content Cluster: Email Marketing Tools

Twelve comparison articles targeting "best email marketing for [niche]" — creators, ecommerce, agencies, nonprofits, etc. Each article: 3,000+ words, actual screenshots from my accounts, conversion data from my own campaigns.

**Revenue:** $2,100–$3,400/month depending on seasonal promo cycles (Black Friday, New Year).

**The moat:** I actually use these tools. Screenshots show my real dashboards. Readers can tell. AI-generated roundups don't have ConvertKit sequence screenshots with my actual open rates.

## The System Architecture That Connects Them

```
Traffic → Lead Magnet → Email Sequence → Product Pitch → Purchase → Onboarding → Upsell → Retention
```

**Traffic sources (ranked by ROI):**
1. SEO content (compound interest, zero marginal cost)
2. Newsletter sponsorships ($200–$500 per issue, 15–25% conversion to lead magnet)
3. Twitter threads repurposed to LinkedIn (same content, different audience)
4. YouTube shorts driving to newsletter (low effort, high volume, low quality leads)

**Lead magnets that converted >8%:**
- "5 email automations that print money while you sleep" (PDF + Notion duplicate)
- "Notion formula cheat sheet" (one-page PDF)
- "Stripe webhook debugging checklist" (developers love checklists)

**Email sequence:** 7 emails over 14 days. Day 1: deliver lead magnet. Day 3: case study. Day 5: objection handling. Day 7: soft pitch. Day 10: FAQ. Day 12: hard pitch with deadline. Day 14: "still interested?" 

Open rates: 42% → 38% → 35% → 31% → 28% → 24% → 22%. Conversion: 3.8% of subscribers buy something within 60 days.

## The Honest Limitation

**Platform risk is real and uninsurable.**

Gumroad could change fees (they did, from 3.5% + $0.30 to 10% flat). ConvertKit could get acquired (they did, by private equity). Notion could kill API access (they haven't, but Roam Research did). Stripe could ban your account (happened to a friend selling "high-risk" info products — $47k frozen for 120 days).

I mitigate this three ways:
1. **Own the customer relationship** — every buyer gets added to my ConvertKit list *and* exported to CSV weekly. I own the email addresses.
2. **Diversify payment rails** — Stripe + Paddle + Lemon Squeezy. Three accounts, three payout schedules.
3. **Build on open standards** — Notion templates are just JSON. Micro-SaaS runs on standard React/Node. No proprietary lock-in.

But the hard truth: if Stripe, ConvertKit, and Notion all died tomorrow, I'd lose 80% of revenue overnight. Rebuilding would take 6–12 months. That's the risk nobody tweets about.

## The Maintenance Schedule That Keeps It Running

**Weekly (30 minutes):**
- Check Stripe dashboard for failed payments
- Reply to support emails (2–3/week average)
- Scan analytics for traffic drops >20%

**Monthly (2 hours):**
- Update dependencies (npm audit fix)
- Refresh one SEO article with new screenshots/data
- Review churned customers — email exit survey, win back 15%

**Quarterly (half day):**
- Full product audit: does every feature still work?
- Pricing review: test 10% increase on new visitors
- Backup verification: restore Gumroad/Notion exports to local drive

**Annually (weekend):**
- Rebuild one product from scratch (this year: Invoice Generator v2 with better PDF rendering)
- Tax structure review with CPA
- Decide what to kill (sunset the $12 calendar template, fold
