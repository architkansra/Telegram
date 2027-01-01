# Zero-cost automation

# Zero-Cost Automation: Running Reliable Workflows Without Subscription Fees

Automation used to feel like something you needed a budget for. A few years ago, I spent money on Zapier and IFTTT just to move data between the handful of apps I used daily. What I didn’t realize was that most of what I was paying for was just a few lines of logic I could replicate for free, using tools I already had access to. Over time, I rebuilt my entire personal productivity stack without spending a dime on recurring subscriptions. Here’s exactly how I did it, the tools I rely on, and the one trade-off I’ve learned to live with.

### What “zero-cost” actually means

When I say zero-cost, I’m not talking about free trials that expire or freemium tiers that silently reduce your limits after a month. I’m talking about tools and workflows that remain functional indefinitely without requiring a credit card. The foundation is usually one of three things:

1. **Self-hosted open-source software** – you install it once on a server, a cheap VPS, or even your own machine, and it stays free forever.
2. **Built-in automation from platforms you already pay for** – Google Workspace, Microsoft 365, and many SaaS products include scripting or integration features that most users never touch.
3. **Shell-level tools** – cron, bash, Python, and built-in OS schedulers that have been around since the 1970s and require no ongoing fees.

I landed on a hybrid approach. Most of my automation runs on a combination of Google Sheets macros, n8n (self-hosted via Docker), and the occasional bash script triggered by a cron job. None of these cost anything per month, and all of them have been stable for years.

### A concrete, step-by-step example

Let’s say you need to pull daily stock prices into a Google Sheet, format them, and email a summary every morning. Here’s how I’d set it up for free:

1. **Google Sheets + IMPORTHTML** – I use `=IMPORTHTML("https://finance.yahoo.com/quote/AAPL/history", "table", 1)` to pull the latest close price directly into a cell. No API keys, no third-party service. The formula updates when the sheet recalculates.
2. **Google Apps Script for email** – I open the Sheet’s script editor (`Extensions ▶ Apps Script`) and write a simple function that reads the price cell, formats a message, and sends it via `MailApp.sendEmail()`. I’ve had this running on a daily trigger for over two years without touching the code.
3. **n8n self-hosted for more complex logic** – If I need branching logic (e.g., “if price drops below X, send a different alert”), I spin up n8n in a Docker container on a $5/month VPS (or even on a home server with no cost). n8n’s free, open-source license means I pay nothing for the software itself, and I can connect it to Google Sheets, SMTP, and Slack without hitting per-execution fees.

The whole thing takes about 20 minutes to set up, and once it’s running, it just works. No monthly invoices, no “your free tier limit is now 100 runs per month” notifications.

### Tools I’ve come to rely on

| Purpose | Free Tool | Why It Stays Free |
|---------|-----------|-------------------|
| Visual workflow building | n8n (self-hosted) | Open-source MIT license; you pay for the server, not the software |
| Spreadsheet automation | Google Sheets + Apps Script | Google’s free tier includes full script execution and triggers |
| Simple scheduling | cron (Linux/mac
