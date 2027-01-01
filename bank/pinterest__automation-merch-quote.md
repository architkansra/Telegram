# Automation merch quote

# How I Automate Quote-Based Merch Designs Without Losing Quality

I've been running a side business selling quote-based merchandise on Etsy and Redbubble for three years. The first six months, I designed every single listing manually in Canva. That capped me at roughly 15 new designs per week. Now I publish 200+ per week using a semi-automated pipeline I built myself. Here's exactly how it works.

## The Core Problem

Quote merch lives or dies on two things: typography hierarchy and niche relevance. A generic "hustle hard" quote on a black tee converts at 0.3%. The same quote targeted at "third-shift nurses who crochet" converts at 4.2%. The difference isn't the quote—it's the context wrapper.

Manual design forces you to choose: volume or specificity. Automation lets you do both if you structure the data correctly.

## My Data Structure

I maintain a Google Sheet with five tabs:

**Quotes** (2,847 rows): Column A = quote text, B = author (or "Anonymous"), C = theme tags (comma-separated), D = character count, E = sentiment score (1-5, manual), F = commercial use verified (Y/N).

**Niches** (312 rows): Column A = niche name, B = audience size estimate (from Google Keyword Planner), C = competition score (1-10), D = top 5 visual motifs, E = color palette hex codes (3 per niche), F = example search terms.

**Products** (47 rows): Column A = product type (tee, mug, tote, etc.), B = print area dimensions (px at 300 DPI), C = safe zone margins, D = provider (Printful, Printify, Gooten), E = base cost, F = my retail price.

**Templates** (23 rows): Column A = template ID, B = layout name, C = font stack (primary/secondary/accent), D = text alignment rules, E = max lines per text block, F = background treatment (solid/gradient/texture/photo).

**Rules** (187 rows): This is the engine. Each row maps a niche + product + quote length combination to a specific template ID, with override values for font size, line height, letter spacing, and vertical positioning.

## The Generation Pipeline

### Step 1: Quote Filtering (Python)

```python
import pandas as pd

quotes = pd.read_csv('quotes.csv')
niches = pd.read_csv('niches.csv')

# Filter: verified commercial use, 40-180 chars, sentiment >= 3
candidates = quotes[
    (quotes['commercial_use'] == 'Y') & 
    (quotes['char_count'].between(40, 180)) & 
    (quotes['sentiment'] >= 3)
]

# Cross with niches scoring > 6 on audience/competition ratio
viable_niches = niches[niches['audience_estimate'] / niches['competition'] > 6]

# Output every valid combination
pairs = candidates.merge(viable_niches, how='cross')
pairs.to_csv('generation_queue.csv', index=False)
```

This produces ~45,000 viable combinations per run. I don't generate all of them.

### Step 2: Scoring & Selection

Each combination gets a score:

```
score = (niche_audience / niche_competition) * quote_sentiment * 
        (1 - abs(quote_length - template_ideal_length) / template_ideal_length) *
        seasonal_multiplier
```

Seasonal multiplier comes from a static lookup table (Q4 = 1.3, Q1 = 1.1, etc.). I take the top 2,000 scored combinations per batch.

### Step 3: Rendering (Node.js + Canvas)

```javascript
const { createCanvas, loadImage, registerFont } = require('canvas');
const fs = require('fs');
const csv = require('csv-parser');

registerFont('fonts/Montserrat-Bold.ttf', { family: 'Montserrat' });
registerFont('fonts/PlayfairDisplay-Regular.ttf', { family: 'Playfair' });

async function renderDesign(row) {
  const template = templates[row.template_id];
  const niche = niches[row.niche];
  
  const canvas = createCanvas(template.width, template.height);
  const ctx = canvas.getContext('2d');
  
  // Background
  if (template.bg_type === 'gradient') {
    const grad = ctx.createLinearGradient(0, 0, template.width, template.height);
    grad.addColorStop(0, niche.colors[0]);
    grad.addColorStop(1, niche.colors[1]);
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, template.width, template.height);
  }
  
  // Quote text - primary font
  ctx.font = `${template.primary_size}px ${template.primary_font}`;
  ctx.fillStyle = template.primary_color;
  ctx.textAlign = template.alignment;
  ctx.textBaseline = 'middle';
  
  const lines = wrapText(ctx, row.quote, template.max_width, template.max_lines);
  lines.forEach((line, i) => {
    const y = template.text_start_y + (i * template.line_height);
    ctx.fillText(line, template.text_x, y);
  });
  
  // Author - secondary font
  if (row.author !== 'Anonymous') {
    ctx.font = `${template.secondary_size}px ${template.secondary_font}`;
    ctx.fillStyle = template.secondary_color;
    ctx.fillText(`— ${row.author}`, template.text_x, template.author_y);
  }
  
  // Niche identifier - accent font (small, bottom)
  ctx.font = `${template.accent_size}px ${template.accent_font}`;
  ctx.fillStyle = template.accent_color;
  ctx.fillText(niche.display_name, template.width / 2, template.height - 40);
  
  // Save
  const filename = `output/${row.niche}_${row.product}_${row.quote_id}.png`;
  const buffer = canvas.toBuffer('image/png');
  fs.writeFileSync(filename, buffer);
}
```

Key detail: `wrapText` is a custom function that handles hyphenation, widow/orphan prevention, and forces minimum 1.4 line-height ratio. Took me three weekends to get right.

### Step 4: Mockup Generation (Printful API)

```bash
# Batch process through Printful's mockup generator
for file in output/*.png; do
  curl -X POST "https://api.printful.com/mockup-generator/create-task/42" \
    -H "Authorization: Bearer $PRINTFUL_KEY" \
    -d "{\"variant_ids
