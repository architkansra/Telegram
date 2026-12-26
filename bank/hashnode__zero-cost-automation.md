# Zero-cost automation

# Zero‑Cost Automation

I have built a system that moves data, sends notifications, and syncs files without paying a single cent.

## Set up the trigger  
I monitor a Google Sheet for new rows. In the sheet I add a column named **Processed** and set its default value to **FALSE**. Whenever a new row is added, I manually change **Processed** to **TRUE** to signal that the row has been handled.

## Create the automation script  
I wrote a short Google Apps Script that runs **on edit**. The script checks the edited row’s **Processed** value. If it is **TRUE**, the script reads the row’s data, formats it into a JSON payload, and posts it to a free webhook endpoint (for example, a Discord webhook or a free IFTTT applet). The script is less than 30 lines and uses only built‑in services, so no external hosting is required.

## Connect the action  
The webhook I use is free and accepts JSON. When the script posts the payload, the webhook forwards the data to a chosen destination – I have it deliver a message to a Discord channel, create a new entry in a free Notion database, or trigger a GitHub Action. Because the webhook is open to any URL, I can swap the destination at any time without changing the script.

## Verify and iterate  
After the first successful run I check the destination to confirm the data arrived correctly. I repeat the process for additional rows, adjusting the formatting as needed. The whole workflow runs entirely on free Google services and the external webhook, so the ongoing cost remains **$0**.

### One honest limitation  
The free webhook service I use caps the number of posts per minute. When I send many rows in a short burst, some posts are dropped. To avoid this I batch the data, sending a maximum of five rows per minute, which adds a small delay but keeps the system reliable without any expense.
