# Automation merch quote

## Designing an Automated Merch Quote System for Pinterest Pins  

I built a fully automated workflow that creates and publishes merch quote pins on Pinterest without manual intervention. The system pulls product data, calculates a profit‑based quote, generates a ready‑to‑post image, and schedules the pin through a single dashboard.

### 1. Define the product catalog  
- I created a Google Sheet with 150 rows, each containing: SKU, product name, base price, suggested retail price, profit margin, and a direct image URL from Printful.  
- The sheet is the single source of truth; any change to a product automatically propagates through the workflow.

### 2. Connect the catalog to an automation platform  
- I used Zapier to monitor the Google Sheet. When a new row is added or an existing row is edited, Zapier triggers the next step.  
- The trigger fires up to 5,000 times per month, well within the free tier limits for my usage.

### 3. Generate the quote with a custom script  
- A Python script runs on a small AWS Lambda function. It reads the product row, calls the Printful API to retrieve current pricing, and computes the quote as:  

  `Quote = Suggested Retail Price – (Base Price × 0.30) – 5`  

  The “0.30” represents a 30 % cost‑of‑goods‑sold estimate, and “5” is a fixed branding fee.  
- The script writes the calculated quote back to a new column in the same Google Sheet.  
- Processing time averages 0.2 seconds per row, allowing 30 quotes per minute.

### 4. Create the pin image  
- I use Canva’s API to generate a 1000 × 1500 px image. The template pulls the product image, the calculated quote, and a brand logo.  
- The API returns a PNG file stored in an S3 bucket, which Zapier then attaches to the Pinterest pin request.

### 5. Publish the pin to Pinterest  
- Integromat (now Make) watches the “Quote” column for completed rows. When a new value appears, it triggers a Pinterest “Create Pin” module.  
- I set the pin description to include the SKU and a short call‑to‑action, then schedule the pin for immediate publication.  
- The entire end‑to‑end cycle from row entry to live pin takes under 10 seconds.

### 6. Monitoring and upkeep  
- I monitor task counts in Zapier and Make dashboards; alerts notify me when monthly limits approach 80 % of the quota.  
- The system runs continuously; no daily manual steps are required.

### Honest limitation / trade‑off  
The primary trade‑off is the upfront development effort. Writing the Python script and configuring the API credentials required several hours of coding and testing. Once the pipeline is live, the system operates autonomously, but any change to the Printful API rate limits or pricing structure demands a manual script update. This initial investment is the only notable cost; ongoing operation is essentially hands‑free.
