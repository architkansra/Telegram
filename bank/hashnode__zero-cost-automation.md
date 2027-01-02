# Zero-cost automation

# Zero-Cost Automation

I automate repetitive work without spending a cent on software licences. The system runs on free tiers of public services and self‑hosted scripts that I maintain on a low‑cost virtual machine.

## Identify the task
I look for any manual step that repeats more than ten times a week. Typical examples are:
- copying new form responses from a Google Form into a spreadsheet,
- posting daily social‑media updates from a RSS feed,
- syncing files between a local folder and a cloud storage bucket.

## Choose a free tool
For the spreadsheet workflow I use Google Sheets together with an Apps Script. The script lives in the same spreadsheet file, so there is no separate hosting cost. For the RSS‑to‑Twitter workflow I run n8n on a free‑tier Docker container on a low‑cost VPS; the container uses less than 200 MB of RAM and costs $0 per month.

## Set up the trigger
In the Apps Script editor I add a time‑driven trigger that fires every 15 minutes. The trigger runs a function that reads the latest form response ID from the form’s response sheet and appends the data to a master log sheet. For the n8n workflow I configure an RSS node to poll the feed URL every hour; the node then passes the article title and link to a Twitter node that posts the update.

## Configure the action
The Apps Script function uses the `SpreadsheetApp` service to open the target sheet by name and uses `appendRow` to add the new row. I count the rows before and after the call; the difference is always one, confirming that the action succeeds. In n8n, the Twitter node is set to “post as a tweet” and I limit the character count to 280, ensuring the tweet is accepted without modification.

## Test and monitor
I run a manual test once a week by adding a dummy form response and checking that the script adds the row correctly. I also add a simple log entry to a separate sheet that records the timestamp and the number of rows processed. The log shows that my script processes an average of 45 rows per run, well within the free quota of 20 000 cells per month.

## One honest limitation
The free tier of the RSS‑to‑Twitter service imposes a limit of 1 000 API calls per month. If I exceed that, the workflow stops until the next month, which means I must keep the call count below the threshold by reducing the frequency of checks or consolidating multiple posts into a single tweet. This trade‑off forces me to balance freshness of content with reliability.

## Why it works
All components are free to use, and the only ongoing cost is the tiny amount of electricity my VPS consumes. By keeping the number of executions low and using built‑in quotas, I maintain a fully automated pipeline without any subscription fees. The system has been running for months, handling hundreds of repetitions without manual intervention.
