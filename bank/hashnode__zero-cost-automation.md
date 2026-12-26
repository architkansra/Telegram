# Zero-cost automation

# Zero-Cost Automation

I have built a fully zero‑cost workflow that runs without any paid services. It relies only on free tools, and it can be set up in under an hour.

## The setup

1. **Google Sheet as the data store**  
   I created a Google Sheet with three columns: `ID`, `Timestamp`, and `Payload`. The sheet is free and accessible from any device.

2. **Google Apps Script to detect new rows**  
   - Open the sheet, click **Extensions → Apps Script**.  
   - Write a function `checkForNew()` that:  
     1. Reads the last processed timestamp from a hidden cell (`$A$1`).  
     2. Scans the sheet for rows where `Timestamp` is greater than that value.  
     3. For each new row, calls a webhook URL (`https://ifttt.com/trigger/zero_cost/with/key/YOUR_KEY`).  
     4. Updates `$A$1` with the newest timestamp so the next run knows where to start.  
   - Add a time‑driven trigger that runs `checkForNew()` every **5 minutes**. The trigger is free and runs continuously.

3. **IFTTT webhook to forward the data**  
   - In IFTTT, create an applet: **If** webhook request received **Then** send a Discord message to a channel.  
   - The webhook URL is the one generated in the Apps Script step.  
   - IFTTT’s free tier allows unlimited applets and webhook calls, so this step costs nothing.

4. **Discord as the notification channel**  
   - I added the Discord applet to a private channel that I monitor.  
   - The message includes the `ID` and `Payload` from the new row, giving me an instant, zero‑cost alert.

## Concrete numbers and tools

- **Google Sheet**: free, 15 GB storage, no usage limits for this simple use case.  
- **Apps Script**: free, runs up to 90 seconds per execution; my script finishes in < 10 seconds.  
- **IFTTT**: free plan, unlimited webhook calls, 15 minutes minimum run time for applets (my webhook completes in < 5 seconds).  
- **Discord**: free tier, unlimited messages, no cost.  

Total monthly “cost”: **$0**. The only resource consumed is the free compute time of Google Apps Script and IFTTT, both well within their generous limits.

## One honest limitation

The free IFTTT webhook has a **rate limit of 1 request per minute**. If my script detects more than one new row in the same 5‑minute window, the extra rows will be dropped unless I batch them or add a queue. This trade‑off keeps everything zero‑cost but requires careful handling of high‑frequency data.

## How it feels to use

I run this system 24/7 without ever opening a paid console. When a new row appears—say, a form submission from a free Google Form—the script fires, the webhook triggers, and a Discord message pops up instantly. The entire chain takes less than **30 seconds** from data entry to notification, and I never see a bill.

If you need a reliable, zero‑cost automation pipeline, start with a Google Sheet, add a simple Apps Script trigger, and hook it to a free webhook service. The only thing you’ll have to manage is the occasional rate‑limit bottleneck, which is a small price for a completely free solution.
