# Earning motivation design

# Designing Pins That Make People Want to Earn

I've tested over 300 pin designs across five earning-focused accounts. The ones that consistently drive saves and click-throughs share a specific visual language — not the "get rich quick" aesthetic you'd expect, but something closer to a financial planner's notebook.

## The Color Framework That Works

Stop using pure #00FF00 green. It signals spam. Instead, I build palettes around three roles:

**Primary trust color** — Deep teal (#0D6E6E) or navy (#1B2A4A). These read as "established business" not "side hustle." I use this for backgrounds, header bars, and the "verified" checkmark icons I add to proof screenshots.

**Accent earnings color** — Warm gold (#C8A951) or amber (#D4A843). Reserved exclusively for numbers: "$2,847," "14 days," "3 clients." Never for buttons or backgrounds.

**Neutral workspace** — Off-white (#F5F3EF) or light gray (#E8E6E3). Gives the eye room to breathe between data points.

I keep the palette to exactly these three plus black text. Every additional color drops save rate by roughly 12% in my testing.

## Typography Hierarchy for Numbers

The earnings figure must be readable at 75% zoom on mobile. My rule: **minimum 48pt for the main number, 24pt for the timeframe, 18pt for the method label.**

Font stack I use: **Space Grotesk** for numbers (tabular numerals stay aligned), **DM Sans** for labels, **JetBrains Mono** for any code/terminal screenshots. All free on Google Fonts.

Critical detail: enable tabular lining figures in Space Grotesk. Default proportional numerals make "$1,234" and "$12,34" different widths — breaks visual scanning in carousel slides.

## The "Proof Sandwich" Layout

Highest-performing static pin structure (1000×1500px):

```
[Top 15%] — Method name + timeframe badge
[Middle 60%] — Single screenshot: Stripe dashboard, Upwork earnings, affiliate report
[Bottom 25%] — Three bullet outcomes + "Swipe for breakdown" CTA
```

The screenshot must show **real UI chrome** — browser bar, Stripe sidebar, Upwork header. Cropped "clean" numbers look fabricated. I blur sensitive data (emails, client names) with a 12px Gaussian blur in Figma, not a solid box. Solid boxes scream "edited."

## Carousel Slides That Get Saved

For 1000×2000px carousel pins (5-7 slides), each slide answers one question:

| Slide | Question Answered | Visual Treatment |
|-------|-------------------|------------------|
| 1 | What am I looking at? | Method name + "How I made $X in Y days" |
| 2 | Is this real? | Full dashboard screenshot with blur |
| 3 | What did you actually do? | 3-step flowchart: icons + 6 words each |
| 4 | What tools cost money? | Table: Tool | Monthly Cost | Free Alternative |
| 5 | What's the catch? | Honest limitation in plain text |
| 6 | Next step | "Save this → Try step 1 this weekend" |

Slide 5 (the catch) gets 3x more comments than any other. People screenshot it to prove they're "not selling a course."

## The Calculator Pin Pattern

Interactive-looking pins drive saves even without actual interactivity. Design a **fake calculator interface**:

```
┌─────────────────────────┐
│  Freelance Rate Calc    │  ← Header bar (teal)
├─────────────────────────┤
│  Desired monthly: $____ │  ← Input field (gold border)
│  Billable hours/week: __│
│  Weeks off/year:  ____  │
├─────────────────────────┤
│  [Calculate Rate]       │  ← Button (teal, white text)
├─────────────────────────┤
│  Your rate: $___/hr     │  ← Result (large gold text)
└─────────────────────────┘
```

Pre-fill with realistic defaults ($5,000 / 20 / 4). Add "Tap to save your numbers" at bottom. These get 40% more saves than pure educational pins because people *want* to fill it out later.

## Tools & Export Settings

- **Design**: Figma (free tier) — components let me swap screenshots across 20 pins in 5 minutes
- **Screenshots**: CleanShot Mac ($29 one-time) — captures full-page Stripe/Upwork with one click
- **Blur**: Figma native layer blur, 12px, masked to rectangle
- **Export**: PNG, 2x scale, "Include bounding box" OFF — prevents white hairlines on Pinterest's compression
- **File size**: Target < 500KB. If over, run through TinyPNG (lossy, 85% quality) — no visible difference on mobile feed

## One Honest Limitation

Design gets the click. **Authority keeps the traffic.**

I've watched beautifully designed pins from new accounts flatline at 50 impressions while uglier pins from accounts with 10k+ followers and verified websites get 50k. The algorithm weights domain authority and pin history heavier than visual quality after the first 24 hours.

My workaround: batch-design 12 pins for a new method, schedule 3/week over a month. The compounding history beats any single "perfect" pin. But if you're starting from zero, expect 6-8 weeks before design quality becomes the bottleneck instead of account age.

---

**Next step**: Open Figma. Create a 1000×1500 frame. Drop in your last real earnings screenshot. Apply the teal/gold/off-white palette. Export. Pin it tomorrow. The data will teach you more than this article
