# Automation side hustles

# Automation Side Hustles

I have built several small automated income streams that run without constant supervision. The core idea is to let a script or a workflow handle repetitive tasks while I focus on higher‑value activities.

## A concrete example I run

I created a Python script that pulls product prices from a popular e‑commerce site, writes the data to a Google Sheet, and sends a daily summary to my email.  

**Tools used**  
- Python 3.11 with the `requests` and `beautifulsoup4` libraries  
- Google Sheets API (free tier)  
- GitHub Actions for scheduling (free)  
- A low‑cost DigitalOcean droplet ($5/month) to host the script 24/7  

**Steps**  
1. Fork a free GitHub repository that contains the basic script template.  
2. Add my API keys for the e‑commerce site and Google Sheets in a `secrets` file.  
3. Write a function that parses the HTML, extracts price and title, and formats a CSV row.  
4. Use the Google Sheets API to append the row to a spreadsheet titled “Side‑Hustle Tracker.”  
5. Configure a GitHub Action workflow that triggers the script at 02:00 UTC each day.  
6. Set up an email notification using Gmail’s SMTP with a simple `smtplib` call.  

**Numbers**  
- Initial coding time: ~4 hours.  
- Monthly hosting cost: $5.  
- Ongoing maintenance: ~30 minutes per month when the site’s layout changes.  
- Earnings: the price‑tracking sheet feeds a small affiliate blog that generates roughly $250 per month in commissions after the first two months of consistent traffic.

## Another side hustle I run

I use Make.com (formerly Integromat) to automate social‑media posting for a niche newsletter.  

**Tools used**  
- Make.com free plan (up to 1,000 operations per month)  
- RSS feed from a curated content source  
- Twitter API v2 (free developer account)  

**Steps**  
1. Create a new scenario that watches the RSS feed every hour.  
2. Add a “Formatter” module to trim titles to 280 characters.  
3. Connect the Twitter module and map the formatted text to the tweet field.  
4. Enable the scenario and set a “Run once” schedule for peak engagement times.  

**Numbers**  
- Setup time: ~2 hours.  
- No monetary cost beyond the free tier.  
- Average engagement uplift: 15 % higher click‑through rates compared with manual posting.  

## One honest limitation

The biggest trade‑off is the initial learning curve. Mastering the APIs, handling authentication, and debugging occasional breakages demand a few evenings of focused study. While the time saved later is substantial, the upfront investment can be a barrier for beginners who prefer instant results.

Overall, automation side hustles let you convert a modest amount of development or workflow time into recurring income with minimal ongoing effort. Choose a task that repeats regularly, pick tools that match your skill level, and be prepared to allocate a short period of learning at the start. The payoff is a steady stream of earnings that continues even when you’re not actively working.
