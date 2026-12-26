# Automation side hustles

# Automation Side Hustles  

I discovered a side hustle that runs on scripts and APIs, generating income while I sleep. Below is the exact workflow I followed, the tools I used, and the concrete numbers that show what’s possible.  

## Choose a repeatable digital product  

I focused on a printable planner bundle that required no inventory. The product is a set of PDF files that can be created once and sold indefinitely.  

## Build the automation pipeline  

1. **Data collection** – I wrote a Python script using the `requests` library to pull product ideas from a public market‑research API. The script runs on a free tier of Railway and processes about 200 items per hour.  
2. **File generation** – A second Python script, using the `reportlab` library, creates the PDF files automatically. It writes 50 files in under 2 minutes, saving roughly 3 hours of manual design work each week.  
3. **Hosting** – Both scripts are scheduled with a cron job on Railway, which keeps the service alive 24/7 for under $5 per month.  
4. **Storefront** – I listed the bundle on Gumroad. The platform handles file delivery and payment processing.  
5. **Payment automation** – A Zapier zap connects Gumroad to Stripe. When a purchase occurs, Zapier creates a download link in an email sent via SendGrid. This step costs $10 per month.  
6. **Revenue tracking** – A Google Sheet receives webhook data from Gumroad, updating a “Total Earned” cell in real time. I can see daily totals without manual entry.  

## Concrete numbers  

- **Setup cost**: $15 for a one‑time domain, $5/month for hosting, $10/month for Zapier, $0 for the scripts (open‑source).  
- **Monthly revenue**: $200–$400 after platform fees, depending on traffic.  
- **Time saved**: About 12 hours per month that would otherwise be spent on design, file creation, and order fulfillment.  

## One honest limitation  

The biggest trade‑off is dependence on third‑party APIs. If the market‑research API changes its rate limits or shuts down, the data collection script stops working, and I must manually update the source or find an alternative. This reliance can cause intermittent downtime and requires occasional maintenance.  

## Quick checklist for anyone starting  

- Pick a product that can be created once and sold repeatedly.  
- Write a script that fetches data or generates files; keep it simple and modular.  
- Deploy the script on a low‑cost cloud service with a scheduler.  
- Connect the product to a payment platform via an automation tool (Zapier, Make, etc.).  
- Automate delivery and receipt confirmation with email or messaging APIs.  
- Log revenue in a spreadsheet that updates automatically.  

By following these steps, you can build a side hustle that runs largely on its own, requiring only occasional check‑ins to keep the scripts humming. The model scales with the number of products you add, and the core workflow stays the same.
