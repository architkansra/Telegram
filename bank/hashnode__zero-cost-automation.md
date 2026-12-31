# Zero-cost automation

# Zero-Cost Automation That Doesn’t Feel Like a Hack

I first needed to sync a Google Sheet with a Telegram channel without paying for middleware, so I built a chain of free tools that still runs without manual intervention. If you’re looking to automate repetitive tasks without opening your wallet, here’s exactly how I do it, the specific tools I rely on, and the one trade-off I’ve learned to live with.

## The Toolchain (All Free, No Trials That Expire)

I stay away from freemium traps that lock core features behind paid tiers. Instead, I use tools that have stable free tiers or are open-source by design:

- **Google Apps Script** – writes directly to Google Sheets, triggers on a schedule, and makes HTTP requests. No server costs, and the script editor is built into every Sheet.
- **IFTTT (free tier)** – handles simple “if this, then that” logic. I use it to push notifications or append rows to a Sheet when a specific event occurs.
- **Telegram Bot API** – free to create, and the bot can receive webhook posts or polling requests. I send messages from a script in under a second.
- **cron-job.org** – a lightweight free cron service that hits a public URL every hour. I use it to trigger the Apps Script when I don’t need instant responsiveness.

## Step-by-Step: Setting Up a Basic Automation

If you want to replicate this, here’s the concrete workflow I follow:

1. **Create a Telegram bot** via @BotFather, grab the token. Keep the chat ID handy—you’ll hardcode it in the script.
2. **Set up a Google Sheet** with two columns: `timestamp` and `message`. This will be the log and the source of what gets posted.
3. **Open the Script editor** (Extensions → Apps Script), paste this minimal script:

```javascript
function sendToTelegram() {
  const token = 'YOUR_BOT_TOKEN';
  const chat_id = 'YOUR_CHAT_ID';
  const message = 'Automated update: ' + new Date().toLocaleTimeString();
  const url = `https://api.telegram.org/bot${token}/sendMessage?chat_id=${chat_id}&text=${encodeURIComponent(message)}`;
  UrlFetchApp.fetch(url);
}
```

4. **Add a time-driven trigger** (clock icon → Add Trigger → choose `sendToTelegram` → “Time-driven” → “Hour timer”). This runs the script every hour for free.
5. **In IFTTT**, create a applet: “If Date Every Day → Then That → Webhook” – I use this to inject custom messages from my phone without opening the Sheet.

The whole chain takes about fifteen minutes to set up, and once it’s running, it requires zero monthly spend.

## The One Honest Limitation

The trade-off is latency. Because I’m relying on a free cron service and Google’s Apps Script free quota, the automation runs on a schedule (hourly, in my case) rather than instantly. If you need sub-minute responsiveness, you’ll eventually hit a paid webhook service or a VPS. I’ve accepted that for my use case—a daily summary or status check—hourly is plenty, and the zero cost is worth the slight delay.

## Why This Stays Useful Months (or Years) From Now

None of the tools I’ve listed are chasing venture capital–driven feature bloat or shutting down free tiers on a whim. Google Sheets and the Telegram API have been stable for a decade. IFTTT’s free tier, while occasionally tightening, still covers the basic triggers I need. I’ve built this automation on principles—open APIs, scheduled scripts, self-contained data—rather than on any single product’s roadmap. That’s why
