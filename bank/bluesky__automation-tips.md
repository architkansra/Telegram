# Automation tips

# Automation Tips for Bluesky Posts

I’ve been using a combination of tools to keep my Bluesky feed active without constant manual effort. Here’s how I set it up, with concrete numbers and tools, and one honest limitation to consider.

## 1. Centralize content in a Google Sheet
- Create a sheet with columns: **Title**, **Content**, **Scheduled Unix timestamp**, **Status**.
- I pre‑write ten posts at a time and assign each a timestamp that is exactly 2 hours ahead of the intended posting time.
- The sheet is the single source of truth; no separate drafts or notes are needed.

## 2. Schedule checks with Zapier
- Set a Zapier “Schedule” trigger to run every **15 minutes**.
- In the Zap, add a “Google Sheets” action that searches for rows where **Status = “pending”** and the **Scheduled timestamp** is less than or equal to the current time.
- When a row matches, the Zap updates the **Status** to “ready” and sends the data to the next step.

## 3. Post via a Python Lambda function
- I wrote a small AWS Lambda function in Python that:
  1. Reads the “ready” row from the sheet.
  2. Authenticates to the Bluesky API using a personal access token stored in AWS Secrets Manager.
  3. Sends the post with the **Content** field.
  4. Writes the API response back to the sheet, setting **Status = “posted”** or “failed”.
- The function typically finishes in **under 2 seconds** and costs about **$0.001 per execution**.
- I limit the Lambda to a maximum of **5 concurrent runs** to stay within API rate limits.

## 4. Monitor success with a simple cron script
- A daily cron job runs a script that queries the last five posts via the Bluesky API.
- If any response code is not **200**, the script emails me a brief alert.
- This gives me immediate visibility into any failures without manual checking.

## 5. Optional: Add a short delay for human review
- Before the Lambda fires, I sometimes insert a **30‑second delay** in the Zapier step.
- This gives me a brief window to edit the content or change the timestamp if needed, while still keeping the automation flow intact.

### One honest limitation
The trade‑off is that the automated system can’t instantly react to real‑time engagement cues. Because posts are scheduled based on pre‑set timestamps, I may miss the chance to reply to comments or adjust tone based on emerging reactions, which sometimes results in less contextual relevance.

By keeping the workflow tightly coupled to the spreadsheet and using the modest delay for manual tweaks, I maintain a reliable posting cadence while preserving the ability to intervene when necessary.
