# Automation merch quote

# How I Automate Quote Research for Merch Designs (And Where It Still Falls Short)

I used to spend three hours every Sunday scrolling Goodreads, BrainyQuote, and Reddit threads hunting phrases that would fit on a t-shirt without looking cramped. Now a Python script does 80% of that work in twelve minutes. Here's the exact setup.

## The Pipeline

**Source layer** — I pull from three places via API: Project Gutenberg (public domain books), the Quotable API (curated short quotes), and a private CSV of 4,200 phrases I've manually vetted over two years. The CSV is the gold mine; the APIs are filler.

**Filter layer** — A single script (`filter_quotes.py`) runs every quote through four gates:

1. Character count: 18–95 chars (fits most POD layouts at 300 DPI)
2. Word count: 3–18 words
3. Profanity check via `better-profanity` library
4. Sentiment score > 0.3 using VADER (filters out "life is suffering" vibes that don't sell)

**Output** — Clean JSON array written to `/data/quotes_ready.json`. Each entry: `{"text": "...", "source": "gutenberg|quotable|manual", "chars": 42, "words": 9, "sentiment": 0.67}`.

## Numbers That Matter

- **Input volume**: ~18,000 raw quotes per run
- **Pass rate**: 11% survive all four gates
- **Manual review time**: 22 minutes for ~200 keepers
- **Usable per month**: 40–60 fresh phrases after deduping against my master library

I run this twice monthly. The manual CSV grows by ~300 entries per year — that's the compounding asset.

## Tools Stack

| Tool | Purpose | Cost |
|------|---------|------|
| Python 3.11 | Orchestration | Free |
| `requests` + `httpx` | API calls | Free |
| `better-profanity` | Clean filter | Free |
| `nltk` (VADER) | Sentiment | Free |
| `pandas` | CSV/JSON handling | Free |
| Notion | Manual review UI | $8/mo (personal) |

Total recurring cost: $8/month. One-time setup: ~6 hours.

## The Honest Limitation

**Automation cannot detect cultural timing.** 

The script happily serves "essential worker" quotes in 2025, "social distancing" phrases in 2023, and "YOLO" in 2012. I've shipped designs that flopped because the phrase felt *dated* even though it passed every technical filter. The fix is still manual: I scan the output for zeitgeist mismatch before sending to the design queue. No library solves this yet.

## One Workflow Tweak That Saved Hours

I added a "style tag" column to the manual CSV: `minimalist`, `vintage`, `typography-heavy`, `illustration-led`. When the design team requests "vintage camping quotes for mugs," I grep that tag instead of re-filtering everything. Cuts review time from 22 to 6 minutes for targeted batches.

---

**Next step if you're building this**: Start with the manual CSV. Scrape 200 quotes you personally like, tag them, and run the filter script against *only* that set. You'll learn the pipeline's quirks before scaling to APIs.
