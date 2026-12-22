# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Actually Pay Rent

I used to think passive income meant writing an ebook once and watching sales roll in forever. Turns out the "passive" part only kicks in after you've done an ungodly amount of active work upfront—and you keep doing maintenance work forever.

After two years of experimenting with AI tools across different side projects, I've settled on three streams that collectively bring in $2,800–$3,500 monthly. None are truly hands-off. All required real skills I already had. Here's the breakdown.

---

## Stream 1: Niche Micro-SaaS Tools ($1,400–$1,800/mo)

**What it is:** Tiny, single-purpose web apps that solve one specific problem for a specific audience. Think: "JSON to TypeScript interface converter for React developers" or "Shopify product CSV validator for dropshippers."

**My stack:**
- **Cursor** for 80% of the coding (I still write the architecture, auth, and payment logic)
- **Vercel** for hosting ($0–$20/mo depending on traffic)
- **Stripe** for billing (2.9% + 30¢ per transaction)
- **PostHog** for analytics (free tier covers me)
- **Resend** for transactional emails (free up to 3k/mo)

**The one that works:** A $9/mo tool that helps indie game developers convert Tiled map editor exports into Phaser 3 tilemap data. 180 paying users. Built in three weekends. Churn sits at 4% monthly.

**The one that failed:** An AI-powered SEO meta tag generator. Built in two weeks. Zero paying users after three months. Turns out SEO agencies already have internal tools for this, and solo creators don't want another subscription.

**Hard numbers:**
- Development time per tool: 20–40 hours
- Time to first paying customer: 2–8 weeks (organic search + Reddit/Dev.to posts)
- Monthly maintenance: 2–3 hours (dependency updates, support emails, Stripe dashboard review)
- Profit margin after costs: ~85%

**The catch:** You need to already know how to build and deploy web apps. AI writes boilerplate fast, but it hallucinates API integrations, creates subtle security holes, and produces unmaintainable spaghetti if you don't guide it. I spend 30% of my time cleaning up Cursor's "helpful" suggestions.

---

## Stream 2: Technical Template Packs ($600–$900/mo)

**What it is:** Curated, opinionated starter kits for specific tech stacks. Not "React boilerplate"—that's saturated. Instead: "React + Tailwind + Supabase + Stripe + Playwright testing configured for B2B SaaS with team billing."

**My process:**
1. Build a real project using the stack
2. Strip it down to the essentials
3. Document every decision in a `DECISIONS.md` file
4. Add a 30-minute Loom walkthrough
5. Sell on Gumroad (10% + processing fees)

**Top seller:** "Production-Ready Next.js 14 + Supabase + Stripe Billing Template" — $49, ~35 sales/month. Built from a client project I'd already delivered.

**Flop:** "AI-Powered Content Pipeline with LangChain + Pinecone" — $79, 4 sales total. Too niche, too fragile, documentation burden too high.

**Hard numbers:**
- Creation time: 15–25 hours (mostly documentation and cleanup)
- Update cycle: Every 2–3 months when major deps change (Next.js, Supabase client)
- Support load: 2–3 emails/week, mostly "how do I add X?"
- Refund rate: <1% (clear demo video sets expectations)

**The catch:** Template rot is real. Next.js 13→14 broke my auth patterns. Supabase changed their client API. I spend ~8 hours quarterly updating each template or it becomes unsellable within six months. Buyers expect "buy once, update forever"—that's a commitment, not a feature.

---

## Stream 3: Automated Content Site Portfolio ($800–$1,000/mo)

**What it is:** Three niche sites (developer tools comparisons, homelab tutorials, mechanical keyboard guides) monetized via affiliate links and display ads. Content is 70% AI-assisted, 30% human-edited.

**My pipeline:**
- **Keywords:** Ahrefs ($129/mo) + manual validation
- **Outlines:** Custom GPT prompt that takes a keyword, pulls top 10 SERP results, outputs structured outline with H2s, target word count, and internal link opportunities
- **Drafting:** Claude 3.5 Sonnet via API (costs ~$0.15/article)
- **Editing:** Me. Every article. No exceptions.
- **Publishing:** Astro + Markdown + Cloudflare Pages (free)
- **Images:** Midjourney for hero images ($10/mo), screenshots I take myself

**Traffic sources:** 85% organic search, 10% direct/brand, 5% referral.

**Revenue breakdown:**
- Display ads (Mediavine): $300–$400/mo (requires 50k sessions/mo)
- Affiliate (Amazon Associates, specialized programs): $500–$600/mo

**Hard numbers:**
- Articles published: ~12/mo across three sites
- Cost per published article: ~$2.50 (API + image gen + my time valued at $0)
- Time per article: 45 min editing + 15 min publishing
- Time to first $100/mo from a new site: 8–12 months
- Articles that actually rank: ~40% (the rest get <10 visits/mo)

**The catch:** Google's helpful content updates killed two of my earlier sites. Recovery took 14 months. I now treat every article as if a human reviewer will read it—because eventually, one will. The "set and forget" fantasy is a trap. I still rewrite intros, verify code snippets run, and add original screenshots. AI drafts the skeleton; I add the soul.

---

## The Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Cursor Pro | $20 | Code generation, refactoring, debugging |
| Claude API | ~$15 | Content drafting, outline generation |
| Ahrefs | $129 | Keyword research, competitor analysis |
| Midjourney | $10 | Hero images for content sites |
| Gumroad | 10% + fees | Template sales |
| Stripe | 2.9% + 30¢ | SaaS billing |
| Vercel Pro | $20 |
