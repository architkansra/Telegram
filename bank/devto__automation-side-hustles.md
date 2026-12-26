# Automation side hustles

# Automating Your Side Hustle Income

I started my automation side hustle by turning a repetitive data‑gathering task into a revenue stream. The core of the system is a Python script that pulls product information from three e‑commerce sites, normalizes the data, and posts listings on a niche marketplace. Below is the exact workflow I use, the tools involved, and the numbers that show how it works.

## 1. Define the niche and data sources
- Choose a product category with steady demand but limited competition.
- Identify the three public websites that list the products you want to monitor. Verify that the sites allow programmatic access (terms of service compliance is essential).

## 2. Build the data‑scraping script
- **Language:** Python 3.9  
- **Libraries:** `requests`, `BeautifulSoup`, `pandas`  
- **Steps:**  
  1. Write a function for each site that requests the product page, parses the HTML, and extracts price, title, and URL.  
  2. Append each record to a `pandas.DataFrame`.  
  3. Run the script on a schedule using **cron** (or a cloud scheduler) so it executes automatically once per day.

## 3. Store the data
- **Tool:** Google Sheets via the `gspread` library.  
- **Process:** Authenticate with a service account, open the target spreadsheet, and replace the existing sheet with the new DataFrame using `worksheet.update('A1', df.to_json(orient='split'))`.  
- This gives me a live view that can be accessed from any device without building a custom UI.

## 4. Create the marketplace listings
- **Platform:** A small‑scale marketplace that supports API posting (e.g., a custom Shopify app or a niche forum with an open API).  
- **Automation:** Use **Zapier** to watch the Google Sheet for new rows. When a row appears, Zapier triggers a web request that creates a listing with the extracted fields.  
- **Payment handling:** Connect Stripe to the marketplace; Zapier also posts the payment link to the listing automatically.

## 5. Monitor and maintain
- **Dashboard:** A simple Notion page that embeds the Google Sheet view and includes a checklist for weekly health checks.  
- **Alerts:** Set up a Slack webhook in Zapier to notify me when a row fails to post (e.g., due to a change in the source site’s HTML).  
- **Maintenance time:** Roughly 2 hours per month to update selectors when a site redesigns its page layout.

## Results
- **Revenue:** Approximately $300 per month after platform fees and Stripe transaction costs.  
- **Effort:** Less than 5 hours of weekly oversight, most of which is automated.  
- **Scalability:** Adding a fourth data source only requires another parsing function and a new Zapier trigger, increasing potential earnings without proportional increase in labor.

## Honest limitation
The biggest trade‑off is the initial development effort: building the three parsing functions and configuring Zapier took about 15 hours. Ongoing site‑layout changes can require additional hours each month, which reduces the net profit margin. If you are looking for a truly hands‑off income stream, you must allocate time for periodic updates, or accept the risk of listings becoming outdated.

---

This workflow demonstrates that a modest amount of code, a few third‑party automation tools, and disciplined monitoring can turn a repetitive task into a sustainable side income. The process is repeatable, and the same pattern can be adapted to other niches with different data sources and marketplace APIs.
