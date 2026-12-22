# Automation merch quote

# How I Automate Quote-Based Merch Designs Without Losing the Human Touch

I used to spend three hours hand-placing every quote on a t-shirt mockup. Now the same batch takes forty minutes. The difference isn't magic—it's a specific workflow I built after burning through two months of trial and error.

## The Stack That Actually Works

**Primary tools:**
- **Google Sheets** as the quote database (columns: quote, author, niche, character count, status)
- **Canva Pro** with Brand Kit for consistent typography
- **Zapier** (free tier handles 100 tasks/month) connecting Sheets → Canva → Google Drive
- **Placeit** API for mockup generation (paid, $14.95/month)

**The trigger:** New row added to "Approved" tab in Sheets → Zapier fires → Canva creates design from template → exports PNG → Placeit generates lifestyle mockup → both files land in dated Drive folder.

## Building the Quote Database

I scrape public domain quotes from Project Gutenberg and Wikiquote, then filter through a simple rubric:

| Criteria | Pass Threshold |
|----------|----------------|
| Character count | 40–180 chars (fits most tee print areas) |
| Niche relevance | Tagged to 1 of my 12 active niches |
| Tone check | No archaic language, no inside jokes |
| Commercial safety | Confirmed public domain or CC0 |

Current database: 2,847 quotes. About 60% pass. I add fifty new ones every Sunday morning with coffee.

## The Canva Template System

Three master templates cover 90% of my output:

1. **Center-stack** — large type, centered, max three lines
2. **Side-aligned** — left or right justified, negative space for graphic element
3. **Curve-text** — arched top/bottom for vintage vibe

Each template uses two font pairs locked in Brand Kit:
- **Headline:** Anton / Oswald (bold, readable at thumbnail size)
- **Accent:** Playfair Display / Merriweather (for author attribution)

Variables fed from Sheets: `{{quote_text}}`, `{{author_name}}`, `{{niche_tag}}`. Zapier passes these via Canva's API. No manual text entry.

## The Mockup Automation

Placeit's API accepts the exported PNG and returns lifestyle shots on four products per design:
- Unisex tee (front)
- Women's fitted tee (front)
- Mug (wrapped)
- Poster (18×24")

I set product IDs in a lookup table so Zapier knows which mockups to request per niche. Fitness quotes get tank tops. Book-lover quotes get totes. This segmentation lifted my click-through rate from 1.2% to 2.8% on Pinterest.

## Numbers That Matter

| Metric | Before Automation | After (3 months) |
|--------|-------------------|------------------|
| Designs/week | 12 | 85 |
| Time/design | 15 min | 4.7 min |
| Pinterest saves/design | 3.1 | 18.4 |
| Monthly upload capacity | 48 | 340 |

Revenue per design hasn't changed—automation doesn't fix bad quotes. But volume compounds.

## The Honest Trade-off

**You lose serendipity.** Hand-designing forces micro-decisions: kerning adjustment, line break placement, color shift for a specific quote's mood. The template system standardizes those away. Three of my top-ten selling designs last quarter were manual one-offs that broke the template rules.

I now reserve Fridays for "break the system" sessions—twenty manual designs testing new layouts, weird font combos, hand-drawn elements. Those feed back into new template variants. The automation handles breadth; the manual work handles depth.

## Maintenance Reality

Zapier breaks when Canva updates their API (happened twice in eighteen months). Placeit rate-limits at 500 calls/day—I batch requests at 2 AM. Sheets hits 5M cell limit eventually; I archive old tabs quarterly.

Budget: $29.95/month (Canva Pro + Placeit). Zapier free tier covers my volume. Zero coding required.

---

The system isn't set-and-forget. It's a machine that needs oil. But it turns quote curation from a bottleneck into a conveyor belt, and that's the only way I've found to scale merch without hiring.
