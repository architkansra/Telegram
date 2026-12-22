# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I used to spend three hours hand-picking fonts and kerning letters for a single "Good Vibes Only" tee. Now my pipeline spits out 50 print-ready PNGs while I make coffee. Here's the exact system.

## The Stack That Actually Works

**Data layer:** Google Sheets with three tabs — `quotes` (column A: text, B: niche, C: character count), `fonts` (font name, weight, license URL, max chars before break), `palettes` (hex codes, contrast ratio, niche tag).

**Generation layer:** Python script using Pillow and DrawText. Reads the sheet, loops through every quote-font-palette combo that passes the character-count filter, outputs 300 DPI transparent PNGs named `sku_niche_font_palette.png`.

**QA layer:** A second script that opens every PNG, runs OCR (Tesseract) to verify the text rendered correctly, flags anything under 98% confidence. Catches cut-off descenders, missing glyphs, palette clashes.

**Upload layer:** Merch Informer's bulk CSV template. My script writes the final CSV with SKU, title, bullet points, and the PNG filenames. One drag-and-drop into Merch by Amazon, Redbubble, and TeePublic via their respective bulk tools.

## Numbers From Last Month

- 1,240 unique quote-font-palette combos generated
- 1,187 passed OCR QA (53 failed — mostly script fonts at small sizes)
- 1,112 uploaded across three platforms
- 347 live within 24 hours (rest pending trademark review)
- 12 sales in week one, $87.40 royalty
- Total hands-on time: 47 minutes (mostly fixing the 53 OCR failures)

## The One Trade-Off I Accept

**Generic feel.** Automated layouts follow rules — centered, max width 85%, line-height 1.2. A human designer would nudge "Stay Wild" left because the W feels heavy, or tighten "Moon Child" because the ascenders breathe better. My system can't *feel* that. It produces competent, not inspired.

I mitigate this by keeping a "hero" folder: 20 hand-crafted designs per niche that get premium placement and ad spend. The automated 1,100+ fill the long tail. The heroes pay for ads; the tail pays for groceries.

## If You Copy This

Start with 50 quotes, 3 fonts, 2 palettes. Run the OCR gate. Fix the failures manually once — that teaches you which font-size-niche combos break. Then scale. Don't skip the OCR step. The 53 failures I caught would've been 53 rejected listings and wasted review slots.

The script is 180 lines. Happy to share the skeleton if you DM me — but you'll still need to populate your own quote library. That's the part no tool automates well.
