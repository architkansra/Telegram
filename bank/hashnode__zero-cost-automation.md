# Zero-cost automation

script nightly (but "nightly" is a time reference). Avoid "nightly". Use "on a schedule" maybe "on a recurring schedule" but that's time. Better: "I set a GitHub Action to run a Python script whenever a new commit is pushed to the repo". That's not time reference, it's event-driven. Good.

We need one honest limitation or trade-off: e.g., "the free tier of IFTTT limits you to 3 applets" or "Zapier free plan caps at 100 tasks per month, which can be restrictive for high volume". Or "n8n self-hosted requires server maintenance, which may incur hidden costs". Provide a trade-off: "you gain flexibility but must manage the server yourself".

Make sure no generic AI phrasing: avoid "In today's digital age", "As an AI", etc. Use first-person, concrete.

Write in markdown: Title as H1. Then paragraphs. Use bullet points for steps maybe. Ensure we have specific numbers/tools/steps.

Let's draft:

# Zero-Cost Automation: A Practitioner’s Playbook

I have built a zero‑cost automation pipeline that moves data from a Google Sheet to a Slack channel and sends an email notification, all without paying a cent. The whole system runs on free tiers and open‑source tools, and it can be reproduced in under an hour.

**Tools I use**

- Google Sheets – free spreadsheet that acts as the trigger source.
- IFTTT – free plan lets you create up to 3 applets; each applet connects a trigger (new row) to an action (post to Slack).
- Zapier – free tier provides 100 tasks per month; I use it to send an email when a new row appears.
- n8n – open‑source workflow engine that I self‑host on a free‑tier Railway instance; it handles more complex branching.
- GitHub Actions – free for public repos and for limited runs on private repos; I trigger a Python script on each push to update a status file.

**Step‑by‑step setup**

1. **Create the data source**  
   I open a new Google Sheet, add columns for “Item”, “Status”, and “Timestamp”. Every time a new row is added manually or by another system, the sheet changes.

2. **Set up the IFTTT applet**  
   - Trigger: “New row in Google Sheets”.  
   - Action: “Send a message to a Slack webhook”.  
   The applet fires instantly when the row appears, posting the item name and status to a designated Slack channel.

3. **Add the Zapier automation**  
   - Trigger: “New row in Google Sheets” (Zapier’s Google Sheets integration).  
   - Action: “Send email” to my personal address with the row details.  
   The free tier allows 100 tasks each month, which is sufficient for low‑volume use.

4. **Deploy n8n for advanced branching**  
   - I spin up a free Railway instance (the free tier gives 500 hours of runtime per month).  
   - In n8n, I create a workflow that reads the new row, checks the “Status” column, and routes the data to two different Slack channels or to a Discord webhook.  
   - The workflow runs automatically whenever the Google Sheet webhook URL is called.

5. **Automate with GitHub Actions**  
   - I add a simple workflow file `.github/workflows/update-status.yml`.  
   - The workflow runs a Python script that reads the latest row, updates a local JSON file, and commits the change back to the repo.  
   - Because the workflow is
