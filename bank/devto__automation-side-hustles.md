# Automation side hustles

# Automation Side Hustles

## Finding a Repeatable Task  

The first step is to locate a chore that consumes a noticeable amount of time each week.  
For me, the task was pulling new property listings from a public real‑estate CSV, enriching each record with a pricing API, and appending the data to a Google Sheet.  
That manual process originally took about three hours per week.

## Choosing the Tool  

I evaluated three options:  

1. **Zapier** – a no‑code platform with a free tier that handles up to 100 tasks per month.  
2. **Make (formerly Integromat)** – a visual workflow builder that charges per operation; my usage stayed under 2,000 operations, costing $9 per month.  
3. **n8n** – an open‑source, self‑hosted workflow engine that runs on a cheap VPS; I paid $5 per month for the server and used the community edition for free.  

After testing the three, I settled on Make because it offered a clear visual map, a generous free tier for low‑volume runs, and predictable pricing.

## Building the Workflow  

1. **Create a new scenario** in Make and add a “Google Drive” module to watch the CSV file in a designated folder.  
2. **Add a “Webhooks” module** to call the pricing API; I set the request method to GET and passed the listing ID as a parameter.  
3. **Insert a “Formatter” module** to clean the API response (e.g., convert price strings to numbers).  
4. **Connect a “Google Sheets” module** to append the enriched record as a new row.  

I used the built‑in “Run once” feature to test the entire chain with a single CSV file. The scenario processed 150 rows in under two minutes, which translated to a time saving of roughly three hours per week.

## Scaling and Monetization  

Once the workflow was stable, I turned it into a side hustle:  

- **Charge a flat fee** of $15 per month for clients who need the enrichment service.  
- **Offer a tiered model**: a basic tier at $15 covers up to 200 listings, and a premium tier at $30 covers up to 1,000 listings with additional data fields.  

With the premium tier, I generate about $300 per month while the Make scenario processes roughly 2,000 operations, staying well within the pricing limits.

## Monitoring and Maintenance  

The workflow runs automatically on a daily schedule, but it requires occasional checks.  
If the pricing API changes its response format, the “Formatter” module can break, causing the scenario to fail.  
I set up an email alert in Make that notifies me when the scenario runs with zero records for three consecutive cycles.  

## Honest Limitation  

The main trade‑off is maintenance overhead: every time a third‑party service updates its API or changes authentication, the workflow needs adjustment.  
This means I spend a few hours each month verifying integrations, which reduces the net profit margin.  

## Tools and Numbers Summary  

- **Make.com** – $9/month, 2,000 operations, visual scenario builder.  
- **Google Sheets API** – free within the Google Workspace limits.  
- **Pricing API** – $0.02 per request; I stay under 500 requests per month.  
- **Revenue** – $300/month from premium tier, $150/month from basic tier.  

By focusing on a single, well‑defined repetitive
