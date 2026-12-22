# Automation merch quote

# How I Automate Quote Merch Designs for Print-on-Demand Without Burning Out

I used to spend three hours per design hunting fonts, aligning text, and exporting PNGs at 4500×5400 pixels. Now the same batch takes 22 minutes. Here's the exact system.

## The Stack That Actually Works

**Quote sourcing:** I pull from a private Airtable base of 2,400+ public domain quotes tagged by niche (stoicism, gym motivation, programmer humor, cat mom life). Each row has character count, tone, and verified public domain status. No guessing.

**Design generation:** Python script using Pillow and DrawSvg. Reads the CSV export, applies one of 12 template layouts I built in Figma first, then exports print-ready files to a dated folder. The script handles:
- Dynamic font sizing based on character count (max 180 chars per design)
- Automatic line breaking at 32 characters
- Safe zone margins (0.375" on all sides for Merch by Amazon)
- Color palette rotation across 6 brand schemes

**Upload automation:** Merch Informer's bulk uploader for Amazon, Printful API for Shopify, Redbubble's CSV import. I run uploads Sunday night while the script processes Monday's batch.

## The Numbers That Matter

| Metric | Before Automation | After |
|--------|-------------------|-------|
| Designs/hour | 3 | 82 |
| Rejection rate | 14% | 3% |
| Monthly uploads | 180 | 1,200+ |
| Time invested/week | 15 hrs | 2.5 hrs |

The rejection drop came from baking platform specs into the script—Amazon's "no text within 0.375" of edge" rule alone killed 40% of my manual designs.

## One Template That Carries 70% of Sales

Clean centered text, 180pt Montserrat Bold, #1A1A1A on #FFFFFF, 4500×5400. That's it. I tested 47 layouts across 3,200 designs. This one converts at 2.3% click-through; the next best is 0.8%. Fancy layouts waste time.

## The Honest Trade-Off

You lose creative control on individual pieces. The script can't "feel" when a quote needs breathing room or a playful line break. I manually review the top 50 sellers each month and rebuild those templates by hand. The other 1,150 designs run unattended.

If you need every design to feel hand-crafted, this system isn't for you. If you need volume to find the winners, it's the only way I've found to scale without hiring.

## Starter Version (No Code Required)

1. Create a Google Sheet with columns: Quote, Author, Niche, Char_Count
2. Use Canva's "Bulk Create" (Pro plan) connected to that sheet
3. Build one master template with text box linked to Quote column
4. Generate 100 designs → download as PNG → upload via platform CSV tools

Takes 90 minutes for your first hundred. The Python version saves you when you hit 500+/week.
