# Automation side hustles

# Automating Your Side Hustle Income

I have turned a modest side project into a semi‑passive revenue stream by wiring together a handful of low‑code tools. The core of my setup is a small digital‑product store that sells ready‑made UI kits. Each sale triggers a webhook, which feeds into a Zapier workflow that adds a row to a Google Sheet, then a Make.com scenario emails the buyer a secure download link and logs the transaction for bookkeeping.

**Step‑by‑step workflow**

1. **Capture the sale** – I use Stripe as the payment processor. When a customer completes a checkout, Stripe sends a webhook to Zapier.  
2. **Log the order** – In Zapier, the “New Webhook Received” trigger adds a new row to a Google Sheet. The row includes the customer’s email, order ID, product name, and amount.  
3. **Send the delivery** – A second Zap watches the Google Sheet for the new row. When it detects a row, it runs a Make.com scenario that queries an S3 bucket for the product file, then sends an email via Gmail with a pre‑signed URL.  
4. **Track revenue** – The same Google Sheet feeds a simple Airtable base that updates a dashboard showing daily earnings, conversion rate, and average order value.  
5. **Automate pricing** – I run a Python script on a free‑tier AWS Lambda that scrapes competitor pricing from publicly listed pages once per day. The script updates a CSV file in the same Google Sheet, and a third Zap adjusts my Stripe product price via the Stripe API based on the latest average market price.

**Tools I rely on**

- Stripe (payment processing)  
- Zapier (webhook → Google Sheet)  
- Make.com (advanced branching and email sending)  
- Google Sheets (central data hub)  
- Gmail (transactional email)  
- AWS Lambda (price‑scraping script)  
- Airtable (visual reporting)

**Concrete results**

- The end‑to‑end automation handles roughly 120 orders per month with zero manual intervention after the initial setup.  
- My average profit margin per order sits around 65 % after accounting for payment processing fees and the $15 monthly cost of the Zapier plan.  
- The dashboard shows a 28 % month‑over‑month growth in repeat purchases, driven by the automated follow‑up emails that include a “new product” announcement.

**One honest limitation**

The main trade‑off is the upfront time investment: configuring the three Zaps and the Lambda script took about 12 hours of work, which delayed the first payment receipt by a few days. Once running, the system requires only occasional monitoring for API changes or quota limits.

If you’re comfortable with a modest learning curve and want to free up hours each week, automating order flow, delivery, and pricing can turn a side project into a reliable income source without constant hands‑on management.
