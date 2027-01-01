# Automation side hustles

# Automation Side Hustles

I have built a few automation side hustles that generate steady extra income without requiring daily hands‑on work.

## Zapier‑Shopify Sync

I created a Zapier workflow that watches a Google Sheet for new rows, each representing a product to add to my Shopify store. When a new row appears, the Zap triggers a Shopify API call to create the product, set the price, and publish it. I used the following tools:

- Google Sheets for the product list  
- Zapier for the workflow engine  
- Shopify Admin API for product creation  

The setup took roughly three hours. Once live, the workflow eliminates manual data entry, letting me add new products in minutes. I estimate it saves five hours of work each time I would otherwise add products manually.

## Python Price‑Watcher for WordPress

I wrote a Python script that runs daily via a free cron job on a low‑cost VPS. The script:

1. Calls the Amazon Product Advertising API to fetch current prices for a set of niche items.  
2. Formats the data into a Markdown file.  
3. Uses WP‑CLI to import the Markdown as a new post on a WordPress blog that earns affiliate revenue.

The script costs about $5 per month for the VPS and takes two hours to write and test. It currently brings in roughly $200 in affiliate commissions each month.

## Trade‑off

The main limitation is the upfront time investment. Building and debugging these automations requires several hours before any income starts flowing, which can strain cash flow in the short term. However, once operational, they continue to generate revenue with minimal ongoing effort.

These examples show that with a modest initial effort and the right tools, automation can create reliable side income streams that run on their own.
