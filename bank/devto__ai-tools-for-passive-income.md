# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I've been experimenting with AI tools for side income since GPT-3's API opened up. Most attempts failed. Three stuck. Here's the unglamorous breakdown of what works, what the numbers look like, and where the time actually goes.

## The Three Streams

### 1. Niche Micro-SaaS: SEO Title Generator for Real Estate Agents

**Tool stack:** GPT-4 API, Next.js, Vercel, Stripe, Supabase  
**Monthly revenue:** $340–$520 (last 8 months)  
**Time to launch:** 3 weekends  
**Ongoing maintenance:** 2 hours/month

Real estate agents write 20–30 listing descriptions weekly. They hate the headline part. I built a tool that takes property address + features and spits back 15 SEO-optimized titles. Charges $19/month. 28 paying users currently.

The code is boring: a single API route that constructs a prompt with few-shot examples, calls GPT-4, parses the JSON response, returns to frontend. The hard part wasn't the AI—it was finding 28 real estate agents willing to pay. I cold-emailed 400 agents from public MLS rosters. 31 replied. 28 converted.

**Cost breakdown/month:**
- GPT-4 API: ~$12 (2,400 generations at ~$0.005 each)
- Vercel Pro: $20
- Supabase: $0 (free tier)
- Stripe fees: ~$18
- **Net: ~$290–$470**

### 2. Digital Product Pack: Notion Templates for Technical Writers

**Tool stack:** Notion, Gumroad, Midjourney (cover art), ChatGPT (copy)  
**Lifetime revenue:** $4,200 (14 months)  
**Time to create:** 2 weeks (evenings)  
**Ongoing maintenance:** 30 minutes/quarter

I spent 6 years as a technical writer. I know the pain points: API doc templates, release note frameworks, style guide starters, onboarding checklists. Packaged 12 templates into a $27 bundle. 156 sales total.

Midjourney generated the cover art ($30 for 200 generations, used 12). ChatGPT wrote the Gumroad description and email sequence—I fed it my outline and iterated 4 times. The templates themselves are pure Notion; no code.

**Traffic sources (last 90 days):**
- Organic search (long-tail: "technical writer notion template api documentation"): 62%
- Gumroad marketplace: 23%
- Referrals from a technical writing Discord I'm in: 15%

### 3. Affiliate Content Site: AI Tool Comparisons for Developers

**Tool stack:** Astro, Tailwind, Contentlayer, Vercel, Amazon Associates + SaaS affiliate programs  
**Monthly revenue:** $180–$310 (last 6 months)  
**Time to launch:** 4 weekends  
**Ongoing maintenance:** 4 hours/month (content updates)

Comparison pages: "Best AI Code Review Tools 2024," "GitHub Copilot vs Cursor vs Codeium," "Local LLM Setup Guide for Mac/Windows/Linux." Each page targets 3–5 commercial keywords. Monetized via affiliate links (Cursor: $10/ref, Codeium: $5/ref, various SaaS: 20–30% recurring).

**Content process:**
1. Ahrefs keyword research → find "vs" and "best" queries with KD < 15, volume > 200
2. Write outline in Notion
3. Use GPT-4 to draft each section (prompt includes: "write like a senior dev who's used all three tools daily for 6 months. include specific pain points. no marketing fluff.")
4. I edit heavily—usually rewrite 60–70%
5. Add screenshots I take myself (crucial for credibility)
6. Publish via Contentlayer → Vercel auto-deploy

**Traffic:** 4,200–6,800 sessions/month, 82% organic. Conversion rate on affiliate clicks: 3.4%.

## The Honest Limitation

**None of this is passive.**

The micro-SaaS needs Stripe dispute handling, occasional API version updates, feature requests from users who pay $19/month but expect enterprise support. The digital product needs quarterly updates when Notion changes their API or UI patterns. The affiliate site needs fresh screenshots every time a tool redesigns their dashboard—which happens quarterly for Cursor, monthly for Codeium.

I spend 6–8 hours/month maintaining all three. If I stop, revenue decays 15–20% per quarter. The "passive" part is that the *marginal cost* of each additional customer is near zero. The *fixed cost* is my ongoing attention.

## What I'd Do Differently

1. **Start with distribution, not product.** The micro-SaaS only worked because I had a cold-email system. The templates only sold because I already participated in the technical writing community. The affiliate site only ranks because I know technical SEO. Build the audience *first* or partner with someone who has it.

2. **Charge more, earlier.** The $19/month SaaS should be $49. Real estate agents spend $200–$500/month on leads. I left money on the table for 6 months testing $19.

3. **Automate the boring maintenance.** I still manually check Stripe disputes. Should've built a simple admin dashboard from day one. Same for affiliate link checking—I have a half-written script that scans for 404s. Finish it.

## Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| GPT-4 API | $12–$25 | Micro-SaaS generations |
| Ahrefs Lite | $99 | Keyword research (affiliate site) |
| Vercel Pro | $20 | Hosting (2 projects) |
| Gumroad | 10% + $0.30 | Digital product delivery |
| Midjourney | $10 | Cover art (occasional) |
| **Total** | **~$141–$154** | |

Revenue covers costs 4x over. But that's after 14 months of compounding. First 6 months net was negative $200.

## If You're Starting Today

Pick **one** stream. Not three. The micro-SaaS has highest ceiling but highest technical barrier. The digital product has lowest barrier but lowest ceiling. The affiliate site sits in middle—requires writing consistency and SEO patience.

Whichever you choose: build in public. Post progress
