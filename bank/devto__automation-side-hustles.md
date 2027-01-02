# Automation side hustles

# Automation Side Hustles

I’ve built several low‑maintenance income streams by wiring simple automations together. Below is a step‑by‑step outline of the systems I use, the tools involved, and the concrete numbers I see.

## 1. Affiliate‑price‑scraper Discord bot  

**Goal:** Post daily price alerts for products in a niche and earn affiliate commissions when followers click the links.  

**Tools:**  
- Python 3.11 with `requests` and `beautifulsoup4` for scraping.  
- Selenium for handling sites that block simple HTTP requests.  
- Discord Bot API (via `discord.py`).  
- GitHub Actions for nightly scheduling (no manual trigger needed).  

**Steps:**  
1. Create a list of 200 product URLs in a CSV file.  
2. Write a script that loads the CSV, scrapes the current price from each page, and formats a short message.  
3. Push the message to a Discord channel using a bot token.  
4. Include your affiliate link in the message.  

**Results:**  
- The bot processes all 200 items in ~2 hours (including Selenium wait times).  
- On average, 5 % of the Discord members click the link, translating to about $30 /week in affiliate revenue.  

**Limitation:**  
Maintaining the scraper requires occasional updates when a site changes its HTML structure, which can take 30 minutes to an hour per change.

## 2. Invoice‑automation for freelancers  

**Goal:** Reduce the time spent on creating and sending invoices, freeing up hours for higher‑paying work.  

**Tools:**  
- Make.com (formerly Integromat) workflow.  
- Google Sheets as the data store for client details and rates.  
- Stripe API for payment links.  
- PDF generation via `pdfkit` (wkhtmltopdf).  

**Steps:**  
1. Set up a Google Sheet with columns: client name, email, hourly rate, project hours, due date.  
2. In Make.com, create a scenario that triggers when a new row is added or edited.  
3. The scenario calculates total amount (`hourly rate × hours`), generates a PDF invoice, and uploads it to Google Drive.  
4. It then sends an email with the PDF attached and a Stripe payment link.  

**Results:**  
- The entire process runs in under 1 minute per invoice.  
- I save roughly 3 hours per week that would otherwise be spent manually formatting and emailing invoices.  

**Limitation:**  
The workflow costs about $15 / month on the Make.com plan, which reduces the net time‑saved benefit for very low‑volume freelancers.

## 3. Print‑on‑demand (POD) design automation  

**Goal:** Generate niche‑specific T‑shirt designs and upload them to a POD platform without manual graphic work.  

**Tools:**  
- Canva API (via `canva` Python wrapper) for template‑based design.  
- Google Sheets containing design specifications (color palette, keyword list).  
- Printful API for product creation and inventory sync.  

**Steps:**  
1. Populate a Google Sheet with rows: keyword, color hex, size options.  
2. A Python script reads each row, pulls a pre‑made Canva template, replaces placeholder text with the keyword, and exports a PNG.  
3. The script calls Printful’s “Create product” endpoint, uploading the PNG
