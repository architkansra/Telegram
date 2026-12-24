# Zero-cost automation

# Zero-Cost Automation: My $0 Monthly Stack

I used to pay monthly fees for automation until I rebuilt my workflows on free tiers and self-hosted tools. My automation stack now costs zero dollars per month.

The core of my setup is a Raspberry Pi 4 running Debian, though any always-on computer works. On it, I run n8n using Docker Compose. n8n is a workflow automation tool similar to Zapier or Make, but the self-hosted version is free. I expose it locally through Tailscale so I can reach it from outside my network without opening ports on my router.

Here is how I build a typical automation in this stack, step by step.

### Step 1: Pick a free trigger

I start with an event that costs nothing to monitor. One example I use regularly watches a public webpage for price changes. The trigger is a cron node in n8n set to run every six hours. Cron scheduling is built in and free.

If you do not have a server, GitHub Actions offers free minutes for public repositories, and Google Apps Script provides time-driven triggers at no cost. Both are valid starting points depending on what you are comfortable maintaining.

### Step 2: Process data without paid connectors

When the cron fires, an HTTP Request node fetches the target page. I parse the result with a Code node using JavaScript. For example, I extract a price string, convert it to a number, and compare it against the last recorded value stored in a simple JSON file on disk.

No paid middleware. No enterprise connector. Just JavaScript running in the n8n sandbox.

### Step 3: Send the alert through free channels

If the price drops, I send a message through a Telegram bot. Creating a bot via BotFather is free, and the Telegram Bot API has no subscription fee. I store the bot token and chat ID as n8n credentials so they are not hard-coded in the workflow.

For email, I use a free SendGrid account capped at 100 emails per day. For personal automation, that limit has never been a problem. Discord webhooks are another free option if your team lives in Discord.

### Step 4: Log everything locally

Every run writes to a CSV file on the Raspberry Pi using the Append node. I also push the same log to a private Git repository as a backup. This gives me an audit trail without paying for a logging service.

### Concrete numbers from my setup

- n8n Docker image: roughly 250 MB RAM idle
- Cron check interval: 6 hours
- Telegram messages per month: under 50
- GitHub private repo storage: well under the free limit
- Monthly cost: $0

### The honest limitation

Free tiers and self-hosting shift the burden from your wallet to your time. If the Raspberry Pi loses power, the automations stop. If n8n crashes, no one restarts it except me. There is no support ticket to file, and no uptime guarantee. I trade monthly fees for occasional debugging and manual restarts.

If you need mission-critical reliability with zero downtime, that trade-off may not be worth it. For personal scripts, price monitoring, and internal notifications, it works well.

To start, install Docker on any spare computer, pull the n8n image, and build one workflow that sends yourself a Telegram message every morning. From there, add more nodes until your manual tasks disappear.
