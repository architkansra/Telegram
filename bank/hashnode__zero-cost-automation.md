# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I used to pay for a mid-tier automation platform until I realized I was spending twenty dollars a month to move data between three services I already had accounts for. I switched to a zero-cost stack built from free tiers, open-source software, and scripts that run on hardware I already own. It took one weekend to migrate, and my monthly automation bill is now exactly zero dollars.

Here is how I did it, and how you can replicate it without signing up for a single paid plan.

## The tools I actually use

I do not rely on one "automation app." I chain together a few free services, each handling one piece of the workflow.

**n8n (self-hosted)**  
This is the workflow engine. The self-hosted version is free to use on your own hardware. I run it inside Docker on an old laptop that stays plugged in at home. One command gets it running:

```bash
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
```

Because it is self-hosted, there are no operation limits. The only constraint is the machine it runs on and your own time maintaining it.

**GitHub Actions**  
For scheduled tasks that do not need a persistent server, I use GitHub Actions. Free accounts receive two thousand minutes of compute time per month. That is enough to run a daily scraper, a weekly report, or a nightly backup without touching a credit card.

A minimal workflow file looks like this:

```yaml
name: Daily Check
on:
  schedule:
    - cron: '0 9 * * *'
jobs:
  run:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - run: python script.py
```

**Google Apps Script**  
When I need to read or write to a Google Sheet, send an email, or trigger something from a Gmail label, I use Apps Script. It is built into every Google account and runs on Google's servers. Personal accounts can send up to five hundred emails per day and run time-driven triggers up to one hundred times per day, which covers most personal automation needs.

**Telegram Bot API**  
For notifications, I created a bot through BotFather and use the HTTP API to send messages. It is free, requires no monthly subscription, and works from any script that can make an HTTP request.

## A concrete pipeline: RSS to Telegram

I will walk through one real workflow I run: when a new item appears in an RSS feed, summarize it and send it to a private Telegram chat.

### Step 1: Get the feed
I use an HTTP Request node in n8n to fetch the RSS XML. I poll it every fifteen minutes. Because n8n is self-hosted, polling this often costs nothing extra.

### Step 2: Detect new items
I compare the latest item's GUID against a Google Sheet where I store previously seen IDs. If the GUID is not in the sheet, the item is new. I use a Google Apps Script webhook as the database layer, since it is free and persists data without me managing a database server.

### Step 3: Format the message
I use an n8n Set node to strip HTML tags and truncate the description to two hundred characters. I add the title, a link, and a short prefix so the Telegram message is scannable.

### Step 4: Send to Telegram
I send an HTTP POST to `https://api.telegram.org/bot<TOKEN>/sendMessage` with the chat ID and formatted text. The message arrives instantly.

### Step 5: Log the ID
I append the new GUID to the
