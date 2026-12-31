# Automation side hustles

# Automating Side Hustles: A Practical Guide

I have built several automation side hustles that generate steady extra income without requiring daily manual effort. The key is to identify a repeatable process, connect the necessary tools, and let the system run on its own.

## 1. Affiliate Review Bot

I created a bot that pulls product data from an RSS feed, writes a short review using a language model API, and publishes the article to a WordPress site. The workflow runs on a schedule that I set once, then the bot handles everything.

**Steps**
1. Register for a free account on **Zapier** and create a new Zap.
2. Choose **RSS by Zapier** as the trigger and set the feed URL to the product list.
3. Add an action **Webhooks by Zapier** to POST the product title and image URL to the **OpenAI** API.
4. In the OpenAI request, include a prompt that asks for a 150‑word review with a call‑to‑action link.
5. Add a second action **WordPress** to create a new post, map the title, content, and featured image, and set the status to “published.”
6. Test the Zap, then turn it on. I run this Zap once a day, which costs about 0.5 % of my monthly Zapier plan.

**Tools & Numbers**
- **Zapier** (Free tier for up to 100 tasks per month)
- **OpenAI** (GPT‑3.5, $0.0002 per 1,000 tokens; I use roughly 500 tokens per review)
- **WordPress** (hosted on a low‑cost shared plan)

**Result**
The bot produces an average of 30 reviews per week. After accounting for the API cost and Zapier fees, I net roughly $300 each month. The main limitation is that the language model sometimes inserts generic phrasing, requiring a quick manual edit before the post goes live.

## 2. Simple Web‑Scraping Service

Another side hustle I run is a web‑scraping service that gathers price data from e‑commerce sites and stores it in a Google Sheet. The sheet then feeds a Python script that calculates price trends and sends a summary email.

**Steps**
1. Sign up for a free **Make (Integromat)** account.
2. Build a scenario that starts with the **HTTP** module, sending a GET request to the target product page.
3. Use the **HTML to Text** module to extract the price element (CSS selector example: `.price_tag`).
4. Add a **Google Sheets** module to append the price, timestamp, and product ID to a sheet.
5. Set a schedule to run the scenario every 12 hours.
6. In the Google Sheet, create a simple **Google Apps Script** that runs daily, reads the new rows, computes the price change, and triggers a **Gmail** module to send a summary email.

**Tools & Numbers**
- **Make** (Free plan allows 1,000 operations per month; I use about 300)
- **Google Sheets** (no cost)
- **Python** (runs locally on a modest VM; I use version 3.11 with `pandas` and `requests` libraries)

**Result**
The script processes roughly 200 price points each day, generating a $250 monthly profit after covering the VM cost. The trade‑off is that sites occasionally change their HTML structure, which breaks the CSS selector and requires a quick fix.

## 3. Digital Template Marketplace

I also sell a set of ready‑to‑use Notion templates for freelancers. The product is delivered
