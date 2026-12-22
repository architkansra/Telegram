# Automation merch quote

# How I Automate Quote Merch Designs Without Losing the Human Touch

I used to hand-letter every quote design for my print-on-demand shop. Three hundred designs later, my wrist hurt and my upload queue stalled at forty-seven. That's when I built a system that cuts design time from forty-five minutes to eight per piece—without making them look like template spam.

## The Workflow That Actually Works

**Step 1: Quote Curation (Not Generation)**

I keep a Notion database with three columns: *Quote*, *Source*, *Niche Tag*. I add five to ten quotes weekly from books I'm actually reading, podcasts I listen to, conversations. No AI quote generators. The database sits at 2,340 entries now. Each gets tagged: *stoicism*, *parenting*, *creative-business*, *fitness-mindset*, etc.

**Step 2: Template Architecture in Figma**

I built twelve master frames—four aspect ratios (1:1, 2:3, 4:5, 9:16) across three style families: *clean typo*, *textured overlay*, *hand-drawn accent*. Each frame uses auto-layout with these constraints:

- Text box max-width: 85% frame width
- Line height: 1.35 for quotes under 120 characters, 1.25 for longer
- Minimum font size: 42pt (ensures legibility on phone screens)
- Padding: 12% vertical, 10% horizontal

**Step 3: The Automation Layer (Make + Figma API)**

A Make scenario watches my Notion database for new rows tagged *ready-to-design*. It pulls the quote, character count, and niche tag, then:

1. Selects the appropriate style family via a lookup table (stoicism → clean typo, parenting → hand-drawn accent)
2. Calculates optimal font size based on character count using a simple formula: `max(42, min(96, 1400 / char_count))`
3. Calls Figma's REST API to duplicate the master frame, inject text, apply sizing
4. Exports PNG at 300 DPI to a Google Drive folder named by niche and date

**Step 4: Mockup & Metadata Batch**

Another Make scenario picks up the exported PNGs, runs them through Placeit's API for three mockup styles per niche (t-shirt, mug, poster), then writes a CSV with: *file-name, title, description, tags, price-tier*. I review the CSV in bulk—fifteen minutes for fifty designs—then upload via Merch Informer's bulk tool.

## Numbers That Matter

- **Setup time:** Sixteen hours over two weekends
- **Cost:** $29/month (Make core plan) + $14.95/month (Placeit) + $0 (Figma free tier covers my usage)
- **Output:** 120–180 finished, mockup-ready designs per month
- **Revenue impact:** Quote designs now represent 34% of my catalog but 52% of monthly revenue
- **Error rate:** ~3% (usually font overflow on unusually long quotes—I catch these in CSV review)

## The Honest Trade-Off

The system produces *competent* designs consistently, but it cannot produce *distinctive* ones. My best-selling quote design of all time—a hand-lettered "Rest is not a reward" with coffee stain texture—was made manually at 11 PM after a bad week. The automation never would have chosen that texture, that lettering imperfection, that specific kerning. I still hand-make twenty to thirty designs per quarter for the quotes that matter most. The automation handles the long tail; the human handles the heart.

## What You Need to Replicate This

| Tool | Purpose | Learning Curve |
|------|---------|----------------|
| Notion | Quote database + tagging | Low |
| Figma | Master templates + auto-layout | Medium |
| Make (formerly Integromat) | Orchestration + API calls | Medium-High |
| Placeit API | Mockup generation | Low (if you know REST) |
| Merch Informer / similar | Bulk upload + keyword research | Low |

Start with ten quotes, one style family, one aspect ratio. Get the Figma → Make → Drive pipeline solid before adding mockups. The complexity compounds fast.
