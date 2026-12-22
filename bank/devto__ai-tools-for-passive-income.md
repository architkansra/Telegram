# AI tools for passive income

# How I Built a Small Passive‑Income Stream With AI Tools (And What Still Requires My Time)

I started experimenting with AI‑generated assets two years ago because I wanted a side project that could run while I focused on my day job. The goal wasn’t to replace my salary—just to add a few hundred dollars a month without a daily grind. Below is the exact stack, the numbers I tracked, and the one trade‑off I still live with.

---

## 1. The Core Idea: Digital Products That Sell Themselves

I chose **print‑on‑demand (POD) artwork** and **micro‑niches SEO sites** because both let me upload once and earn repeatedly. The workflow looks like this:

| Step | Tool | What I Do | Time Invested (first run) |
|------|------|-----------|---------------------------|
| 1️⃣  | **Midjourney v6** (Discord) | Generate 30‑40 high‑resolution illustrations per niche (e.g., “minimalist cactus wall art”) | 2 h |
| 2️⃣  | **Adobe Photoshop (batch actions)** | Remove backgrounds, add 300 dpi bleed, export PNG + PDF | 1 h |
| 3️⃣  | **Printful API** (via a small Node script) | Push designs to a Shopify store, set variant pricing, enable auto‑fulfillment | 45 min |
| 4️⃣  | **Ahrefs + LowFruits** | Find 10‑15 long‑tail keywords with < 30 monthly searches, KD ≤ 5 | 1 h |
| 5️⃣  | **ChatGPT‑4 (API)** | Write 800‑word “buyer’s guide” articles for each keyword, embed product links | 3 h |
| 6️⃣  | **WordPress + Elementor** | Publish articles, add schema, connect to Search Console | 2 h |
| 7️⃣  | **Zapier** | Auto‑post new designs to Pinterest & Instagram (once a week) | 30 min setup |

**Total first‑month setup:** ~10 hours. After that, the only recurring work is a weekly 15‑minute check on the Zapier logs and a quarterly keyword refresh.

---

## 2. Numbers That Matter (My Real Data)

| Metric | First 30 Days | 6‑Month Average |
|--------|---------------|-----------------|
| Designs uploaded | 120 | 120 (no new designs added) |
| Shopify sessions | 1,200 | 3,800 |
| Conversion rate (visits → order) | 1.8 % | 2.3 % |
| Average order value | $28 | $31 |
| **Monthly gross revenue** | **$600** | **$1,150** |
| Printful + Shopify fees (≈ 35 %) | $210 | $403 |
| **Net profit** | **$390** | **$747** |
| Time spent after launch | 1 h / month | 1 h / month |

The SEO sites followed a similar curve: 5 articles indexed in week 2, 30 organic clicks by day 45, first affiliate commission ($12) on day 60. By month 6 the two sites together bring ~$180/mo with virtually zero maintenance.

---

## 3. The One Honest Limitation

**Quality control does not fully automate.**  
Midjourney still produces occasional anatomical glitches (extra fingers, warped text) that a batch Photoshop action can’t fix. I spend ~10 minutes per 20 designs manually inspecting and re‑rolling the worst offenders. If I skip that step, return rates climb from 2 % to 6 %, eroding the margin. No current AI model eliminates this review loop for visual products.

---

## 4. Replicable Checklist (Copy‑Paste Into Your Notion)

```markdown
- [ ] Pick a sub‑niche with < 50 monthly searches (use LowFruits)
- [ ] Generate 30‑40 prompts in Midjourney (save prompt sheet)
- [ ] Run Photoshop batch: background removal → 300 dpi → PNG/PDF
- [ ] Create Shopify store → install Printful app → connect API key
- [ ] Write 5‑10 buyer‑guide articles with ChatGPT (prompt template below)
- [ ] Publish to WordPress → add FAQ schema → submit sitemap
- [ ] Set up Zapier: New Shopify product → Pinterest Pin + IG Carousel
- [ ] Schedule quarterly keyword audit (30 min)
- [ ] Monthly: review 20 random designs for artifacts (10 min)
```

**ChatGPT prompt template** (save as a snippet):

```
Write an 800‑word buyer’s guide for “{keyword}”.
Target audience: {demographic}.
Include: 3‑5 product recommendations (link to my Shopify URLs), pros/cons table, FAQ (5 questions), and a concluding CTA.
Tone: helpful, slightly informal, first‑person.
```

---

## 5. Tools I Actually Pay For (No Affiliate Links)

| Tool | Plan | Monthly Cost |
|------|------|--------------|
| Midjourney | Standard (30 GPU hrs) | $30 |
| Adobe Creative Cloud (Photoshop only) | Single App | $22 |
| Shopify | Basic | $39 |
| Printful | No monthly fee (per‑order) | — |
| Ahrefs | Lite | $99 |
| LowFruits | Pro | $29 |
| ChatGPT‑4 API | Pay‑as‑you‑go (≈ $0.03/1k tokens) | ~$12 |
| Zapier | Starter | $19 |
| **Total** |  | **~$250** |

At $747 net
