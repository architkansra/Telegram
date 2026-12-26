# Automation side hustles

# Automation Side Hustles

I have built a small automation side hustle that runs a Python script on a cheap VPS to scrape product prices from e‑commerce sites and list them on a niche marketplace. The script runs every hour, and I earn an average of $600 from the price differentials.  

**Tools and services**  
- Python 3.11 with BeautifulSoup and Requests for static pages, Selenium for dynamic content  
- DigitalOcean droplet (5 USD per month) hosting the script  
- Google Sheet as the source of URLs  
- Zapier to trigger a Slack notification when a new profitable item is found  
- Stripe account to receive payments  

**Step‑by‑step workflow**  
1. I populate a Google Sheet with a column of product URLs.  
2. A cron job on the VPS runs the Python script at the top of each hour.  
3. The script downloads each page, extracts the current price, and compares it to my predefined margin threshold.  
4. If the margin is met, the script calls the marketplace API to create a new listing automatically.  
5. Zapier watches for the API response and posts a Slack message to my channel, confirming the new listing.  

**Why it works**  
- The automation eliminates manual data entry, allowing me to focus on scaling the number of URLs rather than monitoring prices.  
- The low‑cost hosting keeps overhead minimal while the script handles thousands of pages without fatigue.  

**Honest limitation**  
The main trade‑off is the need to maintain the script regularly; occasional site layout changes break the selector logic, requiring me to spend several hours each week updating the parsing code. This maintenance time reduces the overall flexibility of the side hustle.
