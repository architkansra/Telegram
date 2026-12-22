# AI tools for passive income

# How I Built Three AI-Powered Income Streams That Pay Me While I Sleep

I didn't set out to build passive income. I set out to stop trading hours for dollars.

Three years ago, I was charging $75/hour for freelance copywriting. Good money, but the ceiling was obvious: zero hours worked meant zero dollars earned. I started experimenting with AI tools to speed up my client work, then realized the same workflows could produce assets I owned.

Here's exactly what I built, the tools I use, and the numbers behind each stream.

---

## Stream 1: Niche Template Packs ($2,400/month)

**What it is:** Notion templates for specific professional workflows—content calendars for B2B SaaS marketers, sprint planning systems for remote dev teams, client onboarding kits for fractional CMOs.

**How AI fits:** I use Claude to draft the template structures, write the embedded instructions, and generate the example content that makes templates feel complete out of the box. I use Midjourney for the cover images and Notion's built-in AI for polishing the final copy.

**The workflow:**
1. Pick a niche I understand (I worked with 40+ SaaS companies as a freelancer)
2. Interview 3-5 practitioners about their actual workflow pain points
3. Build the template in Notion over a weekend
4. List on Gumroad at $29-49
5. Drive traffic with one long-form SEO article per template

**Numbers:** 12 templates live. Average 80 sales/month across the portfolio. 92% profit margin after Gumroad fees and the $10/month Notion plan. I spend ~4 hours/month maintaining—mostly updating screenshots when Notion changes its UI.

**The trade-off:** Template markets saturate fast. My first Notion template for "content calendars" made $800 in month one. Now it makes $40/month because 200 competitors exist. I have to keep researching new niches every quarter.

---

## Stream 2: Micro-SaaS Tools ($1,800/month)

**What it is:** Two tiny Chrome extensions and one web app that solve specific, boring problems for content teams.

**Tool 1:** "Heading Extractor" — pulls H1-H6 tags from any page into a clean markdown outline. Built for SEO editors auditing competitor structure. $5/month, 180 subscribers.

**Tool 2:** "Alt Text Generator" — right-click any image, get SEO-optimized alt text via GPT-4 Vision API. $8/month, 95 subscribers.

**Tool 3:** "Schema Checker" — paste a URL, get a report on missing/broken JSON-LD schema. Free tier + $12/month pro. 40 paying users.

**How AI fits:** I wrote 85% of the code with Cursor (AI IDE). I describe the feature, it scaffolds the React/TypeScript/Chrome extension boilerplate. I handle auth, payments (Stripe), deployment (Vercel), and the 15% of logic AI hallucinates.

**The workflow:**
1. Find a repetitive task I do manually (checking schema, writing alt text)
2. Validate: ask 10 peers if they'd pay $5-15/month for it
3. Build MVP in 2-3 weekends with Cursor
4. Launch on Product Hunt + relevant subreddits + my newsletter
5. Iterate based on support tickets

**Numbers:** $1,800 MRR combined. ~$120/month in API costs (OpenAI, Vercel Pro, Stripe fees). I spend 6-8 hours/month on support and minor features.

**The limitation:** Chrome extensions break every time Google updates Manifest V3 or the Web Store policies. Last year I lost 3 weeks rewriting Heading Extractor after a policy change. Web apps are more stable but harder to distribute.

---

## Stream 3: Digital Asset Licensing ($900/month)

**What it is:** Selling AI-generated texture packs, UI icon sets, and background collections on Creative Market and my own Gumroad shop.

**How AI fits:** Midjourney v6 for generation, Adobe Firefly for commercial-safe variations, Topaz Gigapixel for upscaling to 4K/8K. I use a custom ComfyUI workflow to batch-generate consistent style sets (same lighting, color palette, detail level across 50+ assets).

**The workflow:**
1. Research trending categories on Creative Market (search "seamless texture," sort by "best selling")
2. Build a style prompt library in Notion—50+ tested prompts per category
3. Batch generate 200-300 images over a Saturday
4. Cull to top 50, upscale, name, tag, package
5. Upload to both marketplaces with SEO-optimized listings

**Numbers:** 18 packs live across both platforms. Average 35 sales/month at $12-25 each. Marketplaces take 30-50% commission. Net ~$900/month. I spend ~10 hours/month creating new packs.

**The honest trade-off:** This income is decaying. Midjourney quality improves monthly, which means the barrier to entry drops. Two years ago, a 50-pack texture set took me a weekend and sold for $24. Now the same quality sells for $9, and buyers expect 100+ assets. I'm transitioning this stream toward higher-margin "done-for-you" brand kits instead of raw assets.

---

## The Stack I Actually Use Daily

| Tool | Purpose | Monthly Cost |
|------|---------|--------------|
| Cursor Pro | Code generation | $20 |
| Claude Pro | Writing, analysis, template logic | $20 |
| Midjourney | Image generation | $30 |
| Topaz Gigapixel | Upscaling (one-time $99) | — |
| Notion + AI | Project management, content | $18 |
| Gumroad | Digital sales | 10% + $0.30 |
| Stripe | SaaS subscriptions | 2.9% + $0.30 |
| Vercel Pro | Hosting | $20 |
| OpenAI API | GPT-4 Vision for alt text tool | ~$40 |

**Total tooling: ~$148/month** against ~$5,100/month revenue.

---

## What Nobody Tells You About "Passive"

The income isn't passive. The *marginal cost of the next dollar* is near zero, but the maintenance floor is real:

- **Platform risk:** Gumroad could change fees. Chrome Web Store could delist me. Creative Market could drop my royalty rate. I mitigate by owning the customer email list (
