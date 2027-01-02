# Zero-cost automation

# How I Run Critical Background Automations for Exactly Zero Dollars

Most automation advice pushes you straight into a paid SaaS subscription. When you search for ways to connect an API to a database or trigger scheduled jobs, the standard recommendation is to open an account with Zapier, Make, or a managed cloud runner. Those platforms are convenient until you cross their execution limits, at which point a few simple recurring tasks start costing $30 to $100 every single month.

If your automations are text-heavy, rely on standard APIs, and process data on periodic schedules, paying for infrastructure is completely unnecessary. 

I run a multi-stage data collection and notification pipeline that runs dozens of times a day, touches three APIs, updates a remote datastore, and alerts me on failure. The monthly infrastructure cost is zero. 

Here is the exact architecture, the configuration files, and the technical trade-offs you need to accept when eliminating platform fees.

---

## The Zero-Cost Architecture

To build a reliable automated system without paying hosting fees, you need three discrete layers:

1. **A Scheduler & Runner:** Something to wake up on a cron schedule or receive incoming webhooks, execute code, and shut down.
2. **Persistent Storage:** A lightweight database to store state so your script knows what it has already processed.
3. **Notification Channels:** A reliable sink to receive outbound payloads, alerts, or summaries.

Here is the stack I use:

```
[ GitHub Actions Cron ] ---> [ Runner Script (Python/Node) ]
                                    |
          +-------------------------+-------------------------+
          |                                                   |
          v                                                   v
[ Remote Database (Turso/libSQL) ]                [ Outbound Alert (Discord Webhook) ]
(Checks/Writes State)                             (Sends Formatted Output)
```

### 1. The Runner: GitHub Actions

GitHub gives public repositories unlimited Actions minutes, and private repositories receive 2,000 free minutes per month on Linux runners. 

If a scheduled script takes 15 seconds to execute and runs every two hours (12 runs per day), you consume roughly 90 minutes of runner time per month. That leaves more than 95% of your private tier allocation intact.

### 2. The State Layer: Turso (Embedded SQLite)

Automations almost always fail if they are stateless. If you scrape a feed or poll an API without recording what you processed on the previous run, you end up re-processing duplicates or spamming downstream channels.

Turso provides an edge SQLite database with a generous free tier (billions of row reads and 9 GB of storage). Because it communicates over HTTP via libSQL, your serverless jobs can query it instantly without connection pool management.

### 3. The Notification Layer: Discord Webhooks

Email APIs charge for volume or throttle unverified domains. Push notification services often require dedicated apps. 

Discord channels with incoming webhooks handle markdown, allow structured embeds, support file attachments, and cost nothing. Creating a private Discord server and dropping webhooks into dedicated channels gives you an administrative dashboard with zero setup time.

---

## Step-by-Step Implementation

Here is an end-to-end example: a scheduled Python runner that fetches an external JSON feed, checks a database to ignore previously seen records, saves new records, and pings a webhook.

### Step 1: Initialize
