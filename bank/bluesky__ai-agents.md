# AI agents

# Why I Stopped Chasing Every New AI Agent and Started Building One

I used to spend my evenings scrolling through Twitter, watching every new AI agent launch like it was the second coming. I’d sign up for the beta, test the prompt engineering, watch it write code, and then… nothing. The agent would sit there, a digital paperweight, until the next hype cycle hit.

The problem wasn’t the technology. It was the lack of a specific, boring, repeatable task.

Here is how I actually use AI agents to earn money, not just to look cool. I don’t use them for creative writing. I use them for data drudgery.

## The Strategy: The "Data Sifter" Agent

My primary agent isn’t a chatbot. It’s a script that runs on a cheap VPS (Virtual Private Server) and does one thing: it monitors specific RSS feeds and news APIs for keywords, then formats the results into a clean CSV file every hour.

I use **Python** with the `feedparser` library and a simple **OpenAI API** call for sentiment analysis.

### The Setup

1.  **The Trigger:** I subscribe to 50 niche RSS feeds (e.g., local real estate listings, specific stock market alerts, or domain name expirations).
2.  **The Filter:** The agent reads the title and snippet. If it contains my keywords (e.g., "foreclosure," "undervalued," "brand new"), it flags it.
3.  **The Enrichment:** It sends the flagged item to an LLM to determine if it’s "high value" based on a custom prompt I wrote.
4.  **The Output:** It appends the data to a Google Sheet via API.

### The Tool Stack

*   **Language:** Python 3.10+
*   **Library:** `feedparser` for RSS, `requests` for API calls.
*   **LLM:** OpenAI GPT-4o-mini (cheap, fast, good enough for classification).
*   **Hosting:** A $5/month DigitalOcean droplet or a free tier on Oracle Cloud.

### The Code Logic (Simplified)

```python
import feedparser
import openai

def process_feed():
    feed = feedparser.parse('https://example.com/rss')
    for entry in feed.entries:
        if 'keyword' in entry.title.lower():
            sentiment = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": f"Analyze this: {entry.title}"}]
            )
            # Save to CSV/Sheet
```

### The Honest Trade-Off

The trade-off is **context window limits**. If your RSS feed is too long, the LLM might miss the nuance. I solved this by only sending the title and the first 100 words of the summary. It’s not perfect, but it’s 95% accurate for my needs, and it costs me less than $0.01 per day in API fees.

### Why This Works

Most people try to make AI agents "think." I make them **act**. They don’t need to be smart. They need to be reliable.

I run this agent for three different niches. Each one generates a list of leads that I manually review. It’s not passive income, but it’s **leveraged income**. I spent 4 hours building it. It runs for years.

### How to Start

1.  Pick a niche you understand.
2.  Find 10 RSS feeds in that niche.
3.  Write a Python script that pulls the latest 10 items.
4.  Add an LLM call to filter them.
5.  Deploy it on a cheap server.

Don’t wait for a perfect agent. Build a boring one. It will pay for itself.
