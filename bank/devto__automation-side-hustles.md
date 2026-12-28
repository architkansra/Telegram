# Automation side hustles

# Automating Your Side Hustle Income

I have turned a handful of repetitive tasks into a reliable stream of extra income by building simple automations for small businesses and solopreneurs. Below is the exact workflow I follow, the tools I use, the numbers that matter, and the single trade‑off I keep honest about.

## 1. Spot the Repetitive Bottleneck  
The first step is always the same: watch my own workflow for at least a week and note every manual action that takes more than five minutes. In my case, I noticed three recurring chores:

1. **Invoice creation** – copying data from a Google Sheet into a PDF template.  
2. **Client onboarding** – sending a welcome email, adding the client to a CRM, and creating a calendar event.  
3. **Social‑media posting** – drafting a caption, scheduling it on two platforms, and logging the performance metrics.

Each of these tasks consumes roughly 30‑45 minutes per client, which adds up quickly when I handle 10‑15 clients per week.

## 2. Choose the Automation Platform  
I compare three visual automation services based on three concrete criteria:

| Criterion | Zapier | Make (formerly Integromat) | n8n |
|-----------|--------|----------------------------|-----|
| Free tier limits | 100 tasks/mo | 1,000 operations/mo | 1,000 executions/mo |
| Pricing for 500 tasks/mo | $20 | $30 | $20 |
| Built‑in HTTP request | Yes | Yes | Yes |
| Learning curve (subjective) | Low | Medium | High |

For my first side‑hustle, I selected **Make** because the free tier already covered the volume I expected, and the visual scenario builder let me see data transformation steps at a glance. The $30 monthly cost fits comfortably into my profit margin after the first client.

## 3. Build the Scenario – Concrete Steps  

### Step 1: Define the Trigger  
- **Tool:** Google Sheets (the sheet where I log new client sign‑ups).  
- **Action:** “When a new row is added” → sets the scenario in motion.

### Step 2: Map the Data  
- Use the **Router** module to split the workflow into two branches: one for invoicing, one for onboarding.  
- In the invoicing branch, map the “Client Name”, “Email”, and “Amount” columns to the fields of a **PDF Generator** module (Docupilot).  
- In the onboarding branch, map the same fields to **SendGrid** for the welcome email, **HubSpot** for CRM contact creation, and **Google Calendar** for the kickoff event.

### Step 3: Add Error Handling  
- Insert a **Filter** module after the PDF generator to ensure the amount is numeric; if not, route to a “Notify me” Slack webhook.  
- Add a **Retry** module on the email step to handle temporary SendGrid outages.

### Step 4: Test with Real Data  
I input five sample rows into the Google Sheet, run the scenario, and verify that:

- PDF invoices appear in the designated Dropbox folder.  
- Welcome emails land in the inbox within 2 minutes.  
- Calendar events are created with the correct time zone.

### Step 5: Deploy and Document  
- Turn the scenario from “Off” to “On”.  
- Write a one‑page SOP that lists the trigger column, required fields, and the Slack notification channel for failures.  
- Share the SOP with the client so they can add new rows themselves
