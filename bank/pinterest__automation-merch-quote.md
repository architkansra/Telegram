# Automation merch quote

# How I Automate Quote Research for Merch Designs Without Losing the Human Touch

I used to spend three hours every Sunday scrolling Pinterest, Instagram, and Goodreads hunting quotes that might sell on a t-shirt. Now a Python script does 80% of that work in twelve minutes. Here's the exact setup.

## The Pipeline

**Source scraping** — I pull from three public domain APIs: Project Gutenberg (expired copyright), Quotable (curated CC0), and a local SQLite dump of 47,000 verified public domain quotes I built from Stanford's corpus. No API keys, no rate limits, zero cost.

**Filtering logic** — The script scores each quote on four signals:
- Character count between 40–180 (fits most merch templates without wrapping awkwardly)
- Sentiment score above 0.3 on VADER (filters out depressing or aggressive lines)
- No proper nouns except universally recognized ones (Einstein, Buddha, Shakespeare — tested against a 2,000-name allowlist)
- Readability grade level 6–9 (Flesch-Kincaid — keeps it punchy)

**Output** — A CSV with columns: `quote`, `author`, `char_count`, `sentiment`, `grade_level`, `niche_tags`. The niche tags come from a keyword dictionary I maintain manually — 340 terms mapping to merch categories like "nurse humor," "developer sarcasm," "gym motivation."

## The Numbers

- **Input**: ~200,000 raw quotes across sources
- **After filters**: ~3,200 viable candidates per run
- **Manual review time**: 25 minutes to flag 150–200 winners
- **Design conversion**: ~12% of flagged quotes become published listings
- **Revenue per published design**: $3–$47/month (median $8) across Redbubble, TeePublic, and Merch by Amazon

## The Part I Still Do By Hand

The script can't judge *voice*. A quote scores perfectly on every metric but reads like a LinkedIn thought-leader post — sterile, performative, forgettable. I catch those. I also catch cultural landmines: a beautiful Rumi line that's actually a mistranslation beloved by wellness influencers but offensive to Sufi practitioners. The allowlist doesn't know context.

Once a quarter I spend an afternoon adding 20–30 niche tags the script missed — "left-handed problems," "introvert recharge," "ADHD tax" — because communities invent language faster than I can dictionary it.

## Tools Stack

- Python 3.11: `requests`, `pandas`, `vaderSentiment`, `textstat`
- SQLite for local quote store (47k rows, 12 MB)
- VS Code + Jupyter for review workflow
- Canva Pro bulk create (CSV → 50 designs in one click)
- Spreadsheet for tracking: niche, platform, publish date, 30-day revenue

## One Honest Trade-off

Automation floods the top of the funnel. You *will* design more duds. My publish-to-sell ratio dropped from 1:4 to 1:8 after scaling this way. But absolute winners per month tripled because volume compounds. If you only have five design slots a week, curate manually. If you can publish fifty, automate the grind and keep your taste for the final gate.
