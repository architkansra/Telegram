# AI tools for passive income

# How I Built a Small Passive Income Stream Using AI Tools (and What Actually Stuck)

I started with a $0 budget and one free weekend. The goal was a single repeatable income stream that did not require me to trade hours for dollars. After testing a dozen setups across three months, only two survived. Here is the exact stack, the real numbers, and the one trade-off nobody mentions.

## The two setups that actually paid

### 1. Niche template pack

I built 12 Notion templates for freelancers: client onboarding, invoice tracker, content calendar, proposal generator, and similar. I used ChatGPT to draft the copy blocks and Claude to tighten the structure and catch inconsistencies. The templates themselves were hand-built in Notion, with roughly 20% of the content AI-generated and 80% manual polish.

I listed them on Gumroad as a bundle at $9. First month: 14 sales, about $126 after fees. Six months later, with zero marketing beyond one post in a Notion-focused community, the bundle still moves 4 to 8 copies per month.

Steps I followed:

1. Pick a niche with clear search intent but low competition. I validated by typing keywords into Etsy search and checking Google Trends for steady, flat demand rather than spikes.
2. Generate a first draft of each template section with AI, then manually rebuild every formula, relation, and filter so nothing breaks for buyers.
3. Export as a shareable template link, write a 300-word listing with three screenshots, and price between $7 and $12 to reduce purchase friction.
4. Add a short FAQ to cut support emails to near zero.

### 2. Automated niche newsletter

I wrote a small Python script that pulls five RSS feeds daily, sends each item through the OpenAI API for a one-paragraph summary, and assembles a digest. The digest goes out through Beehiiv. Once the list crossed 500 subscribers, I sold a single sponsor slot per issue.

Numbers: it took about three months to reach 500 subscribers. At 800 subscribers, one sponsor slot sold for $50 per issue. API cost per issue runs around $0.02 using gpt-4o-mini. Hosting is free.

Minimal version of the pipeline:

```python
import feedparser, openai, os

feeds = [
    "https://example.com/feed.xml",
    # add up to 5
]

items = []
for url in feeds:
    parsed = feedparser.parse(url)
    for e in parsed.entries[:3]:
        items.append({"title": e.title, "link": e.link})

digest = []
for it in items:
    r = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user",
                   "content": f"Summarize in one sentence: {it['title']} {it['link']}"}],
    )
    digest.append(r.choices[0].message.content)

print("\n".join(digest))
```

I schedule it with a cron job and pipe the output into Beehiiv's API.

## What did not work

- AI-generated SEO blogs. Traffic flatlined after routine algorithm updates and ad revenue never exceeded a few dollars per month.
- Print-on-demand with AI art. Margins sat around 15% and return rates ate the rest.
- Selling prompts as products. The market saturated fast and support load was high relative to price.

## The honest trade-off

Passive income built on AI tools is 90% upfront work and 10% maintenance. The AI speeds up drafting, but it does not replace distribution. You still need one channel you own, whether that is search traffic, a community, or an email list. If you skip
