# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Pay My Rent

I've been experimenting with AI tools for passive income since GPT-3's API opened up. Most of what I tried failed. Three things stuck. They're not glamorous. They require maintenance. But combined, they cover my rent in a mid-sized Midwestern city.

## The Digital Product Pipeline

**Tool stack:** ChatGPT Plus ($20/mo), Canva Pro ($12.99/mo), Gumroad (free + 10% fee)

I create Notion templates and sell them for $12–$27 each. The workflow:

1. **Research** — I search Reddit and niche forums for "how do I organize X" or "template for Y." I look for problems with 50+ upvotes and no good existing solution.
2. **Build in Notion** — I build the actual system myself first. Use it for two weeks. Fix the friction points.
3. **Document with AI** — I feed my finished Notion workspace to ChatGPT with this prompt: "Create a 15-page user guide for this Notion template. Include setup instructions, workflow explanations, and 3 advanced use cases. Write for a non-technical user."
4. **Design assets** — Canva for cover images, mockups, and a one-page sales PDF.
5. **List on Gumroad** — I write the sales copy myself. AI-written copy converts worse in my testing.

**Numbers:** 47 templates sold in the last 18 months. Average price $18. Gross: $846. Net after fees: ~$720. Time invested: ~40 hours total across all templates.

**The catch:** Sales are lumpy. Three months of nothing, then a Reddit thread drives 15 sales in a weekend. You can't budget on this income.

## The Micro-SaaS Route

**Tool stack:** Cursor (AI IDE, $20/mo), Supabase (free tier → $25/mo), Vercel (free), Stripe (2.9% + 30¢)

I built a single-purpose tool: a CSV cleaner for e-commerce sellers who export Shopify orders and need them formatted for their accountant. One feature: upload CSV → map columns → download cleaned XLSX.

**Development timeline:**
- Week 1: Cursor wrote 80% of the Next.js + Supabase boilerplate. I wrote the column-mapping logic.
- Week 2: Edge cases. Date formats. Empty cells. Special characters. This is where AI falls apart — it hallucinates regex patterns that *look* right but fail on real data.
- Week 3: Stripe integration, email receipts, basic landing page.
- Week 4: Beta testers (5 people from r/smallbusiness). Fixed 12 bugs.

**Reality check:** $47/mo recurring from 14 subscribers. Churn is 15%/month. I spend ~3 hours/month on support and minor fixes. The $25/mo Supabase bill eats half the profit.

**Hard truth:** This isn't passive. It's a part-time job that pays below minimum wage. But it taught me to ship, and the codebase is a foundation for the next tool.

## The Content Site That Actually Ranks

**Tool stack:** Claude Pro ($20/mo), Ahrefs ($99/mo), WordPress on Cloudways ($35/mo), ConvertKit ($29/mo)

I run a niche site about "home office ergonomics for tall people." 6'4" here — I live the problem.

**Content process:**
1. **Keyword research** — Ahrefs. I target "best office chair for 6'4"" (KD 12, 320 volume), "standing desk height calculator" (KD 8, 180 volume). Low competition, specific intent.
2. **Outline with Claude** — Prompt: "Create a detailed outline for 'best office chair for 6'4"'. Include: measurement methodology, 5 specific chair models with pros/cons for tall users, comparison table, FAQ. Write as a 6'4" person who has tested these."
3. **I write the review sections** — AI cannot fake sitting in a chair. I buy used, test for two weeks, sell. Real photos. Real measurements.
4. **Claude writes the boilerplate** — Intro, methodology, FAQ, comparison table formatting.
5. **Internal linking** — Manual. AI suggests irrelevant links.

**Traffic & revenue:** 8,400 sessions/month. $310/month from Amazon Associates + 2 affiliate programs (Herman Miller, Uplift Desk). Content cost: ~$200 per review (chair purchase + resale loss). 14 reviews published. Break-even at month 8.

**The limitation:** Google updates terrify me. The March core update dropped me 40% for two weeks. Recovered, but I'm one algorithm change from zero. I'm building an email list (1,200 subscribers) as insurance, but newsletter sponsorships in this niche pay $50/issue.

## What I'd Tell My Past Self

**Start with the digital product.** Lowest upfront cost, fastest feedback loop, you own the customer relationship. The micro-SaaS taught me more but paid less. The content site pays best but has the highest platform risk.

**Budget for failure.** I've abandoned 11 projects. Two Notion templates that sold zero copies. A Chrome extension for LinkedIn lead gen that got 12 users then Google banned it. A newsletter course that made $200 then stalled. The three above survived because they solved problems I personally had.

**The real passive part:** Once the digital product is listed, it sells while I sleep. The SaaS and content site require weekly attention. "Passive" is a spectrum, not a binary.

**One tool I won't use again:** Any "AI business in a box" course or done-for-you system. The market is saturated with identical AI-generated lead magnets. Differentiation comes from your specific knowledge, not the tool.

---

*Want the exact prompts I use for each workflow? I maintain a Notion page with copy-paste versions — [gumroad.com/l/ai-income-prompts](https://gumroad.com/l/ai-income-prompts) ($12, updates included).*
