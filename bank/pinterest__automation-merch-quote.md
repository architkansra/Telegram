# Automation merch quote

# How I Automate Quote Graphics for Merch Without Losing My Mind

I used to spend three hours hand-placing text on mug mockups. Then I built a system that cranks out 50 ready-to-upload designs in 45 minutes. Here's the actual workflow.

## The Stack That Actually Works

**Design layer:** Figma (free tier) with auto-layout frames  
**Data layer:** Google Sheets → CSV export  
**Automation layer:** Photopea's scripting API (free, browser-based)  
**Mockup layer:** Placeit API ($14.95/month) or free PSD templates from Yellow Images  

Total monthly cost: $15 if you need high-res mockups, $0 if you're fine with 1200px Placeit previews.

## Step 1: Structure Your Quote Library

Column A: Quote text (max 180 characters for legibility on thumbnails)  
Column B: Author/attribution  
Column C: Niche tag (stoicism, gym, coding, mom-life, etc.)  
Column D: Font pairing code (see below)  
Column E: Color scheme code  
Column F: Product type (tee, mug, poster, tote)

I keep 2,000+ rows in this sheet. Each niche gets its own tab. The font/color codes map to preset variables in Figma — more on that in a second.

## Step 2: Figma Template With Real Variables

Create one master frame per product ratio:
- 4500×5400px for tees (Printful spec)
- 3600×3600px for mugs
- 2700×3600px for posters

Inside each frame: auto-layout text boxes bound to Figma variables. I define 12 font pairings as variable collections — `font-pair-01` = "Anton + DM Sans", `font-pair-02` = "Bebas Neue + Inter", etc. Same for color schemes: `scheme-mono`, `scheme-earth`, `scheme-neon`, `scheme-pastel`.

When the CSV hits the script, it swaps variables by code. No manual font picking per design.

## Step 3: The Photopea Script (Copy-Paste Ready)

```javascript
// Photopea batch script - paste into File > Scripts > Run Script
var csv = app.open("quotes.csv"); // your exported sheet
var template = app.open("master.psd"); // your layered PSD export from Figma

for (var i = 1; i < csv.layers.length; i++) { // skip header row
  var row = csv.layers[i].textItem.contents.split(",");
  var quote = row[0].replace(/"/g, "");
  var author = row[1];
  var fontCode = row[3];
  var colorCode = row[4];
  var product = row[5];

  var doc = template.duplicate();
  doc.activeLayer = doc.layers.getByName("QUOTE_TEXT");
  doc.activeLayer.textItem.contents = quote;
  doc.activeLayer.textItem.font = fontMap[fontCode];
  doc.activeLayer.textItem.color = colorMap[colorCode];

  doc.activeLayer = doc.layers.getByName("AUTHOR_TEXT");
  doc.activeLayer.textItem.contents = "— " + author;

  var outfile = new File("~/output/" + product + "_" + i + ".png");
  var opts = new PNGSaveOptions();
  doc.saveAs(outfile, opts, true);
  doc.close(SaveOptions.DONOTSAVECHANGES);
}
```

`fontMap` and `colorMap` are objects you define at the top matching your Figma codes. Takes about 20 minutes to configure the first time. After that: export CSV, run script, walk away.

## Step 4: Mockup Automation

If you have Placeit API access, their endpoint accepts image URLs and returns mockup URLs. I use a simple Node script that:
1. Uploads each PNG to S3 (or Imgur anonymous)
2. Calls Placeit with product ID + image URL
3. Downloads the 2000×2000 mockup
4. Renames file: `sku_niche_quote-first-three-words.png`

Without API: drag the PNG folder into a Photoshop droplet that applies your saved mockup PSD actions. Batch → 500 files in 12 minutes on an M1 Mac.

## The Numbers That Matter

- **Setup time:** 6 hours first run (template building, variable mapping, script debugging)
- **Per-batch time:** 45 minutes for 50 designs (CSV prep → script → mockup → rename → upload)
- **Rejection rate:** ~3% (usually text overflow on mug wrap)
- **Upload-ready files per hour:** ~65 including metadata entry

## One Honest Trade-Off

The system produces *competent* designs, not *remarkable* ones. Kerning on curved mug wraps stays imperfect. Long quotes on tees sometimes need manual line-break tweaks. I still hand-finish the top 10% of sellers each month — the ones that actually move units. Automation gets me to "good enough to test" at scale. Craft gets me to "good enough to scale."

---

**File naming convention I use:** `MERCH_STOIC_047_marcus-aurelius-control.png` — platform_niche_sku_slug. Keeps Pinterest boards and Shopify imports searchable without a database.
