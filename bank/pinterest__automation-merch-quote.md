# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I used to spend three hours per design hunting for the right font pairing, centering text manually, and exporting five different file formats for Printful, Redbubble, and Teepublic. Now the same batch takes forty minutes. Here's the system that got me there.

## The Stack That Actually Works

**Airtable** holds the master quote database — 2,300 entries tagged by niche (stoicism, gym humor, nursing, coding), character count, and commercial-use status. I pull from Project Gutenberg, public domain speeches, and my own notebooks. Nothing trademarked. I learned that lesson after a "Just Do It" parody got a DMCA takedown in 2019.

**Python + Pillow** handles the heavy lifting. A script reads the Airtable view, applies one of twelve template layouts (portrait, landscape, square, story), picks a font from my curated library of 47 OFL-licensed families, and outputs PNGs at 4500×5400 px for Printful, 2800×2800 for Redbubble, 4500×4500 for Teepublic. The script also writes a CSV with title, tags, and description for bulk upload.

**Canva Pro** (the $119/year plan) is my manual override. When a quote breaks the template — a 180-character Rumi line that needs custom line breaks — I drop the auto-generated PNG into Canva, adjust, and re-export. Happens maybe 8% of the time.

## The Workflow in Numbers

| Step | Manual Time | Automated Time |
|------|-------------|----------------|
| Quote selection & tagging | 15 min | 2 min (Airtable filter) |
| Layout + font choice | 20 min | 0 min (script logic) |
| Export 3 platform sizes | 25 min | 3 min (batch script) |
| Metadata CSV | 10 min | 1 min (auto-generated) |
| **Total per design** | **~70 min** | **~6 min** |

I run the script on batches of fifty. Fifty designs = five hours manual vs thirty minutes automated. The other thirty-seven minutes go to coffee and checking the CSV for weird line breaks.

## The Template Logic That Prevents Garbage

The script isn't magic — it's constrained choice. Each layout has rules:

- **Short quotes (≤60 chars)**: Centered, large type (180pt), generous padding
- **Medium (61–120 chars)**: Two-column justified, 120pt, hyphenation off
- **Long (121+ chars)**: Left-aligned ragged right, 90pt, 1.4 line height

Fonts are pre-paired: a display serif for the quote, a clean sans for attribution. No script fonts. No all-caps longer than three words. These rules came from A/B testing 400 designs in 2021 — the constrained templates outperformed "creative freedom" by 23% conversion.

## One Honest Trade-off

The system produces competent, consistent designs. It does not produce *distinctive* ones. My best-selling shirt of all time — a misaligned, hand-lettered "Discipline > Motivation" on a thrift-store texture — sold 4,200 units. The automated version of that same quote sold 340. Automation scales volume. It does not replace the weird, specific instinct that makes a design feel like *someone* made it.

I still hand-design the top 5% of concepts. The other 95%? Let the script run while I work on the next weird idea.
