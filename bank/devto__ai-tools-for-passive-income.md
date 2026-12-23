# AI tools for passive income

# Building Passive Income Streams with AI Tools: What Actually Worked for Me

I've spent the last two years experimenting with AI tools to build income streams that don't require my constant attention. Most attempts failed. Three succeeded. Here's the breakdown.

## The Three That Worked

### 1. Digital Templates on Gumroad (Midjourney + Notion)

**Monthly revenue:** $340–$520  
**Time to first sale:** 11 days  
**Ongoing maintenance:** ~2 hours/month

I create Notion templates for specific niches—content calendars for podcasters, client onboarding workflows for freelancers, SEO checklists for agencies. Midjourney generates the cover art and internal illustrations. I use a consistent prompt structure:

```
/imagine clean minimalist Notion template cover, [niche] theme, soft pastel color palette, professional, 16:9 --v 6 --ar 16:9
```

Each template takes 4–6 hours to build properly. I've published 12 templates; 4 generate consistent sales. The others sit at zero.

**The honest limitation:** Gumroad takes 10% + payment processing. On a $15 template, I net $12.50. You need volume. I only hit consistent income after template #8.

### 2. Micro-SaaS Chrome Extensions (Cursor + GPT-4)

**Monthly revenue:** $180–$290  
**Time to first paying user:** 3 weeks  
**Ongoing maintenance:** ~5 hours/month (mostly support tickets)

I built two extensions that solve specific workflow pains:

1. **Auto-formatter for Notion exports** — strips messy HTML, preserves structure, outputs clean Markdown. 47 paying users at $3/month.
2. **LinkedIn comment templates** — saves 20 proven templates, inserts with one click. 31 users at $4/month.

Cursor (the AI-first IDE) wrote 80% of the boilerplate. I handled the Chrome extension manifest V3 migration, OAuth flows, and the Stripe integration manually.

**The honest limitation:** Chrome Web Store review takes 3–14 days. One rejection cost me two weeks. Extensions break when platforms update their DOM. I spend ~3 hours/month fixing selectors.

### 3. Affiliate Comparison Pages (Claude + Astro)

**Monthly revenue:** $420–$680 (highly variable)  
**Time to first commission:** 6 weeks  
**Ongoing maintenance:** ~8 hours/month (content updates, link checks)

I built a static site comparing project management tools for creative agencies. Each page targets a long-tail keyword: "best project management software for video production teams," "asana vs clickup for design agencies 2024," etc.

Claude writes the comparison tables and feature breakdowns. I verify every claim against current pricing pages. Astro generates static HTML—cheap hosting, fast loads, no database.

**The honest limitation:** Affiliate programs change terms without notice. One program dropped from 30% to 15% recurring commission overnight. I lost $180/month. Diversification across 8+ programs is mandatory.

---

## My Tool Stack (What I Actually Pay For)

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Cursor Pro | $20 | Code generation, refactoring |
| Claude Pro | $20 | Long-form content, analysis |
| Midjourney | $30 | Template covers, social assets |
| Gumroad | 10% + fees | Digital product delivery |
| Stripe | 2.9% + 30¢ | SaaS subscriptions |
| Vercel Pro | $20 | Static site hosting |
| Ahrefs Lite | $99 | Keyword research |

**Total fixed costs:** ~$189/month  
**Average monthly net:** $940–$1,490

---

## The Workflow That Keeps It Passive

**Week 1 of each month (2–3 hours):**
- Check Stripe/Gumroad dashboards for anomalies
- Run broken link checker on affiliate site
- Review Chrome extension error logs in Sentry

**Week 2 (1 hour):**
- Update one template based on customer feedback
- Refresh one comparison table with current pricing

**Weeks 3–4:** Zero required work unless something breaks.

---

## What I'd Tell My Past Self

1. **Start with one channel.** I tried five simultaneously. The three that worked got attention only after I killed the other two.

2. **Charge from day one.** Free users don't validate willingness to pay. My first template was free—500 downloads, $0. Second template at $12—47 sales in month one.

3. **Automate the boring parts, not the creative parts.** Cursor writes my `package.json` and TypeScript interfaces. I write the value prop and positioning.

4. **Expect 6–8 weeks before first dollar.** The affiliate site took 6 weeks to index. The first extension took 3 weeks to get a paying user. Plan for this gap.

---

## The Real Trade-Off

This isn't truly passive. It's **front-loaded active work** that becomes low-maintenance later. The first 6 months required 15–20 hours/week. Now it's 8–12 hours/month.

If you need money next month, this path doesn't work. If you can invest 6 months of evenings and weekends, the math compounds.

---

*Built with Cursor, written with Claude, illustrated with Midjourney. Hosted on Vercel. No sponsorships, no affiliate links in this article.*
