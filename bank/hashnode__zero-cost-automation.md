# Zero-cost automation

# Zero-Cost Automation for Online Earnings

I run my online earning pipeline on zero software budget. Not a trial. Not a freemium plan that expires after thirty days. Zero. Every piece of infrastructure that moves money, tracks clicks, and sends alerts runs on free tiers and open-source tools I can host myself or run on public schedules.

Here is the exact stack I use, how I wire it together, and the one trade-off you have to accept.

## The zero-dollar stack

I keep the stack small so nothing breaks silently.

*   **GitHub Actions** — 2,000 free minutes per month for scheduled jobs and scripts.
*   **Make.com** — 1,000 free operations per month for routing data between apps.
*   **Google Apps Script** — free serverless JavaScript that reads and writes to Google Sheets.
*   **Google Sheets** — free database and dashboard for earnings logs.
*   **Telegram Bot API** — free instant notifications when a payout lands or a link breaks.
*   **Gmail** — free outbound email for follow-up sequences.

Nothing on this list requires a credit card to start, and none of them have a hard expiration date on the free tier.

## A concrete workflow: affiliate payout tracking

I promote a few digital products and used to check vendor dashboards manually to see if commissions had cleared. Now the pipeline does it for me.

**Step 1: Fetch the data**  
I write a Google Apps Script that hits the vendor’s public payout endpoint, parses the JSON response, and pulls out three fields: transaction ID, amount, and status. If the status is "paid" and the transaction ID is not already in my sheet, the script flags it as new.

**Step 2: Route through Make**  
The Apps Script sends a webhook to a Make scenario. Make checks whether the transaction ID exists in a Google Sheet row. If it does not, Make adds a new row with the date, amount, and source product.

**Step 3: Notify instantly**  
Make sends an HTTP request to the Telegram Bot API. My phone gets a message: "New payout: $47.00 from Product X. Logged in sheet."

**Step 4: Schedule it**  
Because Apps Script has its own triggers, I set it to run every six hours. I do not need a server. I do not pay for hosting.

## How I expand it without spending money

Once the payout tracker is stable, I add layers using the same free tools.

*   **Click tracking:** I replace long affiliate URLs with a custom redirect script hosted on GitHub Pages. Each click hits an Apps Script endpoint that logs the referrer and timestamp to a sheet before forwarding the user to the offer.
*   **Email follow-up:** When a sheet row gets a "lead" tag, Make triggers Gmail to send a templated sequence. I cap it at 50 emails per day to stay inside Gmail’s free sending limits.
*   **Broken link alert:** A GitHub Actions cron job pings my top ten affiliate links every morning. If any return a 404 or 500, a Telegram message tells me which one to fix.

## One honest limitation

Free tiers have invisible ceilings. Make.com’s 1,000 operations per month sounds generous until you are polling five APIs every fifteen minutes. When you hit the limit, scenarios stop running until the next billing cycle. There is no priority support on the free plan, so if a vendor changes their API response format and your parser breaks, you debug it yourself or the pipeline stays down. I treat free automation as infrastructure I own and maintain, not as a service I can call support to fix.

## What I would do first

If you are starting
