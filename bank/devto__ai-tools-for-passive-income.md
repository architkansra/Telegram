# AI tools for passive income

# How I Built $2,300/Month in Passive Income Using AI Tools (And Where It Actually Breaks)

I didn't set out to build passive income streams. I set out to stop trading hours for dollars on client work that drained me. Three years later, the AI-assisted assets I built generate around $2,300 monthly with roughly four hours of maintenance per month. Here's exactly what works, what doesn't, and the numbers behind each.

## The Portfolio Breakdown

| Asset Type | Monthly Revenue | Build Time | Monthly Maintenance | Primary AI Tools |
|------------|----------------|------------|---------------------|------------------|
| Digital templates (Notion, Airtable) | $890 | 40 hours | 1 hour | Claude, Midjourney |
| Micro-SaaS (Chrome extension) | $1,120 | 120 hours | 2 hours | GitHub Copilot, GPT-4 |
| Print-on-demand designs | $290 | 25 hours | 1 hour | Midjourney, DALL-E 3 |

Total: ~$2,300/month. Not life-changing. But it covers my mortgage and compounds.

---

## 1. Digital Templates: The Fastest Path to First Dollar

**What I sell:** Notion systems for freelancers (project tracker, client portal, invoice generator) and Airtable bases for content calendars and SEO tracking.

**Build process:**
1. Solved my own problem first — built a Notion workspace that actually handled my client workflow
2. Stripped it down to a template anyone could duplicate in 30 seconds
3. Used Claude to write the onboarding documentation and Notion formulas
4. Midjourney for cover images (prompt: "clean minimalist workspace dashboard, soft lighting, professional, 16:9")
5. Listed on Gumroad and Notion template marketplaces

**Numbers that matter:**
- 47 templates sold in month one at $29 each = $1,363
- Month six: 12-15 sales/month consistently
- Refund rate: 2% (mostly "didn't realize this requires Notion paid plan")
- Support tickets: ~3/month, mostly "how do I duplicate this?"

**The AI leverage:** Claude wrote 80% of the formula logic and all documentation. What would've taken me 20 hours of formula debugging took 45 minutes of prompting.

**Where it breaks:** Template marketplaces take 10-15% + payment processing. Gumroad takes 10% + $0.30/transaction. On a $29 product, that's ~$3.50 gone per sale. I've started selling direct via Lemon Squeezy (5% + $0.50) but lose marketplace discovery.

---

## 2. Micro-SaaS: Higher Ceiling, Way More Work

**What I built:** A Chrome extension that extracts structured data from any webpage — tables, lists, product cards — and exports to CSV/JSON/Notion. Solves my own data collection pain for SEO research.

**Stack:** Manifest V3, React, Tailwind, Supabase for auth/billing, Chrome Web Store distribution.

**AI's actual role:**
- GitHub Copilot wrote ~60% of boilerplate (manifest config, content script scaffolding, Supabase client setup)
- GPT-4 debugged the tricky parts: message passing between content script and popup, handling shadow DOM, Manifest V3 service worker lifecycle
- Claude wrote the landing page copy and FAQ after I fed it user support emails

**Revenue timeline:**
| Month | MRR | Key Event |
|-------|-----|-----------|
| 1 | $0 | Launched, 12 installs |
| 3 | $47 | First paid user (Pro tier $8/mo) |
| 6 | $310 | Product Hunt launch (flopped, but HN pickup drove 200 installs) |
| 12 | $890 | Added team seats ($25/mo) |
| 18 | $1,120 | Stable, mostly word-of-mouth |

**Maintenance reality:** Chrome Web Store reviews take 2-14 days. Manifest V3 migration broke my extension twice. Supabase pricing changed and I had to rewrite billing logic. Two hours/month is optimistic — some months it's zero, some months it's a weekend fixing a breaking API change.

**The honest trade-off:** This is not passive. It's *deferred* labor. You front-load 120 hours, then pay interest in maintenance forever. The upside: no ceiling. The downside: platform risk (Google could kill Manifest V3 support, change store policies, ban your category).

---

## 3. Print-on-Demand: The Most Passive, Lowest Return

**What I sell:** Minimalist typography designs on tees, mugs, posters via Printful → Shopify. No inventory, no shipping.

**AI workflow:**
1. Midjourney for design concepts (prompt: "minimalist typography poster, single word 'focus', Swiss design style, white background, high contrast --ar 2:3")
2. DALL-E 3 for variations (better at text rendering)
3. Upscale with Topaz Gigapixel AI (critical — POD requires 300 DPI, 4500x5400px minimum)
4. Auto-upload via Printful API (wrote a Python script, Copilot did 90%)

**Numbers:**
- 180 designs uploaded over 18 months
- 40 designs have sold at least once
- Top 5 designs = 70% of revenue
- Average order value: $32, my margin: ~$11
- Ad spend: $0 (pure organic SEO + Pinterest)

**Why it's barely worth it:** $290/month for 180 designs. That's $1.60/design/month. The long tail is brutal. But it truly is passive — zero maintenance once uploaded. No support, no updates, no platform risk beyond Shopify/Printful staying alive.

**The trap:** Everyone tells you "upload 1000 designs." At 15 minutes per design (prompt → upscale → mockup → upload → SEO), that's 250 hours for maybe $500/month. Your hourly rate drops fast.

---

## The Tool Stack I Actually Pay For

| Tool | Monthly Cost | Purpose |
|------|-------------|---------|
| Claude Pro | $20 | Documentation, formulas, copy, debugging |
| GitHub Copilot | $10 | Boilerplate, scaffolding, test generation |
| Midjourney | $30 | Cover art, POD designs |
| DALL-E 3 (via ChatGPT Plus) | $20 | Text-heavy designs, variations |
| Topaz Gigapixel | $99 (one-time) | Upscaling for print |
| Supabase Pro | $25 | Auth, database, edge functions
