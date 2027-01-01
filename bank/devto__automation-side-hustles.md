# Automation side hustles

## Building Automation Side Hustles That Keep Earning

I discovered that a few hours of setup can turn a repetitive task into a steady stream of extra cash. Here’s how I built three side‑hustle automations that still run months later.

### 1. Price‑monitoring bot for niche products

I identified a need to track price changes for 5 niche products that I resell on a marketplace. Using Python and the Selenium library, I wrote a script that:

1. Opens each product page in a headless Chrome instance.  
2. Extracts the price element, which I locate by its CSS selector.  
3. Stores the value in a Google Sheet via the Google Sheets API.  

The script runs on a cheap VPS (DigitalOcean droplet, $5/month) and checks the prices once every 12 hours. Over the past six months it has captured 18 price drops, each yielding an average profit of $15, which adds up to roughly $270 in extra earnings.  

**Limitation:** Whenever a site redesigns its HTML, the selector breaks and the script stops collecting data, requiring manual inspection and update.

### 2. Automated client onboarding for freelance services

I offer a graphic design service that requires a standard set of client intake forms. To reduce manual email exchanges, I set up a Make.com scenario that:

1. Triggers when a new lead submits a Typeform questionnaire.  
2. Pulls the responses into a Airtable base.  
3. Generates a personalized welcome PDF using a template in Google Docs.  
4. Sends the PDF and a follow‑up email via Gmail.  

The whole flow costs $10 per month for the Make.com plan and saves me about 4 hours of admin work each week. That time translates to roughly $200 of billable hours that I can redirect to higher‑value design tasks.  

**Trade‑off:** The automation relies on third‑party APIs; if any service changes its authentication method, the scenario may fail until I update the credentials.

### 3. Data‑entry assistant for small e‑commerce stores

Many small store owners spend hours copying product details from supplier spreadsheets into their Shopify admin. I created a Python script that:

1. Reads a CSV file containing SKU, title, description, and price.  
2. Uses the Shopify Admin API to create or update each product via the `PUT /admin/api/2024-04/products.json` endpoint.  

Running the script on my laptop takes about 30 minutes for a 200‑product batch, cutting the manual effort from 3 hours to 30 minutes. Assuming I charge $30 per hour for my own time, the script saves me $15 per batch, which adds up to $180 per month when I process four batches.  

**Limitation:** The script requires the store owner to provide API access tokens with appropriate scopes; mismatched permissions cause silent failures that I must troubleshoot.

---

These examples show that automation can be built with widely available tools, modest ongoing costs, and clear measurable returns. The main challenge is keeping the scripts aligned with the occasional changes in the services they interact with, which demands a small amount of maintenance time. By balancing the initial setup effort with the recurring savings, an automation side hustle can generate reliable supplemental income without demanding constant attention.
