# Agent pipelines

# Building Agent Pipelines That Run Without Me

I started with a single Python script that scraped affiliate prices and emailed me when something dropped below a threshold. It worked for two days, then broke when the merchant changed their checkout page. I learned that scripts are fragile, but agent pipelines are not.

An agent pipeline is a chain of autonomous steps where each step handles a specific job and passes context to the next. I run mine to monitor product deals, draft comparison content, and push it to my WordPress sites. The whole thing costs me about $70 per month in API and tool fees, and it generates enough affiliate revenue to cover that cost ten times over.

Here is how I built it.

## The stack I use

- **n8n** for workflow orchestration (self-hosted on a $10 VPS)
- **OpenAI API** for reasoning and drafting (GPT-4o mini for classification, GPT-4o for writing)
- **SerpAPI** for search results
- **Google Sheets** as the state database and approval log
- **WordPress REST API** for publishing drafts

Total monthly spend: roughly $70, not including hosting.

## The pipeline, step by step

**Step 1: Trigger**
I run the pipeline on a schedule every six hours. It starts by reading a row from a Google Sheet that contains a product category, a target commission rate, and a maximum price.

**Step 2: Research agent**
The first agent takes the category keyword, queries SerpAPI, and returns the top ten listings. It extracts title, URL, price, and affiliate program name. I prompt it to ignore results from domains I have blacklisted.

**Step 3: Filter agent**
The second agent compares each listing against the rules in the Sheet. If commission is under 15 percent or price is over $200, it discards the result. It outputs a shortlist of three products.

**Step 4: Draft agent**
The third agent writes a 400-word comparison post. It includes an introduction, a table with the three products, pros and cons for each, and affiliate links. It saves the draft as a WordPress post with the status set to "pending."

**Step 5: Human gate**
Before anything publishes, the pipeline pauses and sends me a Slack message with the draft title and a link to the Sheet. I click "approve" or "reject." If I do nothing for twelve hours, the draft auto-deletes so I never forget a stale post.

**Step 6: Publish and log**
On approval, n8n calls the WordPress REST API to set the post to "publish." It then writes the post ID, URL, and timestamp back to Google Sheets so I can track performance later.

## Numbers that matter

- Pipeline runtime: about 90 seconds per run
- LLM tokens per run: roughly 4,000
- Cost per run: approximately $0.04
- Posts generated per month: around 120
- Conversion rate from pipeline traffic: between 1.2 and 2.1 percent, depending on the niche

## The honest limitation

The biggest trade-off is hallucination at scale. If the research agent pulls a wrong price or the draft agent invents a feature, the pipeline does not know it is wrong unless I catch it at the approval gate. I once had a pipeline publish a post recommending a product that had been discontinued six months earlier. Now I limit each pipeline to three agents maximum and always keep a human approval step before anything goes live. More agents means more latency, more cost, and more places for a single bad data point to corrupt the whole output.

## Maintenance checklist

I review the pipeline once a month. I check the Sheet for failed runs, prune black
