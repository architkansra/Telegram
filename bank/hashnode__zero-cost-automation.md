# Zero-cost automation

# Zero-Cost Automation: My Self-Hosted Stack

I run my automation on hardware I already own. No monthly subscriptions. No cloud credits. The only recurring cost is electricity, which I would pay anyway. Here is the exact stack I use and how I put it together.

## The stack

I use four pieces. None of them charge me a cent.

- **n8n**, self-hosted via Docker. This is the workflow engine.
- **GitHub Actions**, used only to keep a lightweight wake-up script alive. Public repositories get 2,000 free minutes per month, which is more than enough for a once-a-day ping.
- **Telegram Bot API**. Free. No rate limits that affect my volume.
- **Google Apps Script**. Free. I use it as a write-only log destination because it accepts HTTP POST requests and stores data in a Sheet without me managing a database.

All of this runs on a single Raspberry Pi 4 that was already sitting on my desk. If you do not have spare hardware, the same logic works on any machine that can run Docker, but you need something that stays powered on.

## The workflow: price monitor to Telegram

I built one workflow that checks a product page every 15 minutes and messages me when the price drops below a threshold.

Step 1: Install Docker on the Pi and run n8n.

```
docker run -it --rm --name n8n -p 5678:5678 -v n8n_data:/home/node/.n8n n8nio/n8n
```

Step 2: Open n8n in a browser at `http://<pi-ip>:5678`. Create a new workflow.

Step 3: Add a Cron trigger node. Set it to run every 15 minutes. I use `*/15 * * * *`.

Step 4: Add an HTTP Request node. Point it at the product page I want to watch. Set the response format to String.

Step 5: Add a Function node to parse the price. I look for a specific CSS class in the HTML and extract the number. If the page structure changes, this breaks, so I keep the selector simple.

```
const html = $json["html"];
const match = html.match(/<span class="price">\$([\d,.]+)<\/span>/);
return match ? [{ price: parseFloat(match[1].replace(/,/g, "")) }] : [];
```

Step 6: Add an IF node. If `price` is less than my target (for example, 49.00), continue. Otherwise, stop.

Step 7: Add a Telegram node. I created a bot with @BotFather, copied the token, and added my chat ID. The message says: `Price dropped to $X. Check the link.`

Step 8: Add a Google Apps Script node. I deployed a web app that accepts a POST request with the price and timestamp, then appends it to a Sheet. This gives me a history I can scroll through later without opening Telegram.

Step 9: Save and activate. n8n now runs this loop forever as long as the Pi is on.

## Keeping it alive without paying for uptime

The Pi is on my home network, but my ISP occasionally resets the router, which changes the local IP. I do not want to check manually. So I use a GitHub Action that runs once per day. It pings a dynamic DNS hostname I set up for free. If the ping fails, it sends me a Telegram alert telling me the home IP likely changed. I then update the DNS record and the n8n webhook URLs if needed.

That Action uses about 10 minutes per month. The remaining 1,990 minutes stay unused.

## One
