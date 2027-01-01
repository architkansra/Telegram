# Automation merch quote

# How I Automate Quote Generation for Merch Designs (And Where It Still Falls Short)

I used to spend 45 minutes hunting for a single usable quote. Now I generate 200 in under ten minutes. Here's the exact system.

## The Problem I Was Solving

Print-on-demand lives or dies on text. A mug that says "Coffee Fuels My Code" sells. One that says "I Like Coffee" doesn't. The difference is specificity + emotional hook. Finding those manually meant scrolling Goodreads, BrainyQuote, Reddit threads, and my own notes—then checking trademark status, then formatting for design tools.

Three bottlenecks: volume, legal safety, design-readiness.

## The Pipeline I Built

### 1. Source Layer (Raw Material)

I pull from four places, weighted by reliability:

| Source | Method | Typical Yield |
|--------|--------|---------------|
| Project Gutenberg (public domain) | `grep -i "keyword" *.txt` across 60k+ texts | 50-80 quotes/hour |
| My Kindle highlights | Export via Readwise → CSV filter | 200+ personal highlights |
| Reddit API (r/quotes, r/getdisciplined, niche subs) | PRAW script, filter by score >500, length 50-180 chars | 30-40/week |
| AI generation (GPT-4o) | Prompted with niche + tone + character limit | Unlimited, but 60% discard rate |

The Kindle highlights are gold because they're already filtered by *me*—stuff I actually found meaningful.

### 2. Cleaning & Filtering (The Real Work)

Raw output is garbage. I run every candidate through this checklist in a Python script:

```python
def passes_filters(quote):
    # Length: merch works best at 60-160 chars
    if not 60 <= len(quote) <= 160:
        return False
    # No proper nouns (trademark risk)
    if re.search(r'\b[A-Z][a-z]+\b', quote):  # crude but catches most
        return False
    # No first-person singular (limits audience)
    if re.search(r'\bI\b|\bmy\b|\bme\b', quote, re.I):
        return False
    # Must have emotional verb or contrast
    if not re.search(r'\b(choose|build|break|create|fail|win|lose|start|stop|fear|hope|love|hate)\b', quote, re.I):
        return False
    return True
```

This kills 70% of AI output and 40% of scraped quotes. The proper-noun filter is aggressive—it catches "Einstein said" but also "Friday feels." I accept false positives over lawsuits.

### 3. Trademark Check (Non-Negotiable)

Every surviving quote gets run through the USPTO TESS database via their API. I check:
- Exact phrase (live + dead marks)
- Key 3-4 word combinations
- Class 25 (apparel) and Class 16 (prints/posters)

Cost: $0. API rate limit: 5/sec. I batch 500 quotes overnight. Typical clearance rate: 85%.

**One hard lesson**: "Good vibes only" is dead in 12 classes. "Progress over perfection" has 47 live marks. I keep a local SQLite cache of checked phrases so I never re-query.

### 4. Design-Ready Formatting

Clean quotes go to a Google Sheet with columns:
- `quote` | `niche` | `tone` | `char_count` | `word_count` | `line_breaks_suggested` | `cleared_date`

The `line_breaks_suggested` column is a heuristic: break at 35-40 chars for vertical text, 60-70 for horizontal. Saves me manual tweaking in Canva/Figma.

I export niche-specific CSVs for batch upload to Placeit, Canva Bulk Create, or my custom Photoshop script.

## Numbers That Matter

- **Setup time**: 6 hours (scripts + API keys + sheet structure)
- **Ongoing**: 15 minutes/week (run Reddit script, batch trademark check, export CSVs)
- **Output**: 300-500 cleared quotes/month across 8 niches
- **Conversion**: Designs using these quotes outperform my old manual picks by ~22% CTR (tracked via Merch Informer on 400+ listings)

## The Honest Limitation

**The system cannot generate *cultural specificity*.**

It will never give you "Debugging is like being the detective in a crime movie where you're also the murderer" (a real dev joke that sold 400+ shirts). That requires *lived context*—knowing the niche's inside jokes, pain points, and language quirks.

I still spend 30 minutes/week manually mining:
- Niche Discord/Slack conversations
- Comment sections on top niche YouTube channels
- Amazon review language on bestselling niche books
- My own customer messages

Those 30 minutes produce maybe 5 quotes. But they're the ones that hit 4-figure months.

## If You're Starting Today

1. **Don't build the trademark checker first.** Use Merch Informer's bulk check ($29/mo) or manual TESS for your first 100. Validate the workflow pays off.
2. **Pick one niche.** "Programming humor" beats "motivation." Specificity sells.
3. **Start with Kindle highlights + public domain.** Zero API keys, zero cost, immediate signal.
4. **Track which quotes actually sell.** Feed winners back into your AI prompts as few-shot examples.

The automation handles volume and legal safety. You handle the soul. That division hasn't changed in three years of running this.
