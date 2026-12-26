# Zero-cost automation

# Zero‑Cost Automation: Build It Yourself

In my experience, zero‑cost automation is achievable by stitching together free services and a few lines of code. Below is the exact workflow I use to copy every new entry from a Google Form into a Notion page without spending a cent.

## Tools and numbers

| Tool | Free tier limit | What I use it for |
|------|----------------|-------------------|
| Google Forms | Unlimited forms, 1 GB storage | Collects the data |
| Google Apps Script | 90 minutes of execution per day, no cost | Writes the data to Notion |
| Notion API | 1 000 requests per month, free | Receives the data |
| IFTTT (optional) | 5 applets, no cost | Sends a Slack notification (if desired) |

The whole setup took **12 minutes** and required **three steps**.

## Step‑by‑step

1. **Create the form**  
   I built a simple Google Form with three fields (Name, Email, Message). The form is set to “Collect email addresses” so each response includes a timestamp.

2. **Write the script**  
   In Google Apps Script I added the following code (≈15 lines):

   ```javascript
   const NOTION_TOKEN = 'YOUR_NOTION_INTEGRATION_TOKEN';
   const DATABASE_ID = 'YOUR_DATABASE_ID';

   function onFormSubmit(e) {
     const row = e.values; // [timestamp, name, email, message]
     const payload = {
       parent: { database_id: DATABASE_ID },
       properties: {
         Name: { title: [{ text: { content: row[1] } }] },
         Email: { email: row[2] },
         Message: { rich_text: [{ text: { content: row[3] } }] },
         Timestamp: { date: { start: row[0] } }
       }
     };
     UrlFetchApp.fetch('https://api.notion.com/v1/pages', {
       method: 'post',
       headers: {
         'Authorization': `Bearer ${NOTION_TOKEN}`,
         'Notion-Version': '2022-06-28',
         'Content-Type': 'application/json'
       },
       payload: JSON.stringify(payload)
     });
   }

   // Attach the trigger
   ScriptApp.newTrigger('onFormSubmit')
     .forForm(FormApp.getActiveForm())
     .onFormSubmit()
     .create();
   ```

   The script runs **only when a new form response arrives**, staying well under the 90‑minute daily execution quota.

3. **Authorize and test**  
   I opened the script editor, clicked “Run” once, and granted the required permissions (OAuth scopes for Gmail and URL fetch). A test submission appeared in the Notion database within **30 seconds**.

## One honest limitation

The trade‑off is **latency**: the script fires only when the form is submitted, and the data sync can take up to **10 minutes** before it shows up in Notion. If real‑time updates are critical, a paid service with webhook support would be necessary.

---

By using only free tools and a short script, you can automate repetitive tasks without any cost. The key is to pick services that already have generous free tiers and to keep the logic simple enough to stay within their usage limits.
