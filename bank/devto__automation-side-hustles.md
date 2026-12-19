# Automation side hustles

# Automating Your Side Hustle Income

I build a small automation side hustle that runs a Python scraper, processes data with Airtable, and invoices clients through a simple webhook. The workflow generates a steady stream of passive revenue without daily manual effort.

## Core Tools and Setup

- **Programming language**: Python 3.11, using the `requests` and `BeautifulSoup` libraries to pull product listings from e‑commerce sites.  
- **Data storage**: Airtable base with a table that holds product name, price, stock level, and a URL field. I connect the script to Airtable via the `airtable-python-wrapper` package.  
- **Automation platform**: Zapier free tier, which triggers a webhook whenever a new row is added to the Airtable table.  
- **Invoicing**: Stripe API, integrated through a custom Zapier webhook that creates a draft invoice and emails it to the client.  
- **Hosting**: AWS Lambda (free tier) runs the scraper on a schedule that fires every 12 hours.  

## Step‑by‑Step Workflow

1. **Create the Airtable base**  
   - Add a table called “Products”.  
   - Include fields: `Name` (single line text), `Price` (number), `Stock` (number), `URL` (URL).  

2. **Write the scraper**  
   - Use `requests` to fetch the target page.  
   - Parse the HTML with `BeautifulSoup` to extract product details.  
   - Build a JSON payload that matches the Airtable field types.  
   - Post the payload to the Airtable API endpoint using the `airtable-python-wrapper`.  

3. **Schedule the script**  
   - In the AWS Lambda console, set a CloudWatch Events rule to trigger the function every 12 hours.  
   - Allocate 128 MB of memory; the function runs in under 2 minutes and costs virtually nothing.  

4. **Set up the Zapier automation**  
   - Create a Zap with the Airtable trigger “New Record in View”.  
   - Add a “Webhook” action that sends the record data to your Stripe webhook endpoint.  
   - Include a “Filter” step that only passes records where `Price` > 20.  

5. **Generate invoices**  
   - In the Stripe webhook, use the `stripe.Invoice.create` method to draft an invoice for the product price.  
   - Configure the webhook to email the draft to the client’s address stored in a separate Airtable field.  

6. **Track earnings**  
   - Add a “Revenue” field in Airtable that sums the `Price` of all invoices marked as “paid”.  
   - Use a simple Zapier “Formatter” step to convert the summed value to a USD amount and display it on a dashboard.  

## Results and Numbers

- **Monthly revenue**: Approximately $500 after three months of consistent runs.  
- **Time investment**: Initial setup took about 10 hours; ongoing maintenance averages 2–3 hours per month.  
- **Cost**: All services used have a free tier; total monthly expense is under $5 for a paid Airtable plan.  

## Honest Limitation

The biggest trade‑off is the need to monitor API changes. When a target website updates its HTML structure, the scraper breaks and requires a quick fix, which can consume several hours if the issue is not obvious. This maintenance overhead reduces the “hands‑off” appeal of the side hustle.

## Why It Works

The combination
