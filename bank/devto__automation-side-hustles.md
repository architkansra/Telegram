# Automation side hustles

# Automating a Side Hustle that Generates Real Income

I found a reliable way to turn repetitive tasks into a side income stream by building simple automations. Below is the exact workflow I used, the tools I chose, the numbers I tracked, and the one trade‑off I had to accept.

## 1. Identify a Repetitive Micro‑Task

The first step was to pick a task that required manual effort every day. In my case it was collecting new client leads from a public form, entering them into a spreadsheet, and then sending a welcome email. This repetitive loop ate about 30 minutes of my time each morning.

## 2. Choose a Trigger and a Tool

I used **Make (formerly Integromat)** as the automation engine because it offers visual scenario building and supports dozens of apps out of the box. The trigger was the “New Row” event from a Google Form that captured the lead data.

## 3. Build the Core Workflow

1. **Form → Google Sheet** – The form automatically appends each submission to a Google Sheet.
2. **Google Sheet → Make Scenario** – In Make, I added a “Watch Rows” module that monitors the sheet for new entries.
3. **Enrich Data** – I attached a “Webhook” module that calls a small Python script hosted on **Google Cloud Functions**. The script looks up the lead’s domain, checks for a matching profile on LinkedIn, and returns a confidence score.
4. **Update Notion Database** – The script’s output (name, email, confidence) is sent back to Make, which then updates a Notion database where I track all leads.
5. **Send Welcome Email** – Finally, a “Send Email” module uses **Gmail** to fire off a personalized welcome message. I used a template that pulls the lead’s first name from the Notion entry.

## 4. Concrete Numbers

- **Leads processed per day:** 120–150 (the workflow handles the volume without manual intervention).
- **Time saved:** Approximately 30 minutes each morning, which translates to roughly 15 hours per month that I can allocate to higher‑value activities.
- **Revenue generated:** After three weeks of running the automation, the welcome email sequence converted 8 % of the leads into paid consultations, yielding about $800 in revenue. The cost of the Make plan (the basic tier) is $9 per month, so the net profit is roughly $791 per month.

## 5. Tools and Costs

| Tool | Purpose | Monthly Cost |
|------|---------|--------------|
| Make (Integromat) | Workflow orchestration | $9 (basic) |
| Google Workspace (Sheets, Forms) | Data capture & storage | $6 |
| Google Cloud Functions | Custom data enrichment script | $0 (within free tier) |
| Gmail | Email delivery | $0 (included with Google Workspace) |
| Notion | Lead tracking database | $0 (free personal plan) |

Total monthly expense: **$15**.

## 6. The Honest Limitation

The biggest trade‑off is the initial time investment. Building the scenario required roughly **30 hours** of trial and error to get the data mapping and error handling right. During this period, the automation was not yet generating revenue, so the ROI is delayed. Once live, the system runs reliably, but any change in the source form (e.g., a new field) can break the flow and requires manual tweaking.

## 7. Step‑by‑Step Summary for Replication

1. **Create a simple form** that captures the data you need.
2. **Link the form to a Google Sheet** (auto‑populate).
3
