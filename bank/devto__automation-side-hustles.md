# Automation side hustles

# Automation Side Hustles

I have built a few small automated income streams that run in the background while I focus on my main work. Each one relies on a handful of tools and a clear set of steps that can be replicated by anyone with basic coding or no‑code experience.

## Python scraper for a niche marketplace  

1. **Set up a Python environment** – I use Python 3.11, install BeautifulSoup and requests with pip.  
2. **Write the scraper** – The script targets a specific product category, extracts title, price, and link, and stores the data in a Google Sheet using the gspread library and a service‑account key.  
3. **Schedule the run** – I use GitHub Actions to trigger the script daily at a set hour; the workflow pulls the latest code from the repository and executes the script without manual intervention.  
4. **Monetize** – The sheet feeds an affiliate feed that I connect to a Facebook group via Zapier. When a new item appears, Zapier posts a short message with an affiliate link.  

**Result:** The scraper pulls roughly 300 new items each day, and the affiliate clicks generate about $150 per month.  

**Limitation:** The initial setup required about eight hours of work and a modest monthly cost for the Google Cloud service account and Zapier plan.

## No‑code Reddit‑to‑Pinterest pipeline  

1. **Create a Reddit developer app** – I obtain a client ID and secret, then generate a read‑only token.  
2. **Build the first Zap** – In Zapier, I set the trigger to “New Post” on a chosen subreddit, use the Reddit API to pull the post title and URL, and write the data to an Airtable base.  
3. **Create a second Zap** – The Airtable trigger fires a Canva template that automatically generates a pin image using the post title as text and the product URL as a link.  
4. **Publish to Pinterest** – The second Zap uploads the generated image to a Pinterest board and adds the affiliate link to the pin description.  

**Result:** The pipeline processes around 50 new posts per day, and the Pinterest pins drive roughly $200 in affiliate revenue each month.  

**Trade‑off:** The no‑code approach is quick to launch but limits customization; complex logic or large data volumes require a custom script and a paid hosting solution.

## Key takeaways  

- Choose a tool that matches your comfort level: pure code (Python, GitHub Actions) for full control, or no‑code platforms (Zapier, Make, Airtable) for rapid deployment.  
- Start with a narrow niche to keep data volume manageable and to increase relevance for advertisers.  
- Automate the distribution step (social media, email, pinning) to avoid manual posting and to scale the hustle.  

These side hustles demonstrate that automation can turn a simple data‑collection script or a visual workflow into a steady supplemental income, provided you are willing to invest time up front and accept the trade‑off of initial setup effort.
