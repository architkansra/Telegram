# Earning motivation design

# Designing Pins That Keep the Earning Motivation Alive  

I’ve spent the last few years building a library of Pinterest pins that are meant to do one thing: remind people why they started a side‑hustle, a freelance gig, or a passive‑income project in the first place. Below is the exact workflow I use, the tools I rely on, and the numbers that have consistently moved the needle for me.

---

## 1. Pin dimensions & file prep  

| Platform | Recommended size | File type | Max file size |
|----------|------------------|-----------|---------------|
| Pinterest (standard) | **1080 × 1500 px** (2:3) | PNG (transparent background) or JPEG (85 % quality) | 10 MB |
| Pinterest (story) | 1080 × 1920 px (9:16) | MP4 (≤ 15 s) or PNG | 10 MB |

I keep a master **Figma** file with two artboards (standard & story) so I can duplicate and swap assets in seconds.

---

## 2. Visual hierarchy that drives clicks  

1. **Hook headline** – 48 pt, bold, all‑caps, centered in the top 15 % of the canvas.  
2. **Supporting sub‑headline** – 28 pt, regular weight, left‑aligned, placed just under the hook.  
3. **Proof element** – a single metric (e.g., “$2,300 in 30 days”) in 36 pt, accent color, positioned in the middle third.  
4. **Call‑to‑action button** – 40 pt, white text on a 6 px radius rounded rectangle, brand‑primary color, bottom 12 % of the pin.  
5. **Brand watermark** – 12 pt, low opacity, bottom‑right corner.

**Color system** (hex values I reuse across the whole board):  

| Role | Hex | Usage |
|------|-----|-------|
| Primary | `#2D6A4F` | CTA button, accent icons |
| Secondary | `#40916C` | Sub‑headline, divider lines |
| Background | `#F1FAEE` | Canvas fill |
| Text dark | `#1B1B1B` | Headlines, body |
| Text light | `#FFFFFF` | CTA button text |

---

## 3. Copy framework (the “Motivation Formula”)  

```
[Power verb] + [Specific result] + [Time frame] + [Benefit]
```

Examples that have hit > 12 % CTR in my A/B tests:  

- **“Build a $1,200/mo portfolio in 8 weeks – Freedom to choose projects.”**  
- **“Automate 5 client onboarding steps today – Reclaim 10 hrs/week.”**  
- **“Turn 30‑min daily writing into $500 passive royalties – Income while you sleep.”**

I keep a **Google Sheet** with 30‑plus proven formulas; each new pin pulls a random row so the feed never feels repetitive.

---

## 4. Production pipeline (≈ 45 min per pin)  

| Step | Tool | Time | Notes |
|------|------|------|-------|
| 1️⃣ Concept & copy | Notion (template) | 5 min | Pull formula, add metric |
| 2️⃣ Layout & typography | Figma (master file) | 15 min | Swap headline, adjust spacing |
| 3️⃣ Visual asset (icon/illustration) | Undraw / custom SVG | 10 min | Keep style consistent (flat, 2‑color) |
| 4️⃣ Export & optimize | TinyPNG (batch) | 5 min | Target ≤ 500 KB |
| 5️⃣ Schedule | Tailwind (Pinterest scheduler) | 5 min | 3 pins/day, staggered 4 h apart |
| 6️⃣ Analytics tag | UTM parameters (`utm_source=pinterest&utm_medium=pin&utm_campaign=motivation`) | 5 min | Enables Google‑Analytics attribution |

---

## 5. Testing & iteration loop  

1. **Week 1‑2** – Publish 14 pins (2 per day).  
2. **Collect** – Pull Pinterest Analytics + GA (sessions, bounce, conversion).  
3. **Identify** – Top 3 pins by **outbound click rate** (target > 10 %).  
4. **Variate** – Change only one element (headline, metric, CTA color) on the winners and re‑publish as “Variant B”.  
5. **Decide** – Keep the variant that lifts CTR by **≥ 15 %**; archive the loser.  

Over six months this loop has lifted my board’s average outbound CTR from **6.8 % → 11.4 %**.

---

## 6. One honest trade‑off  

**Static pins only.**  
Video or carousel pins can boost engagement, but they add **≈ 30 min** per asset (storyboarding, editing, caption sync) and the Pinterest algorithm still weights static images higher for evergreen “motivation” content. If you have a video‑production pipeline, great—otherwise the extra time rarely pays off for this niche.

---

## 7. Quick checklist before you hit “Publish”  

- [ ] 1080 × 1500 px, PNG ≤ 500 KB  
- [ ] Hook headline ≤ 60 chars, all‑caps  
- [ ] One concrete metric (dollar amount, hours saved, % growth)  
- [ ] CTA button uses primary color, white text, 6 px radius  
- [ ] UTM parameters appended to destination URL  
- [ ] Scheduled at
