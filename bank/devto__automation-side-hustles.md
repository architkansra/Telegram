# Automation side hustles

## Automation Side Hustles

I have built several small automated income streams that run without my constant presence. Below is how I set each one up, the tools I used, the concrete steps I followed, and the single limitation I keep in mind.

### 1. Price‑monitoring bot for niche e‑commerce sites  

**Tool stack** – Python 3, BeautifulSoup, requests, a $5 DigitalOcean droplet, cron.  

**Steps**  
1. Create a new repository and install the libraries with `pip install requests beautifulsoup4`.  
2. Write a script that sends a GET request to each product page, parses the price element with BeautifulSoup, and stores the numeric value in a CSV file.  
3. Schedule the script to run every 6 hours using cron on the droplet.  
4. Add a simple comparison loop that flags any price drop of more than 5 %.  
5. When a flag is raised, send a notification via Telegram using the Bot API.  

**Concrete outcome**  
I scraped prices from 5 sites, compared the values, and earned $400 after processing 200 products and capturing 5 price‑drop alerts that I turned into small arbitrage trades.  

**Limitation**  
The script must be updated whenever a site changes its HTML structure, which can eat into profit if the sites are unstable.

### 2. No‑code workflow automation for freelancers  

**Tool stack** – Make (formerly Integromat), Google Sheets, Gmail, Zapier (free tier).  

**Steps**  
1. Set up a Google Sheet that receives new client inquiries via a Typeform entry.  
2. In Make, create a scenario that watches the sheet for rows with the “new” status.  
3. Add a “Create Draft Email” module that pulls the inquiry details and populates a Gmail template.  
4. Turn on the scenario; it runs continuously in the cloud.  

**Concrete outcome**  
The workflow auto‑generates a personalized draft for each inquiry, saving roughly 15 minutes per client. Over a typical month I handle about 30 inquiries, which translates to roughly $240 in reclaimed billable time.  

**Limitation**  
The free tier of Make limits the number of operations per month, so scaling beyond 1,000 tasks may require a paid plan.

### 3. Affiliate‑link shortener with API access  

**Tool stack** – Node.js, Express, MongoDB Atlas, Bitly API.  

**Steps**  
1. Deploy a small Express app on Render’s free tier.  
2. Connect the app to a MongoDB Atlas cluster and create a collection for storing long URLs and their shortened counterparts.  
3. Implement a POST endpoint that accepts a long URL, checks the collection, and either returns an existing short link or creates a new one via the Bitly API.  
4. Add a simple dashboard that lists the top‑performing links with click counts.  

**Concrete outcome**  
I generated 120 short links for niche blogs, and the click‑through data showed a 12 % conversion rate, resulting in $180 of affiliate revenue.  

**Limitation**  
Reliance on the Bitly API means rate limits can throttle usage if the link volume spikes unexpectedly.

### 4. Digital template marketplace  

**Tool stack** – Canva, Gumroad, Shopify (basic plan).  

**Steps**  
1. Design a set of 10 printable planner pages in Canva, export each as a PDF.  
2. Upload the PDF
