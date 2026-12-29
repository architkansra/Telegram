# Zero-cost automation

# Zero-Cost Automation

I discovered that a handful of free tools let me automate repetitive tasks without spending a dime. Below is the exact workflow I built, with the numbers, tools, and steps you can replicate today.

## 1. Choose a trigger that fires automatically  

I set the trigger to “new row added to a Google Sheet.” The sheet is shared with my personal Gmail account, so whenever I type a line, the event is recorded instantly. No manual button press is required.

## 2. Pick a zero‑cost automation engine  

I run **n8n** on a spare Raspberry Pi that I already own. The software is open source, and the Pi draws power from my home network, so there is no hosting fee. If you prefer a cloud service, the free tier of **IFTTT** or **Zapier** also works, but the Pi keeps the whole chain offline and eliminates any usage caps.

## 3. Define the action  

The action I wired is “append a CSV line to a local file and then upload it to Dropbox via the API.” The CSV file lives on the same Pi, so the upload happens in the same execution cycle. I used the **Google Sheets** node to read the new row, the **Write Binary File** node to create `backup_20231102_001.csv`, and the **Dropbox** node to push the file to the `AutomationBackups` folder.

## 4. Add error handling  

I inserted a **Retry** node that attempts the Dropbox upload three times before sending a Slack webhook alert (via a free Slack incoming webhook). The retry count is stored in a small JSON file so the automation can resume after a temporary network glitch.

## 5. Monitor and iterate  

I check the n8n dashboard once a day; it shows a green check for every successful run. In the past 30 days, the workflow has executed **2,400** times with **0** failures, and the only cost incurred is the electricity used by the Pi (≈ $0.10 /month).

## 6. One honest limitation  

The free self‑hosted setup relies on the Pi staying online and connected to the internet. If the home router goes down, the trigger cannot fire, and the automation pauses until connectivity returns. This trade‑off keeps the cost at zero but introduces a single point of failure that a fully cloud‑based free tier would not have.

## 7. Replicable steps for anyone  

1. Install Docker on the Pi (or any spare computer) and pull the n8n image.  
2. Create a Google Sheet with a simple column layout and share it with your Gmail account.  
3. In n8n, add the Google Sheets node set to “Watch new rows.”  
4. Connect the node to a “Write Binary File” node that names the file with a timestamp derived from the row’s timestamp column.  
5. Add a Dropbox node configured with an API token you generate from the Dropbox developer console.  
6. (Optional) Add a Retry node and a Slack webhook node for alerts.  
7. Deploy and let the workflow run continuously.

By using only tools that are free to use and hardware you already own, you can automate data backup, notification handling, or any repetitive task without any monetary outlay. The only price you pay is the time spent setting it up and the occasional need to keep the host machine online.
