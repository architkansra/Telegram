# Zero-cost automation

# Zero‑Cost Automation

I’ve built a fully automated workflow that runs without any monetary outlay, using only free services and open‑source tools. The system handles repetitive tasks such as sorting incoming emails, extracting key data, and notifying me via a messaging channel. Below is the step‑by‑step setup I use, along with the concrete tools and numbers that make it work.

## 1. Capture the trigger

- **Tool:** Gmail (free)  
- **Action:** Create a filter that labels every incoming message with “AutoProcess”.  
- **Result:** All emails that need automation are instantly tagged, so the downstream script only sees a defined subset.

## 2. Parse and extract data

- **Tool:** Google Apps Script (free, runs inside Google Workspace)  
- **Script:** A short JavaScript function that runs on a time‑driven trigger (every minute).  
- **Logic:**  
  1. Pull the newest labeled email via the Gmail API.  
  2. Parse the subject line for a keyword pattern (e.g., “Invoice‑1234”).  
  3. Extract the numeric ID and the body text.  
- **Performance:** The script typically finishes in under 2 seconds per run.

## 3. Store the extracted information

- **Tool:** Google Sheets (free)  
- **Action:** Append a new row with columns: Date‑Time, Email‑Subject, Extracted‑ID, Summary.  
- **Capacity:** The sheet can hold up to 10 million cells, more than sufficient for long‑term logging.

## 4. Notify the user

- **Tool:** IFTTT (free tier)  
- **Applet:**  
  - **If:** New row added to the Google Sheet (trigger via Webhooks).  
  - **Then:** Send a POST request to a Slack webhook URL (or any other messaging service).  
- **Limitation:** The free IFTTT plan allows only three active applets. I combine the “new row” trigger with a filter step to keep the applet count low, which reduces flexibility but stays within the free quota.

## 5. Optional self‑hosted alternative

If you prefer to avoid third‑party services, you can replace the IFTTT step with a self‑hosted n8n instance running on a free‑tier cloud VM (e.g., a free tier on a major provider). n8n’s community edition is open source and costs nothing, but you must manage the server yourself, which introduces a trade‑off: you gain full control and unlimited runs, yet you must handle server uptime and security patches.

## 6. Summary of steps and tools

| Step | Tool | Key Detail |
|------|------|------------|
| Trigger | Gmail filter | Labels “AutoProcess” |
| Parsing | Google Apps Script | Runs every minute, processes in <2 s |
| Storage | Google Sheets | Unlimited rows for practical purposes |
| Notification | IFTTT (free) | 3 applet limit; uses webhook to Slack |
| Alternative | n8n (self‑hosted) | Free community edition; requires server management |

## Honest limitation / trade‑off

The biggest trade‑off is the IFTTT free‑tier cap of three applets. To stay within that limit, I compress multiple actions into a single applet, which means I cannot independently trigger different notifications for each type of email without creating additional applets and exceeding the quota. This constraint forces me to prioritize the most critical alerts and accept a modest reduction in modularity.

---

This zero‑cost automation pipeline demonstrates that you can achieve reliable, hands‑off task handling without
