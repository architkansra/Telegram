# Zero-cost automation

# Automating Repetitive Work Without Spending Money

The first automation I built for zero dollars was a script that checked a vendor's pricing page every 60 minutes and sent me a Telegram message when the cost dropped below a threshold I set. It ran on an old laptop under my desk and cost nothing except the electricity I was already paying. That experience taught me that most automation does not require a monthly subscription. It requires a repeatable task and a free place to run code.

## The free stack I rely on

I use four tools that have genuine free tiers, not just trials.

**Google Apps Script** runs JavaScript in the cloud at no charge. I use it to read emails, write to Google Sheets, and hit public APIs. The daily quota is generous enough for personal workflows: roughly 100 minutes of execution time per day and 20,000 calls to most Google services.

**n8n** is a workflow automation tool I self-host on the same old laptop. The desktop app is free, and the self-hosted version is free if you provide the hardware. I connect it to webhooks, HTTP requests, and SQL databases without paying for per-task credits.

**GitHub Actions** gives free minutes for public repositories and a smaller but usable allotment for private ones. I use it to run nightly checks that do not need a computer left on at home.

**Telegram Bot API** is completely free for sending messages. I created a bot through BotFather, copied the token, and used it as a notification channel for every script I write.

## A concrete automation: price monitoring

Here is the exact workflow I run for zero cost.

1. **Target:** A public product page that lists a price in a `<span class="price">` element.
2. **Checker:** A Google Apps Script bound to a Google Sheet. It fetches the HTML, extracts the price with a regular expression, and compares it to the last known price stored in the sheet.
3. **Trigger:** A time-driven trigger in Apps Script set to run every hour. This costs nothing and requires no server.
4. **Alert:** If the price is lower than the previous value, the script sends a POST request to `https://api.telegram.org/bot<TOKEN>/sendMessage` with my chat ID and the new price.
5. **Log:** Every run appends a row to the sheet with the timestamp, price, and whether an alert fired.

The sheet now contains months of price history. I did not pay for a scraping service, a database, or a messaging platform.

## Where free automation breaks

The honest trade-off is reliability. When you run on free tiers and self-hosted hardware, there is no support team to call when something changes. A website can update its HTML structure, a free API can tighten its rate limit, or a laptop can go to sleep and stop your cron job. My price monitor has failed silently before because the vendor changed one class name. I only noticed days later when I manually checked the page and saw the price had already dropped and recovered. Free automation works well, but you accept that you are the on-call engineer.

## Keeping it running for the long term

I treat zero-cost automation like infrastructure, not a magic button. I keep a text file with every bot token, webhook URL, and trigger schedule so I can rebuild a broken workflow in minutes. I also avoid chaining too many free services together. If one link in the chain changes its terms, the whole automation dies. Keeping each piece independent means I only replace one part instead of rebuilding everything.

If you have a repetitive digital task and an hour to spend, you can probably automate it for nothing. Start with one trigger, one action, and one free tool. The rest follows.
