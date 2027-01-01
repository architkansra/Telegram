# Automation merch quote

# How I Automated Quote Generation for 200+ Merch Designs Without Losing My Mind

## The Problem That Started It

Three years ago I was manually typing quotes into Canva templates for a print-on-demand store. Each design took 4-6 minutes: find a quote, check character count, pick a font, adjust line breaks, export PNG, rename file, upload to Merch by Amazon. At 50 designs a week, that was four hours of pure mechanical work. The quotes themselves weren't the bottleneck—formatting them was.

## The System I Built

### Step 1: Quote Database (Google Sheets + Apps Script)

I started with a Google Sheet containing 2,000+ quotes across 12 niches (stoicism, gym motivation, coding humor, pet lovers, etc.). Columns: `quote_text`, `author`, `niche`, `character_count`, `line_break_hint`, `status` (approved/flagged/used).

The Apps Script does three things:
- Flags quotes over 180 characters (too long for standard tee placements)
- Auto-splits long quotes at natural pause points using the `line_break_hint` column
- Marks quotes as "used" once they've been deployed to a design

### Step 2: Template Engine (Python + Pillow)

```python
from PIL import Image, ImageDraw, ImageFont
import textwrap

def render_quote(quote, author, template_path, output_path, font_path, max_width=1800):
    img = Image.open(template_path)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, 96)
    
    # Dynamic wrapping based on actual pixel width
    lines = []
    words = quote.split()
    current_line = ""
    for word in words:
        test_line = current_line + " " + word if current_line else word
        bbox = draw.textbbox((0, 0), test_line, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word
    lines.append(current_line)
    
    # Center vertically
    line_height = font.getbbox("Ay")[3] + 12
    total_height = len(lines) * line_height
    y_start = (img.height - total_height) // 2
    
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        x = (img.width - (bbox[2] - bbox[0])) // 2
        y = y_start + i * line_height
        draw.text((x, y), line, font=font, fill=(255, 255, 255))
    
    # Author line (smaller, bottom)
    author_font = ImageFont.truetype(font_path, 36)
    author_text = f"— {author}"
    bbox = draw.textbbox((0, 0), author_text, font=author_font)
    draw.text(((img.width - bbox[2]) // 2, img.height - 180), author_text, font=author_font, fill=(200, 200, 200))
    
    img.save(output_path)
```

This handles 95% of quotes automatically. The remaining 5% (weird punctuation, em dashes, non-Latin characters) get flagged for manual review.

### Step 3: Batch Processor (Bash + CSV)

```bash
#!/bin/bash
# process_batch.sh
INPUT_CSV="quotes_batch_$(date +%Y%m%d).csv"
TEMPLATE_DIR="templates/"
OUTPUT_DIR="output/$(date +%Y%m%d)/"

mkdir -p "$OUTPUT_DIR"

python3 render_batch.py "$INPUT_CSV" "$TEMPLATE_DIR" "$OUTPUT_DIR"
```

The Python script reads the CSV, matches each quote to its niche template (gym quotes → gym template, stoic → minimalist template), and outputs print-ready 4500x5400 PNGs named `SKU_niche_quoteid.png`.

## The Numbers

| Metric | Before | After |
|--------|--------|-------|
| Time per design | 4-6 min | 12 sec |
| Weekly output | 50 designs | 300+ designs |
| Error rate (typos, cutoffs) | ~8% | <0.5% |
| Manual review needed | 100% | 5% |

## One Honest Trade-off

The system cannot handle *visual* nuance. A quote about "heavy lifting" works better with a barbell icon integrated into the text. A quote about "debugging at 3 AM" needs a terminal aesthetic. My templates are niche-specific but not quote-specific. I still manually design 10-15% of high-potential quotes because the automated version looks generic. The automation handles volume; I handle the winners.

## What You Need to Replicate This

1. **Quote source** — Public domain + curated collections (I bought a 5,000-quote CSV for $47, worth every cent)
2. **Font licenses** — I use 3 commercial fonts ($29 each) across all templates. Free fonts cause kerning nightmares at scale.
3. **Template design** — Spend 20 hours upfront making 12 solid niche templates. Don't automate bad design.
4. **QA checklist** — Run a weekly spot-check of 20 random outputs. Catches font rendering bugs before they hit production.

## The File Structure That Keeps Me Sane

```
/merch-automation/
├── quotes_master.csv          # Source of truth
├── templates/
│   ├── gym_dark.psd
│   ├── stoic_minimal.psd
│   └── ...
├── scripts/
│   ├── render_batch.py
│   ├── sheets_sync.py
│   └── process_batch.sh
├── output/
│   └── 20240115/              # Dated folders, never overwrite
├── logs/
│   └── render.log
└── review_queue/              # Flagged quotes land here
```

## If You're Just Starting

Don't build the Python engine first. Start with **Canva's Bulk Create** (Pro feature) + a CSV. It handles 80% of what my custom script does with zero code. Migrate to custom rendering only when you hit Canva's limits: font licensing, pixel-perfect placement, or volume beyond 500 designs/week.

The automation isn't magic. It's just removing the parts where human attention adds no value—centering text, counting characters, renaming files—so your attention goes to the parts that actually sell shirts.
