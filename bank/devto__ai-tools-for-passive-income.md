# AI tools for passive income

# How I Built a $400/Month Passive Income Stack With AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same repetitive tasks manually.

Six months in, the stack generates roughly $400/month across three channels. Not life-changing money, but it pays for my coffee habit and proves the concept. Here's exactly what I built, what it costs, and where the wheels fall off.

## The Stack Overview

| Channel | Monthly Revenue | Time to Build | Ongoing Maintenance |
|---------|----------------|---------------|---------------------|
| Niche SEO site (display ads) | ~$180 | 3 weekends | 2 hrs/month |
| Digital product (Notion template) | ~$150 | 1 weekend | 30 min/month |
| Affiliate comparison pages | ~$70 | 2 weekends | 1 hr/month |

**Total tool costs: $87/month** (detailed breakdown below).

---

## Channel 1: Niche SEO Site — "Budget Home Server Guides"

### The Concept
A 40-page site targeting long-tail keywords like "best mini PC for Plex 2024," "TrueNAS vs Unraid for beginners," "Jellyfin hardware transcoding Intel QuickSync." Low competition, high buyer intent, decent RPM from Mediavine/AdThrive.

### AI Tools Used

**Keyword Research: LowFruits ($29/mo)**
- Finds keywords with weak competition (forum results, Reddit, Quora in top 10)
- Exports directly to CSV with search volume, KD, SERP features
- I filter for KD ≤ 10, volume ≥ 50, "informational" intent

**Content Generation: KoalaWriter ($9/mo for 15k words)**
- GPT-4o mode, "SEO Optimized" preset
- I feed it: target keyword, 3-5 H2s from competitor analysis, 2-3 "must mention" entities
- Output: 1,800-2,500 words, markdown-ready
- **Critical step**: I rewrite the intro, add personal experience callouts, insert 3-4 original screenshots/photos per article

**Images: Midjourney ($10/mo) + Canva Pro ($12/mo)**
- Midjourney for hero images: "clean technical illustration, home server rack, soft lighting, 16:9"
- Canva for comparison tables, spec sheets, annotated screenshots

**Publishing: WordPress + RankMath (free)**
- Bulk import via WP All Import (free version)
- RankMath handles schema, sitemap, basic on-page checks

### Numbers That Matter
- **40 articles published** over 8 weeks
- **Indexing rate**: 92% within 7 days (submit via GSC API)
- **First earnings**: Month 3 ($12)
- **Month 6**: $180/month, 8,400 sessions
- **RPM**: ~$21 (Mediavine, US traffic heavy)

### The Maintenance Reality
- 2 hours/month: check GSC for coverage errors, update 2-3 articles with new pricing/specs, disavow spam backlinks
- **Biggest time sink**: Updating hardware prices. Mini PC models rotate every 4-6 months.

---

## Channel 2: Digital Product — "Homelab Starter Notion Template"

### The Concept
A Notion workspace for people building their first home server: hardware tracker, service inventory, backup checklist, budget calculator, migration timeline. Sold for $27 on Gumroad.

### AI Tools Used

**Product Structure: ChatGPT Plus ($20/mo)**
- Prompt: "Create a comprehensive Notion template structure for beginners building a home lab. Include databases, views, formulas, and relations. Output as a hierarchical outline I can build from."
- Iterated 3 times to get the database relationships right

**Copywriting: Claude 3.5 Sonnet (via API, ~$5/mo usage)**
- Landing page copy, FAQ, email sequence
- Prompt: "Write a Gumroad product description for a Notion template called 'Homelab Starter.' Target audience: developers and hobbyists setting up their first home server. Tone: practical, no hype, acknowledge the learning curve. Include 'what you'll get' bullet list and 'this is NOT for you' section."

**Visuals: Figma (free) + Midjourney**
- Cover image, dashboard mockups, feature callouts

**Delivery: Gumroad (10% + $0.30/transaction)**
- No monthly fee, handles EU VAT, instant delivery

### Numbers That Matter
- **Build time**: 12 hours over a weekend
- **Launch**: Posted to r/homelab, r/selfhosted, r/DataHoarder (followed subreddit rules, no spam)
- **First month**: 18 sales ($486 gross, $432 net)
- **Months 2-6**: 5-8 sales/month (~$135-150/month)
- **Refund rate**: 4% (2 refunds, both "not what I expected")

### The Maintenance Reality
- 30 min/month: answer 2-3 support emails, update Proxmox/TrueNAS version references in the template
- **Honest limitation**: Sales spike on launch, then decay to a long tail. No recurring revenue without updates or upsells.

---

## Channel 3: Affiliate Comparison Pages — "Best UPS for Home Server"

### The Concept
Static comparison pages targeting "best UPS for home lab," "best mini PC for Proxmox," "best 10GbE switch for homelab." Amazon Associates + B&H + Newegg affiliate programs.

### AI Tools Used

**Data Collection: GPT-4o with browsing (ChatGPT Plus)**
- Prompt: "Find current prices, specs, and availability for these 12 UPS models suitable for home servers. Output as JSON with fields: model, price_amazon, price_bh, va_rating, watts, runtime_50w, network_card, form_factor, noise_db."
- Run weekly via a simple Python script (cron job on a $5 DigitalOcean droplet)

**Content Generation: Custom Python + Jinja2 templates**
- Not AI-generated prose. Template renders spec tables, pros/cons, "best for" badges from structured data
- 15 minutes to regenerate all pages when prices change

**Hosting: Cloudflare Pages (free)**
- Static HTML, zero server costs, global CDN

### Numbers That Matter
- **6 comparison pages** live
- **Traffic**: 2,200 sessions/month (organic)
- **Conversion**: 1.8% click-through to merchant
- **EPC**: $0.3
