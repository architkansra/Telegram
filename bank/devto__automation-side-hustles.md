# Automation side hustles

# Automation Side Hustles

I discovered automation side hustles while looking for ways to earn extra income without sacrificing my main job. Below is a practical, step‑by‑step guide that has worked for me and can be replicated by anyone with basic tech skills.

## Example 1: Invoice Generation Workflow  

1. **Set up a Google Sheet**  
   - Columns: Client Name, Service Description, Amount, Email.  
   - Add a new row each time a client books a service.

2. **Create a Zapier workflow**  
   - Trigger: “New Spreadsheet Row” in Google Sheets.  
   - Action 1: “Webhooks by Zapier” – send a POST request to a GitHub Actions endpoint that includes the row data as JSON.  

3. **Write a Python script** (hosted in a GitHub repository)  
   - Use `pandas` to read the JSON payload, calculate totals, and generate an invoice PDF with `reportlab`.  
   - Call the Stripe API to create a charge for the amount.  

4. **Email the receipt**  
   - Add another Zapier action: “SendGrid” – email the PDF to the client’s address.

5. **Result**  
   - Each invoice takes less than 5 minutes to generate instead of 30 minutes manually.  
   - I charge $25 per invoice; processing 20 invoices a month yields $500 in extra income.  

**Limitation** – The script must be updated whenever the Google Sheet schema changes, which requires occasional manual maintenance.

## Example 2: Price Monitoring for a Shopify Store  

1. **Create a Make.com scenario**  
   - Module 1: “HTTP” – schedule a GET request to a product‑price API (e.g., CamelCamelCamel) for specific Amazon ASINs.  

2. **Add a “Router”**  
   - Filter: if the retrieved price differs by more than 2 % from the price stored in a local Airtable base, proceed.  

3. **Update Shopify**  
   - Module 2: “Shopify” – PATCH the product variant to reflect the new price.  

4. **Notify yourself**  
   - Module 3: “Slack” – send a message to a private channel when a price change is detected.  

5. **Outcome**  
   - I monitor five products; the automation runs once daily and saves roughly 2 hours of manual price‑checking per month.  
   - The resulting margin improvements have added about $300 to my monthly earnings.  

**Trade‑off** – The service relies on third‑party APIs that may change their terms or rate limits, requiring periodic adjustments.

## Tools and Numbers to Keep in Mind  

- **Zapier**: free tier allows up to 100 tasks per month; paid plans start at $20 per month for higher limits.  
- **Make.com**: free plan includes 1,000 operations; paid plans begin at $9 per month.  
- **Python libraries**: `pandas`, `reportlab`, `stripe`, `sendgrid`. All are open source and free.  
- **Hosting**: GitHub Actions provides free minutes for public repos; private repos have a modest allowance that usually covers daily runs.  

## Honest Assessment  

The biggest trade‑off is the initial time investment needed to build and maintain the automations. While the ongoing effort is low, the setup phase can take several evenings to research, configure, and debug. Once running, the side hustle requires only occasional monitoring and minor tweaks. This balance makes automation side hust
