# AI tools for passive income

# Building Passive Income with AI: A Practical Blueprint

I started by picking a niche that I understood well: personal finance tips for beginners. The goal was to create a site that could generate revenue without daily manual effort, using AI to handle the heavy lifting.

## Step 1: Automated Content Gathering  

I built a Scrapy spider that pulls the latest headlines from a curated list of finance RSS feeds. The spider runs on a schedule through GitHub Actions, fetching roughly 500 new items each day.  

```python
import scrapy
from datetime import datetime

class FinanceSpider(scrapity.Spider):
    name = "finance"
    start_urls = ["https://example-finance-rss.com/feed.xml"]
    
    def parse(self, response):
        for item in response.css("item"):
            yield {
                "title": item.css("title::text").get(),
                "link": item.css("link::text").get(),
                "pub_date": item.css("pubDate::text").get(),
                "scrape_time": datetime.utcnow().isoformat()
            }
```

## Step 2: AI‑Powered Summarization  

Each headline and its short article are sent to OpenAI’s GPT‑4 via the `/v1/chat/completions` endpoint. I use LangChain to chain a prompt that extracts a 2‑sentence summary while preserving the key takeaway.

```python
from langchain import PromptTemplate, LLMChain
from langchain_openai import ChatOpenAI

summary_template = PromptTemplate(
    input_variables=["text"],
    template="Summarize the following finance article in two concise sentences, focusing on actionable advice: {text}"
)

llm = ChatOpenAI(model="gpt-4", temperature=0.3)
summarizer = LLMChain(llm=llm, prompt=summary_template)

def summarize(text):
    return summarizer.run(text=text)["summary"]
```

The cost is roughly $0.08 per 1,000 tokens; processing 2,000 articles per month adds about $0.16 to my monthly compute bill.

## Step 3: Content Publication  

Summaries are stored in a Notion database via its API. A nightly GitHub Action pulls new entries, generates a Hugo markdown file for each, and pushes to the repository. Hugo builds a static site that is deployed to Netlify with a single click.

```yaml
name: Build Site
on:
  schedule:
    - cron: "0 2 * * *"
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build Hugo site
        run: hugo
      - uses: peaceiris/actions-gh-pages@v3
        with:
          github_token: ${{ secrets.GITHUB_TOKEN }}
          publish_dir: ./public
```

## Step 4: Monetization  

I embed affiliate links using Thrive Architect. Each article includes a “Top 3 Tools” section with tracked links that generate commissions. Additionally, I added a serverless Cloudflare Worker that injects Google AdSense tags after the content, ensuring ads appear only on pages with at least 300 words to avoid policy violations.

## Step 5: Analytics & Optimization  

I monitor traffic with Plausible, which shows an average of 5,000 monthly pageviews. The conversion rate for affiliate clicks sits around 2 %, while ad revenue averages $30 per month. After deducting the $0.16 compute cost, the net passive income is roughly $149.84.

## Honest Limitation  

The main trade‑
