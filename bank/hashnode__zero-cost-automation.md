# Zero-cost automation

# How I Run Online-Earning Automation on a $0 Budget

I used to spend forty-five minutes every morning copying prices from competitor pages into a Google Sheet, then emailing the list to three affiliate partners. It was repetitive, boring, and easy to forget. I decided to remove the manual work without spending money on software subscriptions.

Here is the exact stack I use, what it costs, and where it falls short.

## The zero-cost stack

I run everything on free tiers or self-hosted open-source tools. Nothing here requires a credit card.

- **n8n** (self-hosted): visual workflow automation. I run it inside Docker on a free ARM compute instance.
- **Google Sheets**: acts as the database and front-end dashboard.
- **Telegram Bot API**: sends instant alerts when a workflow triggers.
- **GitHub Actions**: serves as a backup scheduler that pings my n8n webhook if the main instance goes quiet.
- **Cloudflare Workers**: hosts a tiny endpoint that receives webhooks from external services and forwards them to n8n.

Total monthly cost: $0.

## The workflow I built

I monitor product pages for price drops. When a tracked item falls below a threshold, the system logs the row in a sheet and sends me a Telegram message with an affiliate link ready to paste.

### Step 1: Host the automation engine

I provisioned an always-free ARM instance, installed Docker, and launched n8n with a persistent volume so workflows survive restarts. The instance gives me four OCPUs and 24 GB of memory, which is more than enough for a few dozen scheduled jobs.

### Step 2: Set up the data sheet

I created a Google Sheet with these columns:

| URL | CSS Selector | Target Price | Last Seen | Status |
|-----|--------------|--------------|-----------|--------|

I list ten product URLs. The selector points to the price element on each page. The target price is my buy-in threshold.

### Step 3: Build the n8n workflow

The workflow runs on this schedule:

1. **Cron trigger** every thirty minutes.
2. **HTTP Request** fetches the HTML of the first URL in the sheet.
3. **HTML node** extracts text using the CSS selector from column B.
4. **IF node** compares the extracted number to the target price in column C.
5. If the price is lower or equal:
   - **Telegram node** sends a message: "Price alert: [URL] is now $[price]. Affiliate link: [link]"
   - **Google Sheets node** updates the "Last Seen" and "Status" columns.
6. The workflow loops through the remaining rows.

It processes about two thousand checks per month without hitting any paid limits.

### Step 4: Add a dead-man’s switch

Free compute instances can sleep or lose connectivity. I added a GitHub Action that runs hourly. It sends a GET request to my n8n health-check webhook. If n8n does not respond with `200 OK`, the Action sends me a Telegram alert so I know the automation stopped.

## One honest limitation

The free ARM instance is not guaranteed uptime. The cloud provider can reclaim capacity, and when that happens my Docker container stops. I have spent Saturday mornings rebuilding the instance and re-importing workflow JSON files because I did not want to pay five dollars a month for a guaranteed VPS. The trade-off is clear: zero monthly cost means I trade my own maintenance time instead of paying a provider to keep the engine running.

If you are comfortable fixing SSH connections and Docker logs, this setup pays for itself in saved time. If you need guaranteed reliability with zero hands-on maintenance, zero-cost automation will eventually cost you more in lost hours than it saves in subscription fees.
