# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And What Nobody Tells You About Maintenance)

I've been experimenting with AI-assisted side projects since GPT-3's API opened up. Most tutorials promise you'll be rich in 30 days. Reality: my first meaningful payout took 8 months, and the "passive" part only kicked in after I stopped treating these like lottery tickets and started treating them like products.

Here's what actually worked, the tools I use daily, and the maintenance burden nobody mentions.

---

## Stream 1: Niche Micro-SaaS (Chrome Extension)

**What it does:** A productivity extension that summarizes Slack threads using GPT-4o-mini. Users highlight a conversation, right-click, get a 3-bullet summary.

**Stack:** Manifest V3, Firebase Auth, Stripe Billing, Vercel for the API proxy.

**Revenue:** $340/month after 14 months. 47 paying users at $8/month.

**AI tools in the loop:**
- **Cursor** for 80% of the TypeScript/React code. I still write the Stripe webhook handlers manually—webhook debugging with AI is a special kind of hell.
- **GPT-4o-mini** for the actual summarization prompt. Took 47 prompt iterations to stop hallucinating action items that don't exist.
- **GitHub Copilot** for the Chrome extension boilerplate (background scripts, content scripts, messaging).

**The hidden cost:** Chrome Web Store review cycles. My last update sat in review for 11 days. During that time, a Slack UI change broke the content script. Zero revenue protection.

---

## Stream 2: Digital Product Bundle (Notion Templates + AI Prompts)

**What it is:** A $29 one-time purchase: 12 Notion templates for freelance developers + 200 tested prompts for code review, API design, and debugging.

**Platform:** Gumroad (5% + $0.25 per sale) + ConvertKit for delivery.

**Revenue:** $1,200 total over 10 months. 48 sales. Conversion rate: 3.2% from email list.

**AI tools in the loop:**
- **Claude 3.5 Sonnet** for generating the initial prompt library. I fed it 50 real prompts I'd saved, asked for variations. Kept ~60%.
- **Midjourney v6** for template cover images. $30/month subscription. Took ~200 generations to get 12 consistent styles.
- **Notion AI** for cleaning up template documentation. Saved maybe 15 hours of writing.

**The honest limitation:** This isn't passive. Every macOS update breaks something in the Notion templates. I spend 2-3 hours/month fixing checkbox behaviors that changed. Gumroad doesn't auto-deliver updates to past buyers—I have to email them manually.

---

## Stream 3: Affiliate Content Site (Technical Comparisons)

**What it is:** A static site comparing hosting providers, CI/CD platforms, and monitoring tools for developers. 47 articles. Affiliate links to 12 programs.

**Stack:** Astro + Tailwind + Cloudflare Pages (free tier). Content in MDX.

**Revenue:** $180/month average over 6 months. Highly seasonal—Black Friday does 40% of annual revenue.

**AI tools in the loop:**
- **Perplexity Pro** for research. "Compare Railway vs Render vs Fly.io for Node.js apps with PostgreSQL, include pricing at 100k requests/month." Saves 3-4 hours per article.
- **Claude** for first drafts. I give it my outline, my voice examples, and the Perplexity research. It produces ~2,000 words. I rewrite 60%.
- **Custom GPT** trained on my published articles for internal linking suggestions.

**The trade-off nobody discusses:** Affiliate programs change terms quarterly. Railway cut their commission from $50 to $10 per referral last quarter. I had 12 articles featuring them. Updating all affiliate links took a full weekend. The "passive" site requires quarterly audits.

---

## My Actual Daily/Weekly Workflow

**Daily (15 min):**
- Check Stripe dashboard for failed payments (extension)
- Scan Gumroad for refund requests (templates)
- Check Cloudflare Analytics for traffic drops (affiliate site)

**Weekly (2 hours):**
- Run the extension's summarization prompt against 20 test threads to catch regressions
- Update one affiliate article with fresh pricing
- Answer 3-5 customer emails (mostly "how do I install this?")

**Monthly (4 hours):**
- Chrome Web Store policy compliance check
- Notion template compatibility test on latest browser versions
- Affiliate program terms review
- Rotate API keys, update dependencies

---

## Tools I Tried and Dropped

| Tool | Why I Dropped It |
|------|------------------|
| AutoGPT / BabyAGI | Spent $200 in API costs for zero usable output. Too much babysitting. |
| Jasper / Copy.ai | Generic output. Couldn't match technical depth my audience expects. |
| Zapier AI actions | Unreliable for Stripe → Notion → Email flows. Moved to custom webhooks. |
| Numerous.ai (Sheets + GPT) | Hit rate limits constantly. Switched to batch scripts with exponential backoff. |

---

## The Numbers That Matter

**Total monthly revenue (6-month average):** $620  
**Total monthly maintenance:** ~11 hours  
**Effective hourly rate:** ~$56/hour (and dropping as streams mature)  
**Upfront investment:** ~400 hours over 14 months before first $100/month  
**API costs/month:** ~$45 (GPT-4o-mini, Perplexity, Midjourney)

---

## What I'd Tell My Past Self

1. **Build for a specific person you can name.** My extension started as "for developers." It worked when I narrowed to "for senior devs who lead 3+ person teams and drown in Slack."

2. **Charge from day one.** Free users give feedback that optimizes for free users. Paying users tell you what's worth paying for.

3. **Document your prompts like code.** Version control them. Test them. My prompt library is a JSON file with test cases and expected outputs. When GPT-4o-mini dropped, I ran 200 test cases in 10 minutes and knew exactly what broke.

4. **Expect 10x the maintenance you think.** The "passive" in passive income is a lie for the first 18-
