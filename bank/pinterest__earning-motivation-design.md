# Earning motivation design

# Designing Pins That Drive Earning Motivation

I’ve spent the last few years building a library of Pinterest pins that consistently turn browsers into buyers. The process isn’t magic—it’s a repeatable system of visual cues, copy structure, and testing loops that anyone can copy. Below is the exact workflow I use, the tools that keep it fast, and the one trade‑off you should know before you start.

---

## 1. Pin Dimensions & File Prep  

| Spec | Value |
|------|-------|
| Aspect ratio | 2:3 (1080 × 1620 px) |
| File type | PNG for crisp text, JPG ≤ 500 KB for photos |
| Color profile | sRGB |
| Safe zone | Keep all critical elements inside a 900 × 1350 px centered box |

I create a master template in **Figma** (free tier) with those guides locked. Every new pin starts from that file, so I never accidentally drift off‑spec.

---

## 2. Visual Hierarchy That Signals “Earn”

1. **Headline block** – 48 pt bold, all‑caps, 2‑line max.  
2. **Proof element** – a screenshot, a chart, or a badge (e.g., “$3,200 in 30 days”).  
3. **Benefit icons** – 3‑4 flat icons (dollar sign, clock, laptop, checkmark) at 24 px each.  
4. **CTA button** – 60 × 180 px, high‑contrast color, verb‑first copy (“Start Earning”, “Grab the Blueprint”).  

I limit the palette to **three colors**: a primary brand hue, a complementary accent, and a neutral (white/off‑white). This keeps the pin readable at thumbnail size.

---

## 3. Copy Formula (7‑Word Rule)

> **Verb + Specific Result + Timeframe + Proof + CTA**

Example:  
**“Build $2,500 Monthly Income in 60 Days – Free Guide →”**

- **Verb**: Build  
- **Result**: $2,500 Monthly Income  
- **Timeframe**: 60 Days  
- **Proof**: Free Guide (implies zero risk)  
- **CTA**: Arrow + “→”

I keep the entire line under 7 words (excluding the CTA arrow) so it fits on mobile without wrapping.

---

## 4. Production Pipeline (5‑Step Loop)

| Step | Tool | Time |
|------|------|------|
| 1️⃣ Research keywords & competitor pins | Pinterest Trends + Ahrefs Keywords Explorer | 15 min |
| 2️⃣ Draft 3 headline variations | Notion (template) | 10 min |
| 3️⃣ Build 4 visual variants per headline | Figma (component library) | 30 min |
| 4️⃣ Export & upload to Tailwind (or Later) | Tailwind Scheduler | 5 min |
| 5️⃣ Review analytics after 14 days | Pinterest Analytics + Google Analytics UTM | 10 min |

Total: **≈ 1 hour per batch** of 12 pins (3 headlines × 4 visuals). I run a new batch every two weeks.

---

## 5. A/B Testing Framework

1. **Split** the 12 pins into two boards (Board A, Board B).  
2. **Rotate** each board’s pins evenly for 14 days.  
3. **Measure**:  
   - **CTR** (click‑through rate) – target ≥ 1.8 %  
   - **Save rate** – target ≥ 0.9 %  
   - **Conversion** (UTM‑tracked sales) – target ≥ 3 % of clicks  
4. **Iterate**: Keep the top‑performing 4 pins, retire the rest, and generate 4 fresh variants based on the winners.

After three cycles I typically see a **15‑20 % lift** in CTR over the initial batch.

---

## 6. Automation Touches

- **Zapier** moves new Figma exports → Google Drive → Tailwind automatically.  
- **Airtable** logs each pin’s IDs, UTM tags, and performance metrics for quick filtering.  
- **Canva’s Brand Kit** stores the exact hex codes and font files, so any team member can spin up a compliant pin in minutes.

---

## 7. The Honest Limitation

Design alone cannot create traffic. If the underlying content (lead magnet, product page, email sequence) doesn’t convert, even the highest‑CTR pin will stall at the click stage. I treat pins as **traffic amplifiers**, not revenue generators. Allocate at least **30 % of your weekly budget** to landing‑page testing and email nurture before scaling pin production.

---

## 8. Quick‑Start Checklist (Copy‑Paste)

```
[ ] Set up 2:3 Figma template with safe‑zone guides
[ ] Define 3‑color palette + 2 fonts (heading + body)
[ ] Write 3 headline variations using Verb+Result+Timeframe+Proof+CTA
[ ] Build 4 visual variants per headline (swap proof element, icon set)
[ ] Export PNG ≤500 KB, name files: niche_headline_v01.png
[ ] Upload to scheduler, add UTM: ?utm_source=pinterest&utm_medium=pin&utm_campaign=earn_motivation
[ ] Schedule 2 boards, 14‑day rotation
[ ] After 14 days, pull CTR, Save, Conversion → Airtable
[ ] Keep top 4, retire 8, create 4
