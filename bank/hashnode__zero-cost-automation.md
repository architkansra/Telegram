# Zero-cost automation

# Building a Zero-Cost Automation Engine: My Hands-On Guide to Free Tools

I used to spend hours every week manually copying data from emails into spreadsheets, tagging leads in a CRM, and posting updates to social media. It was tedious, error-prone, and frankly, boring. The turning point for me came when I decided to stop paying for expensive automation platforms and start building my own workflow using only free, open-source, or freemium tools.

The result? A fully automated system that runs 24/7 without a monthly subscription fee. It wasn’t magic, but it did require some specific choices and a willingness to tweak code when things broke. Here is exactly how I built it, the tools I used, and the one major trade-off you need to accept.

## The Core Philosophy: Connect the Dots, Don’t Buy the Bridge

Most automation platforms (like Zapier or Make) charge you for every "task" or "step." To go zero-cost, you need to use tools that have generous free tiers or are completely free, and connect them using APIs or webhooks that don’t incur per-action fees.

I focused on three pillars:
1. **Trigger:** Where the data comes from (e.g., a new email, a form submission).
2. **Logic:** What happens to that data (filtering, formatting).
3. **Action:** Where the data goes (a spreadsheet, a database, a notification).

## The Toolkit I Actually Use

I didn’t use a single platform for everything. Instead, I stitched together these free tools:

### 1. n8n (Self-Hosted or Cloud Free Tier)
This is the engine. n8n is a workflow automation tool that is "fair-code" licensed. You can use their cloud version for free up to a certain number of executions per month (usually 1,000–2,000, which is plenty for small projects), or you can self-host it on a cheap VPS or even a Raspberry Pi for absolute zero cost.

I chose the cloud free tier to start because it required no server management. It handles the logic: "If this happens, do that."

### 2. Google Sheets + Google Apps Script
For data storage and simple logic, Google Sheets is unbeatable. It’s free, and it has a built-in scripting language (Apps Script) that can trigger webhooks. I used this as the "brain" for simple data transformations. For example, if a lead comes in, I’d use a simple script to check if the email domain is valid before passing it to the next step.

### 3. Telegram Bot
For notifications, I use Telegram. It’s free, reliable, and has a simple API. I created a bot that sends me a message whenever a critical task completes. This is better than email because it’s instant and doesn’t get buried in spam.

### 4. GitHub Actions (for API Calls)
If you need to trigger an action based on a code repository update or a scheduled time, GitHub Actions is free for public repositories and has a generous monthly allowance for private ones. I used it to run a simple Python script that fetches data from an API and posts it to my n8n webhook.

## A Concrete Example: Automating Lead Capture

Let’s say I have a simple contact form on my website. Here’s how I automated the process without spending a dime:

1. **The Trigger:** I used **Formspree** (free tier) to handle the form submissions. When someone submits the form, Formspree sends a POST request to a webhook URL.
2. **The Logic:** That webhook URL points to my **n8n** workflow. In n8n, I added a "Webhook" node. When it receives the data, it passes it to a "Function" node where I wrote a simple JavaScript snippet to clean up the email address (remove extra spaces, convert to lowercase).
3. **The Action:** The cleaned data is then sent to a **Google Sheet** via the Google Sheets API (using a free service account). Simultaneously, n8n sends a message to my **Telegram bot** with the lead’s name and email.

That’s it. No paid Zapier. No paid Make. Just free tools talking to each other.

## The One Honest Limitation: Maintenance Overhead

Here’s the trade-off: **You pay with time, not money.**

When you use a paid automation platform, they handle the API changes, the rate limits, and the error handling. When you build your own zero-cost stack, you are the support team.

For example, if Google changes its API authentication method, your script breaks. If Formspree hits its daily limit, your form stops working. I spend about 2–3 hours a month checking my workflows, updating API keys, and debugging errors. If you’re not comfortable reading error logs or tweaking a JSON payload, this might feel overwhelming. But if you’re willing to learn a little bit of basic API handling, it’s a small price to pay for $0 monthly bills.

## How to Get Started Today

1. **Sign up for n8n** (cloud free tier) and create a simple workflow that triggers on a webhook.
2. **Create a Telegram bot** and get your bot token.
3. **Set up a Google Sheet** and enable the Apps Script editor.
4. **Build one simple workflow:** Trigger a webhook -> Send a message to Telegram -> Log to a Sheet.
5. **Test it.** Break it. Fix it.

Once you have that one workflow working, you’ll see the pattern. Every automation is just a series of these small steps. The beauty of zero-cost automation is that you can experiment freely. If a workflow doesn’t work, you delete it and try again without worrying about burning through your monthly task allowance.

Start small. Automate one repetitive task. Then another. Before you know it, you’ll have a system that works for you, not the other way around.
