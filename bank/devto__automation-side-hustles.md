# Automation side hustles

# Automating Your Side Hustle Income

I have built a series of small automated streams that together generate a reliable supplemental income.  

**1. Pick a niche with repeatable demand**  
I focused on a niche where merchants regularly list new products: the “home workout equipment” market. The market is large enough to sustain a steady flow of listings, and affiliate programs offer commissions ranging from 5 % to 15 % per sale.

**2. Set up a data‑scraping pipeline**  
- **Language & libraries:** Python 3 with `requests`, `BeautifulSoup`, and `pandas`.  
- **Scrape target:** A popular marketplace that publishes new product pages daily.  
- **Schedule:** A cron job runs the script at 03:00 UTC, pulling roughly 200 new listings each run.  
- **Filtering:** The script discards items under $100 and flags those with a “new” tag, leaving about 30 viable products per day.

**3. Store and calculate potential earnings**  
- **Tool:** `gspread` library writes the filtered list to a Google Sheet.  
- **Calculation:** A simple formula multiplies the product price by the affiliate rate (e.g., $150 × 10 % = $15).  
- **Result:** The sheet shows an estimated daily commission of $45, which translates to about $1,350 per month if conversion rates hold.

**4. Monetize the pipeline**  
- **Site:** A static site generated with Hugo; each product gets a short review page with an embedded affiliate link.  
- **Traffic source:** I repurpose the daily list into short posts on Reddit’s “r/FitnessGear” and “r/HomeWorkout” communities, using a scheduling bot that auto‑posts at peak activity windows.  
- **Conversion tracking:** Bitly links provide click data; after a month I see an average click‑through rate of 2 % and a conversion rate of 0.5 %, yielding the $1,350 estimate.

**5. Automate outreach and follow‑up**  
- **Zapier workflow:** New rows in the Google Sheet trigger a Zap that posts the product title and link to a Discord channel dedicated to “quick pitches.”  
- **Manual step:** I spend about 15 minutes each day reviewing the Discord messages, crafting personalized outreach messages, and sending them via the marketplace’s built‑in messaging system.  

**6. Measure and iterate**  
I review the Google Sheet weekly, adjusting the price filter (e.g., $120 instead of $100) to capture higher‑ticket items. Small tweaks have increased the average commission per sale by roughly 20 %.

### Honest limitation / trade‑off
The main trade‑off is ongoing maintenance: the marketplace occasionally changes its HTML structure, causing the scraper to fail and requiring a quick update to the selectors. This means I must allocate a few hours each month to keep the pipeline running, which slightly reduces the “hands‑off” appeal of the side hustle.

Overall, by chaining a Python scraper, Google Sheets, a static site, and simple outreach automation, I have created a repeatable side income that can be scaled or reduced with modest effort, and the system continues to work without any need for daily manual data entry.
