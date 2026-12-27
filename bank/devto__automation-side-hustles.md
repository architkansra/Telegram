# Automation side hustles

# Automation Side Hustles

I’ve turned my knack for building automations into a steady side income that runs on a simple, repeatable process. Below is the exact workflow I follow, the tools I use, the numbers I track, and the single trade‑off I’ve learned to live with.

## The Core Offering

I create **no‑code workflow automations** for small businesses and solopreneurs who need to move data between the apps they already use. My standard package includes:

1. **Discovery call** – I ask three questions:  
   - What manual task takes the most time?  
   - Which apps are involved?  
   - What is the desired outcome (e.g., “no more copy‑pasting from Gmail to Airtable”).  

2. **Blueprint design** – I sketch a flow on paper (or a digital whiteboard). Typical steps:  
   - Trigger: a form submission, a new email, or a webhook.  
   - Transformation: data lookup, formatting, or calculations.  
   - Action: write to a spreadsheet, send an email, post to Slack, or update a CRM.  

3. **Implementation** – I build the workflow in **Zapier** (free tier for up to 100 tasks per month) or **Make (Integromat)** (free tier for 1,000 operations). I also use **Python scripts** for custom logic that Zapier/Make can’t handle directly.  

4. **Testing & hand‑off** – I run the workflow for 48 hours with a dummy dataset, verify that every field maps correctly, and then share a short video walkthrough and a PDF cheat‑sheet.

## Tools & Numbers

- **Zapier**: I set up three core Zaps that together handle 120 tasks per month (well under the free limit). Each Zap costs me roughly **2–3 hours** to configure and debug.  
- **Make**: For a client who needed to sync Shopify orders with a Notion database, I built a scenario that processes **150 orders per day**. The scenario uses a **Python script** (requests + pandas) that takes **10 minutes** to run, then returns the result to Make.  
- **Python**: My go‑to libraries are `requests` for API calls, `pandas` for data cleaning, and `gspread` to write directly to Google Sheets. A typical script that pulls product prices from an e‑commerce API and updates a sheet takes **5 minutes** to write and **2 hours** to test.  
- **Pricing**: I charge **$50 per workflow** for setups that stay within the free tier, and **$150** for scenarios that require a paid plan or custom Python code. In the past six months, I’ve delivered **28** workflows, generating **$1,400** in revenue.  

## One Honest Limitation

The biggest trade‑off is **maintenance**. Even though the initial build is quick, each automation can break when the source app changes its UI, API endpoint, or field names. I’ve spent an average of **2–4 hours per month** per client fixing broken Zaps or updating Python scripts. This ongoing upkeep reduces the net time saved for the client and adds a recurring effort for me.

## Why It Works

Because the process is **modular** — I reuse trigger‑action patterns, share template JSON files, and keep a library of common Python snippets — I can spin up a new automation in under **2 hours** after the discovery call. The repeatability means I can scale without needing to reinvent the wheel each time.

If you’re looking for
