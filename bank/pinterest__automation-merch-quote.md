# Automation merch quote

# How I Automate Quote Merch Designs for Pinterest Traffic (And the One Bottleneck I Still Hit)

I used to spend three hours hand-placing text on mockups for a single quote collection. Now the same batch takes 22 minutes. Here's the exact workflow.

## The Stack That Actually Works

**Design layer:** Canva Pro + their Bulk Create app (free with Pro).  
**Data layer:** Google Sheets feeding 150–200 quotes per run.  
**Mockup layer:** Placeit API via Zapier — $29/month for 500 renders.  
**Pin layer:** Tailwind Create for batch scheduling, 50 pins per CSV upload.

Total monthly cost: $44. Time per 150-design batch: 22 minutes flat.

## Step-by-Step (No Fluff)

1. **Curate quotes in Sheets.** Column A = quote, Column B = author, Column C = niche tag (stoicism, mom-life, dev-humor). I keep a master sheet at 2,400 rows and filter by tag per campaign.

2. **Build one master template in Canva.** 1080×1500 px. Text box locked to center, max-width 900 px, auto-shrink on. Font: Inter Bold 72 pt / Inter Regular 28 pt for author. Background: solid #111 with 15% opacity texture overlay. Save as "Quote Master."

3. **Run Bulk Create.** Connect Sheets → map Column A to quote box, Column B to author box. Generate 150 pages. Download as PNG (not JPG — text stays crisp).

4. **Push to Placeit via Zapier.** Zap: "New file in Google Drive folder → Placeit Create Mockup → Upload result back to Drive /Mockups/Ready." I use the "Unisex Tee Front" template, color set to Athletic Heather. 150 renders take ~14 minutes.

5. **Batch pin in Tailwind.** CSV columns: image URL, title (quote + "|" + author), description (first 160 chars of quote + " Save for later #stoisminquotes #merchdesign"), board ID. Upload, set interval to 45 minutes, done.

## Numbers That Matter

- **CTR average:** 1.8% on quote pins vs 0.9% on lifestyle mockups.  
- **Save rate:** 4.2% — people collect these for later reference.  
- **Conversion to shop:** 0.3% click-to-purchase on Redbubble/Teepublic. Low, but volume compensates.  
- **Best niche tags:** "debugging humor" (devs), "gentle parenting" (moms), "daily stoic" (self-improvement). Worst: generic "motivation" — drowned in noise.

## The Honest Limitation

**Font licensing.** Canva's free fonts are safe for POD. Placeit's mockup fonts are *not* licensed for commercial merch — they're for display only. If you sell the actual shirt, you must recreate the design in your POD provider's editor using their approved fonts. I learned this after a DMCA takedown on a $400/month design. Now I keep a "POD-safe font list" (Montserrat, Roboto, Open Sans, Lora) and rebuild the top 20 sellers manually each month. That manual rebuild eats 40 minutes. Still worth it, but it's the ceiling on full automation.

---

**Next test:** Running the same pipeline through Creative Fabrica's Studio for SVG output — if their font license holds, the rebuild step disappears. I'll update the sheet when I know.
