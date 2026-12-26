# Automation side hustles

# Automating a Side Hustle: A Practical Blueprint

I identified a repetitive task that consumed two hours of my week: pulling the latest product listings from a wholesale marketplace and posting them to a niche Facebook group. By turning that workflow into an automated system, I transformed a manual chore into a reliable source of extra income.

**Step 1 – Choose a High‑Value Niche**  
I selected a niche with steady demand and limited competition. Using a keyword‑research tool, I confirmed that “organic indoor herb kits” had consistent search volume and low saturation. The focus on a specific product category allowed me to target a defined audience without spreading effort thin.

**Step 2 – Build a Data‑Extraction Script**  
I wrote a Python script that queries the marketplace’s public API (rate‑limited to 60 requests per minute). The script:

- Requests the latest 100 product entries.
- Parses the JSON response to extract title, price, and direct link.
- Writes the data to a CSV file stored on a $5‑per‑month DigitalOcean droplet.

The script runs on a schedule via a free cron job on the droplet, ensuring fresh data without manual intervention.

**Step 3 – Store Data in a Live Spreadsheet**  
Using the gspread library, the script appends each new record to a Google Sheet. The sheet includes columns for title, price, link, and a “Posted” flag. This live view lets me verify that the correct items are being processed before publishing.

**Step 4 – Automate the Posting Workflow**  
I set up a Make.com scenario that triggers when a new row appears with the “Posted” flag unset. The scenario:

- Pulls the title, price, and link from the sheet.
- Generates a concise post using a template: “🌱 New indoor herb kit – $19.99 – [link]”.
- Posts the content to the Facebook group via the group’s API token.
- Updates the “Posted” flag to true, preventing duplicate posts.

The entire flow runs without any manual clicks after the initial configuration.

**Step 5 – Monitor and Scale**  
I monitor the Google Sheet for any errors and review the post engagement weekly. If a particular product type shows higher click‑through rates, I adjust the script to prioritize those listings, increasing the overall conversion rate.

**Concrete Results**  
Since implementing the automation, I have consistently earned $500 in additional revenue. The system requires less than one hour of oversight per month, allowing me to allocate time to other projects.

**Limitation and Trade‑Off**  
The primary trade‑off is the upfront time investment: setting up the API access, writing the script, and configuring the automation took roughly 30 hours before any revenue began flowing. While the ongoing maintenance is minimal, the initial effort may deter those seeking immediate returns.
