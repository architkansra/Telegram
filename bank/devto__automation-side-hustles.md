# Automation side hustles

# Automating a Side Hustle: A Practical Guide

## Introduction  

I discovered that a modest automation script could become a reliable side income. The process is straightforward, requires only a few tools, and can be scaled without a large upfront investment.

## Step‑by‑Step Workflow  

1. **Identify a high‑demand data niche**  
   I chose a niche where fresh listings appear daily: small‑business inventory counts on a popular e‑commerce platform. The market values up‑to‑date numbers, and sellers are willing to pay for accurate, ready‑to‑use spreadsheets.

2. **Write the data‑scraping script**  
   - Language: Python 3.9  
   - Libraries: `requests`, `beautifulsoup4`, `pandas`  
   - Core logic: send a GET request to the public page, parse the HTML table, convert to a DataFrame, and export to CSV.  
   - Code length: ~150 lines, including error handling and rate‑limit pauses (1‑second delay between requests).

3. **Set up a cloud execution environment**  
   - Provider: Serverless Functions (e.g., AWS Lambda)  
   - Memory allocation: 512 MB  
   - Cost: $5 per month (free tier covers initial usage)  
   - Scheduling: a CloudWatch Event rule triggers the function every 24 hours.

4. **Store the output**  
   - Destination: Google Sheets via the Sheets API.  
   - I used a service‑account JSON key and the `gspread` library to append the CSV rows to a dedicated spreadsheet.  
   - The spreadsheet is shared with a “view only” link that I embed in my sales page.

5. **Create a sales page and payment flow**  
   - Platform: Gumroad (no‑code, handles digital delivery).  
   - Product title: “Daily Inventory Tracker – CSV Bundle”.  
   - Price: $12 per download.  
   - I linked the Gumroad product URL to the Google Sheet’s view‑only URL, so customers receive immediate access after purchase.

6. **Automation of delivery**  
   - When a purchase is completed, Gumroad sends an email containing the shareable link.  
   - The email is generated automatically; no manual step is required.

## Concrete Results  

- Initial development time: 2 days (≈12 hours of coding and testing).  
- Monthly hosting cost: $5.  
- Gross revenue after 4 weeks: $180 (15 downloads).  
- Net profit (revenue minus hosting): $175.  

## Honest Limitation  

The biggest trade‑off is maintenance. The target website occasionally changes its HTML structure, requiring a quick update to the parsing logic. Each adjustment consumes about 30 minutes of my time, and there is no guarantee that the script will remain functional indefinitely without periodic monitoring.

## Tools Summary  

| Task | Tool | Reason |
|------|------|--------|
| Scripting | Python 3.9 | Readable, extensive libraries |
| Scraping | requests, beautifulsoup4 | Simple HTTP and HTML parsing |
| Data handling | pandas | Efficient CSV/Excel conversion |
| Cloud execution | AWS Lambda (Serverless) | Low cost, automatic scaling |
| Spreadsheet output | Google Sheets API + gspread | Easy sharing, no extra storage |
| Sales & delivery | Gumroad | Handles payment, file linking, email automation |

## Conclusion  

Building a small automation side hustle is feasible with basic programming skills and inexpensive cloud services. The key is to pick
