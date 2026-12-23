# AI tools for passive income

# How I Built Three Passive Income Streams Using AI Tools (And Where They Fell Short)

I've spent the last eighteen months experimenting with AI-assisted content and product creation. Three streams now generate between $200–$800 monthly with under five hours of maintenance each. Here's the breakdown.

## Stream 1: Niche Technical Templates (Notion + Gumroad)

**What I built:** A collection of 12 Notion templates for software engineers — sprint planning, RFC templates, onboarding checklists, architecture decision records.

**AI's role:** 
- ChatGPT-4 drafted the initial template structures from my bullet-point requirements
- Midjourney generated the cover images (prompt: "clean minimalist workspace, top-down view, muted colors, high resolution")
- Claude rewrote my rough documentation into polished markdown

**Numbers:** 
- 47 sales in month one at $15 each = $705
- Month six: 8–12 sales monthly = $120–$180
- Gumroad takes 10% + $0.30 per transaction

**Maintenance:** Updating one template quarterly when Notion releases breaking changes. ~2 hours/month.

## Stream 2: Micro-SaaS Boilerplate (GitHub + Lemon Squeezy)

**What I built:** A Next.js + Supabase + Stripe starter kit with authentication, billing, and admin dashboard pre-configured.

**AI's role:**
- Copilot wrote 60% of the boilerplate code (auth flows, webhook handlers, database schemas)
- GPT-4 generated the README, contributing guide, and 30+ pages of documentation
- I used Cursor's Composer feature to refactor the entire codebase from Pages Router to App Router in one afternoon

**Numbers:**
- $49 one-time purchase, 23 buyers in first quarter = $1,127
- Ongoing: 2–4 sales/month = $98–$196
- Lemon Squeezy takes 5% + $0.50; handles EU VAT automatically

**Maintenance:** Dependency updates monthly. Supabase schema migrations when I add features. ~3 hours/month.

## Stream 3: Technical SEO Content Site (Astro + AdSense + Affiliate)

**What I built:** A 200-article site targeting long-tail keywords like "how to debug memory leaks in node.js production" and "redis vs memcached for session storage."

**AI's role:**
- Keyword research: Ahrefs (manual) → clustered into 40 content silos
- Outlines: GPT-4 generated comprehensive outlines from target keyword + competitor analysis
- First drafts: Claude 3 Opus wrote 1,500–2,500 word articles from outlines
- My edit pass: Added code snippets from my actual projects, corrected hallucinated API parameters, inserted screenshots
- Images: DALL-E 3 for diagrams, real terminal screenshots for code output

**Numbers:**
- Month 3: $47 (first AdSense payout)
- Month 12: $340/month (AdSense $180 + affiliate $160)
- Month 18: $620/month
- 180 indexed pages, 85% organic traffic

**Maintenance:** 4 new articles/month. Quarterly content audit for outdated examples. ~4 hours/month.

---

## The Honest Limitation

**AI cannot replace domain authority.**

Every stream above required me to already know the subject deeply. The Node.js debugging articles work because I've debugged production memory leaks at 2 AM. The boilerplate sells because I've built six SaaS products and know which decisions cause regret six months later.

When I tried applying the same pipeline to topics I didn't know (kubernetes cost optimization, react native performance), the content ranked but didn't convert. Readers detect shallow expertise instantly. Affiliate clicks dropped 80%. Template refund requests appeared.

**The trade-off:** AI compresses execution time by 70–80%. But the remaining 20–30% — the judgment calls, the "this example is wrong" moments, the architectural decisions — still requires earned experience. No prompt engineering substitutes for scar tissue.

---

## Tools I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| ChatGPT Plus | $20 | Outlines, documentation, debugging |
| Claude Pro | $20 | Long-form writing, code review |
| Cursor Pro | $20 | AI-assisted coding (Composer is worth it alone) |
| Ahrefs Lite | $99 | Keyword research, competitor gaps |
| Midjourney | $30 | Cover images, diagrams |
| Gumroad | Free + fees | Digital product delivery |
| Lemon Squeezy | Free + fees | SaaS payments, VAT handling |

Total: ~$189/month. Current combined revenue: ~$1,000/month. ROI positive since month four.

---

## If You're Starting Today

1. **Pick one domain you already know cold.** Not "AI" — something specific: PostgreSQL performance, React form libraries, AWS cost optimization.
2. **Build the smallest sellable artifact.** A single template. A 50-page guide. A starter repo with three features working.
3. **Use AI for the 80%:** scaffolding, first drafts, boilerplate, image generation.
4. **You own the 20%:** validation, correction, the "why this matters" context.
5. **Ship before ready.** My first template had a broken filter formula. A buyer reported it. I fixed it in an hour. That buyer left a 5-star review.

The passive part comes after the active work. AI just makes the active work smaller.
