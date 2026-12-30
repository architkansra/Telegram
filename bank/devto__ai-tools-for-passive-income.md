# AI tools for passive income

# AI Tools for Passive Income: What Actually Worked for Me (and What Didn't)

I spent about eight months running small experiments combining AI tools with income-generating assets. None of them made me rich, but a few settled into genuinely low-maintenance revenue. Here's the honest breakdown of four approaches, the tools involved, and the one that quietly cost me more than it earned.

## What "Passive" Actually Means Here

Nothing in this list is zero-effort. What I mean by passive: after the initial build, the asset generates money without me doing the work each time. I still check dashboards, handle support emails, and refresh content periodically. Budget that time honestly or the numbers will disappoint you.

## Approach 1: Digital Products Built with AI Assistance

I sell small digital products — Notion templates, prompt packs, and short guides. AI's role was drafting and restructuring, not creating the final product.

Workflow I used:

1. I outlined the product manually in a doc. Structure, audience, outcome.
2. I used Claude to draft sections from bullet points, then rewrote heavily.
3. I generated cover images with Midjourney, resized in Canva.
4. I sold via Gumroad with a simple landing page on Carrd.

Numbers from a prompt-pack product: roughly 14 hours of work total, priced at $12, about 60 sales over several months. That's around $720 gross, minus platform fees and my Midjourney subscription amortized. Not life-changing, but the marginal cost per sale is zero.

The honest trade-off: the AI draft saved maybe 40% of writing time, but the product only sold because the underlying idea solved a real problem I'd personally hit. AI made execution faster; it didn't replace taste.

## Approach 2: A Micro-SaaS Wrapped Around an API

I built a tiny tool that wraps the OpenAI API to summarize long PDFs into structured notes. Stack: Next.js on Vercel, Stripe for billing, Clerk for auth, OpenAI API under the hood.

Cost structure that actually matters:

- Vercel hosting: free tier covered it initially
- OpenAI API: roughly $0.002–$0.008 per document depending on length
- Stripe: 2.9% + $0.30 per transaction

I priced at $9/month with a 5-document free tier. About 40 paying users at peak, then it settled around 22. Monthly profit hovered near $140 after API costs. The reason it settled lower: churn. Users would binge-summarize for a month, then cancel.

The hard lesson: when your product's value is consumed in batches, subscriptions fight you. A usage-based model would have fit better, but I didn't want the billing complexity.

## Approach 3: An Affiliate Content Site

I built a small niche site comparing developer tools. AI helped outline and draft, but I wrote every review's actual opinion by hand because affiliate sites that read as AI-generated get filtered out by search engines and readers alike.

Tools: Astro for the site, Plausible for analytics, Ahrefs for keyword research, Claude for first drafts I then rewrote.

Revenue: affiliate commissions, roughly $200–$400/month once it indexed. Slow to build — several months before meaningful traffic. This is the most passive of the four in ongoing effort, but it demands patience and a genuine point of view.

## Approach 4: Print-on-Demand (The One That Lost Money)

I tried AI-generated designs on Printful via Etsy. Designs were fine. Margins were not.

After Etsy fees, Printful base cost, and shipping absorbed by buyers, my cut was roughly $2–$4 per item. I sold about 30 items over a few months. Then a batch of returns and a design that technically infringed a brand style I hadn't caught wiped out the profit entirely.

Trade-off to state plainly: print-on-demand with AI designs is crowded, margins are thin, and IP risk is real. I don't recommend it unless you already have an audience.

## The Honest Limitation Across All Four

Every one of these assets decays. Templates get outdated, API pricing changes, affiliate programs restructure commission rates, search rankings shift. "Passive" income from these sources requires a maintenance budget — roughly 2–4 hours per month per asset to stay current. The ones I kept profitable were the ones where I scheduled that maintenance instead of pretending it didn't exist.

## What I'd Start With If I Were Beginning Again

If I were starting from zero, I'd pick one lane and go deep:

- **Existing expertise + writing skill** → digital products or affiliate content
- **Can ship code** → micro-SaaS with usage-based billing, not subscriptions
- **Strong visual taste** → templates and design assets, skipping print-on-demand

I'd avoid spreading across all four simultaneously. The cognitive overhead of four dashboards killed my momentum more than any single approach's flaws.

## Tools Referenced

- **Claude / OpenAI API** — drafting and product logic
- **Midjourney + Canva** — visuals
- **Gumroad + Carrd** — digital product sales and landing pages
- **Next.js + Vercel + Clerk + Stripe** — micro-SaaS stack
- **Astro + Plausible + Ahrefs** — content site
- **Printful + Etsy** — the one I'd skip

If you try any of this, start smaller than feels reasonable. My best returns came from the products I built in a weekend, not the ones I spent a month polishing.
