# AI workflows

# How I Turn One Article Into Twelve Assets With an AI Workflow

I publish four long-form articles each month for my niche sites. Until I automated the distribution, I spent most of my time rewriting the same ideas for social platforms and email newsletters instead of writing new content. Now I run a repeatable AI workflow that takes one finished article and produces twelve distribution assets across three channels before I finish my first cup of coffee.

Here is the exact stack and process I use.

## The tool stack

- **Notion** — source database for finished articles and status tracking
- **Make.com** — automation glue that moves data between apps
- **OpenAI API** (GPT model) — rewriting and formatting engine
- **Google Sheets** — performance log and publishing ledger
- **MailerLite** — email list and broadcast scheduler
- **Buffer** — social queue for X and LinkedIn

Total monthly cost for the AI portion sits around $12–$18 depending on volume. Everything else is already part of my publishing stack.

## The workflow, step by step

**Step 1: Lock the source article in Notion.**  
When an article is finalized, I change its status to "Ready for Repurposing" in my Notion database. That status change triggers the Make scenario.

**Step 2: Pull the article into the AI.**  
Make grabs the article title, URL, and full body text. It sends the text to the OpenAI API with a system prompt I wrote once and have not changed in months. The prompt instructs the model to act as an editor who knows my voice, not a generic content generator.

**Step 3: Generate the derivative assets.**  
The API returns four outputs in one call:
1. A 250-word email newsletter version with a subject line and three bullet points.
2. A threaded X post (five tweets, under 280 characters each).
3. A LinkedIn article-style post (around 600 words, with a hook and line breaks).
4. A short summary for a resource page on my site.

**Step 4: Human review in Notion.**  
I open the Notion record and read the four outputs. I change nothing about the facts in the original article, but I do tighten phrasing and delete any AI flourishes that sound like marketing copy. This review takes eight to twelve minutes per article.

**Step 5: Push to distribution.**  
Make creates a draft in MailerLite, adds rows to Buffer for the social posts, and appends a row to my Google Sheet with the publication date, channel, and asset type. I manually hit send on the email and social queue.

**Step 6: Log results.**  
Seven days after publication, I record open rates, click-throughs, and follower growth in the same Google Sheet row. I use that sheet to decide which article types deserve the workflow treatment next month.

## Numbers I actually track

From one cornerstone article, I get twelve assets (four formats × three channels, though I sometimes skip LinkedIn if the topic is too narrow). My time investment per article dropped from roughly three hours of manual rewriting to about fifteen minutes of review and dispatch. Over four articles a month, that is roughly ten hours reclaimed. My email list grows at a rate of about one new subscriber per forty visitors who arrive from these repurposed posts.

## The honest limitation

The AI will occasionally invent a statistic or attribute a quote to the wrong source if I do not give it strict guardrails. I estimate one factual slip in every five outputs when I skip review. The trade-off is speed versus accuracy: I gain ten hours a month, but I must read every line before it goes live, or I risk publishing errors under my name.

If you are already publishing long-form
