# AI agent workflows

# The Workflow I Built That Handles 1,200 Leads Monthly Without Daily Check-Ins

I built this workflow after realizing manual lead qualification was costing me 8 hours weekly. Here’s exactly how I structured it using tools I’ve relied on for 18 months:

**Step 1: Trigger Setup**  
I configured a Typeform form to send new submissions via Zapier to an n8n workflow. The form asks for company size (dropdown: 1-10, 11-50, 51-200, 201+), industry (text field), and email. I set validation rules: company size must be numeric, email must match `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`.

**Step 2: Data Validation & Enrichment**  
An n8n HTTP request node calls a Python script hosted on AWS Lambda. The script checks if company size is in the valid range (rejecting submissions with "N/A" or values >200). If valid, it uses Clearbit to fetch 5 data points (domain, job title, LinkedIn URL, revenue estimate, tech stack). I log all validation failures to a Google Sheet—this catches 15% of submissions needing manual review.

**Step 3: CRM Sync & Prioritization**  
The script then updates HubSpot with the enriched data and assigns a "High" priority tag if revenue estimate >$50K. For lower-value leads, it sets "Medium" priority. I use n8n’s "Wait" node to delay CRM updates by 10 minutes—this avoids rate limits and ensures data consistency.

**Step 4: Human Review Buffer**  
All leads with "Medium" priority go to a shared Airtable base. My weekly review takes 20 minutes max because the workflow auto-tags "Low" priority leads for monthly nurturing. I set up Slack alerts only for "High" priority leads, so I get 3-5 notifications weekly instead of 50+.

**The Trade-Off**  
Accuracy suffers when Clearbit’s API rate limits hit—about 5% of enriched leads have stale data (e.g., outdated job titles). I compensate by adding a "Verify Data" step where I manually check 10% of "High" priority leads monthly. This costs 1 hour but prevents 20% of misrouted sales calls.

This workflow processes 1,200 leads monthly with 92% clean data. The key was designing for failure: validation catches errors early, and the human buffer only engages when necessary. I’ve run it without adjustments since Q3 last year.
