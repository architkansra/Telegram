# Zero-cost automation

# Zero-Cost Automation: A Practical Guide

I have built a zero‑cost automation pipeline that handles repetitive tasks for my online business. The core is n8n running on a Raspberry Pi 4, which I host on a free‑tier cloud instance. All data flows through Google Sheets, which I treat as a lightweight database. Triggers are set via GitHub Actions workflows that run on a schedule without any monetary charge.

**Step 1 – Choose a free workflow engine**  
I evaluated several options and settled on n8n because its community edition is open source and can be self‑hosted. I installed the Docker image on the Raspberry Pi, mapped port 5678, and secured it with a self‑signed TLS certificate. The entire installation took about two hours and required only a few command‑line steps.

**Step 2 – Define the data store**  
I created a Google Sheet with three tabs: “Orders”, “Invoices”, and “Metrics”. Each row contains a unique ID, a timestamp, and the relevant fields. The sheet’s API endpoint lets n8n read and write data via simple HTTP requests. No additional cost is incurred beyond the free Google account.

**Step 3 – Build the first workflow**  
The first workflow pulls new rows from the “Orders” tab every five minutes, checks whether the order status is “pending”, and then calls a third‑party payment API to mark the order as paid. If the API returns a success code, the workflow updates the “Orders” tab and appends a line to the “Invoices” tab. This single workflow saves me roughly ten manual entries per day.

**Step 4 – Add conditional branching**  
I extended the workflow with a “Switch” node that routes tasks based on the “product type” column. High‑value products trigger a Slack notification via a webhook, while low‑value items go straight to the invoice sheet. The branching logic uses simple expressions like `{{ $json["product_type"] == "high" }}`.

**Step 5 – Automate reporting**  
A second workflow runs daily at midnight (UTC) and aggregates the “Metrics” tab into a summary sheet. It uses a “Function” node written in JavaScript to calculate totals, averages, and growth percentages. The result is a concise report that I can copy into my weekly email without any extra effort.

**Concrete numbers and tools**  
- Raspberry Pi 4 (4 GB RAM) – hardware cost $0 after using an existing device  
- n8n Docker image – open source, no license fee  
- Google Sheets – free tier, unlimited rows for my usage  
- GitHub Actions – free for public repositories and limited private usage  
- Slack webhook – free for up to 10,000 messages per month  

**One honest limitation**  
The free tier of n8n limits the number of executions per month to 1,000 workflow runs. When my order volume spikes, I sometimes exceed this quota, causing delayed processing. To mitigate this, I split critical paths into separate workflows that run on a tighter schedule, accepting a slight increase in API calls as a trade‑off.

Overall, this zero‑cost setup demonstrates that with a modest hardware investment and a handful of free services, you can automate repetitive tasks, reduce manual entry errors, and free up time for higher‑value work. The only constraint is the execution ceiling of the free workflow engine, which requires careful planning for high‑volume scenarios.
