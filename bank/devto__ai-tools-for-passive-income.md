# AI tools for passive income

# How I Built a $400/Month Passive Income Stack Using AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I just wanted to stop trading hours for dollars on freelance writing gigs that paid $0.03 per word.

Six months in, the stack generates roughly $400/month across three channels. It's not life-changing money. It *is* money that arrives while I sleep, built on systems I can explain in a single sitting.

Here's the actual stack, the numbers, and where it falls apart.

---

## The Three Pillars

### 1. Micro-SaaS Templates (Gumroad + Notion + GPT-4)

**Monthly revenue: ~$180**

I noticed indie hackers kept asking the same questions in Discord: "How do I structure a Stripe integration?" "What's the cleanest way to handle auth in Next.js?" "Can someone share a working Supabase schema for subscriptions?"

Instead of answering repeatedly, I packaged answers as Notion templates with copy-paste code blocks.

**The AI workflow:**
1. GPT-4 writes the initial boilerplate (Next.js 14, TypeScript, Tailwind, Prisma, Stripe webhooks)
2. I test locally, fix the inevitable hallucinations (wrong import paths, deprecated APIs)
3. Package as a Notion page with a "Duplicate to workspace" button
4. List on Gumroad at $29–$49

**Tools:** Cursor (IDE), Gumroad (payments), Notion (delivery), ConvertKit (email capture)

**Reality check:** 60% of buyers never open the template. 15% ask for refunds because "it doesn't work" — usually they skipped the `npm install` step. I now include a 3-minute Loom walkthrough. Refunds dropped to 3%.

---

### 2. Niche Content Sites (Astro + Contentlayer + Claude)

**Monthly revenue: ~$140 (Mediavine + affiliate)**

Two sites: one comparing mechanical keyboard switches, one reviewing ergonomic mice for programmers. Combined ~18K sessions/month.

**The AI workflow:**
1. Keyword research via Ahrefs (manual — AI still hallucinates search volume)
2. Claude writes 2,000-word "best X for Y" articles from my outline
3. I inject real photos, measurement tables, and personal experience
4. Publish via Astro + Contentlayer (static, fast, zero server costs)

**Tools:** Ahrefs ($99/mo), Astro, Cloudflare Pages (free), Mediavine (requires 50K sessions — took 14 months), Amazon Associates

**Reality check:** The first 8 months earned $0. Mediavine acceptance was the inflection point. Without it, AdSense paid $12/month on the same traffic. The "passive" part only exists *after* the authority threshold.

---

### 3. Digital Asset Packs (Figma + Midjourney + Etsy)

**Monthly revenue: ~$80**

Cursor icon sets, Notion cover packs, VS Code theme bundles. Sold as $7–$12 digital downloads.

**The AI workflow:**
1. Midjourney v6 generates base assets (prompt: "minimalist cursor icons, 32x32, consistent stroke weight, transparent background --no shading gradients")
2. Batch upscale via Topaz Gigapixel
3. Clean up in Figma (align strokes, rename layers, export SVG + PNG)
4. Bundle as ZIP with license.txt

**Tools:** Midjourney ($30/mo), Figma (free tier), Topaz ($99 one-time), Etsy ($0.20/listing + 6.5% fee)

**Reality check:** Etsy SEO is opaque. My bestseller ("Tokyo Night VS Code Theme") ranks #3 for "dark theme vscode" but #47 for "vscode theme." No logic. I refresh listings quarterly; sales drop 40% if I don't.

---

## The Actual Stack Diagram

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   IDEAS     │────▶│   BUILD     │────▶│  DISTRIBUTE │
├─────────────┤     ├─────────────┤     ├─────────────┤
│ Discord     │     │ Cursor      │     │ Gumroad     │
│ Reddit      │     │ Claude      │     │ Etsy        │
│ Ahrefs      │     │ Midjourney  │     │ ConvertKit  │
│ Search      │     │ Figma       │     │ Cloudflare  │
│ Console     │     │ Astro       │     │ Mediavine   │
└─────────────┘     └─────────────┘     └─────────────┘
       ▲                                    │
       │                                    ▼
       └──────────── FEEDBACK ──────────────┘
              (reviews, support emails, analytics)
```

---

## Monthly Maintenance (3–4 Hours Total)

| Task | Time | Tool |
|------|------|------|
| Update dependencies (npm audit fix) | 45 min | Dependabot + manual |
| Refresh 2–3 Etsy listings | 30 min | Etsy seller app |
| Answer support emails | 60 min | Gmail filters + templates |
| Check analytics, fix broken links | 30 min | Plausible + Search Console |
| Write 1 new article / asset | 90 min | Claude + manual edit |

---

## The Honest Limitation

**This stops working the moment I stop paying attention.**

Not "the moment I stop working" — the moment I stop *paying attention*. Dependencies rot. Stripe changes webhook signatures. Mediavine tweaks RPM algorithms. Midjourney v7 breaks my prompt structure. Etsy hides my listings.

The "passive" label is marketing. The reality: **low-maintenance, high-leverage systems that degrade without monitoring.**

I learned this when a Stripe API update silently broke checkout on two templates for 11 days. $340 in lost sales. Now I have a cron job that pings `/health` endpoints weekly and emails me on 5xx.

---

## What I'd Do Differently

1. **Start with distribution, not product.** I built three templates before validating demand. The fourth (Supabase auth) sold 40 copies in week one because I pre-sold to a waitlist.
2. **Charge more, support less.** $29 templates attract tire-kickers. $79 templates attract builders who read docs.
3. **Own the channel.** Gumroad takes 10% + fees. Next time: Lemon Squeezy (merchant of record, handles EU VAT) or self-hosted Stripe + webhook.
4. **Document the build process.** The "how I built this" posts drive more
