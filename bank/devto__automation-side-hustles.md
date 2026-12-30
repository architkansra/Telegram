# Automation side hustles

# Automating Your Side Hustle Income

I have built a few side hustles that run largely on automation, freeing up my evenings for other projects. The core of my system is a combination of low‑code platforms and simple scripts that handle repetitive tasks without constant manual input.

**Workflow Overview**

1. **Data Capture** – I connect my e‑commerce platform (Shopify) to a Google Sheet using Zapier. Every new order creates a row automatically, so I never have to export CSVs manually. The Zap runs on a schedule that checks for new orders every 5 minutes.

2. **Processing** – A Python script hosted on AWS Lambda pulls the new rows from the sheet, calculates profit margins, and updates a Notion database. The script runs on a 15‑minute cron schedule, processing roughly 1,200 orders per month. It uses the `pandas` library for quick calculations and returns a JSON payload to Notion via its API.

3. **Notification** – When a product’s inventory falls below a threshold of 20 units, the script sends a Slack message via a webhook, prompting me to reorder stock.

**Tools and Costs**

- **Zapier**: Free tier handles up to 100 tasks per month; I stay within this limit by batching order checks.
- **AWS Lambda**: Free tier covers 1 million requests and 400,000 GB‑seconds; my script uses less than 0.5 % of the allowance.
- **Notion API**: Free plan supports up to 1,000 API calls per month, sufficient for my order volume.
- **Slack webhook**: No cost beyond the Slack subscription I already have.

**Step‑by‑Step Implementation**

1. Set up a Zapier trigger on Shopify’s “New Order” event.
2. Add an action that appends the order data to a Google Sheet.
3. In the Google Sheet, create a column for “Processed” that the script will update.
4. Write a Python function that:
   - Reads rows where “Processed” is empty.
   - Calculates net profit (sale price minus fees and shipping).
   - Updates the Notion database with the new profit value.
   - Sets “Processed” to “yes” for those rows.
5. Deploy the function to AWS Lambda and configure a CloudWatch event rule for a 15‑minute interval.
6. Add a Slack webhook URL to the script and include a conditional check for low inventory, sending a message when needed.

**Concrete Results**

- Time saved: Approximately 8 hours per week that would otherwise be spent on manual data entry and profit calculations.
- Revenue impact: Consistent processing of orders has increased my net margin by about 5 % due to fewer human errors.
- Scalability: Adding a new product line only requires updating the SKU list in the script; no additional manual work is needed.

**Limitation and Trade‑off**

The main drawback is reliance on third‑party APIs. If Shopify changes its webhook structure or Zapier alters its task limits, the workflow can break until I adjust the integration. This means I must allocate a few hours each month to monitor API documentation and test the Zapier‑Lambda connection, which reduces the “set‑and‑forget” feel of the system.

Overall, automating these side hustle tasks has turned a repetitive chore into a reliable, low‑maintenance income stream. The upfront setup required learning a few new tools and writing a short script, but the ongoing effort is minimal, allowing me to focus on growth and creativity rather than routine admin work.
