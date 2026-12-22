# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Run While I Sleep

I've spent the last eighteen months testing every AI tool that promises "passive income." Most are garbage. Three actually work. Here's the unvarnished breakdown of what I built, what it costs, and what nobody tells you about maintenance.

## The Three Streams

### 1. AI-Generated Print-on-Demand Designs (Midjourney + Printful)

**Monthly revenue:** $340–$520 (varies by season)  
**Time invested upfront:** 40 hours over two weeks  
**Ongoing maintenance:** 2–3 hours/month

**The stack:**
- Midjourney ($30/month Pro plan) for design generation
- Canva Pro ($12.99/month) for text overlay and formatting
- Printful (free, they take ~$18/base tee) fulfillment
- Shopify Basic ($39/month) storefront

**My actual process:**
1. Research niches using Erank ($9.99/month) — look for search volume >500/month, competition <50
2. Generate 200+ designs in Midjourney using prompts like: `minimalist line art [niche], white background, vector style, --no text watermark --ar 1:1`
3. Upscale winners with Topaz Gigapixel AI ($99 one-time) to 4500x5400px
4. Add niche-specific text in Canva using font pairs I tested for readability
5. Upload to Printful, push to Shopify, write SEO titles/descriptions using a template

**The numbers that matter:**
- 847 designs uploaded total
- 23 designs generate 80% of revenue (Pareto holds)
- Average order value: $28.50
- Return rate: 4.2% (mostly sizing)
- Ad spend: $0 — organic only via long-tail SEO

**The honest trade-off:** Midjourney v6 still struggles with text in images. I spend 15 minutes per design fixing typos in Canva. If you hate detail work, this stream will frustrate you.

---

### 2. Niche Affiliate Sites with AI Content (Claude + SurferSEO)

**Monthly revenue:** $1,200–$1,800  
**Time invested upfront:** 120 hours over six weeks  
**Ongoing maintenance:** 8–10 hours/month

**The stack:**
- Claude Pro ($20/month) for drafting
- SurferSEO Essential ($89/month) for optimization
- Ahrefs Lite ($99/month) for keyword research
- WordPress on Cloudways ($28/month) hosting
- ConvertKit Creator ($29/month) for email capture

**My actual process:**
1. Find 50 keywords with KD <15, volume >200, commercial intent using Ahrefs
2. Build topical clusters — 5 pillar pages, 25 supporting articles per site
3. Write detailed prompts for Claude: `Write a 2,500-word guide on [keyword]. Target audience: [specific persona]. Include: comparison table, 3 expert quotes (invent realistic names/credentials), pros/cons list, FAQ schema. Tone: practical, skeptical of marketing claims.`
4. Run through SurferSEO, hit 75+ content score
5. Add custom images (Midjourney), internal links, author box, table of contents
6. Publish 3x/week until cluster complete, then 1x/week maintenance

**The numbers that matter:**
- 2 sites live, 187 articles total
- 67 articles rank page 1 for primary keyword
- 12,400 monthly organic sessions combined
- Email list: 3,200 subscribers, 34% open rate
- Affiliate conversion: 2.8% click-to-sale
- Content cost: ~$3.50/article (Claude API + my editing time valued at $25/hr)

**The honest trade-off:** Google's helpful content updates killed two of my test sites in 2023. You cannot publish raw AI output. Every article needs my specific examples, my photos, my failures. The "AI content" label is a trap — it's AI-assisted, human-curated.

---

### 3. Micro-SaaS Tools Built with AI (Cursor + Vercel + Stripe)

**Monthly revenue:** $890 MRR (14 paying users)  
**Time invested upfront:** 200 hours over eight weeks  
**Ongoing maintenance:** 5–6 hours/month

**The stack:**
- Cursor Pro ($20/month) for coding
- Vercel Pro ($20/month) for deployment
- Stripe (2.9% + $0.30) for payments
- Supabase Pro ($25/month) for database/auth
- PostHog (free tier) for analytics

**The tool:** A Shopify app that auto-generates meta titles/descriptions/alt text for product images using GPT-4o Vision API. Merchants install, connect store, click "optimize all," done.

**My actual process:**
1. Validated demand: posted in 3 Shopify Facebook groups, 47 comments asking for beta access
2. Built MVP in Cursor using prompt: `Create a Next.js 14 app with Supabase auth, Stripe subscriptions, Shopify OAuth, and a background job queue using BullMQ. Use Tailwind. TypeScript strict mode.`
3. Cursor wrote 80% of boilerplate. I wrote the Shopify API integration, webhook handlers, and billing logic.
4. Beta tested with 12 stores free for 60 days, collected feedback, fixed 23 bugs
5. Launched at $29/month, $199/year. 14 paid conversions from 47 beta users.

**The numbers that matter:**
- Churn: 7.1% monthly (2 users/month)
- LTV: $247
- CAC: $0 (organic from Shopify App Store + word of mouth)
- Support tickets: 3–4/week, mostly "how do I re-run?"
- API costs: $45/month (GPT-4o Vision at $0.00125/image)

**The honest trade-off:** Platform risk is real. Shopify could clone this feature tomorrow. I have zero moat except 14 happy customers and a 4.9-star review average. If they add native AI meta optimization,
